import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  // Domain situs; dipakai untuk sitemap, canonical, dan gambar pratinjau WhatsApp.
  site: 'https://myfathoni.my.id',
  integrations: [sitemap({ filter: (page) => !page.includes('/terima-kasih/') })],
});
