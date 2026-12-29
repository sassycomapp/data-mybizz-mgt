---
title: "marketing-translate"
description: Produce the German, Spanish, French and Italian versions of an approved English script
argument-hint: <script file name without .md>
doc-id: "mb-fcaccda3"
updated: "2026-12-04"
type: record
aliases: ["mb-fcaccda3"]
---
# Marketing translate

Script: $ARGUMENTS

## Steps
1. Read `/mnt/c/data-mybizz-mgt/marketing/scripts/$ARGUMENTS.md`.
2. Translate into German, Spanish (Spain), French and Italian only. Keep scene numbers, "On screen" notes and structure identical. The on-screen words of the pictures are translated later (process 6.1).
3. David cannot judge these languages. Assure each objectively:
   - Word count per scene vs English (state the ratio).
   - Estimated pace per scene: the translation's syllables divided by the English scene's narration time. Translations are narrated at pace 1.0. Flag any scene above the language's natural limit (French 7.18, German 5.97, Italian 6.99, Spanish 7.82 syllables a second; `marketing/film-production/film-production-reference.md`, process 6.2) and shorten it.
   - Brand statement and product names consistent with existing translated scripts.
4. Output a table: language, file name, total words, estimated pace per scene, flags.
5. File names: `$ARGUMENTS-de.md`, `-es.md`, `-fr.md`, `-it.md` in the same folder.
6. Ask approval to write all four files.
