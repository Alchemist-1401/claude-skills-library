---
name: lightcraft-lightroom-pro
description: Teaches Claude to cull, organise and develop photos like a pro in LightCraft (the free, open-source Lightroom-style raw editor from ArtCraft) through its MCP/CLI. Covers import and organisation, culling, the develop workflow (crop, exposure, white balance, tone, colour, masks, curves, grading, detail), presets, a look-check loop, and export.
---

# LightCraft Lightroom Pro

LightCraft is non-destructive: originals stay untouched, edits are settings. Claude drives it through MCP (headless or connected to the live app). Lightroom technique applies one to one, with LightCraft's own control ids.

Sources of technique: Envato, "Lightroom Classic Tutorial for Beginners | FREE COURSE" by Andrew Childress (https://www.youtube.com/watch?v=DVWB7JQopDk) for organisation and culling, and Simon d'Entremont, "My 10 step RAW EDITING PROCESS in Lightroom Classic" (https://www.youtube.com/watch?v=KWswNF5G4-s) for the edit workflow. LightCraft's README states about 61% parity with Lightroom overall, so confirm a feature exists before promising it.

## 0. Connect

- Headless: `lightcraft-cli mcp --library DIR [FILES/FOLDERS]` (persistent library). Live app: start `lightcraft --control 7980`, then `lightcraft-cli mcp --connect 127.0.0.1:7980`. A library can be open in one program at a time.
- Tools: `import`, `query_photos`, `select_photos`, `list_controls` (every develop slider with id, range, default, current value), `get_develop`, `set_develop {values:{controlId:number}}`, `apply_preset`, `crop`, `render_photo` (look at it), `render_preview`, `export`, `command_list`/`command_run`/`command_batch`. Connect mode adds `screenshot`, `click`, `press_key`, `pointer_gesture` (brush strokes, gradients).
- Slider ids look like `light.exposure`, `effects.clarity`, `wb.temp`, `wb.tint`. Call `list_controls` once and use exact ids and ranges.
- CLI: `lightcraft-cli render in.dng -o out.jpg --set light.exposure=0.7`.

## 1. The look-check loop

Never edit blind.
1. `render_photo` (1024 px) and look. Write down what the picture needs: subject, mood, problems.
2. Change a few sliders with `set_develop`. Every change is undoable.
3. Render again and compare to the previous, also toggle Before (`\`), side by side (`Y`), split (`Shift+Y`) in the app.
4. Check clipping (`J`) and the histogram so highlights and shadows are not lost. Check at 100% for noise and halos before export.

## 2. Import and organise (course lessons)

- Import to a fixed folder structure by capture date, e.g. `{date:%Y}/{date:%Y%m%d}` plus a short descriptive name added to the shoot folder. Rename folders inside the app, never in Finder/Explorer, or the links break.
- Back up originals to a second drive. Use copy import, keep sidecar/XMP.
- Smart previews or embedded previews speed up large shoots.
- Metadata workflow: flags (pick/reject) for culling, colour labels for status (e.g. red = needs client approval, blue = needs Photoshop-style work), 1 to 5 stars to rank, keywords with a controlled vocabulary (use "cat", never "cat" and "feline"). Filter on stacked metadata to find anything quickly.

## 3. Culling

- Go fast: pick (`P`) or reject (`X`), auto advance on. First pass removes technical failures (blur, closed eyes, bad exposure). Second pass picks the best of each set. Third pass stars the keepers; 3+ stars go to the client or final set.
- Delete rejects only after a final review.

## 4. Develop workflow (the order that works)

1. Crop and straighten first (`crop`, `angle`). Compose for the subject, avoid tight edges, keep room for movement. Square or 4:5 for social.
2. White balance: eyedropper on something neutral, or set temp/tint. Fix casts before tone.
3. Exposure and global tone: set Exposure for the overall brightness. Prefer slightly bright capture, lower exposure if highlights are bright but recoverable. Then Highlights down to recover sky and bright areas, Shadows up to open, Whites and Blacks to set the endpoints (without clipping unless intended). Keep some contrast.
4. Presence: Texture for fine detail, Clarity for midtone punch (watch halos and brightness), Dehaze for atmosphere (push negative for haze, positive for clarity). Do not stack all three high.
5. Colour: Vibrance before Saturation. Color Mixer (8 bands: hue, saturation, luminance) to fix specific hues: bluer sky, calmer greens, warmer skin. Colour Grading wheels for look: warm highlights, cool shadows is the classic.
6. Tone Curve: a gentle S for contrast, lifted blacks for a matte look. Per-channel curves for colour looks.
7. Local adjustments (masks): treat subject and background separately instead of one global edit. Subject mask: modest exposure and shadows, a little clarity and texture, lower highlights to compensate. Background mask: slight darker or cooler to push the subject forward. Sky mask: recover and add colour. Radial mask for vignette-like focus. Linear gradient for skies and foregrounds. Brush for eyes (brighter, slightly more contrast, a little noise reduction for gloss), and for blown edges (lower highlights). Combine Add/Subtract/Intersect; invert as needed.
8. Detail: noise reduction only as needed (high ISO), sharpening mostly on the subject via mask.
9. Effects last: subtle vignette, grain only if the style wants it.
10. Final check at 100%, Before/After, then export.

## 5. Rules of taste

- Edit for the story. Match one look across a set: copy settings or apply one preset to the group, then tweak each photo's exposure and white balance.
- Natural skin: avoid pushing orange saturation, keep skin luminance smooth.
- Do not crush blacks or blow whites by accident. Watch banding in skies when pushing contrast.
- Monitor note from the workflow video: keep screen brightness around 80 to 85%, otherwise edits come out too dark everywhere else.
- Wildlife: eyes matter most. Shadows slightly negative for contrast on the subject, clarity modest.
- Landscapes: protect highlight detail in the sky, lift foreground shadows, add depth with dehaze and a graduated mask.
- Portraits: soft contrast, protect skin tones, local eye and face lift.
- Black and white: use the B&W mix to darken skies and lift foliage; add contrast with a curve.

## 6. Presets and batch

- `apply_preset` for looks, with `amount` to dial strength. Save the user's favourite settings as a preset. For a shoot: develop one hero, sync to the others, then adjust.

## 7. Export

- `export` with format `jpg` for web/social, long edge about 2048 (web) or 1350 wide (Instagram 4:5), quality 80 to 90, sRGB. `tif` 16-bit for print/handoff. `format:"original"` writes an XMP sidecar with the edits.
- Keep originals and the library. Confirm output path and name before overwriting.

## Verification notes

- From the course transcripts: catalog vs cloud versions, import and folder structure, filtering by date, flags/labels/stars/keywords workflow, caps-lock auto advance, pick/reject culling, the subject/background separate-masking approach, eye treatment, crop-first order. The remaining develop guidance reflects standard Lightroom practice, mapped to LightCraft control ids from its README. The Envato course fetch covered only its first portion, so its develop-module lessons were not read directly.
