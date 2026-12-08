# Combined skills: one command per category

Fourteen skills that gather the library's skills by job, so one `/command` does the work of many. [CATALOGUE.md](CATALOGUE.md) lists every skill and the command it lives in.

Each combined skill is:

- **A playbook** (`<name>/SKILL.md`, written for this library): picks one lead for the job, settles the places where the source skills disagree, says when to open each other part, and ends with a check of the finished work.
- **The parts**: the source skills themselves, added at build time. Only the playbooks and the build script are stored here. Other authors' files are fetched from their own repositories at pinned, verified commits, as before.

## Build

From the repository root, with Python 3.9+:

```bash
python3 build_skills.py
```

It prepares `library/` first if you do not have it (that step needs the internet), then writes:

- `dist/claude-code/<name>/`: complete skill folders. Copy the ones you want into `~/.claude/skills/`.
- `dist/upload/<name>.zip`: for the Claude desktop app or claude.ai (Plugins, then Add, then Upload plugin; several zips can be chosen at once), which also makes them available in Chat and Cowork. Skills need code execution turned on. Each zip is kept within the 200-file limit; where a skill is larger, big text folders are packed and the skill unpacks them when needed.

The build stops if a zip would break an upload rule: more than 200 files or 30 MB unpacked, an archive or hidden file inside, more than one SKILL.md, or a bad name or description.

Rebuild with `python3 build_skills.py --replace`. Build one with `--only web-design`.

Private extras that must not be public go in `local-parts/<skill>/<part>/` (ignored by git) and are added at build time. One with the same name as a public part replaces it.

## Change a combined skill

- Rules, routing and wording: edit `<name>/SKILL.md`. `_common.md` holds the rules all fourteen share.
- Add a skill: add one line to `skills.json`, then mention the part by name in that playbook (the build refuses a part that nothing routes to). Decide any conflict with the existing parts in the playbook.

## Know before using

- The MotionSites skill's built-in advertisement is removed in the build.
- Parts with hooks do not run them from inside a combined skill; the playbook says what to run instead.
- Konsiar, Velocitas and Lisaan stay separate. There is no 3D-printing skill in the library yet.
- Built folders contain other authors' work under their own licences (see each `NOTICE.md`). They are for your own use; do not publish them.
