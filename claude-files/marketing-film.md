---
title: "marketing-film"
description: Give the narration-to-finished-film step list for one video
argument-hint: <video code, e.g. fda-2>
doc-id: "mb-430259fb"
updated: "2026-12-08"
type: record
aliases: ["mb-430259fb"]
---
# Marketing film

Video: $ARGUMENTS

## Read first
1. `/mnt/c/data-mybizz-mgt/marketing/film-production/film-production-explainer.md` (the process map P1 to P10) and `film-production-reference.md` (the procedures, by process number).
2. `/mnt/c/data-mybizz-mgt/marketing/film-production/film-production-config.md` (tools, paths, voices, patches) and `film-production-learnings.md`.
3. The video's English script in `marketing/scripts/`.
4. `marketing-plan.xlsx` Roll sheet: this video's column and its task status.
5. Check what already exists (read-only): `brand-assets/done-audios`, `wip-videos`, `done-videos`, `~/video_explainer/projects/$ARGUMENTS`.

## Rules
- Use the commands exactly as `film-production-reference.md` defines them. Never invent tool options.
- Claude Code runs on the subscription: commands must unset `ANTHROPIC_API_KEY` as `film-production-config.md` states.
- Narration pace: English 0.85, other languages 1.0. Voices per `film-production-config.md` section 5. One audio file per scene: `<video>-<lang>-sNN.wav`.
- A language film (process P6) is built only when the English film, the language's narration and the language's intro clip exist. Each language film is its own finished film.
- Colours Professional Blue `#0200BD` and `#004FDA` on white.
- Long renders (3–4 hours) may run overnight; say so with the estimate.

## Output
- **State:** what exists, what is missing (max 5 bullets).
- **Steps:** complete numbered list, each step naming its process number (for example P5.7), each labelled WSL terminal / OpenShot / back to Claude, full commands starting with `cd`, one command per step, with what counts as success.
- **Plan update:** the Roll sheet cells to set to Done or WIP.
