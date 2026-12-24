#!/usr/bin/env python3
"""Cerebrum figure kit: draws the hemisphere, its lobes and gyri, the diencephalon and two real sections from
outlines.json (projected from the Z-Anatomy model by export-brain.py + project-outlines.py) with the shared hand-drawn
Fig class from daily/engine/figlib. Helpers follow library/tmj/figures/tools/tmjfig.py.

Model coordinates: metres, x<0 = right side, y up, z anterior. A Stage places one view on the figure;
stage.L(a, b) takes the two natural model coordinates of that view and returns figure pixels:
  lat / med: (z, y)    sup / axial: (x, z)    cor / ant: (x, y)"""
import json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'daily'))
from engine.figlib.fig import Fig, set_out, esc, RED, BLUE, INK, GREEN, PURP, GOLD, GREY, TEAL, ZH, BONE, BONE_E  # noqa: E402,F401

HERE = Path(__file__).resolve().parent
OUTLINES = json.loads((HERE / 'outlines.json').read_text(encoding='utf-8'))

# AN-11: one colour per lobe and per functional area for the whole chapter; tracts are gold like nerves.
LOBE_C = {'frontal': '#4f7fb5', 'parietal': '#4f8a4a', 'temporal': '#c98a2b', 'occipital': '#7a5aa6', 'limbic': '#b55a8a', 'insula': '#2f7f8f', 'subcentral': '#6f8f9f'}
AREA_C = {'m1': '#c2573a', '6': '#d98a4a', '8': '#c9a227', 'broca': '#3f8f5f', 's1': '#365e91', '5-7': '#5b8fd1', '39-40': '#2f7f8f', 'wernicke': '#7a5aa6', 'a1': '#a0527a',
          'v1': '#8c2f39', 'v-assoc': '#b98aa6', 'prefrontal': '#8a9a6a'}
NUC_C = {'thalamus': '#7a5aa6', 'caudate': '#3f8f5f', 'putamen': '#4f7fb5', 'pallidus': '#2f7f8f', 'hypothalamus': '#c2573a', 'ventricle': '#9fc3d8', 'callosum': '#b8a27a'}
TRACT = '#c69014'      # descending motor fibres
SENS = '#365e91'       # ascending sensory fibres
WHITE, GREYM, CSF = '#fffdf6', '#e3d9c6', '#cfe3ee'
SULCUS = '#4a443a'
SHADE = '#ece2cc'

VIEWS = {'lat': lambda a, b: (a, -b), 'med': lambda a, b: (-a, -b), 'sup': lambda a, b: (-a, -b), 'axial': lambda a, b: (-a, -b),
         'cor': lambda a, b: (a, -b), 'ant': lambda a, b: (a, -b)}
GROUP = {'lat': ['lat_d', 'lat', 'skull_lat'], 'med': ['med_d', 'med'], 'sup': ['sup_d', 'sup', 'skull_sup'], 'axial': ['axial'], 'cor': ['cor'], 'ant': ['ant']}


def shade(hexcol, k=0.7):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c * k) for c in (r, g, b))


def tint(hexcol, k=0.62):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c + (255 - c) * k) for c in (r, g, b))


class Stage:
    """One view of the model placed so that model 2D point (mx, my) sits at figure (fx, fy), at k px per metre."""
    def __init__(s, f, view, a, b, fx, fy, k):
        s.f, s.view, s.fx, s.fy, s.k = f, view, fx, fy, k
        s.mx, s.my = VIEWS[view](a, b)

    def P2(s, x, y): return (s.fx + (x - s.mx) * s.k, s.fy + (y - s.my) * s.k)
    def L(s, a, b): return s.P2(*VIEWS[s.view](a, b))

    def rings(s, name, side='r'):
        for grp in GROUP[s.view]:
            o = OUTLINES[grp]
            for key in (name, f'{name}.{side}'):
                if key in o: return o[key]
            hits = [k for k in o if k.startswith(name) and (k.endswith('.' + side) or not k.endswith(('.l', '.r')))]
            if hits: return o[hits[0]]
        return None

    def d(s, rings): return ' '.join('M' + ' L'.join('%.1f,%.1f' % s.P2(*pt) for pt in ring) + 'Z' for ring in rings)

    def shape(s, name, col, fill, w=1.4, op=None, dash=None, rough=False, side='r', outer=False):
        rings = s.rings(name, side)
        if rings:
            if outer: rings = [max(rings, key=area_of)]
            s.f.path(s.d(rings), col, w, fill, dash=dash, rough=rough, op=op, extra='fill-rule="evenodd"')
        return rings

    def c(s, name, side='r', dx=0.0, dy=0.0):
        """Figure point inside a structure: the vertex average of its largest ring, shifted by (dx, dy) metres on the page."""
        rings = s.rings(name, side)
        ring = max(rings, key=area_of)
        x, y = inner_point(ring)
        return s.P2(x + dx, y + dy)

    def grid(s, a0, a1, b0, b1, step=0.01):
        """Debug: model-coordinate grid (centimetres) to read positions for labels."""
        a = a0
        while a <= a1 + 1e-9:
            p, q = s.L(a, b0), s.L(a, b1)
            s.f.raw(f'<path d="M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}" stroke="#09f" stroke-width=".5" opacity=".6"/><text x="{q[0]:.1f}" y="{q[1] - 3:.1f}" font-size="9" fill="#06c">{a * 100:.0f}</text>')
            a += step
        b = b0
        while b <= b1 + 1e-9:
            p, q = s.L(a0, b), s.L(a1, b)
            s.f.raw(f'<path d="M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}" stroke="#09f" stroke-width=".5" opacity=".6"/><text x="{p[0] - 22:.1f}" y="{p[1] + 3:.1f}" font-size="9" fill="#06c">{b * 100:.0f}</text>')
            b += step


def area_of(ring):
    return abs(sum(ring[i][0] * ring[(i + 1) % len(ring)][1] - ring[(i + 1) % len(ring)][0] * ring[i][1] for i in range(len(ring)))) / 2


def inside(ring, x, y):
    hit = False
    for i in range(len(ring)):
        (x1, y1), (x2, y2) = ring[i], ring[(i + 1) % len(ring)]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: hit = not hit
    return hit


def inner_point(ring):
    """A point well inside a ring: the grid point farthest from the boundary (coarse pole of inaccessibility)."""
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    best, bd = (sum(xs) / len(xs), sum(ys) / len(ys)), -1
    n = 22
    for i in range(1, n):
        for j in range(1, n):
            x, y = min(xs) + (max(xs) - min(xs)) * i / n, min(ys) + (max(ys) - min(ys)) * j / n
            if not inside(ring, x, y): continue
            dmin = min((x - p[0]) ** 2 + (y - p[1]) ** 2 for p in ring[::2])
            if dmin > bd: best, bd = (x, y), dmin
    return best


# ---- brain drawing blocks -------------------------------------------------------------------------------------------

def hemisphere(st, lobes=True, gyri=True, op=None, fill=None, w=1.6, sulci=True):
    """The hemisphere of a lat / med stage: lobe colours, then the gyrus boundaries, then the named sulci."""
    grp = OUTLINES[st.view]
    st.shape('hemisphere', '#6b6355', fill or '#f3ead8', w, rough=True, op=op)
    if lobes:
        for lobe in ('frontal', 'parietal', 'temporal', 'occipital', 'limbic', 'subcentral'):
            st.shape('lobe|' + lobe, 'none', tint(LOBE_C[lobe], 0.55), 0, op=op)
    if gyri:
        for n, rings in grp.items():
            if not is_cortex(n): continue
            st.f.path(st.d(rings), '#7d7566', 0.9, 'none', rough=False, op=0.75)
    if sulci:
        for n in ('sulcus|central', 'sulcus|lateral'):
            st.shape(n, 'none', '#5d5546', 0, op=0.8)
        for n in ('Parieto-occipital sulcus', 'Calcarine sulcus'):
            if st.view == 'med': st.shape(n, SULCUS, '#8d8472', 0.8, op=0.9)


CORTEX_KEYS = ('gyrus', 'gyri', 'sulcus', 'sulci', 'lobule.r', 'Precuneus', 'Cuneus', 'pole', 'part of', 'Temporal plane', 'Insula', 'Lat_Fis', 'Jensen')
NOT_CORTEX = ('semilunar', 'quadrangular', 'Biventral', 'Gracile', 'Central lobule', 'Wing', 'cerebell', 'vermis')


def is_cortex(n): return any(k in n for k in CORTEX_KEYS) and not any(k in n for k in NOT_CORTEX)


def hindbrain(st, op=None, labels=False):
    """Cerebellum and brainstem of a lat / med stage, drawn plain so the cerebrum stands out."""
    st.shape('cerebellum', '#8a8170', '#efe7d6', 1.3, op=op, rough=True)
    st.shape('brainstem', '#8a8170', '#f4eddc', 1.3, op=op, rough=True)


def midline(st, op=None):
    """Cut midline structures of the med stage: corpus callosum, fornix, thalamus, hypothalamus, pituitary, pineal."""
    st.shape('White matter of telencephalon', 'none', WHITE, 0, op=op)
    st.shape('Septum pellucidum', '#b5ab95', '#f7f1e2', 1.0, op=op)
    st.shape('Corpus callosum', shade(NUC_C['callosum']), tint(NUC_C['callosum'], 0.45), 1.5, op=op, rough=True)
    st.shape('Fornix', '#8a7a55', '#e9dcb8', 1.2, op=op)
    st.shape('Thalamus', shade(NUC_C['thalamus']), tint(NUC_C['thalamus'], 0.5), 1.5, op=op, rough=True)
    st.shape('Hypothalamus', shade(NUC_C['hypothalamus']), tint(NUC_C['hypothalamus'], 0.55), 1.4, op=op, rough=True)
    for n in ('Mamillary body', 'Optic chiasm'): st.shape(n, '#8a7a55', '#eadfc4', 1.0, op=op)
    st.shape('Adenohypophysis', '#8a5a4a', '#f0cfc4', 1.1, op=op); st.shape('Neurohypophysis', '#8a5a4a', '#e8b9aa', 1.1, op=op)
    st.shape('Pineal gland', '#6a5a8a', '#d9cdea', 1.1, op=op)
    for n in ('Fourth ventricle', 'Aqueduct of midbrain'): st.shape(n, '#7fa6bd', CSF, 0.9, op=op)


def section(st, nuclei=True, both=True, op=None, pre=None):
    """A real section (axial or cor stage): cortex band, white matter, ventricles and deep nuclei."""
    for side in (('r', 'l') if both else ('r',)):
        st.shape('Cortex', '#8a8170', GREYM, 1.3, side=side, op=op, rough=True)
        st.shape('White matter of telencephalon', '#b5ab95', WHITE, 0.9, side=side, op=op)
    st.shape('Corpus callosum', shade(NUC_C['callosum']), tint(NUC_C['callosum'], 0.45), 1.2, op=op)
    st.shape('Septum pellucidum', '#b5ab95', '#f7f1e2', 0.9, op=op)
    if pre: pre()
    for side in (('r', 'l') if both else ('r',)):
        st.shape('Lateral ventricle', '#7fa6bd', CSF, 1.0, side=side, op=op)
        if nuclei:
            st.shape('Caudate nucleus', shade(NUC_C['caudate']), tint(NUC_C['caudate'], 0.5), 1.4, side=side, op=op)
            st.shape('Putamen', shade(NUC_C['putamen']), tint(NUC_C['putamen'], 0.5), 1.4, side=side, op=op)
            st.shape('Globus pallidus', shade(NUC_C['pallidus']), tint(NUC_C['pallidus'], 0.45), 1.4, side=side, op=op)
            st.shape('Thalamus', shade(NUC_C['thalamus']), tint(NUC_C['thalamus'], 0.5), 1.4, side=side, op=op)
        st.shape('Fornix', '#8a7a55', '#e9dcb8', 0.9, side=side, op=op)
    st.shape('Third ventricle', '#7fa6bd', CSF, 1.0, op=op)


# ---- text and line helpers (same conventions as tmjfig) ---------------------------------------------------------------

TEXTS = {}  # figure number -> [(en, zh)] labels drawn with label(); build-figures.py writes them to figure-labels.json


def text_width(en, zh, size=15):
    wide = sum(1 for ch in en if ch.isupper() or ch in 'mwMW')
    return max(len(en) * size * 0.53 + wide * size * 0.12, len(zh) * (size - 2) * 1.0)


def label(f, x, y, en, zh, col=INK, anchor='start', size=15, to=None, dot=True):
    """Bilingual label; optional leader line to the point `to`."""
    TEXTS.setdefault(f.n, []).append((en, zh))
    if to:
        w = text_width(en, zh, size)
        left = x - w if anchor == 'end' else (x - w / 2 if anchor == 'middle' else x)
        if to[0] < left: lx = left - 6
        elif to[0] > left + w: lx = left + w + 6
        else: lx = to[0]
        ly = y - 5 if lx != to[0] else (y + size + 10 if to[1] > y else y - size - 2)
        f.leader(lx, ly, to[0], to[1], '#5a564c')
        if dot: f.circle(to[0], to[1], 3.2, col, '#fff', 1)
    f.bi(x, y, en, zh, size, col, anchor, '600')


def column(f, x, y, dy, items, anchor='start', size=15, col=INK, sort=True):
    """Stack bilingual labels in a column; items = [(en, zh, target point or None[, colour])].
    Items are ordered by the height of their targets so that leader lines do not cross (AN-16)."""
    if sort and all(it[2] for it in items): items = sorted(items, key=lambda it: it[2][1])
    for it in items:
        en, zh, to = it[:3]
        label(f, x, y, en, zh, it[3] if len(it) > 3 else col, anchor, size, to=to); y += dy
    return y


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


def cord(f, pts, col=TRACT, w=3.5, dash=None, op=None, smooth=True):
    """Tract drawn as a cord along figure points (AN-11, AN-12)."""
    d = curve(pts) if smooth and len(pts) > 2 else 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
    extra = (f' stroke-dasharray="{dash}"' if dash else '') + (f' opacity="{op}"' if op else '')
    f.raw(f'<path d="{d}" fill="none" stroke="{shade(col)}" stroke-width="{w + 1.6}" stroke-linecap="round" stroke-linejoin="round" opacity="{0.5 * (op or 1):.2f}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>')


def arrow(f, pts, col, w=3, dash=None):
    d = curve(pts) if len(pts) > 2 else 'M%.1f,%.1f L%.1f,%.1f' % (*pts[0], *pts[1])
    f.arrow(d, col, w, dash)


def point(f, x, y, code, r=7, dx=0, dy=None, anchor='middle'):
    """Acupoint: red dot with its code (AN-11, AN-21)."""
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


def card(f, x, y, w, en, zh, col=INK, size=13, title=None, fill='#fffdf7', num=None):
    """Text card with wrapped English then Chinese; returns the y below the card."""
    le, lz = wrap(en, int((w - 30) / (size * 0.52))), wrap(zh, int((w - 30) / size))
    th = 44 if title else 0
    h = 20 + th + (len(le) + len(lz)) * (size + 6)
    f.box(x, y, w, h, col, fill)
    ty = y + 24
    if title:
        TEXTS.setdefault(f.n, []).append(title)
        f.bi(x + (38 if num else 14), ty, title[0], title[1], size + 2, col, 'start', '700'); ty += th
        if num: f.step(x + 18, y + 22, num, col)
    for ln in le: f.text(x + 14, ty, ln, size, INK, 'start', '600'); ty += size + 6
    for ln in lz: f.text(x + 14, ty, ln, size - 1, ZH, 'start', '400', 'zh-CN'); ty += size + 6
    return y + h + 10


def swatch(f, x, y, col, en, zh, size=14, w=26):
    """Legend entry: colour chip + bilingual name."""
    TEXTS.setdefault(f.n, []).append((en, zh))
    f.raw(f'<rect x="{x}" y="{y - 13}" width="{w}" height="18" rx="4" fill="{tint(col, 0.45)}" stroke="{shade(col)}" stroke-width="1.4"/>')
    f.bi(x + w + 10, y, en, zh, size, shade(col, 0.8), 'start', '600')


def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def compass(f, x, y, items):
    """Direction marks: items = [(dx, dy, en, zh)] unit offsets from the centre."""
    for dx, dy, en, zh in items:
        f.raw(f'<path d="M{x},{y} L{x + dx * 34},{y + dy * 34}" stroke="#6b706a" stroke-width="1.6" marker-end="none"/>')
        f.bi(x + dx * 62, y + dy * 52 - (6 if dy == 0 else 0), en, zh, 12, '#6b706a', 'middle', '600')
    f.circle(x, y, 3, '#6b706a', '#fff', 1)


def clip_begin(f, x, y, w, h):
    cid = f.id('clip' + str(len(f.p)))
    f.raw(f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10"/></clipPath><g clip-path="url(#{cid})">')


def clip_end(f, x=None, y=None, w=None, h=None):
    f.raw('</g>')
    if x is not None: f.raw(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10" fill="none" stroke="#b5ab95" stroke-width="1.4"/>')


def inlabel(f, p, en, zh, col, size=17):
    """Bilingual name written inside a coloured region."""
    TEXTS.setdefault(f.n, []).append((en, zh))
    f.bi(p[0], p[1], en, zh, size, shade(col, 0.6), 'middle', '700', zcol=shade(col, 0.6))


def ell(f, p, rx, ry, col, fill=None, w=1.5, dash=None, op=None, rot=0):
    extra = (f' stroke-dasharray="{dash}"' if dash else '') + (f' opacity="{op}"' if op else '') + (f' transform="rotate({rot} {p[0]:.1f} {p[1]:.1f})"' if rot else '')
    f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{rx}" ry="{ry}" fill="{fill or "none"}" stroke="{col}" stroke-width="{w}"{extra}/>')


def lesion(f, p, n, r=15):
    """Numbered lesion marker (red ring)."""
    f.raw(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="#fff" fill-opacity=".85" stroke="#b3261e" stroke-width="3"/>')
    f.text(p[0], p[1] + 5.5, str(n), 15, '#b3261e', 'middle', '700')
