const base = import.meta.env.BASE_URL.replace(/\/$/, "");

export const path = (href: string) => (href.startsWith("/") ? base + href : href);
