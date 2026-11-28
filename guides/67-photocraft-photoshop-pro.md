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
