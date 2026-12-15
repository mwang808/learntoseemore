# QA report — Astro v2 working copy

Updated 2026-12-14. Distinguish checks reported by Muse on the original delivered ZIP from source changes made in this review copy. The review-copy changes have not yet been confirmed by a fresh Astro build or real-browser run.

## 1. Muse's reported checks on the delivered v2 ZIP (2026-12-13)

- `npm install` — reported successful.
- `npm run build` — reported passed; 52 static pages (Home, Collection, About and 23 artwork pages in EN and ZH); sitemap generated.
- `npm run check` — did not run successfully. Muse reported `@astrojs/check` 0.9.12 crashing while transforming `.astro` files with Astro 5.18.2 (`astro2tsx convertToTsx is not a function`).
- Playlist audit — Muse reported 23 EN and 23 ZH videos in matching order; each ID was checked against an oEmbed title and duration.
- Dist checks — Muse reported 52 index pages, no `[[LTSM:` placeholder or `undefined` text, correct EN/ZH video IDs, working language-switch hrefs, and 23 collection cards.
- Not tested in Muse's environment: real browser rendering, 390px/320px responsive behavior, console errors, Google Fonts rendering and actual video playback.

These are Muse-reported results, not independently reproduced results in this review environment.

## 2. Review-copy changes made

- `src/components/ArtworkPage.astro`: facts with either `unverified` or `needs-review` status now receive a visible status label; previously only `needs-review` was labeled.
- `src/components/ArtworkPage.astro`: missing artwork image paths now render a designed placeholder instead of an image element with an empty source.
- `src/components/ArtworkCard.astro`: missing artwork image paths now render a designed card placeholder instead of a broken image element.
- `src/layouts/Base.astro`: added styling for the image placeholders and fact-status labels.
- Updated README, Muse handoff and placeholder register to match the 23-record catalogue and actual outstanding work.

## 3. Data audit performed against delivered ZIP

- Artwork records: 23.
- EN/ZH video records: 46; all records contain an ID and URL in the supplied JSON.
- Image-credit status: 15 `verified`, 8 `needs-verification`.
- The 8 unresolved image records are `sardanapalus`, `odalisque`, `anne`, `coronation`, `liberty`, `venus`, `mona`, and `winged`.
- Five of those eight have no image path in the data: `odalisque`, `coronation`, `liberty`, `venus`, `mona`.
- Fact verification across both languages: 186 `verified`, 34 `unverified`, 14 `needs-review`.
- All 23 records have `status: "content-review"`.

## 4. Pending verification in this review copy

- Fresh `npm install` and `npm run build` after source changes.
- Resolve/retest the `astro check` toolchain issue.
- Browser QA at 320px, 390px, tablet and desktop, including image-placeholder states.
- Actual video playback and selector testing.
- Verify all outstanding artwork facts and all eight image rights records.
- Confirm all image paths resolve and all image alt text is useful in both languages.
- Inspect the current Cloudflare setup and prepare a no-change deployment/rollback plan.

Do not describe the review-copy changes as build-passed or browser-tested until those checks have actually been run.

## 4. Muse verification + QA run 2026-12-14 (actual results)

- Code fixes incorporated from reviewed zip: fact labels for all non-verified (needs-review → Review needed/需要复核; other → Unverified/尚未核实), missing-image placeholders in ArtworkPage/ArtworkCard + Base CSS, null-safe imageCredit.
- Images: 8 unresolved replaced with documented Commons PD/CC0 files; register now 23 entries; all image paths exist.
- Facts: 228 verified / 4 unverified / 2 needs-review (see register for remaining 3 items ×2 languages).
- `npm install` from lockfile: OK. `npm run build`: PASSED, 52 pages, dist 11MB, sitemap generated.
- `npm run check`: STILL FAILS. Versions: astro 5.18.2, @astrojs/check 0.9.12 (latest on npm, `npm update` no change), @astrojs/language-server 2.17.4, @astrojs/astro2tsx 0.1.6, typescript 5.4.5. Error: `convertToTsx is not a function` transforming .astro files, exit 1. Transitive tool incompatibility, not project code (build compiles all pages). No compatible newer check version exists to try.
- Scripted dist checks: 52 index.html; zero `src="undefined"/"null"` or `[[LTSM:`; 24 img refs, 0 missing files; fact-status labels rendered (EN Unverified/Review needed, ZH 尚未核实/需要复核); 46/46 video IDs present, youtube-nocookie embeds; 54 internal links, 0 broken; collection 23 cards.
- Placeholder test: temp copy with mona image=null built OK; detail page renders `.image-missing`, card renders `.card-image-missing`, no undefined src. (In real build placeholders render 0 times since all 23 images present.)
- Served dist locally (python http.server): /, /zh/, /louvre-masterpieces/, artwork EN+ZH, image, sitemap-index.xml all HTTP 200.
- NOT run: real-browser viewport QA (320/390/tablet/desktop), console errors, keyboard focus, horizontal overflow, video playback — no headless browser available in this environment (no chromium/playwright). CSS breakpoints 800/480px retained. Required before launch.
