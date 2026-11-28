# Claude video editing stack (10 GitHub repos)

## When to use
Edit or generate video with Claude instead of a timeline editor: cutting footage, turning long videos into Shorts/Reels, polishing talking-head takes, building motion graphics or 3D scenes, or rendering video from HTML. This entry bundles the ten repositories from one Instagram carousel into one map so you can pick the right tool for the job instead of installing all ten.

## How to use
Read the map below, pick the one repo that fits the task, then ask Claude to use it, for example:

> Use ghost-editor on this raw talking-head take: cut the stumbles, pick the Clean OS style, render a vertical reel with captions. No cloud services, no paid APIs.

The ten, in the carousel's order:

1. **HyperFrames** — https://github.com/heygen-com/hyperframes
   Claude writes HTML, HyperFrames renders it to MP4. Open-source (Apache 2.0), Node 22+, free and local. Already in this library: it is the render engine inside the motion-briefs and launch-video entries and the Nov 16 Vox-style brief. Install only as the renderer for those; nothing new to add.
2. **ffmpeg-skill** — https://github.com/kajisho5/ffmpeg-skill
   Gives Claude Code, Cursor or any MCP client 42 local FFmpeg tools to cut, trim, caption and export clips, then check its own output. No cloud, no API keys, Python standard library. Free. This is the general-purpose "edit my footage" pick.
3. **Whisper** — https://github.com/openai/whisper
   OpenAI's speech-recognition model. Turns the speech in any video into timestamped text so Claude can edit by words. Free, runs locally. A component, not a skill: claude-shorts and ghost-editor already bundle faster-whisper; install standalone only for custom transcription work.
4. **yt-dlp** — https://github.com/yt-dlp/yt-dlp
   Downloads video and audio from YouTube and thousands of other sites, ready to edit. Free (Unlicense). Already used inside this library's Claude Watch entry; the downloader to reach for whenever a task starts from a link. Respect each site's terms and copyright.
5. **claude-shorts** — https://github.com/AgriciDaniel/claude-shorts
   Turns long videos into vertical Shorts/Reels with animated captions. Claude Code runs a 10-step interactive pipeline (transcribe, score segments, you approve picks, Remotion renders 1080x1920 with captions, platform-optimized export). MIT, free; GPU optional but speeds up transcription. The pick for repurposing longform into shorts.
6. **ghost-editor** — https://github.com/kurbaitaev/ghost-editor
   Raw talking-head take in, polished reel out: cuts the stumbles and renders in 19 caption-and-motion styles (Clean OS, Seoul list, Explainer, Telestrator and more). MIT, free, renders locally on Mac. The pick for talking-head reels.
7. **Motion Skills (iArt)** — https://github.com/iart-ai/motion-skills
   56 open-source skills in 19 installable packs teaching motion-graphics craft: kinetic typography, data-driven charts, explainers, TikTok/Reels, 3D and WebGL, lower thirds, b-roll, with a render-screenshot-check loop so Claude inspects its own output. Free; the hosted iart.ai service is separate and not needed. Install only the pack for your audience (e.g. tiktok-video-skills).
8. **Awesome Claude Video Skills** — https://github.com/zhuyansen/awesome-claude-video-skills
   A list, not a skill: 554 video-related repos, each read and security-graded, with a live filter page (agentskillshub.top/best/claude-video-skills/) refreshed every 8 hours. Their tested picks: explainroo for a finished film fast, onetake for a single-idea film, remotion-dev/skills to build your own design in Remotion. Use this to find anything this entry does not cover; treat its grades as one opinion, not a guarantee.
9. **Three.js Skills** — https://github.com/cloudai-x/threejs-skills
   Gives Claude Code current, verified three.js knowledge (r186, React Three Fiber 9.8, WebGPU/TSL) plus a Common Mistakes list of outdated patterns models still write. Free (`npx skills add cloudai-x/threejs-skills`). The pick for 3D scenes and animations on the web; overlaps the 3D packs inside entry 7.
10. **MotionClone** — https://github.com/LPengYang/MotionClone
    Research code, not a Claude skill: a training-free framework that copies the motion from a reference video onto new AI-generated clips (arXiv 2406.05338). Free and open, but needs a local GPU and a video-generation model, and its outputs need the same review as any generated media. Only for experiments in AI video generation, not for ordinary editing.

Choosing fast: footage to cut → 2; long video into shorts → 5; talking-head reel → 6; motion graphics or animated charts → 7; 3D on the web → 9; render HTML to MP4 → 1; find more → 8.

## Setup and local intake
Each repo installs on its own; none needs a paid service, MCP subscription or API key for its core workflow. Skills-format repos install with `npx skills add <owner>/<repo>` or by copying into `~/.claude/skills/`; tool repos (Whisper, yt-dlp) install with pip or a package manager. Nothing here is bundled into this library's intake; install per task.

## Source and scope
From the Instagram carousel by @getintoai shared by the owner 25 November 2026: https://www.instagram.com/p/DgLSyhCE52l/ ("10 GitHub repositories to automate video editing with Claude"). The creator gates a file behind a comment keyword; per library rule the gate was not used and every repo was read from the slides and verified against its live repository the same day. The carousel's "edit videos with Claude" framing is loose: entries 3, 4 and 10 are tools or research code, not Claude skills, and are marked as such above. Entries 1 and 4 were already in this library's workflows before this carousel. No license over the creator's content is asserted.

Checked: 25 November 2026.


[exit code: 0]
