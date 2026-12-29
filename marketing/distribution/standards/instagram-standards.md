---
title: Instagram specifications
updated: "2026-12-08"
doc-id: "mb-39a4b5d7"
type: marketing
aliases: ["mb-39a4b5d7"]
---

# Instagram specifications

## Sources

1. [Meta for Developers, Instagram Graph API, IG User Media, Reel Specifications](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media), read 2026-12-04. These rules apply to Reels published through the API.
2. [Meta for Developers, Instagram content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing), read 2026-12-04. Contains the AI disclosure parameter for API publishing.
3. [Label AI content on Instagram, iPhone App Help](https://help.instagram.com/761121959519495/?cms_platform=iphone-app), read in browser 2026-12-04.
4. [Manage closed captions for your reels on Instagram, iPhone App Help](https://help.instagram.com/7487270478066359/?cms_platform=iphone-app), read in browser 2026-12-04.
5. [Create and edit reels, Instagram Help Centre](https://help.instagram.com/1335402328251028/), read in browser 2026-12-04.

The Instagram Help Centre pages are readable only in a browser session. Meta's transparency page could not be read.

## Reels

| Rule | Value | Source |
|---|---|---|
| Duration, in the app | Up to 20 minutes. Reels over 3 minutes are not recommended to new audiences | 5 |
| Duration, via the API | 3 seconds minimum, 15 minutes maximum | 1 |
| Aspect ratio | Between 0.01:1 and 10:1; 9:16 recommended to avoid cropping or blank space | 1 |
| Maximum width | 1920 pixels | 1 |
| Frame rate | 23 to 60 FPS | 1 |
| Container | MOV or MP4, no edit lists, moov atom at the front | 1 |
| Video codec | HEVC or H.264, progressive scan, closed GOP, 4:2:0 | 1 |
| Video bit rate | Variable, 25 Mbps maximum | 1 |
| Audio codec | AAC, 48 kHz maximum, mono or stereo | 1 |
| Audio bit rate | 128 kbps | 1 |
| File size | 300 MB maximum | 1 |
| Carousels | Reels cannot appear in carousels | 1 |
| Mybizz format | MP4 only | Mybizz standard |

## Metadata

| Item | Value | Source |
|---|---|---|
| Reel cover photo | JPEG, 8 MB maximum, sRGB, 9:16 recommended | 1 |
| In-app captions | Automatic closed captions from speech recognition, turned on under More options when creating a reel. Caption translation is a separate toggle | 4 |
| Caption character limit | Not stated on the sources | Not found |
| Uploaded caption files | Not described on the source | Not found |

## AI disclosure

| Item | Value | Source |
|---|---|---|
| When required | Photorealistic video, or realistic-sounding audio, digitally created or materially edited with AI, must be labelled before sharing. Example: a realistic-looking video of an AI-generated person talking | 3 |
| Not required | An outdoor landscape in a cartoon style; minor edits such as colour correction | 3 |
| How it is set | Create a reel, then tap the toggle next to "Add AI label" | 3 |
| Without a label | Content becomes ineligible for Reels and Feed recommendations | 3 |
| API self-disclosure | Set is_ai_generated to true when creating the media container | 2 |
| Applies to Mybizz | Yes. Mybizz presenters and narration are AI-generated and realistic (see the official statements in `distribution-strategy.md`) | 3 |

## Not stated on the sources

- Caption character limit. Mybizz sets its own caption standard well below any platform limit.
- Reel cover size and format. A pasted third-party note gives 420x654 pixels (aspect ratio 1:1.55); not verified. It sets the shape of the cover image on the profile grid, and affects Mybizz only if a custom cover is uploaded.
- Feed video length.
- Uploaded subtitle file rules.
