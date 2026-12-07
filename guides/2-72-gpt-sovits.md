# GPT-SoVITS (bilibili/GPT-SoVITS)

Source: https://github.com/bilibili/GPT-SoVITS - MIT, 64k stars, added 7 December 2026. Created January 2024, actively maintained by RVC-Boss and contributors.

Few-shot voice cloning and text-to-speech WebUI. Zero-shot TTS from a 5-second vocal sample; fine-tune with about 1 minute of training data for better similarity. Cross-lingual inference in English, Japanese, Korean, Cantonese and Chinese, even when the training audio is in another language. Ships WebUI tools for accompaniment separation, automatic training-set segmentation, ASR and text labeling, so beginners can build a training dataset. Runs locally; measured inference on an M4 CPU is workable, and there is a Train in Colab button for heavier fine-tuning.

## When to use
Give a voice assistant, reel or explainer a specific voice from a short sample. This is the voice layer for a Jarvis-style assistant that calls and talks, and for narrated reels made with entry 71 (claude-animation-skills), at zero cost. Only clone voices you have permission to use: your own, or ones whose owner agreed. Never clone a client, celebrity or family member's voice without their explicit yes.

## Setup
Python project with a WebUI; see the repo README for install, pretrained models and the Colab option. Needs several GB of models on first run. A GPU helps but is not required for inference.

## Scope and caution
Nothing is installed by importing this guide. Keep cloned voices private to projects the voice owner approved.

Checked: 7 December 2026.
