# LearnToSeeMore 2.0 — outstanding verification and placeholder register

Updated 2026-12-14 after ChatGPT review fixes + Muse verification pass. 23 artwork records, 46 EN/ZH video records, all 23 `content-review` drafts pending Min's editorial approval.

## A. Images — RESOLVED 2026-12-14 (23/23 verified)

The 8 previously unresolved records were replaced with documented Wikimedia Commons files (exact source page, credit, licence in `image-register.json` and each record's `imageCredit`); undocumented prototype JPGs overwritten:

| ID | New source file (Commons) | Licence |
|---|---|---|
| sardanapalus | Mort de Sardanapale - Eugène Delacroix - Musée du Louvre Peintures RF 2346.jpg (photo Shonagon) | Public domain |
| odalisque | Jean Auguste Dominique Ingres, La Grande Odalisque, 1814.jpg | Public domain |
| anne | Leonardo da Vinci - Virgin and Child with St Anne C2RMF retouched.jpg | Public domain |
| coronation | Jacques-Louis David - The Coronation of Napoleon (1805-1807).jpg | Public domain |
| liberty | La Liberté guidant le peuple - RF 129 - après restauration 2024.jpg | Public domain |
| venus | Venus de Milo from Paris Project, 44.jpg (Wilfredor) | CC0 |
| mona | Mona Lisa, by Leonardo da Vinci, from C2RMF retouched.jpg | Public domain |
| winged | Nike of Samothrace, Paris, Louvre.jpg (Wilfredor) | CC0 |

The 5 formerly path-less records (odalisque, coronation, liberty, venus, mona) now have image paths. Bilingual placeholders (ArtworkPage/ArtworkCard + CSS) remain as fallback and were test-verified with a null image (no broken `<img>`).

## B. Fact verification — 228 verified / 4 unverified / 2 needs-review

Baseline was 186/34/14. Verified 2026-12-14 against Louvre-catalogue-derived sources (Commons file pages citing Louvre inventory/room, Louvre room listings): sardanapalus artist/date/Room 700/episode/video; anne artist/date c.1503–1519/oil on poplar/168×130/Room 710 (value updated)/video; winged artist unknown/c.190 BCE/Parian marble/found Samothrace 1863/Room 703 Daru (value updated); hermaphroditus date (2nd c. CE figure, 1620 mattress) + Sully Room 348; young-martyr Room 701 (value completed); card-sharp Sully Room 912; sphinx date-disputed statement (Amenemhat II c.1900 BCE attribution vs 4th-Dynasty proposal).

Remaining flagged (visibly labeled on pages):
- `murat` Location EN "Louvre, Paris (room to be confirmed)" / ZH "卢浮宫，巴黎（展厅待确认）" — unverified; room not confirmed from authoritative source.
- `winged` Size EN "244 cm high" / ZH "高 244 厘米" — unverified; sources conflict by definition (244 cm figure / 275 cm with wings / 328 cm / 557 cm monument). Needs Min/Louvre-definition decision before promoting.
- `card-sharp` Date EN "c. 1636–1638 (date ranges vary by source)" / ZH "约1636–1638年（不同来源的年代范围不一）" — needs-review; other sources give 1636–1640.

EN/ZH equivalence: fact counts and verification statuses match pairwise for all 23; numeric tokens match (apparent diffs were "Level 1" vs "1层" tokenization only). No value mismatches found; no translation fixes needed.

## C. Editorial review
All 23 bilingual texts remain drafts for Min's revision. Do not publish as final until approved.

## D. Video/catalogue integrity
23 identities/slugs and 46 video IDs preserved; all 46 IDs present in built output (QA 2026-12-14).

## E. Technical/release checks remaining
- `astro check` toolchain crash unresolved (see QA_REPORT) — not a code error; build passes.
- Real-browser QA at 320/390/tablet/desktop NOT run (no headless browser available) — required before launch.
- Deployment per `docs/DEPLOYMENT_PLAN.md`, only on Min's explicit approval.
