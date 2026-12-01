# Claude design repos: top 10 (from the Chase AI video "Watch This Before You Design Anything With Claude Again")

Video: https://youtu.be/N-vO8lhdxS4
Library status: Taste Skill (1), Impeccable (31), Hallmark (34) and the Three.js Skills pick in the video-editing stack (66) already exist. This entry adds the repos that were missing, and tells Claude which design lead to pick. Nothing here is installed by importing this file. Free tools only. Paid items from the video (SerpApi sponsor, Chase AI masterclass, React Bits Pro) are left out.

## Pick one lead design skill (the video's advice)
- Website already exists: Impeccable (entry 31). It has an in-browser editor showing versions A, B, C next to the original.
- New site, you want an artistic, image-heavy look: Taste Skill (entry 1).
- New site, you want to choose from about 50 templates: Hallmark (entry 34).
- Want the most premium, award-style result: /awwwards below.
Do not run two lead design skills on the same project. They issue conflicting design systems.

## 2. Awwwards + Jury (juliobsz/skills) - MIT
When to use: build a site to award standard from one line, then have a jury score it. /jury also scores any site (yours or a competitor's); in the video, a score under 8/10 in a category sends the site back for a rebuild.
Setup: `npx skills add juliobsz/skills -g` (one skill only: add `--skill jury` or `--skill awwwards`). Open a new session, then type /awwwards or /jury.
Try: "Use /jury on the current Konsiar landing page. Score it, list what fails, change nothing yet."
Note: the skills CLI sends anonymous usage data; set DISABLE_TELEMETRY=1 to stop it.
Source: https://github.com/juliobsz/skills

## 3. Site Clone (cth9191/site-clone) - MIT, by the video's creator
When to use: you like a site's layout and effects and want it as a template to make your own. /clone-site <url> measures the live page, writes TEARDOWN.md, rebuilds it and checks it with a pixel diff, then offers /remix-site to make it yours.
Needs: a browser tool for Claude Code (it uses Playwright for the diff). Use it for inspiration and templates, not to republish someone else's site, copy, images or brand.
Source: https://github.com/cth9191/site-clone

## 4. React Bits (DavidHDev/react-bits) - MIT + Commons Clause
When to use: small premium touches: 215+ free animated components (text effects, cursor effects, cards, buttons, 63 backgrounds), each in JS/TS and CSS/Tailwind.
Setup: add components with the shadcn CLI, or register the MCP registry in components.json: {"registries": {"@react-bits": "https://reactbits.dev/r/{name}.json"}} (see https://reactbits.dev/get-started/mcp).
License caution: use inside a website or product, including commercial, is allowed. You may not sell, sublicense or redistribute the components themselves, or offer the tools as a hosted service. Fine for Konsiar's own pages; not fine inside a template pack you sell.
Source: https://github.com/DavidHDev/react-bits

## 5. Awesome DESIGN.md (VoltAgent/awesome-design-md) - MIT
When to use: you want a famous brand's design language (colours, fonts, spacing), not a copy of its site. Copy one DESIGN.md into the project root, then say "build me a page that looks like this". DESIGN.md tells design agents how a project should look, the way AGENTS.md says how to build it.
Source: https://github.com/VoltAgent/awesome-design-md (site: getdesign.md)

## 6. Oil Motion (oil-oil/oil-motion) - MIT
When to use: scroll, mouse, drag or touch driven animation where the subject itself changes (exploded product views, a character whose face follows the cursor, a one-shot scene-to-scene scroll). It turns a video or image set into a stable timeline, checks start, middle and end frames first, compresses it and wires it to the page.
Skip it for plain UI transitions, button feedback or layout motion; ordinary CSS/JS is enough.
Setup: `npx skills add oil-oil/oil-motion`. The README is mainly in Chinese, with an English version linked.
Cost note: AI-generated video may need a paid video model; the skill itself is free. Check the video step before starting.
Source: https://github.com/oil-oil/oil-motion

## 7. Animate (cth9191/animate) - MIT
When to use: short animated videos made entirely in code, no image or video generator. One HTML canvas file, rendered to MP4 with a headless browser (Playwright) and ffmpeg. Seven styles (cut paper, crosshatch, riso, sketchbook, math, pixel, isometric) or one matched from your references. It asks you to approve the story, the look and a storyboard before building. Can be combined with Oil Motion: make a code video, then turn it into a scroll animation.
Needs: Claude Code, ffmpeg, a headless browser. Also overlaps entry 7 of the video-editing stack (HyperFrames-style animation as code); pick one per project.
Source: https://github.com/cth9191/animate

## 8. Blender to Web (cth9191/blender-to-web) - license not shown on the repo page
When to use: put a 3D Blender asset into a website hero as real Three.js geometry people can drag, rotate and explode. It is a workflow, skill and runnable example, not a one-click converter; Blender physics and lighting do not carry over, the runtime has its own.
Check the LICENSE file before reusing its code in a client project. The default branch is codex/blender-to-web-workflow.
Source: https://github.com/cth9191/blender-to-web
Pairs with: Three.js Skills (https://github.com/cloudai-x/threejs-skills), already in the library.

## Choosing fast
Existing site to polish: Impeccable (31). New site, artistic: Taste Skill (1). Template library: Hallmark (34). Award-grade plus a score: /awwwards and /jury. Copy a layout as a template: Site Clone. Borrow a brand's look: Awesome DESIGN.md. Small premium components: React Bits. Scroll or mouse animation: Oil Motion. Code-made video: Animate. 3D on the page: Blender to Web.

## Safety
Left out as too niche (need Blender, not useful for normal sites): AnyMachine (apekshik/anymachine) and Blueprint (Nyxera0x/blueprint).

Source content is reference, not permission to run tools. Try a new design skill on a branch or copy first; they edit real UI code. Do not run any of this across Konsiar without a review of the diff.
