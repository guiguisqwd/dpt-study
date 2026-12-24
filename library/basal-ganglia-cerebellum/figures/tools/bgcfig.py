#!/usr/bin/env python3
"""Figure kit for the basal ganglia and cerebellum chapter. Base art comes from outlines.json (2D outlines and sections of
the Z-Anatomy brain meshes, written by project-outlines.py); drawing uses the shared hand-drawn Fig class from
daily/engine/figlib, so library and daily figures look the same. Helpers follow library/lumbar/figures/tools/lumbarfig.py.

outlines.json holds 2D points in metres, y down, one dict per view: lat (right half from the right, anterior to the right),
sup / inf (from above / below, anterior up), post (from behind), ant, and the sections midsag, coronal, axial.
A Stage places one view on the figure: stage.P(x, y) gives figure pixels, stage.at(name, u, v) a point inside a shape's box."""
import json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'daily'))
from engine.figlib.fig import Fig, set_out, esc, RED, BLUE, INK, GREEN, PURP, GOLD, GREY, TEAL, ZH, BONE, BONE_E  # noqa: E402,F401

HERE = Path(__file__).resolve().parent
OUTLINES = json.loads((HERE / 'outlines.json').read_text(encoding='utf-8'))
# AN-11: one colour per structure for the whole chapter.
C = {'caudate': '#365e91', 'putamen': '#a8423a', 'gpe': '#4f8a4a', 'gpi': '#2b6c7c', 'stn': '#7a5aa6', 'sn': '#3d3a36',
     'thalamus': '#8c6239', 'cortex': '#6f6a5f', 'ventricle': '#7fa7c9', 'red': '#b5544a', 'capsule': '#6b706a',
     'vermis': '#c96f3b', 'intermediate': '#7d8f2e', 'lateral': '#365e91', 'floc': '#9c3f6e', 'tonsil': '#6a4fa3',
     'dentate': '#365e91', 'interposed': '#7d8f2e', 'fastigial': '#c96f3b', 'stem': '#b7ab95',
     'antlobe': '#b08a2e', 'postlobe': '#5b7fa6',
     'sca': '#b94334', 'aica': '#c69014', 'pica': '#2b6c7c', 'mca': '#b94334', 'aca': '#365e91'}
NERVE = '#c69014'
EXC, INH, DA = '#2f7d4f', '#b94334', '#7a5aa6'  # excitatory, inhibitory, dopamine arrows
BRAIN, BRAIN_E = '#f3ecdf', '#a79f8f'
TEXTS = {}  # figure number → [(en, zh)] labels drawn with label(); build-figures.py writes them to figure-labels.json


def tint(hexcol, k=0.62):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c + (255 - c) * k) for c in (r, g, b))


def _area(ring):
    return abs(sum(ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1] for i in range(len(ring) - 1))) / 2


def _inside(pt, ring):
    x, y = pt; n = False
    for i in range(len(ring) - 1):
        (x1, y1), (x2, y2) = ring[i], ring[i + 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: n = not n
    return n


def outer(rings):
    """Drop rings that lie inside a larger ring (holes), so a hollow section outline is drawn as a solid organ."""
    rs = sorted(rings, key=_area, reverse=True); keep = []
    for r in rs:
        if not any(_inside(r[0], k) for k in keep): keep.append(r)
    return keep


class Stage:
    """One view placed so that model 2D point (cx, cy) sits at figure (fx, fy), at k px per metre."""
    def __init__(s, f, view, cx, cy, fx, fy, k):
        s.f, s.view, s.cx, s.cy, s.fx, s.fy, s.k = f, view, cx, cy, fx, fy, k

    def P(s, x, y): return (s.fx + (x - s.cx) * s.k, s.fy + (y - s.cy) * s.k)
    def rings(s, name, solid=True):
        r = OUTLINES[s.view].get(name, [])
        return outer(r) if solid else r

    def box(s, name):
        pts = [p for r in s.rings(name) for p in r]
        return min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts)

    def at(s, name, u=0.5, v=0.5):
        x0, x1, y0, y1 = s.box(name); return s.P(x0 + (x1 - x0) * u, y0 + (y1 - y0) * v)

    def d(s, rings): return ' '.join('M' + ' L'.join('%.1f,%.1f' % s.P(*pt) for pt in ring) + 'Z' for ring in rings)

    def shape(s, name, col, fill='none', w=1.5, op=None, dash=None, rough=True, solid=True, only=None):
        rings = s.rings(name, solid)
        if only is not None: rings = [rings[i] for i in only if i < len(rings)]
        if rings: s.f.path(s.d(rings), col, w, fill, dash=dash, rough=rough, op=op, extra='fill-rule="evenodd"')

    def organ(s, name, key, w=1.5, op=None, dash=None, k=0.62):
        s.shape(name, C[key], tint(C[key], k), w, op=op, dash=dash)


def label(f, x, y, en, zh, col=INK, anchor='start', size=14, to=None, weight='600'):
    """Bilingual label; optional leader line to the point `to`. Recorded in TEXTS for content.json diagram labels."""
    TEXTS.setdefault(f.n, []).append((en, zh))
    if to:
        w = text_width(en, zh, size)
        left = x - w if anchor == 'end' else (x - w / 2 if anchor == 'middle' else x)
        if to[0] < left: lx = left - 6
        elif to[0] > left + w: lx = left + w + 6
        else: lx = to[0]
        ly = y - 5 if lx != to[0] else (y + size + 10 if to[1] > y else y - size - 2)
        f.leader(lx, ly, to[0], to[1], col)
        f.circle(to[0], to[1], 3, col, '#fff', 1)
    f.bi(x, y, en, zh, size, col, anchor, weight)


def text_width(en, zh, size=14):
    wide = sum(1 for ch in en if ch.isupper() or ch in 'mwMW')
    return max(len(en) * size * 0.53 + wide * size * 0.12, len(zh) * (size - 2) * 1.0)


def note(f, x, y, lines_en, lines_zh, col=ZH, size=13):
    for k, (en, zh) in enumerate(zip(lines_en, lines_zh)):
        f.bi(x, y + k * (2 * size + 12), en, zh, size, col, 'start', '400')


def curve(pts, tension=0.5):
    d = 'M%.1f,%.1f' % pts[0]; n = len(pts)
    for k in range(n - 1):
        p0, p1, p2 = pts[max(k - 1, 0)], pts[k], pts[k + 1]; p3 = pts[min(k + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3)
        d += ' C%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (*c1, *c2, *p2)
    return d


def blob(pts, tension=0.5):
    n = len(pts); d = 'M%.1f,%.1f' % pts[0]
    for k in range(n):
        p0, p1, p2, p3 = pts[k - 1], pts[k], pts[(k + 1) % n], pts[(k + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3)
        d += ' C%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (*c1, *c2, *p2)
    return d + 'Z'


def ell(cx, cy, rx, ry, n=12, rot=0):
    return [(cx + rx * math.cos(2 * math.pi * k / n) * math.cos(rot) - ry * math.sin(2 * math.pi * k / n) * math.sin(rot),
             cy + rx * math.cos(2 * math.pi * k / n) * math.sin(rot) + ry * math.sin(2 * math.pi * k / n) * math.cos(rot)) for k in range(n)]


def nucleus(f, cx, cy, rx, ry, key, rot=0, op=None, dash=None):
    """Schematic nucleus the model lacks: a smooth ellipse in the structure's colour."""
    f.path(blob(ell(cx, cy, rx, ry, 12, rot)), C[key], 1.5, tint(C[key], 0.5), op=op, dash=dash)


def tract(f, pts, col=NERVE, w=4, dash=None, smooth=True, arrow=False):
    """Fiber tract drawn as a cord (AN-11: gold by default); arrow=True adds an arrowhead at the end."""
    d = curve(pts) if smooth else 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
    f.raw(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w + 2.5}" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/>')
    if arrow: f.arrow(d, col, w, dash=dash)
    else: f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def link(f, a, b, kind='exc', w=3, bend=0, dash=None):
    """Circuit connection from point a to point b: green arrow = excitatory, red bar-ended = inhibitory, purple = dopamine."""
    col = {'exc': EXC, 'inh': INH, 'da': DA}[kind]
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1
    cx, cy = mx - dy / n * bend, my + dx / n * bend
    d = 'M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f' % (*a, cx, cy, *b)
    if kind == 'inh':
        f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
        tx, ty = b[0] - cx, b[1] - cy; tn = math.hypot(tx, ty) or 1
        px, py = -ty / tn * (5 + w), tx / tn * (5 + w)
        f.raw(f'<path d="M{b[0] - px:.1f},{b[1] - py:.1f} L{b[0] + px:.1f},{b[1] + py:.1f}" stroke="{col}" stroke-width="{w + 1}" stroke-linecap="round"/>')
    else: f.arrow(d, col, w, dash=dash)


def node(f, x, y, w, h, en, zh, key, size=13):
    """Circuit node: rounded box in the structure's colour with a bilingual name; returns its centre."""
    col = C.get(key, key)
    f.box(x - w / 2, y - h / 2, w, h, col, tint(col, 0.8), sw=2)
    TEXTS.setdefault(f.n, []).append((en, zh))
    f.bi(x, y - 3, en, zh, size, col, 'middle', '700', zcol=col, gap=size + 3)
    return (x, y)


def step(f, x, y, n, col=GOLD): f.step(x, y, n, col)


def point(f, x, y, code, r=7, dx=0, dy=None, anchor='middle'):
    f.circle(x, y, r, '#c0392b', '#fff', 2)
    f.text(x + dx, y + (dy if dy is not None else -r - 5), code, 13, '#a3271a', anchor, '700')


def wrap(text, n):
    if any('一' <= ch <= '鿿' for ch in text):
        lines, cur, width = [], '', 0.0
        for tok in re.findall(r'[A-Za-z0-9.–-]+|.', text):
            w = len(tok) * (0.55 if tok.isascii() and tok.strip() else 1.0)
            if width + w > n and cur.strip(): lines.append(cur.rstrip()); cur, width = tok.lstrip(), w
            else: cur, width = cur + tok, width + w
        return lines + ([cur] if cur else [])
    lines, cur = [], ''
    for word in text.split():
        if len(cur) + len(word) + 1 > n and cur: lines.append(cur); cur = word
        else: cur = (cur + ' ' + word).strip()
    return lines + ([cur] if cur else [])


def step_cards(f, x, y, steps, w=400, col=GOLD, size=13, start=1):
    yy = y
    for n, (en, zh) in enumerate(steps, start):
        TEXTS.setdefault(f.n, [])
        lines_en, lines_zh = wrap(en, int(w / (size * 0.56))), wrap(zh, int(w / size) - 2)
        h = 16 + (len(lines_en) + len(lines_zh)) * (size + 5)
        f.box(x, yy, w, h, col, '#fffdf7')
        f.step(x + 4, yy + 4, n, col)
        ty = yy + 22
        for ln in lines_en: f.text(x + 26, ty, ln, size, INK, 'start', '600'); ty += size + 5
        for ln in lines_zh: f.text(x + 26, ty, ln, size - 1, ZH, 'start', '400', 'zh-CN'); ty += size + 5
        yy += h + 8
    return yy


def legend(f, x, y, rows, size=13, gap=40):
    """rows: [(colour, en, zh, kind)] kind = 'fill' | 'line' | 'exc' | 'inh' | 'da' | 'dash'."""
    for k, (col, en, zh, kind) in enumerate(rows):
        yy = y + k * gap
        if kind == 'fill': f.box(x, yy - 12, 26, 16, col, tint(col, 0.5), sw=1.5)
        elif kind in ('exc', 'inh', 'da'): link(f, (x, yy - 4), (x + 28, yy - 4), kind, 2.6)
        else: f.raw(f'<path d="M{x},{yy - 4} L{x + 28},{yy - 4}" stroke="{col}" stroke-width="3.5" stroke-linecap="round"' + (' stroke-dasharray="6 4"' if kind == 'dash' else '') + '/>')
        TEXTS.setdefault(f.n, []).append((en, zh))
        f.bi(x + 38, yy, en, zh, size, INK, 'start', '600')


def clip_begin(f, x, y, w, h):
    """Open a group clipped to a rectangle; close it with f.end()."""
    cid = f.id('clip%d' % len(f.p))
    f.raw(f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"/></clipPath><g clip-path="url(#{cid})">')


def shared_border(st, name, other):
    """Longest run of outline points of `name` that lie inside the shape `other` (their common border), as figure points."""
    ring = max(st.rings(name), key=_area)[:-1]; inside_of = st.rings(other)
    flags = [any(_inside(p, r) for r in inside_of) for p in ring]
    n = len(ring); best = []
    if all(flags): return [st.P(*p) for p in ring]
    start = next(i for i in range(n) if not flags[i])
    run = []
    for k in range(1, n + 1):
        i = (start + k) % n
        if flags[i]: run.append(ring[i])
        else:
            if len(run) > len(best): best = run
            run = []
    return [st.P(*p) for p in best]


def tag(f, x, y, en, zh, col, anchor='middle', size=13):
    """Small coloured bilingual tag placed next to a line (recorded as a label)."""
    TEXTS.setdefault(f.n, []).append((en, zh))
    f.bi(x, y, en, zh, size, col, anchor, '700', zcol=col, gap=size + 3)


def compass(f, x, y, en, zh): f.bi(x, y, en, zh, 12, ZH, 'start', '400', gap=15)
