# Orca (stablyai/orca)

Source: https://github.com/stablyai/orca - MIT, 146k stars, added 7 December 2026 (approved 30 November 2026). YC-backed, created March 2026, the fastest-growing AI agent repo in the last week of November 2026.

Open-source agent IDE that runs a fleet of bots on your own AI subscription (Claude Code, Codex, Grok and others). Ask a bot from Slack, Linear, GitHub or your phone to fix a bug, and come back to a tested pull request. Desktop app, mobile app and remote runtime.

## When to use
Orchestrate several coding agents at once: parallel worktrees, one agent splitting a big task into worker agents, bot schedules and triggers (weekday 9am runs, PR-opened, check-failed, webhook), and a mobile app that pings you when an agent needs an answer. Bot memory is plain Markdown files (SOUL.md, MEMORY.md) you can read and edit. This is the orchestration layer for a multi-agent setup.

## Cost note
The app is free and open source, but the bots run on your own agent subscription. With only free-tier Claude there is no Claude Code quota to drive them, so this entry is parked until a subscription returns. Alternatives: point it at a cheaper agent CLI it supports.

## Setup
Download from https://orca.dev or the repo releases; desktop, mobile (iOS/Android) and a remote server for SSH hosts and cloud VMs.

## Scope and caution
Nothing is installed by importing this guide. Bots open real PRs: review before merging, same as any agent output.

Checked: 7 December 2026.
