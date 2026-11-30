#!/usr/bin/env python3
"""Wrist and hand figure kit: draws the bones, muscles, nerves and vessels of the right forearm and hand from outlines.json
(projected from the Z-Anatomy model by export-hand.py + project-outlines.py) with the shared hand-drawn Fig class from
daily/engine/figlib. Adapted from library/tmj/figures/tools/tmjfig.py (same helpers and conventions).

Coordinates: hand-frame points [r, u, n] in metres (r = radial, u = distal, n = palmar; origin = centre of the capitate).
A Stage places one view on the figure; stage.P(point3d) gives figure pixels."""
import json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'daily'))
from engine.figlib.fig import Fig, set_out, esc, RED, BLUE, INK, GREEN, PURP, GOLD, GREY, TEAL, ZH, BONE, BONE_E  # noqa: E402,F401

HERE = Path(__file__).resolve().parent
OUTLINES = json.loads((HERE / 'outlines.json').read_text(encoding='utf-8'))
_content = HERE.parents[1] / 'content.json'
CONTENT = json.loads(_content.read_text(encoding='utf-8')) if _content.is_file() else {'muscles': []}
# AN-11: one colour per muscle for the whole chapter; the table lives in content.json (muscle "color"/"letter").
COLOR, LETTER, NAMES = {}, {}, {}
for _m in CONTENT.get('muscles', []):
    COLOR[_m['id']] = _m.get('color', RED); LETTER[_m['id']] = _m.get('letter', ''); NAMES[_m['id']] = _m['name']
NERVE = '#c69014'  # AN-11: nerves gold
ARTERY, VEIN = '#b8383a', '#3d5fa8'
ORIGIN_C, INSERT_C = '#245e50', '#8c2f39'
SHADE = '#ece2cc'
SKIN, SKIN_F = '#b7ab95', '#f7efe2'

MESH = {'fcr': ['Flexor carpi radialis'], 'pl': ['Palmaris longus muscle'], 'fcu': ['Humeral head of flexor carpi ulnaris', 'Ulnar head of flexor carpi ulnaris'],
        'fds': ['Humero-ulnar head of flexor digitorum superficialis', 'Radial head of flexor digitorum superficialis'], 'fdp': ['Flexor digitorum profundus'],
        'fpl': ['Flexor pollicis longus'], 'ecrl': ['Extensor carpi radialis longus'], 'ecrb': ['Extensor carpi radialis brevis'], 'ed': ['Extensor digitorum'],
        'edm': ['Extensor digiti minimi'], 'ecu': ['Humeral head of extensor carpi ulnaris', 'Ulnar head of extensor carpi ulnaris'], 'apl': ['Abductor pollicis longus'],
        'epb': ['Extensor pollicis brevis'], 'epl': ['Extensor pollicis longus'], 'ei': ['Extensor indicis'], 'apb': ['Abductor pollicis brevis'],
        'fpb': ['Superficial head of flexor pollicis brevis', 'Deep head of flexor pollicis brevis'], 'op': ['Opponens pollicis muscle'],
        'adp': ['Oblique head of adductor pollicis', 'Transverse head of adductor pollicis'], 'adm': ['Abductor digiti minimi of hand'], 'fdm': ['Flexor digiti minimi of hand'],
        'odm': ['Opponens digiti minimi muscle of hand'], 'lumbricals': ['Lumbrical muscles of hand'], 'palmar-interossei': ['Palmar interossei muscles'],
        'dorsal-interossei': ['Dorsal interossei muscles of hand'], 'pq': ['Pronator quadratus'], 'pt': ['Superficial head of pronator teres', 'Deep head of pronator teres'],
        'br': ['Brachioradialis muscle'], 'supinator': ['Supinator']}
MID = {'fcr': 'flexor-carpi-radialis', 'pl': 'palmaris-longus', 'fcu': 'flexor-carpi-ulnaris', 'fds': 'flexor-digitorum-superficialis', 'fdp': 'flexor-digitorum-profundus',
       'fpl': 'flexor-pollicis-longus', 'ecrl': 'extensor-carpi-radialis-longus', 'ecrb': 'extensor-carpi-radialis-brevis', 'ed': 'extensor-digitorum', 'edm': 'extensor-digiti-minimi',
       'ecu': 'extensor-carpi-ulnaris', 'apl': 'abductor-pollicis-longus', 'epb': 'extensor-pollicis-brevis', 'epl': 'extensor-pollicis-longus', 'ei': 'extensor-indicis',
       'apb': 'abductor-pollicis-brevis', 'fpb': 'flexor-pollicis-brevis', 'op': 'opponens-pollicis', 'adp': 'adductor-pollicis', 'adm': 'abductor-digiti-minimi',
       'fdm': 'flexor-digiti-minimi-brevis', 'odm': 'opponens-digiti-minimi', 'lumbricals': 'lumbricals', 'palmar-interossei': 'palmar-interossei', 'dorsal-interossei': 'dorsal-interossei'}
for _k, _v in MID.items(): MESH[_v] = MESH[_k]
CARPALS = ['Scaphoid bone', 'Lunate bone', 'Triquetrum bone', 'Pisiform bone', 'Trapezium bone', 'Trapezoid bone', 'Capitate bone', 'Hamate bone']
METACARPALS = [f'{n} metacarpal bone' for n in ('First', 'Second', 'Third', 'Fourth', 'Fifth')]
FINGERS = ('first', 'second', 'third', 'fourth', 'fifth')
PHALANGES = [f'{p} phalanx of {n} finger of hand' for n in FINGERS for p in ('Proximal', 'Middle', 'Distal') if not (n == 'first' and p == 'Middle')]
CEN = OUTLINES['centres']


def C(name): return CEN[name]['c']


def V(view, p):
    x, y, z = p
    return {'pal': (x, -y), 'dor': (-x, -y), 'rad': (z, -y)}[view]


class Stage:
    """One view of the model placed at figure (fx, fy) for model 2D point (mx, my), at `scale` px per metre."""
    def __init__(s, f, view, mx, my, fx, fy, scale, rot=False):
        s.f, s.view, s.mx, s.my, s.fx, s.fy, s.k, s.rot = f, view, mx, my, fx, fy, scale, rot

    @classmethod
    def at(cls, f, view, a, u, fx, fy, scale, rot=False):
        """Stage with the hand-frame point (a, u) placed at figure (fx, fy); a = r for pal/dor, n for rad.
        rot=True lays the limb on its side with the fingers pointing right."""
        x, y = V(view, {'pal': [a, u, 0], 'dor': [a, u, 0], 'rad': [0, u, a]}[view])
        if rot: x, y = -y, x
        return cls(f, view, x, y, fx, fy, scale, rot)

    def P2(s, x, y):
        if s.rot: x, y = -y, x
        return (s.fx + (x - s.mx) * s.k, s.fy + (y - s.my) * s.k)
    def P(s, p): return s.P2(*V(s.view, p))
    def L(s, a, b):
        """Figure point from the two hand-frame coordinates this view shows (pal/dor: r, u; rad: n, u)."""
        return s.P({'pal': [a, b, 0], 'dor': [a, b, 0], 'rad': [0, b, a]}[s.view])

    def d(s, rings):
        return ' '.join('M' + ' L'.join('%.1f,%.1f' % s.P2(*pt) for pt in ring) + 'Z' for ring in rings)

    def rings(s, name, side='r'):
        o = OUTLINES[s.view]
        return o.get(name)

    def shape(s, name, col, fill, w=1.6, op=None, dash=None, rough=True, side='r', outer=False):
        rings = s.rings(name, side)
        if rings:
            if outer: rings = [max(rings, key=len)]
            s.f.path(s.d(rings), col, w, fill, dash=dash, rough=rough, op=op, extra='fill-rule="evenodd"')
        return rings

    def bone(s, name, w=1.5, op=None, fill=BONE, side='r', outer=False): return s.shape(name, BONE_E, fill, w, op=op, side=side, outer=outer)

    def muscle(s, mid, op=0.85, w=1.5, dash=None, fill=True, col=None, side='r', parts=None, outer=True):
        col = col or COLOR.get(MID.get(mid, mid), RED)
        for name in parts or MESH[mid]:
            s.shape(name, col, tint(col) if fill else 'none', w, op=op, dash=dash, side=side, outer=outer)

    def curve3(s, name, splines=None, side='r'):
        """Figure polylines of a nerve or vessel centre line from the model."""
        sp = OUTLINES['curves'].get(name) or []
        return [[s.P(p) for p in pl] for i, pl in enumerate(sp) if splines is None or i in splines]

    def cord(s, name, col=NERVE, w=3.5, splines=None, side='r', dash=None, op=None):
        for pl in s.curve3(name, splines, side): cord(s.f, pl, col, w, dash, op)

    def grid(s, x0, x1, y0, y1, step=0.01):
        """Debug: model-coordinate grid (centimetres) to read positions for labels."""
        a = x0
        while a <= x1 + 1e-9:
            p, q = s.L(a, y0), s.L(a, y1)
            s.f.raw(f'<path d="M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}" stroke="#09f" stroke-width=".5" opacity=".6"/><text x="{q[0]:.1f}" y="{q[1] - 3:.1f}" font-size="9" fill="#06c">{a * 100:.0f}</text>')
            a += step
        b = y0
        while b <= y1 + 1e-9:
            p, q = s.L(x0, b), s.L(x1, b)
            s.f.raw(f'<path d="M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}" stroke="#09f" stroke-width=".5" opacity=".6"/><text x="{p[0] - 22:.1f}" y="{p[1] + 3:.1f}" font-size="9" fill="#06c">{b * 100:.0f}</text>')
            b += step


def cord(f, pts, col=NERVE, w=3.5, dash=None, op=None, smooth=True):
    """Nerve or vessel drawn as a cord along figure points (AN-11, AN-12)."""
    d = curve(pts) if smooth and len(pts) > 2 else 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
    dark = shade(col)
    extra = (f' stroke-dasharray="{dash}"' if dash else '') + (f' opacity="{op}"' if op else '')
    f.raw(f'<path d="{d}" fill="none" stroke="{dark}" stroke-width="{w + 1.6}" stroke-linecap="round" stroke-linejoin="round" opacity="{0.5 * (op or 1):.2f}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>')


def nerve(f, pts, w=3.5, dash=None, col=NERVE, smooth=True): cord(f, pts, col, w, dash, smooth=smooth)


def shade(hexcol, k=0.7):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c * k) for c in (r, g, b))


def tint(hexcol, k=0.62):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c + (255 - c) * k) for c in (r, g, b))


def smooth_band(o, i, bow=None):
    pts_all = o + i
    cx, cy = sum(p[0] for p in pts_all) / len(pts_all), sum(p[1] for p in pts_all) / len(pts_all)
    width = max(math.dist(o[0], o[-1]), math.dist(i[0], i[-1]))
    def ctrl(a, b):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        k = bow if bow is not None else 0.3 * width + 4
        c1, c2 = (mx + nx * k, my + ny * k), (mx - nx * k, my - ny * k)
        return c1 if math.dist(c1, (cx, cy)) > math.dist(c2, (cx, cy)) else c2
    d = 'M%.1f,%.1f ' % o[0] + ' '.join('L%.1f,%.1f' % p for p in o[1:])
    d += ' Q%.1f,%.1f %.1f,%.1f' % (*ctrl(o[-1], i[-1]), *i[-1])
    d += ' ' + ' '.join('L%.1f,%.1f' % p for p in reversed(i[:-1]))
    d += ' Q%.1f,%.1f %.1f,%.1f Z' % (*ctrl(i[0], o[0]), *o[0])
    return d


def band(f, mid, o, i, bow=None, op=0.85, w=1.6, col=None):
    """Schematic muscle: a smooth band from an origin line to an insertion line (figure points)."""
    col = col or COLOR.get(mid, RED)
    f.path(smooth_band(o, i, bow), col, w, tint(col), op=op)


def fibres(f, o, i, col, n=5, op=0.5, w=1.0):
    """Fibre lines from points spread along the origin edge to points spread along the insertion edge."""
    def along(pts, t):
        segs = [(pts[k], pts[k + 1], math.dist(pts[k], pts[k + 1])) for k in range(len(pts) - 1)]
        total = sum(sg[2] for sg in segs) or 1; d = t * total
        for a, b, ln in segs:
            if d <= ln or (a, b, ln) == segs[-1]:
                u = d / ln if ln else 0
                return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            d -= ln
    for k in range(n):
        t = (k + 0.5) / n
        a, b = along(o, t) if len(o) > 1 else o[0], along(i, t) if len(i) > 1 else i[0]
        f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{col}" stroke-width="{w}" opacity="{op}" fill="none"/>')


def strip(f, pts, col, w=10, op=0.75):
    d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    f.path(d, col, 1.2, rough=False)


def area(f, pts, col):
    """Attachment area (AN-14): dashed outline around the given figure points."""
    if len(pts) == 1:
        x, y = pts[0]; f.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="10" ry="7" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="2" stroke-dasharray="5 4"/>')
    else:
        d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
        f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="9" stroke-opacity=".28" stroke-linecap="round" stroke-linejoin="round"/>')
        f.path(d, col, 2, dash='6 4', rough=False)


def oi(f, o_pts, i_pts, letter_o='O', letter_i='I', tags=True, line=True):
    """Origin and insertion areas plus the dashed O→I attachment line (AN-13)."""
    area(f, o_pts, ORIGIN_C); area(f, i_pts, INSERT_C)
    oc = centroid(o_pts); ic = centroid(i_pts)
    if line: f.raw(f'<path d="M{oc[0]:.1f},{oc[1]:.1f} L{ic[0]:.1f},{ic[1]:.1f}" stroke="#324c44" stroke-width="1.6" stroke-dasharray="7 5" fill="none"/>')
    if tags:
        oc, ic = free_spot(f, oc), free_spot(f, ic)
        tag(f, *oc, letter_o, ORIGIN_C); tag(f, *ic, letter_i, INSERT_C)
    return oc, ic


def free_spot(f, p, r=25):
    used = f.__dict__.setdefault('tags', [])
    cands = [p] + [(p[0] + dx * r, p[1] + dy * r * 0.8) for dx, dy in
                   [(1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1), (2, 0), (-2, 0), (0, 1.3), (0, -1.3)]]
    spot = next((c for c in cands if all(math.dist(c, q) >= r for q in used)), cands[-1])
    used.append(spot)
    return spot


def centroid(pts): return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def tag(f, x, y, txt, col, r=12):
    f.circle(x, y, r, col, '#fff', 2); f.text(x, y + 4.5, txt, 13 if len(txt) < 3 else 10, '#fff', 'middle', '700')


TEXTS = {}  # figure number → [(en, zh)] structure labels drawn with label(); written to figure-labels.json


def label(f, x, y, en, zh, col=INK, anchor='start', size=15, to=None, dot=True):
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
        if dot: f.circle(to[0], to[1], 3.2, col, '#fff', 1)
    f.bi(x, y, en, zh, size, col, anchor, '600')


def text_width(en, zh, size=15):
    wide = sum(1 for ch in en if ch.isupper() or ch in 'mwMW')
    return max(len(en) * size * 0.53 + wide * size * 0.12, len(zh) * (size - 2) * 1.0)


def name_of(mid): return NAMES.get(mid) or {'en': mid, 'zh': mid}


LABELS = {}  # figure number → O/I legend rows; build-figures.py writes them to figure-labels.json for content.json


def legend_oi(f, x, y, rows, wrap_at=None):
    """rows: [(muscle id, origin en, origin zh, insertion en, insertion zh)] → stacked bilingual O/I legend."""
    LABELS.setdefault(f.n, []).extend(rows)
    yy = y
    for mid, oen, ozh, ien, izh in rows:
        col = COLOR.get(mid, RED)
        name = name_of(mid)
        tag(f, x + 12, yy - 6, LETTER.get(mid, ''), col, 13)
        f.bi(x + 32, yy, name['en'], name['zh'], 16, col, 'start', '700')
        f.bi(x + 32, yy + 40, 'Origin: ' + oen, '起点：' + ozh, 13, ORIGIN_C, 'start', '600')
        f.bi(x + 32, yy + 76, 'Insertion: ' + ien, '止点：' + izh, 13, INSERT_C, 'start', '600')
        yy += 118
    return yy


def key_oi(f, x, y):
    area(f, [(x, y), (x + 34, y)], ORIGIN_C); f.bi(x + 46, y + 4, 'Origin area', '起点区', 13, ORIGIN_C, 'start', '600')
    area(f, [(x + 170, y), (x + 204, y)], INSERT_C); f.bi(x + 216, y + 4, 'Insertion area', '止点区', 13, INSERT_C, 'start', '600')
    f.raw(f'<path d="M{x + 350},{y} L{x + 400},{y}" stroke="#324c44" stroke-width="1.6" stroke-dasharray="7 5"/>')
    f.bi(x + 410, y + 4, 'Origin → insertion', '起点 → 止点', 13, INK, 'start', '600')


def note(f, x, y, lines_en, lines_zh, col=ZH, size=13):
    for k, (en, zh) in enumerate(zip(lines_en, lines_zh)):
        f.bi(x, y + k * (2 * size + 12), en, zh, size, col, 'start', '400')


def curve(pts, tension=0.5):
    """Open smooth path (Catmull-Rom → cubic Bézier) through figure points."""
    d = 'M%.1f,%.1f' % pts[0]
    n = len(pts)
    for k in range(n - 1):
        p0, p1, p2 = pts[max(k - 1, 0)], pts[k], pts[k + 1]
        p3 = pts[min(k + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3)
        d += ' C%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (*c1, *c2, *p2)
    return d


def blob(pts, tension=0.5):
    """Closed smooth path through figure points."""
    n = len(pts); d = 'M%.1f,%.1f' % pts[0]
    for k in range(n):
        p0, p1, p2, p3 = pts[k - 1], pts[k], pts[(k + 1) % n], pts[(k + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3)
        d += ' C%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (*c1, *c2, *p2)
    return d + 'Z'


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
        f.bi(x + (34 if num else 14), ty, title[0], title[1], size + 2, col, 'start', '700'); ty += th
        if num: f.step(x + 16, y + 20, num, col)
    for ln in le: f.text(x + 14, ty, ln, size, INK, 'start', '600'); ty += size + 6
    for ln in lz: f.text(x + 14, ty, ln, size - 1, ZH, 'start', '400', 'zh-CN'); ty += size + 6
    return y + h + 10


def clip_begin(f, x, y, w, h):
    cid = f.id('clip' + str(len(f.p)))
    f.raw(f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"/></clipPath><g clip-path="url(#{cid})">')


def arrow(f, pts, col, w=3, dash=None):
    """Solid arrow along figure points (AN-13 action arrows)."""
    d = curve(pts) if len(pts) > 2 else 'M%.1f,%.1f L%.1f,%.1f' % (*pts[0], *pts[1])
    f.arrow(d, col, w, dash)


def column(f, x, y, dy, items, anchor='start', size=15, col=INK):
    """Stack bilingual labels in a column; items = [(en, zh, target point or None)]."""
    for en, zh, to in items:
        label(f, x, y, en, zh, col, anchor, size, to=to); y += dy
    return y


def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def edge(st, name, where, frac=0.12, n=5, side='r', lo=0.0, hi=1.0):
    """Figure points along one edge of a projected structure: where = top / bottom / front / back (of the drawing);
    lo..hi trims the run along the edge (0..1)."""
    ring = max(st.rings(name, side), key=len)
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    ax = 1 if where in ('top', 'bottom') else 0
    vals = ys if ax else xs
    a, b = min(vals), max(vals)
    keep = [p for p in ring if (p[ax] <= a + frac * (b - a) if where in ('top', 'back') else p[ax] >= b - frac * (b - a))]
    keep.sort(key=lambda p: p[1 - ax])
    keep = keep[int(lo * len(keep)):max(int(hi * len(keep)), int(lo * len(keep)) + 1)]
    step = max(1, len(keep) // n)
    pts = keep[::step][:n] + ([keep[-1]] if len(keep) > 1 else [])
    return [st.P2(*p) for p in pts]




def skeleton(st, forearm=True, op=None, w=1.4, fill=BONE, skip=()):
    """Bones of the forearm and hand, drawn far to near for the stage's view."""
    names = (['Humerus', 'Ulna', 'Radius'] if forearm else []) + CARPALS + METACARPALS + PHALANGES
    order = {'pal': lambda n: C(n)[2], 'dor': lambda n: -C(n)[2], 'rad': lambda n: C(n)[0]}[st.view]
    for n in sorted(names, key=order):
        if n not in skip: st.bone(n, w, op, fill=fill, outer=True)


def mid(st, name, fu=0.5, fr=0.5):
    """Figure point inside a structure: fraction fu along its length (0 = proximal end), fr across it."""
    lo, hi = CEN[name]['min'], CEN[name]['max']; c = CEN[name]['c']
    return st.P([lo[0] + (hi[0] - lo[0]) * fr, lo[1] + (hi[1] - lo[1]) * fu, c[2]])


def ends(st, key, frac=0.035, n=3, ifrac=None, inn=4, parts_i=None):
    """Origin points (proximal end of every part of the muscle) and insertion points (distal end of its main part)."""
    parts = MESH[key]
    o = [p for name in parts for p in edge(st, name, 'bottom', frac, n)]
    i = [p for name in (parts_i or parts[:1]) for p in edge(st, name, 'top', ifrac or frac, inn)]
    return o, i


def cross(st, name, u, tol=0.003):
    """Figure point where a projected structure crosses the level u (mean of its outline points near that level)."""
    ring = max(st.rings(name), key=len)
    pts = [p for p in ring if abs(-p[1] - u) < tol] or [min(ring, key=lambda p: abs(-p[1] - u))]
    return st.P2(sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def cpoint(st, name, u, spline=None):
    """Figure point where a nerve or vessel centre line crosses the level u (interpolated along the line)."""
    pls = [pl for i, pl in enumerate(OUTLINES['curves'].get(name) or []) if spline is None or i == spline]
    for pl in pls:
        for a, b in zip(pl, pl[1:]):
            if (a[1] - u) * (b[1] - u) <= 0 and a[1] != b[1]:
                t = (u - a[1]) / (b[1] - a[1])
                return st.P([a[k] + (b[k] - a[k]) * t for k in range(3)])
    return st.P(min((p for pl in pls for p in pl), key=lambda p: abs(p[1] - u)))


def fpts(st, part, fu=0.15, fingers=('second', 'third', 'fourth', 'fifth')):
    """One figure point on the same phalanx of each finger (part = Proximal / Middle / Distal)."""
    return [mid(st, f'{part} phalanx of {n} finger of hand', fu) for n in fingers]


def autocol(f, x, items, dy=46, anchor='start', size=14, col=INK, ymin=None, ymax=None):
    """Column of bilingual labels placed beside their targets: sorted by target height and pushed apart to at least dy,
    so leader lines do not cross. items = [(en, zh, target point[, colour])]."""
    items = sorted(items, key=lambda it: it[2][1])
    ys = [it[2][1] for it in items]
    if ymin is not None: ys[0] = max(ys[0], ymin)
    for k in range(1, len(ys)): ys[k] = max(ys[k], ys[k - 1] + dy)
    if ymax is not None and ys and ys[-1] > ymax:
        ys[-1] = ymax
        for k in range(len(ys) - 2, -1, -1): ys[k] = min(ys[k], ys[k + 1] - dy)
    for it, y in zip(items, ys):
        label(f, x, y, it[0], it[1], it[3] if len(it) > 3 else col, anchor, size, to=it[2])


def along(st, name, t=0.5, off=0.0):
    """Figure point on a long bone: fraction t along its own axis (0 = proximal end), shifted off metres to the radial
    side (negative = ulnar). Works for slanted metacarpals and phalanges, unlike the bounding-box helper mid()."""
    ring = sorted(max(st.rings(name), key=len), key=lambda p: -p[1])  # proximal (low u) first
    k = max(2, len(ring) // 6)
    a, b = centroid(ring[:k]), centroid(ring[-k:])
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1
    px, py = -dy / n, dx / n
    if px < 0: px, py = -px, -py           # raw +x
    if st.view == 'dor': px, py = -px, -py  # raw +x is ulnar in the dorsal view
    return st.P2(a[0] + dx * t + px * off, a[1] + dy * t + py * off)
