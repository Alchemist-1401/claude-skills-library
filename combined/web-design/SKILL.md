---
name: web-design
description: >-
  One command for all website and interface design. New company, product, shop and SaaS sites,
  landing pages, hero sections, dashboards and app screens; redesign, polish, critique and audit;
  fixing a UI that looks generic or AI-made; typography, colour, usability, micro-interactions and
  motion; claude.ai artifacts and prompts for Lovable, Bolt or v0. Picks one lead design system for
  the job, uses the others only where they agree with it, and checks the finished build in a real
  browser. Use whenever a website or interface is being designed, built, restyled, reviewed or
  animated.
---

# Web design

{{common}}

## 1. Choose one lead

Exactly one. Two design systems on one project fight over tokens, type scale and motion. Take the first row that fits, say in a line which lead you chose, and read its guide in full.

| The job | Lead |
|---|---|
| The user names a system or style source (Hallmark, Impeccable, taste, MotionSites) | that one |
| Native iPhone or iPad screens | `ios-hig-design` |
| Existing UI that "looks AI-made", vibecoded or generic | `unslop` |
| Any other work on existing UI: polish, critique, audit, redesign a part, dashboards, app screens, design system | `impeccable` |
| New company, product, shop, cafe, hotel, studio or SaaS site | `design-taste-frontend` |
| New site where the user wants to choose between looks or themes | `hallmark` |
| Cinematic or award-style hero or landing page, or a prompt for Lovable, Bolt, v0 or Cursor | `motionsites-web-builder` |
| One new component or section with no existing system | `frontend-design` |

If the project already has a DESIGN.md, tokens or a component library, the lead works inside them. Redesigning the identity needs the user to ask for it.

### Lead notes

- **design-taste-frontend.** Its frontmatter hook does not run here, so run its gate yourself: `node SKILL_DIR/parts/design-taste-frontend/scripts/gate.mjs --start ...` before the page exists and `gate.mjs index.html` before you call it done, with the other checks its guide lists. It needs Node 22+ and Chrome or Chromium. Its house rules (one section per screen, no captions under pictures, and so on) apply to its own builds only, and the brief's own words still beat them.
- **impeccable.** Its launcher downloads a small program the first time it runs. Ask before letting it. If the user says no or it fails, follow the guide's "launcher unavailable" path: read the project directly.
- **hallmark.** Skip its paid image-generation step.
- **motionsites-web-builder.** The sponsor advertisement in the original has been removed. Its example prompts and media shelf are not included; design from its techniques and craft references.

## 2. Work in this order

1. **Brief.** What it is, who it is for, the one main action, real material (logo, photos, screens, prices, copy), stack. Ask once, only what changes the design.
2. **Words before pixels.** Real copy first. If the message is unclear, say so and fix it before styling.
3. **Direction.** One concrete direction taken from the product itself: type, colour, spacing, one signature idea.
4. **Build** with the lead's own method, in the project's own stack.
5. **Look.** Render it and look at it at 1440, 1024, 768 and 390 wide. Fix, and look again.
6. **Audit** (section 5).

## 3. Rules that hold whichever lead you use

- Colour, type, spacing and radius come from tokens, not one-off values.
- Nothing invented: no made-up metrics, testimonials, client logos, awards or reviews. A placeholder is marked as one.
- Photographs and fonts you are licensed to use. AI-generated imagery only if the user asks.
- Body text contrast at least 4.5:1; visible keyboard focus; touch targets about 44px; no horizontal scroll at 390.
- Motion has a job, eases out on entry, and respects `prefers-reduced-motion`. UI feedback stays around 150 to 300ms. No scroll-jacking unless the brief wants a cinematic scroll piece.
- Avoid the generated-page tells unless the brand really asks: purple-to-blue gradients, an all-capitals eyebrow over every heading, one coloured word in the headline, rows of identical icon cards.

## 4. Specialists

Open one when the task needs it. It advises; the lead decides.

| Need | Part |
|---|---|
| Palettes, font pairs, product patterns, chart types, stack notes (searchable data) | `ui-ux-pro-max` (never overrides a palette or theme the lead has set) |
| Aesthetic direction and avoiding defaults | `frontend-design` |
| Hierarchy, spacing, colour and depth look amateur | `refactoring-ui` |
| Choosing, pairing and setting type | `web-typography` |
| Usability review, navigation, forms | `ux-heuristics` |
| People are confused: affordances, feedback, mental model | `design-everyday-things` |
| Buttons, toggles, loading, empty and success states | `microinteractions` |
| Gestures, drag, swipe, springs, fluid motion on the web | `apple-design` |
| Production animation in React or JavaScript: springs, gestures, enter/exit, scroll-linked, layout | `motion` |
| Animating React or Vue components (Radix, Base UI, shadcn) | `animate-ui`, if this build includes it |
| A named text effect | `text-fx-cookbook` (only when the effect is wanted) |
| Awwwards-level ambition | `top-design` |
| A ruthless "what do we cut" review, on request | `steve-jobs-design-review` |
| Blank page to live site, message first | `create-website` (its messaging and conversion steps are in `/marketing`) |
| An elaborate claude.ai artifact | `web-artifacts-builder` |
| Screenshots and behaviour checks with Playwright | `webapp-testing` |

Not part of this skill, install only if the user asks: awwwards and jury scoring (juliobsz/skills), site-clone (cth9191/site-clone), React Bits components (MIT with Commons Clause: use them in a site, never resell them), awesome-design-md brand references, oil-motion scroll animation, blender-to-web, three.js skills (cloudai-x/threejs-skills).

Logos, layout and diagrams belong to `/graphics`; sales copy and conversion to `/marketing`; search visibility to `/seo`.

## 5. Finish audit

Do not audit from memory. Open the lead guide again, go through its rules and checks against the finished build, and run its scripts where it has them. Then check section 3. Report: lead used, widths looked at, checks run with their results, anything left failing or not checked.
