---
title: TikTok specifications
updated: "2026-12-08"
doc-id: "mb-82c6a917"
type: marketing
aliases: ["mb-82c6a917"]
---

# TikTok specifications

## Sources

1. [TikTok for Developers, Content Posting API, Media Transfer Guide](https://developers.tiktok.com/doc/content-posting-api-media-transfer-guide), last updated 2026-11-26, read 2026-12-04.
2. [TikTok for Developers, Content Posting API, Direct Post](https://developers.tiktok.com/doc/content-posting-api-reference-direct-post), last updated 2026-11-25, read 2026-12-04.
3. [About AI-generated content, TikTok Support](https://www.tiktok.com/support/faq_detail?id=7636670084747893268), read in browser 2026-12-05.

The TikTok support pages for uploads (support.tiktok.com and tiktok.com/support) redirected to login or the TikTok home page when read in a browser on 2026-12-04. In-app upload rules are therefore not verified from TikTok's own pages.

## Video (scheduling tool or API)

| Rule | Value | Source |
|---|---|---|
| Length for all creators | Up to 3 minutes | 1 |
| Length for some creators | Up to 5 or 10 minutes, by account access | 1 |
| Longest video through the API | 10 minutes | 1 |
| File size | 4 GB maximum | 1 |
| Formats | MP4 recommended; WebM; MOV | 1 |
| Codecs | H.264 recommended; H.265; VP8; VP9 | 1 |
| Frame rate | 23 to 60 FPS | 1 |
| Picture size | 360 to 4096 pixels, each side | 1 |
| Upload Content-Type values | video/mp4, video/quicktime, video/webm | 2 |
| Unaudited API clients | Content is restricted to private viewing | 2 |
| Mybizz format | MP4 only | Mybizz standard |

Whether the Mybizz account has access to 5 or 10 minute uploads is not verified. Mybizz videos are 5 to 7 minutes.

## Metadata

| Item | Value | Source |
|---|---|---|
| Caption, scheduling tool or API | Maximum 2,200 UTF-16 runes. Field is post_info.title. Hashtags and mentions are matched | 2 |
| Caption, typed in the app | Not verified on TikTok's pages | Not found |
| Cover | Chosen by frame timestamp (video_cover_timestamp_ms). Custom cover image upload not stated | 2 |

## AI disclosure

| Item | Value | Source |
|---|---|---|
| Requirement | TikTok encourages labels for content completely generated or significantly edited by AI. It also requires creators to label all AI-generated content that contains realistic images, audio and video | 3 |
| Significant edit | A primary subject shown doing or saying something they did not, or an AI face-swap | 3 |
| How to label in the app | Video: tap Add post, record or upload, tap Next, tap More options, then turn on the AI-generated content setting | 3 |
| Label text | Disclosure can also be added as text, a hashtag sticker or context in the post description | 3 |
| Creator label | Reads "creator labelled as AI-generated". Misleading use is a violation | 3 |
| Auto-label | TikTok may apply "AI-generated" automatically when AI effects are used or when the file has Content Credentials (C2PA). An auto-label cannot be removed | 3 |
| Distribution | Turning the setting on does not affect distribution if the post follows the Community Guidelines | 3 |
| Prohibited even if labelled | Fake authoritative sources or crisis events; falsely showing public figures in certain contexts; likeness of under-18s; likeness of adult private figures without permission | 3 |
| API self-disclosure | Field is_aigc, boolean. Set true if the video is AI-generated | 2 |
| Applies to Mybizz | Yes. Mybizz presenters and narration are AI-generated and realistic (see the official statements in `distribution-strategy.md`) | 3 |

## Not stated on the sources

- Aspect ratio.
- Minimum length.
- Subtitle rules.
- Custom cover image rules.
- In-app caption limit.
- In-app upload length for the Mybizz account.
