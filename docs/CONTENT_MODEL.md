# Content model

The site uses one canonical artwork identity with language-specific content attached to it.

- `id`: stable internal identity; do not change after publication.
- `slug`: canonical URL segment shared by EN and ZH.
- `title`, `artist`, `date`, `hook`, `alt`: bilingual display fields.
- `image`: local path to the selected hero/card asset.
- `imageCredit`: rights and attribution state; publication is blocked until verified.
- `videos.en` / `videos.zh`: language-specific URL and duration.
- `content.en` / `content.zh`: facts, intro, 3–5 observations, optional story/context, sources and credits.
- `related`: stable IDs of related artworks.

Collections are represented separately in future iterations and should reference artwork IDs, not duplicate artwork records. A work can belong to more than one collection.

The current JSON file is an initial migration dataset, not a complete or rights-cleared catalogue.
