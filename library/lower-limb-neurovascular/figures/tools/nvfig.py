#!/usr/bin/env python3
"""Lower-limb neurovascular figure kit: draws bones, muscles, fasciae and artery, vein and nerve centre lines of the right
lower limb (pelvis to foot) from outlines.json (projected from the Z-Anatomy model by export-lower-limb.py + project-outlines.py)
with the shared hand-drawn Fig class from daily/engine/figlib. Adapted from the plexus chapter's plexfig.py (same helpers).

Coordinates: 3D model points [x, y, z] in metres (x<0 = right side, y up, z anterior).
A Stage places one view on the figure; stage.P(point3d) gives figure pixels. Views: ant, post, lat, med, and sec
(transverse section seen from below: anterior up, lateral side of the right limb on the left)."""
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
DEFAULT = {'sartorius': ('#4f8a4a', 'Sa'), 'pectineus': ('#7a5aa6', 'Pe'), 'adductor-longus': ('#2b6c7c', 'AL'), 'adductor-magnus': ('#a0527a', 'AM')}
COLOR = {k: v[0] for k, v in DEFAULT.items()}
LETTER = {k: v[1] for k, v in DEFAULT.items()}
NAMES = {}
for _m in CONTENT.get('muscles', []):
    COLOR[_m['id']] = _m.get('color', COLOR.get(_m['id'], RED)); LETTER[_m['id']] = _m.get('letter', LETTER.get(_m['id'], '')); NAMES[_m['id']] = _m['name']
NERVE = '#c69014'  # AN-11: nerves gold
ARTERY, VEIN = '#b8383a', '#3d5fa8'
LYMPH = '#5b8f4e'
ORIGIN_C, INSERT_C = '#245e50', '#8c2f39'
SHADE = '#ece2cc'
SKIN, SKIN_F = '#b7ab95', '#f7efe2'
LIG = '#6f8f9f'
MUS = '#b0765c'   # muscles drawn only as context

MESH = {'sartorius': ['Sartorius muscle'], 'pectineus': ['Pectineus muscle'], 'adductor-longus': ['Adductor longus'], 'adductor-magnus': ['Adductor magnus']}


def V(view, p):
    x, y, z = p
    return {'lat': (z, -y), 'ant': (x, -y), 'med': (-z, -y), 'post': (-x, -y), 'sec': (x, -z)}[view]


class Stage:
    """One view of the model placed at figure (fx, fy) for model 2D point (mx, my), at `scale` px per metre."""
    def __init__(s, f, view, mx, my, fx, fy, scale, h=None):
        s.f, s.view, s.mx, s.my, s.fx, s.fy, s.k, s.h = f, view, mx, my, fx, fy, scale, h   # h: section height key, e.g. '0.64'

    def P2(s, x, y): return (s.fx + (x - s.mx) * s.k, s.fy + (y - s.my) * s.k)
    def P(s, p): return s.P2(*V(s.view, p))
    def L(s, a, b):
        """Figure point from the two model coordinates this view shows (lat/med: z, y; ant: x, y; inf: x, z)."""
        return s.P({'lat': [0, b, a], 'med': [0, b, a], 'ant': [a, b, 0], 'post': [a, b, 0]}[s.view])

    def d(s, rings):
        return ' '.join('M' + ' L'.join('%.1f,%.1f' % s.P2(*pt) for pt in ring) + 'Z' for ring in rings)

    def rings(s, name, side='r'):
        o = OUTLINES['sections'][s.h] if s.view == 'sec' else OUTLINES[s.view]
        for key in (name, f'{name}.{side}'):
            if key in o: return o[key]
        return None

    def shape(s, name, col, fill, w=1.6, op=None, dash=None, rough=True, side='r', outer=False):
        rings = s.rings(name, side)
        if rings:
            if outer: rings = [max(rings, key=len)]
            s.f.path(s.d(rings), col, w, fill, dash=dash, rough=rough, op=op, extra='fill-rule="evenodd"')
        return rings

    def bone(s, name, w=1.5, op=None, fill=BONE, side='r', outer=False): return s.shape(name, BONE_E, fill, w, op=op, side=side, outer=outer)

    def muscle(s, mid, op=0.85, w=1.5, dash=None, fill=True, col=None, side='r', parts=None):
        col = col or COLOR.get(mid, RED)
        for name in parts or MESH[mid]:
            s.shape(name, col, tint(col) if fill else 'none', w, op=op, dash=dash, side=side, outer=True)

    def curve3(s, name, splines=None, side='r'):
        """Figure polylines of a nerve or vessel centre line from the model."""
        sp = OUTLINES['curves'].get(f'{name}.{side}') or OUTLINES['curves'].get(name) or []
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


def cut(st, name, spline=None):
    """Figure point where a nerve or vessel centre line crosses the stage's section plane (None if it does not)."""
    y = float(st.h)
    for i, pl in enumerate(OUTLINES['curves'].get(name, [])):
        if spline is not None and i != spline: continue
        for a, b in zip(pl, pl[1:]):
            if min(a[1], b[1]) <= y <= max(a[1], b[1]) and a[1] != b[1]:
                t = (y - a[1]) / (b[1] - a[1])
                return st.P([a[k] + (b[k] - a[k]) * t for k in range(3)])
    return None


def vessel_dot(f, p, col, r=9):
    """Cut artery, vein or nerve in a transverse section."""
    f.raw(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{tint(col, 0.35)}" stroke="{shade(col)}" stroke-width="2"/>')


def open_lines(st, name, col, w=2.2, dash=None, op=None):
    """Fascia sheet or septum cut by the section plane (open or closed lines)."""
    for ring in st.rings(name) or []:
        d = 'M' + ' L'.join('%.1f,%.1f' % st.P2(*pt) for pt in ring)
        st.f.path(d, col, w, dash=dash, rough=False, op=op)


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


def key_oi(f, x, y, line=True):
    area(f, [(x, y), (x + 34, y)], ORIGIN_C); f.bi(x + 46, y + 4, 'Origin area', '起点区', 13, ORIGIN_C, 'start', '600')
    area(f, [(x + 170, y), (x + 204, y)], INSERT_C); f.bi(x + 216, y + 4, 'Insertion area', '止点区', 13, INSERT_C, 'start', '600')
    if not line: return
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




FOOT_RE = re.compile(r'(metatarsal|phalanx of .* of foot|Talus|Calcaneus|Cuboid|Navicular|cuneiform)')
LUMBAR = ['Vertebra L4', 'Vertebra L5', 'Sacrum', 'Coccyx']


def bones(st, names, w=1.5, op=None, rough=True):
    for n in names: st.shape(n, BONE_E, BONE, w, op=op, rough=rough, outer=True)


def lower(st, spine=False, pelvis=True, thigh=True, leg=True, foot=True, op=None, w=1.5):
    """Bones of the pelvis and right lower limb in this view."""
    if spine: bones(st, LUMBAR[:2], 1.2, op)
    if pelvis: bones(st, ['Sacrum', 'Coccyx', 'Hip bone'] if st.view != 'post' else ['Hip bone', 'Sacrum', 'Coccyx'], w, op)
    if thigh: bones(st, ['Femur', 'Patella'] if st.view != 'post' else ['Patella', 'Femur'], w, op)
    if leg: bones(st, ['Fibula', 'Tibia'] if st.view != 'post' else ['Tibia', 'Fibula'], w, op)
    if foot:
        for n in OUTLINES[st.view]:
            if FOOT_RE.search(n): st.shape(n, BONE_E, BONE, 1.0, op=op, rough=False, outer=True)


def spread(f, x, items, dy=74, lo=None, hi=None, anchor='start', size=14, col=INK):
    """Column of bilingual labels placed beside their targets without crossing leaders.
    items = [(en, zh, figure point)] ; labels keep the vertical order of their targets and at least dy apart."""
    items = sorted(items, key=lambda it: it[2][1])
    ys = [it[2][1] for it in items]
    for k in range(1, len(ys)): ys[k] = max(ys[k], ys[k - 1] + dy)
    if hi is not None and ys and ys[-1] > hi:
        ys[-1] = hi
        for k in range(len(ys) - 2, -1, -1): ys[k] = min(ys[k], ys[k + 1] - dy)
    if lo is not None and ys and ys[0] < lo:
        ys[0] = lo
        for k in range(1, len(ys)): ys[k] = max(ys[k], ys[k - 1] + dy)
    for (en, zh, to), y in zip(items, ys):
        c = col
        if len((en, zh, to)) == 3 and isinstance(en, tuple): en, c = en
        label(f, x, y, en, zh, c, anchor, size, to=to)
    return ys


def spot(f, p, rx=12, ry=9, col='#b9ab8c', op=0.55):
    """Shaded hollow or facet on a bone silhouette (fossa, notch)."""
    f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}"/>')



def mid(st, name, side='r'):
    """Figure point at the middle of a projected structure."""
    ring = max(st.rings(name, side), key=len)
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    return st.P2((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)


def on(st, name, t, spline=0, side='r'):
    """Figure point at fraction t along a nerve or vessel centre line."""
    pl = st.curve3(name)[spline]
    return pl[min(int(t * (len(pl) - 1)), len(pl) - 1)]


def mark(f, pts, letter, kind='o', at=None):
    """Attachment area with its lettered tag; kind 'o' = origin, 'i' = insertion."""
    col = ORIGIN_C if kind == 'o' else INSERT_C
    area(f, pts, col)
    tag(f, *free_spot(f, at or centroid(pts)), letter, col)


def dash_line(f, a, b):
    f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="#324c44" stroke-width="1.6" stroke-dasharray="7 5" fill="none"/>')


def title(f, x, y, en, zh, col=INK, size=18): f.bi(x, y, en, zh, size, col, 'middle', '700')


def steps_card(f, x, y, w, en, zh, col, rows, size=13):
    """Titled list of numbered steps (bilingual); returns the y below the card. Step texts are recorded as figure labels."""
    lines = [(wrap(a, int((w - 70) / (size * 0.53))), wrap(b, int((w - 70) / size))) for a, b in rows]
    h = 62 + sum((len(a) + len(b)) * (size + 5) + 14 for a, b in lines)
    f.box(x, y, w, h, col, '#fffdf7')
    f.bi(x + 16, y + 28, en, zh, size + 3, col, 'start', '700')
    ty = y + 78
    for k, ((a, b), (ren, rzh)) in enumerate(zip(lines, rows), 1):
        TEXTS.setdefault(f.n, []).append((ren, rzh))
        f.step(x + 26, ty - 4 + (len(a) + len(b) - 1) * (size + 5) / 2 - 6, k, col)
        for ln in a: f.text(x + 52, ty, ln, size, INK, 'start', '600'); ty += size + 5
        for ln in b: f.text(x + 52, ty, ln, size - 1, ZH, 'start', '400', 'zh-CN'); ty += size + 5
        ty += 14
    return y + h + 14


def num(f, p, n, col, dx=0, dy=0):
    """Numbered marker on a course or a site."""
    f.step(p[0] + dx, p[1] + dy, n, col)


def bar(f, a, b, w, col=BONE_E, fill=BONE):
    """Schematic bone: a rounded bar from a to b."""
    f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{col}" stroke-width="{w + 3}" stroke-linecap="round" fill="none"/>')
    f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{fill}" stroke-width="{w}" stroke-linecap="round" fill="none"/>')


def ext(st, name, where, lo=None, hi=None):
    """Figure point at an extreme of a projected structure: where = left / right / top / bottom of the drawing;
    lo..hi limits the search to a band of model height (metres)."""
    ring = [p for p in max(st.rings(name), key=len) if (lo is None or -p[1] >= lo) and (hi is None or -p[1] <= hi)]
    p = {'left': min(ring, key=lambda q: q[0]), 'right': max(ring, key=lambda q: q[0]),
         'top': min(ring, key=lambda q: q[1]), 'bottom': max(ring, key=lambda q: q[1])}[where]
    return st.P2(*p)


def aty(st, name, y, spline=None):
    """Figure point on a nerve or vessel centre line at model height y (metres), interpolated between its vertices."""
    best = None
    for i, pl in enumerate(OUTLINES['curves'][name]):
        if spline is not None and i != spline: continue
        for a, b in zip(pl, pl[1:]):
            if min(a[1], b[1]) <= y <= max(a[1], b[1]) and a[1] != b[1]:
                t = (y - a[1]) / (b[1] - a[1])
                return st.P([a[k] + (b[k] - a[k]) * t for k in range(3)])
        for p in pl:
            if best is None or abs(p[1] - y) < abs(best[1] - y): best = p
    return st.P(best)


def panel(f, x, y, w, h, en=None, zh=None):
    """Light frame for one view, with an optional bilingual heading above it; starts a clip group (close with f.end())."""
    if en: title(f, x + w / 2, y - 34, en, zh, size=16)
    f.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fffdf8" stroke="#d9d2c0" stroke-width="1.2"/>')
    clip_begin(f, x, y, w, h)


def legend(f, x, y, rows, size=13, dy=44):
    """Colour key: rows = [(colour, en, zh, kind)] with kind 'line', 'dash' or 'fill'."""
    for col, en, zh, kind in rows:
        if kind == 'fill': f.raw(f'<rect x="{x}" y="{y - 12}" width="34" height="16" rx="3" fill="{tint(col)}" stroke="{col}" stroke-width="1.5"/>')
        else: f.raw(f'<path d="M{x},{y - 4} L{x + 34},{y - 4}" stroke="{col}" stroke-width="4" stroke-linecap="round"' + (' stroke-dasharray="9 5"' if kind == 'dash' else '') + '/>')
        f.bi(x + 46, y, en, zh, size, INK, 'start', '600')
        y += dy
    return y


def part(st, name, lo=None, hi=None, spline=0):
    """Figure points of one centre line limited to a band of model height (metres)."""
    return [st.P(p) for p in OUTLINES['curves'][name][spline] if (lo is None or p[1] >= lo) and (hi is None or p[1] <= hi)]


def bullet_card(f, x, y, w, en, zh, col, rows, size=13):
    """Titled card with bilingual rows (no numbers); returns the y below it. Row texts are recorded as figure labels."""
    lines = [(wrap(a, int((w - 40) / (size * 0.53))), wrap(b, int((w - 40) / size))) for a, b in rows]
    h = 62 + sum((len(a) + len(b)) * (size + 5) + 12 for a, b in lines)
    f.box(x, y, w, h, col, '#fffdf7')
    f.bi(x + 16, y + 28, en, zh, size + 3, col, 'start', '700')
    ty = y + 78
    for (a, b), (ren, rzh) in zip(lines, rows):
        TEXTS.setdefault(f.n, []).append((ren, rzh))
        for ln in a: f.text(x + 18, ty, ln, size, INK, 'start', '600'); ty += size + 5
        for ln in b: f.text(x + 18, ty, ln, size - 1, ZH, 'start', '400', 'zh-CN'); ty += size + 5
        ty += 12
    return y + h + 14


def skin(st, thigh=True, leg=True, op=0.9):
    """Limb silhouette from the deep fascia of the thigh and leg (the model has no skin mesh)."""
    if thigh: st.shape('Fascia lata', SKIN, SKIN_F, 1.0, op=op, rough=False, outer=True)
    if leg: st.shape('Crural fascia', SKIN, SKIN_F, 1.0, op=op, rough=False, outer=True)


def ctx(st, names, col=MUS, op=0.45, w=1.1):
    """Context muscles: one muted colour, outline only of each named mesh."""
    for n in names: st.shape(n, col, tint(col), w, op=op, rough=False, outer=True)


def triangle_apex(st):
    """Model point where the medial border of sartorius meets the medial border of adductor longus (apex of the femoral triangle)."""
    def medial(name, y):
        ring = [p for p in max(OUTLINES['ant'][name], key=len) if abs(-p[1] - y) < 0.006]
        return max(p[0] for p in ring) if ring else None
    y = 0.82
    while y > 0.58:
        s, a = medial('Sartorius muscle', y), medial('Adductor longus', y)
        if s is not None and a is not None and s >= a - 0.004: return [a, y, 0.03]
        y -= 0.004
    return [-0.05, 0.70, 0.03]


def zone(f, pts, col, op=0.16, dash='7 5', w=2):
    """Tinted region with a dashed outline (a passage or a territory)."""
    d = blob(pts) if len(pts) > 3 else 'M' + ' L'.join('%.1f,%.1f' % p for p in pts) + 'Z'
    f.raw(f'<path d="{d}" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-linejoin="round"/>')


def pulse(f, p, col=ARTERY, r=13):
    """Pulse point: a ring around the artery."""
    f.raw(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="#fff" fill-opacity=".55" stroke="{col}" stroke-width="3"/><circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4" fill="{col}"/>')


def mid_at(st, name, y, tol=0.005):
    """Figure point in the middle of a projected structure at model height y (metres): where the level line crosses its outline."""
    ring = max(st.rings(name), key=len)
    xs = []
    for a, b in zip(ring, ring[1:] + ring[:1]):
        ya, yb = -a[1], -b[1]
        if (ya - y) * (yb - y) <= 0 and ya != yb: xs.append(a[0] + (b[0] - a[0]) * (y - ya) / (yb - ya))
    if not xs: return mid(st, name)
    return st.P2((min(xs) + max(xs)) / 2, -y)
