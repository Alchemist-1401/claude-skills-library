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
