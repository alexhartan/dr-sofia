import { defineConfig, fontProviders } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  site: process.env.SITE_ORIGIN || 'https://rebeckaahvenniemi.com',
  base: process.env.SITE_BASE || '/',
  output: 'static',
  prefetch: { prefetchAll: true, defaultStrategy: 'hover' },
  integrations: [sitemap()],
  vite: { plugins: [tailwindcss()] },
  fonts: [
    {
      provider: fontProviders.local(),
      name: 'Outfit',
      cssVariable: '--font-outfit',
      fallbacks: ['Arial', 'sans-serif'],
      options: { variants: [{ weight: '100 900', style: 'normal', src: ['./src/assets/fonts/outfit-latin-wght-normal.woff2'] }] },
    },
    {
      provider: fontProviders.local(),
      name: 'Google Sans Flex',
      cssVariable: '--font-google-sans',
      fallbacks: ['Arial', 'sans-serif'],
      options: {
        variants: [
          { weight: '1 1000', style: 'normal', src: ['./src/assets/fonts/google-sans-flex-latin-wght-normal.woff2'] },
          { weight: '400', style: 'italic', src: ['./src/assets/fonts/google-sans-flex-latin-400-italic.woff2'] },
        ],
      },
    },
  ],
});
