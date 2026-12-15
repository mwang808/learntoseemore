# Data Inventory — V6.1 (for bilingual privacy policy drafting)

Status: prep only, not published. Placeholders pending Min: GA4 measurement
ID, Ko-fi URL, privacy contact/controller identity.

## Services

| Service | Purpose | Loads when | Data |
|---|---|---|---|
| Cloudflare (proxy/tunnel; Web Analytics Phase 1) | Hosting, security, aggregate traffic | Every page (edge) | IP, user agent, request metadata at edge |
| Google Analytics 4 | Audience measurement | **Only after explicit consent** (banner Accept) | Page views + custom events below; IP anonymized by GA4 default |
| YouTube (youtube-nocookie) | Embedded video | **Only after click-to-load facade click** | Video playback data; YouTube cookies after load |
| Google Fonts | Typography | Every page | IP/user agent to Google (existing V6.0.1 behavior) |
| Ko-fi | Support link (ordinary external link, no embed/widget) | Only if visitor clicks | Ko-fi's own policy applies |

## Consent behavior

- Banner (EN/ZH) shown only when a GA4 ID is configured and no choice stored.
- `gtag.js` is not requested and no event is sent before consent.
- Choice stored in `localStorage` key `lts-consent-v1` (`granted`/`denied`).
- Decline: no analytics load, banner not reshown (until storage cleared).
- Consent defaults: `ad_storage`, `ad_user_data`, `ad_personalization` =
  denied; `allow_google_signals` and ad personalization signals off.
  No advertising signals, no remarketing.

## Cookies / storage

| Name | Set by | When | Purpose |
|---|---|---|---|
| `lts-consent-v1` (localStorage) | Site | On banner choice | Remember consent |
| `_ga`, `_ga_*` | GA4 | Only after consent | Distinguish visitors/sessions |
| YouTube cookies (e.g. `YSC`, `VISITOR_INFO1_LIVE`) | YouTube | Only after facade click | Playback/preferences |

No other first-party cookies. No accounts, forms, or PII collection on site.

## GA4 events (manual; automatic page_view disabled to avoid duplication)

`page_view`, `artwork_view`, `collection_view`, `video_start`,
`video_progress` (25/50/75), `video_complete`, `language_switch`,
`support_click`.
Parameters as applicable: `artwork_slug`, `collection`, `page_language`,
`video_language`, `percent`, `link_location`. No PII in parameters.

## Open items for final policy copy

- Controller identity + privacy contact (Min to confirm).
- GA4 property: data retention setting, region, DebugView validation.
- Cloudflare Web Analytics: confirm enabled + whether beacon is cookieless
  in final config (Phase 1).
- Withdrawal mechanism wording (clear site data / contact).
