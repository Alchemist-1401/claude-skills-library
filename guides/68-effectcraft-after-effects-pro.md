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
