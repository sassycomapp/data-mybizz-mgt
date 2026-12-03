---
title: "film-production-reference"
doc-id: "mb-3224c307"
updated: "2026-12-03"
---
# Film Production — Reference

Every procedure for making a Mybizz film, by process number. The process map is in [[[data-mybizz-mgt:marketing/film-production/film-production-explainer]]](C:/data-mybizz-mgt/marketing/film-production/film-production-explainer.md); tools, paths, voices and patches are in [[[data-mybizz-mgt:marketing/film-production/film-production-config]]](C:/data-mybizz-mgt/marketing/film-production/film-production-config.md); faults and their rules are in [[[data-mybizz-mgt:marketing/film-production/film-production-learnings]]](C:/data-mybizz-mgt/marketing/film-production/film-production-learnings.md).

## Conventions

- Commands run in the WSL terminal, one command at a time. Each command is complete and starts with `cd`.
- Every video_explainer command starts with `env -u ANTHROPIC_API_KEY`.
- `fda-1` stands for the film's video code in every example. `de` stands for the language code.
- A step that already has its result is skipped by the tools, so a stopped run starts again with the same command.
- Status of each task is recorded only on the Video Plan sheet.

---

## P1. English script

Claude writes the script with the `marketing-script` skill, which holds the file format. The file is `marketing/scripts/<code>-<title-kebab>.md`. Each scene has a name, an "On screen" note and the narration. The script is used word for word: video_explainer never rewrites the script.

## P2. Script translation

Claude translates an approved English script with the `marketing-translate` skill into German, Spanish (Spain), French and Italian. The files are named like the English script with `-de`, `-es`, `-fr` and `-it` at the end. Scene numbers and structure stay identical. The "On screen" notes stay in English in the script; the on-screen words of the pictures are translated in process 6.1.

A scene whose translation is marked "too fast" in process 6.2 is shortened in its script file, keeping meaning and facts.

---

## P3. Narration

`marketing/tools/narrate.py` reads each script in `marketing/scripts/`, takes the narration of every scene (without scene headings and "On screen" notes) and writes one file per scene, `<video>-<language>-sNN.wav`, to `done-audios`. A scene file that already exists is skipped. A faulty scene is remade by deleting its file and running the command again; `--force` remakes every scene.

**English, all films at once:**

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && ~/tools/kokoro/.venv/bin/python narrate.py --lang en --voice bf_lily fda-1 fda-2 fda-3 fda-4 cs-1 cs-2 cs-3 cs-4
```

**Sarah's translated narration, one language after another:**

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && for lv in fr:ff_siwis es:ef_dora it:if_sara de:de_DE-kerstin-low; do ~/tools/kokoro/.venv/bin/python narrate.py --lang ${lv%%:*} --voice ${lv#*:} fda-1 fda-2 fda-3 fda-4 cs-1 cs-2 cs-3 cs-4 || break; done
```

`--lang` is `en`, `fr`, `de`, `es` or `it`. `--voice` is the presenter's voice for that language ([[[data-mybizz-mgt:marketing/film-production/film-production-config]]](C:/data-mybizz-mgt/marketing/film-production/film-production-config.md), section 5). The pace follows [[[data-mybizz-mgt:marketing/film-production/film-production-config]]](C:/data-mybizz-mgt/marketing/film-production/film-production-config.md), section 6.

**One line, English (a short clip):** each entry in `lines` is one file: language code, voice, file name, text. For the Mybizz pace, the call is `p(text, voice=voice, speed=0.85)`.

```
cd ~/tools/kokoro && .venv/bin/python - <<'EOF'
from kokoro import KPipeline
import soundfile as sf, numpy as np
out = "/mnt/c/data-mybizz-mgt/marketing/brand-assets/done-audios/"
lines = [
 ("b","bf_lily","sc-3-en","Hello. I'm Sarah, an AI presenter, with a quick look at your website."),
]
pipes = {}
for lang, voice, name, text in lines:
    p = pipes.setdefault(lang, KPipeline(lang_code=lang))
    audio = np.concatenate([np.asarray(a) for _, _, a in p(text, voice=voice)])
    sf.write(out + name + ".wav", audio, 24000)
    print("made", name)
print("done")
EOF
```

**One line, German (shared clips):** `--say` is the text and `--out` is the file name in `done-audios`, at the Mybizz pace of 0.85.

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && ~/tools/kokoro/.venv/bin/python narrate.py --lang de --voice de_DE-kerstin-low --speed 0.85 --say "Hallo. Ich bin Sarah, eine KI-Moderatorin, mit einem kurzen Blick auf Ihre Website." --out sc-3-de.wav
```

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && ~/tools/kokoro/.venv/bin/python narrate.py --lang de --voice de_DE-kerstin-low --speed 0.85 --say "Wenn das hilfreich war, antworten Sie einfach auf die E-Mail. Danke fürs Zuschauen." --out sc-4-de.wav
```

**German sound sign.** Piper's sound converter splits the soft "ch" of "ich", "nicht" and "möchten" (sign `ç`) into "c" and a separate cedilla. The German voice knows only the single sign, so it would drop the cedilla and speak a hard "c". `narrate.py` joins every such split sign back into the single sign before speaking, and reports for each file how many it joined. A file that lists "UNKNOWN SIGNS" has a sound the voice does not know and is not used.

**Listening check.** Each file is played once before use: the words are complete, the pronunciation is natural, and the file ends cleanly with no noise.

**Success:** one `.wav` per scene in `done-audios`, each passing the listening check.

---

## P4. Presenter clips (Google Flow)

**Clips per film.** Each film needs one intro clip per language, one or two sentences naming the problem the film answers, in the presenter's voice. The outros are the shared clips `sc-1` (marketing) and `sc-2` (explainer), in five languages. The wording of every clip is in the film's script file and in `marketing/scripts/shared-clip-scripts.md`.

**Settings:** **Video, Ingredients, Omni 1.1 Flash, 16:9, 720p, 8 s, x1.**

**Steps for each clip:**

1. Open Google Flow on the Mybizz Google account, project "Mybizz Presenters".
2. Set the settings above.
3. Drag the presenter's character card (Sarah; Brian for explainers) into the prompt box. The prompt never describes the presenter's looks.
4. Paste the prompt:

```
Sarah smiles at the camera and takes a short breath, then speaks warmly, in <language> with natural <language> pronunciation, calmly and clearly: "<the clip's script>". No text on screen.
```

   For English, "in <language> with natural <language> pronunciation" is left out. For Brian, the name is Brian. The silent start makes the voice begin after the animation moves, so the lips match the first word.

5. Watch the clip. The lips match the words, the voice speaks the whole line, no text appears on screen, and the face and hands show no faults.
6. Save the clip as `done-videos/<video>-intro-<lang>.mp4`, or `done-videos/sc-N-<lang>.mp4` for a shared clip.
7. Mark the task Done on the Video Plan sheet, and add the clip to the table of finished clips in the presenter's file in `marketing/media-descriptions/`.

**Length.** An 8-second clip carries at most about 18 words (about 2.5 words a second). A 6-second clip carries about 13. A line over the limit is checked for a clean ending, or shortened. Words shown on screen, such as `mybizz.live`, are added in assembly, not by Google Flow.

**Order.** The clips still to make are in `marketing/google-flow-prompts-outstanding.md`, in the order of production.

---

## P5. English film build

The tools: `prepare_film.py` (5.1, 5.5), video_explainer (5.2 to 5.9), `build_films.py` (batches 5.1 to 5.6 for several films), `assemble_film.py` (5.10).

### Building films ahead

Films are built ahead of rendering, so that each render starts as soon as the one before ends. Renders run in WSL terminal 1; builds run in WSL terminal 2, independently. `marketing/tools/build_films.py` takes each film through sub-processes 5.1 to 5.6, one film after another. A step that already has its result is skipped. A film's scenes count as drawn only when every scene of its script has a scene file and the check passes.

- **Usage limit.** When a scene drawing stops short because the Claude subscription's usage limit is reached, the tool waits 30 minutes and draws that film's scenes again, up to 12 times.
- **A faulty scene.** When every scene is drawn but the check finds a fault, only the faulty scene is drawn again, at most twice. A fault that remains stops the run with the file named, and Claude supplies a one-line fix for that file.
- **Restart.** A run that stops is started again with the same command and carries on where it stopped.
- **Log.** Every finished step is written, with date and time, to `~/video_explainer/projects/mybizz-build-log.txt`.

```
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/build_films.py fda-3 fda-4 cs-1 cs-2 cs-3 cs-4
```

Where every film stands, shown without changing anything:

```
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/build_films.py --status fda-3 fda-4 cs-1 cs-2 cs-3 cs-4
```

### 5.1 Import the script and narration

`prepare_film.py` writes the finished script, each scene's "On screen" note as its picture instruction, the Mybizz colours and the voice files into a video_explainer project, so video_explainer's own script-writing steps are never run.

```
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/prepare_film.py prepare fda-1
```

### 5.2 Word timing (voiceover import)

Whisper, a free speech-recognition tool, listens to each scene's voice file and records when each word is spoken, so each picture appears on its words.

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli voiceover fda-1 --provider manual --audio-dir projects/fda-1/recordings
```

### 5.3 Draw the scenes

Claude Code draws each scene as moving graphics (shapes, icons, short words, arrows and counters) from its "On screen" note and narration. The step takes 30 to 60 minutes and uses about one Claude Code session per film. `--force` redraws scenes that already exist.

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli scenes fda-1 --force
```

### 5.4 Check the scenes

The TypeScript compiler checks every scene. The check passes with "All scenes pass syntax verification".

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli scenes fda-1 --verify --no-auto-fix
```

### 5.5 Set the Mybizz colours

video_explainer writes a colour file (`scenes/styles.ts`) with its own blue; this command replaces that blue with Professional Blue `#0200BD` and `#004FDA` on white.

```
cd ~/video_explainer && .venv/bin/python /mnt/c/data-mybizz-mgt/marketing/tools/prepare_film.py brand fda-1
```

### 5.6 Build the storyboard

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli storyboard fda-1
```

### 5.7 Render in pieces

A piece is 1,800 frames (one minute) and takes about 35 minutes. The first piece is also the look check, watched before the rest are rendered. A piece that stops is run again.

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1 --gl swangle --frames 0-1799
```

The film's length in frames is the "Duration: … frames" line that this first render prints, because the renderer adds short pauses between scenes; the storyboard's length in seconds is shorter and is not used. The remaining pieces run from `1800-3599` upwards in steps of 1,800, and the last piece ends one frame below that duration (for a duration of 10356 frames, the last piece is `9000-10355`). The remaining pieces run one after another in one command:

```
cd ~/video_explainer && for r in 1800-3599 3600-5399 5400-7199 7200-8999 9000-10355; do env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1 --gl swangle --frames $r || break; done
```

The pieces are written to `projects/fda-1/output/` as `final-frames-<range>.mp4`. `cd ~/video_explainer/projects/fda-1/output && explorer.exe .` opens that folder in Windows.

Only one render runs at a time: two renders together each run slower. A full 6-to-7-minute film is about 12,000 frames and takes 3 to 4 hours. Renders run during the day or overnight, with the PC kept on for the whole run.

### 5.8 Merge the pieces

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1 --merge-chunks
```

### 5.9 Save the rendered scenes

Save `projects/fda-1/output/final.mp4` as `brand-assets/wip-videos/<video>-scenes-en.mp4`. Work in progress goes in `wip-videos`; `done-videos` holds only finished videos and clips.

**Check:** `final.mp4` plays, the pictures match the narration, and no app screens, foreign logos or misspelt words appear. A faulty scene is redrawn with `env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli scenes fda-1 --scene <number>`, then steps 5.5 to 5.9 run again.

### 5.10 Assemble the English film

`assemble_film.py` joins the intro clip `done-videos/<video>-intro-en.mp4`, the rendered scenes `wip-videos/<video>-scenes-en.mp4` and the outro clip `done-videos/sc-1-en.mp4`. Explainers add `--outro sc-2`. Every part is brought to 1920 × 1080 at 30 frames a second with 48 kHz stereo sound, so clips of different sizes and sound formats join cleanly. The film is saved as `done-videos/<video>-en.mp4`. An existing film is replaced only with `--force`; an approved film is renamed first, never overwritten.

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 assemble_film.py fda-1
```

**Check:** the film opens with the intro clip, runs straight into the scenes, and ends with the outro clip, with no jump in sound level or picture size between the parts.

---

## P6. Language film

A language film is built only after the English film (P5), the language's narration (P3) and the language's intro clip (P4) exist.

### 6.1 Translate the on-screen text and render the language's scenes

The scene pictures carry English words inside the scene files (`projects/<video>/scenes/*.tsx`). Each language gets its own copy of the project with those words replaced. The English scenes are never changed. `marketing/tools/scene_text.py` lists every on-screen text and writes translations back. The same list serves all four languages of one film.

1. **Copy the project** and set the new project's name:

```
cd ~/video_explainer/projects && [ ! -e fda-1-de ] && cp -r fda-1 fda-1-de && sed -i 's/"id": "fda-1"/"id": "fda-1-de"/' fda-1-de/config.json
```

2. **List the texts.** Each entry holds its scene file, the English text and a blank `text` field. The tool finds the TypeScript package in `~/video_explainer/remotion` by itself; the variable `TS_DIR` names another folder if the package is elsewhere:

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 scene_text.py extract ~/video_explainer/projects/fda-1-de/scenes ~/video_explainer/projects/fda-1-de/texts.json
```

3. **Claude translates every entry** into `text`. Claude reads `texts.json` in the project folder directly, because Claude Code runs in the same WSL, and writes the translated file beside it as `texts-de.json` (for French, `texts-fr.json`; the same pattern for Spanish and Italian). An empty `text` keeps the English. The rules:
   - Brand names (Mybizz, Front Desk Assistant, WhatsApp, Facebook), emoji and the French, German and Spanish demo lines in the "customer's own language" scene stay unchanged.
   - Anything that is a code key or a style fragment stays untranslated: words such as price, service, time, hold, left, right, solid, dashed, transparent, ellipsis, FR/DE/ES, Lyon and Madrid.
   - Day names and times are translated (Di/Mi/Do; 20:42 Uhr).
   - The vocabulary follows the narration. German: Anfrage, KI-Empfang, Freigabe, formal Sie. French: demande, accueil IA, vous.
   - Fragments that sit side by side in one sentence (for example "Hi, our" + "boiler has stopped working" + "and it's getting cold.") are translated in order so that the fragments read as one sentence.
   - Text that follows a number (for example "ago") cannot be reordered. The preposition goes in the previous fragment (for example "✓ An 4 gesendet · vor") and the later fragment becomes a single space.
   - Each translation is short enough for its box. German and French run about a third longer than English.
   - On-screen currency in demo text stays as written.

4. **Read-only check before applying.** No translated word may sit in a comparison:

```
cd ~/video_explainer/projects/fda-1-de/scenes && grep -nE "(===|!==|==|!=) *[\"'\`]|case [\"']|\.includes\(" *.tsx
```

5. **Apply.** The tool writes the translations into a new folder and checks that every scene still parses; it reports "N texts written":

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 scene_text.py apply ~/video_explainer/projects/fda-1-de/scenes ~/video_explainer/projects/fda-1-de/texts-de.json ~/video_explainer/projects/fda-1-de/scenes-translated
```

6. **Swap in place without deleting anything:**

```
cd ~/video_explainer/projects/fda-1-de && [ ! -e scenes-en ] && [ ! -e output-en-copy ] && mv scenes scenes-en && mv scenes-translated scenes && mv output output-en-copy
```

   Then confirm that a translated word is in the scenes. The command prints a count for each scene file, and at least one count is above 0 (the example uses the German word "KI-Empfang"; for French use "accueil IA"):

```
cd ~/video_explainer/projects/fda-1-de/scenes && grep -c "KI-Empfang" *.tsx
```

7. **Render the first piece and look.** The first piece is rendered with the command in 5.7, using the project name `fda-1-de`. No text is cut off or overflows its box, every word is translated, and the layout is the same. A translation that does not fit is shortened in `texts-de.json`, applied again, and that piece is rendered again. Then the remaining pieces are rendered. The piece ranges are the file names in `output-en-copy` (the English film's pieces), so the translated film has exactly the same pieces. This command lists those ranges without the first piece, then renders each one in turn:

```
cd ~/video_explainer && R=$(ls projects/fda-1-de/output-en-copy | sed -n 's/^final-frames-\(.*\)\.mp4$/\1/p' | grep -v '^0-1799$' | sort -n) && echo "Ranges: $R" && [ -n "$R" ] && for r in $R; do env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1-de --gl swangle --frames $r || break; done
```

   A stopped piece is run again alone with the same command as 5.7, using that piece's range. The first-minute render covers only the first scenes, so the whole film is watched before publishing.

8. **Merge and save:**

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1-de --merge-chunks && cp -n projects/fda-1-de/output/final.mp4 /mnt/c/data-mybizz-mgt/marketing/brand-assets/wip-videos/fda-1-pictures-de.mp4
```

The storyboard (the timings) is the English one, copied with the project, so scene lengths do not change. Rendering takes 3 to 4 hours per film and language. Claude's part is the translation of about 370 strings per film.

**Success:** every translated scene shows its words in the language, no word is cut off, the demo lines in other languages are unchanged, and `wip-videos/<video>-pictures-<lang>.mp4` exists.

### 6.2 Fit the narration and check the pace

A translated scene must fit the time that the English scene gives it and sound natural to a native speaker. Pace is judged by measurement, because David does not speak the translated languages.

1. **Pace set.** English is narrated at 0.85. French, German, Spanish and Italian are narrated at the voice's own pace, 1.0, because translated sentences run longer than English ones. Slowing a translation to 0.85 forces speed-ups of 25 to 35% afterwards, which sound rushed.
2. **Fitted.** Each scene's voice has the English scene's narration time, plus the 1-second pause before the next scene, less 0.3 seconds kept clear. A voice longer than that is sped up just enough to fit, without changing pitch. Each scene's narration starts where the English scene's narration starts, taken from the storyboard of the film's project by the same arithmetic as the render.
3. **Checked.** For every scene, `assemble_film.py` counts the syllables of the translated narration and divides the count by the final speaking time. The limit is the average pace of native speakers reading aloud:

| Language | Limit, syllables a second |
|---|---|
| French | 7.18 |
| German | 5.97 |
| Italian | 6.99 |
| Spanish | 7.82 |

   Source: Pellegrino, Coupé and Marsico (2011), "A cross-language perspective on speech information rate", *Language* 87(3). A scene at or below the limit is natural. A faster scene is marked "too fast", and the film is not made. The syllable count is accurate to within a few percent.
4. **Managed.** Claude shortens the translation of every scene marked "too fast" in `marketing/scripts/<video>-...-<lang>.md`, keeping meaning and facts. That scene's voice file `done-audios/<video>-<lang>-sNN.wav` is deleted and `narrate.py` is run again for the language (the tool remakes only the missing scenes). Then the film is assembled again. This repeats until every scene is at a natural pace.
5. **Level.** Narration is copied to both stereo channels, so it keeps its recorded level. The level of narration is never changed.

The limits are held in `assemble_film.py` (the `NATURAL` table), and this section states the same values. A change to a limit is made in both places.

### 6.3 Assemble the language film

`assemble_film.py <video> --lang <lang>` joins that language's intro clip `done-videos/<video>-intro-<lang>.mp4`, the language's scenes and that language's outro clip `done-videos/sc-1-<lang>.mp4` (explainers add `--outro sc-2`). The tool first makes `wip-videos/<video>-scenes-<lang>.mp4`: the pictures with the language's fitted narration. The pictures are `wip-videos/<video>-pictures-<lang>.mp4` when that file exists; otherwise the English scene pictures. Every part is brought to 1920 × 1080 at 30 frames a second with 48 kHz stereo sound. The film is saved as `done-videos/<video>-<lang>.mp4`. An existing film is replaced only with `--force`; an approved film is renamed first (for example `fda-1-de-english-pictures.mp4`).

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 assemble_film.py fda-1 --lang de
```

**Success:** the finished film opens with the intro clip, runs straight into the scenes, and ends with the outro clip. No jump in sound level or picture size occurs between the parts, the lips match the voice in every part, every scene is at a natural pace, and no English text remains on screen except brand names and the demo lines.

---

## P7. Shorts

Rules and shapes are in [[[data-mybizz-mgt:marketing/mybizz-live-marketing-plan]]](C:/data-mybizz-mgt/marketing/mybizz-live-marketing-plan.md), sections 6.1, 6.5 and 6.6. David cuts three Shorts from each long-form film in OpenShot. Every Short is also rendered square (1080 × 1080). No procedure is recorded yet beyond the plan.

## P8. Explainer, help and teardown videos

Rules and shapes are in [[[data-mybizz-mgt:marketing/mybizz-live-marketing-plan]]](C:/data-mybizz-mgt/marketing/mybizz-live-marketing-plan.md), sections 6.5 and 6.6. Explainers and help videos are built after the app screens are final: explainers by video_explainer from approved product documents, with `factcheck` before the final render; help videos by Playwright in `~/help-videos`, once per task and language, after the feature has passed its tests. Teardowns show no app screens: OBS Studio records the prospect's own website while Sarah's narration plays, and OpenShot adds the shared teardown intro `sc-3` and outro `sc-4`; teardowns start in Month 1. No procedure is recorded yet beyond the plan.

## P9. Publishing

Each language film is published as its own YouTube video, with title, description, tags and language in that language. The procedure is in [[[data-mybizz-mgt:marketing/social-media/youtube/youtube-reference]]](C:/data-mybizz-mgt/marketing/social-media/youtube/youtube-reference.md) and the channel settings are in [[[data-mybizz-mgt:marketing/social-media/youtube/youtube-config]]](C:/data-mybizz-mgt/marketing/social-media/youtube/youtube-config.md).

## P10. Records

- The Video Plan sheet is the one record of task status, in the columns Status, Start and End.
- Finished films are kept in `done-videos`, with master copies in `G:\My Drive\mybizz-videos\`, one folder per category.
