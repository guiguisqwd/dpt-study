#!/usr/bin/env python3
"""Pelvis figure kit: draws the hip bones, sacrum, coccyx, lower lumbar vertebrae and femora from outlines.json
(projected from the 3D model by project-outlines.py) with the shared hand-drawn Fig class from daily/engine/figlib,
so library and daily figures look the same. Adapted from library/lumbar/figures/tools/lumbarfig.py.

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
DEFAULT = {'gluteus-maximus': ('#a8423a', 'GM'), 'piriformis': ('#365e91', 'P'), 'coccygeus': ('#4f8a4a', 'C'),
           'multifidus': ('#6a4fa3', 'MF'), 'biceps-femoris-long-head': ('#c96f3b', 'BF')}
COLOR = {k: v[0] for k, v in DEFAULT.items()}
LETTER = {k: v[1] for k, v in DEFAULT.items()}
for _m in CONTENT.get('muscles', []):
    COLOR[_m['id']] = _m.get('color', COLOR.get(_m['id'], RED)); LETTER[_m['id']] = _m.get('letter', LETTER.get(_m['id'], ''))
NERVE = '#c69014'  # AN-11: nerves gold
LIG = '#5d7f8c'    # ligaments: slate blue-grey
ORIGIN_C, INSERT_C = '#245e50', '#8c2f39'
SHADE = '#ece2cc'  # bone surfaces further from the viewer

BONES = {'sacrum': 'skeleton-sacrum', 'coccyx': 'skeleton-coccyx', 'hip-bone': 'skeleton-hip-bone-right',
         'hip-bone-left': 'skeleton-hip-bone-left', 'femur': 'appendicular-skeleton-femur-right',
         'femur-left': 'appendicular-skeleton-femur-left', 'l3': 'skeleton-vertebra-l3', 'l4': 'skeleton-vertebra-l4',
         'l5': 'skeleton-vertebra-l5', 'sacrum-r': 'skeleton-sacrum@r', 'coccyx-r': 'skeleton-coccyx@r',
         'l5-r': 'skeleton-vertebra-l5@r', 'l4-r': 'skeleton-vertebra-l4@r'}
MODEL_MUSCLES = {'gluteus-maximus': 'superficial-gluteal-muscles-gluteus-maximus-muscle-right',
                 'gluteus-maximus-left': 'superficial-gluteal-muscles-gluteus-maximus-muscle-left',
                 'piriformis': 'deep-gluteal-muscles-piriformis-muscle-right',
                 'piriformis-left': 'deep-gluteal-muscles-piriformis-muscle-left',
                 'coccygeus': 'coccygeus-muscles-coccygeus-muscle-right', 'coccygeus-left': 'coccygeus-muscles-coccygeus-muscle-left',
                 'multifidus': 'multifidus-lumborum-muscles-multifidus-lumborum-muscle-right',
                 'multifidus-left': 'multifidus-lumborum-muscles-multifidus-lumborum-muscle-left',
                 'biceps-femoris-long-head': 'biceps-femoris-muscles-long-head-of-biceps-femoris-right'}
# Landmark points (right side, model metres), read off the projected outlines; approximate teaching positions.
LM = {'asis': [-0.125, 0.945, 0.055], 'aiis': [-0.098, 0.905, 0.042], 'psis': [-0.045, 0.955, -0.087],
      'piis': [-0.045, 0.932, -0.078], 'iliac-crest-top': [-0.100, 1.011, -0.020], 'iliac-tubercle': [-0.132, 0.975, 0.020],
      'iliac-fossa': [-0.090, 0.960, 0.010], 'pubic-tubercle': [-0.024, 0.853, 0.055], 'pubic-symphysis': [0.0, 0.843, 0.052],
      'pubic-crest': [-0.012, 0.855, 0.056], 'superior-pubic-ramus': [-0.045, 0.858, 0.040],
      'ischiopubic-ramus': [-0.028, 0.815, 0.025], 'obturator-foramen': [-0.036, 0.835, 0.020],
      'ischial-tuberosity': [-0.050, 0.802, -0.030], 'ischial-spine': [-0.046, 0.866, -0.052],
      'greater-sciatic-notch': [-0.058, 0.905, -0.034], 'lesser-sciatic-notch': [-0.050, 0.845, -0.050],
      'acetabulum': [-0.085, 0.865, 0.005], 'arcuate-line': [-0.058, 0.905, -0.005],
      'greater-trochanter': [-0.135, 0.862, -0.020], 'femoral-head': [-0.078, 0.866, 0.004],
      'sacral-promontory': [0.0, 0.958, -0.006], 'sacral-ala': [-0.035, 0.962, -0.030], 'sacral-base': [0.0, 0.962, -0.025],
      'auricular': [-0.052, 0.930, -0.048], 'sacral-apex': [0.0, 0.867, -0.080], 'coccyx-tip': [0.0, 0.832, -0.070],
      'median-sacral-crest': [0.0, 0.925, -0.094], 'sacral-hiatus': [0.0, 0.874, -0.086], 'sacral-cornu': [-0.008, 0.868, -0.084],
      'lateral-sacral-crest': [-0.036, 0.915, -0.085], 's1-foramen': [-0.022, 0.934, -0.088], 's2-foramen': [-0.0185, 0.908, -0.092],
      's3-foramen': [-0.016, 0.889, -0.092], 's4-foramen': [-0.013, 0.877, -0.088],
      's1-ant': [-0.022, 0.934, -0.030], 's2-ant': [-0.0185, 0.908, -0.045], 's3-ant': [-0.016, 0.889, -0.058], 's4-ant': [-0.013, 0.878, -0.068],
      'l5-sp': [0.0, 0.972, -0.068], 'l4-sp': [0.0, 1.005, -0.064], 'l5-tp': [-0.050, 0.993, -0.030], 'l4-tp': [-0.042, 1.022, -0.030],
      'l5-body': [0.0, 0.985, 0.000], 'l4-body': [0.0, 1.018, 0.005]}


def mirror(p): return [-p[0], p[1], p[2]]  # the same point on the left side


def V(view, p):
    x, y, z = p
    return {'ant': (x, -y), 'post': (-x, -y), 'lat': (z, -y), 'med': (-z, -y), 'sup': (-x, -z)}[view]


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


NAMES = {'gluteus-maximus': ('Gluteus maximus', '臀大肌'), 'piriformis': ('Piriformis', '梨状肌'), 'coccygeus': ('Coccygeus', '尾骨肌'),
         'multifidus': ('Multifidus', '多裂肌'), 'biceps-femoris-long-head': ('Biceps femoris, long head', '股二头肌长头')}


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


def band2(f, a, b, col=LIG, w=10, op=0.8, n=4):
    """A ligament drawn as a striped band between two figure points (or point lists for a fan)."""
    A = a if isinstance(a, list) else [a]; B = b if isinstance(b, list) else [b]
    m = max(len(A), len(B)); A = A + [A[-1]] * (m - len(A)); B = B + [B[-1]] * (m - len(B))
    d = 'M' + ' L'.join('%.1f,%.1f' % p for p in A) + ' L' + ' L'.join('%.1f,%.1f' % p for p in reversed(B)) + 'Z'
    if m > 1: f.raw(f'<path d="{d}" fill="{col}" fill-opacity="{op * 0.45:.2f}" stroke="none"/>')
    for p, q in zip(A, B):
        f.raw(f'<path d="M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}" stroke="{col}" stroke-width="{w if m == 1 else 3}" stroke-opacity="{op}" stroke-linecap="round" fill="none"/>')
    if m == 1:
        p, q = A[0], B[0]
        f.raw(f'<path d="M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}" stroke="#fff" stroke-width="1.2" stroke-opacity=".7" stroke-dasharray="2 5" fill="none"/>')


def arrow(f, x1, y1, x2, y2, col=INK, w=3.2, head=11):
    """Straight force or movement arrow (solid, AN-13)."""
    ang = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - head * 1.6 * math.cos(ang), y2 - head * 1.6 * math.sin(ang)
    f.raw(f'<path d="M{x1:.1f},{y1:.1f} L{hx:.1f},{hy:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>')
    pts = [(x2, y2), (hx + head * 0.7 * math.cos(ang + math.pi / 2), hy + head * 0.7 * math.sin(ang + math.pi / 2)),
           (hx + head * 0.7 * math.cos(ang - math.pi / 2), hy + head * 0.7 * math.sin(ang - math.pi / 2))]
    f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % p for p in pts) + f'Z" fill="{col}"/>')


def arc_arrow(f, cx, cy, r, a0, a1, col=INK, w=3.2, head=11):
    """Curved rotation arrow around (cx, cy) from angle a0 to a1 (degrees, screen sense: positive = clockwise)."""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    step = 1 if a1 > a0 else -1
    end = a1 - step * math.degrees(head * 1.4 / r)
    pts = [p(a0 + (end - a0) * k / 16) for k in range(17)]
    f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % q for q in pts) + f'" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>')
    tip, base = p(a1), pts[-1]
    ang = math.atan2(tip[1] - base[1], tip[0] - base[0])
    tri = [tip, (base[0] + head * 0.7 * math.cos(ang + math.pi / 2), base[1] + head * 0.7 * math.sin(ang + math.pi / 2)),
           (base[0] + head * 0.7 * math.cos(ang - math.pi / 2), base[1] + head * 0.7 * math.sin(ang - math.pi / 2))]
    f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % q for q in tri) + f'Z" fill="{col}"/>')


def cols(f, x, y0, dy, items, anchor='start', col=GREY, size=14):
    """A column of labels with leaders: items = [(en, zh, target point)]; sorted by target height so leaders do not cross."""
    for k, (en, zh, to) in enumerate(sorted(items, key=lambda it: it[2][1])):
        label(f, x, y0 + k * dy, en, zh, col, anchor, size, to=to)


def pelvis(st, femora=False, l5=True, op=None, sides=('hip-bone', 'hip-bone-left')):
    """Whole pelvis in the ant or post view: far bones first."""
    if femora: st.bones(('femur', 'femur-left'), op=0.55)
    if st.view == 'ant':
        if l5: st.bones(('l5',), op=op)
        st.bones(('sacrum', 'coccyx'), op=op, fill=SHADE); st.bones(sides, op=op)
    else:   # from behind the posterior ilium (PSIS) covers the lateral part of the sacrum
        if l5: st.bones(('l5',), op=op)
        st.bones(('sacrum', 'coccyx'), op=op, fill=SHADE); st.bones(sides, op=op)


def foramina(st, f, sides=(1, -1), kind='foramen', col='#8a7a5c'):
    """The four sacral foramina of each side as small dark ovals (the projected silhouette hides most of them)."""
    for sg in sides:
        for n, r in zip((1, 2, 3, 4), (9, 11.5, 7, 5)):
            p = LM[f's{n}-{kind}']; x, y = st.P([sg * p[0], p[1], p[2]]); k = st.k / 4300
            f.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r * k:.1f}" ry="{r * k * 0.85:.1f}" fill="{col}" fill-opacity=".75" stroke="#5c4f38" stroke-width="1"/>')


def hemi(st, op=None, l5=True):
    """Right hemipelvis seen from the midline (med view): hip bone behind, cut sacrum and coccyx in front."""
    st.bones(('hip-bone',), op=op, fill=SHADE)
    if l5: st.bones(('l5-r',), op=op)
    st.bones(('sacrum-r', 'coccyx-r'), op=op)


def pt(st, name, sg=1, dx=0, dy=0, dz=0):
    p = LM[name]; return st.P([sg * (p[0] + dx), p[1] + dy, p[2] + dz])
