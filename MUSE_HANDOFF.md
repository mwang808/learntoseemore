# Muse handoff — Astro v2 review and release readiness

> **Status update 2026-12-14 (Muse, local only):** ChatGPT review fixes incorporated (fact labels, image placeholders + CSS). All 8 unresolved images replaced with documented Wikimedia Commons PD/CC0 files — 23/23 verified in `image-register.json`. Fact audit done: 228 verified / 4 unverified / 2 needs-review remain (murat room, winged size, card-sharp date; see register). Build passes 52 pages; `astro check` still crashes (latest @astrojs/check 0.9.12, language-server 2.17.4 / astro2tsx 0.1.6 incompatibility) — documented in QA report. Browser viewport QA NOT run (no headless browser in environment). Deployment plan: `docs/DEPLOYMENT_PLAN.md`. Nothing pushed/deployed. Awaiting Min review + text revision.

Updated 2026-12-14. This package is a local working copy. Min/ChatGPT are handling source-level editorial and implementation review; Muse is asked to complete the items below that require external verification, a real browser/device environment, repository access, or deployment access.

## Non-negotiable boundaries

- Do not push, merge, open a PR, change GitHub settings, change Cloudflare Workers/Pages, edit DNS, or deploy until Min explicitly authorizes that specific release step.
- Do not publish any image whose source, attribution and reuse licence are not documented and checked.
- Do not mark facts as verified based on assumptions or copied draft text. Keep uncertainty visible.
- Do not change the approved artwork identities, canonical slugs, episode order, bilingual pairing, or video URLs without reporting the proposed change first.
- Do not remove the existing editorial constraints in the About page.

## Work completed in the ChatGPT working copy

- Added a visible distinction for both `unverified` and `needs-review` fact entries on artwork pages.
- Added graceful image placeholders on artwork detail pages and cards when a record has no local image path; avoids broken `<img>` elements.
- Updated the project README, this handoff, placeholder register and QA report to reflect the actual 23-work state rather than the obsolete 8-work migration description.

## Muse action list

### 1. Resolve image assets and rights (release blocker)

The 8 unverified image records are: `sardanapalus`, `odalisque`, `anne`, `coronation`, `liberty`, `venus`, `mona`, and `winged`.

- Five records currently have no image path in `src/data/artworks.json`: `odalisque`, `coronation`, `liberty`, `venus`, `mona`. Supply a suitable local image only after recording its source page, direct file/source identifier, creator/photographer credit, licence and permission/basis for reuse. Otherwise leave the designed placeholder in place.
- Three records have local prototype images but unverified provenance: `sardanapalus`, `anne`, `winged`. Either document the exact image provenance and reuse rights, or replace with a documented, reusable image. Do not assume the artwork's public-domain status clears the photograph.
- Keep `image-register.json` and each matching `imageCredit` record synchronized. Use `status: "verified"` only when all required rights metadata is checked. Include the exact required attribution and licence URL.
- Check that every non-null `image` path exists in `public/` and that every image has meaningful EN/ZH alt text.

### 2. Complete artwork fact verification (release blocker for factual claims)

- Audit all fact entries in `src/data/artworks.json`, in both languages. The current baseline is 186 `verified`, 34 `unverified`, and 14 `needs-review` entries.
- Prioritize explicit review flags: Hermaphroditus date/room; Young Martyr room; Card Sharp date/room; Mona Lisa room; Winged Victory room; Murat room; Sphinx date; and all unverified facts in the migrated records `sardanapalus`, `anne`, and `winged`.
- Check against authoritative museum/catalogue sources. For each verified fact, retain a source URL or citation in the record's source list. If a room or date cannot be reliably confirmed, remove the precise claim or leave it clearly marked as unverified; do not guess.
- Ensure EN and ZH values express the same verified information and status.
- Review the 23 bilingual introductions and visual observations for factual accuracy, editorial tone, grammar and consistency. They remain drafts for Min's final editorial approval.

### 3. Re-run code checks and browser QA

- Install dependencies from the lockfile and run `npm run build`.
- Diagnose the recorded `npm run check` crash (`@astrojs/check` / Astro compatibility); update compatible package versions if appropriate, then run the check again. Record the exact versions and outcome. Do not report a test as passed if it did not run.
- Use a real browser to test representative and edge-case pages in EN and ZH, including pages with verified images, unverified images, and no image path.
- Test at 320px, 390px, tablet and desktop widths. Check horizontal overflow, image sizing/crops, typography, language switching, video language selector, keyboard focus, console errors, missing assets and all internal links.
- Verify both language video IDs and titles against the intended public YouTube videos. Confirm the embeds load and selector updates both iframe and Watch on YouTube link.
- Update `docs/QA_REPORT.md` with actual browser/device, viewport, URLs/pages tested, failures and fixes.

### 4. Hosting/deployment plan — report only until approval

- Inspect the current Cloudflare Workers setup and identify the actual current deployment mechanism, domain routing, www/non-www canonical behavior, redirects and rollback path.
- Recommend whether the static `dist/` output should be deployed as Cloudflare Workers static assets or Cloudflare Pages, explaining trade-offs and migration risk.
- Do not modify the production Worker, Pages project, DNS, redirects, GitHub repository, or live site. Submit a written deployment plan and wait for Min's explicit approval.

## Acceptance criteria before asking Min for release approval

1. No broken image requests; unresolved image records use the designed placeholder.
2. No fact is silently presented as verified when its status is `unverified` or `needs-review`.
3. All 23 artwork identities, slugs, EN/ZH video pairings and episode order remain correct.
4. Rights and source metadata are complete for every image proposed for publication; unresolved assets remain unpublished/placeholders.
5. Build and static checks have truthful, reproducible QA records; mobile/tablet/desktop browser QA is complete.
6. README, placeholder register, image register, data records and QA report agree.
7. A deployment plan is submitted separately; no deployment action is taken without Min's approval.
