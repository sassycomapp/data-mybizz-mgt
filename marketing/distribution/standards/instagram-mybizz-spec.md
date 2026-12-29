---
title: Instagram, Mybizz specification
updated: "2026-12-08"
doc-id: "mb-046642be"
type: marketing
aliases: ["mb-046642be"]
---

# Instagram, Mybizz specification

Source standard: `instagram-standards.md` in this folder.

## Mybizz preferences

| Decision | Value |
|---|---|
| One video file per item, used on every channel | Yes |
| Shorts format | Vertical 9:16, under 60 seconds, posted as Reels |
| Film length | 5 to 7 minutes typical; under 10 minutes always; posted as Reels |
| Film file size | About 45 MB typical |
| Format | MP4, H.264, AAC, 48 kHz audio, 1080p |
| Languages | English, French, German, Spanish, Italian; one file and one row per language |
| Subtitles | Burned into the video from the narration script, exact in each language. Platform closed captions are not enabled |
| AI label | On for every film and Short |
| Caption length | 300 characters maximum, including hashtags |
| Planned publish date | Planning field only; the posted date is recorded on the Films and Shorts sheets |

## Applied specifications

| Item | Films (as Reels) | Shorts (as Reels) |
|---|---|---|
| Aspect ratio | 9:16 recommended; Mybizz films use 9:16 only if the framing allows it. Not yet fixed by a Mybizz standard | 9:16 |
| Maximum length in the app | Up to 20 minutes; Reels over 3 minutes are not recommended to new audiences | Same |
| Maximum length via the API | 15 minutes | 15 minutes |
| Maximum file size via the API | 300 MB | 300 MB |
| Frame rate | 23 to 60 FPS | Same |
| Container | MP4 (Mybizz standard) | MP4 |
| Cover | Choose a frame from the video; cover size not verified | Same |

## Upload pack, per row

| Field | Source |
|---|---|
| Item code, video file name, language | Catalog row |
| Caption | Channel sheet, Instagram |
| Hashtags | Channel sheet, Instagram |
| AI label setting | On |
| Cover frame | Channel sheet, Instagram |
| Planned publish date | Channel sheet, Instagram |

## Upload steps

**Film**

1. Open the Instagram app on a phone, signed in to @mybizzlive.
2. Tap Create, then Reel, and select the film file. Tap Next.
3. Tap More options. Leave closed captions off.
4. Turn on the Add AI label toggle.
5. Paste the caption from the pack.
6. Choose the cover frame.
7. Share at the date in the pack.
8. Record the posted date in the Films sheet.

**Short**

1. Open the Instagram app, signed in to @mybizzlive.
2. Tap Create, then Reel, and select the Short file. Tap Next.
3. Tap More options. Leave closed captions off.
4. Turn on the Add AI label toggle.
5. Paste the caption from the pack.
6. Choose the cover frame.
7. Share at the date in the pack.
8. Record the posted date in the Shorts sheet.

## Addendum: aspect ratio of films

Meta's developer documentation requires an aspect ratio between 0.01:1 and 10:1 and recommends 9:16 to avoid cropping or blank space (source: Meta for Developers, Instagram Graph API, IG User Media, https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media). Instagram's own Help Center page could not be read, so this rule comes from Meta's developer documentation. A 16:9 film is accepted, but Instagram shows it as a small strip with blank bars above and below. The line "Not yet fixed by a Mybizz standard" in the table "Applied specifications" reads: "16:9 accepted; 9:16 recommended."
