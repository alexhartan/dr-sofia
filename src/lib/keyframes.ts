export type Frame = [time: number, transform: string];

export const steps = (count: number) => Array.from({ length: count + 1 }, (_, i) => i / count);

export const round = (value: number) => Number(value.toFixed(2));

/** Writes one @keyframes rule and leaves out frames that repeat both neighbors. */
export function keyframes(name: string, frames: Frame[]) {
  const kept = frames.filter(
    ([, value], i) =>
      !i || i === frames.length - 1 || value !== frames[i - 1][1] || value !== frames[i + 1][1],
  );
  return `@keyframes ${name}{${kept.map(([time, value]) => `${round(time * 100)}%{transform:${value}}`).join("")}}`;
}
