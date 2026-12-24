import { defineCollection } from "astro:content";
import { file } from "astro/loaders";
import { z } from "astro/zod";

const videos = defineCollection({
  loader: file("src/content/videos.json"),
  schema: z.object({ title: z.string(), order: z.number() }),
});

const writings = defineCollection({
  loader: file("src/content/writings.json"),
  schema: z.object({
    title: z.string(),
    source: z.string(),
    year: z.number(),
    group: z.enum(["notes", "research", "press"]),
    lang: z.enum(["en", "no"]).default("en"),
    url: z.url().optional(),
  }),
});

export const collections = { videos, writings };
