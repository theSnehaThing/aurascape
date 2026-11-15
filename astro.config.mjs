// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://events.auranscape.co.uk',
  integrations: [
    sitemap({
      // /feedback is a confidential client form — shared only by direct link, never indexed
      filter: (page) => !new URL(page).pathname.startsWith('/feedback'),
    }),
  ],
});
