---
title: "marketing-film"
description: Give the narration-to-finished-film step list for one video
argument-hint: <video code, e.g. fda-2>
doc-id: "mb-430259fb"
updated: "2026-11-30"
---
# Marketing film

Video: $ARGUMENTS

## Read first
1. `/mnt/c/data-mybizz-mgt/marketing/task-spec-sheets/film-production.md`
2. `/mnt/c/data-mybizz-mgt/marketing/task-spec-sheets/narration-voices.md` and `video-tools.md`
3. The video's English script in `marketing/scripts/`.
4. `marketing-plan.xlsx` Video Plan: this video's task rows and status.
5. Check what already exists (read-only): `brand-assets/done-audios`, `wip-videos`, `done-videos`, `~/video_explainer/projects/$ARGUMENTS`.

## Rules
- Use the commands exactly as the spec sheets define them. Never invent tool options.
- Claude Code runs on the subscription: commands must unset `ANTHROPIC_API_KEY` as the spec sheet states.
- Kokoro pace 0.85. Sarah `bf_lily`, Brian `bm_daniel`. One audio file per scene: `<video>-en-sNN.wav`.
- Colours Professional Blue `#0200BD` and `#004FDA` on white.
- Long renders (3–4 hours) may run overnight; say so with the estimate.

## Output
- **State:** what exists, what is missing (max 5 bullets).
- **Steps:** complete numbered list, each labelled WSL terminal / OpenShot / back to Claude, full commands starting with `cd`, one command per step, with what counts as success.
- **Plan update:** the Video Plan rows to set to Done or WIP.
