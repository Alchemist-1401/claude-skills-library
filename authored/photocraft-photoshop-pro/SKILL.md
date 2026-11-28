---
name: photocraft-photoshop-pro
description: Teaches Claude to edit photos and composite images properly in PhotoCraft (the free, open-source Photoshop-style editor from ArtCraft) through its MCP/CLI. Use for retouching, cutouts, compositing, colour correction, text on images, social graphics and PSD work. Covers layer discipline, selections, masks, adjustment layers, healing, sharpening, export, and a look-check loop so Claude stops making blind edits.
---

# PhotoCraft Photoshop Pro

PhotoCraft mirrors Photoshop's model: layers, masks, adjustment layers, selections, smart objects, PSD files. Everything Photoshop teaches about technique applies. What changes is the hands: Claude drives PhotoCraft through its command registry (500+ commands), not by clicking.

Source of the technique: Learn It Anytime, "Photoshop Full Course Tutorial (6+ Hours)", instructor Dave Cassudo (https://www.youtube.com/watch?v=ZbvLJ5XtPpA). The lesson content is merged with standard professional retouching practice. PhotoCraft's own README says it is early alpha: "much of Photoshop's feature surface exists in some form" but it is not yet a full replacement. If a command misbehaves, say so and use a documented alternative route, do not pretend it worked.

## 0. Connect and discover (do this first, every session)

- Launcher: ArtCraft Launcher > Settings > AI agents > "Let AI agents use Craft apps", then Add next to Claude. Restart Claude. (If agents cannot connect, check Edit > Preferences > AI Integrations.)
- Headless CLI fallback: `photocraft-cli run in.psd --cmd <id> --params '<json>' --out out.png`, `photocraft-cli batch --actions grade.json --in ./raw --out ./graded`, `photocraft-cli mcp`.
- Never guess command ids. Ask the app: list commands with a filter (`layer.`, `filter.`, `select.`, `image.`, `file.`), read the parameter docs, then run. Known examples: `filter.sharpen.smartSharpen` (params like `{"amount":80}`), `layer.newAdjustmentLayer.curves` (params like `{"points":[[0,0],[64,48],[192,212],[255,255]]}`).
- The agent can only read and write inside the folders allowed in Preferences > AI Integrations. Work there. Never overwrite the user's original: save a working copy first.

## 1. The look-check loop (the missing piece)

Claude is bad at photo editing when it edits blind. Always:
1. Render a preview of the current state and actually look at it. Note concrete problems (too dark, halo at the edge, colour cast, soft focus, crop).
2. Make ONE small change group.
3. Render again. Compare to the previous. Keep, soften or undo.
4. Stop when the image serves its purpose. Over-editing is the usual failure.
Use histogram/Info readouts for exposure and colour, not just eyeballing. Check at 100% zoom for halos, mask edges and noise before export.

## 2. Non-destructive rules (the habits the course drills)

- Work in layers. Rename every layer (double-click in Layers panel) so the stack is readable: "blue BG", "subject", "curves tone".
- Layer order is front-to-back: top of the stack is in front. Dragging a layer between two others places it between them in the picture. Use this for depth (an object behind a building edge).
- Save the working file as PSD first (keeps layers), then export JPEG/PNG. PNG for transparency, JPEG for photos and small files, with the quality slider to trade size for fidelity.
- Prefer adjustment layers, masks and smart objects over direct pixel edits. Rasterize a layer only when a pixel tool needs it (e.g. Delete after a selection).
- Hold Shift while resizing to keep proportions. Lock/unlock the Background layer before treating it as a normal layer.
- "In order to affect it, you have to select it": make the selection or the layer active before any edit.

## 3. Selections: choose the right tool

- Quick Selection (W group): paints a selection by contrast edges. Best for busy scenes (sky with clouds). Add/Subtract modes. Brush size with `[` and `]`.
- Magic Wand: selects by similar colour. Best for flat colour areas (plain blue sky, white studio). Tolerance and Contiguous matter.
- Object Selection, Lasso (L), Polygonal/Magnetic Lasso, Marquee (M). Use Object Selection first for people and products, then refine.
- Always refine: grow/shrink, feather 0.5 to 2 px for photos, Select and Mask style edge cleanup, then output as a layer mask, not as a hard delete.
- Hair and fur: select, refine edge, decontaminate colours, output to a new layer with mask. Check against a contrasting background.

## 4. Masks

- White reveals, black hides, grey is partial. Paint on the mask with a soft brush to blend. Gradient on a mask for smooth fades.
- Clipping masks to confine an adjustment or texture to one layer.
- Fix halos by shrinking the mask 1 px and feathering slightly, or by painting along the edge with a low-opacity brush.

## 5. Colour and tone correction (adjustment layers, in this order)

1. Levels or Curves for global exposure and contrast. A gentle S-curve for contrast. Set black and white points with the histogram.
2. Colour balance / White balance: neutralise casts using an eyedropper on something that should be grey (Curves grey eyedropper or Photo Filter).
3. Vibrance first, Saturation sparingly. Vibrance protects skin.
4. Selective Color or Hue/Saturation for individual hues (sky bluer, foliage less neon).
5. Dodge and burn on a neutral 50% grey layer set to Soft Light for local contrast and sculpting.
6. Colour grade last: gradient map or colour lookup (.cube) at 10 to 30% opacity.
Each lives on its own adjustment layer so it can be dialled back.

## 6. Retouching

- Spot Healing for small blemishes and dust, Healing Brush and Patch for textured areas, Clone Stamp when pattern must be copied exactly. Do it on a new empty layer with "Sample All Layers" so it stays non-destructive.
- Content-Aware Move and the Remove tool for objects. Inspect the fill at 100%: repeated patterns and smeared edges are the tell.
- Skin: frequency separation or light healing only. Keep pores. Never blur skin flat.
- Eyes: light dodge on the whites and iris, a small contrast bump. Teeth: gentle desaturation of yellow plus slight lift.

## 7. Sharpen, noise, finish

- Reduce noise first (only where needed), sharpen last, at the final output size. Smart Sharpen amount around 40 to 80 for web, radius small. Use a mask so skies and skin are not sharpened.
- Add a subtle vignette or grain only if the style wants it.
- Resize for the target: social 1080 px wide (feed 1080x1350), story 1080x1920, web hero 2000 to 2400 px wide. Export sRGB.

## 8. Compositing and text

- Match light direction, colour temperature, contrast and blur between layers. Add a contact shadow under pasted objects. Match grain.
- Place images as smart objects (Place Embedded) so resizing is lossless.
- Text: live type, limited to two typefaces, strong size contrast, check legibility on mobile size. Add a soft drop shadow or a scrim only when contrast needs it.
- Layer styles (drop shadow, stroke, glow) lightly. Hard, heavy styles read as amateur.

## 9. Task recipes

- Portrait polish: crop > exposure/curves > white balance > heal blemishes > dodge/burn > eyes > sharpen > export.
- Product cutout: Object Selection > refine > mask > clean shadow layer > background > export PNG.
- Social graphic: new document at target size > background > subject cutout > text > export PNG/JPEG, check at phone size.
- Colour correction of a batch: build one action list, apply with `photocraft-cli batch`, spot check three frames.

## 10. Reporting back to the user

State what was changed, show before and after, and list anything the app could not do. Keep the PSD with layers plus the export. Never delete originals.

## Verification notes

- The course covered: workspace, move/transform, layers, saving and formats (PSD, PNG, JPEG), selection tools, depth compositing. Later sections here (retouching, adjustment order, finishing) come from standard professional practice, not directly from that video's transcript, which could only be read for its first portion.
- Command ids other than the two listed must come from the app's own command list.
