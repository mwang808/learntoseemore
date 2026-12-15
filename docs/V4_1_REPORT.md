# V4.1 engineering report — 2026-12-14 (Muse)
Baseline: learntoseemore-astro-v4-review.zip (ChatGPT). Content copy/schemas untouched.

## Security review (Min's conditions)
- Archive: 69 entries, no unsafe paths, no symlinks, no executables.
- package.json: only change vs V3 = release:check/build:release scripts; no lifecycle/postinstall scripts; deps identical (astro, @astrojs/sitemap, @astrojs/check, typescript).
- package-lock.json byte-identical to V3. astro.config.mjs unchanged (site learntoseemore.com, sitemap, trailingSlash).
- scripts/release-check.mjs reviewed: read-only fs checks, no network/exec.
- Extracted to isolated dir; `npm ci --ignore-scripts` used; no scripts enabled (none needed).

## Commands / exit codes (Node v24.22.1, npm 10.9.4)
- npm ci --ignore-scripts: exit 0.
- npm run build: exit 0, 52 pages, sitemap created. Ordinary build usable for internal preview.
- npm run check: exit 1 — convertToTsx crash in @astrojs/language-server astro2tsx (same known transitive bug; @astrojs/check 0.9.12 latest). Toolchain blocker, not suppressed.
- npm run release:check: exit 1 as designed — 29 errors (23 editorial approval missing + 6 non-verified facts: murat location EN/ZH, card-sharp date EN/ZH, winged size EN/ZH). Drafts NOT marked approved.
- npm run build:release: exit 1 (gate blocks before build). Correct behavior.

## Scripted dist verification
52 HTML pages; canonical 52 unique; hreflang en/zh/x-default on all 52; og:image 52, all absolute learntoseemore.com URLs; language switching reciprocal on all 23 artwork pairs; 46/46 video IDs present; 0 undefined/null img src; 0 broken internal links; 24 dist images; fact warnings render (EN Review needed/Unverified, ZH 需要复核/尚未核实).

## Browser QA
NOT run: no headless browser (chromium/chrome absent) in this environment. 320/390/768/1440, focus, overflow, console remain unverified — launch blocker, no pass claimed.

## Changed files in V4.1
docs/V4_1_REPORT.md (new), docs/DEPLOYMENT_PLAN.md (preview plan appended), CHANGELOG.md. No code/content changes needed — no reproducible engineering defects found beyond known astro check tool bug.

## Outstanding
Min text revision (23 drafts); 3 flagged facts (murat room, winged size, card-sharp date); browser QA; hosting/www decisions; astro check upstream fix.
