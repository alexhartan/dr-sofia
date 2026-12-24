"""Turns tools/depth.png into the engraved-line artwork. Run: python3 tools/relief.py"""
import numpy as np
from PIL import Image, ImageFilter
SRC = Image.open('tools/depth.png').convert('L')
RAW = np.asarray(SRC.filter(ImageFilter.GaussianBlur(3)), float) / 255
MASK = Image.fromarray(((RAW > .3) * 255).astype('uint8'))
SOFT = lambda im: np.asarray(im.filter(ImageFilter.GaussianBlur(38)), float) / 255
LOW = SOFT(Image.fromarray((RAW * (RAW > .3) * 255).astype('uint8'))) / np.maximum(SOFT(MASK), .05)
D = np.where(RAW > .3, .8 + (RAW - LOW) * 2.1 + (LOW - .8) * .55, RAW)
def build(out, vb, figs, step, ink, paper, width, delay):
    x0, y0, w, h = vb
    xs = np.arange(x0 - 20, x0 + w + 21, 6.0)
    body = []
    ys = np.arange(y0 + step, y0 + h + step * 6, step)
    for i, y in enumerate(ys):
        z = np.zeros_like(xs)
        for cx, top, size, flip in figs:
            u = (xs - cx) / size + .5
            u = 1 - u if flip else u
            v = (y - top) / size
            if 0 <= v < 1:
                r = min(int(v * 1024), 1023)
                d = np.interp(u, np.linspace(0, 1, 1024), D[r], left=0, right=0)
                on = np.clip((d - .25) / .35, 0, 1)
                z = np.maximum(z, size * (.018 * on + .15 * np.clip(d - .55, 0, 1)))
        z = np.convolve(np.pad(z, 1, 'edge'), [.25, .5, .25], 'valid')
        p = np.c_[xs, y - z]
        keep = [0]
        for k in range(1, len(p) - 1):
            a, b = p[keep[-1]], p[k + 1]
            seg = p[keep[-1]:k + 2]
            t = (seg[:, 0] - a[0]) / (b[0] - a[0])
            if np.abs(a[1] + t * (b[1] - a[1]) - seg[:, 1]).max() > .22: keep.append(k)
        q = p[keep + [len(p) - 1]]
        d, prev = f'M{q[0][0]:.0f} {q[0][1]:.1f}l', np.round(q[0], 1)
        for pt in q[1:]:
            pt = np.round(pt, 1); r = pt - prev; prev = pt
            d += f'{r[0]:g} {r[1]:.1f} '
        body.append(f'<path style="transform-origin:0 {y:.0f}px;animation-delay:{delay + i * 14}ms" d="{d.strip()}"/>')
    css = f'path{{fill:{paper};stroke:{ink};stroke-width:{width};stroke-linejoin:round;vector-effect:non-scaling-stroke;animation:r 1.4s cubic-bezier(.2,.7,.1,1) backwards}}@keyframes r{{from{{transform:scaleY(0)}}}}@media(prefers-reduced-motion:reduce){{path{{animation:none}}}}'
    css = css.replace('transform:scaleY(0)', 'transform:scaleY(.001)')
    open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}" preserveAspectRatio="xMidYMid slice"><style>{css}</style><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{paper}"/>{"".join(body)}</svg>')
INK, PAPER = '#f4b9bd', '#470b18'
build('src/assets/art/hero.svg', (0, 0, 1600, 1000), [(1130, 70, 1240, False)], 10, INK, PAPER, 1.5, 150)
build('src/assets/art/hero-portrait.svg', (0, 0, 600, 1000), [(300, 24, 760, False)], 8.5, INK, PAPER, 1.4, 150)
build('src/assets/art/dialogue.svg', (0, 0, 1600, 760), [(400, 50, 900, True), (1200, 50, 900, False)], 10, PAPER, INK, 1.5, 0)
