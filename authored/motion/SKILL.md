---
name: motion
description: Production animation for React and plain JavaScript with the Motion library (motion.dev, formerly Framer Motion, MIT). Use when a site or app needs real animation code - springs, gestures (hover, tap, drag), enter and exit, scroll-linked or in-view reveals, layout and shared-element transitions - beyond what plain CSS transitions should carry. Free and open source; the optional paid Motion+ add-on is never required.
---

# Motion: production animation for React and JavaScript

Motion (motion.dev, formerly Framer Motion) is the MIT-licensed animation library for React, with a plain-JavaScript core that also drives Vue. It is the default choice when the lead design system asks for motion that CSS keyframes should not carry: physics springs, gestures, exit animations, scroll-linked values and layout transitions. The lead decides what moves and why; this part decides how to build it.

## Install

```text
npm i motion
```

React: `import { motion } from "motion/react"`. Plain JS: `import { animate } from "motion"` (works on any DOM element). Vue: `motion/vue`. Nothing here needs Motion+, the optional paid add-on; do not suggest it.

## The six patterns that cover most briefs

1. **Enter and exit.** `<motion.div initial={{opacity:0, y:8}} animate={{opacity:1, y:0}}>` and wrap lists in `<AnimatePresence>` so removed items animate out with `exit`. Every removable element that animates in should animate out.
2. **Springs.** `transition={{type:"spring", stiffness, damping}}` (or `bounce`) for anything that should feel physical, like drag releases and menus. UI feedback stays around 150 to 300 ms; use a short duration with an ease-out curve otherwise.
3. **Gestures.** `whileHover`, `whileTap`, `whileFocus`, `whileDrag` on the motion component. Pair hover states with focus states for keyboard users.
4. **In view.** `whileInView` with `viewport={{once:true}}` for reveal-on-scroll, or `useInView` when the trigger drives something else. Reveals ease out, never bounce.
5. **Scroll-linked.** `useScroll` plus `useTransform` to map scroll progress to opacity, scale or position (progress bars, parallax, sticky hero effects). Animate only transform and opacity so the work stays on the compositor.
6. **Layout and shared elements.** The `layout` prop animates reflow automatically; a shared `layoutId` morphs an element between two places (tabs, cards opening into pages). Use sparingly: one shared-element moment per screen.

## Rules that hold on every build

- Respect reduced motion: `useReducedMotion()` (or the CSS media query for plain JS) and swap to opacity-only or instant state changes.
- Animate transform and opacity. Animating width, height or top/left forces layout on every frame.
- Large component trees: wrap in `LazyMotion` with the `domAnimation` feature bundle to keep the bundle small.
- Never animate on every render: drive values through MotionValues (`useMotionValue`, `useTransform`) instead of state when something updates per frame.
- Motion has a job (feedback, orientation, focus). If removing an animation loses nothing, remove it.
- Server-rendered sites: set an `initial` state that matches the server HTML so nothing flashes.

## Boundaries

This is site and app animation. Reels and video motion belong to the reel pipeline (EffectCraft and friends), 3D scenes belong to the three.js skills, and a named text effect goes to `text-fx-cookbook`. Design decisions stay with the lead design system; never let these patterns override its tokens or motion rules.

Source: https://github.com/motiondivision/motion (MIT). Docs: https://motion.dev
