---
title: Facebook specifications
updated: "2026-12-08"
doc-id: "mb-c38fd1b9"
type: marketing
aliases: ["mb-c38fd1b9"]
---

# Facebook specifications

## Sources

1. [Meta for Developers, Video API, Reels publishing](https://developers.facebook.com/docs/video-api/guides/reels-publishing), read 2026-12-04. Applies to Reels published through the API.
2. [Meta for Developers, Video API, Publishing](https://developers.facebook.com/docs/video-api/guides/publishing), read 2026-12-04.
3. [Create a reel on Facebook, Facebook Help Centre](https://www.facebook.com/help/android-app/2862139500770200), read in browser 2026-12-04.
4. [Meta for Developers, Video thumbnails](https://developers.facebook.com/docs/graph-api/reference/video/thumbnails), read 2026-12-04.
5. [Meta for Developers, Video captions](https://developers.facebook.com/docs/graph-api/reference/video/captions), read 2026-12-04 (in an earlier session).
6. [Label AI content on Facebook, Facebook Help Centre](https://www.facebook.com/help/7434563519957988/), read in browser 2026-12-04.

The Facebook Help Centre pages are readable only in a browser session. Meta's developer pages are read through the developer documentation.

## Video

| Rule | Value | Source |
|---|---|---|
| Reel length (API) | 3 to 90 seconds | 1 |
| Reel posted as a Page story | Maximum 60 seconds | 1 |
| Page video length | Not stated. All videos are shared as Reels "regardless of length or orientation" | 3 |
| Aspect ratio | 9:16 | 1 |
| Resolution | 1080x1920 recommended; minimum 540x960 | 1 |
| Frame rate | 24 to 60 FPS | 1 |
| File type | MP4 recommended; Page video upload type video/mp4 | 1, 2 |
| Video codec | H.264 or H.265 (VP9 and AV1 also supported) | 1 |
| Video settings | 4:2:0 chroma, closed GOP of 2 to 5 seconds, progressive scan, fixed frame rate | 1 |
| Audio codec | AAC Low Complexity | 1 |
| Audio | Stereo, 48 kHz, 128 kbps or higher | 1 |
| API publishing limit | 30 posts in a 24-hour moving period | 1 |
| Mybizz format | MP4 only | Mybizz standard |

## Metadata

| Item | Value | Source |
|---|---|---|
| Title | Field exists; character limit not stated | 1 |
| Description | Field exists; supports hashtags; character limit not stated | 1 |
| Reel cover photo | Custom cover photo supported; size and format not stated | 1, 3 |
| Page video thumbnail | Maximum 10 MB; same aspect ratio as the video; dimensions not stated | 4 |
| Caption and subtitle files | SRT. File name must be in the format filename.locale.srt; a wrong name returns error 386 (example: filename.en_US.srt). Maximum 200K. Documented for the Page video captions endpoint | 5 |
| Reel caption files | Not stated. Meta's Reels publishing guide has no caption parameter | 1 |

## AI disclosure

| Item | Value | Source |
|---|---|---|
| When required | Photorealistic video, or realistic-sounding audio, digitally generated or altered with AI, must be labelled before sharing. Example: a reel narrated with a realistic AI-generated voiceover. Images are not required | 6 |
| How it is set | For a reel: in the left-hand menu, turn on "Add AI Label" after creating the reel | 6 |
| Without a label | Penalties may apply | 6 |
| API disclosure | Parameter is_ai_generated, boolean, default false | 1 |
| Applies to Mybizz | Yes. Mybizz presenters and narration are AI-generated and realistic (see the official statements in `distribution-strategy.md`) | 6 |

## Not stated on the sources

- Title and description character limits.
- Reel cover size and format.
- Whether the filename.locale.srt rule applies to Reels.
- Reels subtitle rules.
- File size limit for Reels or Page video.
