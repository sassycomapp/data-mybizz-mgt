---
title: "handover-marketing"
---
# Mybizz Marketing Material: Handover to the Next Claude

Written 2026-11-29, at the end of a session with David. Read this first, then `mybizz-marketing-production-manual.md` (how to do every task), then the repository's marketing folder. David's Claude Pro subscription ends on or about this date; he may continue with a different Claude account, which will have no memory of this work. Everything you need is in the repository `sassycomapp/data-mybizz-mgt` (public) and this handover. Clone the repository and read before you reply.

---

## 1. What the project is

Mybizz-Live Ltd (UK) sells two products under the brand Mybizz: **Mybizz FDA** (an AI front desk that drafts replies for the owner to approve) and **Mybizz CS** (a business platform: website, booking, payments, CRM, email, invoicing). The marketing project makes, at a budget of £0, a library of videos in five languages (English, French, German, Spanish, Italian) for YouTube and other channels, plus the social accounts, email list and holding page that carry them.

The marketing plan is `marketing/mybizz-live-marketing-plan.md` (and `mybizz-cs-marketing-plan.md`). The task list is the **Video Plan** sheet of `marketing/marketing-plan.xlsx` (about 600 numbered tasks; at the last count 116 Done, 15 WIP, the rest not started). Methods are on the spec sheets in `marketing/task-spec-sheets/`.

## 2. How the project is managed

- **David** (project manager, not a programmer, Knysna, South Africa) decides intent, approves everything and runs commands on his PC. **Claude is the engineer**: writes scripts, translations, tools and commands, and verifies its own work.
- **Control rules (non-negotiable):** every action needs his express permission; before ANY repository write you state the repository, each file and the exact change and get an explicit yes naming them (even if approved earlier); he "does not approve auto mode, emphatically"; settle open points before giving a terminal command; every command is complete and starts with `cd`; one command at a time, labelled where it runs (WSL terminal / back to Claude) with a success criterion; he never lets you delete or overwrite his files without a read-only check (rename instead).
- **Reply style:** short, plain bullets; numbered points and numbered questions; at most about 5 bullets; no jargon; answer only what is asked; GBP only; in discussion mode do not push for agreement; give your recommendation with each question.
- **Records:** every task's method is on its spec sheet; statuses are in the Video Plan sheet; update both as you go.
- **Scripts and tools** are in `marketing/tools/`; **videos and audio live only on his PC** (`C:\data-mybizz-mgt\marketing\brand-assets\`), never in GitHub.
- **Environment:** repository on his PC at `C:\data-mybizz-mgt` (WSL `/mnt/c/data-mybizz-mgt`); video engine `~/video_explainer`; narration `~/tools/kokoro`; temp `C:\temp`. You can only reach his PC through him (commands he pastes back). Files reach him as downloads you send; he saves them to `C:\temp`.

## 3. The decided design (do not reopen without David)

- **28 films in five languages**: long-form marketing FDA-1 to FDA-6 and CS-1 to CS-6 (Sarah), explainers EXP-FDA-0..6 and EXP-CS-0..8 (Brian), plus shorts, help videos and teardowns later.
- **One finished film per language. No YouTube multi-language audio.** Each language film = that language's Google Flow intro clip (untouched) + the scene pictures with that language's narration **and that language's on-screen text** + that language's outro clip. Each is published as its own YouTube video with title, description, tags and language in that language; one playlist per language.
- Narration pace: English 0.85; fr/de/es/it 1.0 with speed-ups only as needed; checked against natural-pace limits (fr 7.18, de 5.97, it 6.99, es 7.82 syllables a second) because David cannot judge French or German.
- On-screen text translation: a separate project copy per film and language, words replaced by `scene_text.py`; spanish/French/German demo lines and brand names stay.

## 4. Status of the work (as of 2026-11-29)

**Finished (English):** FDA-1, FDA-2, FDA-3, FDA-4 and CS-1 are finished English films (`done-videos/<video>-en.mp4`), including English intro and outro. Shared clips: SC-1 (marketing outro) in all five languages; SC-2 (explainer outro) English, French, German done (Spanish task 27 and Italian task 28 still to make in Google Flow); SC-3 and SC-4 voice files in five languages done.

**Scripts:** English and all four translations exist in `marketing/scripts/` for FDA-1 to FDA-4 and CS-1 to CS-4. (The Video Plan sheet still shows the CS-2, CS-3, CS-4 translated-script rows as WIP; check the files and update the sheet.) Narration voice files exist in `done-audios/` for the finished films (verify with `ls` before relying on it).

**Translated intro clips (Google Flow):** FDA-1 French and German done. Still to make: FDA-1 Spanish (task 66) and Italian (67); FDA-2 and FDA-3 French, German, Spanish, Italian; FDA-4 (tasks 125 to 128) and CS-1 (144 to 147) four languages each; CS-2 to CS-4 English intros and translations. David can make only **two Google Flow clips a day**.

**FDA-1 German film:** built with English pictures; David confirmed lip sync, volume and speed are correct (file `done-videos/fda-1-de.mp4`). He then required the on-screen text in German. Done this session: `scene_text.py` written, tested, pushed (commit c32a856); 449 on-screen texts of FDA-1 extracted; 369 translated into German (`fda-1-texts-de.json`; 80 deliberately kept) and applied to the project `~/video_explainer/projects/fda-1-de` (366 texts changed; the three equal words need no change). The first-minute render (frames 0-1799) was started on 2026-11-29. **The remaining pieces, the merge and the copy to `wip-videos/fda-1-pictures-de.mp4` were handed to David as commands (see section 6) and may or may not have been run; ask him.**

**FDA-1 French film:** the French on-screen translation file (`fda-1-texts-fr.json`, 369 entries) is made and was sent to David; the project setup (command B) and the render (command C) in section 6 were handed over and may not yet have run.

**FDA-1 Spanish and Italian:** blocked by their intro clips (tasks 66, 67); on-screen translation files not yet made (the extraction list is the same as for German/French: `~/video_explainer/projects/fda-1-de/texts.json`, 449 entries).

**FDA-2, FDA-3, FDA-4, CS-1:** English finished; no translated language film built yet; on-screen text not yet extracted or translated. Total on-screen translation work: 5 films × 4 languages = 20 project copies, 66 scenes per language (264 scenes), about 70 hours of rendering, 3 to 4 hours per film and language; Claude's share is small (about 370 strings per film).

**CS-2, CS-3, CS-4:** scripts in five languages exist; the scene drawing (video_explainer, Claude Code, about one session per film) is **on hold** at David's request (his Claude quota was low); the level-text rule is already in the generator. **Important:** scene drawing runs through Claude Code in WSL signed in with David's Claude subscription. If the subscription has ended, drawing cannot run until a Claude subscription is signed in again (`claude` login in `~/video_explainer`, option "Claude account with subscription", never the API key).

**Films waiting for app screens:** FDA-5, FDA-6, CS-5, CS-6 and all explainers (23 films). Three films can be drawn now (CS-2 to CS-4); 20 wait for final app screens.

**Not yet started:** Shorts (task numbers 79 to 81 etc. per film, David cuts them in OpenShot), YouTube uploads (private first), teardowns, help videos, content calendar publishing. Social accounts (YouTube, LinkedIn, Facebook, Instagram, TikTok) are created; see `social-accounts.md`.

## 5. Documentation and clean-up still owed

1. **Push (needs David's explicit permission naming the files):** `marketing/tools/assemble_film.py` (new rule: use `wip-videos/<video>-pictures-<lang>.mp4` instead of the English pictures when it exists) and `marketing/task-spec-sheets/film-production.md` (step 9 item 6 now names `<video>-pictures-<lang>.mp4`). Both are edited in the previous Claude's clone only; redo the edit from this description if lost. Without the `assemble_film.py` change, the translated pictures are not used.
2. Delete the obsolete tool `marketing/tools/make_language_tracks.py` and remove "step 10: Make the language tracks" from `film-production.md` (keep its "Narration pace" subsection); update the FDA-1 Progress row (German film built, on-screen translation in progress).
3. Rename the Video Plan tasks "Language tracks FR DE ES IT" (tasks 72, 132, 151 and the same task for FDA-2, FDA-3) to "Language films" and change their dependencies/descriptions to the new design.
4. `social-accounts.md` section B1: add one playlist per language and one upload per language film with localised title/description/tags/language.
5. Add this manual and handover to the repository if David approves (suggested: `marketing/task-spec-sheets/film-production-manual.md`? or keep as David decides).
6. David deletes the faulty earlier previews on his PC: `wip-videos/fda-1-preview-fr.mp4`, `wip-videos/fda-1-preview-de.mp4`, `done-audios/fda-1-track-fr.wav`, `done-audios/fda-1-track-de.wav`. Do not delete them yourself without a read-only check.
7. Keep `done-videos/fda-1-de.mp4` (the approved English-picture German film): before assembling the translated-picture version, rename it (for example `fda-1-de-english-pictures.mp4`); `assemble_film.py` refuses to replace an existing film without `--force`.

## 6. Commands handed to David at the end of the session (check whether they ran)

**A. FDA-1 German: render the remaining pieces, merge, and save the pictures.** The ranges come from the file names in `projects/fda-1-de/output-en-copy`:

```
cd ~/video_explainer && R=$(ls projects/fda-1-de/output-en-copy | sed -n 's/^final-frames-\(.*\)\.mp4$/\1/p' | grep -v '^0-1799$' | sort -n) && echo "Ranges: $R" && [ -n "$R" ] && for r in $R; do env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1-de --gl swangle --frames $r || break; done
```
then
```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1-de --merge-chunks && cp -n projects/fda-1-de/output/final.mp4 /mnt/c/data-mybizz-mgt/marketing/brand-assets/wip-videos/fda-1-pictures-de.mp4
```

**B. FDA-1 French: project setup and translated scenes** (file `fda-1-texts-fr.json` saved to `C:\temp`), then **C.** render all pieces, merge and copy to `wip-videos/fda-1-pictures-fr.mp4`; the commands are in the manual, section 7, and in this session's last message. If `output-en-copy` has no `final-frames-*` files, take the piece ranges from the first render's "Duration" line (frames per piece 1,800, last piece ends one frame below the duration).

**D. Assemble the two language films** once the `assemble_film.py` change is pushed and pulled and the old `fda-1-de.mp4` is renamed:
```
cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 assemble_film.py fda-1 --lang de
cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 assemble_film.py fda-1 --lang fr
```
Check each: the intro clip, then the scenes with the language's on-screen words and narration, then the outro; no cut-off text; every scene "at a natural pace".

## 7. The next tasks, in order

1. Confirm with David what ran (A, B, C); check the German and French first-minute renders for overflowing text (German is longer than English); fix any translation that does not fit by shortening it in `texts-de.json`/`texts-fr.json`, re-apply and re-render that piece.
2. Get the `assemble_film.py` and spec-sheet changes approved and pushed; assemble FDA-1 German and French; David checks them; delete the obsolete tool and update sheets (section 5).
3. Google Flow (two clips a day): FDA-1 Spanish (66) and Italian (67) intros; then the other missing intros in this order: SC-2 Spanish and Italian (27, 28), FDA-2 FR/DE/ES/IT, FDA-3, FDA-4 (125 to 128), CS-1 (144 to 147), CS-2 to CS-4 English then translations. Prompts follow `presenter-sarah.md` section 4 and the scripts in the film's script files.
4. Translate the FDA-1 on-screen text into Spanish and Italian (same extraction list as German; make `fda-1-texts-es.json`, `fda-1-texts-it.json`), render, assemble when the intros exist.
5. Repeat the on-screen translation workflow (manual section 7) for FDA-2, FDA-3, FDA-4 and CS-1, one film and language at a time (render overnight).
6. When David says so and a Claude subscription is available: draw scenes for CS-2, then CS-3, CS-4 (`build_films.py`), render, then the same language-film process.
7. Upload each finished language film to YouTube (private), with localised metadata and per-language playlists; then Shorts (three per film), per the plan.
8. Later: films with app screens, explainers, help videos, teardowns, once the apps' screens are final.

## 8. Things to watch

- **Claude quota/subscription:** drawing scenes needs it; renders, narration, assembly and `scene_text.py` do not. Translating on-screen text costs a few thousand tokens of reading and one file of about 370 translations per film and language.
- **David's frustration points:** claims that turn out to be wrong; long replies; being asked questions you could answer yourself; commands that do not start with `cd`; actions without permission.
- **Quality bar:** no leftover English on screen (except brand names and the foreign-language demo lines), no cut-off text, lips match the voice, volume level equals the original, narration at a natural pace.
- **Risks in the translated scenes:** words used as code keys must never be translated (the check in manual section 7 step 4 and the "kept" list); text after a number cannot be reordered ("ago"); the first-minute render only covers the first scenes, so watch the rest of the film before publishing.
- **Anything in this handover can be wrong or out of date:** verify against the repository and, through David, against the PC before acting.
