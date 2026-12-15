# LearnToSeeMore V6.0 RC — Astro integration (local, not deployed)

This is a local implementation candidate for review. It is not connected to the live site and has not been pushed, deployed, or used to change GitHub, Cloudflare, DNS, or production settings.

## Stack and content model

- Astro 5 static site generation; output directory: `dist/`.
- Source catalogue: `src/data/artworks.json` (23 canonical artwork records).
- Each artwork has one stable `id` and shared `slug`, with EN/ZH page content and separate EN/ZH video records.
- English routes are at `/`; Chinese routes are under `/zh/`.
- Current MVP requires no database, server runtime, API key, or CMS.

## Run locally

```bash
npm install
npm run dev
```

Build and preview:

```bash
npm run build
npm run preview
```

`npm run check` currently crashes (`convertToTsx is not a function`, astro2tsx WASM under Node 24.22.1) even with latest @astrojs/check 0.9.12 / astro 5.18.2 / typescript 5.9.3. Do not treat that as a successful check; see docs/V6_QA_REPORT.md.

## Routes (54 content pages)

- `/` and `/zh/`
- `/louvre-masterpieces/` and `/zh/louvre-masterpieces/`
- `/videos/` and `/zh/videos/`
- `/about/` and `/zh/about/`
- `/artworks/<slug>/` and `/zh/artworks/<slug>/` (23 slugs)
- Legacy `/louvre` and `/louvre.html` redirect to `/louvre-masterpieces/`
  (static stubs in build; Worker 301 planned — docs/DEPLOYMENT_PLAN.md)

## Current catalogue state (V6.0 RC, 2026-12-14)

- V5.3 final editorial content integrated for all 23 works (en+zh), with 46 language-specific video records; see docs/V6_QA_REPORT.md.
- Record status remains `content-review` for all 23 works: the V5.3 handoff does not grant publication approval, so the release gate intentionally fails until Min approves publication.
- Review build carries `noindex,nofollow` on every page.
- All 23 image assets now have entries in `image-register.json` with verified source/licence records (Wikimedia Commons PD/CC/CC0). The 8 previously unresolved records (sardanapalus, odalisque, anne, coronation, liberty, venus, mona, winged) were replaced 2026-12-14 with documented Commons files; the 5 formerly path-less records now have images. The designed placeholder remains as a fallback for any future missing image.
- Facts: 228 entries verified against `src/data/fact-sources.json` primary-source records.
- Remaining before release: Min's publication approval, browser QA, astro check fix/waiver. See `docs/V6_QA_REPORT.md` and `docs/DEPLOYMENT_PLAN.md`.

## Publication and deployment boundaries

- Do not publish an image until its source, photographer/creator credit, licence and permitted reuse are documented.
- Do not convert `unverified` or `needs-review` facts to `verified` without checking an authoritative source and recording it.
- Do not invent missing facts, image credits, artwork identities, sources, or video URLs.
- Do not push to GitHub, open a PR, change Cloudflare/DNS, or deploy until Min explicitly approves the reviewed implementation and hosting plan.
- The About page intentionally avoids the three previously rejected editorial-principle statements.

## Muse's remaining tasks

See `MUSE_HANDOFF.md` for the precise implementation, rights, fact-verification, browser-QA and deployment tasks. Muse is responsible for deployment only after Min's separate approval.
