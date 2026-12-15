# UTM Convention — LearnToSeeMore

All values: **lowercase `snake_case`**, no spaces, no PII (no names, emails,
user IDs, or free-text that could identify a person).

## Parameters

| Parameter | Rule | Examples |
|---|---|---|
| `utm_source` | Platform | `youtube`, `tiktok`, `xiaohongshu`, `wechat`, `instagram`, `newsletter` |
| `utm_medium` | Fixed per source (below) | `organic_video`, `organic_social`, `email` |
| `utm_campaign` | Collection slug, normalized (lowercase, hyphens → underscores) | `louvre_masterpieces` |
| `utm_content` | `artwork_slug_language`, normalized | `mona_lisa_en`, `mona_lisa_zh` |

## Source → medium mapping (fixed)

- `youtube`, `tiktok` → `organic_video`
- `xiaohongshu`, `wechat`, `instagram` → `organic_social`
- `newsletter` → `email`

## Example

```
https://learntoseemore.com/artworks/mona-lisa/?utm_source=youtube&utm_medium=organic_video&utm_campaign=louvre_masterpieces&utm_content=mona_lisa_en
https://learntoseemore.com/zh/artworks/mona-lisa/?utm_source=xiaohongshu&utm_medium=organic_social&utm_campaign=louvre_masterpieces&utm_content=mona_lisa_zh
```

## Rules

1. Never invent a new medium for an existing source; extend the table first.
2. Campaign is always the collection slug; artwork detail goes in content.
3. Language suffix in content is `en` or `zh`, matching the landing page.
4. No PII in any parameter, ever.
