# V6.0 RC QA report — 2026-12-14 (local only)

Integration of the V5.3 final editorial/design handoff into a copy of the V4.1
Astro baseline. No deploy, push, Cloudflare, DNS, email, or paid action taken.

## Data join
- `editorial-content.json` joined to `src/data/artworks.json` by exact slug:
  23/23 matched, no duplicates, no unmatched, `en`+`zh` present for all.
- Mapped per handoff: intro→`content[lang].intro`, details→`whatToLookFor`
  (3 items × 46 records), facts→`content[lang].facts`, watch→new
  `content[lang].watch`, hook→`artwork.hook[lang]`. Legacy `storyContext` and
  `sourcesAndCredits` removed; script references/notes kept as non-public
  `provenance`.
- IDs, `related`, EN/ZH video tuples (ID/URL/title/duration), alt text and
  image credits preserved; editorial title/video/alt/credit records were
  already identical to baseline (verified field-by-field).
- Card metadata (artist · date) updated from the V5.3 static pages
  (31 of 46 language records changed, e.g. Winged Victory c. 200–175 BCE,
  Card Sharp c. 1636–1640); identical wherever a work is shown.
- Images: all 24 files in `public/images/` byte-identical (sha256) to V5.3
  `dist/images/`, including `ltsm-logo.svg`; no bytes replaced.
- `fact-sources.json` copied to `src/data/fact-sources.json`;
  `image-register.json` preserved. Brand copy in `src/data/brand.json`.

## Approval flags / release gate (honest state)
- Editorial status left at `content-review` for all 23. The V5.3 handoff is
  Min-accepted final editorial content, but the handoff explicitly does not
  grant publication approval, so `published` was NOT set.
- Facts: 228 fact entries (both languages) marked `verified`, each artwork
  joined to its `fact-sources.json` record (primary Louvre Collections source
  supporting identity/artist/date/medium/dimensions/museum listing).
- `npm run release:check` → exit 1, exactly 23 failures, all
  "editorial approval missing". No image or fact failures.
- `npm run build:release` → exit 1 (blocked by the same gate, by design).

## Toolchain
- Node v24.22.1, npm 10.9.4.
- `npm ci --ignore-scripts` (clean, node_modules/dist/.astro removed) → exit 0.
- `npm run build` → exit 0, 54 pages.
- `npm run check` → exit 1 (pre-existing `convertToTsx is not a function`).
  Attempted fixes in the isolated copy: `@astrojs/check` is already latest
  (0.9.12, language-server 2.17.4, astro2tsx 0.1.6); astro 5.16→5.18.2
  (latest 5.x patch) and typescript 5.4.5→5.9.3 kept (build still passes);
  typescript 6 also tried and reverted. Root cause: `@astrojs/astro2tsx`
  WASM/napi module loads with all exports `undefined` under Node 24.22.1 in
  this environment (verified by direct import). Not fixable by dependency
  updates available today; retest on a different Node version or when
  astro2tsx/check ship a fix. Astro 7 (latest major) was not adopted in an RC.

## Scripted dist QA (`python3 scripts/qa-dist.py`, exit 0)
- 54 content pages (46 artwork + 8 brand: home/about/louvre/videos × en/zh),
  route set identical to V5.3 reference; +2 redirect stubs
  (`/louvre/`, `/louvre.html/` meta-refresh, noindex).
- Every page: exactly one title (identical to V5.3), correct `lang`,
  `noindex,nofollow`, absolute canonical/hreflang en+zh+x-default/OG matching
  the route, reciprocal EN/中文 switch hrefs.
- Internal links/assets: 0 broken (all root-relative clean URLs).
- Video: 46 distinct YouTube IDs, embed ID per page identical to V5.3,
  both language buttons + watch-on-YouTube fallback on all 46 pages.
- Sitemap: 54 absolute URLs, no redirect stubs.
- No placeholders, challenge/takeaway/story-context text, or unverified-fact
  labels in output.
- Rendered-text parity vs V5.3 dist: all 54 pages ≥98% token/8-gram
  containment (0 pages below threshold).

## YouTube
- oEmbed check: 46/46 IDs returned HTTP 200 with titles.
- Playback was NOT confirmed (no browser); embeds use youtube-nocookie with
  a watch-link fallback, per handoff.

## Not tested
- No headless browser in this environment (`chromium`, `google-chrome`,
  `webkit` all absent): no browser, Safari, keyboard-navigation, viewport,
  overflow, or video-toggle interaction testing was performed. The V5.3
  handoff QA (qa/*.json) covers the reference design, not this build.
  Browser QA remains a pre-release requirement.

## V6.0.1 astro check fix — 2026-12-14
- Reproduced convertToTsx crash in clean isolated Node 22.22.1 (npm 10.9.4): npm ci --ignore-scripts exit 0, npm run check exit 1, astro2tsx exports undefined on direct import.
- Fix: overrides @astrojs/language-server=2.16.16. After: check exit 0 (0 errors/0 warnings/5 hints), build exit 0 (54 pages), release:check exit 1 (23 editorial errors only).
