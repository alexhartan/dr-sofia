import { keyframes, round, steps, type Frame } from "./keyframes";

interface Options {
  id: string;
  count: number;
  tallest: number;
  growth: number;
  thickness: number;
  gap: number;
}

const RIGHT_ANGLE = Math.PI / 2;
const PAUSE = 0.12;

/** A row of growing dominoes. Each angle is solved from the contact with the next domino, so none overlap. */
export function dominoes({ id, count, tallest, growth, thickness, gap }: Options) {
  let edge = 0;
  const row = Array.from({ length: count }, (_, i) => {
    const height = tallest / growth ** (count - 1 - i);
    const width = height * thickness;
    const pivot = edge + width;
    edge = pivot + height * gap;
    return { height, width, pivot };
  });

  const follow = (i: number, next: number) => {
    const { height } = row[i];
    const { width } = row[i + 1];
    const hits = (angle: number) => {
      const x = height * Math.sin(angle) - height * gap - width;
      return x * Math.cos(next) - height * Math.cos(angle) * Math.sin(next) + width > 0;
    };
    let [low, high] = [0, RIGHT_ANGLE];
    for (let n = 0; n < 30; n++) {
      const middle = (low + high) / 2;
      if (hits(middle)) high = middle;
      else low = middle;
    }
    return low;
  };

  const pose = (beat: number, progress: number) => {
    const angles = row.map(() => 0);
    angles[beat] = progress * (beat === count - 1 ? RIGHT_ANGLE : Math.asin(gap));
    for (let i = beat - 1; i >= 0; i--) angles[i] = follow(i, angles[i + 1]);
    return angles.map((angle) => round((angle * 180) / Math.PI));
  };

  const timeline = row.flatMap((_, beat) =>
    steps(beat === count - 1 ? 14 : 7).map((t) => ({
      time: (beat + PAUSE + t * (1 - PAUSE)) / count,
      angles: pose(beat, t * t),
    })),
  );
  const still = pose(count - 2, 0.6);

  return {
    css: row
      .map((_, i) =>
        keyframes(`${id}-${i}`, [
          [0, "rotate(0deg)"],
          ...timeline.map(({ time, angles }): Frame => [time, `rotate(${angles[i]}deg)`]),
        ]),
      )
      .join(""),
    width: Math.ceil(row[count - 1].pivot),
    row: row.map(({ height, width, pivot }, i) => ({
      name: `${id}-${i}`,
      height: round(height),
      width: round(width),
      pivot: round(pivot),
      still: still[i],
    })),
  };
}
