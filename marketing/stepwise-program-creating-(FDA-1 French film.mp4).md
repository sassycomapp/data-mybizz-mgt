---
title: "stepwise-program-creating-(FDA-1 French film.mp4)"
doc-id: "mb-b9148154"
updated: "2026-11-30"
---


# **Stepwise program: FDA-1 French film**

Everything runs in the WSL terminal unless it says "back to Claude". Run one step at a time and check its success line before the next.

## **The line-up**

1. **Check what French needs (read-only, changes nothing).** The French narration files `done-audios/fda-1-fr-s01.wav` onwards, the French intro `fda-1-intro-fr.mp4` and the French outro `sc-1-fr.mp4` must all exist.
2. **Set up the French project and convert the screen text.** Copy the FDA-1 project to `fda-1-fr`, write the 366 French texts into a new scenes folder (the tool checks every scene still parses), then swap them in. The English scenes and the English pictures are kept, never deleted.
3. **One-minute test.** Render frames 0-1799 and watch it. For French, look for text running outside its box, since French runs longer than English.
4. **Render the rest.** The remaining pieces, then the merge, then a copy saved as `wip-videos/fda-1-pictures-fr.mp4`.
5. **Pull the updated script.** Not needed again, because the German work already pulled it.
6. **Assemble.** `assemble_film.py fda-1 --lang fr` joins the French intro, the French pictures with the French narration fitted into each scene, and the French outro. It prints the pace of every scene, and a scene marked "too fast" stops the film.
7. **Watch the whole film.** Check lip sync in the intro and outro, volume, and no English words left on screen.
8. **Record.** Update the Video Plan sheet and the spec sheet when the film is approved (the next Claude can do this).

## The Stepwise Program

**Part 1: set up (light work; you can run it while the German render is still going)**

**Step 1. Read-only check that nothing is missing (changes nothing)**

```
cd /mnt/c/data-mybizz-mgt/marketing/brand-assets && ls done-audios/fda-1-fr-s*.wav | wc -l && ls -l done-videos/fda-1-intro-fr.mp4 done-videos/sc-1-fr.mp4 && ls -l /mnt/c/temp/fda-1-texts-fr.json
```

Success: the first line prints `12`, then three files are listed. If the French texts file is missing, save the attached `fda-1-texts-fr.json` to `C:\temp` again.

**Step 2. Create the French project and write the French screen texts**

```
cd ~/video_explainer/projects && [ ! -e fda-1-fr ] && cp -r fda-1 fda-1-fr && sed -i 's/"id": "fda-1"/"id": "fda-1-fr"/' fda-1-fr/config.json && cp /mnt/c/temp/fda-1-texts-fr.json fda-1-fr/texts-fr.json && cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 scene_text.py apply ~/video_explainer/projects/fda-1-fr/scenes ~/video_explainer/projects/fda-1-fr/texts-fr.json ~/video_explainer/projects/fda-1-fr/scenes-translated && cd ~/video_explainer/projects/fda-1-fr && mv scenes scenes-en && mv scenes-translated scenes && mv output output-en-copy && grep -c "accueil IA" scenes/AnAiFrontDeskThatRepliesInYourVoiceScene.tsx
```

Success: "366 texts written into … every scene parses", then a number above 0. The English scenes are kept as `scenes-en`.

**Part 2: wait for the German render**

**Step 3. Finish the German film first.** Do not start the French render until the German render, its merge, its copy and its assembly have all ended. Both would run slower together.

**Part 3: the one-minute test**

**Step 4. Render the first minute of French (about 35 minutes)**

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1-fr --gl swangle --frames 0-1799
```

Success: "Video rendered successfully" for `final-frames-0-1799.mp4`.

**Step 5. Watch it**

```
cd ~/video_explainer/projects/fda-1-fr/output && explorer.exe .
```

Look at three things:

1. Every word on screen is French, except brand names and the French/German/Spanish demo lines.
2. No text is cut off or runs outside its box (French is longer than English).
3. The layout looks the same as the English film.

**Back to Claude:** tell me "good", or describe the problem (which scene, which words). I will give you corrected texts and the commands to redo the first minute. We repeat this step until it is right.

**Part 4: the rest of the film (about 3 hours)**

**Step 6. Render the remaining pieces**

```
cd ~/video_explainer && R=$(ls projects/fda-1-fr/output-en-copy | sed -n 's/^final-frames-\(.*\)\.mp4$/\1/p' | grep -v '^0-1799$' | sort -n) && echo "Ranges: $R" && [ -n "$R" ] && for r in $R; do env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1-fr --gl swangle --frames $r || break; done
```

Success: "Ranges:" lists the pieces, and each ends with "Video rendered successfully". If "Ranges:" is empty, tell me.

**Step 7. Join the pieces and save the French pictures**

```
cd ~/video_explainer && env -u ANTHROPIC_API_KEY .venv/bin/python -m src.cli render fda-1-fr --merge-chunks && cp -n projects/fda-1-fr/output/final.mp4 /mnt/c/data-mybizz-mgt/marketing/brand-assets/wip-videos/fda-1-pictures-fr.mp4 && ls -l /mnt/c/data-mybizz-mgt/marketing/brand-assets/wip-videos/fda-1-pictures-fr.mp4
```

Success: the file `fda-1-pictures-fr.mp4` is listed. Its sound is still English; that is expected.

**Part 5: the finished film**

**Step 8. Assemble the French film (a few minutes)**

```
cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 assemble_film.py fda-1 --lang fr
```

Success:

1. Every scene prints a pace, and none is marked "too fast".
2. The output ends with the film saved as `done-videos/fda-1-fr.mp4`.

If a scene is marked "too fast", tell me which one. I will shorten its French narration and give you the commands to remake that one scene.

**Step 9. Watch the whole film**

```
cd /mnt/c/data-mybizz-mgt/marketing/brand-assets/done-videos && explorer.exe .
```

Open `fda-1-fr.mp4` and check:

1. It starts with Sarah's French intro, and her lips match the voice.
2. The scenes show French words with French narration, at a comfortable volume.
3. It ends with Sarah's French outro.

**Back to Claude:** tell me the result.

**Note on the next Claude:** if we are cut off, the same steps are in `marketing/handover-marketing.md` and `marketing/manual-marketing-production.md`, section 7 of the manual.
