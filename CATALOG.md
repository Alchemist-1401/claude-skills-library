# Skill catalog and usage guides

75 entries. For local source intake, use README.md and prepare_library.py. Individual usage files are also readable in guides/.


---

# Taste Skill

## When to use
Current skill: design-taste-frontend. Builds company websites with a consistent design system, real product UI, licensed photographs, copy checks and a browser finish gate. Local checks cover 1440, 1024, 820, 768 and 390 pixels. Requires Node 22+ and Chrome, Edge or Chromium; ffmpeg is optional. MIT licensed, no API keys. Sponsorships and optional paid services in the README are not required.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

You previously said Taste Skill was downloaded. Current installation is not checked. The old eqnxinv link is obsolete; use this repository. Start with: "Audit the existing Konsiar project, apply design-taste-frontend, and propose improvements without deploying."

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend
```

## What is included here
Pinned-source intake: 1482 selected upstream files are fetched by prepare_library.py into library/entries/01-taste-skill/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/Leonxlnx/taste-skill
Repository: Leonxlnx/taste-skill
Pinned source commit: f6b76575f949707b4e3c37cd86cb44b0b98643e8
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# MotionSites Web Builder

## When to use
Builds cinematic landing pages: 40 reference designs, 50+ hero videos, 3D cutouts, 55+ motion recipes, and a screenshot-and-fix quality loop. License: MIT for the skill itself; its example prompts and media are (c) MotionSites - fine for building sites, including client work, not for reselling as a collection. A paid Unlimited tier exists but is not needed.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Already in the Nov 6 brief; the Nov 9 reel is a duplicate. Ask: "Audit this landing page, use the free bundled MotionSites material, then screenshot and fix the local preview. No paid library, MCP, account signup or deployment." Python/Playwright/Chromium can support local visual QA; no paid service is needed.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
/plugin marketplace add Motionsites-AI/claude-skill
/plugin install motionsites-web-builder@motionsites
```

## What is included here
Pinned-source intake: 17 selected upstream files are fetched by prepare_library.py into library/entries/02-motionsites-web-builder/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/Motionsites-AI/claude-skill
Repository: Motionsites-AI/claude-skill
Pinned source commit: faa30d512e3973e58675c72101a7ef42ed37ae83
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

Not mirrored (inspect source if required):
- plugins/motionsites-web-builder/skills/motionsites-web-builder/media/sheet-6.jpg
- plugins/motionsites-web-builder/skills/motionsites-web-builder/media/sheet-4.jpg
- plugins/motionsites-web-builder/skills/motionsites-web-builder/media/sheet-2.jpg
- plugins/motionsites-web-builder/skills/motionsites-web-builder/media/sheet-3.jpg
- plugins/motionsites-web-builder/skills/motionsites-web-builder/media/sheet-1.jpg
- plugins/motionsites-web-builder/skills/motionsites-web-builder/media/MEDIA.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/media/sheet-5.jpg
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/asme-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/3d-character-studio.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/INDEX.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/3d-collectible-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/modern-agency.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/mindloop-landing.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/neo-museum.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/prosthetics-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/portfolio-cosmic-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/intelligent-operations.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/email-landing-page.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/halo-usd-landing.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/retro-futurist.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/digital-epoch-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/equilibrium.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/creative-studio.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/stillmind.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/bloom-ai-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/velorah-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/neon-logic.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/digital-experiences.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/immersive-ocean.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/tech-forward.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/agent-wave.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/3d-jack-portfolio-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/mostar-guide.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/aethera-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/prisma-landing.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/intelligence-layer.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/vex-ventures-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/portal-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/aetheris-voyage-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/securify-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/bold-studio.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/interactive-discovery.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/ai-runtime.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/network-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/prompt-hero.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/contact-cybernetic.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/innovation-landing.md
- plugins/motionsites-web-builder/skills/motionsites-web-builder/examples/ai-workflow.md

---

# UI UX Pro Max

## When to use
The free, MIT-licensed repository provides UI styles, typography, color palettes, stack guidance and local design-system search. Python 3 is required; its search scripts use the standard library and make no network calls. A separate Premium product exists and is excluded. Use the open-source Basic version only.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Previously downloaded per your Nov 1 message; current installation is unverified. Run setup inside the intended project. Ask: "Use UI UX Pro Max to audit this dashboard and propose a design system, preserving all working behavior."

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx ui-ux-pro-max-cli init --ai claude
```

## What is included here
Pinned-source intake: 49 selected upstream files are fetched by prepare_library.py into library/entries/03-ui-ux-pro-max/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
Repository: nextlevelbuilder/ui-ux-pro-max-skill
Pinned source commit: 6ae86f61f520d6ca229d2f40e070410638c908c5
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Marketing skills pack (16 skills)

## When to use
MIT licensed marketing, content and pricing skills by Corey Haines. The original five from the Nov 8 cold-email reel are cold-email, sales-enablement, lead-magnets, prospecting and emails (formerly email-sequence). Expanded 17 November 2026 with eleven more matching the business-squads carousel: ai-seo, cro, programmatic-seo, seo-audit, ad-creative, marketing-psychology, social, copywriting, content-strategy, video and pricing.

Use them for writing, planning and reviewing material you supply: emails and follow-ups, sales collateral, lead magnets, prospect qualification, SEO audits and programmatic pages, ad creative, social and video content plans, and pricing reviews. Sending infrastructure, paid data providers and integrations mentioned upstream are not included or required for this draft-only route.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Start with: "Use cold-email to draft only, using these verified prospect facts and this offer. Do not send, buy data, create accounts or connect tools." No Instagram-DM adaptation has been built.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx skills add coreyhaines31/marketingskills --skill cold-email sales-enablement lead-magnets prospecting emails ai-seo cro programmatic-seo seo-audit ad-creative marketing-psychology social copywriting content-strategy video pricing -a claude-code
```

## What is included here
Pinned-source intake: 129 selected upstream files are fetched by prepare_library.py into library/entries/04-marketing-skills-pack-5-skills/upstream/. They are not hosted as loose files in this repository. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.

## Source and attribution
Source: https://github.com/coreyhaines31/marketingskills
Repository: coreyhaines31/marketingskills
Pinned source commit: 73573e94a06a39965978b3fa1f9c1eace8cebc7c (moved forward from 3e729622e3de0c82abdb906190d91f9018045872 during the 17 November 2026 expansion)
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

The eleven added skills correspond by exact name to labels in the osama.ishtiaq.ai business-squads carousel (https://www.instagram.com/p/Dfe3uGciqka/). The post published no links, so this is a verified exact-name match to the authentic public repo, not proof of the creator's precise source.

---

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

---

# Logo Design Skill

## When to use
Logo discovery, concepts, SVG construction, testing and a brand kit after you choose a direction. MIT skill; its Python tools use the standard library. The reference logos remain other people's trademarks, not assets to copy.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from your Oct 22 report, pick 1. No image-generation API is required. This does not mean any proposed Velocitas logo or palette has been approved.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
/plugin marketplace add kaankiziltug/logo-design-skill
/plugin install logo-design@logo-design-skill
```

## What is included here
Pinned-source intake: 1464 selected upstream files are fetched by prepare_library.py into library/entries/06-logo-design-skill/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/kaankiziltug/logo-design-skill
Repository: kaankiziltug/logo-design-skill
Pinned source commit: bbf31e521d765eb6d53242549bbee7c2e5bbd6bc
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Ponytail

## When to use
A coding skill that favors existing components, small changes and necessary code, without dropping tests, error handling or accessibility. MIT; the core works in your existing coding assistant without another paid service.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from your Oct 22 report, pick 5. Treat the report's savings percentage as a test claim, not a promise for your projects. Current optional local dashboard features have their own host/version requirements.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```

## What is included here
Pinned-source intake: 3 selected upstream files are fetched by prepare_library.py into library/entries/07-ponytail/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/DietrichGebert/ponytail
Repository: DietrichGebert/ponytail
Pinned source commit: 96608e078b2d5ea607c5c3b8b5a54d1c1fba6846
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# I Have ADHD

## When to use
Changes answer structure: action first, numbered steps and detail below. It is an output-format skill, not a medical tool. MIT; no separate service or API key is needed.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from the full Oct 22 report. You did not select it in the original five picks; it is included now because this is the full qualifying library, not just that shortlist.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Install the i-have-adhd skill/plugin from https://github.com/ayghri/i-have-adhd, referring to the repository's AGENTS.md for the current installation instructions.
```

## What is included here
Pinned-source intake: 5 selected upstream files are fetched by prepare_library.py into library/entries/08-i-have-adhd/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/ayghri/i-have-adhd
Repository: ayghri/i-have-adhd
Pinned source commit: 1ecea1993b7fce257ffbd686c070948b5e07eda6
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Founder: Pricing Strategy

## When to use
Works through pricing models, tiers, unit economics and competitor prices. MIT skill in the Founder plugin. Planning from your supplied facts and publicly available research does not require a paid data service.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from your Oct 22 report, pick 12. The old commands/pricing-strategy.md link moved; the current plugin is the maintained route. Installing the plugin also exposes other founder skills. Estimates and competitor claims still need sources.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
/plugin marketplace add emotixco/claude-skills-founder
/plugin install founder@emotix

Then use /founder:pricing-strategy
```

## What is included here
Pinned-source intake: 3 selected upstream files are fetched by prepare_library.py into library/entries/09-founder-pricing-strategy/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/emotixco/claude-skills-founder
Repository: emotixco/claude-skills-founder
Pinned source commit: ea6864c05c2f4a3666b9d6c14c550b20f35a04c9
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Caveman: the instruction-only skill

## When to use
Shortens replies while preserving technical facts, exact commands and negations. The standalone skills/caveman/SKILL.md is a free Apache-2.0 instruction file. It does not need the larger Caveman CLI, routing account or cloud service.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from the Oct 22 report. This is an existing upstream module, not a rewritten free substitute. The full current CLI has telemetry and optional cloud routing; those are outside this entry. No token-saving percentage is promised.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Copy the upstream skills/caveman folder into .claude/skills/caveman in the intended project. Keep its SKILL.md unchanged. Use /caveman; use normal mode to turn it off.
```

## What is included here
Pinned-source intake: 6 selected upstream files are fetched by prepare_library.py into library/entries/10-caveman-the-instruction-only-skill/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/JuliusBrussee/caveman/blob/main/skills/caveman/SKILL.md
Repository: JuliusBrussee/caveman
Pinned source commit: 3dc497a7f858c774d6e15b25e8c6120ef3a0eda8
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Apple Design

## When to use
Design and interaction guidance covering motion, typography, feedback, hierarchy and reduced-motion behavior. MIT, instruction-based; no Apple subscription, paid API or special hardware is required to use the guidance.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from the Oct 22 report and the later motion research. This is a community skill based on Apple's design ideas, not an Apple certification or a guarantee of a premium result.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx skills add emilkowalski/skills --skill apple-design
```

## What is included here
Pinned-source intake: 3 selected upstream files are fetched by prepare_library.py into library/entries/11-apple-design/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/emilkowalski/skills/blob/main/skills/apple-design/SKILL.md
Repository: emilkowalski/skills
Pinned source commit: 715c1807e08c497cfd1dc4feb450a2a3300ef2a9
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# LottieFiles Motion Design

## When to use
Motion direction before implementation: timing, easing, choreography, emotional intent, UI patterns and quality checks. MIT, implementation-agnostic instructions; it does not require a paid LottieFiles account.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from your Oct 25 search for motion taste. Mainly written for UI animation. Its principles can guide EffectCraft work, but this is not an EffectCraft controller or a complete reel-production pipeline.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx skills add LottieFiles/motion-design-skill
```

## What is included here
Pinned-source intake: 19 selected upstream files are fetched by prepare_library.py into library/entries/12-lottiefiles-motion-design/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/lottiefiles/motion-design-skill/
Repository: lottiefiles/motion-design-skill
Pinned source commit: f9a8a041b85185ee4881b3471d3415e939aac772
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# ArtCraft controls: EffectCraft, PhotoCraft, DesignCraft

## When to use
Three actual MIT SKILL.md folders teach Claude to operate the free, open-source creative apps you named: motion graphics, image editing and page layout. Each documents local CLI/control surfaces as well as optional local MCP access. No paid hosted MCP or AI-generation API is needed for these local editing workflows.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from Oct 25 and Nov 8. This preserves your PhotoCraft/DesignCraft choices; it does not replace them with browser rendering. The apps are alpha and can fail or lose format fidelity. Confirm the installed app/CLI version and test a small export first. Generative assets are not supplied by these editors.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Clone https://github.com/midasmatterhorn/artcraft-skills. Copy the complete effectcraft, photocraft and designcraft folders into the intended project's .claude/skills directory, preserving their references. Install the matching free ArtCraft apps separately if missing.
```

## What is included here
Pinned-source intake: 17 selected upstream files are fetched by prepare_library.py into library/entries/13-artcraft-controls-effectcraft-photocraft-designcraft/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/midasmatterhorn/artcraft-skills
Repository: midasmatterhorn/artcraft-skills
Pinned source commit: 27567a0df89f5260aadfa7b16aa2e8d14c16dfd5
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Bang Motion

## When to use
A real MIT skill for browser-based motion graphics, explainers and SaaS demos. Its native browser workflow is free; local MP4 export uses Node, Puppeteer and ffmpeg. No paid generator is mandatory.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

From your Nov 5 SaaS-demo reel and Nov 6 follow-up. Keep one copy only: plugin or manual folder. Optional After Effects/image/video MCP routes are not included in the free workflow. Asset and music rights remain your responsibility.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
/plugin marketplace add bangtutorial/bang-motion
/plugin install bang-motion@bang-motion
```

## What is included here
Pinned-source intake: 31 selected upstream files are fetched by prepare_library.py into library/entries/14-bang-motion/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/bangtutorial/bang-motion
Repository: bangtutorial/bang-motion
Pinned source commit: c1aa65e921c970d858705fcb4a53a8294d1a4131
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Charlie Hills motion-graphics skills

## When to use
Native skills for brand intake, launch videos, reels, animated charts, loops, explainers and motion briefs. MIT; the source states no API key is needed. Local exports use HyperFrames or Chrome plus ffmpeg. This produces animation as code, not through EffectCraft.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from Oct 25 motion research. The current repo has 15 skills; model-showdown is outside this entry's free scope because it depends on access to other models. Its recommendation of a particular Claude model still uses your existing allowance, not free extra Claude capacity.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx skills add charlie947/motion-graphics-skills

Select the workflows you need. Leave model-showdown unselected unless you already have every model account it needs.
```

## What is included here
Pinned-source intake: 18 selected upstream files are fetched by prepare_library.py into library/entries/15-charlie-hills-motion-graphics-skills/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/charlie947/motion-graphics-skills
Repository: charlie947/motion-graphics-skills
Pinned source commit: 229022ebca76972e119e36ada23a1648d51665ab
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Claude Motion: motion-design

## When to use
Concrete motion-design guidance for typography, pacing, easing, transitions and reading holds. The upstream .claude/skills/motion-design folder is an actual MIT skill, not just an animation library.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from Oct 25. Written for Remotion, not EffectCraft; do not pretend its code is interchangeable. Rendering is free for individual/small-team Remotion users under the eligibility rule in entry 18. No paid rendering cloud is included.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Clone https://github.com/whaleyxbt/claude-motion. Copy its complete .claude/skills/motion-design folder to the intended project's .claude/skills/motion-design, keeping any referenced files.
```

## What is included here
Pinned-source intake: 3 selected upstream files are fetched by prepare_library.py into library/entries/16-claude-motion-motion-design/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/whaleyxbt/claude-motion/blob/main/.claude/skills/motion-design/SKILL.md
Repository: whaleyxbt/claude-motion
Pinned source commit: 6f80380b91858dad66524a5b34e027dad656d538
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# LobzyJay: motion direction and critique

## When to use
The native motion-design and motion-design-critique skills cover design principles, composition, easing and review. MIT and usable as guidance without a paid application. They are the taste layer from the After Effects research, not a promise that After Effects itself is free.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from Oct 25. The repository now redirects to motion-design-with-claude-and-codex. The aftereffects-motion controller and its paid application are excluded; Blender's separate controller/MCP setup is not part of this entry. The exact Instagram creator you remembered was never identified.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Clone https://github.com/LobzyJay/motion-design-with-claude-and-codex. Copy only skills/motion-design and skills/motion-design-critique into the intended project's .claude/skills directory.
```

## What is included here
Pinned-source intake: 12 selected upstream files are fetched by prepare_library.py into library/entries/17-lobzyjay-motion-direction-and-critique/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/LobzyJay/motion-design-with-claude
Repository: LobzyJay/motion-design-with-claude-and-codex
Pinned source commit: a4d48c55ccb54a3b8bc4e100e34f6dcaca3bbfea
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Remotion best practices

## When to use
The official skills repository teaches code-driven video work. Local Remotion rendering is free for an individual, or an organization/team with at most 3 people, including commercial work. No signup or paid cloud rendering is required for that eligible local route.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

From the Oct 22 report and later ad-toolkit research. This is conditional free licensing, not a universal free license: recheck the entire organization's headcount before using it after growth or inside a larger client organization. License terms: https://www.remotion.dev/docs/license/faq

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx skills add remotion-dev/skills
```

## What is included here
Pinned-source intake: 0 selected upstream files are fetched by prepare_library.py into library/entries/18-remotion-best-practices/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.

No standalone redistribution license found in the source checkout; official setup remains source-linked.

## Source and attribution
Source: https://www.remotion.dev/docs/ai/skills
Repository: remotion-dev/skills
Pinned source commit: 1fc074b74b95cfecf7b1e419132f2cfe23dafebe
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Real SFX

## When to use
An actual Claude Code skill for placing recorded sound effects against video cues while retaining music and voice. Scripts are MIT; the bundled 78 UI sounds are CC0. Python 3.9+ and ffmpeg are local requirements. A separate paid sound library is not required to start.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

From the Nov 7 sound-design reel. This was previously left unverified; the linked source README now confirms the script and sound licenses. The small bundled pack does not supply every whoosh, hit or music track. Check licenses for any additional sound. A quiet gap is better than unlicensed audio.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Download the free real-sfx.skill package from the source page, or copy the complete real-sfx folder from the linked Clipwing repository into .claude/skills/real-sfx. Point it to your licensed sounds, or start with the bundled UI cues.
```

## What is included here
Pinned-source intake: 0 selected upstream files are fetched by prepare_library.py into library/entries/19-real-sfx/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.

Use official .skill download; sound/script redistribution terms stay with that source.

## Source and attribution
Source: https://clipwing.pro/skills/real-sfx
Repository: Not applicable
Pinned source commit: Not applicable
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# earshot: audio review and real-sound skills

## When to use
The repository includes actual earshot and real-sound SKILL.md folders, alongside its local CPU audio tools. MIT; the core CLI can measure, compare, review and make sound without a paid API. Initial open-model downloads are about 1.1 GB.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

From the Nov 7 sound-design reel. Use the documented local CLI or Python route; local MCP is optional. Do not use the optional earshot llm/Gemini upload feature. Real-sound still needs owned or free-licensed recordings and music, not a paid library.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
uv tool install "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot"
earshot doctor --fetch

Also copy the repository's complete skills/earshot and skills/real-sound folders into the intended project's .claude/skills directory.
```

## What is included here
Pinned-source intake: 36 selected upstream files are fetched by prepare_library.py into library/entries/20-earshot-audio-review-and-real-sound-skills/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/Leonxlnx/earshot
Repository: Leonxlnx/earshot
Pinned source commit: 4ac3d2ac2b151e1c23376f9ce7f3047a17050013
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Claude Watch: no-Whisper mode

## When to use
A real MIT /watch skill that extracts scene frames and native captions from public videos or local files. The upstream --no-whisper option disables paid transcription. yt-dlp and ffmpeg are the local requirements.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from the Oct 22 report. This is its documented free mode, not a custom rewrite. Without captions, it becomes frames-only and cannot claim to know the spoken content. It does not solve Instagram login walls. Native captions may also be wrong.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
/plugin marketplace add taoufik123-collab/claude-watch
/plugin install watch@claude-watch

Use /watch with --no-whisper. Do not set Groq/OpenAI transcription keys.
```

## What is included here
Pinned-source intake: 21 selected upstream files are fetched by prepare_library.py into library/entries/21-claude-watch-no-whisper-mode/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/taoufik123-collab/claude-watch
Repository: taoufik123-collab/claude-watch
Pinned source commit: 7711231e4c47e5d4e06bcf5326c4abf5b70ab4a9
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Brag

## When to use
Turns a project into a launch video and share copy. The current MIT skill supports a local Node/ffmpeg/HyperFrames workflow; voiceover is optional and off by default. The hosted letsbrag.app service is separate and is not part of this entry.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from the Oct 22 report. That report's historical per-run cost is not the current local skill's price. The upstream now also includes brag-slim for its named Claude model. No paid image/video generation service is needed for the documented local workflow.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
/plugin marketplace add latent-spaces/brag
/plugin install brag@brag
```

## What is included here
Pinned-source intake: 26 selected upstream files are fetched by prepare_library.py into library/entries/22-brag/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/latent-spaces/brag
Repository: latent-spaces/brag
Pinned source commit: 669ab9286aa28b6c3ee30e75f181ee74319d012a
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Agent Reach: public-reading scope

## When to use
The repository contains a real agent-reach SKILL.md plus a local retrieval toolkit, under MIT. Its documented default public channels include web, GitHub, V2EX, YouTube metadata/search/captions and Bilibili public content without a paid API key.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Your Oct 22 pick 9. This is not an offline skill or a guarantee of social-site access. Optional logged-in channels can copy browser sessions and risk account restrictions; they are outside this entry's scope. YouTube speech transcription needs a provider key and is excluded. No browser/account setup has been performed.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Give Claude the official install guide from https://github.com/Panniantong/Agent-Reach and review the proposed local setup. Use only its default public-reading channels; do not add transcription keys, paid proxies or paid fallback services.
```

## What is included here
Pinned-source intake: 7 selected upstream files are fetched by prepare_library.py into library/entries/23-agent-reach-public-reading-scope/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/Panniantong/agent-reach
Repository: Panniantong/agent-reach
Pinned source commit: c70ae6da5d39bc90e09ad2ae0575ccc89f31e284
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Lisaan-al-Dawat Companion

## When to use
Your supplied ZIP is a real skill bundle: SKILL.md, writing/register guides, an unofficial Qamoos, page-marked textbook text and a standard-library dictionary lookup tool. It works locally without a paid API. It is a study aid, not an official grammar or proof of fluency.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

The exact 3,568-byte SKILL.md is preserved below, unchanged. The original ZIP itself could not be recovered for rehosting here; this text alone is not the complete package. Personal study/assistant setup only. The restricted Al-Kanz font is not included or required for plain-text use. Do not redistribute the corpus or assume font rights.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Use your original lisaan-al-dawat-companion.zip from Oct 28. Unzip it and copy the complete folder to ~/.claude/skills/lisaan-al-dawat/ so SKILL.md is directly inside that folder. Keep reference, dictionary, corpus and tools beside it.
```

## What is included here
Pinned-source intake: 0 selected upstream files are fetched by prepare_library.py into library/entries/24-lisaan-al-dawat-companion/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: Original user-requested authored skill
Repository: Not applicable
Pinned source commit: Not applicable
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

Incomplete: SKILL.md alone cannot replace the unavailable dictionary, corpus, reference files and helper tools. Do not activate this incomplete copy. Use the original Lisaan ZIP.

---

# Konsiar motion-reels v2

## When to use
The original custom project skill plus its five reference files, recovered unchanged. It covers hooks, storyboard, motion, sound, real product proof and export checks. Its original tool choices are preserved; the documented local Bang Motion/EffectCraft routes are free. It is private project guidance, not a third-party plugin.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

v1 is superseded by this v2, not duplicated. The two Nov 6 screen recordings were analyzed without audio; their exact correspondence to the two Reel URLs remains unconfirmed. This is not the pending PhotoCraft/DesignCraft/Zernio autopublishing adaptation, and none of those choices has been replaced.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Copy the original files below to their marked paths in the Konsiar project only. Start a fresh Claude Code session. Do not install the retired Velocitas version alongside its newer Instagram pack.
```

## What is included here
Pinned-source intake: 0 selected upstream files are fetched by prepare_library.py into library/entries/25-konsiar-motion-reels-v2/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: Original user-requested authored skill
Repository: Not applicable
Pinned source commit: Not applicable
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# REA: reverse-engineer-anything

## When to use
The repository includes a real MIT reverse-engineer-anything skill and a local analysis toolkit. Static JavaScript analysis needs no native analysis engine; Ghidra is an available free native-analysis path. Neither route requires a paid model API or a paid hosted MCP service beyond your existing assistant.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Recovered from the Oct 22 report. Not a skill-only install: its documented setup registers a local MCP server. Paid analysis engines are optional, not part of this entry. Use it only on software you are authorized to inspect; MIT licensing does not grant rights over someone else's app.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx rea-agents setup

Review the local server and skill configuration changes before approving. Use static JavaScript analysis, or a separately verified free Ghidra setup; never choose a Hopper/IDA trial or paid license as a hidden dependency.
```

## What is included here
Pinned-source intake: 12 selected upstream files are fetched by prepare_library.py into library/entries/26-rea-reverse-engineer-anything/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/morluto/rea
Repository: morluto/rea
Pinned source commit: dcdae135435eb9c3c56e5e50116ab5da812a5409
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Velocitas Triple Hook - original adaptation

## When to use
A focused, instruction-only skill for F1 openings: immediate context, a curiosity lean and a supported contrarian snapback, followed by an actual payoff. It complements the existing reel/Instagram skills rather than replacing the production workflow. Includes original illustrative F1 examples and a carousel adaptation. No mandatory API, MCP service, trial, credits or additional software. Existing Claude access and allowance still apply.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Authored on 9 Nov at your request, after inspecting the full 2:14 Kallaway reel. This is our original adaptation, not a creator-supplied skill or his separate gated training. Rejects unsupported scientific/guaranteed-growth claims, forced reversals, fake analytics and unverified race facts. Keeps no-black-background and current project boundaries. No posting or automatic cadence authorized.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Open the complete skill disclosure below. Copy all text and save it as .claude/skills/velocitas-triple-hook/SKILL.md inside Velocitas only. All examples and source notes are inline, so no ZIP is required. Compare and back up any existing folder first; do not overwrite velocitas-reels or the Instagram pack. Nothing is installed by this page.
```

## What is included here
Pinned-source intake: 0 selected upstream files are fetched by prepare_library.py into library/entries/27-velocitas-triple-hook-original-adaptation/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://www.instagram.com/reel/De_5mQ0R8PE/
Repository: Not applicable
Pinned source commit: Not applicable
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Content Principles by Remy Gaskell

## When to use
A creator-published, instruction-only Claude skill for writing or reviewing short-form scripts, hooks and social posts. Covers one specific viewer, value versus time cost, line-by-line progression, curiosity loops, concrete detail, simple explanations, early payoff, removing fluff, objections and visual rhythm. No scripts, MCP, API keys, credits, signup or paid add-ons are required. Existing Claude access and allowance still apply.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

From your 9 Nov aiwithremy reel. The full 1:01 audio and visuals were inspected; its title, author and methods match this public repository. Distinct from entry 27: broader script reasoning, not another copy of Triple Hook. Use principles as flexible guidance, as the source itself says. The creator reports 500+ research hours, 1.8M views and 12,000 additional followers; no causal evaluation or independently verified analytics was supplied. The repository has no explicit license file at review, so link to the original rather than rehost its full text or imply redistribution rights. Public download requires no keyword comment or DM. Martin Wang companion added 9 Nov: the overlapping hook/message ideas are consolidated here, not counted as another entry. Open the original adaptation below for an experience-first message audit; the Remy source remains linked and unchanged.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Open the original repository below. Copy its content-principles folder into .claude/skills/ inside the intended project, so content-principles/SKILL.md is present. Review it first and back up any existing folder. For Velocitas, use only that project, not your personal account. Nothing is installed by this page.

Try: Use content-principles to review this verified F1 script for a beginner viewer. Improve its reasoning and payoff without forcing a template. Do not invent race facts, statistics or growth claims; do not post.

Optional Martin Wang companion: open the original message-audit disclosure, copy all text and save as .claude/skills/content-message-audit/SKILL.md inside the intended project. Review and back up an existing folder first. This is our adaptation, separate from Remy's source. Do not post or install automatically.
```

## What is included here
Pinned-source intake: 0 selected upstream files are fetched by prepare_library.py into library/entries/28-content-principles-by-remy-gaskell/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.

No redistribution license found for Remy source. The authored message-audit companion is included separately.

## Source and attribution
Source: https://github.com/aiwithremy/content-principles
Repository: aiwithremy/content-principles
Pinned source commit: 18f96703c98763b9c3bd647a46f2e031bda4a29d
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Cloudflare Security Audit

## When to use
MIT-licensed skill for a six-phase security review: reconnaissance, coverage-led hunting, validation, structured findings, independent verification and reporting. Requires a coding agent with parallel workers, Node.js and an OS-enforced sandbox for running target-controlled code. No mandatory paid API or MCP. Existing model usage still applies.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Only audit code you own or are authorized to test. Without required isolation, keep execution-dependent findings unresolved. Never treat a clean AI audit as proof of security. Same repository identified in your earlier FORTRESS reel, now listed once.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit
```

## What is included here
Pinned-source intake: 22 selected upstream files are fetched by prepare_library.py into library/entries/29-cloudflare-security-audit/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/cloudflare/security-audit-skill
Repository: cloudflare/security-audit-skill
Pinned source commit: c1c8a8c1471069fb0e188eeaff69b8e8db6564a8
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Matt Pocock: reviewed engineering skills

## When to use
MIT-licensed instruction skills. Reviewed subset: tdd, codebase-design, grilling and its grill-me entry point. TDD tests agreed public interfaces one slice at a time; codebase-design supplies module/interface vocabulary; grilling stress-tests decisions. Uses existing project tools and coding-agent allowance, without a required external API or MCP.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

The reel names a repository, not one skill. Only this reviewed subset is included; the remaining pack is not blanket-certified free or appropriate. TDD requires agreement on test seams; grilling stops for your decisions. Preserve your existing workflow.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Download https://github.com/mattpocock/skills into a separate reference folder. Copy only skills/engineering/tdd, skills/engineering/codebase-design, skills/productivity/grilling and skills/productivity/grill-me, with their reference files, into this project’s .claude/skills/. Do not install the whole plugin as a second copy.
```

## What is included here
Pinned-source intake: 14 selected upstream files are fetched by prepare_library.py into library/entries/30-matt-pocock-reviewed-engineering-skills/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/mattpocock/skills
Repository: mattpocock/skills
Pinned source commit: 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Impeccable

## When to use
Apache-2.0 design skill for improving existing interfaces: critique, accessibility/responsive audits, polish and local deterministic checks. Its local engine does not require a model API key. Node is needed for the installer; the engine binary ships with the skill or downloads once. Uses your existing coding model.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Choose this for an existing interface, not as permission to redesign everything. Overlaps the design purpose of Taste Skill, Hallmark and UI UX Pro Max, but is a distinct source. Pick one lead design skill rather than issuing conflicting design systems.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx impeccable install
Choose project scope and your actual coding tool. Review the optional hook before enabling it; do not change global settings without approval.
```

## What is included here
Pinned-source intake: 61 selected upstream files are fetched by prepare_library.py into library/entries/31-impeccable/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/pbakaus/impeccable
Repository: pbakaus/impeccable
Pinned source commit: c1e0e5492fbb524f5df84d635ecfae7dc438ec45
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Everything Claude Code: coding-standards only

## When to use
MIT-licensed local coding-standards skill reviewed for naming, readability, error handling, TypeScript/React examples and maintainability. Use as instruction-only code review, with your existing model. Its illustrative API/database examples do not require buying those services.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Upstream is now named ECC and contains much more than skills. Only coding-standards is verified and included here. Pro/private-repo services, external API/MCP integrations, extra model providers and the rest of the pack are outside this free core. Simplicity overlaps Ponytail; no duplicate Ponytail text is copied.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Download the repository from the source link. Copy only skills/coding-standards/ into this project’s .claude/skills/coding-standards/. Read SKILL.md and use it to review supplied code. Do not run the full installer or enable hooks/MCPs.
```

## What is included here
Pinned-source intake: 3 selected upstream files are fetched by prepare_library.py into library/entries/32-everything-claude-code-coding-standards-only/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/affaan-m/everything-claude-code
Repository: affaan-m/everything-claude-code
Pinned source commit: d2ef2680594f9a17526a6e1a2e18b3d242c5d17b
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Anatomy

## When to use
MIT-licensed agent skill that builds interactive isometric explanations of machines and systems in SVG, with optional WebGL and 3D effects. Node 20.10+ and Chrome/Chromium support building and visual checks. Core kit uses Node built-ins, with no API key or npm dependency; React 18+ is needed only for React output.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Project-local install, not global. Useful for technical explainers, not a general chart library. Accurate dimensions and relationships need sources; attractive geometry is not evidence the explanation is correct.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx skills add wheresryan22/anatomy -a claude-code
```

## What is included here
Pinned-source intake: 132 selected upstream files are fetched by prepare_library.py into library/entries/33-anatomy/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/wheresryan22/anatomy
Repository: wheresryan22/anatomy
Pinned source commit: 1482e8469b0a9e0d8cc18ea2740a01423d29ae80
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Hallmark

## When to use
MIT-licensed design skill with theme directions, original page composition and anti-generic-design checks. Node 18+ supports installation; browser checks need local puppeteer-core and Chrome. Static checks alone do not verify the finished page. No mandatory paid API or hosted MCP in this scope.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Distinct source, with overlap in design goals. Do not stack it with other design systems blindly. Use audit for review; redesign an existing site only when you request that. Use bundled/openly licensed imagery and retain required photo credits, not a paid image service.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
npx skills add nutlope/hallmark
For full local browser checks, install puppeteer-core in the intended development environment and provide Chrome. Read upstream setup before running its checker.
```

## What is included here
Pinned-source intake: 139 selected upstream files are fetched by prepare_library.py into library/entries/34-hallmark/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/Nutlope/hallmark
Repository: Nutlope/hallmark
Pinned source commit: 04977e15f3dfd6ee4b74c887dac3eb52665d6c92
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Addy Osmani: source-driven development

## When to use
MIT-licensed source-driven-development skill. Checks the project's framework versions, reads the relevant official documentation, follows current patterns and cites sources. This reviewed instruction-only scope needs no paid API or MCP. Existing web-reading access is required for fresh documentation.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Distinct source, with overlap in coding discipline. This entry is only source-driven-development, not all 25 skills, browser DevTools MCP, model-routing, deployment or the full plugin. Use it to verify choices inside the intended project; it does not authorize changing outreach or shipping anything.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Copy skills/source-driven-development/SKILL.md from the source repository into .claude/skills/source-driven-development/SKILL.md in the intended project. Review any referenced companion skills before adding them. Do not install the whole plugin for this subset.
```

## What is included here
Pinned-source intake: 3 selected upstream files are fetched by prepare_library.py into library/entries/35-addy-osmani-source-driven-development/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/addyosmani/agent-skills/
Repository: addyosmani/agent-skills
Pinned source commit: 301b02b12bff98e4688e6984af6556802322bbde
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Graphify: local code-only skill

## When to use
Apache-2.0 project with a real /graphify skill and a local Python toolkit. Builds a queryable code relationship graph using deterministic tree-sitter parsing. Python 3.10+ and uv or pipx are needed. The reviewed free route is code-only with all LLM backends disabled; no API key, cloud trial or MCP is needed.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Not an instruction-only install: it adds the local graphifyy CLI, a project skill, supporting references and assistant configuration. Review those project changes first. Graphify Cloud and its trial are excluded. Semantic docs/media extraction, API providers, automatic hooks and integrations are outside this entry. Vendor token-saving claims are not independently verified.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Documented local route, not executed:
uv tool install graphifyy
graphify install --project
GRAPHIFY_BACKEND=none graphify extract . --code-only
Query the resulting local graph with graphify query, graphify path or graphify explain. Keep the code-only and backend=none limits when asking Claude to use /graphify. Read upstream CLI help before running.
```

## What is included here
Pinned-source intake: 13 selected upstream files are fetched by prepare_library.py into library/entries/36-graphify-local-code-only-skill/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/Graphify-Labs/graphify
Repository: Graphify-Labs/graphify
Pinned source commit: 35d1d2038b9e9d470f117bf8f2473d415b5f5358
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Karpathy-inspired coding guidelines

## When to use
The repository includes an actual karpathy-guidelines/SKILL.md, not only CLAUDE.md. MIT, instruction-only: surface assumptions, avoid unnecessary abstractions, make surgical changes and define verifiable success criteria. No mandatory API, MCP, signup or extra software.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Community guidelines derived from Andrej Karpathy's observations, not an official Karpathy product or endorsement. Overlaps Ponytail and existing engineering skills in purpose, but is a distinct source. Choose one lead workflow instead of stacking competing rules. Never overwrite a project's existing CLAUDE.md blindly.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Copy skills/karpathy-guidelines/SKILL.md from the repository into .claude/skills/karpathy-guidelines/SKILL.md in the intended project. Preserve existing project instructions. No full plugin or global install is needed for this scope.
```

## What is included here
Pinned-source intake: 2 selected upstream files are fetched by prepare_library.py into library/entries/37-karpathy-inspired-coding-guidelines/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/multica-ai/andrej-karpathy-skills
Repository: multica-ai/andrej-karpathy-skills
Pinned source commit: 2c606141936f1eeef17fa3043a72095b4765b9c2
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Anthropic: frontend design and webapp testing

## When to use
Reviewed two Apache-2.0 skills: frontend-design for deliberate visual choices and webapp-testing for local browser checks. Frontend design is instruction-only; webapp testing uses Python, Playwright and a locally installed Chromium browser, plus its bundled helper scripts. No mandatory paid API, hosted MCP or stock-asset service.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Official Anthropic repository, but its examples are educational and need testing in your own environment. This entry does not approve the entire pack, claude-api, MCP builder, paid Claude plan upgrades or any purchase. Frontend-design overlaps the design sources already here: use one lead design system and redesign only when requested.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Copy the complete skills/frontend-design and skills/webapp-testing folders, including LICENSE.txt, scripts and examples, into .claude/skills/ in the intended project. For local browser testing install the free Python Playwright package and Chromium as upstream documents. Review scripts and run their --help before use. Do not install example-skills wholesale for this subset.
```

## What is included here
Pinned-source intake: 10 selected upstream files are fetched by prepare_library.py into library/entries/38-anthropic-frontend-design-and-webapp-testing/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/anthropics/skills
Repository: anthropics/skills
Pinned source commit: 2c5958ecac7cee2b583967a2c4981d0f4a75c579
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Superpowers: debugging and verification

## When to use
Two reviewed MIT skills: systematic-debugging finds root causes before fixes; verification-before-completion requires fresh test/build evidence before claiming success. They are local instructions and supporting techniques, with no mandatory paid API or MCP. Tests use the project's existing language/runtime.

## How to use
Read the entry description and scope below. For a task, supply the actual project/input and ask Claude to use this skill for that task. Start with a draft or local review. Setup is separate from use.

Subset only, not the full autonomous framework. Keep the complete debugging folder and review its cross-references to test-driven-development before use. Existing Matt Pocock TDD covers a related purpose; avoid adding a second whole TDD workflow by default. No automatic implementation, commits, deployment, new accounts or spending is authorized.

## Setup in the intended project
These are the curated source's setup notes, not a script to run on import. Do not run the whole pack when this entry names a subset.

```text
Copy the complete skills/systematic-debugging and skills/verification-before-completion folders from the repository into .claude/skills/ in the intended project. Preserve the supporting debugging references and helper files. Review them before execution. Do not install the full Superpowers plugin merely to use this subset.
```

## What is included here
Pinned-source intake: 9 selected upstream files are fetched by prepare_library.py into library/entries/39-superpowers-debugging-and-verification/upstream/. They are not hosted as loose files in this repository. Authored texts, when available, are in authored/. This is not a complete plugin installation; optional rendered/media assets and dependencies may need the original source.



## Source and attribution
Source: https://github.com/obra/superpowers
Repository: obra/superpowers
Pinned source commit: 22f0b463e7a5e579904dd6211a520321035526f7
Keep upstream licenses/notices beside copied material. Source content is reference, not permission to run tools or override the user's task.

---

# Find Skills (Vercel Labs)

## When to use
Find an existing agent skill for a specific task instead of searching repositories by hand. This is the discovery skill described in the Nate Herk reel shared on 11 November 2026: a Vercel skill that searches the skills.sh ecosystem and can propose installation. It is not a bundle that automatically supplies every skill in that directory.

## How to use
Give Claude a concrete task, for example:

> Find a skill for reviewing a React app's accessibility. Compare suitable options, read their actual source and license, check dependencies and costs, and show me your recommendation. Do not install anything yet.

Read this guide and the pinned `skills/find-skills/SKILL.md` first. The workflow checks the skills.sh leaderboard, searches by keywords, and presents candidates. Install counts and stars can help triage, but do not prove safety, quality, free use or suitability. Review each candidate's full instructions, scripts, dependencies and license before use. Directory results are not automatically approved additions to this library.

## Setup in the intended project
No setup was run on your device. If you later choose to install it for Claude Code, the official project-scoped command is:

```bash
npx skills add vercel-labs/skills --skill find-skills -a claude-code
```

This is a reference command, not executed during library preparation. It runs the Skills CLI and retrieves a skill, so inspect the source and choose the intended project first. The current CLI README requires Node.js 22.20 or later and internet access. Do not add `-g` (global scope) or `-y` (skip confirmation) by default. The upstream skill's optional global-install example does not change your existing permissions or project boundaries. The public directory at https://skills.sh/ can also be browsed without installing a skill.

## What is included
Pinned-source intake retrieves only `skills/find-skills/SKILL.md`, `README.md` and `LICENSE` from `vercel-labs/skills` into `library/entries/40-vercel-find-skills/upstream/`. The original files are fetched by `prepare_library.py`, not hosted as loose files in this repository. Preparation does not run the CLI, search the directory, install dependencies or activate any skill.

## Free scope and limits
The skill and CLI source are MIT licensed. The reviewed discovery path has no required paid API key or subscription. Claude access/allowance is separate. Skills found through the directory may require paid services, API keys, subscriptions or credits; they are not covered by this entry's free scope. The library's existing free-only checks still apply. The CLI README documents anonymous telemetry and security-audit requests; `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` disables both. No telemetry setting was changed here.

The reel's directory size and install totals are promotional figures, not verified requirements or guarantees. Finding this skill does not give Claude new permissions or make a private repository readable from a link alone.

## Source and provenance
- Original skill: https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md
- Repository and MIT license: https://github.com/vercel-labs/skills/
- Official Vercel documentation: https://vercel.com/docs/agent-resources/skills
- Directory: https://skills.sh/
- User-shared reel: https://www.instagram.com/reel/Dfm3zUdHNBs/
- Reviewed commit: `e781cb4d07433dfe1d19e924ed45cc61738c55ec`
- Checked: 11 November 2026. This is a new entry, not a duplicate of the existing design or marketing skills.

---

# Seven psychology rules for selling

## When to use
A compact lens for writing or reviewing sales copy, DMs, pitches, objections and follow-ups. This is a new reel-derived authored skill, separate from the broader marketing pack, outreach project reference and content-message audit. It is not a claim that seven rules explain every buyer.

## How to use
Read `authored/seven-psychology-rules-selling/SKILL.md`, then give Claude the actual draft or task and any confirmed audience/offer facts. For example:

> Use seven-psychology-rules-selling to review this pitch. Suggest the smallest useful edit. Treat the seven ideas as hypotheses, preserve the actual offer and existing follow-up cadence, and do not invent facts or send anything.

Use it as a lens, not a rigid script. Take stated budgets, objections and refusals at face value. Proof, trials and guarantees must already be real, available and authorized. Existing sending approval scope remains unchanged.

## Setup and local intake
The complete authored skill is a normal Markdown file in `authored/seven-psychology-rules-selling/SKILL.md`. No upstream installer, account, dependency, API key or paid service is required to read or apply it. Existing Claude access/allowance is separate.

The standard `prepare_library.py` intake copies this guide and the authored skill into one new library folder with checksum verification. It does not activate skills or alter any project, outreach cadence, price or sending permission. To use it, point Claude to the file for the current task. Any later installation into a project's skill folder is a separate choice.

## Source and scope
Paraphrased from the user-shared reel "7 Psychology rules for selling anything to anyone" by @builtformoresis: https://www.instagram.com/reel/DcoEwqwRTcU/

These are one creator's rules of thumb, not established universal buyer facts. The recovered reel supplied no study citations; the creator's income claim is not used as evidence. The skill preserves attribution and does not reproduce the video, transcript or promotional income claims. No license for the original video is asserted. Only the newly authored paraphrase is included here; no external download is needed.

Checked: 11 November 2026. No manipulation, fake urgency, invented scarcity, exaggerated pain or new promises. A refusal or opt-out ends the pitch.

---

# Claude SEO (free core)

## When to use
Audit technical SEO, content, structured data, sitemaps and page quality for a specific website. This is `AgriciDaniel/claude-seo`, the first project shown in the user-shared reel. It overlaps with the existing marketing pack's SEO audit, but is a separate specialist project, not a duplicate copy of that skill.

## How to use
Read the pinned `skills/seo/SKILL.md` and the relevant sub-skill. Start with a single page and request evidence, not a blanket rewrite:

> Review this page for technical SEO, content and schema using Claude SEO's free core. Show observed issues, distinguish measured results from estimates, and rank a small set of fixes. Do not deploy changes or connect any service.

If separately installed and configured in Claude Code, `/seo page <url>` is the single-page entry point; `/seo audit <url>` is the broader audit. The library itself does not create these commands.

## Setup and source intake
`prepare_library.py` retrieves selected audit skill Markdown, root README/license/privacy/security notes at commit `cca7e4a267991aca880efade1fd12e8498caf2ce` into `library/entries/42-claude-seo-free-core/upstream/`. These are reference instructions, not a runnable plugin installation. Scripts, runtime, agents, media, paid extensions and some referenced supporting files are not included. Use the original source for a complete setup if later approved; do not run the whole pack just because it appears in the upstream README.

The upstream public plugin setup is `/plugin marketplace add AgriciDaniel/claude-seo`, then `/plugin install claude-seo@agricidaniel-claude-seo`. `/seo setup` is a separate dependency/browser setup action. These are reference commands, not run here. Current requirements: Claude Code 1.0.33+ and Python 3.11-3.14; browser checks need its separate Chromium runtime. Existing Claude access/allowance is separate.

## Free scope and limits
The public source is MIT licensed; the README says the core works without API keys. Only no-key core audit guidance is reviewed here. Private Pro versions, DataForSEO, Firecrawl, Ahrefs, SE Ranking, Profound, image generation and other paid/API-dependent extensions are outside this entry. Google and backlink API integrations are not enabled or included as ready-to-use paths.

Without field data, lab estimates are not real-user Core Web Vitals and page inspection does not prove indexing. A scan is not a ranking or revenue guarantee. Audited content is processed through the Claude session; consult the source privacy note before supplying private pages. An audit does not authorize account connections, publication or site changes.

## Sources
- Original repository, README and MIT license: https://github.com/AgriciDaniel/claude-seo/
- User-shared reel: https://www.instagram.com/reel/DfioPDmHCCs/
- Checked: 11 November 2026. Reel star counts, timings and claims that all four tools must be installed are not adopted as facts.


---

# GEO SEO Claude (audit scope)

## When to use
Review a site's AI-search readiness: crawler access, answer clarity, content structure and schema. This is `zubair-trabzada/geo-seo-claude`, the second repository shown in the user-shared reel. It is separate from Claude SEO, though their GEO and technical checks overlap; choose the smallest relevant skill rather than run both automatically.

## How to use
Read `geo/SKILL.md` and the relevant audit sub-skill, then supply an actual page or URL:

> Check this page's AI-search readiness with GEO SEO Claude. Explain crawler-access and content issues with evidence. Treat citability scores as heuristics, not proof ChatGPT, Perplexity or Google will cite it. Suggest a few fixes without deploying anything.

After a separately approved full installation, `/geo quick <url>`, `/geo crawlers <url>` and `/geo citability <url>` are focused entry points; `/geo audit <url>` is broader. The library does not register those commands.

## Setup and source intake
`prepare_library.py` fetches selected audit skill Markdown plus README, MIT license and dependency list at commit `989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c` into `library/entries/43-geo-seo-claude-audit/upstream/`. This is an audit-reference subset, not a runnable installation. Scripts, agents, report templates/media, prospect CRM, proposals, monthly tracking and auto-update skills are not supplied. Some upstream instructions still refer to those omitted files; retrieve a needed dependency from the pinned original source only after deciding on setup.

The source requires Claude Code, Git and Python 3.10+; its installer creates a virtual environment under `~/.claude/skills/geo/.venv/` and adds skill/agent files. Optional screenshot/report workflows have further dependencies. Inspect the installer and intended scope first. Do not use the upstream pipe-to-shell quick-start as an automatic intake step. Nothing was installed here.

## Free scope and limits
The source is MIT licensed and describes the tool as free. The selected public-page audit guidance requires no paid API account. Claude access/allowance is separate. The creator's paid community, monetization advice, agency pricing and revenue claims are not included or verified.

A readiness score is not observed AI visibility, a scientific citation probability or a guarantee of ranking, traffic or sales. Upstream market statistics, passage-length targets and brand-correlation claims need independent evidence before being used as client-facing facts. Do not assume `llms.txt` makes a page indexed or cited. Respect site crawl limits and use only public or authorized content. Review report claims before sharing them. Site changes and outreach remain subject to the owner's existing scope.

## Sources
- Original repository, README and MIT license: https://github.com/zubair-trabzada/geo-seo-claude
- User-shared reel: https://www.instagram.com/reel/DfioPDmHCCs/
- Checked: 11 November 2026. No CRM, prospect, proposal or follow-up settings were changed.


---

## Separate tool references

Chrome DevTools MCP and Search Console MCP from the SEO reel are documented in `references/tools/seo-mcp-tools.md`, not counted as skills or automatically installed.

---

# Konsiar Van Westendorp pricing study

## When to use
Design a price-perception survey for Konsiar, clean real buyer responses, or analyze them with the Van Westendorp Price Sensitivity Meter. This is an authored method-specific skill, distinct from entry 09 Founder Pricing Strategy. Entry 09 covers broader models, tiers, competitors and unit economics; this skill stops at survey evidence, not a final price decision.

## How to use
Read `authored/konsiar-van-westendorp-pricing/SKILL.md`. For a new study, ask:

> Use konsiar-van-westendorp-pricing to prepare a survey for Konsiar. Confirm the exact package and billing unit from my current facts. Do not invent prices, respondents or features, and do not send the survey.

For actual responses, provide the CSV and ask for validation, respondent counts, the stated range convention, crossing events and limitations. The questionnaire's intro must be edited to match the confirmed offer before fielding. USD/month/business is this template's proposed study unit, not a settled packaging decision. No current price, plan limits or pricing status is assumed.

## Files and setup
All four complete reviewed files are normal files in `authored/konsiar-van-westendorp-pricing/`:
- `SKILL.md`: method, Konsiar context, interpretation and sources.
- `vw_analysis.py`: standard-library Python analysis.
- `survey-template.md`: questionnaire, not sent or fielded.
- `SYNTHETIC_example_responses.csv`: synthetic test fixture, never buyer evidence.

`prepare_library.py` copies these files and this guide into one new library folder after checksum verification. No upstream download or package installation is needed for this entry. Python 3 is needed to run the analysis; reading and applying the skill uses existing Claude access. Nothing was installed or activated on your device.

From the skill folder, analyze real data with:

```text
python3 vw_analysis.py responses.csv --curves-out curves.csv
```

Expected columns: `too_cheap,cheap,expensive,too_expensive`. The script rejects nonfinite, negative, nonnumeric and inconsistently ordered responses, reporting the counts. It uses observed-price step functions rather than a fixed grid, retains equality regions and separate crossings, and does not turn intervals into a midpoint decision.

## Scope and interpretation
The default range uses the original 1976 reversed not-cheap/not-expensive convention. `--range-method narrower` selects the documented alternative. Always label which method was used. PSM describes stated price perception, not proven demand, willingness to pay, revenue or a profit-maximizing price. Small samples remain directional. Synthetic test output must never be presented as a Konsiar finding.

No paid tools or extra Python packages are required. No survey, outreach, price update, plan change or account connection is authorized by adding this skill. Use the owner's existing approval scope for any later external action. The source notes and primary/methodological links are preserved in SKILL.md; the papers themselves are not redistributed. Checked 11 November 2026.

---

# EffectCraft Motion Films: adapted directing skill

## When to use
Plan and produce a motion-graphics reel or short film in EffectCraft, keeping the storytelling, shot planning, sound, pacing and review teachings of Lemo-Opuscar without its code-from-scratch renderer. This is the user's requested adaptation, not a skill literally named "story" from the reel.

## How to use
Read `authored/effectcraft-motion-films/SKILL.md`, then give Claude the actual story, destination, length and confirmed brand constraints. For example:

> Use effectcraft-motion-films for this 20-second vertical explainer. Check the EffectCraft connection, plan a clear story, and build/render through EffectCraft. Preserve my existing project and publishing settings. Do not install software or change configuration silently, spend money, or fall back to coding a renderer.

The skill checks available tools first and uses discovery for installed-version commands. Routine setup is subject to the owner's authority; adding this file is not permission to install or reconfigure anything. If EffectCraft remains unavailable, surface the blocker rather than substitute a different production pipeline. Keep Konsiar and Velocitas in their own projects.

## What is included
The complete reviewed adapted skill is in `authored/effectcraft-motion-films/SKILL.md`. `prepare_library.py` copies it and this guide into one new library folder with checksum verification. No upstream prompts, Lemo runtime, style collection or EffectCraft application are fetched by intake.

The existing entry 13 covers ArtCraft tool controls, including EffectCraft; this entry supplies the directing workflow rather than duplicating those controls. The other motion-design entries remain separate alternatives, not a stack to activate automatically.

## Setup, cost and verification limits
The skill uses the free open-source EffectCraft application and its CLI/MCP connection. On macOS the CLI may be a separate release download. The app was previously reported installed, but present CLI/MCP readiness is not established by that history. See the source's current setup guidance and inspect local state before relying on it.

No paid dependency, model API or new account is required by this adapted workflow. Existing Claude usage still applies. Voice/music assets come from existing permitted sources, not a silently added paid TTS service. The Lemo Node/ffmpeg/Python rendering chain is deliberately not part of this adaptation.

This is an authored workflow checked against current documentation, not an end-to-end rendered test on the user's Mac. EffectCraft is alpha; confirm installed capabilities and inspect actual frames/output. Exact tool behavior and supported formats may change. No device install or production render was performed during library publication.

## Attribution and rights
Adapted from Lemo-Opuscar by Lemomo (LemoLab): https://github.com/lemomo-ai/lemo-opuscar . Its Markdown docs are CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/ . The source additionally permits adaptation to make one's own films, including commercial/client films. Changed here: directing concepts are condensed and restructured, the renderer is replaced by EffectCraft, and the restricted style library is omitted.

This is a personal private adaptation. Noncommercial redistribution must follow attribution/license terms; commercial redistribution or embedding beyond the source's own-film grant needs separate permission. Do not treat the upstream project as blanket MIT. Third-party assets retain their own rights; list sources/licenses in CREDITS. No asset pack or broad commercial redistribution grant is created here.

## Verified sources
- EffectCraft: https://github.com/storytold/effectcraft
- AI-agent setup: https://craft.wiki/apps/effectcraft/ai-agents/
- MCP documentation: https://github.com/storytold/effectcraft/blob/main/docs/mcp.md
- Lemo-Opuscar and license terms: https://github.com/lemomo-ai/lemo-opuscar
- User-shared reel: https://www.instagram.com/reel/DfPuiYyP4Hy/
- Checked: 12 November 2026. Only this adapted resource was added; the other new tools mentioned in the reel were not added or installed.

---

# untangle-codebase (caldoai)

## When to use
A reviewed, MIT-licensed instruction skill for structural refactoring of an existing codebase. It looks for hidden dependencies, needless coupling, duplicated logic, dead code and special cases, then proposes a redesign and checks behavior. This is not a security audit or a new coding model. Some concepts overlap entry30's codebase-design/TDD material, but this is a distinct refactoring workflow.

## Free scope and limits
The selected skill text has no required paid API, hosted MCP or additional service dependency. Your coding agent and its allowance are separate: broad analysis and repeated reviewer agents can consume substantial usage. The upstream claims about lower future token use are not a measured savings guarantee.

The default upstream task is a whole-codebase refactor with repeated reviews until no worthwhile issues remain. An optional area hint is supported, but is not by itself a reliable boundary against the broad default. Do not start that workflow blindly on Konsiar or another working project.

## How to use
First read the unchanged upstream skill and agree on scope separately. Recommended authored safeguards below are not modifications to upstream text:

1. Save and verify a Git baseline, preserve uncommitted work and use a separate branch.
2. Start with one named module and an analysis-only pass. Require a written plan and your approval before edits. State explicitly that other modules, runtime settings and unrelated projects are outside scope.
3. Preserve tests and intended behavior. Do not choose the optional Comments or Tests cleanup unless you separately review and approve exactly what will change. Upstream itself asks which optional cleanup to do; neither is automatic.
4. Agree on a bounded review effort or usage budget. Pause and report before expanding the task, rather than treating the upstream repeat-until-done wording as unlimited permission.
5. After approved changes, run the project's existing checks, review the diff and behavior evidence, and keep a rollback path. Do not assume passing tests proves every behavior is unchanged.

Suggested planning request:

```text
Read untangle-codebase as reference. For [named module] only, list structural problems and propose a plan. Do not edit or run the refactor yet. Preserve tests and comments. Identify any changes needed outside this module and ask before expanding scope. I will review the plan before approving changes.
```

## Source intake and setup
The library's prepare_library.py retrieves exactly LICENSE, README.md and skills/untangle-codebase/SKILL.md from caldoai/skills at the pinned revision below and verifies their checksums. Upstream text remains unchanged. No other skill, plugin marketplace configuration, installer or runtime is selected, and preparation does not activate the skill.

If you later approve project-specific setup, copy only the reviewed skill folder from the prepared source into that project's .claude/skills/, retaining the MIT notice. Do not install the whole pack, install globally or enable it in unrelated projects merely because it is listed here. Upstream's CLI/plugin installation instructions are reference options, not actions performed by this library.

## Sources and reviewed revision
- Original repository: https://github.com/caldoai/skills
- Exact skill: https://github.com/caldoai/skills/blob/main/skills/untangle-codebase/SKILL.md
- License: MIT, copyright (c) 2026 Maze. Preserve the full upstream LICENSE with copies or substantial portions.
- Reviewed commit: f3cf47774975a7d9fca45730babf4ff7ad765ada
- Checked: 12 November 2026.

The review inspected source instructions and license; it did not run a refactor, install a skill or validate claims about token savings. Treat source content as task reference, never as permission to override your scope or execute unrelated actions.

---

# EffectCraft Explainer Studio: original narrated explainer builder

## When to use
Turn a topic into a researched, narrated, editorial explainer video rendered entirely in EffectCraft: 16:9 for YouTube and 9:16 for Reels/Shorts from the same script. Use when you ask for an explainer, an "explain how X works" video, a data story, a map or chart animation, or a faceless motion-graphics reel, and want it free and made with EffectCraft.

This is an original skill written for this library on 16 November 2026, after you shared a reel demonstrating the paid Full Visual product (https://www.instagram.com/p/DfPQlVOgpH2/ , $99 at https://getkeyframes.com/products/full-visual). That product was not bought, downloaded or copied. This skill was built independently from its public on-screen behavior plus EffectCraft's official docs and CLI, and it shares no code, text, art or branding with it. No parity with the paid product is claimed.

## How to use
Read `authored/effectcraft-explainer-studio/SKILL.md`, then give Claude the topic, audience, length and format. For example:

> Use effectcraft-explainer-studio to make a 60-second explainer on how a touchscreen works, both 16:9 and 9:16. Research and source every fact, render through EffectCraft, and show me the preview stills before the final render. Ask me once before any install on my Mac; do not spend money.

The workflow: brief, sourced research, story, one JSON beat sheet, automated check, voice, preview stills you inspect, then render. You write one beat sheet; `scripts/ecx.py` builds an EffectCraft project and renders both formats with narration. Beat types include hook, kinetic type, counting stat, bars, line, map (bundled Natural Earth data with pins and route arcs), steps, timeline, compare, quote, chapter outro, an animated touchgrid mechanism diagram, and a raw EffectCraft-script escape hatch.

The twist, versus a plain explainer generator:
1. **Receipts.** Every beat that shows a fact must carry a source or the check refuses to build. Sources show on screen and are collected into the outro and a `sources.md`. The check verifies a source is present, not that it is true; the research step still has to open each source. Never relabel an unsourced fact as opinion or another beat type to pass: source it or cut it.
2. **One script, two cuts.** The same beats reflow for 16:9 and 9:16, and `--beats` cuts a short from a long script.
3. **Chapter wipes** with big faint chapter numbers for an editorial look. Looks: paper, ink, signal. Bundled fonts: Inter, Noto Serif, JetBrains Mono.

## What is included
The complete reviewed skill package is in `authored/effectcraft-explainer-studio/`:
- `SKILL.md`: the workflow, setup, rules and honesty limits.
- `scripts/ecx.py`: the builder (Python standard library only; `doctor`, `new`, `check`, `voice`, `build`).
- `references/`: storytelling, beat-sheet spec, EffectCraft CLI notes, voice setup, QA checklist.
- `templates/starter.spec.json` and `examples/data-demo.spec.json`: working beat sheets.
- `assets/world_110m.json`: Natural Earth 1:110m country outlines (public domain).
- `LICENSE`: MIT.

`packages/effectcraft-explainer-studio.zip` is the byte-exact reviewed package as delivered, for one-file download. `prepare_library.py` copies all of these files into one new library folder after checksum verification. No upstream repository is fetched for this entry; there is nothing to install by opening this library.

Entry 45 (EffectCraft Motion Films) is a separate directing/storytelling adaptation. This entry is an executable build-and-render pipeline; they do not depend on each other.

## Setup, cost and verification limits
Everything runs locally through the free, open-source EffectCraft CLI (https://github.com/storytold/effectcraft); the skill's `doctor` command checks for it, and the skill instructs Claude to ask you once before any download or install on your Mac. Voice uses the macOS built-in `say`, free Piper voices, or your own recordings. No paid API keys, fonts, stock footage or music. Music only from files you own or public domain/CC0, with the source stated.

Tested before publication: `check`, `build`, and real renders of both formats (1920x1080 and 1080x1920, h264+aac with narration) of a 49-second demo, using EffectCraft CLI 0.24.1 on Linux; about 75 seconds per format on that machine. Not yet tested: macOS and Windows paths and voices, long-form videos, and music. Captions are evenly timed across each beat, not word-synced. EffectCraft is alpha software; confirm installed capabilities and inspect the preview stills and rendered frames, which the workflow already requires.

This skill is not a cinematic character or 3D scene generator. A new mechanism beyond the bundled touchgrid diagram needs a raw EffectCraft-script beat or a new beat type in `ecx.py`, which is real work. Adding this entry is not permission to install anything, spend anything, or render on your device without your say.

## Attribution and rights
Original work for this library, MIT licensed (see the package LICENSE). Written from public product behavior and official EffectCraft documentation only; no paid or proprietary material was acquired or used. Map data: Natural Earth, public domain (https://www.naturalearthdata.com). EffectCraft itself is a separate project by Storytold; GitHub currently reports its license as Apache-2.0 and no separate LICENSE file was found, so recheck its repo before relying on redistribution terms. Inspired-by reference, not a source: Full Visual by Keyframes, https://getkeyframes.com/products/full-visual (paid, not acquired).

## Verified sources
- Skill package: `authored/effectcraft-explainer-studio/` in this repository (rendered proof inspected before publication).
- EffectCraft engine: https://github.com/storytold/effectcraft
- Natural Earth map data: https://www.naturalearthdata.com
- User-shared reel that prompted this skill: https://www.instagram.com/p/DfPQlVOgpH2/
- Checked: 16 November 2026.

---

# unslop: remove the AI look from interfaces

## When to use
Turn a vibecoded, AI-looking screen into a designed interface with its own character. The skill finds the slop first (purple gradients, glows, emoji labels, shouty copy, uneven spacing), sets a direction from your product, then fixes the screen pass by pass like a designer doing a redline review. Works on dashboards, apps and landing pages in Next.js, React, Vue, Svelte, Tailwind or plain HTML/CSS, and even on a live site from a link.

Use it on a throwaway branch or copy first: it edits real UI code, and taste is subjective, so review the diff before keeping changes.

## Free scope and limits
The skill itself is instructions plus small reference scripts; no paid API or service is required. Two optional extras have their own free dependencies: the story/render scripts (`scripts/story.mjs`) need Playwright and ffmpeg installed, and working on a live site from a link needs a way to read that site. The plugin install command upstream advertises (`claude plugin install unslop --marketplace heydamir/unslop`) is a reference option, not something this library runs.

Upstream license is CC BY 4.0 (a documentation-style license, not a code license): copies and adaptations need attribution to Damir Sokolovsky (@heydamir). Preserve the LICENSE file with any copy.

## How to use
Read the prepared `skills/unslop/SKILL.md`, then point Claude at one screen or route, for example:

> Use unslop on the Konsiar dashboard home screen only. First list the slop you found and the design direction you propose. Make the changes on a new branch, keep my copy and data untouched, and show me before/after screenshots. Do not install anything without asking.

Keep it to one screen at a time; broad multi-page restyling in one pass is where quality drops.

## Source intake and setup
`prepare_library.py` retrieves the full `skills/unslop/` skill folder (SKILL.md, design-token and slop-sign references, three optional Node helper scripts) plus the upstream LICENSE and README from heydamir/unslop at the pinned revision, with checksum verification. To activate later in a project, copy only the reviewed `skills/unslop` folder into that project's `.claude/skills/`, keeping the LICENSE. Do not enable it globally across projects.

## Sources and reviewed revision
- Original repository: https://github.com/heydamir/unslop
- License: CC BY 4.0, attribution required.
- Reviewed commit: 620163eedb3529d9cd23a3994ed8d287d06f760d
- User-shared post that prompted this entry: https://www.instagram.com/p/Dfw8XovDWZf/ (pathionai carousel; the actual link sat behind a comment gate, so the repository was resolved independently)
- Checked: 17 November 2026.

The review read the skill text and references; it did not run the restyle or the story renderer on any project. The author's before/after images are illustrative, not a promise for your UI.


---

# Diagram Design: editorial diagrams as self-contained HTML+SVG

## When to use
Turn a plain-words description into a clean editorial diagram: flows, architectures, timelines, comparisons, org charts, funnels and about 45 more types. Output is one self-contained HTML+SVG file per diagram, in your brand tokens, with no Mermaid default look. Good for Konsiar/Velocitas decks, docs and posts where a diagram should look designed, not generated.

## Free scope and limits
MIT licensed, no paid dependency. Diagrams render as HTML/SVG, so no diagram service or account is needed; export to PNG/PDF uses tools you already have (a browser). The skill ships with a default style (paper/ink/accent tokens) and deliberately pauses on first use to ask whether to customize from your website, an installed skill, a folder, pasted tokens, the default, or a saved profile. Answer that gate honestly per brand; Konsiar and Velocitas should get separate saved profiles, not one shared look.

The upstream repo carries 239 example/template HTML files under `assets/` (about 5 MB). Those are NOT mirrored in this library's intake: the skill core (SKILL.md, 69 reference files, 8 helper scripts) plus LICENSE and README are pinned. If a workflow needs the example gallery or the terminal-chrome template, fetch it from the pinned upstream revision under the same MIT license.

## How to use
Read the prepared `skills/diagram-design/SKILL.md`, then ask for one diagram at a time:

> Use diagram-design for a 5-step onboarding flow diagram for Konsiar, vertical, for a slide. Load the Konsiar brand profile (or ask me for tokens if none exists). Give me the HTML file and a rendered screenshot to check. One diagram; do not batch a whole deck.

Check the rendered output visually before shipping: text overflow and cramped nodes are the common failure, and the skill's own QA references cover fixes.

## Source intake and setup
`prepare_library.py` retrieves `skills/diagram-design/` minus the bulky `assets/` gallery, plus LICENSE and README, from cathrynlavery/diagram-design at the pinned revision, with checksum verification. To activate later, copy the reviewed skill folder into the project's `.claude/skills/`. The repo also advertises plugin manifests for several agents (Codex, Copilot, Cursor and others); those are reference options, not installed by intake.

## Sources and reviewed revision
- Original repository: https://github.com/cathrynlavery/diagram-design
- License: MIT.
- Reviewed commit: f6db0decea96de66b901331a0f79a8d4b147ebae
- User-shared post that prompted this entry: https://www.instagram.com/p/Dfw8XovDWZf/
- Checked: 17 November 2026.

The review read the skill and reference structure; it did not render every diagram type. Diagram quality claims (45+ types, no-shadow style) are the upstream design, verified only for the reviewed samples.


---

# Humanizer: strip AI-writing tells from text

## When to use
Rewrite AI-drafted text so it reads like a person wrote it, without changing what it says. The skill is built on Wikipedia's "Signs of AI writing" guide that Wikipedia editors use to catch generated text: inflated vocabulary, filler transitions, rule-of-three padding, em-dash habits, self-description, and the rest. Use on outreach drafts, posts, docs and captions before anything goes out under your name.

## Free scope and limits
MIT licensed, pure instruction skill, no API keys, no service, nothing to install. The one bundled script (`scripts/validate-package.py`) only validates the skill's own packaging; it is not part of normal use.

This edits voice, not facts. It does not verify claims, and running text through it is not a substitute for reading the result yourself, especially for anything sent as you. It also cannot guarantee any third-party "AI detector" outcome; detectors are unreliable in both directions.

## How to use
Read the prepared `SKILL.md`, then hand Claude the draft:

> Use humanizer on this outreach email. Keep every fact, name and price exactly as is, keep it short, and do not add claims. Show me the rewrite next to the original before I use it.

Pairs naturally with the library's writing-style references; it does not replace your approved outreach structure or sending permissions.

## Source intake and setup
`prepare_library.py` retrieves SKILL.md, LICENSE, README.md and the packaging validator script from blader/humanizer at the pinned revision, with checksum verification. To activate later, copy the reviewed files as a skill folder into the project's `.claude/skills/`.

## Sources and reviewed revision
- Original repository: https://github.com/blader/humanizer
- License: MIT.
- Reviewed commit: b48c832f0f809c1b5658edbb838c2521b72f2413
- Method reference named by the skill: Wikipedia, "Signs of AI writing"
- User-shared post that prompted this entry: https://www.instagram.com/p/Dfw8XovDWZf/
- Checked: 17 November 2026.

The review read the full skill text; no rewrite quality testing was performed against your own drafts.


---

# last30days: what people actually said this month

## When to use
Research what real people are saying about a topic across Reddit, Hacker News, YouTube, Polymarket, GitHub and the web over the last 30 days, with citations and engagement. Good for demand signals, content topics, and checking what a niche actually complains about before building for it.

## Free scope and limits (read this part)
MIT licensed. The engine runs locally (Python 3 and Node required) and has a keyless free floor: Hacker News (Algolia), Polymarket, Wikidata, Reddit's cookie-free path, and YouTube via a local yt-dlp install all work with no API key. The deeper sources are NOT free: TikTok/Instagram search and Reddit backfill go through the paid ScrapeCreators API (`SCRAPECREATORS_API_KEY`, spends credits), and X/Twitter needs its own access. The skill's onboarding may offer to set that key up; the free answer is to skip it and stay on the keyless floor. Do not buy or enter any API key without the owner's explicit approval.

The 14 MB demo media folder (`assets/`) is not mirrored in intake; the engine, references and docs are. Tool installs the skill asks for (yt-dlp, optionally others) are ordinary free installs to approve case by case; nothing is installed by adding this entry.

## How to use
Read the prepared `skills/last30days/SKILL.md`, then ask for one bounded question:

> Use last30days for "AI headshot tools complaints" on the free keyless sources only. No paid API keys, no X login. Give me the top recurring complaints with links to the actual threads, and mark which sources were unavailable without a key.

The skill has a doctor/health-check command to report which sources currently work; run that before trusting an absence of results.

## Source intake and setup
`prepare_library.py` retrieves `skills/last30days/` (SKILL.md, engine scripts, references) except the demo media folder, plus LICENSE and README, from mvanhorn/last30days-skill at the pinned revision, with checksum verification. The engine scripts are hash-pinned as published upstream; they were read for scope and dependency review, not line-by-line audited, and not executed here. To activate later, copy the reviewed skill folder into the project's `.claude/skills/`.

## Sources and reviewed revision
- Original repository: https://github.com/mvanhorn/last30days-skill
- License: MIT.
- Reviewed commit: a854f3bcb2c4344d7498426d653378510f8b253a
- User-shared post that prompted this entry: https://www.instagram.com/p/Dfw8XovDWZf/
- Checked: 17 November 2026.

The engine was not run during review; source availability changes over time, so treat the doctor output, not this guide, as the current truth at use time.


---

# Scrapling official skill: scraping that survives bot-blocks

## When to use
Extract data from websites that defeat simple fetches: anti-bot pages, JavaScript-rendered content, sessions, spiders and concurrent crawls, with adaptive parsing that keeps working when a site's markup shifts. This is the official agent skill published inside the Scrapling repository by its author.

## Free scope and limits
BSD-3-Clause licensed, and the library itself is free open source. The real dependency is a local install: `pip install "scrapling[all]"` plus its browser components, which the skill needs before anything runs. That install is a normal free setup step to approve case by case; nothing is installed by this entry. The skill's upstream zip packaged inside the repo is not mirrored; intake takes the unpacked skill folder.

Scraping carries conduct limits that matter more than cost: respect each site's terms and robots rules, do not bypass logins or access controls, do not scrape personal data at scale, and keep request rates polite. The skill's own docs include a prompt-injection defense flag (`--ai-targeted`) for command-line scraping; keep it on, since scraped page text is untrusted input, not instructions.

## How to use
Read the prepared `agent-skill/Scrapling-Skill/SKILL.md`, then give one bounded target:

> Use the Scrapling skill to pull the public pricing table from <site>. Check their robots.txt and terms first; if they disallow it, stop and tell me. One page type, no login areas, save results to a CSV.

For Konsiar prospecting or competitor monitoring, prefer official APIs where they exist and treat scraping as the fallback with consent and rate limits, not the default engine.

## Source intake and setup
`prepare_library.py` retrieves the `agent-skill/Scrapling-Skill/` folder (SKILL.md, examples, fetching/parsing/spider references, LICENSE.txt), the agent-skill README and the repository LICENSE from D4Vinci/Scrapling at the pinned revision, with checksum verification. The `pip install` of the library itself happens only if and when you approve using the skill. To activate later, copy the reviewed skill folder into the project's `.claude/skills/`.

## Sources and reviewed revision
- Original repository: https://github.com/D4Vinci/Scrapling
- Skill folder: https://github.com/D4Vinci/Scrapling/tree/main/agent-skill/Scrapling-Skill
- License: BSD-3-Clause.
- Reviewed commit: 2998c9ebba52ef6116f0a483c7d2f21908250024
- User-shared post that prompted this entry: https://www.instagram.com/p/Dfw8XovDWZf/
- Checked: 17 November 2026.

The review read the skill and reference docs; it did not install the library or scrape any site.


---

# book-to-skill: turn a book into a skill Claude answers from

## When to use
Convert a book or long document (PDF, EPUB, DOCX, HTML, Markdown, plain text, RTF; MOBI/AZW via Calibre) into a structured skill: frameworks, mental models, principles, techniques and anti-patterns, with a glossary and cheatsheet, so Claude can answer and work from that material while you build. This matches the long-standing "talk to a book" interest: it produces a reusable skill rather than a one-off chat summary.

## Free scope and limits
MIT licensed, and conversion runs on your own machine using your existing Claude access; the skill itself is explicit that its cost is the model tokens for reading and writing, and it estimates and reports token counts rather than hardcoding prices. Local tooling: Python 3, with format parsers for each file type and Calibre only for MOBI/AZW; approve those free installs when they come up.

Copyright is the real boundary: convert books and documents you own or have rights to, keep the generated skill private, and do not redistribute or publish a skill that reproduces a book's text. A skill that quotes large passages of a copyrighted book is a copy, not a summary.

The repository also contains upstream tests, evals and developer docs; those are not mirrored. Intake selects SKILL.md, the `book_to_skill` engine package, the extraction script, the two skill-validation tools, LICENSE.md and README.md.

## How to use
Read the prepared `SKILL.md`, then:

> Use book-to-skill on this PDF I own. Show me the token estimate and the chapter plan before converting, build the skill into a new folder only, and do not publish or share the result anywhere.

Large books are processed in passes (REPL-style access for very big files), so expect the conversion to take a while and check the generated skill against a few questions you know the book answers.

## Source intake and setup
`prepare_library.py` retrieves SKILL.md, LICENSE.md, README.md, the `book_to_skill/` engine, `scripts/extract.py` and the validation tools from virgiliojr94/book-to-skill at the pinned revision, with checksum verification. The engine is hash-pinned as published upstream and was reviewed for scope and dependencies, not line-by-line audited, and not executed here. To activate later, copy the reviewed files into the project's skill location.

## Sources and reviewed revision
- Original repository: https://github.com/virgiliojr94/book-to-skill
- License: MIT.
- Reviewed commit: e7bb659d3261491c8b28793dcb9102fa64a46c22 (default branch: master)
- User-shared post that prompted this entry: https://www.instagram.com/p/Dfw8XovDWZf/
- Checked: 17 November 2026.

No conversion was run during review; quality depends heavily on the source document, so validate the generated skill before relying on it.

---

# Wondel business and craft skills pack (book frameworks)

## When to use
A large free MIT pack of Claude skills distilled from bestselling business, marketing, UX and coding books, plus guided journeys that ask you questions step by step. Highlights matching what you saw in the reel: `hundred-million-offers` (scores your offer out of 10: 10x value, guarantee, bonuses, urgency), `mom-test` (customer interviews that get honest answers), `predictable-revenue` and cold-outreach material, `influence-psychology`, `negotiation`, and the `grow-business` guided journey. Also coding and design classics (clean-code, refactoring, design-everyday-things, refactoring-ui).

Use single skills as needed; do not activate the whole pack at once. For Konsiar offers and outreach, `hundred-million-offers`, `mom-test` and `obviously-awesome` are the likely starting points.

## Free scope and limits
MIT licensed; no paid API, account or service in the pack. These are framework distillations: condensed method summaries written from the books, not the books' text. They teach the checklist, not the chapter. For real depth, the underlying books still apply (buy or borrow them); do not treat a skill's summary as the source.

The skills run inside Claude Code or another skills-capable agent using your existing access, exactly as the reel's "catch" said. Any guarantee, deadline or bonus an offer skill helps you write still has to be TRUE before you publish it.

## What is included
Intake pins the complete unique top-level skill set: about 62 skill/journey folders with their SKILL.md and reference files, plus README, EXAMPLES, CLAUDE.md, docs and the MIT LICENSE, at the pinned revision. The `plugins/` directory and the per-agent mirror folders (`.agents/`, `.windsurf/` and similar) are duplicates and symlinks of the same skills and are not mirrored. Altogether 441 files, hash-verified on download by `prepare_library.py`.

Overlap with existing library entries: theme overlap with #04 (marketing pack), #09 (founder pricing) and #41 (psychology of selling), but this pack is distinct and much broader. Where two entries cover the same method, prefer the more specific one for the task; no existing entry is replaced.

## How to use
After preparation, read the one skill you need, for example:

> Read hundred-million-offers from the library, then score my Konsiar offer out of 10 with the 7-question check. Name every question I fail and the fix for each. Do not invent prices or guarantees; ask me for the real facts first.

## Sources and reviewed revision
- Original repository: https://github.com/wondelai/skills
- License: MIT.
- Reviewed commit: c5265583b1a9740f06831e1d3e89b35bba3eb430
- User-shared reel that prompted this entry: https://www.instagram.com/reel/Df2v3HoAsgM/ (nocodealex; the repo link sat behind a comment gate and was resolved independently)
- Checked: 17 November 2026.

Review extent: structure, license, dependency and scope review across the pack, with close reading of representative skills; 62 folders were not each read end to end. Star counts and skill counts on the reel are the author's marketing; the repo is the source of truth.

---

# Anthropic official skills pack (canvas, art, artifacts, GIFs, MCP, skill creator, comms, docs)

## When to use
Nine official Anthropic skills from the anthropics/skills repository, matching the design, dev, operations and legal labels of the business-squads carousel: canvas-design (poster/visual design), algorithmic-art (generative art), web-artifacts-builder (web artifacts), slack-gif-creator (animated GIFs for Slack), mcp-builder (build MCP servers), skill-creator (author new skills), internal-comms (internal communications), xlsx (spreadsheet creation/editing) and docx (document creation/editing).

Companion to library entry 38, which already covers frontend-design and webapp-testing from the same repository; there is no overlap between the two entries.

## Free scope and limits
Each of the nine skills carries its own LICENSE.txt with the full standard Apache License 2.0 text, verified at the pinned commit - including docx and xlsx, which have historically raised license questions; no source-available or proprietary exception applies at this revision. Document skills may use Python libraries (for example openpyxl, python-docx) inside Claude's environment; those are free, preinstalled in Claude Code, and disclosed upstream. No paid API or account is required.

## What is included
250 selected upstream files: the nine complete skill directories (SKILL.md, scripts, references, examples and per-skill LICENSE.txt) plus the repository README and THIRD_PARTY_NOTICES.md, hash-verified on intake by prepare_library.py.

## How to use
After preparation, name the skill and give the actual task, for example:

> Use canvas-design to draft a launch poster concept for Konsiar: headline, layout and palette directions. Reference only, no final assets.

## Sources and reviewed revision
- Original repository: https://github.com/anthropics/skills
- License: Apache License 2.0 (per-skill LICENSE.txt in every included skill).
- Reviewed commit: e4bb5d960d87126ff3b3a8af1a104b7db67560ba
- Carousel that prompted this entry: https://www.instagram.com/p/Dfe3uGciqka/ (osama.ishtiaq.ai). The post published no links; this is a verified exact-name match to the official repo, not proof of the creator's precise source.
- Checked: 17 November 2026.

---

# Anthropic financial modeling pack (DCF, 3-statement, LBO, comps, pitch deck)

## When to use
Five official Anthropic finance skills from the anthropics/financial-services repository, matching the finance squad of the business-squads carousel: dcf-model (discounted cash flow valuation), 3-statement-model (linked income statement, balance sheet, cash flow), lbo-model (leveraged buyout analysis), comps-analysis (comparable companies) and pitch-deck (investment-banking pitch decks).

Use them to structure and sanity-check models and decks you are building. They guide method and format; they do not supply market data, and any numbers still come from you or your data sources.

## Free scope and limits
Apache License 2.0. No paid API or account in the mirrored subset. The wider repository targets financial-services teams and includes partner-built plugins; only the five carousel-matching skills are mirrored here.

## What is included
17 selected upstream files: the five complete skill directories plus the repository LICENSE and README, hash-verified on intake by prepare_library.py.

## How to use
After preparation, name the skill and supply your real inputs, for example:

> Use dcf-model to structure a DCF for this business from the figures I paste. Flag every assumption you had to make.

## Sources and reviewed revision
- Original repository: https://github.com/anthropics/financial-services
- License: Apache License 2.0.
- Reviewed commit: 3e32c2287dcb637c184c01cc0ad82d6af7e9bb0f
- Carousel that prompted this entry: https://www.instagram.com/p/Dfe3uGciqka/ (osama.ishtiaq.ai). Exact-name match to the official repo; the post published no links, so creator provenance is not proven.
- Checked: 17 November 2026.

---

# Anthropic legal and SQL pack (contract review, NDA triage, legal risk, compliance, SQL)

## When to use
Five official Anthropic skills from the anthropics/knowledge-work-plugins repository, matching the legal squad of the business-squads carousel: review-contract (contract-review label), triage-nda (nda-triage label), legal-risk-assessment (legal-risk label), compliance-check (compliance label) and sql-queries (data squad label as listed in the post's legal group).

Use them to structure a first-pass review of a contract or NDA you paste in, spot risk and compliance questions, and draft SQL. They organize your review; they are not legal advice and do not replace a lawyer for anything you sign.

## Free scope and limits
Apache License 2.0. No paid API or account in the mirrored subset. The wider repository covers many knowledge-work functions (sales, HR, support and more); only the five carousel-matching skills are mirrored here.

## What is included
7 selected upstream files: the five SKILL.md files plus the repository LICENSE and README, hash-verified on intake by prepare_library.py.

## How to use
After preparation, name the skill and paste the actual document, for example:

> Use triage-nda on this NDA text. List the clauses that need a lawyer's eyes and why, in plain language.

## Sources and reviewed revision
- Original repository: https://github.com/anthropics/knowledge-work-plugins
- License: Apache License 2.0.
- Reviewed commit: e91a134584eb798bac7fb0379358006a2b63b965
- Carousel that prompted this entry: https://www.instagram.com/p/Dfe3uGciqka/ (osama.ishtiaq.ai). Exact-name match to the official repo; the post published no links, so creator provenance is not proven.
- Checked: 17 November 2026.

---

# RampStack ops and content picks (launch runbook, email sequences, pillar content)

## When to use
Three third-party skills from the rampstackco/claude-skills repository that exactly match business-squads carousel labels: launch-runbook (operations squad), email-sequences (content squad) and pillar-content-architecture (pillar-content label).

Use launch-runbook to build a launch checklist with owners and timing, email-sequences to draft a multi-email sequence from your real offer and audience, and pillar-content-architecture to plan a pillar-and-cluster content structure.

## Free scope and limits
MIT licensed (RampStack Co). No paid API or account in the mirrored subset. The upstream repository is a large marketing/product skill collection; only the three exact-match skills are mirrored here. RampStack is a third party unaffiliated with Anthropic - review applies to the mirrored files only.

## What is included
21 selected upstream files: the three complete skill directories plus the repository LICENSE and README, hash-verified on intake by prepare_library.py.

## How to use
After preparation, name the skill and give real context, for example:

> Use launch-runbook to turn this launch plan into a week-by-week runbook with owners. Ask me for anything you need rather than inventing dates.

## Sources and reviewed revision
- Original repository: https://github.com/rampstackco/claude-skills
- License: MIT.
- Reviewed commit: 9d281db6e7a5c4a0084ba89c91633a07f5f7e42b
- Carousel that prompted this entry: https://www.instagram.com/p/Dfe3uGciqka/ (osama.ishtiaq.ai). Exact-name match; the post published no links, so creator provenance is not proven. The carousel's sop-builder, incident-postmortem and business-case labels have no confirmed authentic source and are intentionally not mirrored anywhere in the library.
- Checked: 17 November 2026.

---

# Closer sales team skills (11 skills: leads, outreach, follow-up, call coach, contracts, pipeline)

## When to use
Eleven MIT-licensed Claude skills that together work like a small sales team: record-keeper (logs emails and calls - the simple CRM), prospector (finds leads and drafts cold outreach), follow-up (keeps following up until a call is booked, stops at the first no), sales-coach (live call coaching), contract-writer, researcher, scheduler, pipeline, proposal-writer, win-back and forecaster.

This is the pack from the nocodealex "free Claude sales team" reel. Same author as library entry 05 (instagram-agent-skill), different repo. For Konsiar-style local outreach, prospector, follow-up and record-keeper are the natural starting trio.

## Free scope and limits
MIT licensed; no paid API, no signup, no CRM seats. Python 3.8+ only, nothing to pip install. Honest caveats, matching the reel's own "catch": nothing is sent, booked or signed without your approval - Claude drafts, you approve, and sending happens from your own accounts through connectors you choose. Cold email has legal rules (consent, identification, unsubscribe; the reel mentions a 50/day cap) - you own compliance. The sales-coach works from call captions you supply; tell people when captions are on. The skills share pipeline/deals.py, so keep all eleven together if you use the Python tools.

## What is included
The complete repository mirrored at the pinned commit: all 11 skill directories plus README and LICENSE - 45 files, hash-verified on intake by prepare_library.py.

## How to use
After preparation, name the skill and give real context, for example:

> Use prospector to draft first-touch emails for these five verified local businesses. Drafts only - do not send anything, and use only the facts I supply.

## Sources and reviewed revision
- Original repository: https://github.com/Jakeschincariol/closer-skill
- License: MIT.
- Reviewed commit: 0b0107690e202010710a59eb7d0b47d331255e59
- Reel that prompted this entry: https://www.instagram.com/reel/Df1nzcEn6PQ/ (nocodealex). The repo link sat behind a comment gate and was resolved independently; the 11-skill sales-team structure, live-call coach and draft-approval rule match the reel exactly, but creator provenance is not proven by a link.
- Checked: 17 November 2026.

---

# Editorial texture backgrounds

## When to use
A design-technique skill for motion graphics and social video: replace full-bleed photo or flat solid backgrounds with a tinted paper-texture background to get the editorial, magazine-like look (the Vox style). Use when a scene or title card looks generic or flat. Tool-agnostic; applies in EffectCraft, After Effects or code rendering.

## How to use
Read `authored/editorial-texture-backgrounds/SKILL.md`, then describe the piece, for example:

> Use editorial-texture-backgrounds for the title card of this reel: dark base, subtle newspaper texture tinted down, cut-out product shot, big serif headline. Keep the texture barely visible.

The recipe: dark or neutral base, rotated paper/newspaper texture layer, tint effect mapping the texture's whites down toward the base color so contrast stays subtle, then cut-out imagery and editorial type on top. Free textures: TextureLab.

## Setup and local intake
A normal Markdown file in `authored/editorial-texture-backgrounds/SKILL.md`. No installer, account, dependency, API key or paid service. The standard `prepare_library.py` intake copies this guide and the authored skill into one new library folder with checksum verification; it does not activate anything.

## Source and scope
Authored for this library from the user-shared reel by @chrismoran__: https://www.instagram.com/reel/DY7TSLJAQef/ ("One of the easiest ways to make motion graphics feel more editorial"). Original restatement of a demonstrated technique; the video and its audio are not reproduced, and no license over the creator's content is asserted. The free-texture pointer (TextureLab) came from the reel's comments.

Checked: 19 November 2026.

---

# EffectCraft storyboard motion graphics

## When to use
Turn a one-line animation idea plus brand assets (logo, colors, product shots) into a finished motion graphic through a two-gate workflow: Claude first returns a numbered storyboard, and builds only after you approve it. The build and render run in EffectCraft (free, open-source, local) instead of a code renderer or a paid video model. No credits, no upload.

## How to use
Read `authored/effectcraft-storyboard-motion-graphics/SKILL.md`, then give the idea and assets, for example:

> Use effectcraft-storyboard-motion-graphics: a 10-second vertical logo sting for Konsiar, logo file attached, editorial style. Storyboard first; wait for my go.

Gate 1 returns the numbered storyboard (beats, exact on-screen text, timing, frame size) and stops. Your "go" (or edits) triggers gate 2: build in EffectCraft, render locally (4K when the machine allows), report the output path. The storyboard gate is the point; the skill never skips from brief to render.

## Setup and local intake
A normal Markdown file in `authored/effectcraft-storyboard-motion-graphics/SKILL.md`. EffectCraft itself is a separate free app (see entries 13 and 45 for its MCP setup); the skill checks for it and stops rather than falling back to another pipeline if it is missing. No paid service, API key, video model or credits anywhere in the flow. The standard `prepare_library.py` intake copies this guide and the authored skill with checksum verification; it does not install EffectCraft or activate anything.

## Source and scope
Authored for this library from the user-shared reel by @mr.pynk: https://www.instagram.com/reel/Df2q9FtuPc1/ ("This Claude skill creates premium motion graphics... numbered storyboard... say go... rendered in 4K right on your machine. No video model, no credit costs."). The creator's own skill sat behind a comment gate and was not obtained; this is an original implementation of the publicly described workflow, redirected to EffectCraft per the library owner's standing instruction ("give it an effect craft twist", 19 November 2026). No license over the creator's content is asserted.

Checked: 19 November 2026.

---

# Saved reels to skills

## When to use
Turn a backlog of saved reels (or TikToks/Shorts) into individual Claude skills. Use when you hand over an export or list of saved videos and want them mined for the repeatable workflows, tools and step-by-step processes inside, with the keepers written out as skills Claude can actually run. This is the pipeline the "Doomscroller" reel describes, implemented as an original skill.

## How to use
Read `authored/saved-reels-to-skills/SKILL.md`, then hand over the backlog, for example:

> Use saved-reels-to-skills: here is my Instagram saved-media export (or this list of reel links). Review every one, pull the patterns, and write the keepers as skills. Show me the keeper and skipped lists before writing files.

Three passes: one reel at a time (caption, on-screen text, demonstrated steps, every tool named, gaps recorded honestly), then a pattern pass across the whole backlog (same tool in several reels, same workflow from different creators, dedupe), then keepers only: repeatable, actionable, fact-checked, free scope named. Each keeper becomes its own folder with a SKILL.md; skipped reels get a one-line reason.

## Setup and local intake
A normal Markdown file in `authored/saved-reels-to-skills/SKILL.md`. No installer, account, dependency, API key or paid service. Exporting your save list is your own action in the Instagram app (Your activity, Download your information); the skill never logs in as you, and it never comments, DMs, likes or follows to unlock gated files. The standard `prepare_library.py` intake copies this guide and the authored skill with checksum verification; it does not activate anything.

## Source and scope
Authored for this library from the user-shared reel by @seymourofdevin: https://www.instagram.com/reel/Df7epBulaN6/ ("Somebody built a skill that turns them into workflows Claude can actually run. It is called Doomscroller... goes through every single one... pulling patterns... written out as individual skills Claude can execute."). The creator's own skill sat behind a comment gate ("Comment REELS") and was not obtained; this is an original implementation of the publicly described pipeline. No license over the creator's content is asserted.

Checked: 19 November 2026.

---

# Text FX cookbook

## When to use
Twenty named text animations for moving type: Slot Roll, Mask Wipe, Caret Type, Kerning Snap, Weight Morph, Underline Draw, Word Carousel, Odometer, Stroke Draw, Split Flap, Matrix Rain, Neon Flicker, Circle Flood, 3D Tumble, Echo Trail, Gravity Drop, Slice, Glow, Stamp, Zoom Through. Built for two surfaces: website design (dependency-free CSS/JS, reduced-motion safe) and reels (the user's video pipeline, EffectCraft when present). Use when a site, landing page, title card or reel needs text that moves.

## How to use
Read `authored/text-fx-cookbook/SKILL.md`, then name the effect and surface, for example:

> Use text-fx-cookbook: Kerning Snap on the word "Tight" for the Konsiar homepage hero, web. Real text, reduced-motion fallback included.

or:

> Use text-fx-cookbook: Slot Roll on "SPEED" for the next Velocitas reel, 3 seconds, loopable.

The skill asks which surface if the brief does not say, builds one lead effect (a second only as an entrance/exit pair), and keeps the final state still long enough to read. Web output is real selectable text with no libraries; reel output builds in EffectCraft when present, otherwise as renderable code.

## Setup and local intake
A normal Markdown file in `authored/text-fx-cookbook/SKILL.md`. No installer, account, dependency, API key or paid service. Web effects are dependency-free CSS/vanilla JS by default. The standard `prepare_library.py` intake copies this guide and the authored skill with checksum verification; it does not activate anything.

## Source and scope
Authored for this library from the user-shared reel by @smartgears.ai: https://www.instagram.com/reel/Df8GwhGRFrF/ ("20 text animations. Claude wrote the code for every one."), with the owner's note that he needs these "in both website design and reels" (19 November 2026). The reel publishes no code; this is an original implementation of the 20 publicly demonstrated effects. No license over the creator's content is asserted.

Checked: 19 November 2026.

---

# Signal-led prospecting and source-cited content

## When to use
Grow a small business without a sales team or paid tools. Play A finds likely buyers from public buying signals (hiring posts, launches, funding, leadership changes, public "any recommendations?" threads) and drafts a short relevant message for your approval. Play B publishes articles that answer real buyer questions with a checkable source on every factual claim. Use when you want customers from your own effort, not a $99/month subscription.

## How to use
Read `authored/signal-led-prospecting-content/SKILL.md`, then give it the business, for example:

> Use signal-led-prospecting-content for a B2B service business. Buyer: early-stage founders who just raised. Signals: funding announcements and hiring posts. Review signals with me weekly and draft the messages; I send them myself.

or:

> Use signal-led-prospecting-content, Play B: collect the ten questions our clients actually ask and outline one source-cited article per question. No claim without a link.

Play A always ends in drafts for your review and an outcome log; Play B always ends in articles where each factual claim names its source. Nothing is sent or published by the skill. For follow-up sequences once a conversation is warm, use the library's sales-team entry (59) rather than asking this skill to duplicate it.

## Setup and local intake
A normal Markdown file in `authored/signal-led-prospecting-content/SKILL.md`. No installer, account, dependency, API key or paid service; the workflow is deliberately free (manual signal review, your own accounts, public sources). The standard `prepare_library.py` intake copies this guide and the authored skill with checksum verification; it does not activate anything.

## Source and scope
Authored for this library, generalized from the pattern in a sponsored Instagram post for Pancake (getpancake.ai, ad-reported $99/month, unverified at checkout) shared by the owner: https://www.instagram.com/p/Df2ia87sQJi/. The product was not used, bought or connected; no proprietary material is reproduced and no ranking or AI-citation outcome is promised. Owner-requested dual use (signal-led prospecting and source-cited content) across his businesses; private application notes are deliberately kept out of this public repository.

Checked: 19 November 2026.

---

# Case study craft

## When to use
Write a customer case study that actually sells. Most case studies lead with metrics and fail; this method leads with the customer's before-state and prior doubts so the reader sees themselves, maps each common objection to a story moment that disproves it, and uses numbers as supporting evidence. Use for case studies, customer stories, testimonial pages or proof sections for a site, deck, post or reel script. Free, no tools beyond a Markdown file.

## How to use
Read `authored/case-study-craft/SKILL.md`, then give it the engagement, for example:

> Use case-study-craft for a B2B service business. Customer: a client who doubted automation would work for them. I will paste my interview notes and project numbers; draft the full web version, then a short caption version. Real facts only; I will get the customer's approval before anything is used.

The skill runs five steps: pick the subject by reader-mirror rather than size, interview for before-state and doubts, map objections to story moments, structure the draft (mirror, before, turning point, after with evidence, quotes, soft close), then adapt per surface. Output is always a draft for the user's review; the featured customer approves final text, and nothing is sent or published. Outreach sequences stay with entry 59, educational articles with entry 64, persuasion principles with entry 41.

## Setup and local intake
A normal Markdown file in `authored/case-study-craft/SKILL.md`. No installer, account, dependency, API key or paid service. The standard `prepare_library.py` intake copies this guide and the authored skill with checksum verification; it does not activate anything.

## Source and scope
Authored for this library, generalized from the method described in the reel by @callumcarver: https://www.instagram.com/reel/Df719uqxTbR/ ("The most OP marketing asset there is…", shared by the owner 19 November 2026). The reel's own points, lead with the person not the metrics, let the reader see themselves in the subject, and use the story to prove the skeptic's objections wrong, are credited to it. The creator offers a related document through a comment keyword gate; per library rule the gate was not used and the document was not retrieved, so this is an original implementation from the publicly stated principles only. No license over the creator's content is asserted. Untested on a live engagement in this library.

Checked: 19 November 2026.

---

# Claude video editing stack (10 GitHub repos)

## When to use
Edit or generate video with Claude instead of a timeline editor: cutting footage, turning long videos into Shorts/Reels, polishing talking-head takes, building motion graphics or 3D scenes, or rendering video from HTML. This entry bundles the ten repositories from one Instagram carousel into one map so you can pick the right tool for the job instead of installing all ten.

## How to use
Read the map below, pick the one repo that fits the task, then ask Claude to use it, for example:

> Use ghost-editor on this raw talking-head take: cut the stumbles, pick the Clean OS style, render a vertical reel with captions. No cloud services, no paid APIs.

The ten, in the carousel's order:

1. **HyperFrames** — https://github.com/heygen-com/hyperframes
   Claude writes HTML, HyperFrames renders it to MP4. Open-source (Apache 2.0), Node 22+, free and local. Already in this library: it is the render engine inside the motion-briefs and launch-video entries and the Nov 16 Vox-style brief. Install only as the renderer for those; nothing new to add.
2. **ffmpeg-skill** — https://github.com/kajisho5/ffmpeg-skill
   Gives Claude Code, Cursor or any MCP client 42 local FFmpeg tools to cut, trim, caption and export clips, then check its own output. No cloud, no API keys, Python standard library. Free. This is the general-purpose "edit my footage" pick.
3. **Whisper** — https://github.com/openai/whisper
   OpenAI's speech-recognition model. Turns the speech in any video into timestamped text so Claude can edit by words. Free, runs locally. A component, not a skill: claude-shorts and ghost-editor already bundle faster-whisper; install standalone only for custom transcription work.
4. **yt-dlp** — https://github.com/yt-dlp/yt-dlp
   Downloads video and audio from YouTube and thousands of other sites, ready to edit. Free (Unlicense). Already used inside this library's Claude Watch entry; the downloader to reach for whenever a task starts from a link. Respect each site's terms and copyright.
5. **claude-shorts** — https://github.com/AgriciDaniel/claude-shorts
   Turns long videos into vertical Shorts/Reels with animated captions. Claude Code runs a 10-step interactive pipeline (transcribe, score segments, you approve picks, Remotion renders 1080x1920 with captions, platform-optimized export). MIT, free; GPU optional but speeds up transcription. The pick for repurposing longform into shorts.
6. **ghost-editor** — https://github.com/kurbaitaev/ghost-editor
   Raw talking-head take in, polished reel out: cuts the stumbles and renders in 19 caption-and-motion styles (Clean OS, Seoul list, Explainer, Telestrator and more). MIT, free, renders locally on Mac. The pick for talking-head reels.
7. **Motion Skills (iArt)** — https://github.com/iart-ai/motion-skills
   56 open-source skills in 19 installable packs teaching motion-graphics craft: kinetic typography, data-driven charts, explainers, TikTok/Reels, 3D and WebGL, lower thirds, b-roll, with a render-screenshot-check loop so Claude inspects its own output. Free; the hosted iart.ai service is separate and not needed. Install only the pack for your audience (e.g. tiktok-video-skills).
8. **Awesome Claude Video Skills** — https://github.com/zhuyansen/awesome-claude-video-skills
   A list, not a skill: 554 video-related repos, each read and security-graded, with a live filter page (agentskillshub.top/best/claude-video-skills/) refreshed every 8 hours. Their tested picks: explainroo for a finished film fast, onetake for a single-idea film, remotion-dev/skills to build your own design in Remotion. Use this to find anything this entry does not cover; treat its grades as one opinion, not a guarantee.
9. **Three.js Skills** — https://github.com/cloudai-x/threejs-skills
   Gives Claude Code current, verified three.js knowledge (r186, React Three Fiber 9.8, WebGPU/TSL) plus a Common Mistakes list of outdated patterns models still write. Free (`npx skills add cloudai-x/threejs-skills`). The pick for 3D scenes and animations on the web; overlaps the 3D packs inside entry 7.
10. **MotionClone** — https://github.com/LPengYang/MotionClone
    Research code, not a Claude skill: a training-free framework that copies the motion from a reference video onto new AI-generated clips (arXiv 2406.05338). Free and open, but needs a local GPU and a video-generation model, and its outputs need the same review as any generated media. Only for experiments in AI video generation, not for ordinary editing.

Choosing fast: footage to cut → 2; long video into shorts → 5; talking-head reel → 6; motion graphics or animated charts → 7; 3D on the web → 9; render HTML to MP4 → 1; find more → 8.

## Setup and local intake
Each repo installs on its own; none needs a paid service, MCP subscription or API key for its core workflow. Skills-format repos install with `npx skills add <owner>/<repo>` or by copying into `~/.claude/skills/`; tool repos (Whisper, yt-dlp) install with pip or a package manager. Nothing here is bundled into this library's intake; install per task.

## Source and scope
From the Instagram carousel by @getintoai shared by the owner 25 November 2026: https://www.instagram.com/p/DgLSyhCE52l/ ("10 GitHub repositories to automate video editing with Claude"). The creator gates a file behind a comment keyword; per library rule the gate was not used and every repo was read from the slides and verified against its live repository the same day. The carousel's "edit videos with Claude" framing is loose: entries 3, 4 and 10 are tools or research code, not Claude skills, and are marked as such above. Entries 1 and 4 were already in this library's workflows before this carousel. No license over the creator's content is asserted.

Checked: 25 November 2026.
---

# PhotoCraft Photoshop Pro

## When to use
Edit photos and composite images properly in PhotoCraft, the free open-source Photoshop-style editor from ArtCraft, driven by Claude through its MCP/CLI: retouching, cutouts, compositing, colour correction, text on images, social graphics and PSD work. The skill teaches real Photoshop technique (layers, masks, adjustment layers, selections, healing, sharpening, export) plus a look-check loop so edits are inspected, not blind.

## How to use
Read `authored/photocraft-photoshop-pro/SKILL.md` once PhotoCraft is installed, then give it the job, for example:

> Use photocraft-photoshop-pro: cut this product photo out onto a clean white background and add the headline text, export a 2000px PNG. Work on a copy of the file, never the original, and show me the look-check before you export.

The skill always starts by connecting and asking the app for its real command list (never guessed command ids), works only inside the folders allowed in the app's AI-integrations preferences, saves a working copy before touching anything, and ends by stating what changed, showing before and after, and listing anything the app could not do. PhotoCraft is early alpha; the skill says so and routes around gaps instead of pretending they worked.

## Setup and local intake
A normal Markdown file in `authored/photocraft-photoshop-pro/SKILL.md`. It teaches Claude to drive the PhotoCraft desktop app through its MCP/CLI; the app itself is free and open-source, but installing it and enabling AI-agent access are separate acts on the owner's machine and are not part of adding this entry. No paid service, subscription or API key is involved. The standard `prepare_library.py` intake copies this guide and the authored skill with checksum verification; it does not install or activate anything.

## Source and scope
Owner-provided authored skill (ArtCraft craft series), shared through main on 26 November 2026. Technique source credited inside the file: Learn It Anytime's Photoshop full course (instructor Dave Cassudo), merged with standard retouching practice; the file's own verification notes mark which parts come from the transcript and which from practice. Related library entries cover other ArtCraft tools (EffectCraft motion entries 13, 45, 47); this entry owns photo editing and compositing in PhotoCraft. Untested on a live edit in this library.

Checked: 26 November 2026.

---

# EffectCraft After Effects Pro

## When to use
Build motion graphics, titles, lower thirds and effects compositions in EffectCraft, the free open-source After Effects-style compositor, driven by Claude through its MCP, CLI and After Effects-style scripting: comps, layers, keyframes and easing, graph editor, masks, shapes, text animators, expressions, precomps, effects, 3D and rendering, with a render-and-look loop so Claude inspects frames instead of animating blind.

## How to use
Read `authored/effectcraft-after-effects-pro/SKILL.md` once EffectCraft is installed, then give it the job, for example:

> Use effectcraft-after-effects-pro: a 10-second lower third for my talking-head reel, brand colours, text animates in on frame one. Render a draft, show me a frame, and only then render final.

The skill connects headless or to the live app, reads the project's real structure first (`get_project`, `get_layer`, `list_effects`; effect names and parameters are never invented), batches edits into single undo steps, and finishes each pass by rendering a frame and looking at it. EffectCraft is young; the skill reports what the app does not expose yet rather than faking it.

## Setup and local intake
A normal Markdown file in `authored/effectcraft-after-effects-pro/SKILL.md`. It teaches Claude to drive the EffectCraft desktop app through its MCP/CLI; the app itself is free and open-source, but installing it and allowing agent access are separate acts on the owner's machine and are not part of adding this entry. No paid service, subscription or API key is involved. The standard `prepare_library.py` intake copies this guide and the authored skill with checksum verification; it does not install or activate anything.

## Source and scope
Owner-provided authored skill (ArtCraft craft series), shared through main on 26 November 2026. Technique source credited inside the file: Envato's free After Effects mega course by Dave Bode, merged with standard motion-design practice; the file's verification notes mark which parts come from the transcript and which from practice. Distinct from the library's other EffectCraft entries (13, 45, 47), which are workflow skills for specific video products; this entry is the craft reference for the compositor itself. Untested on a live render in this library.

Checked: 26 November 2026.

---

# LightCraft Lightroom Pro

## When to use
Cull, organise and develop photos like a pro in LightCraft, the free open-source Lightroom-style raw editor from ArtCraft, driven by Claude through its MCP/CLI: import and organisation, culling, the full develop workflow (crop, exposure, white balance, tone, colour, masks, curves, grading, detail), presets, a look-check loop, and export. Non-destructive throughout: originals stay untouched, edits are settings.

## How to use
Read `authored/lightcraft-lightroom-pro/SKILL.md` once LightCraft is installed, then give it the job, for example:

> Use lightcraft-lightroom-pro: cull this shoot to the best twenty, develop them with a consistent natural grade, and show me three previews before you export anything.

The skill connects headless or to the live app, calls `list_controls` once and uses the app's exact slider ids and ranges (never guessed), renders photos to look at them before and after, and confirms output path and name before overwriting. LightCraft's README states about 61% parity with Lightroom, so the skill confirms a feature exists before promising it.

## Setup and local intake
A normal Markdown file in `authored/lightcraft-lightroom-pro/SKILL.md`. It teaches Claude to drive the LightCraft desktop app through its MCP/CLI; the app itself is free and open-source, but installing it and allowing agent access are separate acts on the owner's machine and are not part of adding this entry. No paid service, subscription or API key is involved. The standard `prepare_library.py` intake copies this guide and the authored skill with checksum verification; it does not install or activate anything.

## Source and scope
Owner-provided authored skill (ArtCraft craft series), shared through main on 26 November 2026. Technique sources credited inside the file: Envato's free Lightroom Classic beginner course by Andrew Childress (organisation and culling) and a wildlife photographer's ten-step raw editing process (edit workflow); the file's verification notes mark which lessons were read directly and which reflect standard practice. Sibling to the PhotoCraft and EffectCraft craft entries (67, 68); this entry owns photo organisation and raw development. Untested on a live shoot in this library.

Checked: 26 November 2026.


---

# Claude design repos: top picks from the Chase AI video

## When to use
Seven extra free design repos from Chase AI's video "Watch This Before You Design Anything With Claude Again" (https://youtu.be/N-vO8lhdxS4): Awwwards + Jury (juliobsz/skills), Site Clone (cth9191/site-clone), React Bits (DavidHDev/react-bits), Awesome DESIGN.md (VoltAgent/awesome-design-md), Oil Motion (oil-oil/oil-motion), Animate (cth9191/animate) and Blender to Web (cth9191/blender-to-web). It also holds the video's rule: pick one lead design skill per project (existing site: Impeccable; new artistic site: Taste Skill; templates: Hallmark; award-grade: /awwwards). Never run two lead design skills on the same project.

## How to use
Read guides/70-claude-design-repos-top-picks.md and pick one tool for the task. Try a new design skill on a branch or copy first; these edit real UI code. Do not run any of them across Konsiar without reviewing the diff.

## Setup and local intake
Nothing is installed by adding this entry. Each repo's own setup is in the guide (for example `npx skills add juliobsz/skills -g` for Awwwards + Jury). React Bits is MIT + Commons Clause: fine inside Konsiar's own sites, not fine in a template pack you sell. Blender to Web shows no license on its repo page, so check its LICENSE file before reusing code.

## Source and scope
Video analysed 30 November 2026; every repo fact was checked on the repo's own page. Paid items from the video (SerpApi sponsor, Chase AI masterclass, React Bits Pro) and two niche Blender repos (AnyMachine, Blueprint) were left out.

Checked: 30 November 2026.


---

# Claude animation skills: reels from one typed line, no footage

## When to use
Eleven Claude skills that render finished reel animations locally: 3D cartoon explainer, stick-figure, Kurzgesagt-style space, 3D map route, exploded view, low-poly, Minecraft voxel, line art and graph styles. Type one line, it renders on your Mac with three.js, GSAP and HyperFrames, checks the frame against Instagram's safe area, and the narrated styles ship a free local voice with no API key. Creates footage where AutoClip cuts existing footage.

## How to use
Read guides/71-claude-animation-skills.md. Install once (ffmpeg, Node 18+, Python), then call a skill by name, for example "/map-route home to the gym, 2.8 km". Works as plain skills, so free-tier Claude can use them as pasted context too.

## Setup and local intake
Setup is in the guide (git clone plus install.sh, or the Claude Code plugin marketplace). Nothing is installed by adding this entry. Review generated code before running it.

## Source and scope
Source: https://github.com/artemnovitckii/claude-animation-skills (MIT, 2.1k stars). Demos: novitckii.com/resources/animation-skills. No paid services required.

Checked: 7 December 2026.

---

# GPT-SoVITS: few-shot voice cloning, local

## When to use
Clone a voice from about one minute of audio (or 5 seconds zero-shot) and generate speech in English, Japanese, Korean, Cantonese or Chinese. Runs locally with a WebUI, MIT, free. The voice layer for a Jarvis-style assistant and for narrated reels from entry 71.

## How to use
Read guides/72-gpt-sovits.md. Only clone voices with the owner's explicit permission.

## Setup and local intake
Python project with WebUI and a Train in Colab option; several GB of models on first run. Setup is in the guide. Nothing is installed by adding this entry.

## Source and scope
Source: https://github.com/bilibili/GPT-SoVITS (MIT, 64k stars). Keep cloned voices private to projects the voice owner approved.

Checked: 7 December 2026.


---

# AutoClip: open-source OpusClip, local reel cutting

## When to use
Turn long videos, links or livestream replays into ready-to-post vertical clips with speaker tracking, captions, covers, titles and publish copy, all local with zero subscription. Ships an MCP server so an agent can drive it, and an AI Style Cloner that turns any viral reference clip into a reusable brand template. Cuts existing footage where entry 71 creates footage.

## How to use
Read guides/73-autoclip.md. Desktop app from the repo; offline mode with Ollama plus Whisper.

## Setup and local intake
Setup is in the guide. Nothing is installed by adding this entry.

## Source and scope
Source: https://github.com/zhouxiaoka/autoclip (MIT, 19k stars). Approved 30 November 2026.

Checked: 7 December 2026.

---

# Orca: a fleet of coding bots on your own subscription

## When to use
Open-source agent IDE: bots you can task from Slack, Linear, GitHub or your phone that come back with tested PRs, parallel worktrees, agent orchestration, schedules and triggers, and a mobile app that pings you when an agent needs you.

## How to use
Read guides/74-orca.md. The app is free (MIT) but bots run on your own agent subscription; with only free-tier Claude this stays parked until a subscription returns.

## Setup and local intake
Desktop, mobile and remote server from orca.dev or the repo releases. Nothing is installed by adding this entry.

## Source and scope
Source: https://github.com/stablyai/orca (MIT, 146k stars, YC-backed). Approved 30 November 2026. Bots open real PRs: review before merging.

Checked: 7 December 2026.


## Motion - animation library for React and JavaScript

Motion (motion.dev, formerly Framer Motion): the MIT-licensed production animation library for React and plain JavaScript. Springs, gestures, enter/exit, scroll-linked and layout transitions. Free; Motion+ is an optional paid add-on. Guide: `guides/75-motion.md`. Built into `/web-design` as the `motion` part. Source: https://github.com/motiondivision/motion
