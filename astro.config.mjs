import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
// Production build (V6.0.1, Min approved 2026-12-14): indexable; canonical/sitemap on https://learntoseemore.com.
// Legacy redirects generate static meta-refresh stubs (dist/louvre/index.html,
// dist/louvre.html/index.html). The /louvre.html stub only resolves if the host
// maps that path to the directory index; production should ALSO handle
// /louvre and /louvre.html at the Worker level with a real 301
// (see docs/DEPLOYMENT_PLAN.md).
export default defineConfig({
  site: 'https://learntoseemore.com',
  integrations: [sitemap()],
  trailingSlash: 'always',
  redirects: { '/louvre': '/louvre-masterpieces/', '/louvre.html': '/louvre-masterpieces/' }
});
