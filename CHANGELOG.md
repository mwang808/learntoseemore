## V6.0.1 RC — 2026-12-14 (astro check fix, local only)
- Root cause: @astrojs/language-server 2.17.4 (via @astrojs/check 0.9.12) depends on @astrojs/astro2tsx 0.1.6, whose WASM napi exports (convertToTsx etc.) initialize as undefined in this environment under both Node 24.22.1 and clean Node 22.22.1 LTS — reproduced before fixing.
- Fix: package.json overrides pin @astrojs/language-server to 2.16.16 (last line without astro2tsx dependency); engines node ^20.19.0 || >=22.12.0 declared. No content/design/editorial-flag changes.
- Verified Node 22.22.1 / npm 10.9.4: npm ci --ignore-scripts exit 0; npm run check exit 0 (13 files, 0 errors, 0 warnings, 5 hints); npm run build exit 0 (54 pages); npm run release:check exit 1 with exactly 23 editorial-approval errors (gate intact).
- Remove the override once astro2tsx/language-server ship a working WASM init; retest check before release.

