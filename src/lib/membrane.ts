import { round } from "./keyframes";

const NOSE = (65 * Math.PI) / 180;

/** One unbroken line, pulled sideways by `pull` and wrapped around a ball. `radius` is the distance from the center of the ball. */
export function strain(pull: number, radius: number, reach: number, length: number) {
  const x = round(pull - radius + radius * Math.cos(NOSE));
  const y = round(radius * Math.sin(NOSE));
  const slack = x * 0.55;
  const handle = `${round(x - slack * Math.sin(NOSE))} ${round(y + slack * Math.cos(NOSE))}`;
  const [hx, hy] = handle.split(" ");
  return `M0 ${-length}V${-reach}C0 ${-reach * 0.4} ${hx} ${-hy} ${x} ${-y}A${radius} ${radius} 0 0 1 ${x} ${y}C${hx} ${hy} 0 ${reach * 0.4} 0 ${reach}V${length}`;
}
