---
title: YouTube specifications
updated: "2026-12-08"
doc-id: "mb-1100fa1d"
type: marketing
aliases: ["mb-1100fa1d"]
---

# YouTube specifications

## Sources

1. [YouTube Shorts](https://support.google.com/youtube/answer/10059070), read 2026-12-04.
2. [Recommended upload encoding settings](https://support.google.com/youtube/answer/1722171), read 2026-12-04.
3. [Edit video settings](https://support.google.com/youtube/answer/57404), read 2026-12-04.
4. [Add custom thumbnails on YouTube](https://support.google.com/youtube/answer/72431), read 2026-12-04.
5. [Disclosing use of GenAI content](https://support.google.com/youtube/answer/14328491), read 2026-12-04.
6. [Supported YouTube file formats](https://support.google.com/youtube/troubleshooter/2888402), read 2026-12-04.
7. [Supported subtitle and closed caption files](https://support.google.com/youtube/answer/2734698), read 2026-12-04.

## Video

| Rule | Value | Source |
|---|---|---|
| Shorts maximum length | 3 minutes | 1 |
| Shorts maximum resolution | 1080p | 1 |
| Shorts orientation | Vertical | 1 |
| Long-form standard aspect ratio on a computer | 16:9 | 2 |
| Container | MP4, no edit lists, moov atom at the front | 2 |
| Video codec | H.264, High profile, progressive scan | 2 |
| Frame rate | Same as recorded; common values 24, 25, 30, 48, 50, 60 | 2 |
| Audio codec | AAC-LC or Opus | 2 |
| Audio sample rate | 48 kHz | 2 |
| Bitrate at 1080p, SDR | 8 Mbps at 24, 25, 30 fps; 12 Mbps at 48, 50, 60 fps | 2 |
| Supported formats | .MOV, .MPEG-1, .MPEG-2, .MPEG4, .MP4, .MPG, .AVI, .WMV, .MPEGPS, .FLV, 3GPP, WebM, DNxHR, ProRes, CineForm, HEVC (H.265) | 6 |
| Mybizz format | MP4 only | Mybizz standard |

## Thumbnails

| Item | Value | Source |
|---|---|---|
| Video thumbnail | 3840x2160 recommended; minimum width 640 px; JPG or PNG; maximum 50 MB; 16:9 | 4 |
| Shorts thumbnail | 2160x3840 recommended; minimum height 640 px; 9:16 | 4 |
| Upload | Requires a verified account; a daily limit applies, number not stated | 4 |

## Metadata

| Item | Value | Source |
|---|---|---|
| Title | Maximum 100 characters; no invalid characters | 3 |
| Description | Maximum 5,000 characters; no invalid characters | 3 |
| Caption and subtitle formats | Basic: .srt, .sbv or .sub, .mpsub, .lrc, .cap. Advanced: .smi or .sami, .rt, .vtt, .ttml, .dfxp. Broadcast: .scc (preferred), .stl, .tds, .cin, .asc, .cap | 7 |

## AI disclosure

| Item | Value | Source |
|---|---|---|
| When required | Content that is altered or synthetic and seems realistic, including a realistic scene that did not occur | 5 |
| Exempt | Non-realistic content, minor edits, and AI used for production assistance such as script, outline, thumbnail or title | 5 |
| How it is set | In YouTube Studio under Attributes, "AI use" (called "Altered content" on the settings page): Yes when the content meets the requirement | 5, 3 |
| Effect of Yes | YouTube adds a label to the video | 5 |
| Applies to Mybizz | Yes. Mybizz presenters and narration are AI-generated and realistic (see the official statements in `distribution-strategy.md`) | 5 |

## Not stated on the sources

- Regular-upload maximum file size and maximum length. Not stated on sources 6 and 7. A pasted third-party note gives 256 GB and 12 hours; not verified. Not a constraint for Mybizz: films are 5 to 7 minutes and about 45 MB.
- Tag count and length limits. A pasted note gives 500 characters in total; not verified. Not a constraint for Mybizz.
- Caption and subtitle file size limits.
