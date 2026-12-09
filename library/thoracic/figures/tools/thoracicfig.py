#!/usr/bin/env python3
"""Thoracic spine and rib figure kit: draws the vertebrae, ribs, sternum and scapulae from outlines.json (projected from the 3D
model by project-outlines.py) with the shared hand-drawn Fig class from daily/engine/figlib, so library and daily figures look
the same. Adapted from library/thorax-abdomen/figures/tools/trunkfig.py (same helpers and conventions).

Coordinates: points are 3D model coordinates [x, y, z] (metres; x<0 = right side, y up, z anterior).
A Stage places one view of the model on the figure; stage.P(point3d) gives figure pixels; stage.at(name) a named point."""
import json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'daily'))
from engine.figlib.fig import Fig, set_out, esc, RED, BLUE, INK, GREEN, PURP, GOLD, GREY, TEAL, ZH, BONE, BONE_E  # noqa: E402,F401

HERE = Path(__file__).resolve().parent
OUTLINES = json.loads((HERE / 'outlines.json').read_text(encoding='utf-8'))
_content = HERE.parents[1] / 'content.json'
CONTENT = json.loads(_content.read_text(encoding='utf-8')) if _content.is_file() else {'muscles': []}
# AN-11: one colour per muscle for the whole chapter. The table lives in content.json (muscle "color"/"letter");
# these defaults only bootstrap figures before a record exists and must match it.
DEFAULT = {'iliocostalis-thoracis': ('#a8423a', 'IT'), 'semispinalis-thoracis': ('#365e91', 'ST'), 'levatores-costarum': ('#4f8a4a', 'LC'),
           'serratus-posterior-superior': ('#9c3f6e', 'SP'), 'subcostales': ('#b0652a', 'SC')}
COLOR = {k: v[0] for k, v in DEFAULT.items()}
LETTER = {k: v[1] for k, v in DEFAULT.items()}
for _m in CONTENT.get('muscles', []):
    COLOR[_m['id']] = _m.get('color', COLOR.get(_m['id'], RED)); LETTER[_m['id']] = _m.get('letter', LETTER.get(_m['id'], ''))
NERVE = '#c69014'  # AN-11: nerves gold
ORIGIN_C, INSERT_C = '#245e50', '#8c2f39'
SHADE = '#ece2cc'  # bone surfaces further from the viewer

LEVELS = ['c6', 'c7'] + [f't{i}' for i in range(1, 13)] + [f'l{i}' for i in range(1, 4)]
VERT = {lvl: f'skeleton-vertebra-{lvl}' for lvl in LEVELS}
RIB_N = dict(enumerate(['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth'], 1))
BONES = {'clavicle': 'appendicular-skeleton-clavicle-right', 'clavicle-left': 'appendicular-skeleton-clavicle-left',
         'scapula': 'appendicular-skeleton-scapula-right', 'scapula-left': 'appendicular-skeleton-scapula-left',
         'manubrium': 'skeleton-manubrium-of-sternum', 'sternum-body': 'skeleton-body-of-sternum', 'xiphoid': 'skeleton-xiphoid-process',
         **{f'rib{n}': f'skeleton-{w}-rib-right' for n, w in RIB_N.items()},
         **{f'rib{n}-left': f'skeleton-{w}-rib-left' for n, w in RIB_N.items()}, **VERT}
MODEL_MUSCLES = {}
LM = dict(OUTLINES['points'])  # computed from the meshes (project-outlines.py points()); approximate teaching positions


def mirror(p): return [-p[0], p[1], p[2]]  # the same point on the left side


def V(view, p):
    x, y, z = p
    return {'ant': (x, -y), 'post': (-x, -y), 'lat': (z, -y), 'med': (-z, -y), 'sup': (-x, -z), 'inf': (x, -z)}[view]


class Stage:
    """One view of the model placed at figure (fx, fy) for model 2D point (mx, my), at `scale` px per metre."""
    def __init__(s, f, view, mx, my, fx, fy, scale):
        s.f, s.view, s.mx, s.my, s.fx, s.fy, s.k = f, view, mx, my, fx, fy, scale

    def P2(s, x, y): return (s.fx + (x - s.mx) * s.k, s.fy + (y - s.my) * s.k)
    def P(s, p): return s.P2(*V(s.view, p))
    def at(s, name, dx=0, dy=0, dz=0):
        p = LM[name]; return s.P([p[0] + dx, p[1] + dy, p[2] + dz])

    def d(s, rings):
        return ' '.join('M' + ' L'.join('%.1f,%.1f' % s.P2(*pt) for pt in ring) + 'Z' for ring in rings)

    def shape(s, sid, col, fill, w=1.6, op=None, dash=None, rough=True, layer=None):
        rings = OUTLINES[layer or s.view].get(sid)
        if rings: s.f.path(s.d(rings), col, w, fill, dash=dash, rough=rough, op=op, extra='fill-rule="evenodd"')

    def bones(s, names, w=1.6, op=None, fill=BONE):
        for n in names: s.shape(BONES.get(n, n), BONE_E, fill, w, op=op)

    def spine(s, levels=LEVELS[2:], sacrum=False, w=1.5, op=None):
        for sid in [VERT[l] for l in levels]: s.shape(sid, BONE_E, BONE, w, op=op)

    def cage(s, ribs=range(1, 13), sides=('', '-left'), w=1.5, op=None, back=True, sternum=True, vertebrae=LEVELS[2:14]):
        """Thoracic cage back to front: whole ribs shaded (the far half), vertebrae, then the near slab of the ribs and the sternum."""
        near = {'ant': 'ant-front', 'post': 'post-back', 'lat': 'lat-near'}.get(s.view)
        if back:
            for n in ribs:
                for side in sides: s.shape(BONES[f'rib{n}{side}'], BONE_E, SHADE, w, op=op)
        if s.view != 'ant' and sternum: s.bones(('manubrium', 'sternum-body', 'xiphoid'), w, op)
        if vertebrae: s.spine(vertebrae, sacrum=False, w=w, op=op)
        for n in ribs:
            for side in sides:
                if near and BONES[f'rib{n}{side}'] in OUTLINES[near]: s.shape(BONES[f'rib{n}{side}'], BONE_E, BONE, w, op=op, layer=near)
        if s.view == 'ant' and sternum: s.bones(('manubrium', 'sternum-body', 'xiphoid'), w, op)

    def muscle(s, mid, op=0.85, w=1.6, dash=None, fill=True, col=None):
        col = col or COLOR.get(mid.replace('-left', ''), RED)
        s.shape(MODEL_MUSCLES[mid], col, tint(col) if fill else 'none', w, op=op, dash=dash)

    def skin(s, col='#b7ab95', fill='#f7efe2', key='skin'):
        s.shape(key, col, fill, 1.6, rough=False)

    def band(s, mid, origin, insertion, bow=None, op=0.85, w=1.6, col=None):
        """Schematic muscle for structures the model lacks: a smooth band from an origin line to an insertion line (3D points)."""
        col = col or COLOR.get(mid, RED)
        o = [s.P(p) if len(p) == 3 else p for p in origin]; i = [s.P(p) if len(p) == 3 else p for p in insertion]
        s.f.path(smooth_band(o, i, bow), col, w, tint(col), op=op)
        return o, i


def tint(hexcol, k=0.62):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c + (255 - c) * k) for c in (r, g, b))


def smooth_band(o, i, bow=None):
    """Closed path: origin edge o[0]→o[-1], side to i[-1], insertion edge back to i[0], side to o[0].
    Sides bow away from the band's centre by `bow` px (default: a little more than the wider end)."""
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


def strip(f, pts, col, w=10, op=0.75):
    """A thin muscle drawn as a thick stroke along figure points (fascicles, small segmental muscles)."""
    d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    f.path(d, col, 1.2, rough=False)


def area(f, pts, col, label=None):
    """Attachment area (AN-14): dashed outline around the given figure points."""
    if len(pts) == 1:
        x, y = pts[0]; f.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="10" ry="7" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="2" stroke-dasharray="5 4"/>')
    else:
        d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
        f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="9" stroke-opacity=".28" stroke-linecap="round" stroke-linejoin="round"/>')
        f.path(d, col, 2, dash='6 4', rough=False)


def oi(f, o_pts, i_pts, letter_o='O', letter_i='I', tags=True):
    """Origin and insertion areas plus the dashed O→I attachment line (AN-13)."""
    area(f, o_pts, ORIGIN_C); area(f, i_pts, INSERT_C)
    oc = centroid(o_pts); ic = centroid(i_pts)
    f.raw(f'<path d="M{oc[0]:.1f},{oc[1]:.1f} L{ic[0]:.1f},{ic[1]:.1f}" stroke="#324c44" stroke-width="1.6" stroke-dasharray="7 5" fill="none"/>')
    if tags:
        oc, ic = free_spot(f, oc), free_spot(f, ic)
        tag(f, *oc, letter_o, ORIGIN_C); tag(f, *ic, letter_i, INSERT_C)
    return oc, ic


def free_spot(f, p, r=25):
    """Nudge a tag sideways so it does not sit on another tag of the same figure."""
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


def label(f, x, y, en, zh, col=INK, anchor='start', size=15, to=None):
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
        f.circle(to[0], to[1], 3.2, col, '#fff', 1)
    f.bi(x, y, en, zh, size, col, anchor, '600')


def text_width(en, zh, size=15):
    """Rough rendered width of a bilingual label (Arial / PingFang)."""
    wide = sum(1 for ch in en if ch.isupper() or ch in 'mwMW')
    return max(len(en) * size * 0.53 + wide * size * 0.12, len(zh) * (size - 2) * 1.0)


NAMES = {'iliocostalis-thoracis': ('Iliocostalis thoracis', '胸髂肋肌'), 'semispinalis-thoracis': ('Semispinalis thoracis', '胸半棘肌'),
         'levatores-costarum': ('Levatores costarum', '肋提肌'), 'serratus-posterior-superior': ('Serratus posterior superior', '上后锯肌'),
         'subcostales': ('Subcostales', '肋下肌')}


def name_of(mid):
    rec = next((m['name'] for m in CONTENT.get('muscles', []) if m['id'] == mid), None)
    return rec or {'en': NAMES[mid][0], 'zh': NAMES[mid][1]}


LABELS = {}  # figure number → O/I legend rows; build-figures.py writes them to figure-labels.json for content.json


def legend_oi(f, x, y, rows, width=None):
    """rows: [(muscle id, origin en, origin zh, insertion en, insertion zh)] → stacked bilingual O/I legend.
    The texts are the short figure labels; diagrams in content.json repeat them as Origin:/Insertion: labels."""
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
    """Small key: green dashed = origin, red dashed = insertion, dashed line = O→I attachment order (AN-13)."""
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


def nerve(f, pts, w=4, dash=None, col=NERVE, smooth=False):
    """Nerve drawn as a gold cord along figure points (AN-11, AN-12)."""
    if smooth: d = curve(pts)
    else: d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts) if len(pts) != 3 else 'M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f' % (*pts[0], *pts[1], *pts[2])
    f.raw(f'<path d="{d}" fill="none" stroke="#8a6a10" stroke-width="{w + 2}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + ' opacity=".55"/>')
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def point(f, x, y, code, r=7):
    """Acupoint: red dot with its code (AN-11, AN-21)."""
    f.circle(x, y, r, '#c0392b', '#fff', 2)
    f.text(x, y - r - 5, code, 13, '#a3271a', 'middle', '700')


def step_cards(f, x, y, steps, w=420, col=GOLD, size=13):
    """Numbered step cards for a nerve pathway (CH-01 02): steps = [(en, zh)]; returns the y after the last card."""
    yy = y
    for n, (en, zh) in enumerate(steps, 1):
        lines_en, lines_zh = wrap(en, int(w / (size * 0.55))), wrap(zh, int(w / size))
        h = 18 + (len(lines_en) + len(lines_zh)) * (size + 6)
        f.box(x, yy, w, h, col, '#fffdf7')
        f.step(x + 4, yy + 4, n, col)
        ty = yy + 24
        for ln in lines_en: f.text(x + 26, ty, ln, size, INK, 'start', '600'); ty += size + 6
        for ln in lines_zh: f.text(x + 26, ty, ln, size - 1, ZH, 'start', '400', 'zh-CN'); ty += size + 6
        yy += h + 10
    return yy


def wrap(text, n):
    """Greedy line wrap: words for English, characters for Chinese."""
    if any('一' <= ch <= '鿿' for ch in text):  # Chinese: by width, never splitting a Latin/number run such as L4–S3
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


def clip_begin(f, x, y, w, h):
    """Start a group clipped to a figure rectangle; close it with f.end()."""
    cid = f.id('clip' + str(len(f.p)))
    f.raw(f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"/></clipPath><g clip-path="url(#{cid})">')


def ell(st, x, z, rx, rz, n=14):
    """Ellipse in the superior view, as model points converted to figure points (x, z in metres)."""
    return [st.P([x + rx * math.cos(2 * math.pi * k / n), 1.0, z + rz * math.sin(2 * math.pi * k / n)]) for k in range(n)]


def blob(pts, tension=0.5):
    """Closed smooth path (Catmull-Rom → cubic Bézier) through figure points: schematic muscle bellies."""
    n = len(pts); d = 'M%.1f,%.1f' % pts[0]
    for k in range(n):
        p0, p1, p2, p3 = pts[k - 1], pts[k], pts[(k + 1) % n], pts[(k + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3)
        d += ' C%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (*c1, *c2, *p2)
    return d + 'Z'


# ---- chapter-specific helpers -------------------------------------------------------------------------------------
CART = '#d5e3e6'; CART_E = '#6f8a91'  # costal cartilage (the model has none: drawn schematically, AN-41)
STERNAL = {1: (-0.024, 1.385, 0.040), 2: (-0.022, 1.3589, 0.088), 3: (-0.022, 1.335, 0.098), 4: (-0.023, 1.311, 0.104),
           5: (-0.024, 1.288, 0.108), 6: (-0.022, 1.268, 0.110), 7: (-0.018, 1.250, 0.111)}


def bez(a, c, b, n=10):
    return [[(1 - t) ** 2 * a[k] + 2 * (1 - t) * t * c[k] + t * t * b[k] for k in range(3)] for t in [i / n for i in range(n + 1)]]


def cartilage_line(n):
    """3D polyline of the right costal cartilage n (1–10): rib end → sternum, or → the cartilage above for ribs 8–10."""
    a = LM[f'rib{n}-end']
    if n <= 7: b = STERNAL[n]
    else:
        up = cartilage_line(n - 1); b = up[4 if n == 8 else 3]
    drop = 0.0 if n <= 3 else (0.004 if n <= 7 else 0.002)
    c = [a[0] * 0.5 + b[0] * 0.5, min(a[1], b[1]) - drop, a[2] * 0.4 + b[2] * 0.6 + 0.004]
    return bez(a, c, b)


def cartilages(st, ribs=range(1, 11), sides=(1, -1), w=11, op=None):
    for n in ribs:
        for sgn in sides:
            pts = [st.P([p[0] * sgn, p[1], p[2]]) for p in cartilage_line(n)]
            d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
            o = f' opacity="{op}"' if op else ''
            st.f.raw(f'<path d="{d}" fill="none" stroke="{CART_E}" stroke-width="{w + 2.4}" stroke-linecap="round" stroke-linejoin="round"{o}/>')
            st.f.raw(f'<path d="{d}" fill="none" stroke="{CART}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{o}/>')


def poly(f, pts, col, fill, w=1.6, op=None, dash=None, closed=True, rough=False):
    d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts) + ('Z' if closed else '')
    f.path(d, col, w, fill, dash=dash, rough=rough, op=op)


def hatch(f, pts, col, angle, gap=9, w=1.1, op=0.7):
    """Fibre-direction hatching inside a polygon (figure points); angle in degrees from the x axis (screen, y down)."""
    cid = f.id('h' + str(len(f.p)))
    d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts) + 'Z'
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    r = math.hypot(max(xs) - min(xs), max(ys) - min(ys)) / 2 + 4
    dx, dy = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    lines = ''
    k = -int(r / gap)
    while k * gap <= r:
        ox, oy = cx - dy * k * gap, cy + dx * k * gap
        lines += f'M{ox - dx * r:.1f},{oy - dy * r:.1f} L{ox + dx * r:.1f},{oy + dy * r:.1f} '
        k += 1
    f.raw(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><path d="{lines}" clip-path="url(#{cid})" stroke="{col}" stroke-width="{w}" fill="none" opacity="{op}"/>')


def title(f, x, y, en, zh, size=18): f.bi(x, y, en, zh, size, INK, 'middle', '700')


# ---- chapter-specific helpers (thoracic) --------------------------------------------------------------------------
def scap_medial(y, side=-1):
    """3D point on the medial border of the scapula at height y (from the posterior outline); side -1 = right."""
    ring = max(OUTLINES['post'][BONES['scapula']], key=len)   # post view: (−x, −y), so the right scapula has positive first coordinate
    near = [p for p in ring if abs(-p[1] - y) < 0.006]
    x = -min(p[0] for p in near)                               # the most medial point of the right scapula at this height
    return [x if side < 0 else -x, y, -0.1]


def scapulae(st, op=0.55, sides=('', '-left'), w=1.5):
    for side in sides: st.shape(BONES['scapula' + side], BONE_E, BONE, w, op=op)


def dash_line(f, a, b, col='#8c2f39', w=1.6, dash='8 6'):
    f.path(f'M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}', col, w, dash=dash, rough=False)


def ring(f, p, r=13, col='#8c2f39'):
    f.raw(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="2" stroke-dasharray="5 4"/>')


def ligament(f, pts, col='#5a7d8c', w=7):
    """Ligament: a pale blue-grey band along figure points."""
    d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
    f.raw(f'<path d="{d}" fill="none" stroke="#3f5a66" stroke-width="{w + 2}" stroke-linecap="round" stroke-linejoin="round"/>')
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    f.raw(f'<path d="{d}" fill="none" stroke="#dbe8ec" stroke-width="{max(w - 5, 1)}" stroke-linecap="round" stroke-dasharray="2 5"/>')


def panel(f, x, y, w, h, en, zh, col=GREY):
    f.box(x, y, w, h, '#cfc6b3', '#fffdf7'); f.bi(x + 16, y + 28, en, zh, 15, col, 'start', '700')


def grid(st, x0, x1, y0, y1, z0=None, z1=None, step=0.01):
    """Debug aid (set THORACIC_GRID=1): model-coordinate grid on a stage; sup view uses x and z, others the two visible axes."""
    import os
    if not os.environ.get('THORACIC_GRID'): return
    f = st.f
    def P(a, b):
        return st.P([a, 1.0, b]) if st.view in ('sup', 'inf') else (st.P([a, b, 0]) if st.view in ('ant', 'post') else st.P([0, b, a]))
    a = x0
    while a <= x1 + 1e-9:
        p, q = P(a, y0), P(a, y1); f.raw(f'<path d="M{p[0]:.0f},{p[1]:.0f} L{q[0]:.0f},{q[1]:.0f}" stroke="#39f" stroke-width=".6"/><text x="{p[0]:.0f}" y="{p[1]:.0f}" font-size="10" fill="#06c">{a:.2f}</text>')
        a += step
    b = y0
    while b <= y1 + 1e-9:
        p, q = P(x0, b), P(x1, b); f.raw(f'<path d="M{p[0]:.0f},{p[1]:.0f} L{q[0]:.0f},{q[1]:.0f}" stroke="#39f" stroke-width=".6"/><text x="{p[0]:.0f}" y="{p[1]:.0f}" font-size="10" fill="#06c">{b:.2f}</text>')
        b += step
