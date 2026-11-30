---
title: "marketing-translate"
description: Produce the German, Spanish, French and Italian versions of an approved English script
argument-hint: <script file name without .md>
doc-id: "mb-fcaccda3"
updated: "2026-11-30"
---
# Marketing translate

Script: $ARGUMENTS

## Steps
1. Read `/mnt/c/data-mybizz-mgt/marketing/scripts/$ARGUMENTS.md`.
2. Translate into German, Spanish (Spain), French and Italian only. Keep scene numbers, "On screen" notes and structure identical.
3. David cannot judge these languages. Assure each objectively:
   - Word count per scene vs English (state the ratio).
   - Estimated spoken duration per scene at pace 0.85; flag any scene more than 15% longer than English, and shorten it.
   - Brand statement and product names consistent with existing translated scripts.
4. Output a table: language, file name, total words, estimated duration, flags.
5. File names: `$ARGUMENTS-de.md`, `-es.md`, `-fr.md`, `-it.md` in the same folder.
6. Ask approval to write all four files.
