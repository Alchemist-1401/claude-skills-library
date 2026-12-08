#!/usr/bin/env python3
"""Usage: python3 build_skills.py [--library PATH] [--out PATH] [--only a,b] [--replace]

Build the combined skills described in combined/skills.json: one folder per skill for
Claude Code (OUT/claude-code/NAME) and one zip per skill for claude.ai (OUT/upload/NAME.zip).

Parts are copied from the prepared library (run prepare_library.py first, or let this script
do it) and from authored/. Optional private extras go in local-parts/SKILL/PART/.
One named like a public part replaces it.
Standard library only. Runs no upstream code, installs nothing, uploads nothing.
"""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, re, shutil, subprocess, sys, tarfile, tempfile, zipfile

MARKER = '.built-by-build_skills'
ZIP_FILE_LIMIT = 200          # claude.ai refuses larger zips
ZIP_OPEN_BYTES = 30_000_000   # documented ceiling for a skill, unpacked
ARCHIVE_NAMES = ('.zip', '.skill', '.tar', '.gz', '.tgz', '.bz2', '.xz', '.7z', '.rar', '.whl')
ZIP_TARGET = 190              # pack down to this, leaving headroom
PACK_VOLUME_BYTES = 1_500_000
SKIP_DIRS = {'.claude-plugin', '.codex-plugin', '__pycache__', '.git', 'node_modules'}
SKIP_FILES = {'plugin.json', 'marketplace.json'}

UNPACK = r'''#!/usr/bin/env python3
"""Restore packed files. Usage: python3 unpack.py DEST [part ...]

Copies the chosen parts (all if none named) to DEST/parts/ and writes their packed files
there, so scripts and assets have their normal paths. DEST must be outside this skill.
"""
from pathlib import Path, PurePosixPath
import shutil, sys

here = Path(__file__).resolve().parent
if len(sys.argv) < 2:
    sys.exit(__doc__)
dest = Path(sys.argv[1]).resolve()
if dest == here or here in dest.parents:
    sys.exit('Choose a destination outside the skill folder.')
wanted = sys.argv[2:] or sorted(p.name for p in (here / 'parts').iterdir() if p.is_dir())
for name in wanted:
    source = here / 'parts' / name
    if not source.is_dir():
        sys.exit('No such part: ' + name)
    shutil.copytree(source, dest / 'parts' / name, dirs_exist_ok=True)
count = 0
for volume in sorted((here / 'packs').glob('*.pack.txt')):
    with open(volume, 'rb') as handle:
        while True:
            header = handle.readline()
            if not header:
                break
            _, size, rest = header.decode('utf-8').rstrip('\n').split(' ', 2)
            data = handle.read(int(size))
            if handle.read(1) != b'\n' or len(data) != int(size):
                sys.exit('Damaged pack: ' + volume.name)
            path = PurePosixPath(rest)
            if path.is_absolute() or '..' in path.parts or path.parts[0] != 'parts':
                sys.exit('Unsafe path in pack: ' + rest)
            if path.parts[1] in wanted:
                target = dest / rest
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                count += 1
print('Restored %d packed files under %s/parts' % (count, dest))
'''


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def is_text(path):
    try:
        path.read_bytes().decode('utf-8')
        return True
    except UnicodeDecodeError:
        return False


def split_frontmatter(text):
    match = re.match(r'\A---\r?\n.*?\r?\n---\r?\n', text, re.S)
    return (match.group(0), text[match.end():]) if match else ('', text)


def frontmatter_fields(text):
    """Read name and description from a folded or single-line YAML header."""
    head = split_frontmatter(text)[0]
    fields, key = {}, None
    for line in head.splitlines()[1:-1]:
        found = re.match(r'^([A-Za-z_-]+):\s*(.*)$', line)
        if found:
            key, value = found.group(1), found.group(2).strip()
            fields[key] = '' if value in ('>', '>-', '|', '|-') else value.strip('"\'')
        elif key and line.startswith((' ', '\t')):
            fields[key] = (fields[key] + ' ' + line.strip()).strip()
    return fields


def rewrite_paths(body, part, part_names):
    """Point install-time paths in a guide at the part's place inside the combined skill."""
    body = re.sub(r'\$\{CLAUDE_PLUGIN_ROOT\}/(?:\.claude/)?skills/([\w-]+)(/SKILL\.md)?',
                  lambda m: '${SKILL_DIR}/parts/%s%s' % (m.group(1), '/GUIDE.md' if m.group(2) else '')
                  if m.group(1) in part_names else m.group(0), body)
    body = re.sub(r'\$\{CLAUDE_SKILL_DIR\}|\$CLAUDE_SKILL_DIR\b', lambda m: '${SKILL_DIR}/parts/' + part, body)
    body = re.sub(r'(?:~/|\$HOME/|\./)?\.claude/skills/([\w-]+)',
                  lambda m: '${SKILL_DIR}/parts/' + m.group(1) if m.group(1) in part_names else m.group(0), body)
    return body


def apply_removals(text, rules, label):
    for heading in rules.get('sections', []):
        level = len(heading) - len(heading.lstrip('#'))
        pattern = r'(?ms)^%s[^\n]*\n.*?(?=^#{1,%d} |\Z)' % (re.escape(heading), level)
        text, count = re.subn(pattern, '', text)
        if count != 1:
            raise SystemExit('%s: expected one section "%s", found %d' % (label, heading, count))
    for phrase in rules.get('lines', []):
        kept = [line for line in text.split('\n') if phrase not in line]
        if len(kept) == len(text.split('\n')):
            raise SystemExit('%s: expected a line containing "%s"' % (label, phrase))
        text = '\n'.join(kept)
    return text


def expand_archive(target, rule, label):
    """Uploads may not carry an archive: write its files out and point the script that used it at them."""
    archive = target / rule['archive']
    with tarfile.open(archive, 'r:gz') as handle:
        for member in handle.getmembers():
            if member.isdir():
                continue
            path = PurePosixPath(member.name)
            if not member.isfile() or path.is_absolute() or '..' in path.parts:
                raise SystemExit('%s: unsafe archive member %s' % (label, member.name))
            if path.name.startswith('.'):
                continue
            out = target / rule['to'] / str(path)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(handle.extractfile(member).read())
    archive.unlink()
    script = target / rule['script']
    text = script.read_text(encoding='utf-8')
    for old, new in rule['replace']:
        if text.count(old) != 1:
            raise SystemExit('%s: expected once in %s: %s' % (label, rule['script'], old))
        text = text.replace(old, new)
    script.write_text(text, encoding='utf-8')


def copy_part(source, target, part, part_names, removals):
    if source.is_file():
        files = [(source, PurePosixPath('GUIDE.md'))]
    else:
        files = []
        for path in sorted(source.rglob('*')):
            rel = path.relative_to(source)
            if not path.is_file() or path.is_symlink() or path.name in SKIP_FILES or path.suffix == '.pyc':
                continue
            if any(piece.startswith('.') for piece in rel.parts):
                continue
            if SKIP_DIRS.intersection(rel.parts) or rel.parts[-2:] == ('hooks', 'hooks.json'):
                continue
            files.append((path, PurePosixPath(*rel.parts)))
    entry_found = False
    for path, rel in files:
        if rel.name.lower() == 'skill.md':
            entry_found = entry_found or len(rel.parts) == 1
            rel = rel.with_name('GUIDE.md')
        entry_found = entry_found or str(rel) == 'GUIDE.md'
        out = target / str(rel)
        if out.exists():
            raise SystemExit('Two files map to %s' % out)
        out.parent.mkdir(parents=True, exist_ok=True)
        if out.suffix.lower() == '.md' and is_text(path):
            head, body = split_frontmatter(path.read_text(encoding='utf-8'))
            if str(rel) == 'GUIDE.md' and removals:
                body = apply_removals(body, removals, part)
            out.write_text(head + rewrite_paths(body, part, part_names), encoding='utf-8')
        else:
            shutil.copyfile(path, out)
        if path.stat().st_mode & 0o111:
            out.chmod(0o755)
    if not entry_found:
        raise SystemExit('Part %s has no SKILL.md' % part)


def load_sources(root):
    index = json.loads((root / 'manifests/index.json').read_text())
    sources = {}
    for part in index['parts']:
        for item in json.loads((root / part).read_text())['sources']:
            sources[item['entry']] = item
    return sources


def build_skill(root, library, out, name, parts, common, sources, local_parts):
    playbook = (root / 'combined' / name / 'SKILL.md').read_text(encoding='utf-8')
    if playbook.count('{{common}}') != 1:
        raise SystemExit(name + ': SKILL.md needs one {{common}} marker')
    playbook = playbook.replace('{{common}}', common.strip())
    fields = frontmatter_fields(playbook)
    if fields.get('name') != name or not re.fullmatch(r'[a-z0-9-]{1,64}', name):
        raise SystemExit(name + ': frontmatter name must match the folder')
    description = fields.get('description', '')
    if 'claude' in name or 'anthropic' in name:
        raise SystemExit(name + ': uploads reserve the words claude and anthropic')
    if not 0 < len(description) <= 1024 or re.search(r'[<>$]', description):
        raise SystemExit('%s: description must be 1-1024 characters without < > or $ (%d)' % (name, len(description)))

    folder = out / 'claude-code' / name
    folder.mkdir(parents=True)
    (folder / 'SKILL.md').write_text(playbook, encoding='utf-8')

    extras = []
    if local_parts and (local_parts / name).is_dir():
        extras = [{'name': p.name, 'from': 'local', 'path': str(p)} for p in sorted((local_parts / name).iterdir()) if p.is_dir()]
    # A local part with the name of a public one takes its place.
    local = {p['name']: p for p in extras}
    parts = [local.pop(p['name'], p) for p in parts]
    extras = list(local.values())
    part_names = {p['name'] for p in parts + extras}
    if len(part_names) != len(parts) + len(extras):
        raise SystemExit(name + ': duplicate part name')
    unmentioned = [p['name'] for p in parts if '`%s`' % p['name'] not in playbook]
    if unmentioned:
        raise SystemExit('%s: SKILL.md never routes to %s' % (name, ', '.join(unmentioned)))

    notes, entries = [], {}
    for part in parts + extras:
        if part['from'] == 'library':
            entry, _, rest = part['path'].partition('/')
            source = library / 'entries' / entry / 'upstream' / rest
            item = sources.get(entry, {})
            entries[entry] = item
            origin = '%s at %s' % (item.get('repo', 'unknown repository'), str(item.get('commit', ''))[:12])
        elif part['from'] == 'authored':
            source, origin = root / 'authored' / part['path'], "this library's authored/ folder"
        else:
            source, origin = Path(part['path']), 'a local extra, not part of the public library'
        if not source.exists():
            raise SystemExit('%s: missing source for %s: %s' % (name, part['name'], source))
        copy_part(source, folder / 'parts' / part['name'], part['name'], part_names, part.get('remove'))
        if part.get('expand'):
            expand_archive(folder / 'parts' / part['name'], part['expand'], part['name'])
        change = ''.join(' Edited: %s.' % part[key]['why'] for key in ('remove', 'expand') if part.get(key))
        notes.append('- `%s`: %s.%s' % (part['name'], origin, change))

    for entry in sorted(entries):
        upstream = library / 'entries' / entry / 'upstream'
        for path in sorted(upstream.iterdir()):
            if path.is_file() and re.match(r'(?i)(licen[cs]e|notice|copying)', path.name):
                target = folder / 'licences' / entry
                target.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target / path.name)

    notice = ['# Sources and changes', '',
              'The playbook (SKILL.md) is original to this library. Each part keeps its own licence: see `licences/` and any licence file inside the part.',
              'Mechanical changes: every SKILL.md inside a part is renamed GUIDE.md; plugin manifests are left out; install paths written in guides are pointed at the part folder.',
              'This build is for personal use. Check each licence before passing it on.', ''] + notes
    (folder / 'NOTICE.md').write_text('\n'.join(notice) + '\n', encoding='utf-8')
    return folder


def check_upload(archive, name):
    """Refuse to hand over a zip that claude.ai could reject."""
    problems = []
    with zipfile.ZipFile(archive) as handle:
        infos = handle.infolist()
        if handle.testzip():
            problems.append('corrupt entry')
        if len(infos) > ZIP_FILE_LIMIT:
            problems.append('%d files' % len(infos))
        if sum(i.file_size for i in infos) > ZIP_OPEN_BYTES:
            problems.append('over 30 MB unpacked')
        entries = [i.filename for i in infos if i.filename.rsplit('/', 1)[-1].lower() == 'skill.md']
        if entries != [name + '/SKILL.md']:
            problems.append('needs exactly one SKILL.md, in %s/' % name)
        if len({i.filename.lower() for i in infos}) != len(infos):
            problems.append('two names differ only by case')
        for info in infos:
            pieces = info.filename.split('/')
            if pieces[0] != name or any(p in ('', '..') or p.startswith('.') for p in pieces) or not info.filename.isascii():
                problems.append('unsafe or hidden path ' + info.filename)
            magic = handle.read(info)[:4]
            if info.filename.lower().endswith(ARCHIVE_NAMES) or magic == b'PK\x03\x04' or magic[:2] == b'\x1f\x8b':
                problems.append('archive inside: ' + info.filename)
    if problems:
        raise SystemExit('%s: not uploadable: %s' % (name, '; '.join(problems[:5])))


def make_upload(folder, out, name):
    """Zip the skill; if it has too many files, pack the biggest text folders into volumes."""
    files = sorted(p for p in folder.rglob('*') if p.is_file())
    groups = {}
    for path in files:
        rel = path.relative_to(folder).parts
        if len(rel) > 3 and rel[0] == 'parts':
            groups.setdefault((rel[1], rel[2]), []).append(path)

    with tempfile.TemporaryDirectory() as scratch:
        stage = Path(scratch) / name
        shutil.copytree(folder, stage)
        total, packed = len(files), []
        if total > ZIP_TARGET:
            (stage / 'packs').mkdir()
            volumes = 0
            candidates = sorted(((k, [p for p in v if is_text(p)]) for k, v in groups.items()),
                                key=lambda item: (-len(item[1]), item[0]))
            for (part, sub), members in candidates:
                if total + volumes + 2 <= ZIP_TARGET or len(members) < 2:
                    break
                number, chunk, size = 1, [], 0
                def flush():
                    nonlocal number, chunk, size, volumes
                    (stage / 'packs' / ('%s__%s.%02d.pack.txt' % (part, sub, number))).write_bytes(b''.join(chunk))
                    number, chunk, size, volumes = number + 1, [], 0, volumes + 1
                for path in members:
                    rel = path.relative_to(folder).as_posix()
                    data = path.read_bytes()
                    if chunk and size + len(data) > PACK_VOLUME_BYTES:
                        flush()
                    chunk.append(('=== %d %s\n' % (len(data), rel)).encode('utf-8') + data + b'\n')
                    size += len(data)
                    (stage / rel).unlink()
                flush()
                total -= len(members)
                packed.append((part, sub, len(members)))
            for directory in sorted(stage.rglob('*'), key=lambda p: -len(p.parts)):
                if directory.is_dir() and not any(directory.iterdir()):
                    directory.rmdir()

        if packed:
            (stage / 'unpack.py').write_text(UNPACK, encoding='utf-8')
            listing = ['# Packed folders', ''] + ['- `parts/%s/%s/` (%d files)' % row for row in packed]
            (stage / 'PACKED.md').write_text('\n'.join(listing) + '\n', encoding='utf-8')
            names = ', '.join(sorted({'`%s`' % row[0] for row in packed}))
            with open(stage / 'SKILL.md', 'a', encoding='utf-8') as handle:
                handle.write('\n## Packed files in this copy\n\nTo fit the upload limit, some folders of %s are stored in `packs/` (list in `PACKED.md`). '
                             'Before using one of those parts, run `python3 SKILL_DIR/unpack.py /tmp/%s PART` and work from `/tmp/%s/parts/PART/`.\n' % (names, name, name))
            check = Path(scratch) / 'check'
            subprocess.run([sys.executable, '-I', str(stage / 'unpack.py'), str(check)], check=True, stdout=subprocess.DEVNULL)
            for path in files:
                rel = path.relative_to(folder)
                if rel.parts[0] == 'parts' and sha(check / rel) != sha(path):
                    raise SystemExit('%s: unpacked file differs: %s' % (name, rel))

        staged = sorted(p for p in stage.rglob('*') if p.is_file())
        if len(staged) > ZIP_FILE_LIMIT:
            raise SystemExit('%s: %d files will not fit one upload' % (name, len(staged)))
        (out / 'upload').mkdir(parents=True, exist_ok=True)
        archive = out / 'upload' / (name + '.zip')
        with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as handle:
            for path in staged:
                info = zipfile.ZipInfo(name + '/' + path.relative_to(stage).as_posix(), (2026, 1, 1, 0, 0, 0))
                info.external_attr = (0o755 if path.stat().st_mode & 0o111 else 0o644) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                handle.writestr(info, path.read_bytes())
        check_upload(archive, name)
    return len(files), len(staged), archive.stat().st_size, len(packed)


def main():
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--library', type=Path, default=root / 'library')
    parser.add_argument('--out', type=Path, default=root / 'dist')
    parser.add_argument('--local-parts', type=Path, default=root / 'local-parts')
    parser.add_argument('--only', help='comma-separated skill names')
    parser.add_argument('--replace', action='store_true', help='rebuild an output folder this script made')
    args = parser.parse_args()
    library, out = args.library.expanduser().absolute(), args.out.expanduser().absolute()

    skills = json.loads((root / 'combined/skills.json').read_text())['skills']
    chosen = args.only.split(',') if args.only else list(skills)
    unknown = [c for c in chosen if c not in skills]
    if unknown:
        raise SystemExit('Unknown skill: ' + ', '.join(unknown))
    if not library.is_dir():
        sys.path.insert(0, str(root))
        from prepare_library import prepare
        prepare(root, library)
    if out.exists():
        if not args.replace or not (out / MARKER).is_file():
            raise SystemExit('Output exists; nothing overwritten: %s (use --replace for a folder this script built)' % out)
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / MARKER).write_text('Safe to rebuild with --replace.\n')

    common = (root / 'combined/_common.md').read_text(encoding='utf-8')
    sources = load_sources(root)
    print('%-14s %6s %8s %7s %6s' % ('skill', 'files', 'in zip', 'zip MB', 'packs'))
    for name in chosen:
        folder = build_skill(root, library, out, name, skills[name], common, sources, args.local_parts)
        files, zipped, size, packs = make_upload(folder, out, name)
        print('%-14s %6d %8d %7.1f %6d' % (name, files, zipped, size / 1e6, packs))
    print('Built in %s. Nothing was installed or uploaded.' % out)


if __name__ == '__main__':
    main()
