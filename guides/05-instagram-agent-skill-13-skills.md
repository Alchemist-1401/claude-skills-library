# Instagram agent skill (13 skills)

## When to use
Thirteen skills that draft and quality-check Instagram content: reels written off 26 scored hook formulas, viral research that ranks what is working in your niche, a caption linter, a profile scorer, a week planner, and a humanizer that strips AI tells. Nothing gets posted until you say yes.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Run inside Velocitas only, never Konsiar or your personal account. Python supports the local tools; the source says no signup or API key is needed. Start with /ig-reel and supply a verified F1 topic and voice examples. This pack drafts and checks; it does not publish. Rights to F1 footage are not supplied.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
git clone https://github.com/Jakeschincariol/instagram-agent-skill.git
mkdir -p .claude/skills
cp -r instagram-agent-skill/skills/ig-* .claude/skills/
```

Alternative install routes from the author:
- Paste the repo link to Claude Code and ask it to install the skill, then confirm /ig-reel works.
- As a plugin: /plugin marketplace add Jakeschincariol/instagram-agent-skill, then /plugin install instagram-agent.
- Without Claude Code: paste one SKILL.md at the top of a chat. The Python tools are lost; the rest works.

Voice file first: copy templates/voice.md to ~/.claude/instagram/voice.md, or give Claude three of your own reels and say "write my voice.md from these". Every skill reads it.

## What is included here
Pinned-source intake: 24 selected upstream files are fetched by prepare_library.py into library/entries/05-instagram-agent-skill-13-skills/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Author-published limits
- Five small local Python tools ship with the pack (hookscore.py, beats.py, caption.py, humanize.py, detect.py, swipe.py). They run on your text only: no network, no dependencies.
- In the author's own tests the hook scorer catches bad hooks (AUC 0.83) but does not pick winners (AUC 0.56, near a coin flip). Use it to kill weak hooks, then trust your retention graph. Tested on YouTube Shorts hooks, not Reels.

## Source and attribution
Source: https://github.com/Jakeschincariol/instagram-agent-skill
Repository: Jakeschincariol/instagram-agent-skill
Pinned source commit: d03c56bb598be770c60b201f94237e5d1a4268a6
License: MIT. Created 2026-09-13; about 10k stars at check.
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

Updated 28 November 2026 from the author's current README: added the paste/plugin install routes, the voice.md setup step, the five local Python tools, and the author's published hook-scorer limits.
