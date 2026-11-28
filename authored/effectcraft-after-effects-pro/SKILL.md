---
name: effectcraft-after-effects-pro
description: Teaches Claude to build motion graphics, titles, lower thirds and effects compositions in EffectCraft (the free, open-source After Effects-style compositor) through its MCP, CLI and After Effects-style scripting. Covers comps, layers, keyframes and easing, graph editor, masks, shapes, text animators, expressions, precomps, effects, 3D, and rendering, with a render-and-look loop.
---

# EffectCraft After Effects Pro

EffectCraft follows After Effects' model (Project, Composition, Timeline, Effect Controls, 308 effects, expressions, 3D cameras, Render Queue), with `.ecproj` project files (readable JSON). The After Effects technique below applies directly. Claude drives it over MCP.

Source of the technique: Envato, "After Effects for Beginners | FREE Mega Course" by Dave Bode (https://www.youtube.com/watch?v=PWvPbGWVRrU), merged with standard motion-design practice. EffectCraft is young: check what exists before promising an effect.

## 0. Connect and discover

- Headless: `effectcraft-cli mcp` (add `--autosave` to keep work, `--project file.ecproj`, `--gpu`). Live window: start the app with `--control 9877`, then `effectcraft-cli mcp --bridge 9877` to see changes and take screenshots.
- Core MCP tools: `get_project`, `get_comp`, `get_layer`, `get_property`, `set_property`, `add_keyframe`, `add_effect`, `list_effects`, `list_fonts`, `execute_command`, `list_commands`/`describe_command`, `batch` (one undo step), `run_script` (After Effects-style JavaScript), `render_frame`, `save_project`, `undo`, `history`.
- Layers are referenced by id, `"#n"` (1-based from the top) or name. Property paths come from `get_layer`: e.g. `transform/position`, `transform/opacity`, `effects/#1/blurriness`. Times are seconds.
- CLI one-shots: `effectcraft-cli set Main '#1' transform/position '[100,360]' --time 0 main.ecproj --save`, `effectcraft-cli render --comp Main --out main.mp4`.
- Never invent effect names or parameters: `list_effects` and `get_layer` first.

## 1. The render-and-look loop

Motion is judged in time. After every meaningful change:
1. `render_frame` with `times:[...]` returns a contact sheet of several moments. Check start, key moments, end.
2. Look for: element off screen, overlap, unreadable text, jump cuts in motion, clipped edges, wrong easing.
3. Fix, re-render. Only render the real video once the contact sheet is right.
Also test the first frame: the first second decides whether people keep watching.

## 2. Project setup (from the course)

- Make the comp at the right size, frame rate and duration before anything else: 1920x1080 or 1080x1920 for vertical, 24/25/30 fps (30 for social). Set the work area.
- Keep the project tidy: folders for footage, comps, assets. Name layers. Use label colours.
- Turn on autosave. Treat save_project as part of every milestone.
- Panels the course stresses: Project, Composition, Timeline, Effect Controls, Character/Paragraph, Effects & Presets, Render Queue. Disk cache on a fast drive helps preview speed.

## 3. Layers and transforms

- Layer types: solids, shapes, text, footage, nested comps, nulls, adjustment layers, cameras, lights.
- Transform properties: Anchor Point, Position, Scale, Rotation, Opacity. Shortcuts the course teaches: `P` position, `S` scale, `R` rotation, `T` opacity, `A` anchor, `U` all keyframed, `Shift`+key to add a property, `UU` to show modified. Set the anchor point before animating scale or rotation.
- Parenting: parent shapes or text to a null to move groups together. Use nulls as controllers.

## 4. Keyframes and easing (where quality comes from)

- Keyframes set values at times. At least two per animation.
- Never leave linear motion. Apply Easy Ease (F9) as the baseline, then shape curves in the Graph Editor. Natural motion starts slow, accelerates, settles slowly.
- Use the speed graph for feel: sharp ease-out for entrances (fast arrival, soft landing), ease-in for exits.
- Overshoot and settle for friendly UI motion; keep it subtle (3 to 8%).
- Stagger: offset similar layers by 2 to 4 frames for a cascade instead of moving everything at once.
- Motion should have a purpose: guide the eye, reveal hierarchy, never decorate.
- Add via `add_keyframe {layer, path, keys:[{time,value}...], interpolation:"easyEase"}`.

## 5. Shapes, masks, mattes

- Shape layers: rectangle, ellipse, path, with Fill/Stroke and path operators: Trim Paths (draw-on lines), Repeater (patterns), Round Corners, Wiggle Paths, Merge Paths.
- Masks reveal parts of a layer (pen tool is `G`, shape tool `Q`, text tool `Ctrl/Cmd+T`; `T` alone is opacity). Mask modes, feather, expansion, animate mask path for reveals.
- Track mattes (alpha/luma) for text-through-video and wipe reveals.

## 6. Text

- Point and paragraph text, real font shaping. Use `list_fonts` to choose an installed font.
- Text animators with range selectors for letter-by-letter, word, line reveals. Opacity + position + blur per character gives the premium "title" feel.
- Keep margins, hierarchy (one hero line, one support line), and readability at phone size.

## 7. Precomps (nested comps)

- Group layers into a precomp when you need to treat them as one element, reuse them (change the source once, updates everywhere), or apply one effect to several layers.
- To tidy a precomp's bounding box: Region of Interest, then Composition > Crop Comp to Region of Interest (course tip).
- Do not nest endlessly; two levels is usually plenty.

## 8. Effects (use few, use well)

- Categories include blur and sharpen, colour correction (Curves, Levels, Hue/Saturation), generate (Fractal Noise, Gradient Ramp, Stroke), distort, stylize (Glow), time (Echo, Posterize Time), simulation (particles, shatter), transitions, keying.
- Apply with `add_effect {layer, effect, values}`. Layer styles: drop shadow, glow, stroke.
- Premium look recipes: soft glow on highlights (low threshold, low intensity), subtle fractal-noise grain over the top at 3 to 8%, gentle drop shadow with large blur and low opacity, chromatic offset only for glitch styles.
- Use adjustment layers for global grading on top of a whole comp.

## 9. Expressions

- `wiggle(freq, amp)` for organic shake, `loopOut("pingpong")` or `loopOut("cycle")` for loops, `time*N` for constant rotation, linking: `thisComp.layer("Null 1").transform.position`.
- Set through `set_property {..., expression:"..."}`. Test with a contact sheet.

## 10. 3D and camera

- Switch layers to 3D, add a camera and lights for depth, depth of field for focus pulls. Keep the camera move slow and eased.

## 11. Render

- Render Queue: H.264 MP4 for delivery, ProRes (with alpha) for further editing, WebM/Lottie for web. Match the delivery spec: social vertical 1080x1920 H.264. Use the render command from the CLI for batch work.
- Before final: scrub contact sheet, check audio levels if any, check the loop point.

## 12. Task recipes

- Lower third: bar shape wipes in with ease, name text reveals with a mask, hold, exit mirrored. 12 to 20 frames per move.
- Kinetic text: split a sentence into words as separate layers, stagger entrance with scale 80 to 100 plus opacity, key emphasis words with colour.
- Logo reveal: shape trim paths draw the mark, fill fades in, light sweep via gradient ramp matte, 2 to 3 seconds total.
- Social hook (first second): big text or striking visual on frame 1, motion starts immediately, no slow fade-ins.

## Verification notes

- Directly from the course transcript (first portion): workspace/panels setup, preferences (grid, disk cache, auto save), toolbar and shortcuts (pen `G`, shape `Q`, text `Ctrl+T`), precomposing and Region of Interest crop. Keyframing, graph editor, expressions, effects and render sections are standard After Effects practice mapped onto EffectCraft's documented tools.
- Anything the app does not expose yet must be reported, not faked.
