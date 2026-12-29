---
title: david-video-task-list-5
updated: "2026-12-28"
doc-id: "mb-58f306e7"
type: marketing
tags: ["marketing", "media"]
aliases: ["mb-58f306e7"]
---

# Model task list for five finished films

One model list of the tasks needed to produce one movie: five finished films of about 45 MB each, like the finished films in `done-videos`. A movie is the same film in English, German, Spanish, French and Italian, so a movie such as FDA-1 consists of five videos: FDA-1-en, FDA-1-de, FDA-1-es, FDA-1-fr and FDA-1-it. The list is repeated for every movie, and each video is worked on one at a time.

The number of a task is its step. The suffix `-en`, `-de`, `-es`, `-fr` or `-it` is the video the task is done for. A task with no suffix is done once. The list follows the Roll sheet's task rows, in order of execution. A row is split only where it holds clearly separate items of work. Built from the Roll sheet rows and the processes P1 to P6, P10 and P11 in `film-production-reference.md`.

## Shared items, made once and used by every film

1. **Presenter description.** Claude writes the base-image description for the presenter (Sarah or Brian).
2. **Presenter base image.** David makes the presenter's base image in Google Flow.
3. **Presenter Google Flow voice.** David chooses the presenter's Google Flow voice by ear.
4. **Presenter narration voice.** David chooses the presenter's narration voice by ear, from the voices in `film-production-config.md`, section 5.
   5-en. **Shared clip scripts EN.** Claude writes the scripts for the four shared clips (marketing outro, explainer outro, teardown intro, teardown outro) in English.
   5-de. **Shared clip scripts DE.** Claude translates the four shared clip scripts into German.
   5-es. **Shared clip scripts ES.** Claude translates the four shared clip scripts into Spanish.
   5-fr. **Shared clip scripts FR.** Claude translates the four shared clip scripts into French.
   5-it. **Shared clip scripts IT.** Claude translates the four shared clip scripts into Italian.
   6-en. **Outro clip EN.** David makes the shared outro clip in Google Flow in English.
   6-de. **Outro clip DE.** David makes the shared outro clip in Google Flow in German.
   6-es. **Outro clip ES.** David makes the shared outro clip in Google Flow in Spanish.
   6-fr. **Outro clip FR.** David makes the shared outro clip in Google Flow in French.
   6-it. **Outro clip IT.** David makes the shared outro clip in Google Flow in Italian.
   7-en. **Teardown intro and outro voices EN (teardown films only).** David and Claude Code make the teardown intro and outro voices with the tool that `film-production-config.md`, section 5, names for the presenter and the language.
   7-de. **Teardown intro and outro voices DE (teardown films only).** David and Claude Code make the teardown intro and outro voices with the tool that `film-production-config.md`, section 5, names for the presenter and the language.
   7-es. **Teardown intro and outro voices ES (teardown films only).** David and Claude Code make the teardown intro and outro voices with the tool that `film-production-config.md`, section 5, names for the presenter and the language.
   7-fr. **Teardown intro and outro voices FR (teardown films only).** David and Claude Code make the teardown intro and outro voices with the tool that `film-production-config.md`, section 5, names for the presenter and the language.
   7-it. **Teardown intro and outro voices IT (teardown films only).** David and Claude Code make the teardown intro and outro voices with the tool that `film-production-config.md`, section 5, names for the presenter and the language.

## English video

8-en. **Script EN.** Claude writes and gets the English script approved.
9-en. **Intro clip EN.** David makes Sarah's intro in Google Flow, watches the clip (lips match the words, the whole line is spoken, no text on screen, no faults in face or hands), saves it and adds it to the presenter's table of finished clips.
10-en. **Narration EN.** David and Claude Code narrate each scene in English with the tool and voice that `film-production-config.md`, sections 5 and 6, name for the presenter, then check the level and listen.
11-en. **Scenes: import and word timing.** Claude Code imports the script and narration into `video_explainer` and times each word.
12-en. **Scenes: draw, check and colour.** Claude Code draws the scenes, checks them and sets the Mybizz colours.
13-en. **Scenes: storyboard and render.** Claude Code builds the storyboard, renders the first piece, and David watches that piece before the rest are rendered. Claude Code then renders the remaining pieces overnight, merges the pieces and saves the rendered scenes.
14-en. **Scenes: check the rendered scenes.** David plays the rendered scenes: the pictures match the narration, and no app screens, foreign logos or misspelt words appear. Claude Code redraws any faulty scene and renders again.
15-en. **Assembly EN.** David joins the intro, scenes and shared English outro with FFmpeg into the English film, and checks that the film opens with the intro, runs straight into the scenes and ends with the outro, with no jump in sound level or picture size.

## Four language videos (DE, ES, FR, IT)

Each task below is done once for each of the four languages.

16-de. **Translated script DE.** Claude translates the script into German.
16-es. **Translated script ES.** Claude translates the script into Spanish.
16-fr. **Translated script FR.** Claude translates the script into French.
16-it. **Translated script IT.** Claude translates the script into Italian.

17-de. **Narration DE.** David and Claude Code narrate German, using the tool, voice and pace that `film-production-config.md`, sections 5 and 6, name for the presenter, and listen to every scene file.
17-es. **Narration ES.** David and Claude Code narrate Spanish, using the tool, voice and pace that `film-production-config.md`, sections 5 and 6, name for the presenter, and listen to every scene file.
17-fr. **Narration FR.** David and Claude Code narrate French, using the tool, voice and pace that `film-production-config.md`, sections 5 and 6, name for the presenter, and listen to every scene file.
17-it. **Narration IT.** David and Claude Code narrate Italian, using the tool, voice and pace that `film-production-config.md`, sections 5 and 6, name for the presenter, and listen to every scene file.

18-de. **Intro clip DE.** David makes the German intro in Google Flow, watches the clip, saves it and records it as in task 9-en.
18-es. **Intro clip ES.** David makes the Spanish intro in Google Flow, watches the clip, saves it and records it as in task 9-en.
18-fr. **Intro clip FR.** David makes the French intro in Google Flow, watches the clip, saves it and records it as in task 9-en.
18-it. **Intro clip IT.** David makes the Italian intro in Google Flow, watches the clip, saves it and records it as in task 9-en.

19-de. **On-screen text DE: translate and check.** Claude copies the English project for German, lists the on-screen texts, translates them, runs the read-only check for code keys and applies the translations.
19-es. **On-screen text ES: translate and check.** Claude copies the English project for Spanish, lists the on-screen texts, translates them, runs the read-only check for code keys and applies the translations.
19-fr. **On-screen text FR: translate and check.** Claude copies the English project for French, lists the on-screen texts, translates them, runs the read-only check for code keys and applies the translations.
19-it. **On-screen text IT: translate and check.** Claude copies the English project for Italian, lists the on-screen texts, translates them, runs the read-only check for code keys and applies the translations.

20-de. **On-screen text DE: render and save pictures.** David renders the first piece of the German scenes and looks for cut-off or untranslated text. Claude shortens any text that does not fit. David then renders the remaining pieces, merges them and saves the pictures.
20-es. **On-screen text ES: render and save pictures.** David renders the first piece of the Spanish scenes and looks for cut-off or untranslated text. Claude shortens any text that does not fit. David then renders the remaining pieces, merges them and saves the pictures.
20-fr. **On-screen text FR: render and save pictures.** David renders the first piece of the French scenes and looks for cut-off or untranslated text. Claude shortens any text that does not fit. David then renders the remaining pieces, merges them and saves the pictures.
20-it. **On-screen text IT: render and save pictures.** David renders the first piece of the Italian scenes and looks for cut-off or untranslated text. Claude shortens any text that does not fit. David then renders the remaining pieces, merges them and saves the pictures.

21-de. **Narration fit and pace check DE.** Each scene's German voice is fitted to the English scene's timing. The tool counts syllables per second against the German limit. Claude shortens every scene marked "too fast" and the narration is remade.
21-es. **Narration fit and pace check ES.** Each scene's Spanish voice is fitted to the English scene's timing. The tool counts syllables per second against the Spanish limit. Claude shortens every scene marked "too fast" and the narration is remade.
21-fr. **Narration fit and pace check FR.** Each scene's French voice is fitted to the English scene's timing. The tool counts syllables per second against the French limit. Claude shortens every scene marked "too fast" and the narration is remade.
21-it. **Narration fit and pace check IT.** Each scene's Italian voice is fitted to the English scene's timing. The tool counts syllables per second against the Italian limit. Claude shortens every scene marked "too fast" and the narration is remade.

22-de. **Assembly DE.** Claude Code assembles the German film with FFmpeg, joining the German intro, scenes with translated on-screen text, narration and shared outro clip.
22-es. **Assembly ES.** Claude Code assembles the Spanish film with FFmpeg, joining the Spanish intro, scenes with translated on-screen text, narration and shared outro clip.
22-fr. **Assembly FR.** Claude Code assembles the French film with FFmpeg, joining the French intro, scenes with translated on-screen text, narration and shared outro clip.
22-it. **Assembly IT.** Claude Code assembles the Italian film with FFmpeg, joining the Italian intro, scenes with translated on-screen text, narration and shared outro clip.

## Finishing: all five videos

Each task below is done once for each of the five videos.
23-en. **Subtitles EN: build and check.** Claude Code builds the English subtitle file from the script word for word, timed from the narration, then checks it.
23-de. **Subtitles DE: build and check.** Claude Code builds the German subtitle file from the script word for word, timed from the narration, then checks it.
23-es. **Subtitles ES: build and check.** Claude Code builds the Spanish subtitle file from the script word for word, timed from the narration, then checks it.
23-fr. **Subtitles FR: build and check.** Claude Code builds the French subtitle file from the script word for word, timed from the narration, then checks it.
23-it. **Subtitles IT: build and check.** Claude Code builds the Italian subtitle file from the script word for word, timed from the narration, then checks it.

24-en. **Subtitles and contact lockup EN: burn in.** Claude Code burns the subtitles and the Mybizz contact lockup into the English film in one FFmpeg pass and saves the finished film in `done-videos`.
24-de. **Subtitles and contact lockup DE: burn in.** Claude Code burns the subtitles and the Mybizz contact lockup into the German film in one FFmpeg pass and saves the finished film in `done-videos`.
24-es. **Subtitles and contact lockup ES: burn in.** Claude Code burns the subtitles and the Mybizz contact lockup into the Spanish film in one FFmpeg pass and saves the finished film in `done-videos`.
24-fr. **Subtitles and contact lockup FR: burn in.** Claude Code burns the subtitles and the Mybizz contact lockup into the French film in one FFmpeg pass and saves the finished film in `done-videos`.
24-it. **Subtitles and contact lockup IT: burn in.** Claude Code burns the subtitles and the Mybizz contact lockup into the Italian film in one FFmpeg pass and saves the finished film in `done-videos`.

25-en. **Finished film EN: check.** David checks the English film's format, plays it from start to end and compares its file size with the channel specification. Each subtitle matches the spoken words, no subtitle or lockup covers on-screen text, and the lips match the voice.
25-de. **Finished film DE: check.** David checks the German film's format, plays it from start to end and compares its file size with the channel specification. Each subtitle matches the spoken words, no subtitle or lockup covers on-screen text, no English text remains on screen except brand names and demo lines, the lips match the voice and every scene is at a natural pace.
25-es. **Finished film ES: check.** David checks the Spanish film's format, plays it from start to end and compares its file size with the channel specification. Each subtitle matches the spoken words, no subtitle or lockup covers on-screen text, no English text remains on screen except brand names and demo lines, the lips match the voice and every scene is at a natural pace.
25-fr. **Finished film FR: check.** David checks the French film's format, plays it from start to end and compares its file size with the channel specification. Each subtitle matches the spoken words, no subtitle or lockup covers on-screen text, no English text remains on screen except brand names and demo lines, the lips match the voice and every scene is at a natural pace.
25-it. **Finished film IT: check.** David checks the Italian film's format, plays it from start to end and compares its file size with the channel specification. Each subtitle matches the spoken words, no subtitle or lockup covers on-screen text, no English text remains on screen except brand names and demo lines, the lips match the voice and every scene is at a natural pace.

26-en. **Master copy and record EN.** David copies the finished English film to `G:\My Drive\mybizz-videos\` and marks the film's tasks Done on the Roll sheet.
26-de. **Master copy and record DE.** David copies the finished German film to `G:\My Drive\mybizz-videos\` and marks the film's tasks Done on the Roll sheet.
26-es. **Master copy and record ES.** David copies the finished Spanish film to `G:\My Drive\mybizz-videos\` and marks the film's tasks Done on the Roll sheet.
26-fr. **Master copy and record FR.** David copies the finished French film to `G:\My Drive\mybizz-videos\` and marks the film's tasks Done on the Roll sheet.
26-it. **Master copy and record IT.** David copies the finished Italian film to `G:\My Drive\mybizz-videos\` and marks the film's tasks Done on the Roll sheet.

## Distribution readiness: all five videos

Each task below is done once for each of the five videos. The suffix `-FB`, `-Li` or `-YT` after the language is the channel the task is done for. Each video is made ready for its channels. Posting is not part of this list.

27-en. **Catalog entry EN.** Claude enters the finished English film as a new row in the Films sheet of `video-catalog.xlsx`.
27-de. **Catalog entry DE.** Claude enters the finished German film as a new row in the Films sheet of `video-catalog.xlsx`.
27-es. **Catalog entry ES.** Claude enters the finished Spanish film as a new row in the Films sheet of `video-catalog.xlsx`.
27-fr. **Catalog entry FR.** Claude enters the finished French film as a new row in the Films sheet of `video-catalog.xlsx`.
27-it. **Catalog entry IT.** Claude enters the finished Italian film as a new row in the Films sheet of `video-catalog.xlsx`.

28-en-FB. **Upload pack EN FB.** Claude completes the Facebook sheet row for the English film in `video-catalog.xlsx`, written in English, leaving the planned publish date blank.
28-en-Li. **Upload pack EN Li.** Claude completes the LinkedIn sheet row for the English film in `video-catalog.xlsx`, written in English, leaving the planned publish date blank.
28-en-YT. **Upload pack EN YT.** Claude completes the YouTube sheet row for the English film in `video-catalog.xlsx`, written in English, leaving the planned publish date blank.

28-de-FB. **Upload pack DE FB.** Claude completes the Facebook sheet row for the German film in `video-catalog.xlsx`, written in German, leaving the planned publish date blank.
28-de-Li. **Upload pack DE Li.** Claude completes the LinkedIn sheet row for the German film in `video-catalog.xlsx`, written in German, leaving the planned publish date blank.
28-de-YT. **Upload pack DE YT.** Claude completes the YouTube sheet row for the German film in `video-catalog.xlsx`, written in German, leaving the planned publish date blank.

28-es-FB. **Upload pack ES FB.** Claude completes the Facebook sheet row for the Spanish film in `video-catalog.xlsx`, written in Spanish, leaving the planned publish date blank.
28-es-Li. **Upload pack ES Li.** Claude completes the LinkedIn sheet row for the Spanish film in `video-catalog.xlsx`, written in Spanish, leaving the planned publish date blank.
28-es-YT. **Upload pack ES YT.** Claude completes the YouTube sheet row for the Spanish film in `video-catalog.xlsx`, written in Spanish, leaving the planned publish date blank.

28-fr-FB. **Upload pack FR FB.** Claude completes the Facebook sheet row for the French film in `video-catalog.xlsx`, written in French, leaving the planned publish date blank.
28-fr-Li. **Upload pack FR Li.** Claude completes the LinkedIn sheet row for the French film in `video-catalog.xlsx`, written in French, leaving the planned publish date blank.
28-fr-YT. **Upload pack FR YT.** Claude completes the YouTube sheet row for the French film in `video-catalog.xlsx`, written in French, leaving the planned publish date blank.

28-it-FB. **Upload pack IT FB.** Claude completes the Facebook sheet row for the Italian film in `video-catalog.xlsx`, written in Italian, leaving the planned publish date blank.
28-it-Li. **Upload pack IT Li.** Claude completes the LinkedIn sheet row for the Italian film in `video-catalog.xlsx`, written in Italian, leaving the planned publish date blank.
28-it-YT. **Upload pack IT YT.** Claude completes the YouTube sheet row for the Italian film in `video-catalog.xlsx`, written in Italian, leaving the planned publish date blank.

29-en-FB. **Cover EN FB.** David chooses a plain still frame from the finished English film, Claude Code saves it with FFmpeg as the Facebook cover in the form `facebook-standards.md` asks for, and Claude enters its file name on the Facebook sheet.
29-en-Li. **Thumbnail EN Li.** David chooses a plain still frame from the finished English film, Claude Code saves it with FFmpeg as the LinkedIn thumbnail in the form `linkedin-standards.md` asks for, and Claude enters its file name on the LinkedIn sheet.
29-en-YT. **Thumbnail EN YT.** David chooses a plain still frame from the finished English film, Claude Code saves it with FFmpeg as the YouTube thumbnail in the form `youtube-standards.md` asks for, and Claude enters its file name on the YouTube sheet.

29-de-FB. **Cover DE FB.** David chooses a plain still frame from the finished German film, Claude Code saves it with FFmpeg as the Facebook cover in the form `facebook-standards.md` asks for, and Claude enters its file name on the Facebook sheet.
29-de-Li. **Thumbnail DE Li.** David chooses a plain still frame from the finished German film, Claude Code saves it with FFmpeg as the LinkedIn thumbnail in the form `linkedin-standards.md` asks for, and Claude enters its file name on the LinkedIn sheet.
29-de-YT. **Thumbnail DE YT.** David chooses a plain still frame from the finished German film, Claude Code saves it with FFmpeg as the YouTube thumbnail in the form `youtube-standards.md` asks for, and Claude enters its file name on the YouTube sheet.

29-es-FB. **Cover ES FB.** David chooses a plain still frame from the finished Spanish film, Claude Code saves it with FFmpeg as the Facebook cover in the form `facebook-standards.md` asks for, and Claude enters its file name on the Facebook sheet.
29-es-Li. **Thumbnail ES Li.** David chooses a plain still frame from the finished Spanish film, Claude Code saves it with FFmpeg as the LinkedIn thumbnail in the form `linkedin-standards.md` asks for, and Claude enters its file name on the LinkedIn sheet.
29-es-YT. **Thumbnail ES YT.** David chooses a plain still frame from the finished Spanish film, Claude Code saves it with FFmpeg as the YouTube thumbnail in the form `youtube-standards.md` asks for, and Claude enters its file name on the YouTube sheet.

29-fr-FB. **Cover FR FB.** David chooses a plain still frame from the finished French film, Claude Code saves it with FFmpeg as the Facebook cover in the form `facebook-standards.md` asks for, and Claude enters its file name on the Facebook sheet.
29-fr-Li. **Thumbnail FR Li.** David chooses a plain still frame from the finished French film, Claude Code saves it with FFmpeg as the LinkedIn thumbnail in the form `linkedin-standards.md` asks for, and Claude enters its file name on the LinkedIn sheet.
29-fr-YT. **Thumbnail FR YT.** David chooses a plain still frame from the finished French film, Claude Code saves it with FFmpeg as the YouTube thumbnail in the form `youtube-standards.md` asks for, and Claude enters its file name on the YouTube sheet.

29-it-FB. **Cover IT FB.** David chooses a plain still frame from the finished Italian film, Claude Code saves it with FFmpeg as the Facebook cover in the form `facebook-standards.md` asks for, and Claude enters its file name on the Facebook sheet.
29-it-Li. **Thumbnail IT Li.** David chooses a plain still frame from the finished Italian film, Claude Code saves it with FFmpeg as the LinkedIn thumbnail in the form `linkedin-standards.md` asks for, and Claude enters its file name on the LinkedIn sheet.
29-it-YT. **Thumbnail IT YT.** David chooses a plain still frame from the finished Italian film, Claude Code saves it with FFmpeg as the YouTube thumbnail in the form `youtube-standards.md` asks for, and Claude enters its file name on the YouTube sheet.

30-en-FB. **Compliance check EN FB.** Claude checks the finished English film and its Facebook sheet row against `facebook-mybizz-spec.md` and `facebook-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-en-Li. **Compliance check EN Li.** Claude checks the finished English film and its LinkedIn sheet row against `linkedin-mybizz-spec.md` and `linkedin-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-en-YT. **Compliance check EN YT.** Claude checks the finished English film and its YouTube sheet row against `youtube-mybizz-spec.md` and `youtube-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.

30-de-FB. **Compliance check DE FB.** Claude checks the finished German film and its Facebook sheet row against `facebook-mybizz-spec.md` and `facebook-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-de-Li. **Compliance check DE Li.** Claude checks the finished German film and its LinkedIn sheet row against `linkedin-mybizz-spec.md` and `linkedin-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-de-YT. **Compliance check DE YT.** Claude checks the finished German film and its YouTube sheet row against `youtube-mybizz-spec.md` and `youtube-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.

30-es-FB. **Compliance check ES FB.** Claude checks the finished Spanish film and its Facebook sheet row against `facebook-mybizz-spec.md` and `facebook-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-es-Li. **Compliance check ES Li.** Claude checks the finished Spanish film and its LinkedIn sheet row against `linkedin-mybizz-spec.md` and `linkedin-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-es-YT. **Compliance check ES YT.** Claude checks the finished Spanish film and its YouTube sheet row against `youtube-mybizz-spec.md` and `youtube-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.

30-fr-FB. **Compliance check FR FB.** Claude checks the finished French film and its Facebook sheet row against `facebook-mybizz-spec.md` and `facebook-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-fr-Li. **Compliance check FR Li.** Claude checks the finished French film and its LinkedIn sheet row against `linkedin-mybizz-spec.md` and `linkedin-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-fr-YT. **Compliance check FR YT.** Claude checks the finished French film and its YouTube sheet row against `youtube-mybizz-spec.md` and `youtube-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.

30-it-FB. **Compliance check IT FB.** Claude checks the finished Italian film and its Facebook sheet row against `facebook-mybizz-spec.md` and `facebook-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-it-Li. **Compliance check IT Li.** Claude checks the finished Italian film and its LinkedIn sheet row against `linkedin-mybizz-spec.md` and `linkedin-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.
30-it-YT. **Compliance check IT YT.** Claude checks the finished Italian film and its YouTube sheet row against `youtube-mybizz-spec.md` and `youtube-standards.md` in `distribution/standards`, and reports every difference. A difference is corrected in the task that made it.

## Links

- **Uses:** [[[data-mybizz-mgt:marketing/film-production/film-production-reference]]](C:/data-mybizz-mgt/marketing/film-production/film-production-reference.md) (the procedures); [[[data-mybizz-mgt:marketing/film-production/film-production-config]]](C:/data-mybizz-mgt/marketing/film-production/film-production-config.md) (tools); [[[data-mybizz-mgt:marketing/shorts-production-template]]](C:/data-mybizz-mgt/marketing/shorts-production-template.md) (shorts tasks).
- **Topics:** marketing; media.
