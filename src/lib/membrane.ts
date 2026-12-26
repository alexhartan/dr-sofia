import { round } from "./keyframes";

/** One unbroken line, pulled sideways by `pull` and wrapped around a ball. `radius` is the distance from the center of the ball. `wrap` is how far around the ball the line goes, in degrees. */
export function strain(pull: number, radius: number, reach: number, length: number, wrap = 65) {
  const nose = (wrap * Math.PI) / 180;
  const x = round(pull - radius + radius * Math.cos(nose));
  const y = round(radius * Math.sin(nose));
  const slack = x * 0.55;
  const handle = `${round(x - slack * Math.sin(nose))} ${round(y + slack * Math.cos(nose))}`;
  const [hx, hy] = handle.split(" ");
  return `M0 ${-length}V${-reach}C0 ${-reach * 0.4} ${hx} ${-hy} ${x} ${-y}A${radius} ${radius} 0 0 1 ${x} ${y}C${hx} ${hy} 0 ${reach * 0.4} 0 ${reach}V${length}`;
}
