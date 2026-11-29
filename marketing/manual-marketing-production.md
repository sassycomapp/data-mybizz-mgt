---
title: "manual-marketing-production"
---
# Mybizz Marketing Production Manual

How to make the Mybizz marketing material, task by task, with every path, method, quirk and lesson learned. This is an instruction manual: it explains how to do the work. The state of the work (what is done, what is next) is in the companion file `mybizz-marketing-handover.md`.

Written 2026-11-29. Source of truth for everything below is the repository `data-mybizz-mgt` (GitHub: `sassycomapp/data-mybizz-mgt`, public) and David's PC. Where this manual and a spec sheet in the repository disagree, the spec sheet and the live system win; check, then correct the manual.

---

## 1. Who and what

- **David** is a project manager, not a programmer. He runs commands you give him, makes decisions about intent, and owns every approval. He lives in Knysna, South Africa, and does not speak French or German, so he cannot judge translated content by ear. **You (Claude) are the engineer**: you design, write, check and verify your own work.
- **Mybizz** (company: Mybizz-Live Ltd, UK) sells two products: **Mybizz FDA** (Front Desk Assistant, an AI that drafts replies to customer enquiries for the owner to approve) and **Mybizz CS** (consulting and services platform: website, booking, payments, CRM, email, invoicing). Domain `mybizz.live`.
- **Marketing budget is £0.** Every tool is on a free tier. Money amounts to David are always in GBP.
- **Languages:** English (master), French, German, Spanish, Italian. Every film is released in all five.
- **Presenters:** Sarah (marketing, teardowns; woman about 40) and Brian (explainers and help). Both are AI-generated and every video says so.
- **Channel:** one YouTube channel `@mybizzlive`, signed in as `mybizzlive@gmail.com` (YouTube Studio under that account). Same handle `mybizzlive` on LinkedIn (company page), Instagram, TikTok, Facebook.

## 2. Where things are

| What | Where |
|---|---|
| Repository (Windows) | `C:\data-mybizz-mgt` |
| Repository (WSL) | `/mnt/c/data-mybizz-mgt` |
| Marketing folder | `marketing/` |
| Plan | `marketing/mybizz-live-marketing-plan.md`, `marketing/mybizz-cs-marketing-plan.md` |
| Task list | `marketing/marketing-plan.xlsx`, sheet **Video Plan** (task numbers; Status Done / WIP / blank) |
| Spec sheets | `marketing/task-spec-sheets/` (`film-production.md`, `narration-voices.md`, `video-tools.md`, `social-accounts.md`, others) |
| Scripts (all five languages) | `marketing/scripts/<video>-<name>[-fr|-de|-es|-it].md`; shared clips in `shared-clip-scripts.md` |
| Presenter descriptions | `marketing/media-descriptions/presenter-sarah.md`, `presenter-brian.md` |
| Tools (Python) | `marketing/tools/`: `prepare_film.py`, `build_films.py`, `narrate.py`, `assemble_film.py`, `scene_text.py` (and the obsolete `make_language_tracks.py`, to be deleted) |
| Video and audio files | `C:\data-mybizz-mgt\marketing\brand-assets\` on David's PC only: `done-videos\` (finished clips and films), `done-audios\` (voice files), `wip-videos\` (work in progress), `presenters\` (base images). **Never stored in GitHub.** |
| Video engine | `~/video_explainer` in WSL (open source `prajwal-y/video_explainer`, Remotion 4.0.242); each film is a project `~/video_explainer/projects/<video>` |
| Narration tools | `~/tools/kokoro` (Python env `~/tools/kokoro/.venv`), Piper voices in `~/tools/kokoro/piper-voices` |
| Temporary files | `C:\temp` (WSL: `/mnt/c/temp`) |
| Master video copies | `G:\My Drive\mybizz-videos\` (one folder per category) |

David's machine: 8 GB memory, no graphics card, WSL Ubuntu 24.04, Python 3.12, Node 24. Renders are slow (about 1 frame a second).

## 3. The films

Video IDs: `FDA-1..FDA-6`, `CS-1..CS-6` (long-form marketing, Sarah); `EXP-FDA-0..6`, `EXP-CS-0..8` (explainers, Brian); `SC-1..SC-4` (shared clips: SC-1 marketing outro, SC-2 explainer outro, SC-3 teardown intro, SC-4 teardown outro). Films that show no app screens (FDA-1 to 4, CS-1 to 4) are made now; films with app screens (FDA-5, 6, CS-5, 6 and all explainers) wait until the app screens are final.

Each film has one English script (`marketing/scripts/`), scene by scene, with "On screen" notes, and four translations. A film is 9 to 12 scenes, about 6 to 8 minutes.

## 4. How one film is made (English master)

Run in the WSL terminal, one command at a time; every command starts with `cd`. Every video_explainer command starts with `env -u ANTHROPIC_API_KEY` (hides a key that would otherwise be billed instead of the Claude subscription). Full text with checks: `film-production.md` section 5.

1. **Script** (Claude writes it; the script is never rewritten by video_explainer).
2. **English narration** with Kokoro voice `bf_lily` at pace 0.85: `narrate.py --lang en --voice bf_lily <video>` writes `done-audios/<video>-en-sNN.wav`, one file per scene. Listen to each once.
3. **Import** the script and narration: `prepare_film.py prepare <video>`.
4. **Word timing** (Whisper): `python -m src.cli voiceover <video> --provider manual --audio-dir projects/<video>/recordings`.
5. **Draw the scenes** (Claude Code, 30 to 60 minutes, uses the Claude subscription): `python -m src.cli scenes <video> --force`; then check with `scenes <video> --verify --no-auto-fix` ("All scenes pass syntax verification"). `build_films.py` does steps 3 to 7 in sequence for several films and waits out usage limits.
6. **Colours**: `prepare_film.py brand <video>` (Mybizz blues `#0200BD`, `#004FDA` on white).
7. **Storyboard**: `python -m src.cli storyboard <video>`.
8. **Render** in pieces of 1,800 frames (about 35 minutes each): `python -m src.cli render <video> --gl swangle --frames 0-1799`, then `1800-3599` and so on; the film's length is the "Duration: … frames" line of the first render. The first piece is the look check. Then `render <video> --merge-chunks` joins the pieces into `projects/<video>/output/final.mp4`. Save it as `wip-videos/<video>-scenes-en.mp4`.
9. **Intro clip** (Google Flow, section 7) saved as `done-videos/<video>-intro-en.mp4`.
10. **Assemble**: `cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 assemble_film.py <video>` joins intro + scenes + outro (`sc-1-en.mp4`; explainers add `--outro sc-2`), normalised to 1920x1080, 30 fps, 48 kHz stereo, to `done-videos/<video>-en.mp4`. An existing film is replaced only with `--force` (do not use `--force` on a film David approved without first renaming it).

### One-time setup quirks (already applied on David's PC; re-apply after any reinstall; commands in `film-production.md` section 3)
- Whisper needs PyAV 16.1 exactly (`av==16.1.0`).
- The retired model name in video_explainer is replaced by `sonnet`.
- Scene check uses only the TypeScript compiler (the quick brace check misreads apostrophes and its auto-repair damages good files).
- Remotion `interpolate` is patched to tolerate equal timing points; clear `node_modules/.cache` after any Remotion change; `npm install` undoes the patch.
- `Reference.tsx` template is written through `.format()` (single braces).
- Scene instructions carry the rule "Level text (Mybizz)": no rotated boxes.
- `npm audit fix` is never run; nothing is upgraded unless David decides.

## 5. Narration

- **Voices** (fixed for life; table in `narration-voices.md`): Sarah: en `bf_lily`, fr `ff_siwis`, es `ef_dora`, it `if_sara` (Kokoro), de `de_DE-kerstin-low` (Piper). Brian: en `bm_daniel`, fr `fr_FR-tom-medium` (Piper), es `em_alex`, it `im_nicola`, de `de_DE-thorsten-medium` (Piper).
- **Tool:** `narrate.py` reads the scripts, takes each scene's narration (not headings, not "On screen" lines) and writes `<video>-<lang>-sNN.wav`; existing scene files are skipped (remake one scene by deleting its file and re-running).
- **Pace:** English 0.85 (15% slower than the voice's own pace). fr/de/es/it 1.0, because translations run longer and must fit the English scene time. Do not slow translations to 0.85: they then need speed-ups of 25 to 35%, which sound rushed.
- **Fit and check:** `assemble_film.py --lang <lang>` fits each scene's narration into the English scene's time (speed-up only when too long, pitch unchanged) and checks every scene against the average pace of native speakers (Pellegrino, Coupé, Marsico 2011): fr 7.18, de 5.97, it 6.99, es 7.82 syllables a second. A scene above the limit is "too fast": shorten that scene's translation in `marketing/scripts/<video>-<name>-<lang>.md`, delete its wav, re-run `narrate.py`, re-assemble. David cannot judge French or German himself, so this statistical check is the assurance he relies on.
- **German cedilla bug:** the phonemizer emits `c` + U+0327 for the soft "ch" (ich, nicht); the Piper voice map only knows `ç`. `narrate.py` joins them (NFC) and reports "N split sign(s) joined"; a file reporting "UNKNOWN SIGNS" is not used.
- **Level:** narration is copied to both stereo channels with `pan=stereo|c0=c0|c1=c0`; the default mono-to-stereo downmix lowers the level about 30%, which David noticed as "volume too low". Never change the level of narration.

## 6. Language films (the final design)

**One finished film per language, no YouTube multi-language audio.** Reason: a translated sound track under the English intro picture makes the lips mismatch; David rejected that. Each language film is:

1. That language's Google Flow intro clip (`done-videos/<video>-intro-<lang>.mp4`), untouched (presenter speaks the language, lips match).
2. The scene pictures with that language's narration and that language's on-screen text.
3. That language's outro clip (`sc-1-<lang>.mp4`; explainers `sc-2`).

`assemble_film.py <video> --lang <lang>` builds it to `done-videos/<video>-<lang>.mp4`. For a non-English language it first builds `wip-videos/<video>-scenes-<lang>.mp4` (pictures + fitted narration). The pictures used are `wip-videos/<video>-pictures-<lang>.mp4` if it exists (rendered with translated on-screen text), otherwise the English pictures `<video>-scenes-en.mp4`. (This `pictures` option is added in the latest `assemble_film.py`; check it is pushed.)

First proven film: FDA-1 German with English pictures; David confirmed lip sync, volume and speed were right. His next requirement: on-screen text in the language (section 7).

## 7. Translating the on-screen text (scene_text.py)

Scene pictures contain English words inside the scene TSX files (`projects/<video>/scenes/*.tsx`). Each language gets its own copy of the project, with the words replaced. The English scenes are never changed.

Per film and language (for example FDA-1 German; project `fda-1-de`):

1. Copy the project: `cd ~/video_explainer/projects && [ ! -e fda-1-de ] && cp -r fda-1 fda-1-de && sed -i 's/"id": "fda-1"/"id": "fda-1-de"/' fda-1-de/config.json`.
2. List the texts: `cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 scene_text.py extract ~/video_explainer/projects/fda-1-de/scenes ~/video_explainer/projects/fda-1-de/texts.json` (FDA-1: 449 entries; the same list serves all four languages of one film).
3. Claude fills the `text` field of each entry (empty = keep). Rules: keep brand names (Mybizz, Front Desk Assistant, WhatsApp, Facebook), emoji, the French/German/Spanish demo lines in the "customer's own language" scene, and anything that is a code key or CSS fragment (words such as price, service, time, hold, left, right, solid, dashed, transparent, ellipsis, FR/DE/ES, Lyon, Madrid). Translate day names and times (Di/Mi/Do; 20:42 Uhr), use the narration's vocabulary (German: Anfrage, KI-Empfang, Freigabe, formal Sie; French: demande, accueil IA, vous). Fragments that sit side by side in one sentence (for example "Hi, our" + "boiler has stopped working" + "and it's getting cold.") must be translated in order so they read as one sentence. Text that follows a number (for example "ago") cannot be reordered: put the preposition in the previous fragment (e.g. "✓ An 4 gesendet · vor") and set the later one to a single space.
4. Read-only check before applying: `cd <project>/scenes && grep -nE "(===|!==|==|!=) *[\"'\`]|case [\"']|\.includes\(" *.tsx` and confirm no translated word is in a comparison.
5. Apply: `python3 scene_text.py apply <project>/scenes <project>/texts-de.json <project>/scenes-translated` (it checks every scene still parses; "N texts written").
6. Swap in place without deleting anything: `cd <project> && [ ! -e scenes-en ] && [ ! -e output-en-copy ] && mv scenes scenes-en && mv scenes-translated scenes && mv output output-en-copy`.
7. Render the first piece, look (no cut-off text, every word translated, same layout), then render the remaining pieces (the ranges are the file names in `output-en-copy`: `ls output-en-copy | sed -n 's/^final-frames-\(.*\)\.mp4$/\1/p' | sort -n`), merge, and copy `output/final.mp4` to `wip-videos/<video>-pictures-<lang>.mp4`.
8. Assemble the language film (section 4 step 10 with `--lang`). If `done-videos/<video>-<lang>.mp4` already exists (the earlier English-picture version), first rename it (for example `-english-pictures`), never overwrite.

The scene storyboard (timings) is the English one, copied with the project, so scene lengths do not change.

Time: 3 to 4 hours of rendering per film per language; Claude's part is small (translating about 370 strings per film).

## 8. Google Flow (presenter clips)

- Tool: Google Flow (Video, Ingredients). Settings: **Video, Ingredients, Omni 1.1 Flash, 16:9, 720p, 8 seconds, x1**, with the presenter's **character card** dragged into the prompt box (the card carries face, clothes and Google Flow voice; the prompt never describes the presenter's looks).
- **Limit: two clips a day** (David's credits). Plan the order of clips accordingly; the same account is used all along.
- Prompt template (from `presenter-sarah.md`): `Sarah smiles at the camera and takes a short breath, then speaks warmly, in <language> with natural <language> pronunciation, calmly and clearly: "<the clip's script>". No text on screen.` Leave "in <language> with natural <language> pronunciation" out for English. The silent start makes the voice begin after the animation moves, so the lips match the first word.
- Clip length: 8 seconds carries at most about 18 words (about 2.5 words a second); a 6-second clip about 13. Words shown on screen (`mybizz.live`) are added in assembly, not by Google Flow.
- Intro clips are one or two sentences naming the problem the film answers, per film and per language (5 clips per film). Outros are the shared clips SC-1/SC-2 in five languages.
- Finished clips go to `done-videos/<video>-intro-<lang>.mp4`, and are recorded in the table in `presenter-sarah.md` section 7 and as Done in the Video Plan sheet.
- The base image is never regenerated once clips exist.

## 9. Publishing on YouTube

- Channel `@mybizzlive`, signed in as `mybizzlive@gmail.com` in YouTube Studio (not the viewer settings page).
- Intermediate and Advanced features are enabled; **automatic dubbing is off**; **multi-language audio is not used**.
- **One YouTube video per language film**, each with title, description, tags and the video language set in that language; the video description states the presenter is AI-generated; the altered/synthetic content setting is on. Keyword list is recorded in `social-accounts.md`.
- **One playlist per language** (EN, FR, DE, ES, IT); each language film goes into its playlist so viewers and YouTube find the right language version.
- Uploads start private (Video Plan task "Upload to YouTube (private)"); David releases them on the content calendar.

## 10. Other video categories (not yet started)

- **Shorts** (under 60 seconds, portrait, plus a square copy): three per long-form film, cut from the film in OpenShot by David; feature clips are 15-second Remotion animations made once a feature passes its tests.
- **Explainers** (Brian, 2 to 3 minutes): video_explainer from approved product documents, `factcheck` before the final render.
- **Help videos:** Playwright records the real app per task and language (`~/help-videos`).
- **Teardowns:** OBS records a prospect's own website while Sarah's narration plays (SC-3 intro, SC-4 outro); OpenShot joins them.
- Rules: reading time of on-screen text at least words ÷ 3 + 0.5 seconds; a help or explainer video says only what the approved product documents say.

## 11. Quirks and lessons learned (read before acting)

1. **One design question took a day:** do not build a multi-audio-track YouTube video. Build one finished film per language.
2. **Mono narration must be copied to both channels** (`pan=stereo|c0=c0|c1=c0`) or it plays about 30% quieter.
3. **Do not slow translated narration.** 1.0 for fr/de/es/it, speed up only as much as a scene needs, check the syllable rate.
4. **German cedilla** (section 5).
5. **A claim must be verified, not assumed.** David loses trust fast when a statement ("did not change the pace", "all verified") is wrong. Run the check, then state what you saw.
6. **Counts:** intro clips are 25 English plus 112 translated; keep counts from the Video Plan sheet, not memory.
7. **video_explainer** quirks: always `env -u ANTHROPIC_API_KEY`; the scene generator can draw tilted boxes unless the level-text rule is in place; renders occasionally stop and the piece is run again; the merged `final.mp4` is the one used.
8. **The auto-mode safety checker** on the harness blocks commit/push even when David has approved in general. State repository, files and exact change, ask for explicit permission naming the files, then push; this works.
9. **Quota:** Claude Code scene drawing uses David's Claude subscription (about one session per film); renders and narration use none. Do not start scene drawing for CS-2 to CS-4 until David says so.
10. **Never delete or overwrite his files** without a read-only check first; rename instead (`output-en-copy`, `scenes-en`).
11. **Currency in demo text:** on-screen "$90" and "£85" were left as in the English film; the demo shows each price as written.

## 12. How to work with David

- Exchanges are discussion by default. No artifact, file, prompt, command or change without his express permission. **He does not approve auto mode, emphatically.**
- Before ANY repository write: state the repository, each file and the exact change, and get a yes naming them, every time.
- Settle open points before giving a terminal command. Every command is complete and starts with `cd`. One command at a time, labelled by where it runs (WSL terminal / back to Claude), with the success criterion.
- Reply style: short plain bullets, numbered points and numbered questions, at most about 5 bullets, no jargon, answer only what is asked, say each thing once. Do not push for agreement in discussion mode. Give your recommendation with the question.
- Never patronise; give honest critical assessment; make engineering decisions yourself and ask him only about intent.
- Read the repositories and task lists before replying; check the live state (read-only commands) rather than trusting memory or documents.
- Record every aspect of a task on its spec sheet (`film-production.md` etc.), and update the Video Plan sheet statuses.
- He dictates with speech-to-text, so names can be garbled; document names are lowercase kebab-case.

## 13. Command cheat sheet

```
# Narrate one film in all languages
cd /mnt/c/data-mybizz-mgt/marketing/tools && for lv in fr:ff_siwis es:ef_dora it:if_sara de:de_DE-kerstin-low; do ~/tools/kokoro/.venv/bin/python narrate.py --lang ${lv%%:*} --voice ${lv#*:} fda-1 || break; done

# Build films ahead (steps import to storyboard), and status
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/build_films.py fda-3 fda-4 cs-1
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/build_films.py --status fda-3 fda-4 cs-1

# Render one piece, merge
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1 --gl swangle --frames 0-1799
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1 --merge-chunks

# Assemble a language film
cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 assemble_film.py fda-1 --lang de

# Open a folder in Windows
cd ~/video_explainer/projects/fda-1/output && explorer.exe .
```
