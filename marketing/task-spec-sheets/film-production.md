---
title: "film-production"
---
# Task Spec Sheet — Mybizz Film Production

**Tasks:** every "Scenes and render" task in `marketing-plan.xlsx` (Video Plan sheet), starting with task 42 (FDA-1)
**Owner:** David runs the commands; Claude writes and checks them
**Depends on:** the film's English script (`marketing/scripts/`) and its English narration (`done-audios`, one file per scene)
**Tools:** video_explainer and Claude Code (`video-tools.md`), Kokoro (`narration-voices.md`)

---

## 1. Result

Each long-form film's animated picture track is made by video_explainer on David's PC, timed to Sarah's narration, in the Mybizz colours. The picture track is then joined with the presenter's intro clip and the shared outro clip by `marketing/tools/assemble_film.py`, which uses FFmpeg in WSL; OpenShot is kept for hand edits.

| Item | Value |
|---|---|
| Project folder (WSL) | `~/video_explainer/projects/<video>`, for example `projects/fda-1` |
| Script used | the film's English script, word for word |
| Picture instructions | each scene's "On screen" note |
| Narration used | `done-audios/<video>-en-sNN.wav`, one file per scene |
| Colours | Professional Blue `#0200BD` and `#004FDA` on white |
| Rendered film | `projects/<video>/output/final.mp4` |
| Import tool | `marketing/tools/prepare_film.py` |

---

## 2. How It Works

- **The script is not rewritten.** `prepare_film.py` writes the finished script into the project's script and narration files, so video_explainer's own script-writing steps are never run.
- **The pictures follow the "On screen" notes.** Claude Code draws each scene as moving graphics (shapes, icons, short words, arrows and counters) from its "On screen" note and narration. The films in this sheet show no app screens.
- **The pictures follow the voice.** Whisper, a free speech-recognition tool (`faster-whisper`), listens to each scene's voice file and records when each word is spoken, so each picture appears on its words.
- **The colours are Mybizz's.** video_explainer writes a colour file (`scenes/styles.ts`) with its own blue; `prepare_film.py brand` replaces it with the Mybizz blues before the render.
- **Claude Code usage.** The scenes step runs Claude Code on David's Claude plan: about one Claude Code session per film.
- **Render time.** The PC renders about one frame a second; a 6-to-7-minute film (about 12,000 frames) takes about 3 to 4 hours. Renders run during the day or overnight, with the PC kept on for the whole run.

---

## 3. Set-Up (WSL terminal, once)

1. **Whisper, with PyAV 16.1.** Whisper reads sound files through PyAV; PyAV 19 dropped an option Whisper uses, and PyAV 16.1 is the newest version that both works with Whisper and installs ready-made on this PC.

```
cd ~/video_explainer && .venv/bin/pip install faster-whisper && .venv/bin/pip install "av==16.1.0" --only-binary=:all:
```

2. **A current Claude model.** video_explainer names the retired model `claude-sonnet-4-20250514` in `config.yaml` and in its program code; every mention is replaced by `sonnet`, which Claude Code maps to the current Sonnet model.

```
cd ~/video_explainer && sed -i 's/model: "claude-sonnet-4-20250514"/model: "sonnet"/' config.yaml && grep -rl "claude-sonnet-4-20250514" src | xargs -r sed -i 's/claude-sonnet-4-20250514/sonnet/g'
```

3. **Claude subscription, never the API key.** `~/.bashrc` sets an `ANTHROPIC_API_KEY`, which Claude Code would use, and bill, before David's Claude subscription. Every video_explainer command therefore starts with `env -u ANTHROPIC_API_KEY`, which hides the key for that command only.

**Check:** `cd ~/video_explainer && env -u ANTHROPIC_API_KEY claude auth status` shows `"authMethod": "claude.ai"`.

4. **Scene checks by the TypeScript compiler only.** video_explainer's quick brace check reads every apostrophe in on-screen text or comments (for example "YOU'RE", "customer's") as the start of a quotation, reports false errors, and its automatic repair then damages correct files. The automatic repair and the quick check are switched off; the TypeScript compiler, which builds the video, stays as the check.

```
cd ~/video_explainer && sed -i 's/return verifier.verify_scenes(scenes_dir, auto_fix=True)/return verifier.verify_scenes(scenes_dir, auto_fix=False)/' src/scenes/generator.py && sed -i 's/basic_errors = self._run_basic_syntax_check(scenes_dir)/basic_errors = []  # Mybizz: TypeScript compiler only; the basic check misreads apostrophes/' src/scenes/syntax_verifier.py
```

5. **Animations that tolerate equal timing points.** Remotion's `interpolate` stops the whole render when two timing points are equal (for example a fade-out that starts where the scene ends: `[896, 916, 1268, 1268]`). The installed Remotion 4.0.242 is changed so that `interpolate` moves an equal point forward by a millionth of a frame, which is invisible, in its three copies under `remotion/node_modules/remotion/dist`. After any change to Remotion's files, Remotion's build cache is cleared, or the render keeps using the old code.

```
cd ~/video_explainer/remotion && L='  inputRange = (function (r) { r = Array.from(r); for (let i = 1; i < r.length; i++) { if (!(r[i] > r[i - 1])) r[i] = r[i - 1] + 1e-6; } return r; })(inputRange); \/\/ Mybizz: strictly increasing ranges' && for f in $(grep -rl "^function interpolate(input, inputRange, outputRange, options) {$" node_modules/remotion/dist); do grep -q "Mybizz: strictly increasing" $f || sed -i "s/^function interpolate(input, inputRange, outputRange, options) {$/&\n$L/" $f; done && rm -rf node_modules/.cache
```

**Check:** `grep -rl "Mybizz: strictly increasing" ~/video_explainer/remotion/node_modules/remotion/dist | wc -l` prints `3`. Reinstalling Remotion (`npm install`) removes this change, so the command runs again after any reinstall.

6. **A correct Reference component.** Every scenes step writes `scenes/components/Reference.tsx` from a template in `src/scenes/generator.py`. The template holds each brace twice (`{{`), as Python text templates do, so the file is written through `.format()`, which turns each pair into the single brace the TypeScript compiler expects.

```
cd ~/video_explainer && sed -i 's/f.write(REFERENCE_TEMPLATE)$/f.write(REFERENCE_TEMPLATE.format())  # Mybizz: single braces/' src/scenes/generator.py
```

**Check:** `grep -c "Mybizz: single braces" ~/video_explainer/src/scenes/generator.py` prints `1`.

7. **Level text boxes.** The scene instructions in `src/scenes/generator.py` (section "Typography Requirements") carry the rule "Keep every panel, card and note level; never rotate text boxes", so no scene draws a tilted panel, card or sticky note. The command adds the rule once; run again, it changes nothing.

```
cd ~/video_explainer && grep -q "Level text (Mybizz)" src/scenes/generator.py || sed -i '/^  - Citations: 14-16px scaled$/a - **Level text (Mybizz)**: Keep every panel, card and note level; never rotate text boxes.' src/scenes/generator.py; grep -c "Level text (Mybizz)" src/scenes/generator.py
```

**Check:** `grep -c "Level text (Mybizz)" ~/video_explainer/src/scenes/generator.py` prints `1`.

The message "FutureWarning: The `fitz` API is deprecated" appears at the start of every video_explainer command; it comes from a document-reading library video_explainer does not use for Mybizz films, and needs no action.

---

## 4. Building Films Ahead (terminal 2)

Films are built ahead of rendering, so that each render starts as soon as the one before it ends. Renders run in WSL terminal 1; builds run in WSL terminal 2, independently of the renders. `marketing/tools/build_films.py` takes each film through steps 1 to 5 of section 5 (import, word timing, scenes and their check, colours, storyboard), one film after another. A step that already has its result is skipped (a film's scenes count as drawn only when every scene of its script has a scene file and the check passes), When a scene drawing stops short because the Claude subscription's usage limit is reached, the tool waits 30 minutes and draws that film's scenes again, up to 12 times, so the run carries on by itself once the limit resets. When every scene is drawn but the check finds a fault, only the faulty scene is drawn again, at most twice; a fault that remains stops the run with the file named, and Claude supplies a one-line fix for that file. A run that stops is started again with the same command and carries on where it stopped. Every finished step is written, with the date and time, to `~/video_explainer/projects/mybizz-build-log.txt`.

```
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/build_films.py fda-3 fda-4 cs-1 cs-2 cs-3 cs-4
```

Where every film stands, shown without changing anything:

```
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/build_films.py --status fda-3 fda-4 cs-1 cs-2 cs-3 cs-4
```

A built film is rendered from step 6 of section 5.

---

## 5. Making One Film (WSL terminal, one step at a time)

`fda-1` stands for the film's video ID.

1. **Import the script and narration:**

```
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/prepare_film.py prepare fda-1
```

2. **Time the words (voiceover import):**

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli voiceover fda-1 --provider manual --audio-dir projects/fda-1/recordings
```

3. **Draw the scenes (Claude Code, about 30 to 60 minutes; `--force` redraws scenes that already exist):**

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli scenes fda-1 --force
```

   Then check the scenes with the TypeScript compiler; the check passes with "All scenes pass syntax verification":

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli scenes fda-1 --verify --no-auto-fix
```

4. **Set the Mybizz colours:**

```
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/prepare_film.py brand fda-1
```

5. **Build the storyboard:**

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli storyboard fda-1
```

6. **Render, in one-minute pieces (1,800 frames each, about 35 minutes each):** the first piece is also the look check, watched before the rest are rendered. A piece that stops is run again.

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1 --gl swangle --frames 0-1799
```

   The film's length in frames is the "Duration: … frames" line that this first render prints, because the renderer adds short pauses between scenes; the storyboard's length in seconds is shorter and is not used. The remaining pieces run from `1800-3599` upwards in steps of 1,800, and the last piece ends one frame below that duration (for a duration of 10356 frames, the last piece is `9000-10355`). They run one after another in one command:

```
cd ~/video_explainer && for r in 1800-3599 3600-5399 5400-7199 7200-8999 9000-10355; do env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1 --gl swangle --frames $r || break; done
```

   The pieces are written to `projects/fda-1/output/` as `final-frames-<range>.mp4`; `cd ~/video_explainer/projects/fda-1/output && explorer.exe .` opens that folder in Windows.

7. **Join the pieces** once all are rendered:

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1 --merge-chunks
```

8. **Save the rendered scenes for assembly** in `C:\data-mybizz-mgt\marketing\brand-assets\wip-videos\` as `<video>-scenes-en.mp4`. Work in progress goes in `wip-videos`; `done-videos` holds only finished videos and clips.

**Check:** `projects/fda-1/output/final.mp4` plays, the pictures match the narration, and no app screens, foreign logos or misspelt words appear. A faulty scene is redrawn with `env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli scenes fda-1 --scene <number>`, then steps 4 to 8 run again.

9. **Translate the on-screen text and render each language's scenes** (WSL terminal, then an overnight render per language). The scene pictures carry English words, so each language gets its own copy of the film's scenes. `marketing/tools/scene_text.py` lists every on-screen text and writes translations back; the English scenes are never changed. Brand names, emoji, colours, code names and the Spanish demo lines stay as they are.

   1. Copy the film's project in `~/video_explainer/projects/` to `<video>-<lang>` (for example `fda-1-de`), and in its `config.json` set `"id"` to the new name.
   2. List the texts: `python3 scene_text.py extract ~/video_explainer/projects/fda-1-de/scenes ~/video_explainer/projects/fda-1-de/texts.json` (the file lists each text with its scene and a blank `text` field).
   3. Claude translates every entry into `text`, keeping each text short enough for its box (German and French run about a third longer than English).
   4. Write the translations into a new folder: `python3 scene_text.py apply ~/video_explainer/projects/fda-1-de/scenes ~/video_explainer/projects/fda-1-de/texts.json ~/video_explainer/projects/fda-1-de/scenes-translated`. The tool checks that every scene is still valid code, then the original `scenes` folder is replaced by `scenes-translated` only after a read-only check.
   5. Render the first minute and check that no text is cut off or overflows its box; shorten any translation that does not fit and apply again.
   6. Render the rest overnight, merge the pieces and save the film as `wip-videos/<video>-pictures-<lang>.mp4`. `assemble_film.py` uses this file, in place of the English pictures, when it exists.

   **Check:** every translated scene shows its words in the language, no word is cut off, and the Spanish demo lines are unchanged.

10. **Assemble the finished film for each language** (FFmpeg, a few minutes): `marketing/tools/assemble_film.py` joins that language's intro clip `done-videos/<video>-intro-<lang>.mp4`, the rendered scenes `wip-videos/<video>-scenes-<lang>.mp4` and that language's outro clip `done-videos/sc-1-<lang>.mp4` (marketing films; explainers add `--outro sc-2`). For a language other than English the tool first fits each scene's narration `done-audios/<video>-<lang>-sNN.wav` into its scene time (pace as in "Narration pace" below), with no change of sound level. It brings every part to 1920×1080 at 30 frames a second with 48 kHz stereo sound, and saves the film as `done-videos/<video>-<lang>.mp4`. An existing film is replaced only with `--force`. Each language film is published as its own YouTube video.

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 assemble_film.py fda-1 --lang de
```

**Check:** the finished film opens with the intro clip, runs straight into the scenes, and ends with the outro clip, with no jump in sound level or picture size between the parts, and the lips match the voice in every part.

**Narration pace.** A translated scene must fit the time the English scene gives it and still sound natural to a native speaker. Pace is judged by measurement, not by ear, because the developer does not speak the translated languages.

1. **Pace set:** English is narrated at 0.85, 15% slower than the voice's own pace. French, German, Spanish and Italian are narrated at the voice's own pace, 1.0, because translated sentences run longer than English ones (`narrate.py` defaults; `narration-voices.md`).
2. **Fitted:** each scene's voice has the English scene's narration time plus the 1-second pause before the next scene, less 0.3 seconds kept clear. A voice longer than that is sped up just enough to fit, without changing its pitch.
3. **Checked:** for every scene, the tool counts the syllables of the translated narration and divides them by the final speaking time. The limit is the average pace of native speakers reading aloud (Pellegrino, Coupé and Marsico, 2011, "A cross-language perspective on speech information rate", *Language* 87(3)): French 7.18, German 5.97, Italian 6.99 and Spanish 7.82 syllables a second. A scene at or below the limit is natural; a faster scene is marked "too fast". The syllable count is accurate to within a few percent.
4. **Managed:** Claude shortens the translation of every scene marked "too fast" in `marketing/scripts/<video>-...-<lang>.md`, keeping its meaning and facts. That scene's voice file `done-audios/<video>-<lang>-sNN.wav` is deleted and `narrate.py` is run again for the language (it remakes only missing scenes), then the film is assembled again. This repeats until every scene is at a natural pace.

---

## Progress

| Film | State | Next step |
|---|---|---|
| FDA-1 (EN) | English film finished 2026-11-25: `done-videos/fda-1-en.mp4` | Language films FR, DE, ES, IT (task 72); German film built and approved; on-screen text translation next, then the French, Spanish and Italian films |
| FDA-2 (EN) | English film finished 2026-11-26: `done-videos/fda-2-en.mp4` | Language films FR, DE, ES, IT |
| FDA-3 (EN) | English film finished 2026-11-26: `done-videos/fda-3-en.mp4` | Language films FR, DE, ES, IT |
| FDA-4 (EN) | English film finished 2026-11-27: `done-videos/fda-4-en.mp4` | Language films FR, DE, ES, IT (task 132), after the four translated intro clips (tasks 125 to 128) |
| CS-1 (EN) | English film finished 2026-11-27: `done-videos/cs-1-en.mp4` | Language films FR, DE, ES, IT (task 151), after the four translated intro clips (tasks 144 to 147) |
| CS-2 (EN) | Imported and word-timed; building paused 2026-11-25 before scene drawing; all 15 scenes still to draw (about 30% of a 5-hour Claude limit) | `cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/build_films.py cs-2` |
| CS-3 (EN) | Building not started | Build with `build_films.py cs-3` |
| CS-4 (EN) | Building not started | Build with `build_films.py cs-4` |
