import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  // Ganti dengan domain final begitu diputuskan; dipakai untuk sitemap dan gambar pratinjau WhatsApp.
  site: 'https://myfathoni.my.id',
  integrations: [sitemap({ filter: (page) => !page.includes('/terima-kasih/') })],
});
