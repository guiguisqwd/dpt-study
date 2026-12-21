#!/usr/bin/env python3
"""Figure kit for the sensory-autonomic chapter: schematic drawing helpers on the shared hand-drawn Fig class
(daily/engine/figlib). Helpers follow library/tmj/figures/tools/tmjfig.py; no SVG ids or markers are used, so a
figure can be embedded more than once on the reading page."""
import json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'daily'))
from engine.figlib.fig import Fig, set_out, esc, RED, BLUE, INK, GREEN, PURP, GOLD, GREY, TEAL, ZH, BONE, BONE_E  # noqa: E402,F401

HERE = Path(__file__).resolve().parent
_content = HERE.parents[1] / 'content.json'
CONTENT = json.loads(_content.read_text(encoding='utf-8')) if _content.is_file() else {'muscles': []}
COLOR = {'levator-palpebrae-superioris': '#8a6d3b', 'superior-rectus': '#b94334', 'inferior-rectus': '#365e91', 'medial-rectus': '#4f8a4a',
         'lateral-rectus': '#7a5aa6', 'superior-oblique': '#c98a2b', 'inferior-oblique': '#2b6c7c', 'stapedius': '#a0527a', 'tensor-tympani': '#5b8fd1'}
LETTER = {'levator-palpebrae-superioris': 'LP', 'superior-rectus': 'SR', 'inferior-rectus': 'IR', 'medial-rectus': 'MR', 'lateral-rectus': 'LR',
          'superior-oblique': 'SO', 'inferior-oblique': 'IO', 'stapedius': 'St', 'tensor-tympani': 'TT'}
NAMES = {'levator-palpebrae-superioris': {'en': 'Levator palpebrae superioris', 'zh': '上睑提肌'}, 'superior-rectus': {'en': 'Superior rectus', 'zh': '上直肌'},
         'inferior-rectus': {'en': 'Inferior rectus', 'zh': '下直肌'}, 'medial-rectus': {'en': 'Medial rectus', 'zh': '内直肌'},
         'lateral-rectus': {'en': 'Lateral rectus', 'zh': '外直肌'}, 'superior-oblique': {'en': 'Superior oblique', 'zh': '上斜肌'},
         'inferior-oblique': {'en': 'Inferior oblique', 'zh': '下斜肌'}, 'stapedius': {'en': 'Stapedius', 'zh': '镫骨肌'}, 'tensor-tympani': {'en': 'Tensor tympani', 'zh': '鼓膜张肌'}}
for _m in CONTENT.get('muscles', []):  # AN-11: the colour table lives in content.json
    COLOR[_m['id']] = _m.get('color', COLOR.get(_m['id'], RED)); LETTER[_m['id']] = _m.get('letter', ''); NAMES[_m['id']] = _m['name']
NERVE = '#c69014'  # AN-11: nerves gold
SYM, PARA = '#b8383a', '#365e91'  # sympathetic red, parasympathetic blue (autonomic figures)
ORIGIN_C, INSERT_C = '#245e50', '#8c2f39'
SHADE, SKIN, SKIN_F = '#ece2cc', '#b7ab95', '#f7efe2'
FLUID, BRAIN, BRAIN_E = '#dcebf2', '#f1e7da', '#8d8069'
TEXTS, LABELS = {}, {}


def shade(hexcol, k=0.7):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c * k) for c in (r, g, b))


def tint(hexcol, k=0.62):
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(c + (255 - c) * k) for c in (r, g, b))


def curve(pts, tension=0.5):
    d = 'M%.1f,%.1f' % pts[0]; n = len(pts)
    for k in range(n - 1):
        p0, p1, p2, p3 = pts[max(k - 1, 0)], pts[k], pts[k + 1], pts[min(k + 2, n - 1)]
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


def line(pts): return 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)


def shape(f, pts, col=BONE_E, fill=BONE, w=1.6, op=None, smooth=True, dash=None, rough=True):
    f.path(blob(pts) if smooth else line(pts) + 'Z', col, w, fill, dash=dash, op=op, rough=rough)


def cord(f, pts, col=NERVE, w=4, dash=None, op=None, smooth=True):
    """Nerve, tract or vessel drawn as a cord along figure points (AN-11, AN-12)."""
    d = curve(pts) if smooth and len(pts) > 2 else line(pts)
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    f.raw(f'<path d="{d}" fill="none" stroke="{shade(col)}" stroke-width="{w + 1.6}" stroke-linecap="round" stroke-linejoin="round" opacity="{0.5 * (op or 1):.2f}"{ds}/>')
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{ds}' + (f' opacity="{op}"' if op else '') + '/>')


def band(f, pts, col, w=22, op=0.85):
    """Muscle belly drawn as a wide band along figure points."""
    d = curve(pts) if len(pts) > 2 else line(pts)
    f.raw(f'<path d="{d}" fill="none" stroke="{shade(col)}" stroke-width="{w + 2.5}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')
    f.raw(f'<path d="{d}" fill="none" stroke="{tint(col, 0.35)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')


def arrow(f, pts, col=INK, w=3, dash=None, head=13, smooth=True):
    """Solid arrow with a hand-made head (no marker ids), for action and signal direction (AN-13)."""
    d = curve(pts) if smooth and len(pts) > 2 else line(pts)
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2 + head * 0.35 * math.cos(a), y2 + head * 0.35 * math.sin(a)), (x2 - head * math.cos(a - 0.45), y2 - head * math.sin(a - 0.45)), (x2 - head * math.cos(a + 0.45), y2 - head * math.sin(a + 0.45))]
    f.raw(f'<path d="{line(p)}Z" fill="{col}"/>')


def tag(f, x, y, txt, col, r=13):
    f.circle(x, y, r, col, '#fff', 2); f.text(x, y + 4.5, txt, 13 if len(txt) < 3 else 10, '#fff', 'middle', '700')


def text_width(en, zh, size=15):
    wide = sum(1 for ch in en if ch.isupper() or ch in 'mwMW')
    return max(len(en) * size * 0.53 + wide * size * 0.12, len(zh) * (size - 2) * 1.0)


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
        f.leader(lx, ly, to[0], to[1], '#555')
        if dot: f.circle(to[0], to[1], 3.2, col, '#fff', 1)
    f.bi(x, y, en, zh, size, col, anchor, '600')


def column(f, x, y, dy, items, anchor='start', size=15, col=INK):
    for it in items:
        en, zh, to = it[:3]
        label(f, x, y, en, zh, it[3] if len(it) > 3 else col, anchor, size, to=to); y += dy
    return y


def legend_oi(f, x, y, rows, step=118):
    """rows: [(muscle id, origin en, origin zh, insertion en, insertion zh)] → stacked bilingual O/I legend."""
    LABELS.setdefault(f.n, []).extend(rows)
    for mid, oen, ozh, ien, izh in rows:
        col = COLOR.get(mid, RED); name = NAMES[mid]
        tag(f, x + 12, y - 6, LETTER.get(mid, ''), col, 13)
        f.bi(x + 32, y, name['en'], name['zh'], 16, col, 'start', '700')
        f.bi(x + 32, y + 40, 'Origin: ' + oen, '起点：' + ozh, 13, ORIGIN_C, 'start', '600')
        f.bi(x + 32, y + 76, 'Insertion: ' + ien, '止点：' + izh, 13, INSERT_C, 'start', '600')
        y += step
    return y


def oi_mark(f, o, i, dash=True):
    """O and I tags on the drawing with the dashed origin → insertion line (AN-13)."""
    if dash: f.raw(f'<path d="{line([o, i])}" stroke="#324c44" stroke-width="1.6" stroke-dasharray="7 5" fill="none"/>')
    tag(f, o[0], o[1], 'O', ORIGIN_C, 11); tag(f, i[0], i[1], 'I', INSERT_C, 11)


def key_oi(f, x, y):
    tag(f, x + 10, y - 4, 'O', ORIGIN_C, 11); f.bi(x + 28, y, 'Origin', '起点', 13, ORIGIN_C, 'start', '600')
    tag(f, x + 120, y - 4, 'I', INSERT_C, 11); f.bi(x + 138, y, 'Insertion', '止点', 13, INSERT_C, 'start', '600')


def note(f, x, y, lines_en, lines_zh, col=ZH, size=13):
    for k, (en, zh) in enumerate(zip(lines_en, lines_zh)):
        f.bi(x, y + k * (2 * size + 12), en, zh, size, col, 'start', '400')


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
        f.bi(x + (38 if num else 14), ty, title[0], title[1], size + 2, col, 'start', '700'); ty += th
        if num: f.step(x + 18, y + 22, num, col)
    for ln in le: f.text(x + 14, ty, ln, size, INK, 'start', '600'); ty += size + 6
    for ln in lz: f.text(x + 14, ty, ln, size - 1, ZH, 'start', '400', 'zh-CN'); ty += size + 6
    return y + h + 10


def point(f, x, y, code, r=7, dx=0, dy=None, anchor='middle'):
    """Acupoint: red dot with its code (AN-11, AN-21)."""
    f.circle(x, y, r, '#c0392b', '#fff', 2)
    f.text(x + dx, y + (dy if dy is not None else -r - 5), code, 13, '#a3271a', anchor, '700')


def ring(cx, cy, r, a0, a1, n=40):
    """Points on a circle from angle a0 to a1 in degrees (0 = right, clockwise on screen)."""
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def pol(cx, cy, r, a): return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
