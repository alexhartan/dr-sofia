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
      name: 'Bebas Neue',
      cssVariable: '--font-bebas',
      fallbacks: ['Impact', 'sans-serif'],
      options: { variants: [{ weight: '400', style: 'normal', src: ['./src/assets/fonts/bebas-neue-latin-400-normal.woff2'] }] },
    },
    {
      provider: fontProviders.local(),
      name: 'Schibsted Grotesk',
      cssVariable: '--font-schibsted',
      fallbacks: ['Arial', 'sans-serif'],
      options: { variants: [{ weight: '400 900', style: 'normal', src: ['./src/assets/fonts/schibsted-grotesk-latin-wght-normal.woff2'] }] },
    },
    {
      provider: fontProviders.local(),
      name: 'Newsreader',
      cssVariable: '--font-newsreader',
      fallbacks: ['Georgia', 'serif'],
      options: { variants: [{ weight: '200 800', style: 'normal', src: ['./src/assets/fonts/newsreader-latin-wght-normal.woff2'] }] },
    },
  ],
});
