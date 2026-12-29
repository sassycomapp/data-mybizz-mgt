---
title: "film-production-learnings"
doc-id: "mb-0540b80b"
updated: "2026-12-28"
type: marketing
tags: ["marketing", "media"]
aliases: ["mb-0540b80b"]
---
# Film Production — Learnings

Faults met in making Mybizz films, and the rule that follows from each. The procedures are in [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md); the settings are in [[[data-mybizz-mgt:marketing/film-production/film-production-config]]](C:/data-mybizz-mgt/marketing/film-production/film-production-config.md).

## Language and pace

1. **One finished film per language.** A translated sound track under the English intro picture makes the presenter's lips disagree with the voice, and the scenes keep English words. Each language is built as its own film (reference, process P6) and published as its own YouTube video. No multi-audio-track video is built.
2. **Translated narration is never slowed to 0.85.** At 1.0 a scene is sped up only as much as it needs, and the syllable check decides whether the result is natural. At 0.85 the same scenes need speed-ups of 25 to 35%, which sound rushed.
3. **A scene marked "too fast" is a translation fault.** The fix is a shorter translation, never a faster voice.
4. **German is longer than English.** German and French on-screen text runs about a third longer than English, so the first piece of every translated render is checked for text that overflows its box.
5. **The German sound sign.** Piper's converter splits "ç" into "c" and a cedilla. `narrate.py` joins the two signs, and a file that reports "UNKNOWN SIGNS" is not used.

## Sound level

6. **Mono narration is copied to both stereo channels.** The default mono-to-stereo downmix lowers the level by about 30%, which is heard as "volume too low". The assembly copies the channel with `pan=stereo|c0=c0|c1=c0`. The level of narration is never changed.

## On-screen text translation

7. **Words used as code keys are never translated.** A word that sits in a comparison, a `case` or an `.includes(` call is a code key. The read-only check in process 6.1, step 4, runs before every apply.
8. **Text after a number cannot be reordered.** The preposition moves into the fragment before the number.
9. **The first-minute render covers only the first scenes.** The whole film is watched before publishing.
10. **On-screen currency in demo text stays as written.** The demo shows each price as written.

## video_explainer

11. **Every command hides the API key.** Without `env -u ANTHROPIC_API_KEY`, Claude Code bills the key instead of using the subscription.
12. **A Remotion change needs a cleared cache.** After any change to Remotion's files, `node_modules/.cache` is removed, or the render keeps using the old code. `npm install` removes the equal-timing-point patch, so the patch command runs again after any reinstall.
13. **The scene generator can draw tilted boxes** unless the level-text rule is in place (config, patch 7).
14. **Renders occasionally stop.** The stopped piece is run again alone; the merged `final.mp4` is the one used.
15. **A scene drawing that hits the usage limit resumes by itself.** `build_films.py` waits 30 minutes and retries, up to 12 times.

## Working rules

16. **A claim about a file or a render is checked before it is stated.** Run the check, then state what was seen.
17. **Counts come from the Roll sheet.** Counts of clips and films are not kept from memory.
18. **Nothing is deleted or overwritten without a read-only check.** Work is renamed instead: `scenes-en`, `output-en-copy`, `fda-1-de-english-pictures.mp4`.
19. **Scene drawing uses the Claude subscription.** It takes about one session per film. Renders, narration, assembly and `scene_text.py` use none.
20. **Quality bar for a finished language film:** no leftover English on screen except brand names and the foreign-language demo lines; no cut-off text; lips match the voice; volume level equals the original; narration at a natural pace.
21. **Subtitles on every finished film and Short.** Each subtitle matches the narration word for word, no subtitle covers on-screen text, and the audio is copied unchanged. The output is checked against the channel specifications in `marketing/distribution/standards/`. No subtitle file is uploaded to any channel, because every channel accepts the video file only.
22. **Subtitles are burned in last, after the Shorts.** A subtitle burned into a film would be cropped at the sides, enlarged and re-encoded again in any Short made from it. Shorts are made first, from the picture without subtitles, and the film and each Short get their own subtitle file for their own frame shape (reference, process P11).
23. **Roboto is installed before the first burn-in.** Without Roboto, the subtitle filter uses a wider fallback font, so lines look larger than planned. The font check is in config 4.2.
24. **Full-range pictures are converted before the lockup is overlaid.** video_explainer renders in full colour range (`yuvj420p`), and the presenter clips are in the normal video range. Mixed in one pass, the lockup's white came out grey (235 instead of 255). `subtitles.py burn` converts the picture to the normal range first, and the lockup colours stay exact.
25. **Shorts are rendered natively in portrait, never cropped from the film.** A frame of the finished film shows scene graphics across the whole width; a 9:16 centre crop keeps about a third of the width and would cut the phone and the company cards. video_explainer's Shorts step renders at 1080 × 1920 from the project.

## Links

- **Uses:** [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md) (procedures); [[[data-mybizz-mgt:marketing/film-production/film-production-config]]](C:/data-mybizz-mgt/marketing/film-production/film-production-config.md) (settings).
- **Topics:** marketing; media.
