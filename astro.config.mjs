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
      name: 'Prata',
      cssVariable: '--font-prata',
      fallbacks: ['Georgia', 'serif'],
      options: {
        variants: [{ weight: '400', style: 'normal', src: ['./src/assets/fonts/prata-latin-400-normal.woff2'] }],
      },
    },
    {
      provider: fontProviders.local(),
      name: 'Instrument Sans',
      cssVariable: '--font-instrument',
      fallbacks: ['Arial', 'sans-serif'],
      options: {
        variants: [
          { weight: '400 700', style: 'normal', src: ['./src/assets/fonts/instrument-sans-latin-wght-normal.woff2'] },
          { weight: '400 700', style: 'italic', src: ['./src/assets/fonts/instrument-sans-latin-wght-italic.woff2'] },
        ],
      },
    },
  ],
});
