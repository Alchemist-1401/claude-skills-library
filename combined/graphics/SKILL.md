---
name: graphics
description: >-
  One command for graphic design, photo and figure work. Logos, brand marks and icons; photo editing,
  retouching, cutouts and compositing in PhotoCraft; culling and developing raw photos in
  LightCraft; page layout in DesignCraft; posters and art pieces; generative art; architecture,
  flow, sequence and data-model diagrams; isometric explanatory figures. Use whenever a logo, image,
  photo, printed page, poster, diagram or technical illustration is being made or edited.
---

# Graphics, photo and figures

{{common}}

## 1. Route by what is being made

| Making | Lead | With |
|---|---|---|
| Logo, brand mark, monogram, app icon, favicon, brand guidelines | `logo-design` | |
| Retouch, cut out, composite or resize a photo | `photocraft-photoshop-pro` | `photocraft-controls` for what the app and its tools really do |
| Cull, organise, colour and develop raw photos | `lightcraft-lightroom-pro` | |
| Multi-page or print layout | `designcraft` | |
| One poster or art piece as PNG or PDF | `canvas-design` | |
| Generative or code-made art | `algorithmic-art` | |
| Boxes-and-arrows diagram: architecture, flowchart, sequence, state, ER, timeline, swimlane, quadrant | `diagram-design` | |
| One technical idea shown as a physical, isometric, interactive object | `anatomy` | |

Diagram or isometric figure: if the reader needs structure or order, use `diagram-design`; if they need to understand how one mechanism behaves, use `anatomy`. Keep one of the two styles across a set of figures.

## 2. Rules for all of it

- Brand files in the project (brand.md, DESIGN.md, logo, palette, fonts) come first.
- **Never overwrite an original.** Work on a copy, keep layers or edits reversible, export under a new name.
- The Craft apps are young. Discover command ids and parameters from the running app (`command_list`) instead of assuming; verify the saved file by opening or rendering it. If an app is not reachable, say so and ask before using something else.
- Look at what you made: render, inspect at full size and at the smallest size it will be used, fix, look again.
- Logos: original work only. The reference library is for learning how marks are built, never for tracing. Do not redraw or alter another company's logo. A search for similar marks is not a trademark clearance; say so.
- Logo delivery: vector master, one-colour and reversed versions, a small-size version, and PNG exports.
- Fonts and images must be licensed for the use. Say which fonts a file depends on.
- People in photos: retouch what was asked. Do not change identity, body or context without being asked, and never fabricate an event.
- Publishing a figure to a community gallery needs the user's yes.

## 3. Finish audit

Open the lead guide again and check the finished files against its checklist. Report the files made, their sizes and formats, fonts used, and anything unverified.

Website and interface design belongs to `/web-design`; anything that moves to `/reel`.
