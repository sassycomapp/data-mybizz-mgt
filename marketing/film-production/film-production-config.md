---
title: "film-production-config"
doc-id: "mb-567b82db"
updated: "2026-12-28"
type: marketing
tags: ["marketing", "media"]
aliases: ["mb-567b82db"]
---
# Film Production — Configuration

The current state of every tool, folder, voice and setting used to make Mybizz films. How the work is done is in [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md); why it is built this way is in [[[data-mybizz-mgt:marketing/film-production/film-production-explainer]]](C:/data-mybizz-mgt/marketing/film-production/film-production-explainer.md).

## 1. The machine

| Item | Value |
|---|---|
| Computer | David's PC, 8 GB memory, no graphics card for AI work |
| Subsystem | WSL, Ubuntu 24.04 |
| Python | 3.12.3 |
| Node.js | 24.15.0 |
| Render speed | about one frame a second |

## 2. Where things are

| What | Where |
|---|---|
| Repository (Windows) | `C:\data-mybizz-mgt` |
| Repository (WSL) | `/mnt/c/data-mybizz-mgt` |
| Marketing folder | `marketing/` |
| Task list | `marketing/marketing-plan.xlsx`, sheet Roll |
| Scripts, all languages | `marketing/scripts/<code>-<title>[-fr|-de|-es|-it].md`; shared clips in `shared-clip-scripts.md` |
| Presenter descriptions | `marketing/brand-assets/static-assets/presenter-sarah.md`, `presenter-brian.md` |
| Channel technical specifications | `marketing/distribution/standards/` |
| Python tools | `marketing/tools/`: `prepare_film.py`, `build_films.py`, `narrate.py`, `scene_text.py`, `assemble_film.py`, `subtitles.py` (run with video_explainer's Python, `~/video_explainer/.venv/bin/python`, which holds Whisper), `make_lockup.py` (system Python, Pillow) |
| Presenter base images | `marketing/brand-assets/static-assets/` |
| Finished clips and films | `marketing/brand-assets/done-videos/` |
| Voice files | `marketing/brand-assets/done-audios/` |
| Work in progress | `marketing/brand-assets/wip-videos/` |
| Video engine | `~/video_explainer` in WSL; each film is a project in `~/video_explainer/projects/<video>` |
| Build log | `~/video_explainer/projects/mybizz-build-log.txt` |
| Narration tools | `~/tools/kokoro` (Python environment `~/tools/kokoro/.venv`); Piper voice files in `~/tools/kokoro/piper-voices` |
| Help-video recorder | `~/help-videos` in WSL |
| Temporary files | `C:\temp` (WSL `/mnt/c/temp`) |
| Master video copies | `G:\My Drive\mybizz-videos\`, one folder per category |

Video and audio files stay on David's PC and on the master-copy drive. Neither kind of file is ever stored in GitHub.

## 3. Naming

| Item | Name |
|---|---|
| Video codes | `fda-1` to `fda-6`, `cs-1` to `cs-6` (long-form marketing); `exp-fda-0` to `exp-fda-6`, `exp-cs-0` to `exp-cs-8` (explainers); `sc-1` to `sc-4` (shared clips) |
| Shared clips | `sc-1` marketing outro, `sc-2` explainer outro, `sc-3` teardown intro, `sc-4` teardown outro |
| Scene narration | `<video>-<lang>-sNN.wav`, for example `fda-1-en-s03.wav` |
| Intro clip | `<video>-intro-<lang>.mp4` |
| Shared clip file | `sc-N-<lang>.mp4` |
| English scene pictures | `wip-videos/<video>-scenes-en.mp4` |
| Language scene pictures | `wip-videos/<video>-pictures-<lang>.mp4` (translated on-screen text) and `wip-videos/<video>-scenes-<lang>.mp4` (those pictures with the language's narration) |
| Film before subtitles | `wip-videos/<video>-<lang>-unsubtitled.mp4` (English too: `<video>-en-unsubtitled.mp4`) |
| Short before subtitles | `wip-videos/<video>-short-N-<lang>-unsubtitled.mp4` (portrait) and `wip-videos/<video>-short-N-square-<lang>-unsubtitled.mp4` (square) |
| Subtitle file | `wip-videos/<video>-<lang>.ass` (film); `wip-videos/<video>-short-N-<lang>.ass` (portrait Short); `wip-videos/<video>-short-N-square-<lang>.ass` (square Short) |
| Short text | `wip-videos/<video>-short-N-<lang>.txt`, the Short's narration, one paragraph a line |
| Words Whisper heard | `wip-videos/<picture file name without .mp4>.words.json`, saved next to the picture file |
| Contact lockup | `marketing/brand-assets/mybizz-lockup-contact.png` (1000 × 479, made by `make_lockup.py`) |
| Finished film | `done-videos/<video>-<lang>.mp4`, with subtitles and lockup |
| Finished Short | `done-videos/<video>-short-N-<lang>.mp4` (portrait) and `done-videos/<video>-short-N-square-<lang>.mp4` (square), with subtitles and lockup |
| Language codes | `en`, `fr`, `de`, `es`, `it` |

## 4. Tools

Every tool is free. None needs a card, a billing account or an API key of its own.

| Tool | Where | Version | Purpose |
|---|---|---|---|
| Claude Code | WSL | 2.1.330 | Draws scenes for video_explainer |
| FFmpeg | WSL | 6.1.1 (Ubuntu package 7:6.1.1-3ubuntu5) | Cuts, joins, converts and burns in subtitles |
| video_explainer | WSL, `~/video_explainer` | Remotion 4.0.242 | Turns a script into animated scenes and renders the scenes |
| Kokoro | WSL, `~/tools/kokoro` | Kokoro-82M (Apache 2.0) | English, French, Spanish and Italian narration |
| Piper | WSL, `~/tools/kokoro` | `piper-tts` 1.8.0 | German narration |
| OpenShot | Windows | 4.1.1 | Hand edits, teardown intro and outro |
| OBS Studio | Windows | 33.0.3 | Records a prospect's website for teardowns |
| Playwright | WSL, `~/help-videos` | 1.65.1, with Chromium | Records help videos from the real app |
| Google Flow | Browser, Mybizz Google account | Omni 1.1 Flash | Presenter clips |

### 4.1 Claude Code

- **Install:** `cd ~ && curl -fsSL https://claude.ai/install.sh | bash`
- **Sign-in:** `claude`, then the option **Claude account with subscription**. Claude Code uses David's Claude plan, and its use counts towards that plan's allowance. The **Anthropic Console** option is never used, because it bills per request.
- **Folder:** Claude Code starts inside `~/video_explainer`, never in the home folder, and trusts that folder.
- **Check:** `cd ~ && claude --version` prints the version. `cd ~/video_explainer && env -u ANTHROPIC_API_KEY claude auth status` shows `"authMethod": "claude.ai"`.

### 4.2 FFmpeg

- **Install:** `cd ~ && sudo apt update && sudo apt install -y ffmpeg`
- **Check:** `cd ~ && ffmpeg -version | head -1` prints the version.
- **Subtitle filter check:** `cd ~ && ffmpeg -hide_banner -filters | grep " subtitles "` prints one line naming the `subtitles` filter. The filter is present in version 6.1.1 (checked 2026-12-05). It draws subtitles with the libass library.
- **Font:** the subtitle style in section 7 uses Roboto. Without Roboto, the subtitle filter uses a wider fallback font and the lines look larger than planned. **Install:** `cd ~ && sudo apt install -y fonts-roboto`. **Check:** `fc-list | grep -i roboto` lists the Roboto files. The font is installed before the first burn-in.

### 4.3 video_explainer

Open source (MIT licence), `https://github.com/prajwal-y/video_explainer`. Its scenes are drawn by Remotion, which renders each frame in a hidden browser. `config.yaml` sets `llm.provider: "claude-code"`, so scene drawing works through Claude Code on David's Claude plan. Narration is imported as Mybizz's own voiceover.

**Install, in this order:**

1. `cd ~ && git clone https://github.com/prajwal-y/video_explainer.git`
2. `cd ~/video_explainer && sudo apt install -y python3.12-venv && python3 -m venv .venv && .venv/bin/pip install -e .`
3. `cd ~/video_explainer/remotion && npm install`
4. The libraries Remotion's hidden browser needs on Ubuntu: `cd ~ && sudo apt install -y libnss3 libdbus-1-3 libatk1.0-0 libgbm-dev libasound2t64 libxrandr2 libxkbcommon-dev libxfixes3 libxcomposite1 libxdamage1 libatk-bridge2.0-0 libpango-1.0-0 libcairo2 libcups2`

**Rules:**

- Commands run from `~/video_explainer` with its own Python: `.venv/bin/python -m src.cli <command>`.
- Every video_explainer command starts with `env -u ANTHROPIC_API_KEY`. `~/.bashrc` sets an `ANTHROPIC_API_KEY`, which Claude Code would use, and bill, before David's subscription. The prefix hides the key for that one command.
- Every Remotion render names its project with `PROJECT=<name>` before the render command. Without it, Remotion looks for an example project that is not installed, and stops.
- `npm audit fix` is never run. The packages it lists are used only on David's PC to build videos, and the fix upgrades packages and can break video_explainer.
- Updates to video_explainer, Remotion or any package happen only when David decides.

**Check (render test):** the test project `projects/render-test` holds an empty scene list. This renders one second of the built-in demo scene, and passes when `render-test.mp4` is listed with its size:

```
cd ~/video_explainer/remotion && PROJECT=render-test npx remotion render src/index.ts ThreeDemo ~/render-test.mp4 --frames=0-29 --gl=swangle && ls -lh ~/render-test.mp4
```

### 4.4 Patches applied to video_explainer

Seven changes make video_explainer work for Mybizz films. After any reinstall, each command is run again; each command changes nothing when its change is already in place, and each has a check.

1. **Whisper with PyAV 16.1.** Whisper reads sound files through PyAV. PyAV 19 dropped an option Whisper uses, and 16.1 is the newest version that works with Whisper and installs ready-made on this PC.

```
cd ~/video_explainer && .venv/bin/pip install faster-whisper && .venv/bin/pip install "av==16.1.0" --only-binary=:all:
```

2. **A current Claude model.** video_explainer names a retired model, `claude-sonnet-4-20250514`, in `config.yaml` and in its program code. Every mention is replaced by `sonnet`, which Claude Code maps to the current Sonnet model.

```
cd ~/video_explainer && sed -i 's/model: "claude-sonnet-4-20250514"/model: "sonnet"/' config.yaml && grep -rl "claude-sonnet-4-20250514" src | xargs -r sed -i 's/claude-sonnet-4-20250514/sonnet/g'
```

3. **Claude subscription, never the API key.** This is the `env -u ANTHROPIC_API_KEY` prefix of section 4.3. Check: `cd ~/video_explainer && env -u ANTHROPIC_API_KEY claude auth status` shows `"authMethod": "claude.ai"`.

4. **Scene checks by the TypeScript compiler only.** video_explainer's quick brace check reads every apostrophe in on-screen text or comments (for example "YOU'RE", "customer's") as the start of a quotation, reports false errors, and its automatic repair then damages correct files. The automatic repair and the quick check are switched off; the TypeScript compiler, which builds the video, remains as the check.

```
cd ~/video_explainer && sed -i 's/return verifier.verify_scenes(scenes_dir, auto_fix=True)/return verifier.verify_scenes(scenes_dir, auto_fix=False)/' src/scenes/generator.py && sed -i 's/basic_errors = self._run_basic_syntax_check(scenes_dir)/basic_errors = []  # Mybizz: TypeScript compiler only; the basic check misreads apostrophes/' src/scenes/syntax_verifier.py
```

5. **Animations that tolerate equal timing points.** Remotion's `interpolate` stops the whole render when two timing points are equal (for example a fade-out that starts where the scene ends: `[896, 916, 1268, 1268]`). The installed Remotion 4.0.242 is changed so that `interpolate` moves an equal point forward by a millionth of a frame, which is invisible, in its three copies under `remotion/node_modules/remotion/dist`. After any change to Remotion's files, Remotion's build cache is cleared, or the render keeps using the old code.

```
cd ~/video_explainer/remotion && L='  inputRange = (function (r) { r = Array.from(r); for (let i = 1; i < r.length; i++) { if (!(r[i] > r[i - 1])) r[i] = r[i - 1] + 1e-6; } return r; })(inputRange); \/\/ Mybizz: strictly increasing ranges' && for f in $(grep -rl "^function interpolate(input, inputRange, outputRange, options) {$" node_modules/remotion/dist); do grep -q "Mybizz: strictly increasing" $f || sed -i "s/^function interpolate(input, inputRange, outputRange, options) {$/&\n$L/" $f; done && rm -rf node_modules/.cache
```

   **Check:** `grep -rl "Mybizz: strictly increasing" ~/video_explainer/remotion/node_modules/remotion/dist | wc -l` prints `3`. Reinstalling Remotion (`npm install`) removes this change.

6. **A correct Reference component.** Every scenes step writes `scenes/components/Reference.tsx` from a template in `src/scenes/generator.py`. The template holds each brace twice (`{{`), as Python text templates do, so the file is written through `.format()`, which turns each pair into the single brace the TypeScript compiler expects.

```
cd ~/video_explainer && sed -i 's/f.write(REFERENCE_TEMPLATE)$/f.write(REFERENCE_TEMPLATE.format())  # Mybizz: single braces/' src/scenes/generator.py
```

   **Check:** `grep -c "Mybizz: single braces" ~/video_explainer/src/scenes/generator.py` prints `1`.

7. **Level text boxes.** The scene instructions in `src/scenes/generator.py` (section "Typography Requirements") carry the rule "Keep every panel, card and note level; never rotate text boxes", so no scene draws a tilted panel, card or sticky note.

```
cd ~/video_explainer && grep -q "Level text (Mybizz)" src/scenes/generator.py || sed -i '/^  - Citations: 14-16px scaled$/a - **Level text (Mybizz)**: Keep every panel, card and note level; never rotate text boxes.' src/scenes/generator.py; grep -c "Level text (Mybizz)" src/scenes/generator.py
```

   **Check:** the last command prints `1`.

The message "FutureWarning: The `fitz` API is deprecated" appears at the start of every video_explainer command. The message comes from a document-reading library that Mybizz films do not use, and needs no action.

### 4.5 Narration tools

| Item | Value |
|---|---|
| English, French, Spanish, Italian | Kokoro (Kokoro-82M, Apache 2.0), Python package `kokoro` |
| German | Piper (`piper-tts` 1.8.0) with Piper voice files |
| Installed in | `~/tools/kokoro` (Python environment `~/tools/kokoro/.venv`) |
| Piper voice files | `~/tools/kokoro/piper-voices` |
| Helper | `espeak-ng` (installed with `apt`); Kokoro needs the helper for French, Spanish and Italian |
| Sound format | WAV, 24,000 Hz, mono (Kokoro); WAV (Piper) |
| Network | None needed once installed; no account, key, card or daily limit |

Both tools run on the processor in under 1 GB of memory, at about the speed of speech.

**Install, in this order:**

1. Kokoro's engine (PyTorch for processors without a graphics card):

```
cd ~ && mkdir -p ~/tools/kokoro && cd ~/tools/kokoro && python3 -m venv .venv && .venv/bin/pip install --upgrade pip && .venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
```

2. Kokoro and its language helper:

```
cd ~/tools/kokoro && sudo apt-get update && sudo apt-get install -y espeak-ng && .venv/bin/pip install "kokoro>=0.9.4" soundfile
```

3. Piper and its German voices:

```
cd ~/tools/kokoro && .venv/bin/pip install piper-tts && mkdir -p piper-voices && cd piper-voices && ../.venv/bin/python -m piper.download_voices de_DE-kerstin-low de_DE-thorsten-medium
```

Kokoro downloads each voice from Hugging Face (`hexgrad/Kokoro-82M`) the first time that voice is used and keeps the voice on the PC. The messages "unauthenticated requests to the HF Hub" and "Defaulting repo_id to hexgrad/Kokoro-82M" are expected and need no action.

**Check:** the single-line test in [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md), process P3, writes a playable file.

### 4.6 OpenShot

- **Install:** the Free EXE Installer (64-bit) from `https://www.openshot.org/download/`, default settings.
- **Check:** OpenShot opens from the Start menu.

### 4.7 OBS Studio

- **Install:** the Windows installer from `https://obsproject.com/download`, default settings.
- **Settings** (Auto-Configuration Wizard, **Optimize just for recording**):

| Setting | Value |
|---|---|
| Recording encoder | Hardware (QSV, H.264), so recording does not slow the PC |
| Recording quality | High quality, medium file size |
| Base (canvas) resolution | 1366 × 768, the size of David's screen |
| Output resolution | 1280 × 720 (720p) |
| Frames per second | 30, as for every Mybizz video |

- **Check:** OBS opens, and **Start Recording** records the screen.

### 4.8 Playwright

- **Install:** `mkdir -p ~/help-videos && cd ~/help-videos && npm init -y && npm install -D @playwright/test && npx playwright install --with-deps chromium`
- **Check:** `cd ~/help-videos && npx playwright --version` prints the version.

### 4.9 Google Flow

| Item | Value |
|---|---|
| Account | the Mybizz Google account, `mybizzlive@gmail.com` |
| Project | "Mybizz Presenters" |
| Presenter cards | one character card each for Sarah and Brian; the card carries face, clothes and Google Flow voice |
| Daily limit | set by David's Google Flow credits; eight clips a day at present |

The base image of each presenter is never made again once clips exist.

## 5. The presenter voices

Each presenter has one fixed narration voice per language, chosen by ear. The voices are ready-made: neither tool copies the presenter's Google Flow voice, so each narration voice is the closest match chosen by ear. Kokoro's British English voices speak British English by themselves (language code `b`).

| Presenter | Language | Tool | Language code | Voice |
|---|---|---|---|---|
| Sarah | English (British) | Kokoro | `b` | `bf_lily` |
| Sarah | French | Kokoro | `f` | `ff_siwis` |
| Sarah | Spanish | Kokoro | `e` | `ef_dora` |
| Sarah | Italian | Kokoro | `i` | `if_sara` |
| Sarah | German | Piper | — | `de_DE-kerstin-low` |
| Brian | English (British) | Kokoro | `b` | `bm_daniel` |
| Brian | French | Kokoro | `f` | `ff_siwis` |
| Brian | Spanish | Kokoro | `e` | `em_alex` |
| Brian | Italian | Kokoro | `i` | `im_nicola` |
| Brian | German | Piper | — | `de_DE-thorsten-medium` |

Brian's French, Spanish, Italian and German voices are confirmed by ear before his first translated narration.

**Voices on the PC at present:** Piper `de_DE-kerstin-low` and `de_DE-ramona-low` in `~/tools/kokoro/piper-voices`; Kokoro `bf_lily`, `bm_daniel`, `ef_dora`, `ff_siwis` and `if_sara` in the Hugging Face cache (`~/.cache/huggingface/hub/models--hexgrad--Kokoro-82M`). Brian's `em_alex`, `im_nicola` and `de_DE-thorsten-medium` are downloaded the first time each is used. Kokoro downloads from Hugging Face without an account or key, and the speech-recognition model for word timing (`faster-whisper-base`) is in the same cache.

## 6. Pace settings

| Language | Narration pace |
|---|---|
| English | 0.85, 15% slower than the voice's own pace (1.0) |
| French, German, Spanish, Italian | 1.0, the voice's own pace |

Both are the defaults of `narrate.py`. For Piper, the tool turns the pace into a length scale of 1.0 divided by the pace. The reason for the two paces and the natural-pace check are in [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md), process 6.2.

## 7. Subtitles

Subtitles are burned into every finished film and Short (process P11). The style is set here once, and every subtitle file made by `subtitles.py` uses these values. The tool holds the same values in its `FORMATS` table, and this section states the same values. A change is made in both places.

| Setting | Value |
|---|---|
| Subtitle format | Advanced SubStation (`.ass`), built by `marketing/tools/subtitles.py` |
| Font | Roboto (the Mybizz brand font), regular weight; installed in WSL (`fonts-roboto`, 20 files found 2026-12-05); check in 4.2 |
| Text | White, `&H00FFFFFF` |
| Box behind the text | Professional Blue `#0200BD`, fully opaque, written `&H00BD0002` (ASS colours run blue, green, red), 6 pixels of padding, one box for each line |
| Position | Bottom centre (alignment 2) |
| Upload | None. No subtitle file is uploaded to any channel; no channel's automatic captions are used |

**One style, three frame shapes.** The picture size written in the subtitle file is the size of the video it is burned into, so the text is never scaled.

| Setting | Film (`film`) | Portrait Short (`portrait`) | Square Short (`square`) |
|---|---|---|---|
| Picture size | 1920 × 1080 | 1080 × 1920 | 1080 × 1080 |
| Font size | 60 | 72 | 60 |
| Side margin | 80 pixels | 60 pixels | 60 pixels |
| Bottom margin | 60 pixels | 420 pixels, above the platform's buttons | 80 pixels |
| Lines at most | 2 | 3 | 3 |
| Characters a line at most | 53 | 24 | 29 |

The characters a line are the usable width divided by 0.55 of the font size, a wide average that also holds for German.

**Timing and encoding**

| Setting | Value |
|---|---|
| Listening | Whisper (faster-whisper, model `base`, processor, 8-bit), from the Hugging Face cache; no network |
| Listening time | about half the length of the film |
| Subtitle end | last spoken word plus 0.15 seconds; shortest time on screen 0.4 seconds |
| Burn-in quality | H.264, constant quality (CRF) 20, preset slow, 4:2:0 colour |
| Burn-in time | about 1.5 seconds for each second of film (30 seconds of film took 45 seconds, 2026-12-05) |
| Audio | Copied without change |

## 8. Contact lockup

Every finished film and Short carries the Mybizz contact lockup. The lockup is one artwork: the logo mark and the word "Mybizz" over `mybizz.live` and `hello@mybizz.live`, in white on a Professional Blue `#0200BD` rounded panel, the same blue as the subtitle boxes. The word "Mybizz" is never shown alone without the logo.

| Setting | Value |
|---|---|
| Artwork | `marketing/brand-assets/mybizz-lockup-contact.png`, 1000 × 479, drawn from `mybizz-logo-white.png` and Roboto Bold by `marketing/tools/make_lockup.py` |
| Added by | `subtitles.py burn`, in the same FFmpeg pass as the subtitles; `--no-lockup` leaves it out |
| Drawn above | The picture, and below the subtitles |

| Setting | Film (`film`) | Portrait Short (`portrait`) | Square Short (`square`) |
|---|---|---|---|
| Width | 450 pixels | 760 pixels | 400 pixels |
| Position | Top right, 40 pixels from the top and right edges | Centred, 260 pixels from the top | Top right, 40 pixels from the top and right edges |
| Shown | The first 4 seconds and the last 6 seconds | The last 3 seconds | The last 3 seconds |

The film positions were checked on Sarah's intro and outro clips (2026-12-05): the top right corner is clear of her face and the bookshelf. Brian's clips are checked before the first explainer, and the first portrait Short is checked before the portrait position is fixed. The size and position values are held in the `LOCKUP_PLACE` table of `subtitles.py`, and this section states the same values. A change is made in both places.

## Links

- **Uses:** [[[data-mybizz-mgt:marketing/film-production/film-production-explainer]]](C:/data-mybizz-mgt/marketing/film-production/film-production-explainer.md) (the method); [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md) (procedures); [[[data-mybizz-mgt:marketing/film-production/film-production-learnings]]](C:/data-mybizz-mgt/marketing/film-production/film-production-learnings.md) (faults and rules).
- **Topics:** marketing; media.
