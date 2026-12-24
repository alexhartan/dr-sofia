"""Hero artwork. Run: python3 tools/labyrinth.py

A classical seven-circuit labyrinth, sunk below a field of straight lines.
The red thread follows the first circuits, then leaves the path and cuts through the walls to the center.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

GROUND, LINE, THREAD = '#04383a', '#a5d3cd', '#d92d44'
CIRCUITS, CORE = 7, .16
S = (1 - CORE) / CIRCUITS
AXIS = np.pi / 2
ORDER = [3, 2, 1, 4, 7, 6, 5]
NEAR, FAR = .55, 1.6
START = {3: NEAR, 2: FAR, 1: FAR, 4: NEAR, 7: NEAR, 6: FAR, 5: FAR}
END = {3: FAR, 2: FAR, 1: NEAR, 4: NEAR, 7: FAR, 6: FAR, 5: NEAR}
EXT, M = 1.5, 1800
ENTRY = 1.12


def radius(k):
    return CORE + S * (CIRCUITS - k + .5)


def arc(r, a, b):
    t = np.linspace(a, b, max(8, int(abs(b - a) * 90)))
    return np.c_[r * np.cos(t), r * np.sin(t)]


def corridor():
    out, d = [np.array([[-4, ENTRY], [-NEAR * S - .06, ENTRY], [-NEAR * S - .018, ENTRY - .018], [-NEAR * S, ENTRY - .06]])], 1
    for k in ORDER:
        r = radius(k)
        g0, g1 = np.arcsin(START[k] * S / r), np.arcsin(min(.98, END[k] * S / r))
        out.append(arc(r, AXIS + g0, AXIS + 2 * np.pi - g1) if d > 0 else arc(r, AXIS + 2 * np.pi - g0, AXIS + g1))
        d = -d
    return out + [np.array([[NEAR * S * .6, CORE], [0, 0]])]


def thread(leave):
    path, r = corridor(), radius(1)
    a = np.radians(leave)
    along = np.vstack(path[:3] + [arc(r, AXIS + np.arcsin(START[1] * S / r), a)])
    cut = np.linspace(1, 0, 60)[:, None] * np.array([[r * np.cos(a), r * np.sin(a)]])
    return along, cut


def walls(cut):
    im = Image.new('L', (M, M), 0)
    dr = ImageDraw.Draw(im)
    to = lambda p: [((x / EXT + 1) * M / 2, (y / EXT + 1) * M / 2) for x, y in p]
    disc = lambda c, r, v: dr.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=v)
    def carve(p, w):
        dr.line(to(p), fill=0, width=w)
        for c in to(p):
            disc(c, w / 2, 0)
    px = M / EXT / 2
    disc((M / 2, M / 2), (1 + S * .12) * px, 255)
    carve(np.vstack(corridor()), int(S * .56 * px))
    disc((M / 2, M / 2), (CORE - S * .1) * px, 0)
    carve(cut, int(S * .5 * px))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(px * S * .055)), float) / 255


def simplify(p, tol):
    if len(p) < 3:
        return p
    a, b = p[0], p[-1]
    t = (p[:, 0] - a[0]) / ((b[0] - a[0]) or 1)
    e = np.abs(a[1] + t * (b[1] - a[1]) - p[:, 1])
    i = int(e.argmax())
    return np.vstack([simplify(p[:i + 1], tol)[:-1], simplify(p[i:], tol)]) if e[i] > tol else np.array([a, b])


def d(p):
    p = np.round(p, 1)
    n = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.').replace('-0.', '-.') if abs(v) >= 1 or v == 0 else f'{v:.1f}'.replace('0.', '.')
    out = f'M{p[0][0]:g} {p[0][1]:g}l'
    return out + ' '.join(f'{n(x)} {n(y)}' for x, y in np.diff(p, axis=0))


def resample(p, step):
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    t = np.linspace(0, s[-1], int(s[-1] / step))
    return np.c_[np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])]


def build(out, w, h, cx, cy, r, tilt, wall, depth, gap, leave, stroke, thick):
    along, cut = thread(leave)
    relief = walls(cut)

    def z(x, y):
        X, Y = (x - cx) / r, (y - cy) / (r * tilt)
        u = np.clip((X / EXT + 1) * M / 2, 0, M - 1).astype(int)
        v = np.clip((Y / EXT + 1) * M / 2, 0, M - 1).astype(int)
        inside = (np.abs(X) < EXT) & (np.abs(Y) < EXT)
        t = np.clip(1.04 - np.hypot(X, Y), 0, 1)
        return np.where(inside, relief[v, u] * wall, 0) - depth * (1 - (1 - t) ** 1.4)

    xs = np.arange(-10, w + 11, 2.0)
    ys = np.arange(gap / 2, h + depth + gap, gap)
    front, rows, fronts = np.full_like(xs, 1e9), [], []
    for y in ys[::-1]:
        p = y - z(xs, np.full_like(xs, y))
        rows.append((y, p, p < front - .01))
        fronts.append(front.copy())
        front = np.minimum(front, p)
    rows, fronts = rows[::-1], np.array(fronts[::-1])

    lines = []
    for y, p, seen in rows:
        edges = np.flatnonzero(np.diff(np.r_[0, seen.astype(int), 0]))
        parts = [np.c_[xs[a:b], p[a:b]] for a, b in edges.reshape(-1, 2) if b - a > 1]
        if parts:
            delay = 250 + abs(y - cy) * 1.1
            lines.append(f'<path style="transform-origin:0 {y:g}px;animation-delay:{delay:.0f}ms" d="{"".join(d(simplify(q, .3)) for q in parts)}"/>')

    q = resample(np.vstack([along, cut]), .01)
    q = q[cx + q[:, 0] * r > -10]
    x, y = cx + q[:, 0] * r, cy + q[:, 1] * r * tilt
    sy = y - z(x, y) - 1.5
    row = np.clip(np.searchsorted(ys, y + gap * .6), 0, len(ys) - 1)
    col = np.clip(((x - xs[0]) / 2).astype(int), 0, len(xs) - 1)
    seen = (sy < fronts[row, col] + 2)
    seen = np.convolve(np.pad(seen, 2, 'edge'), np.ones(5), 'valid') >= 3
    pieces, under, size = [], [], 5
    pace = lambda i: 900 + i * 1.3
    for i in range(0, len(q) - 1, size):
        k = np.arange(i, min(i + size + 1, len(q)))
        if len(k) < 2 or x[k].max() < 0:
            continue
        (pieces if seen[k].mean() > .5 else under).append(f'<path style="animation-delay:{pace(i):.0f}ms" d="{d(np.c_[x[k], sy[k]])}"/>')
    css = (f'path{{fill:none;stroke-linecap:round;stroke-linejoin:round}}'
           f'.l path{{stroke:{LINE};stroke-width:{stroke};vector-effect:non-scaling-stroke;animation:r .8s cubic-bezier(.2,.7,.1,1) backwards}}'
           f'.t path{{stroke:{THREAD};stroke-width:{thick}}}.t *{{animation:o .15s backwards}}circle{{fill:{THREAD}}}.u{{opacity:.45}}'
           '@keyframes r{from{transform:scaleY(.001)}}@keyframes o{from{opacity:0}}'
           'svg:target *{animation:none!important}')
    dot = f'<circle style="animation-delay:{pace(len(q)):.0f}ms" cx="{x[-1]:.0f}" cy="{sy[-1]:.0f}" r="{thick * 1.9:g}"/>'
    open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" id="still" preserveAspectRatio="xMidYMid slice"><style>{css}</style>'
                         f'<path style="fill:{GROUND}" d="M0 0h{w}v{h}H0z"/><g class="l">{"".join(lines)}</g><g class="t u">{"".join(under)}</g><g class="t">{"".join(pieces)}{dot}</g></svg>')


build('src/assets/art/hero.svg', 1600, 1000, 1160, 405, 440, .8, 21, 150, 8, 236, 1.3, 5)
build('src/assets/art/hero-portrait.svg', 600, 540, 300, 232, 270, .82, 13, 85, 6, 236, 1.1, 4)
