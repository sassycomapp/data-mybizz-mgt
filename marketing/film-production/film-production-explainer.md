---
title: "film-production-explainer"
doc-id: "mb-c6719d85"
updated: "2026-12-28"
type: marketing
tags: ["marketing", "media"]
aliases: ["mb-c6719d85"]
---
# Film Production — Explainer

## What the system is

Mybizz makes its marketing, explainer, help and teardown videos itself, on David's own PC, at no cost. A video starts as a written English script and ends as one finished film per language: English, French, German, Spanish and Italian. Every finished film and Short carries burned-in subtitles in its own language.

This suite is the single home of the method. Four documents divide the facts by kind:

| Document | Holds |
|---|---|
| [[[data-mybizz-mgt:marketing/film-production/film-production-explainer]]](C:/data-mybizz-mgt/marketing/film-production/film-production-explainer.md) | What the system is, how it works, why it is built this way, and the process map |
| [[[data-mybizz-mgt:marketing/film-production/film-production-config]]](C:/data-mybizz-mgt/marketing/film-production/film-production-config.md) | What is installed, where, in which version, with which settings and patches |
| [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md) | Every procedure, step by step, with the full commands |
| [[[data-mybizz-mgt:marketing/film-production/film-production-learnings]]](C:/data-mybizz-mgt/marketing/film-production/film-production-learnings.md) | Faults met, and the rule that follows from each |

Which videos exist, for whom, how long each video runs and where each video is shown is in [[[data-mybizz-mgt:marketing/mybizz-live-marketing-plan]]](C:/data-mybizz-mgt/marketing/mybizz-live-marketing-plan.md), section 6. The progress of each task is recorded only on the Roll sheet of `marketing-plan.xlsx`. Passwords and keys are recorded only in David's password manager. The technical specification each channel accepts is in `marketing/distribution/standards/`.

## How it works

1. **Script.** Claude writes one English script per video, scene by scene. Each scene has the narration and an "On screen" note describing the picture.
2. **Translation.** Claude translates the script into French, German, Spanish and Italian, with the scene structure unchanged.
3. **Narration.** Open-source voice tools (Kokoro and Piper) on David's PC speak each scene of each language and save one sound file per scene.
4. **Presenter clips.** Google Flow makes the presenter's on-camera intro for each video in each language, and the shared outro clips.
5. **Pictures.** video_explainer, with Claude Code on David's Claude subscription, draws the scenes as moving graphics from the "On screen" notes and renders the scenes to a picture track, timed to the English narration.
6. **English film.** FFmpeg joins the intro clip, the rendered scenes and the outro clip. The result is saved in `wip-videos` without subtitles.
7. **Language films.** For each other language, the on-screen text of the scenes is translated and rendered again, the language's narration is fitted to the scene times and checked against the natural speaking pace of that language, and FFmpeg joins that language's intro clip, those scenes and that language's outro clip. The result is saved in `wip-videos` without subtitles.
8. **Shorts.** After a film is finished, video_explainer's Shorts step renders three Shorts from the film's project, in native portrait (never a crop of the film), each with a square copy. The film and the Shorts have no subtitles yet.
9. **Subtitles and contact lockup.** Last of all, FFmpeg burns the subtitles of the film's language into the finished film and into each Short, and overlays the Mybizz contact lockup (logo, wordmark, `mybizz.live` and `hello@mybizz.live`) in one pass. The film and each Short have their own subtitle file, because each has its own frame shape. The timings come from the narration. The subtitled films and Shorts are saved in `done-videos`.
10. **Publishing.** Each language film is its own YouTube video, with its own title, description and playlist.

## The process map

Every procedure in [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md) carries the number of its process. The numbers never change.

| # | Process | Sub-processes | Tool | Run by |
|---|---|---|---|---|
| P1 | English script | write, approve | Claude (`marketing-script` skill) | Claude |
| P2 | Script translation | four languages, "On screen" notes unchanged | Claude (`marketing-translate` skill) | Claude |
| P3 | Narration | per scene, per language; level; German sound sign; listening check | `narrate.py`, Kokoro, Piper | David runs, Claude writes |
| P4 | Presenter clips | intros per video and language; shared clips SC-1 to SC-4; prompt; length limit | Google Flow | David |
| P5 | English film build | 5.1 import, 5.2 word timing, 5.3 draw scenes, 5.4 scene check, 5.5 colours, 5.6 storyboard, 5.7 render in pieces, 5.8 merge, 5.9 save, 5.10 assemble | `prepare_film.py`, `build_films.py`, video_explainer, `assemble_film.py` | David runs, Claude writes |
| P6 | Language film | 6.1 on-screen text translation and render, 6.2 narration fit and pace check, 6.3 assemble | `scene_text.py`, `assemble_film.py` | David runs, Claude translates and checks |
| P7 | Shorts | Shorts rendered by video_explainer's Shorts step in native portrait 9:16 with a square copy; feature clips | video_explainer, Remotion | David runs, Claude writes |
| P8 | Explainer, help and teardown videos | explainers and help videos wait for final app screens; teardowns show a prospect's own website and start in Month 1 | video_explainer, Playwright, OBS Studio, OpenShot | David runs, Claude writes |
| P9 | Publishing | one YouTube video per language film; playlist per language | YouTube | David |
| P10 | Records | task status; file locations; master copies | Roll sheet | Claude and David |
| P11 | Subtitles and contact lockup | 11.1 check inputs, 11.2 build the subtitle file, 11.3 check the file, 11.4 burn in subtitles and lockup, 11.5 check the output; runs last, after the films (P5, P6) and the Shorts (P7) | `subtitles.py`, `make_lockup.py`, Whisper, FFmpeg | David runs, Claude writes |

`build_films.py` runs sub-processes 5.1 to 5.6 for several films in one sequence, so P5 is the most automated process.

## Why the method is built this way

- **Free tools only.** The marketing budget is £0. Every tool uses a free tier or is open source, and none needs a card or a billing account.
- **David's Claude subscription, never an API key.** Scene drawing uses Claude Code signed in with the subscription. Every video_explainer command hides the API key, so nothing is billed per request.
- **No app screens in the first films.** Films FDA-1 to FDA-4 and CS-1 to CS-4 show only problem-focused graphics, so these films are made before the apps are final. Films with app screens and the explainers wait until the screens are final.
- **One finished film per language.** A translated sound track laid under the English intro picture makes the presenter's lips disagree with the voice, and the scene pictures would carry English words. Each language therefore has its own finished film: that language's intro clip, scenes with that language's on-screen text and narration, and that language's outro clip. Each is its own YouTube video. YouTube's automatic dubbing and multi-language audio are not used.
- **Subtitles are burned into the picture.** Every channel accepts the video file only. No channel receives a subtitle file, and no channel's automatic captions are used, so every language shows the same subtitles on every channel.
- **Shorts are rendered in portrait, not cropped.** A 16:9 film cropped to 9:16 keeps about a third of its width and cuts the scene graphics, so each Short is rendered natively in portrait from the film's project.
- **Subtitles are the last step, after the Shorts.** A Short made from a film with burned-in subtitles would have the subtitles cropped at the sides, enlarged with the picture and re-encoded a second time. Each Short is therefore made without subtitles, and the film and each Short get their own subtitle file, built for their own frame shape: film, portrait or square.
- **The lockup names Mybizz in full.** The word "Mybizz" alone is shared by many businesses, so every lockup carries the logo, the wordmark, the website and the email together, white on a Professional Blue panel, the same blue as the subtitle boxes, so it reads on any picture.
- **Subtitles are timed from the narration.** Each subtitle appears when its words are spoken. The script text is used word for word, so the wording matches the script in all five languages.
- **Narration pace is measured, not judged by ear.** David does not speak French or German. A translated scene must fit the time of the English scene and still sound natural to a native speaker. The check uses published average speaking rates in syllables a second, so no listener has to judge it.
- **One sound file per scene.** A fault is repaired by remaking one scene, not the whole film.
- **Renders run in pieces of 1,800 frames.** The PC has 8 GB of memory and no graphics card, and renders about one frame a second. A stopped piece is run again alone.
- **Original files are never overwritten.** A language project is a copy of the English project, and replaced folders are renamed, never deleted. A film before subtitles is kept in `wip-videos`, so the subtitled film can be replaced without losing it.

## Where each kind of fact lives

| Kind of fact | Home |
|---|---|
| Video categories, inventory, presenters, intro and outro rules | [[[data-mybizz-mgt:marketing/mybizz-live-marketing-plan]]](C:/data-mybizz-mgt/marketing/mybizz-live-marketing-plan.md), section 6 |
| Task status | Roll sheet, `marketing-plan.xlsx` |
| Scripts, all languages | `marketing/scripts/` |
| Presenter descriptions and the finished-clip table | `marketing/brand-assets/static-assets/` |
| Clips still to make in Google Flow | `marketing/google-flow-prompts-outstanding.md` |
| Channel technical specifications | `marketing/distribution/standards/` |
| Finished and work-in-progress audio and video | `marketing/brand-assets/` on David's PC only; never in GitHub |
| Tools, versions, patches, voices, paths, subtitle style | [[[data-mybizz-mgt:marketing/film-production/film-production-config]]](C:/data-mybizz-mgt/marketing/film-production/film-production-config.md) |
| Procedures and commands | [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md) |
| Faults and rules | [[[data-mybizz-mgt:marketing/film-production/film-production-learnings]]](C:/data-mybizz-mgt/marketing/film-production/film-production-learnings.md) |

## Links

- **Uses:** [[[data-mybizz-mgt:marketing/film-production/film-production-config]]](C:/data-mybizz-mgt/marketing/film-production/film-production-config.md) (tools and settings); [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md) (procedures); [[[data-mybizz-mgt:marketing/film-production/film-production-learnings]]](C:/data-mybizz-mgt/marketing/film-production/film-production-learnings.md) (faults and rules); [[[data-mybizz-mgt:marketing/mybizz-live-marketing-plan]]](C:/data-mybizz-mgt/marketing/mybizz-live-marketing-plan.md) (which videos).
- **Topics:** marketing; media.
