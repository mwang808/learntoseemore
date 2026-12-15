# Deployment plan — LearnToSeeMore V6.0 (plan only, 2026-12-14)

No action taken. Deployment only on Min's explicit, separate go-ahead.
Nothing in the V6.0 RC integration authorized deploy/push/Cloudflare/DNS.

## Target
- Existing Cloudflare Worker `learntoseemore` (static assets), apex
  `https://learntoseemore.com` canonical. Confirm Worker name, routes and
  current deploy trigger in the dashboard before any change; record the
  current live version as the rollback target.
- Preserve the existing www→apex redirect behavior exactly as found; verify
  current www DNS/redirect state first (2026-12-13 audit found no www DNS
  record — recheck; do not assume). Any www change needs Min's approval.

## Preconditions (all must hold before production deploy)
1. Min's publication approval: editorial status set to `published` by his
   decision, `npm run build:release` exits 0.
2. Remove review `noindex` (Base.astro robots meta) only as part of the
   authorized release build; regenerate/verify production sitemap.
3. Browser QA passed (desktop + mobile, Safari, keyboard, video toggle) —
   not yet done; no headless browser in the RC environment.
4. `astro check` crash resolved or explicitly waived by Min.

## Redirects
- Worker-level 301s (authoritative): `/louvre` → `/louvre-masterpieces/`,
  `/louvre.html` → `/louvre-masterpieces/`, www → apex (preserve existing).
- The Astro build also emits static meta-refresh stubs for `/louvre/` and
  `/louvre.html/` as a fallback; they are noindex and excluded from the
  sitemap. Worker 301s take precedence where configured.

## Deploy steps (each gated on Min approval)
1. Branch + PR with V6 source; merge only with Min's approval (ruleset lts_ai).
2. Build `npm ci --ignore-scripts && npm run build:release`; deploy `dist/`
   as a new Worker version; preview on workers.dev first for Min's review.
3. Promote to production route; keep previous version available.

## Smoke tests (immediately after deploy)
- `/`, `/zh/`, `/louvre-masterpieces/`, `/videos/`, `/about/` (+zh) return
  200 with correct titles/lang; one artwork page per language loads image,
  facts, sources, related works.
- Video embed loads and EN/中文 toggle switches ID/title/watch link.
- `/louvre` and `/louvre.html` 301 to `/louvre-masterpieces/`; www redirects
  to apex as before; http→https intact.
- `/sitemap-index.xml` lists 54 URLs; canonical/hreflang absolute; no
  `noindex` on production pages; robots.txt as intended.
- No 404s in a crawl of internal links; images serve from `/images/`.

## Rollback
- Criteria: any smoke-test failure, wrong content/language routing, broken
  video embeds site-wide, or redirect loops.
- Steps: roll back Worker to the recorded previous version (dashboard or
  `wrangler rollback`); DNS unchanged throughout, so rollback is minutes.
  Revert the PR merge afterwards if the release is abandoned.
