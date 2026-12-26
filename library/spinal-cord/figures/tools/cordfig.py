#!/usr/bin/env python3
"""Spinal cord figure kit: schematic cross-sections, a straightened sagittal vertebral column and pathway "ladders",
drawn with the shared hand-drawn Fig class from daily/engine/figlib so library and daily figures look the same.

Cross-section coordinates are unit coordinates: x to the figure's right, y down, posterior (dorsal) at the top,
radius 1 = half the cord's width. Section.P(x, y) gives figure pixels."""
import math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'daily'))
from engine.figlib.fig import Fig, set_out, esc, RED, BLUE, INK, GREEN, PURP, GOLD, GREY, TEAL, ZH, BONE, BONE_E  # noqa: E402,F401

NERVE = '#c69014'   # AN-11: nervous tissue gold
GRAY_F, GRAY_E = '#e7d9b0', '#8a6a10'      # grey matter
WHITE_F, WHITE_E = '#fbf3da', '#8a6a10'    # white matter
ASC, DESC = BLUE, RED                      # ascending (sensory) and descending (motor) tracts
POINT = '#c0392b'
TEXTS = {}  # figure number → [(en, zh)] every label drawn (written to figure-labels.json)
RY = 0.86   # the cord is a little flattened front to back


def rec(f, en, zh): TEXTS.setdefault(f.n, []).append((en, zh))


def text_width(en, zh, size=15):
    wide = sum(1 for ch in en if ch.isupper() or ch in 'mwMW')
    return max(len(en) * size * 0.53 + wide * size * 0.12, len(zh) * (size - 2) * 1.0)


def label(f, x, y, en, zh, col=INK, anchor='start', size=15, to=None, weight='600'):
    """Bilingual label; optional leader line to the point `to`."""
    rec(f, en, zh)
    if to:
        w = text_width(en, zh, size)
        left = x - w if anchor == 'end' else (x - w / 2 if anchor == 'middle' else x)
        if to[0] < left: lx = left - 6
        elif to[0] > left + w: lx = left + w + 6
        else: lx = to[0]
        ly = y - 5 if lx != to[0] else (y + size + 10 if to[1] > y else y - size - 2)
        f.leader(lx, ly, to[0], to[1], col)
        f.circle(to[0], to[1], 3.2, col, '#fff', 1)
    f.bi(x, y, en, zh, size, col, anchor, weight)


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


def para(f, x, y, en, zh, w=420, size=13, col=INK):
    """Wrapped bilingual paragraph (English lines, then Chinese lines); returns the y after it."""
    rec(f, en, zh)
    for ln in wrap(en, int(w / (size * 0.55))): f.text(x, y, ln, size, col, 'start', '600'); y += size + 6
    for ln in wrap(zh, int(w / size)): f.text(x, y, ln, size - 1, ZH, 'start', '400', 'zh-CN'); y += size + 6
    return y + 4


def step_cards(f, x, y, steps, w=420, col=GOLD, size=13):
    """Numbered step cards for a pathway (CH-01 02): steps = [(en, zh)]; returns the y after the last card."""
    yy = y
    for n, (en, zh) in enumerate(steps, 1):
        rec(f, en, zh)
        lines_en, lines_zh = wrap(en, int((w - 40) / (size * 0.55))), wrap(zh, int((w - 40) / size))
        h = 18 + (len(lines_en) + len(lines_zh)) * (size + 6)
        f.box(x, yy, w, h, col, '#fffdf7')
        f.step(x + 4, yy + 4, n, col)
        ty = yy + 24
        for ln in lines_en: f.text(x + 26, ty, ln, size, INK, 'start', '600'); ty += size + 6
        for ln in lines_zh: f.text(x + 26, ty, ln, size - 1, ZH, 'start', '400', 'zh-CN'); ty += size + 6
        yy += h + 10
    return yy


def smooth(pts, closed=True):
    """Catmull-Rom spline through pts as an SVG path."""
    n = len(pts)
    def P(i): return pts[i % n] if closed else pts[max(0, min(n - 1, i))]
    d = 'M%.1f,%.1f' % pts[0]
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += ' C%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (*c1, *c2, *p2)
    return d + ('Z' if closed else '')


def line(f, pts, col, w=3, dash=None, op=None, curve=True):
    d = smooth(pts, closed=False) if curve and len(pts) > 2 else 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
          + (f' stroke-dasharray="{dash}"' if dash else '') + (f' opacity="{op}"' if op is not None else '') + '/>')


def synapse(f, x, y, col, r=6):
    f.circle(x, y, r, col, '#fff', 2)


def point(f, x, y, code, r=7, dx=0, dy=-12, anchor='middle'):
    """Acupoint: red dot with its code (AN-11, AN-21)."""
    f.circle(x, y, r, POINT, '#fff', 2)
    f.text(x + dx, y + dy, code, 14, '#a3271a', anchor, '700')


# One half of the grey-matter butterfly (right side), from the commissure up the posterior horn and round the anterior horn.
HALF = [(0.0, -0.10), (0.10, -0.16), (0.19, -0.40), (0.27, -0.62), (0.33, -0.70), (0.39, -0.62), (0.34, -0.38), (0.31, -0.18),
        (0.42, -0.06), (0.39, 0.06), (0.47, 0.24), (0.52, 0.44), (0.44, 0.60), (0.28, 0.63), (0.16, 0.48), (0.10, 0.24), (0.0, 0.12)]
HALF_NO_LATERAL = [p for p in HALF if p not in ((0.42, -0.06),)]


class Section:
    """A transverse section of the spinal cord centred at (cx, cy) with half-width R pixels."""
    def __init__(s, f, cx, cy, R, lateral_horn=True):
        s.f, s.cx, s.cy, s.R, s.lh = f, cx, cy, R, lateral_horn

    def P(s, x, y): return (s.cx + x * s.R, s.cy + y * s.R)

    def outline_d(s):
        pts = [s.P(math.cos(a) * 1.0, math.sin(a) * RY) for a in [i * math.pi / 18 for i in range(36)]]
        return smooth(pts)

    def grey_d(s):
        half = HALF if s.lh else HALF_NO_LATERAL
        pts = [s.P(x, y) for x, y in half] + [s.P(-x, y) for x, y in reversed(half[1:-1])]
        return smooth(pts)

    def draw(s, white=WHITE_F, grey=GRAY_F, w=1.8, canal=True, fissure=True):
        f = s.f
        f.path(s.outline_d(), WHITE_E, w, white)
        if fissure:
            f.path('M%.1f,%.1f L%.1f,%.1f' % (*s.P(0, RY), *s.P(0, 0.30)), WHITE_E, max(w, 2.2), rough=False)       # anterior median fissure
            f.path('M%.1f,%.1f L%.1f,%.1f' % (*s.P(0, -RY), *s.P(0, -0.14)), WHITE_E, 1.0, dash='3 4', rough=False)  # posterior median septum
        f.path(s.grey_d(), GRAY_E, w, grey)
        if canal: f.circle(*s.P(0, 0.01), max(s.R * 0.035, 2.2), '#fff', GRAY_E, 1.2)

    def blob(s, x, y, rx, ry, col, op=0.55, rot=0):
        cx, cy = s.P(x, y)
        s.f.raw(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx * s.R:.1f}" ry="{ry * s.R:.1f}" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="1.4"'
                + (f' transform="rotate({rot} {cx:.1f} {cy:.1f})"' if rot else '') + '/>')

    def poly(s, pts, col, op=0.55):
        d = smooth([s.P(x, y) for x, y in pts])
        s.f.raw(f'<path d="{d}" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="1.4"/>')


def tint(hexcol, k=0.62):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c + (255 - c) * k) for c in (r, g, b))


# Straightened sagittal vertebral column (anterior on the left, posterior on the right).
REGIONS = [('C', 7, 27), ('T', 12, 31), ('L', 5, 42)]
REGION_COL = {'C': BLUE, 'T': GREEN, 'L': '#c96f3b', 'S': PURP}


class Column:
    """Vertebrae C1–L5, sacrum and coccyx as a straight stack. x = front of the bodies; y0 = top of C1."""
    def __init__(s, f, x, y0, k=1.0, body=58, canal=46, spine=70):
        s.f, s.x, s.k, s.body, s.canal, s.spine = f, x, k, body * k, canal * k, spine * k
        s.top, s.bot = {}, {}
        y = y0
        for reg, n, h in REGIONS:
            for i in range(1, n + 1):
                s.top[f'{reg}{i}'], s.bot[f'{reg}{i}'] = y, y + h * k; y += h * k
        s.sac_h = 30 * k
        for i in range(1, 6): s.top[f'S{i}'], s.bot[f'S{i}'] = y, y + s.sac_h; y += s.sac_h
        s.top['Co'], s.bot['Co'] = y, y + 34 * k
        s.cx0 = x + s.body + 6 * k            # anterior wall of the canal
        s.cx1 = s.cx0 + s.canal               # posterior wall of the canal
        s.mid = (s.cx0 + s.cx1) / 2

    def mid_y(s, lvl): return (s.top[lvl] + s.bot[lvl]) / 2

    def below(s, lvl): return s.bot[lvl] + 1  # the interspinous gap below a spinous process

    def draw(s, labels=True, every=False):
        f = s.f
        for lvl in s.top:
            t, b = s.top[lvl], s.bot[lvl]; g = 3 * s.k
            sacral = lvl.startswith('S') or lvl == 'Co'
            if lvl == 'Co':
                f.path(f'M{s.x + 22 * s.k:.1f},{t:.1f} L{s.cx0:.1f},{t:.1f} L{s.cx0 - 14 * s.k:.1f},{b:.1f} L{s.x + 34 * s.k:.1f},{b:.1f}Z', BONE_E, 1.4, BONE)
                continue
            shrink = (int(lvl[1]) - 1) * 4 * s.k if lvl.startswith('S') else 0
            f.path(f'M{s.x + shrink:.1f},{t + (0 if sacral else g):.1f} L{s.cx0:.1f},{t + (0 if sacral else g):.1f} L{s.cx0:.1f},{b - (0 if sacral else g):.1f} L{s.x + shrink + (4 * s.k if sacral else 0):.1f},{b - (0 if sacral else g):.1f}Z', BONE_E, 1.4, BONE)
            # lamina and spinous process behind the canal
            if lvl in ('S5',): continue   # sacral hiatus: no bony roof
            sp = s.spine * (0.55 if lvl in ('C1',) else 0.8 if lvl[0] == 'C' and lvl != 'C7' else 1.0 if lvl[0] in 'CT' else 0.9 if lvl[0] == 'L' else 0.45)
            slope = (0.55 if lvl[0] == 'T' else 0.15) * (b - t)
            if sacral:
                f.path(f'M{s.cx1:.1f},{t:.1f} L{s.cx1 + sp:.1f},{t + 4:.1f} L{s.cx1 + sp:.1f},{b:.1f} L{s.cx1:.1f},{b:.1f}Z', BONE_E, 1.4, BONE)
            else:
                f.path(f'M{s.cx1:.1f},{t + g:.1f} L{s.cx1 + sp:.1f},{t + g + slope:.1f} L{s.cx1 + sp:.1f},{b - g + slope * 0.7:.1f} L{s.cx1:.1f},{b - g - 2:.1f}Z', BONE_E, 1.4, BONE)
            if labels and (every or lvl in ('C1', 'C7', 'T1', 'T6', 'T12', 'L1', 'L2', 'L3', 'L4', 'L5', 'S1', 'S2', 'S5')):
                f.text(s.x + shrink + (s.body - shrink) / 2, (t + b) / 2 + 4.5, lvl, 12 if s.k >= 0.95 else 11, '#6a5f48', 'middle', '700')

    def cord(s, end='L1', taper=30, col=NERVE, fill='#f1d98c', width=0.5):
        """Spinal cord from above C1 to the lower edge of `end`, with the two enlargements; returns its outline points."""
        f = s.f
        y_top, y_end = s.top['C1'] - 26 * s.k, s.bot[end]
        hw = s.canal * width / 2
        def half(y):
            w = hw
            for a, b, extra in ((s.top['C3'], s.bot['T1'], 0.32), (s.top['T10'], s.bot['T12'], 0.30)):
                if a <= y <= b: w += hw * extra * math.sin(math.pi * (y - a) / (b - a))
            if y > y_end - taper * s.k: w *= max(0.0, (y_end - y) / (taper * s.k)) ** 0.8
            return max(w, 0.8)
        ys = [y_top + i * (y_end - y_top) / 60 for i in range(61)]
        pts = [(s.mid - half(y), y) for y in ys] + [(s.mid + half(y), y) for y in reversed(ys)]
        f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % p for p in pts) + f'Z" fill="{fill}" stroke="{col}" stroke-width="1.6"/>')
        s.half, s.y_end = half, y_end
        return y_top, y_end

    def dura(s, end='S2'):
        f = s.f; y_top, y_end = s.top['C1'] - 26 * s.k, s.bot[end]; i = 5 * s.k
        f.raw(f'<path d="M{s.cx0 + i:.1f},{y_top:.1f} L{s.cx0 + i:.1f},{y_end - 16 * s.k:.1f} Q{s.mid:.1f},{y_end + 10 * s.k:.1f} {s.cx1 - i:.1f},{y_end - 16 * s.k:.1f} L{s.cx1 - i:.1f},{y_top:.1f}" '
              f'fill="#dfeaf2" fill-opacity=".75" stroke="{TEAL}" stroke-width="1.6"/>')

    def cauda(s, top='L2', end='S2', n=5, col=NERVE):
        y0, y1 = s.y_end - 8 * s.k, s.bot[end] - 22 * s.k
        for i in range(n):
            x = s.mid + (i - (n - 1) / 2) * 5.5 * s.k
            s.f.raw(f'<path d="M{s.mid + (i - (n - 1) / 2) * 1.5:.1f},{y0:.1f} Q{x:.1f},{(y0 + y1) / 2:.1f} {x:.1f},{y1 - abs(i - (n - 1) / 2) * 16 * s.k:.1f}" fill="none" stroke="{col}" stroke-width="1.5"/>')
