# Claude animation skills (artemnovitckii/claude-animation-skills)

Source: https://github.com/artemnovitckii/claude-animation-skills - MIT, 2.1k stars, added 7 December 2026.
Demos: https://novitckii.com/resources/animation-skills and https://novitckii.com/resources/animation-styles

Eleven Claude skills that make finished reel animations with no footage. You type one line, Claude writes the spec, renders the animation on your own Mac, and checks the result against Instagram's safe area. Free voices for the narrated styles, no API key.

## The skills
- /zach-d-films and /zach-3d-films: 3D cartoon "what if" explainer (three.js people, props, slow-motion impacts, captions timed to your voiceover).
- /stick-figure: stick-figure explainer reel, whip transitions, 1-2 word captions, music and sound effects made in code.
- /minimalistic-graphics and /dan-koe: black-and-white line art.
- /map-route: 3D map route that draws itself with pin drop, ETA countdown and destination card.
- /breakdown: 3D exploded view, every part labelled.
- /graph: minimal line graph with a counting number.
- /low-poly: PS1-era low-poly 3D.
- /minecraft: blocky voxel build.
- /kurzgesagt: flat-vector space scenes.

## When to use
Reels, TikToks and Shorts made from an idea instead of footage. Pairs with AutoClip (entry: autoclip guide) which cuts existing footage; this one creates the footage. Rendering uses three.js, GSAP and HyperFrames, the engine already recommended for Vox-style motion graphics.

## Setup
Needs macOS or Linux with ffmpeg, Node.js 18+ and Python 3.9+. The narrated skills (/stick-figure, /zach-d-films) need Python 3.10-3.13 and about 1 GB of models, downloaded once:

```text
brew install ffmpeg node
git clone https://github.com/artemnovitckii/claude-animation-skills.git ~/claude-animation-skills
cd ~/claude-animation-skills && ./install.sh
./install.sh --voice
```

install.sh links every skill into ~/.claude/skills/. Also packaged as a Claude Code plugin:

```text
/plugin marketplace add artemnovitckii/claude-animation-skills
/plugin install animation-skills@claude-animation-skills
```

Try first: "/graph 0 to 100K followers in 9 months" or "/map-route home to the gym, 2.8 km".

## Scope and caution
Nothing is installed by importing this guide. Review generated code before running it, same as any skill. No paid services required.

Checked: 7 December 2026.
