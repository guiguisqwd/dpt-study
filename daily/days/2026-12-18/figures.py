#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 10 Friday 2026-12-18: examination procedures for the jaw and the two cranial nerves (N-7) and, said aloud,
opening in two stages and lateral excursion (O-6), tmj chapter. Run via pipeline (figures step) or:
python3 figures.py <out_dir>.

Figures 07 and 08 are the movement figures. 07 redraws the chapter's figure 11 (library/tmj/figures/tools/
figs_function.py, read only) on a 1000 px canvas with the soft parts redrawn as in the 12-17 pack (posterior band
over the crest of the condyle at closed mouth, capsule and superior head of the lateral pterygoid passing under the
articular tubercle, retrodiscal tissue reaching the temporal bone, a thin lower compartment); 08 is new: the mandible
seen from above, turning about the working condyle."""
import math, pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
sys.path.insert(0, str(REPO / "library" / "tmj" / "figures" / "tools"))
import tmjfig as T  # noqa: E402

NUM = "#1f5f8b"      # number and letter tags
ROT = "#3f6f8f"      # rotation (lower compartment)
GLI = "#c0392b"      # translation (upper compartment)
DEBUG = False


def refoot(p, en, zh, std=True):
    """Footer. std=True keeps the standard line (AN-15) and adds the figure's own English and Chinese lines under it, growing
    the canvas by 17 px per added line; std=False replaces the standard line (data charts). en and zh may be lists of lines."""
    import re
    svg = p.read_text(encoding='utf-8')
    en = [en] if isinstance(en, str) else list(en)
    zh = [zh] if isinstance(zh, str) else list(zh)
    old = ('<tspan x="38" dy="0" lang="en">Schematic; pathway and layers are simplified.</tspan>'
           '<tspan x="38" dy="17" lang="zh-CN">解剖示意；走行与层次经过简化。</tspan>')
    assert old in svg
    lines = ([('', 'Schematic; pathway and layers are simplified. 解剖示意；走行与层次经过简化。')] if std else [])
    lines += [('en', t) for t in en] + [('zh-CN', t) for t in zh]
    new = ''.join(f'<tspan x="38" dy="{0 if i == 0 else 17}"{(" lang=" + chr(34) + lg + chr(34)) if lg else ""}>{esc(t)}</tspan>'
                  for i, (lg, t) in enumerate(lines))
    svg = svg.replace(old, new)
    extra = 17 * (len(lines) - 2)
    if extra:
        m = re.search(r'width="(\d+)" height="(\d+)" viewBox="0 0 (\d+) (\d+)"', svg)
        w, h = m.group(1), int(m.group(2))
        svg = svg.replace(m.group(0), f'width="{w}" height="{h + extra}" viewBox="0 0 {w} {h + extra}"', 1)
        svg = svg.replace(f'<text class="fig-foot" x="38" y="{h - 34}"', f'<text class="fig-foot" x="38" y="{h - 34}"', 1)
    p.write_text(svg, encoding='utf-8')
    return p


def tag(f, x, y, txt, to, col=NUM):
    """Round tag at (x, y) with a straight leader to figure point `to`."""
    if to is not None:
        dx, dy = to[0] - x, to[1] - y
        d = max((dx * dx + dy * dy) ** 0.5, 1.0)
        if d > 16:
            f.path(f"M{x + dx / d * 13:.1f},{y + dy / d * 13:.1f} L{to[0]:.1f},{to[1]:.1f}", col, 1.2, rough=False)
            f.circle(to[0], to[1], 3.0, col, "#fff", 1.1)
    f.circle(x, y, 12, col, "#fff", 2)
    f.text(x, y + 4.5, str(txt), 13 if len(str(txt)) < 2 else 11.5, "#fff", "middle", "700")


def key(f, x, y, items, colw=460, rows=None, dy=40, size=13, col=NUM):
    """Numbered bilingual key in columns; items = [(n, en, zh)]."""
    rows = rows or math.ceil(len(items) / 2)
    for i, (n, en, zh) in enumerate(items):
        cx, cy = x + (i // rows) * colw, y + (i % rows) * dy
        f.circle(cx + 10, cy - 5, 10, col, "#fff", 1.6)
        f.text(cx + 10, cy - 1, str(n), 11 if len(str(n)) < 2 else 10, "#fff", "middle", "700")
        f.bi(cx + 28, cy, en, zh, size, INK, "start", "600", gap=size + 3, zsize=size - 1)
    return y + rows * dy


def para(f, x, y, lines_en, lines_zh, size=13.5, col=INK, gap=None):
    """English lines, then the Chinese lines under them."""
    gap = gap or size + 6
    for ln in lines_en:
        f.text(x, y, ln, size, col, 'start', '600'); y += gap
    y += 2
    for ln in lines_zh:
        f.text(x, y, ln, size - 1, ZH, 'start', '400', 'zh-CN'); y += gap - 1
    return y


# ------------------------------------------------------------------ figure 08: opening in two stages
HEAD0, HEAD1 = (0.0, -14.0), (98.0, 40.0)   # centre of the head of the mandible, closed and fully translated (local units)
R_HEAD = 34.0


def joint(f, cx, cy, k, turn, slide, ghost=False):
    """The chapter's schematic sagittal joint (tmjfig.tmj_sag, anterior to the right) at a given rotation (degrees)
    and translation (0..1), with the disc, retrodiscal tissue, front of the capsule, cartilage of the condyle and the
    two heads of the lateral pterygoid redrawn here (tmj_sag's own versions are removed). Returns named figure points."""
    if ghost:
        T.tmj_sag(f, cx, cy, k, 0, 0, ghost=True)
    n0 = len(f.p)
    p = T.tmj_sag(f, cx, cy, k, turn, 0, muscles=False)   # slide is handled here, not by tmj_sag

    def drop(e):
        return ('fill="#bcd6e6"' in e or ('stroke="#3f6f8f"' in e and 'fill="none"' in e)
                or 'fill="#f2c9c4"' in e or ('stroke="#7a6f5c"' in e and 'stroke-dasharray="3 3"' in e)
                or ('stroke="#8fb4c9"' in e and ' A' in e))
    # tmj_sag(slide=0) has drawn the mandible with its head in the fossa; redraw it here at the translated position
    body = [e for e in f.p[n0:] if not drop(e)]
    f.p[n0:] = []
    hx, hy = HEAD0[0] + (HEAD1[0] - HEAD0[0]) * slide, HEAD0[1] + (HEAD1[1] - HEAD0[1]) * slide
    shift = ((hx - HEAD0[0]) * k, (hy - HEAD0[1]) * k)
    # the first four elements are the temporal bone (line and pencil twin), its cartilage and the meatus (fixed);
    # the rest is the mandible
    fixed, moving = body[:4], body[4:]
    f.p += fixed
    f.raw(f'<g transform="translate({shift[0]:.1f},{shift[1]:.1f})">')
    f.p += moving
    f.end()
    P = lambda x, y: (cx + x * k, cy + y * k)
    hc = P(hx, hy)
    a = math.radians(turn)

    def M(x, y):   # mandible coordinates (origin = centre of the head, y down), rotated with the jaw
        xr, yr = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
        return (hc[0] + xr * k, hc[1] + yr * k)
    # cartilage on the head of the mandible (thinner than tmj_sag's, so that the lower compartment shows)
    sa = [M((R_HEAD - 0.5) * math.sin(math.radians(t)), -(R_HEAD - 0.5) * math.cos(math.radians(t))) for t in range(-62, 63, 4)]
    f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % q for q in sa) + '" fill="none" stroke="#8fb4c9" stroke-width="%.1f" stroke-linecap="round" opacity=".8"/>' % (3 * k))
    # disc: posterior band over the crest at closed mouth; it stays with the fossa while the head rotates (stage 1)
    # and goes forward with the head (stage 2), ending with its thin intermediate zone between head and tubercle
    C, SPAN = 36.0 * (1 - slide), 89.0

    def ring(u, outer):
        ang = math.radians(C - SPAN / 2 + SPAN * u)
        w = 4.5 + (9.0 if u < 0.5 else 4.5) * abs(2 * u - 1) ** 1.6
        r = R_HEAD + 4.5 + (0.9 * w if outer else 0)
        return (hc[0] + r * k * math.sin(ang), hc[1] - r * k * math.cos(ang))
    us = [i / 20 for i in range(21)]
    disc = T.blob([ring(u, True) for u in us] + [ring(u, False) for u in reversed(us)], 0.35)
    mid = lambda u: tuple((q + r) / 2 for q, r in zip(ring(u, True), ring(u, False)))
    ant = mid(1.0)
    # retrodiscal tissue: upper lamina along the roof and back wall of the fossa to the postglenoid region (fixed);
    # lower lamina down the back of the head to the neck (moves with the mandible)
    roof = [P(x, y) for x, y in ((40, -50), (0, -64), (-40, -46), (-60, -18))]
    roof = [q for q in roof if q[0] < ring(0.0, True)[0] - 6 * k]
    retro = [ring(0.0, True)] + roof + [P(-63, -12), M(-50, 18), M(-31, 32), M(-35, 16), M(-38, -2), M(-31, -22), ring(0.0, False)]
    f.raw(f'<path d="{T.curve(retro)} Z" fill="#f2c9c4" stroke="#c0706a" stroke-width="1.4" opacity=".85"/>')
    f.path(disc, '#3f6f8f', 1.6, '#bcd6e6')
    # front of the capsule: from the anterior band, under the tubercle when the band is behind it, to the front margin
    # of the tubercle's articular surface
    cap = [ant] + ([P(70, -10), P(96, 2), P(126, -8)] if ant[0] < P(70, 0)[0] else [P(146, -10)]) + [P(150, -22), P(170, -39)]
    f.path(T.curve(cap), '#7a6f5c', 1.4, dash='3 3', rough=False)
    # lateral pterygoid: superior head to the anterior band (and capsule), inferior head to the front of the neck;
    # origins (fixed) off the right edge; both pass under the tubercle
    col = T.COLOR['lateral-pterygoid']
    under = ant[0] < P(84, 0)[0]
    sup_top = [ant] + ([P(66, -4), P(96, 9), P(140, 18)] if under else [P(170, 20)]) + [P(250, 28)]
    sup_bot = [P(250, 54), P(150, 38)] + ([P(80, 18)] if under else []) + [M(33, 14)]
    o1, o2 = P(250, 74), P(250, 124)
    i1, i2 = M(32, 22), M(34, 58)
    if under:
        inf_top, inf_bot = [i1, P(90, 34), P(170, 60), o1], [o2, P(150, 94), P(80, 62), i2]
    else:   # straight band with a slight downward bow
        bow = lambda q, r: ((q[0] + r[0]) / 2, (q[1] + r[1]) / 2 + 6 * k)
        inf_top, inf_bot = [i1, bow(i1, o1), o1], [o2, bow(o2, i2), i2]
    for top, bot in ((sup_top, sup_bot), (inf_top, inf_bot)):
        f.path(T.curve(top) + ' L' + T.curve(bot)[1:] + ' Z', col, 1.6, T.tint(col), op=0.85)
    a_low = math.radians(C - SPAN / 2 + SPAN * 0.32)
    lower = (hc[0] + (R_HEAD + 2.5) * k * math.sin(a_low), hc[1] - (R_HEAD + 2.5) * k * math.cos(a_low))
    p.update({'head': hc, 'neck': M(0, 62), 'post-band': mid(0.04), 'disc': mid(0.5), 'ant-band': mid(0.93), 'lower': lower,
              'retro': P(-44, -18) if slide < 0.5 else P(10, -30), 'lp-sup': P(215, 37), 'lp-inf': P(215, 98), 'M': M})
    return p


def opening_fig():
    f = Fig('08', 1000, 1780, 'Opening in two stages: rotation, then translation', '张口的两个阶段：先转动，后滑动')
    f.bi(40, 122, 'Sagittal section through the right joint, front to the right; one row per stage',
         '右侧关节矢状切面，右侧为前方；每个阶段一行', 14, ZH, 'start', '400')
    K = 1.08
    rows = [(0, 0.0, ('A. Mouth closed', 'A. 闭口位'), INK),
            (11, 0.0, ('B. Stage 1: rotation (roughly the first 20 mm)', 'B. 第一阶段：转动（大约最初的 20 mm）'), ROT),
            (26, 1.0, ('C. Stage 2: translation, while rotation continues', 'C. 第二阶段：滑动，转动仍在继续'), GLI)]
    y0 = 170
    pts = []
    for i, (turn, slide, (en, zh), colr) in enumerate(rows):
        f.bi(40, y0 + 8, en, zh, 16, colr, 'start', '700', gap=20, zsize=13)
        cx, cy = 270, y0 + 205
        T.clip_begin(f, 30, y0 + 40, 540, 400 if i < 2 else 500)   # row C: room for the lowered, turned ramus
        p = joint(f, cx, cy, K, turn, slide, ghost=i > 0)
        f.end()
        pts.append(p)
        y0 += 480
    return f, pts


def keyp(f, x, y, n, lines_en, lines_zh, col=NUM, size=13):
    """One numbered key entry with wrapped English lines and Chinese lines under them; returns the next y."""
    f.circle(x + 10, y - 5, 10, col, "#fff", 1.6)
    f.text(x + 10, y - 1, str(n), 11 if len(str(n)) < 2 else 10, "#fff", "middle", "700")
    return para(f, x + 28, y, lines_en, lines_zh, size, INK, size + 5) + 10


def opening():
    f, (p0, p1, p2) = opening_fig()
    # row A: numbered parts
    A = [('fossa', 'Mandibular fossa', '下颌窝'), ('tubercle', 'Articular tubercle', '关节结节'), ('disc', 'Articular disc', '关节盘'),
         ('head', 'Head of the mandible (condyle)', '下颌头（髁突）'), ('retro', 'Retrodiscal tissue', '盘后组织'),
         ('lp-sup', 'Lateral pterygoid, superior head', '翼外肌上头'), ('lp-inf', 'Lateral pterygoid, inferior head', '翼外肌下头')]
    pos = {'fossa': (230, 236), 'tubercle': (540, 300), 'disc': (330, 236), 'head': (180, 420), 'retro': (70, 300),
           'lp-sup': (540, 380), 'lp-inf': (540, 440)}
    for i, (kk, en, zh) in enumerate(A):
        tag(f, *pos[kk], i + 1, p0[kk])
    yk = key(f, 600, 240, [(i + 1, en, zh) for i, (_, en, zh) in enumerate(A)], colw=380, rows=len(A), dy=44, size=13)
    f.path(f'M600,{yk + 2} L620,{yk + 2}', '#7a6f5c', 1.4, dash='3 3', rough=False)
    para(f, 628, yk + 6, ['Fine brown dashes: front of the capsule'], ['棕色细虚线：关节囊前部'], 12.5, GREY)
    # row B: rotation arrow about the head; the lower compartment
    c = p1['head']
    f.arrow(T.curve([(c[0] + 60, c[1] + 160), (c[0] + 30, c[1] + 196), (c[0] - 12, c[1] + 206)]), ROT, 3.5, rough=False)
    tag(f, 330, 716, 8, p1['lower'], ROT)
    y = keyp(f, 600, 720, 8, ['Lower compartment, between the disc', 'and the head: the head turns like a', 'hinge under the disc.'],
             ['下腔（关节盘与下颌头之间）：', '下颌头在关节盘下方像铰链一样转动。'], ROT)
    para(f, 628, y + 6, ['Arrow: the ramus swings back as the', 'chin goes down. Grey dashes: closed position.'],
         ['箭头：颏部下降时下颌支向后摆。', '灰色虚线：闭口位。'], 12.5, GREY)
    # row C: translation arrow from the closed head to the translated head; the lateral pterygoid's pull
    a = (p0['head'][0], p0['head'][1] + 960); b = p2['head']
    f.arrow(f'M{a[0]:.1f},{a[1]:.1f} L{b[0] - 30:.1f},{b[1] - 14:.1f}', GLI, 3.5, rough=False)
    lp = (p2['lp-inf'][0] - 40, p2['lp-inf'][1] - 6)
    f.arrow(f'M{lp[0] - 20:.1f},{lp[1] - 4:.1f} L{lp[0] + 60:.1f},{lp[1] + 10:.1f}', GLI, 3, rough=False)   # forward, toward the origin
    tag(f, 470, 1176, 9, p2['disc'], GLI)
    tag(f, 70, 1250, 10, p2['retro'], GLI)
    y = keyp(f, 600, 1200, 9, ['Upper compartment, between the disc', 'and the temporal bone: head and disc', 'glide forward together along the slope', 'of the tubercle; at full opening the head', 'lies under the tubercle.'],
             ['上腔（关节盘与颞骨之间）：下颌头和关节盘', '一起沿关节结节的斜面向前滑动；', '完全张口时下颌头位于关节结节下方。'], GLI)
    y = keyp(f, 600, y + 6, 10, ['Retrodiscal tissue stretches behind them.'], ['后方的盘后组织被拉长。'], GLI)
    para(f, 628, y + 6, ['Arrow on the muscle: the lateral pterygoid', 'pulls the head and disc forward.'],
         ['肌上的箭头：翼外肌把下颌头和关节盘拉向前方。'], 12.5, GREY)
    f.h = 1800
    T.note(f, 40, 1700, ["The rotation in panels B and C (11 and 26 degrees) follows the chapter's figure 11; the grey dashed outline is the closed position."],
           ['B、C 两图的转动角度（11 度和 26 度）与章节图 11 相同；灰色虚线轮廓为闭口位。'])
    return refoot(f.save('张口两阶段-重画'), "Redrawn from the chapter's figure 11; not to scale.", '按章节图 11 重画；未按比例。')


# ------------------------------------------------------------------ figure 09: lateral excursion, seen from above
TEETH = ['Lower medial incisor', 'Lower lateral incisor', 'Lower canine', 'Lower first premolar', 'Lower second premolar',
         'Lower first molar tooth', 'Lower second molar tooth']
LP_C, MP_C, TE_C, MA_C = T.COLOR['lateral-pterygoid'], T.COLOR['medial-pterygoid'], T.COLOR['temporalis'], T.COLOR['masseter']


def excursion():
    f = Fig('09', 1000, 1300, 'Lateral excursion: the chin moves to the left', '侧方运动：颏部移向左侧')
    f.bi(40, 122, "The mandible seen from above, front at the top; the patient's left is on your left",
         '从上方看下颌骨，前方在上；患者的左侧在你的左侧', 14, ZH, 'start', '400')
    O = T.OUTLINES['inf']
    K, FX, FY, MX, MY = 6400, 500, 250, 0.0, -0.088      # model (x, -z) -> figure; x mirrored so that left is on the left
    base = lambda q: (FX - (q[0] - MX) * K, FY + (q[1] - MY) * K)
    piv = base((0.045, -0.0077))                          # centre of the left condyle
    TH = math.radians(-8.0)                               # turn about a vertical axis through the left condyle

    def rot(q, th):
        x, y = q[0] - piv[0], q[1] - piv[1]
        return (piv[0] + x * math.cos(th) - y * math.sin(th), piv[1] + x * math.sin(th) + y * math.cos(th))

    def ring_d(name, th):
        out = []
        for r in O[name]:
            out.append('M' + ' L'.join('%.1f,%.1f' % rot(base(q), th) for q in r) + 'Z')
        return ' '.join(out)

    def jaw(th, ghost):
        op = 0.55 if ghost else None
        dash = '6 5' if ghost else None
        f.path(ring_d('Mandible', th), BONE_E, 1.4 if ghost else 1.8, 'none' if ghost else BONE, dash=dash, op=op, extra='fill-rule="evenodd"', rough=not ghost)
        for t in TEETH:
            for side in ('l', 'r'):
                f.path(ring_d(f'{t}.{side}', th), '#8a8270', 1.0, 'none' if ghost else '#fffdf7', dash='3 3' if ghost else None, op=op, rough=False)
        for side in ('l', 'r'):
            f.path(ring_d(f'Articular disc of temporomandibular joint.{side}', th), '#3f6f8f', 1.2 if ghost else 1.5,
                   'none' if ghost else '#bcd6e6', dash=dash, op=op, rough=False)
    jaw(0.0, True)
    jaw(TH, False)
    inc0 = base((0.0, -0.0885))                           # lower dental midline, start
    inc1 = rot(inc0, TH)
    rc0 = base((-0.045, -0.0077)); rc1 = rot(rc0, TH)    # right condyle
    # upper dental midline (fixed) and the lower midline after the movement
    f.path(f'M{inc0[0]:.1f},{inc0[1] - 70:.1f} L{inc0[0]:.1f},{inc0[1] + 60:.1f}', INK, 1.4, dash='7 5', rough=False)
    f.path(f'M{inc1[0]:.1f},{inc1[1] - 6:.1f} L{inc1[0] + 6:.1f},{inc1[1] + 60:.1f}', GLI, 2.2, rough=False)
    f.arrow(f'M{inc0[0] - 4:.1f},{inc0[1] - 38:.1f} L{inc1[0] + 6:.1f},{inc1[1] - 38:.1f}', GLI, 3, rough=False)
    # pivot: the left condyle turns about a vertical axis (seen end-on)
    f.circle(piv[0], piv[1], 9, '#fff', ROT, 2.4)
    f.circle(piv[0], piv[1], 3, ROT, ROT, 1)
    arc = [(piv[0] + 26 * math.cos(math.radians(a)), piv[1] + 26 * math.sin(math.radians(a))) for a in range(290, 205, -10)]   # counterclockwise from above, as the mandible turns
    f.arrow('M' + ' L'.join('%.1f,%.1f' % q for q in arc), ROT, 2.6, rough=False)
    # right condyle: forward and medially; the right pterygoids pull it
    f.arrow(T.curve([rc0, rot(rc0, TH * 0.5), (rc1[0] + 2, rc1[1] + 6)]), GLI, 3.2, rough=False)
    plate = base((-0.021, -0.034))                         # region of the right lateral pterygoid plate (schematic)
    neck = rot(base((-0.043, -0.013)), TH)
    ang = rot(base((-0.037, -0.016)), TH)                  # medial side of the right ramus near the angle, behind the plate after the turn
    mpo = base((-0.022, -0.044))                           # medial pterygoid origin region (pterygoid plate, maxillary tuberosity; schematic)
    f.arrow(f'M{neck[0]:.1f},{neck[1]:.1f} L{neck[0] + (plate[0] - neck[0]) * 0.75:.1f},{neck[1] + (plate[1] - neck[1]) * 0.75:.1f}', LP_C, 4, rough=False)
    f.arrow(f'M{ang[0]:.1f},{ang[1]:.1f} L{ang[0] + (mpo[0] - ang[0]) * 0.7:.1f},{ang[1] + (mpo[1] - ang[1]) * 0.7:.1f}', MP_C, 4, rough=False)
    # left temporalis and masseter hold the pivot
    for dx, dy, c, t in ((-40, -10, TE_C, 'Te'), (-36, 22, MA_C, 'Ma')):
        f.circle(piv[0] + dx, piv[1] + dy, 11, c, '#fff', 1.6)
        f.text(piv[0] + dx, piv[1] + dy + 4, t, 10.5, '#fff', 'middle', '700')
    pts = {'pivot': piv, 'rc': rc1, 'inc0': inc0, 'inc1': inc1, 'lp': neck, 'mp': ang}
    if DEBUG:
        print({k: tuple(round(v, 1) for v in q) for k, q in pts.items()})
    return f, pts


def excursion_fig():
    f, p = excursion()
    piv, rc, inc0, inc1 = p['pivot'], p['rc'], p['inc0'], p['inc1']
    tag(f, 90, 880, 1, piv, ROT)
    tag(f, 900, 790, 2, rc, GLI)
    tag(f, 330, 200, 3, (inc0[0], inc0[1] - 60), INK)
    tag(f, 250, 300, 4, (inc1[0] - 1, inc1[1] + 40), GLI)
    tag(f, 700, 860, 5, p['lp'], LP_C)
    tag(f, 900, 560, 6, p['mp'], MP_C)
    y = 980
    items = [(1, ['Left condyle: spins in place about a vertical', 'axis; the left temporalis (Te) and masseter', '(Ma) steady it.'],
              ['左侧髁突：绕垂直轴原地旋转；', '左侧颞肌（Te）和咬肌（Ma）稳住它。'], ROT),
             (2, ['Right condyle: glides forward and medially', 'out of its fossa.'], ['右侧髁突：向前内侧滑出下颌窝。'], GLI),
             (3, ['Midline between the upper central incisors', '(does not move).'], ['上中切牙之间的中线（不动）。'], INK),
             (4, ['Midline between the lower central incisors:', 'sideways movement is measured between', 'the two midlines.'], ['下中切牙之间的中线：侧方运动在上下两条中线之间测量。'], GLI),
             (5, ['Right lateral pterygoid: pulls the right', 'condyle forward and medially.'], ['右侧翼外肌：把右侧髁突拉向前内方。'], LP_C),
             (6, ['Right medial pterygoid: works with the right', 'lateral pterygoid to move the chin to the left.'], ['右侧翼内肌：与右侧翼外肌一起使颏部移向左侧。'], MP_C)]
    ys = [y, y]
    for i, (n, en, zh, c) in enumerate(items):
        col = i % 2
        ys[col] = keyp(f, 40 + col * 480, ys[col], n, en, zh, c, 13)
    f.h = max(ys) + 186
    T.note(f, 40, max(ys) + 20, ['Dashed: start position. The turn is drawn larger than in life so that it shows.',
                                 'Turning about the centre of the left condyle moves the right condyle almost straight forward,',
                                 'so the medial part of its glide is small here; the chapter gives the path as forward and medially (3.1).'],
           ['虚线：起始位置。转动画得比实际大，以便看清。',
            '绕左侧髁突中心转动时，右侧髁突几乎是直向前移，',
            '所以图中它向内侧的分量很小；章节把它的路径描述为向前内侧（3.1）。'])
    return refoot(f.save('侧方运动-上面观'), 'Outlines projected from the 3D model; muscles shown as arrows of pull.',
                  '轮廓由 3D 模型投影；肌肉以拉力箭头表示。')


# ------------------------------------------------------------------ chapter 01: the mouth from the front
SKIN_F, SKIN_E = T.SKIN_F, T.SKIN       # skin fill and edge (the chapter's figures)
LIP, LIP_E = '#d9a39a', '#a8675d'
CAV = '#5b2d2b'                          # inside of the mouth
GUM = '#e3a49b'
TOOTH, TOOTH_E = '#fffdf6', '#8c8578'
RULER, RULER_E = '#fff6cf', '#a08a3c'
FING, FING_E = '#f1dcc6', '#9c7f63'       # the examiner's or patient's fingers
NAIL = '#f8ece2'
FRAME = '#d8cbb3'
# front view: (centre x, width, how far the edge sits above (upper) or below (lower) the central incisors' edge, canine?)
UPPER = [(-17.8, 6.8, 1.3, True), (-11.4, 6.4, 0.7, False), (-4.3, 8.6, 0.0, False), (4.3, 8.6, 0.0, False), (11.4, 6.4, 0.7, False), (17.8, 6.8, 1.3, True)]
LOWER = [(-12.9, 6.0, 0.9, True), (-7.9, 5.4, 0.3, False), (-2.7, 5.3, 0.0, False), (2.7, 5.3, 0.0, False), (7.9, 5.4, 0.3, False), (12.9, 6.0, 0.9, True)]


def tooth_d(P, x, w, e, L, s, canine):
    """Front outline of one crown: incisal edge at y = e (mm), cervical end at e + s * L (s = -1 upper, +1 lower)."""
    hw, hc, r = w / 2, w / 2 * 0.8, 0.9
    c = e + s * L
    if canine:
        pts = [P(x - hc, c), P(x - hw, e + s * 2.6), P(x - hw * 0.35, e + s * 0.5), P(x, e), P(x + hw * 0.35, e + s * 0.5), P(x + hw, e + s * 2.6), P(x + hc, c)]
        d = 'M%.1f,%.1f' % pts[0] + ''.join(' L%.1f,%.1f' % q for q in pts[1:])
    else:
        a, b, q0, q1, q2, q3 = P(x - hc, c), P(x - hw, e + s * 2 * r), P(x - hw, e), P(x - hw + r, e), P(x + hw - r, e), P(x + hw, e)
        b2, cc = P(x + hw, e + s * 2 * r), P(x + hc, c)
        d = ('M%.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f'
             % (*a, *b, *q0, *q1, *q2, *q3, *b2, *cc))
    m = P(x, c + s * 1.4)
    return d + ' Q%.1f,%.1f %.1f,%.1f Z' % (*m, *P(x - hc, c))


def mouth(f, ox, oy, k, gap, W=25.0, line_mm=None, box=None, shift=0.0):
    """Front view of the mouth (the patient faces you: the patient's right is on your left). Origin (ox, oy) =
    incisal edge of the upper central incisors; mm -> px with k. gap = lower incisal edge minus upper incisal edge
    in mm (negative: the upper incisors overlap the lower ones). line_mm: pencil line on the lower right central
    incisor, that many mm below its incisal edge. box = (x, y, w, h): the skin crop. Returns figure points."""
    P = lambda x, y: (ox + x * k, oy + y * k)
    up_b, lo_b = -8.5, gap + 7.5
    cy = (up_b + lo_b) / 2 + 0.6
    h = lo_b - up_b
    inner = [(-W, cy), (-0.82 * W, up_b + 0.36 * (cy - up_b)), (-0.5 * W, up_b + 0.5), (-0.16 * W, up_b - 0.3), (0, up_b + 0.4),
             (0.16 * W, up_b - 0.3), (0.5 * W, up_b + 0.5), (0.82 * W, up_b + 0.36 * (cy - up_b)), (W, cy),
             (0.8 * W, lo_b - 0.3 * (lo_b - cy)), (0.45 * W, lo_b - 0.4), (0, lo_b), (-0.45 * W, lo_b - 0.4), (-0.8 * W, lo_b - 0.3 * (lo_b - cy))]
    t_up, t_lo = 7.0, 9.0
    # lower jaw moved sideways by `shift` mm (negative: toward the patient's right, your left)
    inner = inner[:9] + [(x + shift * (1 - abs(x) / W * 0.5), y) for x, y in inner[9:]]
    outer = [(-W - 3.5, cy), (-0.82 * W, up_b - t_up * 0.55 + 0.25 * (cy - up_b)), (-0.45 * W, up_b - t_up), (-0.13 * W, up_b - t_up - 0.6), (0, up_b - t_up + 0.9),
             (0.13 * W, up_b - t_up - 0.6), (0.45 * W, up_b - t_up), (0.82 * W, up_b - t_up * 0.55 + 0.25 * (cy - up_b)), (W + 3.5, cy),
             (0.78 * W, lo_b + t_lo * 0.6 - 0.15 * (lo_b - cy)), (0.4 * W, lo_b + t_lo), (0, lo_b + t_lo + 0.5), (-0.4 * W, lo_b + t_lo), (-0.78 * W, lo_b + t_lo * 0.6 - 0.15 * (lo_b - cy))]
    outer = outer[:9] + [(x + shift * (1 - abs(x) / W * 0.5), y) for x, y in outer[9:]]
    if box:
        f.raw(f'<rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" rx="10" fill="{SKIN_F}" stroke="{FRAME}" stroke-width="1.4"/>')
        T.clip_begin(f, box[0] + 1, box[1] + 1, box[2] - 2, box[3] - 2)
    f.path(T.blob([P(*q) for q in outer], 0.55), LIP_E, 1.6, LIP, rough=False)
    ap = T.blob([P(*q) for q in inner], 0.55)
    f.path(ap, 'none', 0, CAV, rough=False)
    cid = f.id('mouth' + str(len(f.p)))
    f.raw(f'<clipPath id="{cid}"><path d="{ap}"/></clipPath><g clip-path="url(#{cid})">')
    # gums: a band under the upper lip and above the lower lip
    f.raw(f'<rect x="{P(-W, 0)[0]:.1f}" y="{P(0, up_b - 3)[1]:.1f}" width="{2 * W * k:.1f}" height="{5.6 * k:.1f}" fill="{GUM}"/>')
    f.raw(f'<rect x="{P(-W, 0)[0]:.1f}" y="{P(0, lo_b - 2.6)[1]:.1f}" width="{2 * W * k:.1f}" height="{6 * k:.1f}" fill="{GUM}"/>')
    lower = [tooth_d(P, x + shift, w, gap + o, 10.0, 1, c) for x, w, o, c in LOWER]
    upper = [tooth_d(P, x, w, -o, 11.0, -1, c) for x, w, o, c in UPPER]
    for d in lower + upper:
        f.raw(f'<path d="{d}" fill="{TOOTH}" stroke="{TOOTH_E}" stroke-width="1.2" stroke-linejoin="round"/>')
    pts = {}
    if line_mm is not None:
        x, w = LOWER[2][0] + shift, LOWER[2][1]
        a, b = P(x - w / 2 + 0.3, gap + line_mm), P(x + w / 2 - 0.3, gap + line_mm)
        if gap < 0:   # teeth together: the line sits right at the upper incisal edge, so draw it just visible below it
            a, b = P(x - w / 2 + 0.3, gap + line_mm + 0.15), P(x + w / 2 - 0.3, gap + line_mm + 0.15)
        f.raw(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#3b3b3b" stroke-width="2.2" stroke-linecap="round"/>')
        pts['line'] = ((a[0] + b[0]) / 2, a[1])
    f.end()
    f.path(ap, LIP_E, 1.4, 'none', rough=False)
    if box:
        f.end()
    pts.update({'ur': P(UPPER[2][0], 0), 'lr': P(LOWER[2][0] + shift, gap), 'mid_up': P(0, 0), 'mid_lo': P(shift, gap),
                'corner_l': P(-W - 3.5, cy), 'corner_r': P(W + 3.5, cy), 'lip_lo': P(0, lo_b + t_lo), 'lip_up': P(0, up_b - t_up)})
    return pts


def ruler_v(f, x, y0, k, n, zero='bottom', w=26, label_every=5, hi=None):
    """Vertical mm ruler, zero end at y0, n mm long, ticks every mm (k px per mm), its left edge at x."""
    s = -1 if zero == 'bottom' else 1
    y1 = y0 + s * n * k
    top, h = min(y0, y1), abs(y1 - y0)
    f.raw(f'<rect x="{x:.1f}" y="{top:.1f}" width="{w}" height="{h:.1f}" fill="{RULER}" fill-opacity=".93" stroke="{RULER_E}" stroke-width="1.3"/>')
    for i in range(n + 1):
        yy = y0 + s * i * k
        L = 10 if i % label_every == 0 else 6
        f.raw(f'<line x1="{x:.1f}" y1="{yy:.1f}" x2="{x + L:.1f}" y2="{yy:.1f}" stroke="{RULER_E}" stroke-width="1"/>')
        if i % label_every == 0 and 0 < i < n:
            f.text(x + w - 4, yy + 4, str(i), 10, '#7a6a2c', 'end', '700')
    if hi is not None:
        yy = y0 + s * hi * k
        f.raw(f'<line x1="{x - 4:.1f}" y1="{yy:.1f}" x2="{x + w + 4:.1f}" y2="{yy:.1f}" stroke="{GLI}" stroke-width="2.2"/>')


def dim_v(f, x, ya, yb, col=GLI, text=None, side='right', size=14, tick=8):
    """Vertical dimension line with end ticks and arrowheads."""
    f.raw(f'<line x1="{x - tick:.1f}" y1="{ya:.1f}" x2="{x + tick:.1f}" y2="{ya:.1f}" stroke="{col}" stroke-width="1.6"/>'
          f'<line x1="{x - tick:.1f}" y1="{yb:.1f}" x2="{x + tick:.1f}" y2="{yb:.1f}" stroke="{col}" stroke-width="1.6"/>')
    m = (ya + yb) / 2
    f.arrow(f'M{x:.1f},{m:.1f} L{x:.1f},{ya + 2:.1f}', col, 2, rough=False)
    f.arrow(f'M{x:.1f},{m:.1f} L{x:.1f},{yb - 2:.1f}', col, 2, rough=False)
    if text:
        f.text(x + (12 if side == 'right' else -12), m + 5, text, size, col, 'start' if side == 'right' else 'end', '700')


def finger(f, a, b, r, fill=FING, edge=FING_E, nail_at_b=True, nail_side=1, op=None):
    """A finger as a capsule from a (base) to b (tip), radius r, with a nail near the tip on one side."""
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    nx, ny = -math.sin(ang), math.cos(ang)
    p1 = (a[0] + nx * r, a[1] + ny * r); p2 = (b[0] + nx * r, b[1] + ny * r)
    p3 = (b[0] - nx * r, b[1] - ny * r); p4 = (a[0] - nx * r, a[1] - ny * r)
    d = (f'M{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} A{r:.1f},{r:.1f} 0 0 0 {p3[0]:.1f},{p3[1]:.1f} '
         f'L{p4[0]:.1f},{p4[1]:.1f}')
    o = f' opacity="{op}"' if op is not None else ''
    f.raw(f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="1.5" stroke-linejoin="round"{o}/>')
    if nail_at_b:
        ux, uy = math.cos(ang), math.sin(ang)
        c = (b[0] - ux * r * 0.9 + nx * r * 0.35 * nail_side, b[1] - uy * r * 0.9 + ny * r * 0.35 * nail_side)
        f.raw(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{r * 0.95:.1f}" ry="{r * 0.5:.1f}" transform="rotate({math.degrees(ang):.1f} {c[0]:.1f} {c[1]:.1f})" '
              f'fill="{NAIL}" stroke="{edge}" stroke-width="1"{o}/>')


def panel(f, x, y, en, zh, col=INK):
    f.bi(x, y, en, zh, 17, col, 'start', '700', gap=21, zsize=14)


def cardn(f, x, y, w, n, en, zh, col=NUM, size=13):
    """Numbered note with wrapped English and Chinese (no box); returns the next y."""
    le, lz = T.wrap(en, int((w - 30) / (size * 0.5))), T.wrap(zh, int((w - 30) / (size * 0.98)))
    for L in (le, lz):
        for i in range(len(L) - 1, 0, -1):
            if len(L[i].strip()) <= 2 and all(not ch.isalnum() for ch in L[i].strip()):
                L[i - 1] += L[i].strip(); del L[i]
        for i in range(1, len(L)):                       # no closing punctuation at a line start; keep 'r = 0.75' together
            t = L[i].lstrip()
            while L[i - 1].rstrip() and L[i - 1].rstrip()[-1] in '（「『':   # no opening bracket at a line end
                p = L[i - 1].rstrip(); L[i - 1], t = p[:-1], p[-1] + t
            while t and t[0] in '。，；：、）」』！？':
                L[i - 1] += t[0]; t = t[1:].lstrip()
            if t.startswith('='):
                head, _, tail = L[i - 1].rpartition(' ')
                if head: L[i - 1], t = head, tail + ' ' + t
            L[i] = t
        L[:] = [ln for ln in L if ln.strip()]
    if len(lz) > 1 and len(lz[-1].strip()) <= 3:          # no 1- to 3-character orphan at the end of the Chinese
        k = 4
        while k < len(lz[-2]) and (lz[-2][-k] in '。，；：、）」』！？'
                                   or (lz[-2][-k].isascii() and lz[-2][-k].isalnum() and lz[-2][-k - 1].isascii() and lz[-2][-k - 1].isalnum())
                                   or lz[-2][-k - 1] in '（「『'):
            k += 1                                        # never split a Latin word or leave an opening bracket behind
        lz[-1] = lz[-2][-k:] + lz[-1].strip(); lz[-2] = lz[-2][:-k]
    for L in (le, lz):                                    # a dagger mark goes with the words after it
        for i in range(len(L) - 1):
            if L[i].rstrip().endswith('†'):
                L[i] = L[i].rstrip()[:-1].rstrip(); L[i + 1] = '† ' + L[i + 1].lstrip()
    if n is not None:
        f.circle(x + 10, y - 5, 10, col, '#fff', 1.6)
        f.text(x + 10, y - 1, str(n), 11, '#fff', 'middle', '700')
    xx = x + (28 if n is not None else 0)
    for ln in le:
        f.text(xx, y, ln, size, INK, 'start', '600'); y += size + 5
    y += 2
    for ln in lz:
        f.text(xx, y, ln, size - 1, ZH, 'start', '400', 'zh-CN'); y += size + 4
    return y + 12


def section_fingers(f, ox, oy, k, gap):
    """Midline section (front to the right) through the lips and central incisors with three fingers stacked
    between the teeth. Origin = incisal edge of the upper incisor; mm -> px with k; gap = interincisal distance (mm)."""
    P = lambda x, y: (ox + x * k, oy + y * k)

    def rot(pts, ang):
        a = math.radians(ang)
        return [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    poly = lambda pts: 'M' + ' L'.join('%.1f,%.1f' % P(*q) for q in pts) + ' Z'
    # tissue in section: upper lip and upper jaw above the fingers, lower lip and chin below; the mouth behind is dark
    f.raw(f'<path d="{poly([(-60, -0.3), (-60, gap + 0.3), (-4, gap + 0.3), (-4, -0.3)])}" fill="{CAV}"/>')
    up_face = [(-60, -45), (11.5, -45), (12.5, -24), (14.6, -10), (13.6, -3.5), (10, -0.3), (-60, -0.3)]
    lo_face = [(-60, gap + 0.3), (9.5, gap + 0.3), (13.4, gap + 4.5), (12.4, gap + 10), (10, gap + 13.5), (13.4, gap + 23), (12.5, gap + 45), (-60, gap + 45)]
    sm = lambda pts: T.curve([P(*q) for q in pts], 0.45)
    CUT = '#efdcc6'      # cut surface of the soft tissue
    f.path(sm(up_face[1:6]) + ' L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' % (*P(*up_face[6]), *P(*up_face[0]), *P(*up_face[1])), SKIN_E, 1.5, CUT, rough=False)
    f.path(sm(lo_face[1:7]) + ' L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' % (*P(*lo_face[7]), *P(*lo_face[0]), *P(*lo_face[1])), SKIN_E, 1.5, CUT, rough=False)
    # red of the lips (front and lower edge of the upper lip, front and upper edge of the lower lip) and the gums
    f.path(sm([(14.55, -9), (14.4, -6.5), (13.6, -3.5), (10, -0.3), (5, -0.3)]) + ' L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Z' % (*P(5, -3.2), *P(11.5, -4), *P(14.55, -9)), LIP_E, 1.1, LIP, rough=False)
    f.path(sm([(4.5, gap + 0.3), (9.5, gap + 0.3), (13.4, gap + 4.5), (12.8, gap + 8.5)]) + ' Q%.1f,%.1f %.1f,%.1f Z' % (*P(9, gap + 4), *P(4.5, gap + 3.4)), LIP_E, 1.1, LIP, rough=False)
    f.path(T.blob([P(-5.5, -8.0), P(4.4, -9.4), P(5.2, -20), P(4.2, -30), P(-5.5, -30)], 0.3), '#c98e86', 1.0, GUM, rough=False)
    f.path(T.blob([P(-12.5, gap + 8.6), P(-1.6, gap + 9.2), P(-4.6, gap + 20), P(-7.4, gap + 30), P(-17.5, gap + 30)], 0.3), '#c98e86', 1.0, GUM, rough=False)
    # central incisors in section (crown and root), proclined
    up = rot([(0.9, 0), (2.5, -4.5), (3.4, -10.5), (2.6, -18), (0.6, -23.5), (-1.2, -23.5), (-2.8, -17), (-3.6, -10.5), (-3.2, -7.6), (-1.4, -3.6), (-0.4, 0)], -18)
    lo = rot([(0.6, 0), (2.4, 4.5), (2.9, 9.5), (2.2, 16), (0.4, 21), (-1.0, 21), (-2.6, 15), (-3.0, 9.5), (-2.2, 5.0), (-0.5, 0)], 22)   # proclined: incisal edge in front of the root
    lo = [(x - 1.4, y + gap) for x, y in lo]
    for pts in (up, lo):
        f.path(poly(pts), TOOTH_E, 1.3, TOOTH, rough=False)
    # three fingers stacked: index on top, middle, ring; tips inside the mouth, the hand off to the right
    hgt = gap / 3
    out = {}
    for i, (nm, tip) in enumerate((('index', -17.0), ('middle', -20.0), ('ring', -17.5))):
        y0, y1 = i * hgt + 0.2, (i + 1) * hgt - 0.2
        a, b = P(tip, y0), P(80, y1)
        rr = (b[1] - a[1]) / 2
        f.raw(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" rx="{rr:.1f}" fill="{FING}" stroke="{FING_E}" stroke-width="1.4"/>')
        for cxm, op in ((1.0, 1.0), (27.0, 0.7)):     # distal and proximal interphalangeal creases
            cx = P(cxm, 0)[0]
            f.raw(f'<path d="M{cx:.1f},{a[1] + 4:.1f} q 5,{(b[1] - a[1]) / 2 - 4:.1f} 0,{b[1] - a[1] - 8:.1f}" fill="none" stroke="{FING_E}" stroke-width="1.2" opacity="{op}"/>')
        out[nm] = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    out.update({'up': P(0, 0), 'lo': P(-1.4, gap), 'dip': P(1.0, gap / 2)})
    return out


def fig01():
    f = Fig('01', 1000, 1900, 'Measuring mouth opening, step by step', '张口度的测量步骤')
    f.bi(40, 122, "DC/TMD examiner protocol, steps E2 and E4. Front views: the patient's right is on your left.",
         'DC/TMD 检查者手册第 E2、E4 步。正面图：患者的右侧在你的左侧。', 14, ZH, 'start', '400')
    k = 7.0
    # ---- A: vertical incisal overlap
    panel(f, 40, 178, 'A. First, the vertical incisal overlap (E2)', 'A. 先量切牙垂直覆盖（E2）')
    oy = 222 + 15.5 * k + 14
    pa = mouth(f, 255, oy, k, -3.0, W=22, line_mm=3.0, box=(40, 222, 430, 286))
    pb = mouth(f, 745, oy, k, 5.0, W=22, line_mm=3.0, box=(530, 222, 430, 286))
    xr = 745 + (-5.6) * k - 26      # ruler beside the lower right central incisor: zero end at the line
    ruler_v(f, xr, pb['line'][1], k, 13, 'bottom', 26, 5, hi=3)
    tag(f, 120, 470, 1, (pa['line'][0] - 6, pa['line'][1] + 1))
    tag(f, 610, 482, 2, (xr + 4, pb['line'][1]))
    tag(f, 880, 470, 3, (pb['lr'][0] + 6, pb['lr'][1] + 1))
    y = 542
    y1 = cardn(f, 40, y, 430, 1, 'Back teeth together: pencil a horizontal line on the lower reference incisor where the upper incisal edge overlaps it.',
               '后牙完全咬合：在下颌参照切牙上，沿上切牙切缘覆盖处画一条水平铅笔线。')
    y2 = cardn(f, 530, y, 430, 2, 'Open a little: zero end of the ruler next to the line.', '稍张口：尺子的零端对准铅笔线。')
    y2 = cardn(f, 530, y2, 430, 3, 'Read at the lower incisal edge: the vertical overlap, here 3 mm. An open bite is recorded as a negative value.',
               '在下切牙切缘处读数：即垂直覆盖，这里是 3 mm。开咬合记为负值。')
    y = max(y1, y2) + 18
    # ---- B: three openings
    panel(f, 40, y, 'B. Three openings, each measured between the incisal edges (E4)', 'B. 三次张口，均在切牙切缘之间测量（E4）')
    kb = 4.4
    by = y + 44
    ob = (255, by + 26 + 16 * kb)
    pm = mouth(f, ob[0], ob[1], kb, 41.0, W=27, box=(40, by, 430, 360))
    xd = ob[0] - 4.3 * kb - 70
    dim_v(f, xd, pm['ur'][1], pm['lr'][1], GLI, None)
    for yy_ in (pm['ur'][1], pm['lr'][1]):
        f.raw(f'<line x1="{xd - 8:.1f}" y1="{yy_:.1f}" x2="{pm["ur"][0]:.1f}" y2="{yy_:.1f}" stroke="{GLI}" stroke-width="1.1" stroke-dasharray="3 3"/>')
    f.bi(50, (pm['ur'][1] + pm['lr'][1]) / 2 + 2, '41 mm', 'example 举例', 15, GLI, 'start', '700', gap=18, zsize=11)
    yy = by + 18
    yy = cardn(f, 510, yy, 450, 1, "Pain-free opening (E4A): 'open as wide as you can without feeling any pain'; if the patient already has pain, 'as wide as you can without increasing the pain you have now'.",
               '无痛张口（E4A）：“在不感到任何疼痛的情况下尽量张大”；如果患者此时已经在痛，则说“在不加重现有疼痛的情况下尽量张大”。')
    yy = cardn(f, 510, yy, 450, 2, "Maximum unassisted opening (E4B): 'open as wide as you can, even if it is painful'. Then ask about pain: where, and is it familiar?",
               '最大主动张口（E4B）：“尽量张大，即使会痛”。随后询问疼痛：在哪里？是不是熟悉的疼痛？')
    yy = cardn(f, 510, yy, 450, 3, 'Maximum assisted opening (E4C): the examiner stretches the mouth further (panel C).',
               '最大被动张口（E4C）：检查者把嘴再撑大一些（见 C 图）。')
    yy = cardn(f, 510, yy, 450, None, 'Each value is the distance between the incisal edges plus the vertical overlap, rounded down to a whole millimetre: here 41\u00a0+\u00a03\u00a0=\u00a044\u00a0mm.',
               '每个数值 = 切缘间距离 + 垂直覆盖，向下取整到毫米：这里是 41 + 3 = 44 mm。', GREY)
    y = max(by + 360, yy) + 40
    # ---- C: the scissor grip
    panel(f, 40, y, 'C. Maximum assisted opening: the scissor grip (E4C)', 'C. 最大被动张口：剪刀式手法（E4C）')
    cy0 = y + 44
    oc = (235, cy0 + 26 + 16 * kb)
    pc = mouth(f, oc[0], oc[1], kb, 44.0, W=27, box=(40, cy0, 430, 380))
    T.clip_begin(f, 41, cy0 + 1, 428, 378)
    # the examiner's right hand comes in from your right: the thumb pad pushes the upper central incisors up, the
    # index finger crosses over the thumb and pushes the lower central incisors down
    rt, ri = 34, 29
    ut = (pc['mid_up'][0] + 8, pc['mid_up'][1] + rt + 2)
    lt = (pc['mid_lo'][0] + 14, pc['mid_lo'][1] - ri - 2)
    tb, ib = (oc[0] + 200, oc[1] + 205), (oc[0] + 205, oc[1] - 15)   # bases of thumb and index finger
    f.path(T.blob([(tb[0] - 10, tb[1] + 30), (ib[0] - 6, ib[1] - 34), (ib[0] + 120, ib[1] - 60), (tb[0] + 150, (tb[1] + ib[1]) / 2), (tb[0] + 110, tb[1] + 70)], 0.5),
           FING_E, 1.5, FING, rough=False)                           # the hand, mostly off to your right
    finger(f, tb, ut, rt, nail_side=-1)
    finger(f, ib, lt, ri, nail_side=1)
    f.end()
    f.arrow(f'M{ut[0] - rt - 22:.1f},{ut[1] - 4:.1f} L{ut[0] - rt - 22:.1f},{ut[1] - 46:.1f}', GLI, 3.2, rough=False)
    f.arrow(f'M{lt[0] - ri - 30:.1f},{lt[1] + 4:.1f} L{lt[0] - ri - 30:.1f},{lt[1] + 46:.1f}', GLI, 3.2, rough=False)
    tag(f, 440, cy0 + 40, 'I', (ib[0] - 20, ib[1] + 22), INK)
    tag(f, 440, cy0 + 352, 'T', (tb[0] - 26, tb[1] - 22), INK)
    yy = cy0 + 18
    yy = cardn(f, 510, yy, 450, 1, 'Before: ask permission to stretch the mouth further, and tell the patient to raise a hand if they want you to stop.',
               '开始前：征得同意再把嘴撑大一些，并告诉患者想停就举手。')
    yy = cardn(f, 510, yy, 450, 2, "The patient opens as wide as possible. Thumb (T) on the upper central incisors, index finger (I) crossed over to the lower central incisors; push the mouth further open with moderate pressure (arrows).",
               '患者尽量张大。拇指（T）放在上中切牙上，食指（I）交叉到下中切牙上；用中等力度把嘴再推开（箭头）。')
    yy = cardn(f, 510, yy, 450, 3, 'Measure as in B. The value must be at least the maximum unassisted value. Record whether the patient stopped you (E4D).',
               '按 B 的方法测量。数值至少等于最大主动张口。记录患者是否举手叫停（E4D）。')
    y = max(cy0 + 380, yy) + 40
    # ---- D: three-finger screen
    panel(f, 40, y, 'D. Quick screen: three fingers (chapter 3.4)', 'D. 快速筛查：三指法（章节 3.4）')
    dy0 = y + 44
    kd = 3.5
    f.raw(f'<rect x="40" y="{dy0}" width="430" height="390" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    T.clip_begin(f, 41, dy0 + 1, 428, 388)
    pd = section_fingers(f, 210, dy0 + 34 * kd + 8, kd, 50.0)
    f.end()
    f.bi(458, dy0 + 364, 'Midline section, front to the right', '正中矢状切面，右侧为前方', 12, GREY, 'end', '400', gap=15, zsize=11)
    f.bi(54, dy0 + 30, 'Upper central incisor', '上中切牙', 12, INK, 'start', '600', gap=15, zsize=11)
    f.leader(150, dy0 + 50, pd['up'][0] - 10, pd['up'][1] - 30, '#555')
    f.bi(54, dy0 + 317, 'Lower central incisor', '下中切牙', 12, INK, 'start', '600', gap=15, zsize=11)   # above the lower gum
    f.leader(180, dy0 + 313, pd['lo'][0] - 7, pd['lo'][1] + 17, '#555')
    tag(f, 440, dy0 + 140, 1, pd['index'], INK)
    tag(f, 440, dy0 + 205, 2, pd['middle'], INK)
    tag(f, 440, dy0 + 270, 3, pd['ring'], INK)
    yy = dy0 + 18
    yy = cardn(f, 510, yy, 450, None, "The patient's own index (1), middle (2) and ring (3) fingers, stacked between the central incisors. Zawawi and colleagues recorded whether the three fingers, held vertically, would fit between the upper and lower central incisors as far as the first distal interphalangeal creases (the creases nearest the tip), and measured the width of the three fingers with a Boley gauge; the paper does not say where on the fingers.",
               '患者自己的食指（1）、中指（2）和无名指（3）叠放在上下中切牙之间。Zawawi 等记录受试者能否把三指竖着放进上下中切牙之间、深至第一道远侧指间关节横纹（离指尖最近的横纹），并用 Boley 卡尺测量三指的宽度；论文没有说明在手指的哪个位置测量。')
    yy = cardn(f, 510, yy, 450, None, 'In 140 dental students the width of three fingers correlated with the measured maximum opening (r = 0.75, right hand). The study gives no sensitivity or specificity for finding limited opening.',
               '在 140 名牙科学生中，三指宽度与测得的最大张口度相关（右手 r = 0.75）。该研究没有给出发现张口受限的敏感度或特异度。', GREY)
    f.h = max(dy0 + 390, yy) + 90
    return refoot(f.save('张口度测量步骤'), 'Teeth and fingers not to scale. Sources: DC/TMD examiner protocol (2013); Zawawi 2003.',
                  '牙和手指未按比例。来源：DC/TMD 检查者手册（2013）；Zawawi 2003。')


def lower_face(f, ox, oy, k, gap, shift=0.0):
    """Front view of the lower face around an open mouth (origin = upper incisal edge, mm -> px with k): cheeks,
    jaw and chin (moved down by the opening and sideways by `shift`), nose and nasolabial folds."""
    P = lambda x, y: (ox + x * k, oy + y * k)
    ch = gap + 36                       # chin moves down with the opening
    pts = [(-66, -70), (-64, -30), (-60, 0), (-56 + shift * 0.3, ch - 34), (-44 + shift * 0.6, ch - 12), (-22 + shift, ch + 2), (shift, ch + 5),
           (22 + shift, ch + 2), (44 + shift * 0.6, ch - 12), (56 + shift * 0.3, ch - 34), (60, 0), (64, -30), (66, -70)]
    f.path(T.curve([P(*q) for q in pts], 0.5) + ' Z', SKIN_E, 1.6, SKIN_F, rough=False)
    # nose: tip, wings and nostrils
    f.path(T.curve([P(-13, -27), P(-16, -22), P(-11, -18.5), P(-5, -19.5), P(0, -18), P(5, -19.5), P(11, -18.5), P(16, -22), P(13, -27)]), SKIN_E, 1.5, rough=False)
    for sx in (-1, 1):
        f.raw(f'<ellipse cx="{P(sx * 5.5, -21)[0]:.1f}" cy="{P(0, -21)[1]:.1f}" rx="{3.4 * k:.1f}" ry="{1.5 * k:.1f}" fill="#8a6a5a" opacity=".55"/>')
        f.path(T.curve([P(sx * 17, -24), P(sx * 27, -12), P(sx * 31, 4)]), SKIN_E, 1.2, op=0.7, rough=False)
    f.path(T.curve([P(-4, -18), P(-3.5, -12), P(0, -11), P(3.5, -12), P(4, -18)]), SKIN_E, 1.0, op=0.5, rough=False)   # philtrum
    return {'chin': P(shift, ch + 5)}


def path_chart(f, x0, y0, w, h, kind, side=-1):
    """One opening-path record: the lower midline's sideways position (x, mm) against opening (y, closed at the top).
    kind: 'straight', 'corrected' or 'uncorrected'; side -1 = toward the patient's right (your left)."""
    kx, ky = 16.0, h / 44.0
    cx = x0 + w / 2
    X = lambda mm: cx + mm * kx
    Y = lambda o: y0 + o * ky
    f.raw(f'<rect x="{X(-2):.1f}" y="{y0:.1f}" width="{4 * kx:.1f}" height="{h:.1f}" fill="#dfe9d6" opacity=".8"/>')
    f.raw(f'<line x1="{cx:.1f}" y1="{y0 - 10:.1f}" x2="{cx:.1f}" y2="{y0 + h + 8:.1f}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    for mm in (-6, -4, -2, 2, 4, 6):
        f.raw(f'<line x1="{X(mm):.1f}" y1="{y0 + h + 4:.1f}" x2="{X(mm):.1f}" y2="{y0 + h + 10:.1f}" stroke="{GREY}" stroke-width="1"/>')
    f.text(X(-2), y0 + h + 26, '2', 11, GREY, 'middle', '400'); f.text(X(2), y0 + h + 26, '2', 11, GREY, 'middle', '400')
    f.text(X(-6), y0 + h + 26, '6 mm', 11, GREY, 'middle', '400')
    if kind == 'straight':
        pts = [(0, 0), (0.6, 10), (-0.5, 20), (0.8, 30), (0.3, 40), (0.2, 44)]
    elif kind == 'corrected':
        pts = [(0, 0), (side * 1.6, 6), (side * 4.0, 13), (side * 4.4, 17), (side * 2.0, 26), (side * 0.5, 36), (0, 44)]
    else:
        pts = [(0, 0), (side * 1.0, 8), (side * 2.4, 18), (side * 3.8, 30), (side * 4.8, 40), (side * 5.0, 44)]
    col = {'straight': GREEN, 'corrected': BLUE, 'uncorrected': RED}[kind]
    q = [(X(a), Y(b)) for a, b in pts]
    f.arrow(T.curve(q, 0.5), col, 3.2, rough=False)
    return q[-1]


def fig02():
    f = Fig('02', 1000, 1500, 'Watching the opening path', '观察张口轨迹')
    f.bi(40, 122, "DC/TMD examiner protocol, step E3. Front views: the patient's right is on your left.",
         'DC/TMD 检查者手册第 E3 步。正面图：患者的右侧在你的左侧。', 14, ZH, 'start', '400')
    # ---- A: how to watch
    panel(f, 40, 178, 'A. How to watch', 'A. 怎么看')
    k = 3.3
    bx, by, bw, bh = 40, 222, 430, 420
    f.raw(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    T.clip_begin(f, bx + 1, by + 1, bw - 2, bh - 2)
    ox, oy = bx + bw / 2, by + 52 * k
    gap = 34.0
    lf = lower_face(f, ox, oy, k, gap, shift=0.0)
    pm = mouth(f, ox, oy, k, gap, W=24)
    # ruler held vertically, its straight edge on the upper midline
    f.raw(f'<rect x="{ox:.1f}" y="{oy - 15 * k:.1f}" width="{7 * k:.1f}" height="{(gap + 36) * k:.1f}" fill="{RULER}" fill-opacity=".55" stroke="{RULER_E}" stroke-width="1.3"/>')
    for i in range(0, int(gap + 36), 2):
        yy = oy - 15 * k + i * k
        f.raw(f'<line x1="{ox + 7 * k:.1f}" y1="{yy:.1f}" x2="{ox + 7 * k - (8 if i % 10 == 0 else 4):.1f}" y2="{yy:.1f}" stroke="{RULER_E}" stroke-width=".9" opacity=".8"/>')
    f.circle(*pm['mid_lo'], 5, RED, '#fff', 1.6)
    f.end()
    tag(f, 96, 300, 1, (ox - 1, oy - 12 * k))
    tag(f, 96, 560, 2, (pm['mid_lo'][0] - 6, pm['mid_lo'][1] + 2), RED)
    yy = 250
    yy = cardn(f, 510, yy, 450, None, 'Stand or sit directly in front. The patient starts with the back teeth together and opens slowly three times; 2 to 3 seconds from closed to fully open is enough.',
               '站或坐在患者正前方。患者从后牙咬合开始，缓慢张口三次；从闭口到完全张开 2～3 秒即可。')
    yy = cardn(f, 510, yy, 450, 1, 'A vertical reference: the midline between the upper central incisors, a vertical pencil mark on the incisors, or the straight edge of a millimetre ruler held vertically (drawn here).',
               '一条竖直参照线：上中切牙之间的中线、切牙上画的竖直铅笔线，或竖直拿着的毫米尺的直边（图中所画）。')
    yy = cardn(f, 510, yy, 450, 2, 'Watch the midline of the lower incisors against it: does it leave the line by more than 2 mm, and is it back on the line at full opening?',
               '看下切牙中线相对参照线的位置：偏离是否超过 2 mm？完全张开时是否回到参照线上？', RED)
    yy = cardn(f, 510, yy, 450, None, 'Extra openings are allowed to check what you saw.', '需要确认时可以多做几次张口。', GREY)
    # ---- B: three records
    y = max(by + bh, yy) + 50
    panel(f, 40, y, 'B. What to record: the lower midline from closed (top) to full opening (bottom)', 'B. 记录什么：下切牙中线从闭口（上）到完全张开（下）的轨迹')
    f.bi(40, y + 46, 'Dashed: the vertical reference. Green band: within 2 mm of it.', '虚线：竖直参照线。绿色带：距参照线 2 mm 以内。', 13, GREY, 'start', '400', gap=17, zsize=12)
    cy0 = y + 110
    cols = [('straight', GREEN, 'Straight', '直线', 'Stays within 2 mm (or no deviation seen).', '始终在 2 mm 以内（或看不到偏移）。'),
            ('corrected', BLUE, 'Corrected deviation', '偏移后回正', 'Leaves by more than 2 mm to one or both sides, then is back on the midline by full unassisted opening.', '向一侧或两侧偏离超过 2 mm，到最大主动张口时已回到中线。'),
            ('uncorrected', RED, 'Uncorrected deviation', '偏移未回正', 'Still more than 2 mm off the midline at full unassisted opening; record right or left (here the patient\'s right).', '最大主动张口时仍偏离中线超过 2 mm；记下偏向右或左（这里偏向患者右侧）。')]
    ys = []
    for i, (kind, col, en, zh, den, dzh) in enumerate(cols):
        x0 = 40 + i * 310
        f.bi(x0, cy0, en, zh, 15, col, 'start', '700', gap=19, zsize=13)
        path_chart(f, x0 + 20, cy0 + 50, 250, 260, kind)
        f.text(x0 + 20, cy0 + 50 + 260 + 46, "patient's right", 11, GREY, 'start', '400')
        f.text(x0 + 270, cy0 + 50 + 260 + 46, 'left', 11, GREY, 'end', '400')
        f.text(x0 + 20, cy0 + 50 + 260 + 62, '患者右侧', 11, ZH, 'start', '400', 'zh-CN')
        f.text(x0 + 270, cy0 + 50 + 260 + 62, '左侧', 11, ZH, 'end', '400', 'zh-CN')
        ys.append(cardn(f, x0, cy0 + 50 + 260 + 96, 290, None, den, dzh, col, 13))
    y = max(ys) + 14
    y = cardn(f, 40, y, 920, None, 'If you are not sure, or a small deviation is not the same on every opening, record straight. The protocol made this a supplemental item: it is hard to judge reliably and rarely decides a diagnosis.',
              '拿不准，或偏移很小且每次不一样时，记为直线。手册把这一项列为补充项目：难以可靠判断，也很少决定诊断。', GREY)
    f.h = y + 70
    return refoot(f.save('张口轨迹观察'), 'The paths are examples, not measurements. Source: DC/TMD examiner protocol (2013), E3.',
                  '轨迹为示例，不是测量值。来源：DC/TMD 检查者手册（2013）E3。')


# ------------------------------------------------------------------ figure 03: palpating the joint
POLE = (0.0118, -1.5738)        # lateral pole of the right condyle in the lateral outlines (just in front of the tragus)


def side_head(f, box, cx, cy, scale, bones_op=0.38):
    """Right side of the head around the joint (face to the right): skin, the bones seen faintly through it, the ear."""
    T.clip_begin(f, box[0] + 1, box[1] + 1, box[2] - 2, box[3] - 2)
    f.raw(f'<rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" fill="#fcfaf4"/>')
    st = T.Stage(f, 'lat', POLE[0], POLE[1], cx, cy, scale)
    T.skin_lat(st)
    T.skull_lat(st, teeth=False, op=bones_op, calvaria=False, w=1.2)
    xt = st.P2(0.0101, 0)[0]                       # front edge of the tragus: the ear's fill stops here
    T.clip_begin(f, box[0], box[1], xt - box[0], box[3])
    st.shape('Auricular region', T.SKIN, '#f3e6d3', 1.2, rough=False, op=0.95, outer=True)
    f.end()
    T.ear_lat(st, op=0.95, region=False)
    return st


def fig03():
    f = Fig('03', 1000, 1800, 'Palpating the joint', '触诊颞下颌关节')
    f.bi(40, 122, 'A and B: right side of the head, face to the right; the bones are drawn faintly as if seen through the skin.',
         'A、B：头的右侧面，面部朝右；骨骼以淡线画出，如同透过皮肤看到。', 14, ZH, 'start', '400')
    box_a, box_b = (40, 222, 430, 360), (530, 222, 430, 360)
    panel(f, 40, 178, 'A. Lateral pole (E9a, 0.5 kg)', 'A. 外侧极（E9a，0.5 kg）')
    panel(f, 530, 178, 'B. Around the lateral pole (E9b, 1 kg)', 'B. 绕外侧极（E9b，1 kg）')
    sc = 3900
    for box in (box_a, box_b):
        f.raw(f'<rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    # A: index fingertip on the skin just in front of the tragus; the pole slides forward when the patient opens a little
    st = side_head(f, box_a, box_a[0] + 190, box_a[1] + 165, sc)
    pa = st.P2(*POLE)
    finger(f, (pa[0] + 60, pa[1] - 200), (pa[0] + 3, pa[1] - 4), 15, op=0.8, nail_side=1)
    f.end()
    f.circle(pa[0], pa[1], 6, GLI, '#fff', 1.6)
    f.arrow(f'M{pa[0] + 10:.1f},{pa[1] + 22:.1f} L{pa[0] + 46:.1f},{pa[1] + 32:.1f}', GLI, 3, rough=False)
    tag(f, box_a[0] + 60, box_a[1] + 320, 1, (pa[0] - 4, pa[1] + 4), GLI)
    tr = st.P2(0.0075, -1.5775)
    f.bi(box_a[0] + 16, box_a[1] + 30, 'Tragus', '耳屏', 13, INK, 'start', '700', gap=16, zsize=12)
    f.leader(box_a[0] + 66, box_a[1] + 26, tr[0] - 2, tr[1] - 4, '#555')
    tag(f, box_a[0] + 380, box_a[1] + 320, 2, (pa[0] + 34, pa[1] + 30), GLI)
    # B: the circling path over the top of the pole, 9 o'clock (behind) to 3 o'clock (in front), then all the way round
    st = side_head(f, box_b, box_b[0] + 190, box_b[1] + 165, sc)
    pb = st.P2(*POLE)
    f.end()
    # fact-check round 2 (PALP-01): the circle is centred on the pole; drawn larger than life, so its back overlies the tragus
    ecx, rx, ry = pb[0], 28, 28
    xt9, x3 = ecx - rx, ecx + rx                    # 9 o'clock behind the pole, 3 o'clock in front of it
    f.raw(f'<ellipse cx="{ecx:.1f}" cy="{pb[1]:.1f}" rx="{rx:.1f}" ry="{ry}" fill="none" stroke="{GLI}" stroke-width="2" stroke-dasharray="5 5"/>')
    f.arrow(f'M{xt9:.1f},{pb[1]:.1f} A{rx:.1f},{ry} 0 0 1 {x3 - 2:.1f},{pb[1] + 6:.1f}', GLI, 3.4, rough=False)
    f.circle(pb[0], pb[1], 5, GLI, '#fff', 1.6)
    for lab, x_, dy in (('9', xt9 - 14, 5), ('12', ecx, -ry - 10), ('3', x3 + 16, 5), ('6', ecx, ry + 22)):
        f.text(x_, pb[1] + dy, lab, 14, GLI, 'middle', '700')
    yy = box_a[1] + box_a[3] + 34
    ya = cardn(f, 40, yy, 430, 1, 'Index finger just in front of the tragus, on the skin over the joint (red dot: the lateral pole).',
               '食指放在耳屏正前方、关节表面的皮肤上（红点：外侧极）。', GLI)
    ya = cardn(f, 40, ya, 430, 2, 'To find the pole, the patient opens a little or pushes the jaw forward until you feel the pole slide forward under your finger.',
               '为找到外侧极，让患者稍张口或把下颌稍向前伸，直到手指下感到外侧极向前滑动。', GLI)
    yb = cardn(f, 530, yy, 430, None, "Jaw at rest or slightly forward. Start just in front of the tragus, behind the joint (9 o'clock). Press while circling the pole: over the top to the front (3 o'clock), then all the way round; about 2 to 5 seconds. Red dot: the lateral pole, at the centre of the circle.",
               '下颌放松或稍前伸。从耳屏正前方、关节后方（9 点钟）开始，一边按压一边绕外侧极转圈：越过顶部到前方（3 点钟），再绕满一圈；约 2～5 秒。红点：外侧极，位于圆圈中心。', GLI)
    y = max(ya, yb) + 4
    y = cardn(f, 40, y, 920, None, 'For both: the force is the least you should reach (a 0.5 or 1 kg press); the other hand supports the head from the opposite side; hold at least 2 seconds, or 5 seconds when you also ask about referred pain. Then ask: did it hurt, is it familiar (like the pain of the last 30 days), and where did you feel it?',
              '两种方法都是：标示的力量是至少要达到的（按 0.5 或 1 kg）；另一只手从对侧扶住头部；至少按 2 秒，如需询问牵涉痛则按 5 秒。然后问：痛不痛？是不是熟悉的疼痛（与过去 30 天的疼痛相似）？在哪里感到疼？', INK)
    y += 24
    # C: through the ear canal
    panel(f, 40, y, 'C. Through the ear canal (MSD Manual; not in the DC/TMD protocol)', 'C. 经外耳道触诊（MSD 手册；不在 DC/TMD 手册的检查中）')
    cy0 = y + 44
    box_c = (40, cy0, 430, 400)
    f.raw(f'<rect x="{box_c[0]}" y="{box_c[1]}" width="{box_c[2]}" height="{box_c[3]}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    hx, hy, kk = box_c[0] + 215, box_c[1] + 215, 1.75
    H = lambda x, y: (hx + x * kk, hy + y * kk)
    # head from above, nose at the top; the patient's left is on your left
    f.path(T.blob([H(0, -100), H(-48, -86), H(-72, -40), H(-76, 10), H(-66, 62), H(-36, 92), H(0, 100), H(36, 92), H(66, 62), H(76, 10), H(72, -40), H(48, -86)], 0.5),
           SKIN_E, 1.6, SKIN_F, rough=False)
    f.path(T.blob([H(-7, -99), H(0, -114), H(7, -99)], 0.4), SKIN_E, 1.4, SKIN_F, rough=False)
    for sx in (-1, 1):
        f.path(T.blob([H(sx * 74, -14), H(sx * 88, -8), H(sx * 92, 14), H(sx * 84, 30), H(sx * 75, 26)], 0.5), SKIN_E, 1.4, '#f3e6d3', rough=False)
    # mandible seen through, condyles just in front of the ear canals
    f.path(T.curve([H(-58, -6), H(-60, -40), H(-48, -74), H(-22, -94), H(0, -97), H(22, -94), H(48, -74), H(60, -40), H(58, -6)]), BONE_E, 1.3, op=0.45, dash='5 4', rough=False)
    for sx in (-1, 1):
        f.raw(f'<ellipse cx="{H(sx * 58, -8)[0]:.1f}" cy="{H(sx * 58, -8)[1]:.1f}" rx="{10 * kk:.1f}" ry="{5 * kk:.1f}" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.2" opacity=".75"/>')
        tip = H(sx * 70, 4)
        finger(f, H(sx * 135, 14), tip, 7.5 * kk, nail_side=-sx)   # nail on the ear side, pad forward
        f.arrow(f'M{tip[0] + sx * 4:.1f},{tip[1] - 16:.1f} L{tip[0] + sx * 4:.1f},{tip[1] - 46:.1f}', GLI, 3, rough=False)
    f.bi(box_c[0] + 14, box_c[1] + 24, 'Seen from above, nose at the top', '从上方看，鼻在上方', 12, GREY, 'start', '400', gap=15, zsize=11)
    f.bi(box_c[0] + 14, box_c[1] + 376, "Patient's left", '患者左侧', 12, GREY, 'start', '400', gap=15, zsize=11)
    f.text(box_c[0] + 416, box_c[1] + 376, 'right', 12, GREY, 'end', '400'); f.text(box_c[0] + 416, box_c[1] + 391, '右侧', 11, ZH, 'end', '400', 'zh-CN')
    tag(f, box_c[0] + 150, box_c[1] + 60, 1, H(-58, -10), INK)
    tag(f, box_c[0] + 380, box_c[1] + 300, 2, H(80, 10), GLI)
    yy = cy0 + 18
    yy = cardn(f, 530, yy, 430, 1, 'The condyles (dashed: the mandible) lie just in front of the ear canals.',
               '髁突（虚线为下颌骨）就在外耳道前方。', INK)
    yy = cardn(f, 530, yy, 430, 2, 'Little fingers in the ear canals, pads pushing lightly forward (arrows), while the patient repeatedly opens widely and then closes (MSD Manual, Evaluation of the dental patient).',
               '小指放入外耳道，指腹轻轻向前推（箭头），同时让患者反复大张口再闭口（MSD 手册·牙科患者的检查）。', GLI)
    yy = cardn(f, 530, yy, 430, None, "DC/TMD dropped this method from its examination, though the DC/TMD paper says it 'can be used when indicated' (Schiffman 2014); its protocol lists 'palpation of TMJ via external acoustic meatus' as an item of the older RDC/TMD only. No accuracy or reliability figures for it on its own were found.",
               'DC/TMD 已把这种方法从检查中删去，但 DC/TMD 论文说需要时仍可使用（Schiffman 2014）；手册把“经外耳道触诊颞下颌关节”列为旧版 RDC/TMD 独有的项目。没有找到单独针对这种方法的准确性或信度数据。', GREY)
    y = max(cy0 + 400, yy) + 40
    # D: joint sounds
    panel(f, 40, y, 'D. Joint sounds while palpating (E6, E7)', 'D. 触诊时的关节弹响与摩擦音（E6、E7）')
    y += 50
    y1 = cardn(f, 40, y, 430, None, 'One finger with light pressure over the lateral pole, one side or both. The patient first taps the teeth together lightly, so tooth contact is not taken for a joint noise, then opens and closes three times from the back teeth together; then moves to the right, left and forward.',
               '一根手指轻压在外侧极上，单侧或双侧。患者先轻轻叩齿，以免把牙齿碰撞声当作关节音；再从后牙咬合位开、闭口三次；然后向右、向左、向前运动。')
    y2 = cardn(f, 530, y, 430, None, 'Click: a brief, distinct noise with a clear beginning and end (also called a snap or pop). Crepitus: a continuous noise over a longer part of the movement. A click counts if it is felt on at least one of the three openings (or closings).',
               '弹响：短促、清楚、有明确起止的声音（也叫“咔嗒”或“啪”声）。摩擦音：持续较长一段运动的连续声音。三次开口（或闭口）中至少一次摸到弹响即记为有。')
    f.h = max(y1, y2) + 80
    return refoot(f.save('颞下颌关节触诊'), ['Outlines A and B projected from the 3D model.',
                   'The path in B is drawn larger than life, so its back edge overlaps the tragus; in life it starts just in front of the tragus.',
                  'Sources: DC/TMD examiner protocol (2013); MSD Manual (TMD overview; Evaluation of the dental patient).'],
                  ['A、B 的轮廓由 3D 模型投影。', 'B 中的路径画得比实际大，所以后缘压到了耳屏上；实际操作时从耳屏正前方开始。', '来源：DC/TMD 检查者手册（2013）；MSD 手册（TMD 概述；牙科患者的检查）。'])


# ------------------------------------------------------------------ figure 04: masseter and temporalis palpation (DC/TMD E9)
TE, MA = T.COLOR['temporalis'], T.COLOR['masseter']


def clip_shape(f, st, names, key):
    """Start a group clipped to the union of the named lateral outlines; close with f.end()."""
    d = ' '.join(st.d([max(st.rings(n), key=len)]) for n in names)
    cid = f.id(key)
    f.raw(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">')


def spots(f, st, start, step, n, col, arrow=True):
    """Start spot (filled) and the next spots along `step` (model units), with an arrow for the direction of travel."""
    ps = [st.P2(start[0] + step[0] * i, start[1] + step[1] * i) for i in range(n)]
    if arrow:
        a, b = ps[0], ps[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        f.arrow(f'M{a[0] + ux * 10:.1f},{a[1] + uy * 10:.1f} L{b[0] + ux * 22:.1f},{b[1] + uy * 22:.1f}', col, 2.6, rough=False)
    for i, p in enumerate(ps):
        if i == 0:
            f.circle(p[0], p[1], 7.5, col, '#fff', 2)
        else:
            f.circle(p[0], p[1], 4.5, '#fff', col, 2)
    return ps[0]


def spots_curve(f, st, pts, col):
    """Start spot (filled) and the next spots along a curve through `pts` (model units), with a curved arrow of travel."""
    ps = [st.P2(*q) for q in pts]
    a, b = ps[0], ps[1]
    dx, dy = b[0] - a[0], b[1] - a[1]; L = (dx * dx + dy * dy) ** 0.5
    c, d = ps[-2], ps[-1]
    ex, ey = d[0] - c[0], d[1] - c[1]; M = (ex * ex + ey * ey) ** 0.5
    path = [(a[0] + dx / L * 10, a[1] + dy / L * 10)] + ps[1:] + [(d[0] + ex / M * 22, d[1] + ey / M * 22)]
    f.arrow(T.curve(path), col, 2.6, rough=False)
    for i, p in enumerate(ps):
        if i == 0:
            f.circle(p[0], p[1], 7.5, col, '#fff', 2)
        else:
            f.circle(p[0], p[1], 4.5, '#fff', col, 2)
    return ps[0]


def fig04():
    f = Fig('04', 1000, 2000, 'Palpating the masseter and temporalis', '触诊咬肌和颞肌')
    f.bi(40, 122, 'Right side of the head, face to the right. Zones and starting points follow the DC/TMD examiner protocol (E9); the band borders are drawn approximately.',
         '头的右侧面，面部朝右。分区和起点按 DC/TMD 检查者手册（E9）；分区界线为大致位置。', 14, ZH, 'start', '400')
    panel(f, 40, 186, 'A. Three zones in each muscle, 1 kg', 'A. 每块肌肉分三区，按 1 kg')
    box = (40, 236, 560, 640)
    f.raw(f'<rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    T.clip_begin(f, box[0] + 1, box[1] + 1, box[2] - 2, box[3] - 2)
    st = T.Stage(f, 'lat', 0.020, -1.588, box[0] + 300, box[1] + 330, 3300)
    T.skin_lat(st)
    st.bone('Mandible|right', 1.1, 0.35, fill='none', outer=True)
    st.muscle('temporalis', op=0.55)
    st.bone('Zygomatic bone', 1.3, 0.9, outer=True)
    st.bone('Temporal bone.r|arch', 1.3, 0.9, outer=True)
    st.muscle('masseter', op=0.6)
    xt = st.P2(0.0101, 0)[0]                       # ear stops at the front edge of the tragus, as in figure 03
    T.clip_begin(f, box[0], box[1], xt - box[0], box[3])
    st.shape('Auricular region', T.SKIN, '#f3e6d3', 1.2, rough=False, op=0.95, outer=True)
    f.end()
    T.ear_lat(st, op=0.95, region=False)
    st.shape('Eyebrow', '#8a7a66', 'none', 2.2, rough=False)
    e = st.P2(0.0755, -1.591)
    f.raw(f'<path d="M{e[0] - 18:.1f},{e[1]:.1f} q16,-10 30,0 q-16,8 -30,0" fill="#fff" stroke="#6b6458" stroke-width="1.3"/>')
    # band borders, drawn only inside each muscle
    clip_shape(f, st, ['Temporalis muscle'], 'te04')
    for x in (0.008, 0.038):
        a, b = st.P2(x, -1.68), st.P2(x, -1.5935)
        f.raw(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{TE}" stroke-width="2" stroke-dasharray="7 5"/>')
    f.end()
    clip_shape(f, st, ['Superficial part of masseter', 'Deep part of masseter'], 'ma04')
    for y in (-1.5567, -1.5343):
        a, b = st.P2(0.0, y), st.P2(0.07, y)
        f.raw(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{MA}" stroke-width="2" stroke-dasharray="7 5"/>')
    f.end()
    # starting spots and the direction of travel: temporalis upward, masseter forward
    s = [spots(f, st, (-0.006, -1.6165), (0, -0.0105), 3, TE),
         spots(f, st, (0.020, -1.5915), (0, -0.0105), 3, TE),
         spots_curve(f, st, [(0.0530, -1.6110), (0.0572, -1.6205), (0.0570, -1.6305), (0.0520, -1.6395)], TE),   # along the front edge
         spots(f, st, (0.0145, -1.5665), (0.0085, 0), 3, MA),
         spots(f, st, (0.0175, -1.5450), (0.0095, 0), 3, MA),
         spots(f, st, (0.0285, -1.5215), (0.0065, 0), 3, MA)]
    f.end()
    tx = [box[0] + 70, box[0] + 210, box[0] + 360]
    for i in range(3):
        tag(f, tx[i], box[1] + 34, i + 1, (s[i][0], s[i][1] - 8), TE)
    for i in range(3):
        tag(f, box[0] + 530, box[1] + 420 + i * 70, i + 4, (s[i + 3][0] + 8, s[i + 3][1]), MA)
    f.raw(f'<rect x="{box[0] + 8}" y="{box[1] + box[3] - 80}" width="250" height="74" rx="6" fill="#fcfaf4" opacity=".92"/>')
    f.bi(box[0] + 16, box[1] + box[3] - 60, 'Temporalis: three vertical bands', '颞肌：三条竖带', 13, TE, 'start', '700', gap=16, zsize=12)
    f.bi(box[0] + 16, box[1] + box[3] - 26, 'Masseter: three horizontal bands', '咬肌：三条横带', 13, MA, 'start', '700', gap=16, zsize=12)
    # numbered key to the right of the panel
    x, w = 624, 336
    y = box[1] + 14
    rows = [
        (1, 'Posterior temporalis: start just above the top of the ear; move upward.', '颞肌后部：从耳廓顶端正上方开始，向上移动。', TE),
        (2, 'Middle temporalis: start just in front of the ear, above the zygomatic arch; move upward.', '颞肌中部：从耳前、颧弓上方开始，向上移动。', TE),
        (3, 'Anterior temporalis: start just behind the bony ridge at the side of the eyebrow; follow a curve parallel to the front edge of the muscle. Ask the patient to clench if needed, so that muscle, not bone, is under your finger.',
         '颞肌前部：从眉外侧骨嵴的正后方开始，沿与肌肉前缘平行的弧线移动。必要时让患者咬紧牙，确认手指下是肌肉而不是骨。', TE),
        (4, 'Masseter origin: start at the back edge of the muscle, just below the zygomatic arch; move forward. The patient clenches and relaxes so you can find the back and front borders.',
         '咬肌起点区：从肌肉后缘、颧弓正下方开始，向前移动。让患者咬紧再放松，以确认肌肉的后缘和前缘。', MA),
        (5, 'Masseter body: start at the back border, midway between origin and insertion; move forward.', '咬肌肌腹区：从后缘、起止点之间的中点开始，向前移动。', MA),
        (6, 'Masseter insertion: start at the back border, just above the lower border of the mandible; move forward.', '咬肌止点区：从后缘、下颌骨下缘稍上方开始，向前移动。', MA),
    ]
    for n, en, zh, col in rows:
        y = cardn(f, x, y + 8, w, n, en, zh, col)
    y = cardn(f, x, y + 6, w, None, 'Filled dot: where each zone starts. Within each zone press 3 to 5 spots, more in a large muscle; together they cover the whole muscle, its tendon attachments included.',
              '实心点：每区的起点。每区按 3～5 个点，肌肉大时多按几个；合起来覆盖整块肌肉，包括肌腱附着处。', GREY)
    y = max(y, box[1] + box[3]) + 46
    # B: how to press
    panel(f, 40, y, 'B. One finger pad, steady, at least 1 kg', 'B. 一根手指的指腹，稳定按压，至少 1 kg')
    by = y + 50
    bx = (40, by, 430, 300)
    f.raw(f'<rect x="{bx[0]}" y="{bx[1]}" width="{bx[2]}" height="{bx[3]}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    sx, sy = bx[0] + 215, bx[1] + 205               # middle of the scale's platform top
    f.raw(f'<rect x="{sx - 140}" y="{sy}" width="280" height="22" rx="6" fill="#e9e4da" stroke="#8c8578" stroke-width="1.5"/>')
    f.raw(f'<rect x="{sx - 150}" y="{sy + 22}" width="300" height="52" rx="10" fill="#f4f1ea" stroke="#8c8578" stroke-width="1.5"/>')
    f.raw(f'<rect x="{sx - 52}" y="{sy + 32}" width="104" height="32" rx="5" fill="#26302e"/>')
    f.text(sx, sy + 55, '1.0 kg', 20, '#9fe0c0', 'middle', '700')
    finger(f, (sx - 150, sy - 150), (sx - 8, sy - 14), 19, nail_side=-1)
    f.arrow(f'M{sx + 40:.1f},{sy - 120:.1f} L{sx + 40:.1f},{sy - 34:.1f}', GLI, 3, rough=False)
    f.bi(sx + 56, sy - 96, 'press, hold,', '按住、保持、', 14, GLI, 'start', '700', gap=18, zsize=13)
    f.bi(sx + 56, sy - 56, 'release', '松开', 14, GLI, 'start', '700', gap=18, zsize=13)
    f.bi(bx[0] + 16, bx[1] + 26, 'Training on a postage scale', '在邮政秤上练习', 13, GREY, 'start', '400', gap=16, zsize=12)
    yb = by + 6
    yb = cardn(f, 530, yb, 430, None, 'Use the flat, spade-like pad of one finger, the index or middle finger.', '用一根手指（食指或中指）平而宽的指腹。', INK)
    yb = cardn(f, 530, yb, 430, None, 'Train on a digital postage scale or an algometer and calibrate your finger just before each set of presses. Aim for no less than 1 kg on these two muscles (0.5 kg on the lateral pole and the supplemental sites).',
               '在数字邮政秤或压力痛觉计上练习，每组按压前校准手指。这两块肌肉的目标是不低于 1 kg（外侧极和补充部位为 0.5 kg）。', INK)
    yb = cardn(f, 530, yb, 430, None, 'Teeth apart, jaw comfortable. Hold the pressure steady; do not slide or rub.', '牙齿分开，下颌放松。压力保持稳定，不要滑动或揉。', INK)
    yb = cardn(f, 530, yb, 430, None, 'A press of at least 2 seconds per spot is enough for the myalgia examination; 5 seconds is needed to look for referred pain and the myalgia subtypes.',
               '检查肌痛时每个点至少按 2 秒即可；要查牵涉痛和肌痛亚型，需按 5 秒。', INK)
    y = max(by + 300, yb) + 40
    # C: spreading or referred
    panel(f, 40, y, 'C. After a 5-second press: spreading or referred?', 'C. 按 5 秒之后：扩散还是牵涉？')
    cy = y + 50
    cb = (40, cy, 430, 340)
    f.raw(f'<rect x="{cb[0]}" y="{cb[1]}" width="{cb[2]}" height="{cb[3]}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    T.clip_begin(f, cb[0] + 1, cb[1] + 1, cb[2] - 2, cb[3] - 2)
    st = T.Stage(f, 'lat', 0.036, -1.546, cb[0] + 205, cb[1] + 170, 3700)
    T.skin_lat(st)
    st.bone('Mandible|right', 1.1, 0.45, fill='none', outer=True)
    for n in T.OUTLINES['lat']:
        if n.endswith('.r') and (n.startswith('Upper') or n.startswith('Lower')):
            st.shape(n, T.BONE_E, '#fffdf8', 1.0, op=0.8, rough=False, outer=True)
    st.bone('Zygomatic bone', 1.1, 0.6, outer=True)
    st.bone('Temporal bone.r|arch', 1.1, 0.6, outer=True)
    st.muscle('masseter', op=0.55)
    xt = st.P2(0.0101, 0)[0]                       # ear stops at the front edge of the tragus
    T.clip_begin(f, cb[0], cb[1], xt - cb[0], cb[3])
    st.shape('Auricular region', T.SKIN, '#f3e6d3', 1.2, rough=False, op=0.95, outer=True)
    f.end()
    T.ear_lat(st, op=0.95, region=False)
    p = st.P2(0.030, -1.545)
    clip_shape(f, st, ['Superficial part of masseter', 'Deep part of masseter'], 'ma04c')
    f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="52" ry="66" fill="{MA}" opacity=".3"/>')
    f.end()
    f.circle(p[0], p[1], 7.5, MA, '#fff', 2)
    q = st.P2(0.0596, -1.5400)
    f.arrow(f'M{p[0] + 10:.1f},{p[1] - 4:.1f} Q{(p[0] + q[0]) / 2 + 10:.1f},{p[1] - 70:.1f} {q[0] - 14:.1f},{q[1] - 14:.1f}', GOLD, 3, dash='7 5', rough=False)
    f.raw(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="16" fill="{GOLD}" fill-opacity=".18" stroke="{GOLD}" stroke-width="3"/>')
    f.end()
    tag(f, cb[0] + 50, cb[1] + 300, 1, (p[0] - 50, p[1] + 30), MA)
    tag(f, cb[0] + 395, cb[1] + 40, 2, (q[0] + 8, q[1] - 6), GOLD)
    yc = cy + 6
    yc = cardn(f, 530, yc, 430, 1, 'Spreading pain: it goes beyond the spot you pressed but stays inside the border of the muscle (shaded).',
               '扩散痛：疼痛超出按压点，但仍在这块肌肉的边界之内（阴影）。', MA)
    yc = cardn(f, 530, yc, 430, 2, 'Referred pain: it is felt beyond the border of the muscle, in another structure, for example a tooth.',
               '牵涉痛：疼痛出现在肌肉边界之外的其他结构，例如一颗牙。', GOLD)
    yc = cardn(f, 530, yc, 430, None, 'Myofascial pain with referral needs pain beyond the border of the muscle pressed; the 2-second press is probably too short to bring it out.',
               '伴牵涉的肌筋膜痛要求疼痛出现在被按肌肉的边界之外；按 2 秒可能不足以诱发出来。', GREY)
    y = max(cy + 340, yc) + 40
    # D: what to ask
    panel(f, 40, y, 'D. What to ask after each press', 'D. 每次按压后问什么')
    y += 50
    qs = [
        ('Did that hurt?', '痛不痛？', 'Yes or no.', '回答是或否。'),
        ('Is the pain familiar?', '这种痛熟悉吗？', 'Like the pain the patient has had in this area in the last 30 days, however strong.', '与患者过去 30 天在这个部位的疼痛相似，不论强弱。'),
        ('Temporalis only: like your headache?', '仅颞肌：像你的头痛吗？', 'Asked the first time a temporalis press gives familiar pain.', '颞肌第一次按出熟悉的疼痛时问。'),
        ('Five-second press: pain anywhere else?', '按 5 秒：别处痛吗？', 'Inside the muscle is spreading pain; beyond it is referred pain.', '在肌肉内为扩散痛；在肌肉外为牵涉痛。'),
    ]
    cw, gap = 214, 21
    hmax = 0
    for i, (qe, qz, ne, nz) in enumerate(qs):
        x0 = 40 + i * (cw + gap)
        le, lz = T.wrap(qe, 22), T.wrap(qz, 11)
        ne_l, nz_l = T.wrap(ne, 30), T.wrap(nz, 15)
        h = 27 + len(le) * 19 + len(lz) * 18 + 8 + len(ne_l) * 17 + len(nz_l) * 17
        hmax = max(hmax, h)
    for i, (qe, qz, ne, nz) in enumerate(qs):
        x0 = 40 + i * (cw + gap)
        col = TE if i == 2 else (GOLD if i == 3 else NUM)
        f.raw(f'<rect x="{x0}" y="{y}" width="{cw}" height="{hmax}" rx="10" fill="#fffdf7" stroke="{col}" stroke-width="1.8"/>')
        f.circle(x0 + 20, y + 22, 11, col, '#fff', 1.6)
        f.text(x0 + 20, y + 26.5, str(i + 1), 12, '#fff', 'middle', '700')
        yy = y + 27
        for ln in T.wrap(qe, 22):
            f.text(x0 + 38, yy, ln, 14, INK, 'start', '700'); yy += 19
        for ln in T.wrap(qz, 11):
            f.text(x0 + 38, yy, ln, 13, ZH, 'start', '600', 'zh-CN'); yy += 18
        yy += 8
        for ln in T.wrap(ne, 30):
            f.text(x0 + 14, yy, ln, 13, GREY, 'start', '400'); yy += 17
        for ln in T.wrap(nz, 15):
            f.text(x0 + 14, yy, ln, 12.5, ZH, 'start', '400', 'zh-CN'); yy += 17
        if i < 3:
            f.arrow(f'M{x0 + cw + 3},{y + 40} L{x0 + cw + gap - 3},{y + 40}', GREY, 2, rough=False)
    f.h = y + hmax + 80
    return refoot(f.save('咬肌和颞肌触诊'), 'Outlines projected from the 3D model; zone borders approximate. Source: DC/TMD examiner protocol (2013).',
                  '轮廓由 3D 模型投影；分区界线为大致位置。来源：DC/TMD 检查者手册（2013）。')


# ------------------------------------------------------------------ figure 05: trigeminal nerve screen
V1C, V2C, V3C, CC = '#365e91', '#4f8a4a', '#7a5aa6', '#8d8779'   # the 12-16 pack's zone colours


def zpoly(st, pts): return 'M' + ' L'.join('%.1f,%.1f' % st.L(*p) for p in pts) + ' Z'


def flow(f, x, y, w, steps, col=INK, gap=34):
    """Vertical chain of boxes joined by arrows. steps: [(en, zh, colour)]; returns the next y."""
    for i, (en, zh, c) in enumerate(steps):
        le, lz = T.wrap(en, int((w - 24) / 6.9)), T.wrap(zh, int((w - 24) / 13))
        h = 16 + len(le) * 18 + len(lz) * 17 + 6
        f.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fffdf7" stroke="{c}" stroke-width="1.8"/>')
        yy = y + 22
        for ln in le:
            f.text(x + 12, yy, ln, 13, INK, 'start', '600'); yy += 18
        for ln in lz:
            f.text(x + 12, yy, ln, 12.5, ZH, 'start', '400', 'zh-CN'); yy += 17
        y += h
        if i < len(steps) - 1:
            f.arrow(f'M{x + w / 2},{y + 3} L{x + w / 2},{y + gap - 4}', c, 2.4, rough=False)
            y += gap
    return y + 28


def hammer(f, hx, hy, ang, L=150):
    """Reflex hammer whose rubber head touches (hx, hy); the handle runs off at angle `ang` (degrees, 0 = right)."""
    a = math.radians(ang)
    ex, ey = hx + math.cos(a) * 26, hy + math.sin(a) * 26           # centre of the head
    tx, ty = ex + math.cos(a) * L, ey + math.sin(a) * L
    f.raw(f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#8c8578" stroke-width="7" stroke-linecap="round"/>')
    px, py = -math.sin(a), math.cos(a)                                # across the handle
    pts = [(hx, hy), (ex + px * 30 + math.cos(a) * 8, ey + py * 30 + math.sin(a) * 8), (ex - px * 30 + math.cos(a) * 8, ey - py * 30 + math.sin(a) * 8)]
    f.path(T.blob(pts, 0.35), '#7d3a32', 1.6, '#b0574b', rough=False)


def fig05():
    f = Fig('05', 1000, 2400, 'Screening the trigeminal nerve', '三叉神经筛查')
    f.bi(40, 122, 'Four bedside checks from the chapter (2.1, 4.5) and neurological exam guides; compare the two sides in A to C (D: one midline tap).',
         '四项床旁检查，取自本周章节（2.1、4.5）和神经系统检查指南；A～C 都要两侧对比（D 在中线叩一次）。', 14, ZH, 'start', '400')
    # ---- A: sensation
    panel(f, 40, 186, 'A. Sensation in V1, V2 and V3', 'A. V1、V2、V3 的感觉')
    box = (40, 236, 470, 470)
    f.raw(f'<rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    T.clip_begin(f, box[0] + 1, box[1] + 1, box[2] - 2, box[3] - 2)
    st = T.Stage(f, 'lat', 0.035, -1.598, box[0] + 240, box[1] + 232, 2100); L = st.L
    cid = f.id('skin05')
    f.raw(f'<clipPath id="{cid}"><path d="{st.d(st.rings("skin"))}"/></clipPath><g clip-path="url(#{cid})">')
    f.raw(f'<rect x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" fill="#f7efe2"/>')
    zones = [
        (V1C, [(-0.02, 1.76), (0.14, 1.76), (0.14, 1.566), (0.113, 1.566), (0.087, 1.600), (0.060, 1.598), (0.045, 1.630), (0.0, 1.700)]),
        (V2C, [(0.060, 1.598), (0.087, 1.600), (0.113, 1.566), (0.14, 1.566), (0.14, 1.546), (0.083, 1.545), (0.060, 1.560), (0.040, 1.585), (0.030, 1.620), (0.045, 1.630)]),
        (V3C, [(0.083, 1.545), (0.14, 1.546), (0.14, 1.47), (0.075, 1.492), (0.040, 1.512), (0.012, 1.540), (-0.002, 1.575), (-0.012, 1.610), (-0.020, 1.660), (0.0, 1.700),
               (0.045, 1.630), (0.030, 1.620), (0.040, 1.585), (0.060, 1.560)]),
        (CC, [(-0.002, 1.575), (0.012, 1.540), (0.040, 1.512), (0.075, 1.492), (0.14, 1.47), (0.14, 1.40), (-0.16, 1.40), (-0.16, 1.76), (-0.02, 1.76), (0.0, 1.700),
              (-0.020, 1.660), (-0.012, 1.610)])]
    for col, pts in zones:
        f.raw(f'<path d="{zpoly(st, pts)}" fill="{col}" fill-opacity=".22" stroke="{col}" stroke-width="1.4" stroke-dasharray="6 4"/>')
    f.end()
    st.shape('skin', T.SKIN, 'none', 1.8, rough=False)
    T.ear_lat(st, op=0.9)
    eye = L(0.074, 1.598)
    f.raw(f'<path d="M{eye[0] - 18:.1f},{eye[1]:.1f} q18,-12 36,0 q-18,10 -36,0" fill="#fff" stroke="#6b6458" stroke-width="1.3"/><circle cx="{eye[0] + 3:.1f}" cy="{eye[1]:.1f}" r="4" fill="#6b6458"/>')
    mo = L(0.085, 1.545)
    f.raw(f'<path d="M{mo[0]:.1f},{mo[1]:.1f} l26,3" stroke="#6b6458" stroke-width="1.5"/>')
    pts = [(V1C, L(0.066, 1.648)), (V2C, L(0.068, 1.565)), (V3C, L(0.078, 1.505)), (CC, L(0.012, 1.522))]
    for col, p in pts:
        f.circle(p[0], p[1], 9.5, col, '#fff', 2.4)
    f.end()
    for i, ((col, p), (tx, ty)) in enumerate(zip(pts, [(box[0] + 440, box[1] + 60), (box[0] + 440, box[1] + 230), (box[0] + 440, box[1] + 380), (box[0] + 60, box[1] + 430)])):
        tag(f, tx, ty, i + 1, (p[0], p[1]), col)
    ya = box[1] + 6
    for n, col, en, zh in [(1, V1C, 'Forehead: V1, the ophthalmic nerve.', '前额：V1，眼神经。'),
                           (2, V2C, 'Cheek: V2, the maxillary nerve.', '面颊：V2，上颌神经。'),
                           (3, V3C, 'Jaw and chin: V3, the mandibular nerve. Utah\'s guide says jaw; this week\'s chapter says chin.', '下颌和颏部：V3，下颌神经。犹他大学的指南写下颌，本周章节写颏部。'),
                           (4, CC, 'Angle of the mandible: the second cervical nerve (C2), not CN V. Test it when the face is numb; it stays normal in a trigeminal lesion.', '下颌角：第 2 颈神经（C2），不属于 CN V。面部感觉减退时加测这里；三叉神经病变时它仍正常。')]:
        ya = cardn(f, 540, ya + 6, 420, n, en, zh, col)
    ya = cardn(f, 540, ya + 4, 420, None, 'Eyes closed. Touch each spot lightly with a cotton wisp, then with a sharp pin or neurotip, and ask "soft or sharp?". Test the same spot on both sides, and start with skin outside CN V as a reference.',
               '患者闭眼。先用棉絮轻触每个点，再用尖针或神经检查针，问“软的还是尖的？”。每个点两侧都测，并先在 CN V 以外的皮肤上测一下作为参照。', INK)
    y = max(box[1] + box[3], ya) + 46
    # ---- B: motor
    panel(f, 40, y, 'B. Motor: clench, then open', 'B. 运动：咬紧，再张口')
    by = y + 50
    b1 = (40, by, 300, 330)
    b2 = (360, by, 300, 330)
    for bb in (b1, b2):
        f.raw(f'<rect x="{bb[0]}" y="{bb[1]}" width="{bb[2]}" height="{bb[3]}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    T.clip_begin(f, b1[0] + 1, b1[1] + 1, b1[2] - 2, b1[3] - 2)
    st = T.Stage(f, 'lat', 0.022, -1.585, b1[0] + 140, b1[1] + 170, 2100)
    T.skin_lat(st)
    st.muscle('temporalis', op=0.5)
    st.muscle('masseter', op=0.6)
    T.ear_lat(st, op=0.95)
    pt, pm_ = st.P2(0.030, -1.610), st.P2(0.034, -1.548)
    finger(f, (pt[0] + 110, pt[1] - 95), (pt[0] + 5, pt[1] - 3), 15, nail_side=1, op=0.9)
    finger(f, (pm_[0] + 120, pm_[1] + 70), (pm_[0] + 5, pm_[1] + 3), 15, nail_side=-1, op=0.9)
    f.end()
    f.raw(f'<rect x="{b1[0] + 6}" y="{b1[1] + 6}" width="130" height="42" rx="6" fill="#fcfaf4" opacity=".9"/>')
    f.bi(b1[0] + 14, b1[1] + 24, 'Teeth clenched', '咬紧牙', 13, GREY, 'start', '700', gap=16, zsize=12)
    tag(f, b1[0] + 40, b1[1] + 300, 1, (pt[0] - 6, pt[1] + 4), T.COLOR['temporalis'])
    tag(f, b1[0] + 90, b1[1] + 300, 2, (pm_[0] - 6, pm_[1] + 4), T.COLOR['masseter'])
    # B2: front view, opening against a hand under the chin; a weak right side pulls the chin to the patient's right
    T.clip_begin(f, b2[0] + 1, b2[1] + 1, b2[2] - 2, b2[3] - 2)
    k = 2.1
    ox, oy = b2[0] + 150, b2[1] + 108
    lf = lower_face(f, ox, oy, k, 30, shift=-9)
    mouth(f, ox, oy, k, 30, W=24, shift=-9)
    c = lf['chin']
    finger(f, (c[0] + 4, c[1] + 110), (c[0] + 2, c[1] + 6), 13, nail_side=1)
    f.end()
    f.arrow(f'M{ox:.1f},{oy + 40 * k:.1f} Q{ox - 3:.1f},{oy + 62 * k:.1f} {c[0] - 10:.1f},{c[1] - 16:.1f}', GLI, 3, rough=False)
    f.arrow(f'M{c[0] + 40:.1f},{c[1] + 62:.1f} L{c[0] + 40:.1f},{c[1] + 18:.1f}', GREY, 2.4, rough=False)
    f.bi(c[0] + 50, c[1] + 44, 'resistance', '阻力', 12, GREY, 'start', '600', gap=15, zsize=11)
    f.bi(b2[0] + 14, b2[1] + 24, "Front view: patient's right on your left", '正面：患者右侧在你的左侧', 12, GREY, 'start', '400', gap=15, zsize=11)
    f.bi(b2[0] + 14, b2[1] + 300, 'Weak right side', '右侧无力', 13, GLI, 'start', '700', gap=16, zsize=12)
    yb = by + 4
    yb = cardn(f, 680, yb, 290, 1, 'The patient bites hard. Feel the temporalis just above the zygomatic arch.', '患者用力咬牙。在颧弓正上方摸颞肌。', T.COLOR['temporalis'])
    yb = cardn(f, 680, yb, 290, 2, 'Then move down to the masseter. Compare the two sides: both should contract firmly and equally.', '再向下摸咬肌。两侧对比：应当收缩有力且对称。', T.COLOR['masseter'])
    yb = cardn(f, 680, yb, 290, None, 'Then open against resistance. A weak pterygoid lets the jaw deviate toward the weak side.', '然后抗阻张口。翼肌无力时，下颌向无力侧偏。', GLI)
    y = max(by + 330, yb) + 46
    # ---- C: corneal reflex
    panel(f, 40, y, 'C. Corneal reflex: V1 in, VII out', 'C. 角膜反射：V1 传入，VII 传出')
    cy = y + 50
    cb = (40, cy, 470, 330)
    f.raw(f'<rect x="{cb[0]}" y="{cb[1]}" width="{cb[2]}" height="{cb[3]}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    ex, ey = cb[0] + 250, cb[1] + 170
    f.raw(f'<path d="M{ex - 190},{ey - 95} Q{ex},{ey - 175} {ex + 190},{ey - 95}" fill="none" stroke="#8a7a66" stroke-width="7" stroke-linecap="round" opacity=".6"/>')
    eye = f'M{ex - 165},{ey} Q{ex - 20},{ey - 120} {ex + 165},{ey} Q{ex - 20},{ey + 100} {ex - 165},{ey} Z'
    f.raw(f'<path d="{eye}" fill="#fff" stroke="none"/>')
    ix = ex + 62                                   # iris turned toward the nose: the patient looks away from the wisp
    # fact-check round 4 (R4-N1): the iris shows only inside the opening between the lids, so clip it and draw the lids on top
    f.raw(f'<clipPath id="fig05-eye"><path d="{eye}"/></clipPath><g clip-path="url(#fig05-eye)">'
          f'<circle cx="{ix}" cy="{ey - 6}" r="50" fill="#9bb4c4" stroke="#5f7686" stroke-width="2"/><circle cx="{ix}" cy="{ey - 6}" r="20" fill="#2b3338"/>'
          f'<circle cx="{ix - 14}" cy="{ey - 20}" r="6" fill="#fff" opacity=".85"/></g>')
    f.raw(f'<path d="{eye}" fill="none" stroke="#6b6458" stroke-width="2"/>')
    wx, wy = ix - 50, ey + 2                       # the lateral edge of the cornea
    f.raw(f'<path d="M{cb[0] + 8},{ey + 110} C{cb[0] + 70},{ey + 90} {wx - 70},{ey + 40} {wx - 14},{wy + 4}" fill="none" stroke="#b9ad98" stroke-width="2.4"/>')
    f.path(T.blob([(wx - 22, wy + 10), (wx - 12, wy - 6), (wx + 2, wy - 2), (wx + 2, wy + 12), (wx - 10, wy + 18)], 0.5), '#c9bfae', 1.2, '#fbf8f2', rough=False)
    f.circle(wx, wy, 5, GLI, '#fff', 1.6)
    f.arrow(f'M{ix + 20},{ey + 76} L{ix + 70},{ey + 76}', GREY, 2.2, rough=False)
    f.bi(ix - 40, ey + 104, 'looks away', '向另一侧看', 12, GREY, 'start', '600', gap=15, zsize=11)
    f.bi(cb[0] + 14, cb[1] + 24, 'Cotton wisp from the side', '棉絮从侧方触碰', 13, GREY, 'start', '700', gap=16, zsize=12)
    tag(f, cb[0] + 120, cb[1] + 300, 1, (wx - 3, wy + 5), GLI)
    yc = flow(f, 540, cy, 420, [
        ('1 Touch the edge of the cornea lightly with a wisp of cotton.', '1 用一缕棉絮轻触角膜边缘。', GLI),
        ('Sensory (afferent): V1, the ophthalmic nerve, to the brainstem.', '感觉（传入）：V1 眼神经，传到脑干。', V1C),
        ('Motor (efferent): the facial nerve (VII) on both sides, to orbicularis oculi.', '运动（传出）：双侧面神经（VII），到眼轮匝肌。', NUM),
        ('Normal: the touched eye blinks (direct) and so does the other (consensual).', '正常：被触的眼眨（直接反射），另一眼也眨（间接反射）。', INK)], gap=26)
    yc = cardn(f, 540, yc, 420, None, 'No blink: V1 does not carry the touch or VII cannot close the eye; when neither eye blinks, central damage is also possible (StatPearls). Ask whether the cotton was felt: with facial weakness the touch is felt normally but the blink is weak.',
               '不眨眼：V1 没把触觉传入，或 VII 不能闭眼；两眼都不眨时，也可能是中枢受损（StatPearls）。问患者是否感到棉絮：面神经无力时触觉正常，但眨眼无力。', GREY)
    y = max(cy + 330, yc) + 46
    # ---- D: jaw jerk
    panel(f, 40, y, 'D. Jaw jerk: V3 in and out', 'D. 下颌反射：V3 传入与传出')
    dy_ = y + 50
    db = (40, dy_, 470, 350)
    f.raw(f'<rect x="{db[0]}" y="{db[1]}" width="{db[2]}" height="{db[3]}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
    T.clip_begin(f, db[0] + 1, db[1] + 1, db[2] - 2, db[3] - 2)
    k = 2.6
    ox, oy = db[0] + 215, db[1] + 120
    lf = lower_face(f, ox, oy, k, 12)
    mouth(f, ox, oy, k, 12, W=24)
    c = lf['chin']
    fy = c[1] - 22 * k                                # between the lower lip and the chin
    finger(f, (ox + 175, fy + 6), (ox - 40, fy), 12, nail_side=-1)
    hammer(f, ox + 92, fy - 10, -58, 150)
    f.end()
    f.arrow(f'M{ox + 175:.1f},{fy - 120:.1f} L{ox + 130:.1f},{fy - 50:.1f}', GREY, 2.6, rough=False)
    f.arrow(f'M{ox - 110:.1f},{c[1] - 10:.1f} L{ox - 110:.1f},{c[1] - 70:.1f}', GLI, 3.2, rough=False)
    f.bi(ox - 196, c[1] - 44, 'jaw jerks up', '下颌上抬', 12, GLI, 'start', '700', gap=15, zsize=11)
    f.bi(db[0] + 14, db[1] + 24, 'Mouth slightly open, jaw relaxed', '稍张口，下颌放松', 13, GREY, 'start', '700', gap=16, zsize=12)
    yd = flow(f, 540, dy_, 420, [
        ('Finger between the lower lip and the chin; tap it with a reflex hammer, aiming downward.', '手指放在下唇与颏部之间；用叩诊锤向下斜叩这根手指。', GREY),
        ('The tap stretches the masseters. Sensory (afferent): proprioception in V3, to the mesencephalic nucleus.', '叩击牵拉咬肌。感觉（传入）：V3 中的本体感觉，传到中脑核。', V3C),
        ('Motor (efferent): the motor root in V3 to both masseters, which pull the mandible up.', '运动（传出）：V3 中的运动根到双侧咬肌，使下颌上抬。', NUM)], gap=26)
    yd = cardn(f, 540, yd, 420, None, 'Normal: slight or absent. A jaw jerk that is clearly present or brisk points to an upper motor neuron lesion; a hyperactive one, sometimes with clonus, is described with lesions on both sides.',
               '正常：反应轻微或引不出。明显或活跃的下颌反射提示上运动神经元病变；双侧病变时可出现亢进的下颌反射，有时伴阵挛。', GLI)
    f.h = max(dy_ + 350, yd) + 80
    return refoot(f.save('三叉神经筛查'), ["A from the 3D model; skin zones as in the 12-16 pack, which labels the angle of the jaw C2–C3.",
                   "The boxes in C and D only summarise the reflex arcs; nerve courses: chapter figures 08 and 10.",
                   "Sources: StatPearls; MSD Manual; NeuroLogic Exam (Utah); TeachMeAnatomy; chapter 2.1, 4.5."],
                  ['A 取自 3D 模型；皮肤分区同 12-16 学习包（那里把下颌角标作 C2–C3）。C、D 的方框只概括反射弧；神经走行见章节图 08 和 10。',
                   '来源：StatPearls；MSD 手册；犹他大学神经系统检查指南；TeachMeAnatomy；章节 2.1、4.5。'])


# ------------------------------------------------------------------ figure 06: facial nerve screen
FACE_E = '#6b6458'


def face(f, cx, cy, s, brow=('n', 'n'), eye=('o', 'o'), mouth='n', droop=(False, False), neck=False):
    """Schematic face from the front (patient's right on your left). Per side, index 0 = patient's right:
    brow 'n' or 'up' (raised, forehead wrinkled) or 'flat' (raising fails: no wrinkles, brow low);
    eye 'o' open, 'shut' tightly closed, 'bell' trying to close but the lid stays open and the eyeball rolls up;
    mouth 'n', 'smile', 'puff', 'lower' (shows the lower teeth), 'neck' (corners pulled down, neck tensed); droop per side."""
    P = lambda x, y: (cx + x * s, cy + y * s)
    if neck:
        f.path(f'M{P(-30, 70)[0]:.1f},{P(-30, 70)[1]:.1f} L{P(-35, 112)[0]:.1f},{P(-35, 112)[1]:.1f} L{P(35, 112)[0]:.1f},{P(35, 112)[1]:.1f} L{P(30, 70)[0]:.1f},{P(30, 70)[1]:.1f} Z', SKIN_E, 1.4, SKIN_F, rough=False)
        for sx in (-1, 1):
            for dx in (10, 22):
                f.path(T.curve([P(sx * dx, 84), P(sx * (dx + 3), 98), P(sx * (dx + 5), 110)]), SKIN_E, 1.4, op=0.8, rough=False)
    for sx in (-1, 1):                                   # ears
        f.raw(f'<ellipse cx="{P(sx * 71, 2)[0]:.1f}" cy="{P(0, 2)[1]:.1f}" rx="{8 * s:.1f}" ry="{17 * s:.1f}" fill="{SKIN_F}" stroke="{SKIN_E}" stroke-width="1.3"/>')
    f.raw(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{68 * s:.1f}" ry="{90 * s:.1f}" fill="{SKIN_F}" stroke="{SKIN_E}" stroke-width="1.6"/>')
    f.path(T.curve([P(-64, -40), P(-50, -82), P(0, -92), P(50, -82), P(64, -40)]), '#8a7a66', 1.4, op=0.5, rough=False)   # hairline
    for i, sx in enumerate((-1, 1)):
        b = brow[i]
        lift = {'up': -9, 'n': 0, 'flat': 3}[b]
        f.path(T.curve([P(sx * 12, -36 + lift * 0.6), P(sx * 28, -42 + lift), P(sx * 46, -36 + lift * 0.8)]), '#6e5b45', 3.2 * s, rough=False)
        if b == 'up':
            for j in range(3):
                yy = -56 - j * 8
                f.path(T.curve([P(sx * 8, yy), P(sx * 20, yy - 2), P(sx * 32, yy + 1), P(sx * 46, yy - 1)]), FACE_E, 1.2, op=0.75, rough=False)
        e = eye[i]
        ex, ey = sx * 28, -20
        if e == 'o':
            f.raw(f'<path d="M{P(ex - 14, ey)[0]:.1f},{P(0, ey)[1]:.1f} Q{P(ex, ey - 11)[0]:.1f},{P(0, ey - 11)[1]:.1f} {P(ex + 14, ey)[0]:.1f},{P(0, ey)[1]:.1f} Q{P(ex, ey + 9)[0]:.1f},{P(0, ey + 9)[1]:.1f} {P(ex - 14, ey)[0]:.1f},{P(0, ey)[1]:.1f} Z" fill="#fff" stroke="{FACE_E}" stroke-width="1.3"/>')
            f.circle(P(ex, ey)[0], P(ex, ey)[1], 4.2 * s, FACE_E, FACE_E, 1)
        elif e == 'shut':
            f.path(T.curve([P(ex - 14, ey - 1), P(ex, ey + 4), P(ex + 14, ey - 1)]), FACE_E, 2.2, rough=False)
            for k in (-1, 0, 1):                                              # crow's feet of a tight closure
                o = P(ex + sx * 17, ey + k * 4)
                f.path(f'M{o[0]:.1f},{o[1]:.1f} l{sx * 7 * s:.1f},{k * 3 * s:.1f}', FACE_E, 1.1, op=0.8, rough=False)
        else:                                                                 # 'bell': lid stays open, eyeball rolled up
            f.raw(f'<path d="M{P(ex - 14, ey)[0]:.1f},{P(0, ey)[1]:.1f} Q{P(ex, ey - 9)[0]:.1f},{P(0, ey - 9)[1]:.1f} {P(ex + 14, ey)[0]:.1f},{P(0, ey)[1]:.1f} Q{P(ex, ey + 9)[0]:.1f},{P(0, ey + 9)[1]:.1f} {P(ex - 14, ey)[0]:.1f},{P(0, ey)[1]:.1f} Z" fill="#fff" stroke="{FACE_E}" stroke-width="1.3"/>')
            f.raw(f'<path d="M{P(ex - 5, ey - 4)[0]:.1f},{P(0, ey - 4)[1]:.1f} Q{P(ex, ey - 8)[0]:.1f},{P(0, ey - 8)[1]:.1f} {P(ex + 5, ey - 4)[0]:.1f},{P(0, ey - 4)[1]:.1f} Z" fill="{FACE_E}"/>')
    # nose
    f.path(T.curve([P(-2, -14), P(-4, 0), P(-8, 11)]), FACE_E, 1.3, rough=False)
    f.path(f'M{P(-9, 12)[0]:.1f},{P(0, 12)[1]:.1f} Q{P(0, 19)[0]:.1f},{P(0, 19)[1]:.1f} {P(9, 12)[0]:.1f},{P(0, 12)[1]:.1f}', FACE_E, 1.3, rough=False)
    # mouth and nasolabial folds
    my = 42
    cl = [0, 0]
    if mouth in ('smile', 'lower', 'puff', 'n', 'neck'):
        for i, sx in enumerate((-1, 1)):
            if mouth == 'smile':
                cl[i] = 6 if droop[i] else -6
            elif mouth == 'neck':
                cl[i] = 7
            else:
                cl[i] = 4 if droop[i] else 0
    w = 22 if mouth in ('smile', 'lower', 'neck') else 17
    if mouth == 'puff':
        w = 11
        for sx in (-1, 1):
            f.raw(f'<ellipse cx="{P(sx * 40, 34)[0]:.1f}" cy="{P(0, 34)[1]:.1f}" rx="{20 * s:.1f}" ry="{18 * s:.1f}" fill="#f0cdb5" opacity=".6"/>')
            f.path(T.curve([P(sx * 26, 14), P(sx * 52, 22), P(sx * 60, 42), P(sx * 50, 58)]), SKIN_E, 1.3, op=0.8, rough=False)
    L, R = P(-w, my + cl[0]), P(w, my + cl[1])
    if mouth == 'lower':
        f.raw(f'<path d="M{L[0]:.1f},{L[1]:.1f} Q{cx:.1f},{P(0, my - 2)[1]:.1f} {R[0]:.1f},{R[1]:.1f} Q{cx:.1f},{P(0, my + 30)[1]:.1f} {L[0]:.1f},{L[1]:.1f} Z" fill="#5b2d2b" stroke="{FACE_E}" stroke-width="1.3"/>')
        f.raw(f'<path d="M{P(-14, my + 5)[0]:.1f},{P(0, my + 5)[1]:.1f} L{P(14, my + 5)[0]:.1f},{P(0, my + 5)[1]:.1f} L{P(12, my + 11)[0]:.1f},{P(0, my + 11)[1]:.1f} L{P(-12, my + 11)[0]:.1f},{P(0, my + 11)[1]:.1f} Z" fill="#fffdf6" stroke="#8c8578" stroke-width=".9"/>')
        for x in (-8, -3, 3, 8):
            f.raw(f'<line x1="{P(x, my + 5)[0]:.1f}" y1="{P(0, my + 5)[1]:.1f}" x2="{P(x, my + 11)[0]:.1f}" y2="{P(0, my + 11)[1]:.1f}" stroke="#8c8578" stroke-width=".8"/>')
    elif mouth == 'smile':
        f.raw(f'<path d="M{L[0]:.1f},{L[1]:.1f} Q{cx:.1f},{P(0, my + 14)[1]:.1f} {R[0]:.1f},{R[1]:.1f} Q{cx:.1f},{P(0, my + 3)[1]:.1f} {L[0]:.1f},{L[1]:.1f} Z" fill="#fff" stroke="{FACE_E}" stroke-width="1.5"/>')
    else:
        f.path(f'M{L[0]:.1f},{L[1]:.1f} Q{cx:.1f},{P(0, my + 2)[1]:.1f} {R[0]:.1f},{R[1]:.1f}', FACE_E, 1.8, rough=False)
    for i, sx in enumerate((-1, 1)):
        if mouth == 'puff':
            continue
        if droop[i]:
            f.path(T.curve([P(sx * 13, 17), P(sx * 19, 28), P(sx * 21, 36)]), FACE_E, 1.0, op=0.35, rough=False)
        else:
            deep = 1.5 if mouth == 'smile' else 1.1
            f.path(T.curve([P(sx * 12, 15), P(sx * (24 + (4 if mouth == 'smile' else 0)), 28), P(sx * (w + 5), my + cl[i] + 4)]), FACE_E, deep, op=0.8, rough=False)


def fig06():
    f = Fig('06', 1000, 2300, 'Screening the facial nerve', '面神经筛查')
    f.bi(40, 122, "Faces from the front: the patient's right is on your left. Branches as in this week's chapter (2.3, 2.4 and review question).",
         '正面：患者右侧在你的左侧。分支按本周章节（2.3、2.4 和复习题）。', 14, ZH, 'start', '400')
    panel(f, 40, 186, 'A. Six movements, top to bottom of the face', 'A. 六个动作，从面部上方到下方')
    moves = [
        ('Raise the eyebrows', '抬眉', 'Temporal branches: frontalis', '颞支：额肌', dict(brow=('up', 'up'))),
        ('Close the eyes tightly', '用力闭眼', 'Zygomatic (and temporal) branches: orbicularis oculi', '颧支（及颞支）：眼轮匝肌', dict(eye=('shut', 'shut'))),
        ('Smile', '微笑', 'Buccal (and zygomatic) branches: zygomaticus major', '颊支（及颧支）：颧大肌', dict(mouth='smile')),
        ('Puff out the cheeks', '鼓腮', 'Buccal branches: buccinator, orbicularis oris', '颊支：颊肌、口轮匝肌', dict(mouth='puff')),
        ('Show the lower teeth', '露出下牙', 'Marginal mandibular branch: lower lip', '下颌缘支：下唇', dict(mouth='lower')),
        ('Tense the skin of the neck', '绷紧颈部皮肤', 'Cervical branch: platysma', '颈支：颈阔肌', dict(mouth='neck', neck=True)),
    ]
    y0 = 236
    cw, ch = 300, 330
    for i, (en, zh, ben, bzh, kw) in enumerate(moves):
        x = 40 + (i % 3) * (cw + 10)
        y = y0 + (i // 3) * (ch + 14)
        f.raw(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
        f.circle(x + 22, y + 24, 11, NUM, '#fff', 1.6)
        f.text(x + 22, y + 28.5, str(i + 1), 12, '#fff', 'middle', '700')
        f.bi(x + 42, y + 29, en, zh, 14.5, INK, 'start', '700', gap=18, zsize=13)
        face(f, x + cw / 2, y + (146 if kw.get('neck') else 160), 1.08 if not kw.get('neck') else 1.0, **kw)
        yy = y + ch - 40
        for ln in T.wrap(ben, 40):
            f.text(x + 16, yy, ln, 12.5, NUM, 'start', '600'); yy += 16
        f.text(x + 16, yy, bzh, 12, ZH, 'start', '400', 'zh-CN')
    y = y0 + 2 * ch + 14 + 30
    y = cardn(f, 40, y, 920, None, "The chapter's screening table (4.5) lists movements 1 to 5 and expects all of them to be symmetrical; its branch table (2.3) and review question add 6. Asymmetry often shows best while the patient talks and smiles naturally: on a weak side the nasolabial fold is flatter and the eye opening wider (MSD Manual).",
              '章节筛查表（4.5）列出动作 1～5，正常时都应对称；分支表（2.3）和复习题另加了动作 6。不对称常在患者自然说话和微笑时最明显：无力一侧鼻唇沟变浅、睑裂变宽（MSD 手册）。', GREY)
    y += 26
    # ---- B: peripheral or central
    panel(f, 40, y, 'B. Weak right side: is the forehead involved?', 'B. 右侧无力：前额是否受累？')
    y += 50
    colx = (430, 760)
    for j, (en, zh, col) in enumerate([('Peripheral (lower motor neuron)', '周围性（下运动神经元）', GLI), ('Central (upper motor neuron)', '中枢性（上运动神经元）', NUM)]):
        f.bi(colx[j], y, en, zh, 14.5, col, 'middle', '700', gap=18, zsize=13)
    f.bi(colx[0], y + 40, 'facial nerve or its nucleus, same side; e.g. Bell palsy', '面神经或其核，同侧；如贝尔麻痹', 12, GREY, 'middle', '400', gap=15, zsize=11.5)
    f.bi(colx[1], y + 40, 'brain above the nucleus, opposite side; e.g. stroke', '核以上的脑部，对侧；如脑卒中', 12, GREY, 'middle', '400', gap=15, zsize=11.5)
    y += 76
    rows = [
        ('Raise the eyebrows', '抬眉', dict(brow=('flat', 'up')), dict(brow=('up', 'up')),
         ('Right forehead: weak or no wrinkles', '右侧前额皱纹弱或不起皱'), ('Both sides wrinkle', '两侧都起皱')),
        ('Close the eyes tightly', '用力闭眼', dict(eye=('bell', 'shut')), dict(eye=('shut', 'shut')),
         ('Right eye closes weakly or not fully; eyeball rolls up', '右眼闭合无力或闭不全；眼球上翻'), ('Both close', '两眼都能闭上')),
        ('Smile', '微笑', dict(mouth='smile', droop=(True, False)), dict(mouth='smile', droop=(True, False)),
         ('Right corner droops; fold flat', '右口角下垂；鼻唇沟变浅'), ('Right corner droops; fold flat', '右口角下垂；鼻唇沟变浅')),
    ]
    rh = 250
    for i, (en, zh, kp, kc, (pe, pz), (ce, cz)) in enumerate(rows):
        yy = y + i * (rh + 10)
        f.raw(f'<rect x="40" y="{yy}" width="920" height="{rh}" rx="10" fill="#fcfaf4" stroke="{FRAME}" stroke-width="1.4"/>')
        f.bi(58, yy + 34, en, zh, 15, INK, 'start', '700', gap=19, zsize=13.5)
        face(f, colx[0], yy + 108, 0.95, **kp)
        face(f, colx[1], yy + 108, 0.95, **kc)
        f.bi(colx[0], yy + rh - 30, pe, pz, 13, GLI, 'middle', '600', gap=16, zsize=12)
        f.bi(colx[1], yy + rh - 30, ce, cz, 13, NUM, 'middle', '600', gap=16, zsize=12)
    f.raw(f'<line x1="595" y1="{y + 6}" x2="595" y2="{y + 3 * rh + 14}" stroke="{FRAME}" stroke-width="1.4" stroke-dasharray="5 5"/>')
    y += 3 * (rh + 10) + 20
    y = cardn(f, 40, y, 920, None, "Why: in the chapter's explanation the part of the facial nucleus for the upper face receives input from both sides of the brain, so a lesion above the nucleus spares the forehead; a lesion of the nerve cuts every fibre to that half of the face.",
              '原因：按章节的解释，支配面上部的面神经核团接受双侧大脑的纤维，所以核以上的病变不累及前额；面神经本身的病变则阻断到这半侧面部的全部纤维。', INK)
    y = cardn(f, 40, y, 920, None, 'Sparing is relative, not absolute. In 92 people with central facial palsy after an ischaemic stroke, 70 (76%) had some upper-face weakness, usually milder than the lower face, and a central eye can close weakly. A small stroke in the pons, where the facial nucleus lies, can weaken the whole half of the face like Bell palsy.',
              '不受累是相对的，不是绝对的。在 92 名缺血性脑卒中后出现中枢性面瘫的患者中，70 人（76%）面上部也有一定无力，通常比面下部轻；中枢性面瘫时眼睛也可能闭合无力。脑桥（面神经核所在）的小卒中可以像贝尔麻痹一样累及整个半侧面部。', GREY)
    y += 20
    # ---- C: what else to ask and when to refer
    panel(f, 40, y, 'C. Also ask, and when it is not Bell palsy', 'C. 还要问什么，什么情况不是贝尔麻痹')
    y += 50
    y1 = cardn(f, 40, y, 440, None, 'Ask: does food taste different on one side of the tongue (front two-thirds: chorda tympani)? Do sounds seem too loud on one side (stapedius)? Is the eye dry? Depending on how far up the nerve the lesion is, these can come with the weakness (chapter 4.4).',
               '问：舌一侧（前三分之二：鼓索）的味道是否不同？一侧听声音是否太响（镫骨肌）？眼睛是否干？按面神经受累位置的高低，这些可伴随面瘫出现（章节 4.4）。', INK)
    y1 = cardn(f, 40, y1, 440, None, 'Grade the weakness with House-Brackmann, from I (normal) to VI (no movement).', '用 House-Brackmann 分级评估无力程度，从 I 级（正常）到 VI 级（完全不动）。', INK)
    y2 = cardn(f, 520, y, 440, None, "Urgent assessment for stroke: the forehead is spared (chapter figure 14); other cranial nerves or other neurological signs are affected (our reading of StatPearls).",
               '按脑卒中紧急评估：前额不受累（章节图 14）；其他脑神经或其他神经系统体征也受累（我们对 StatPearls 的理解）。', GLI)
    y2 = cardn(f, 520, y2, 440, None, "Prompt medical review (chapter 4.4; AAFP 2023): weakness grows slowly over weeks; blisters in or around the ear; both sides are weak.",
               '应尽快就医（章节 4.4；AAFP 2023）：无力在数周内缓慢加重；耳内或耳周疱疹；双侧无力。', GLI)
    y2 = cardn(f, 520, y2, 440, None, 'An eye that cannot close needs protecting: lubricating drops by day, taped shut at night (chapter 4.4).', '闭不上的眼要保护：白天用人工泪液，夜间用胶布贴合（章节 4.4）。', GREY)
    f.h = max(y1, y2) + 70
    return refoot(f.save('面神经筛查'), ["Simplified faces; nerve course: chapter figure 10.", "Sources: this week's chapter 2.3, 2.4, 4.4, 4.5, figure 14; MSD Manual; StatPearls; AAFP 2023; Wongwandee 2025; Min 2019."],
                  ['面部为简化画法；神经走行见章节图 10。', '来源：本周章节 2.3、2.4、4.4、4.5、图 14；MSD 手册；StatPearls；AAFP 2023；Wongwandee 2025；Min 2019。'])


# ------------------------------------------------------------------ figure 07: how far the numbers go
SENS_C, SPEC_C, REL_C = '#1f5f8b', '#d39b2a', '#2f7f8f'
ACC7 = [   # (name en, zh, what is tested en, zh, study, sens, spec, kind)
    ('Disc displacement without reduction, limited opening', '不可复性关节盘移位，伴张口受限', 'history of locking + assisted opening under 40 mm', '绞锁病史 + 被动张口小于 40 mm', 'Schiffman 2014', 80, 97, 'D'),
    ('Arthralgia', '关节痛', 'history + familiar pain on joint palpation or movement', '病史 + 关节触诊或运动引出熟悉的疼痛', 'Schiffman 2014', 89, 98, 'D'),
    ('Disc displacement with reduction', '可复性关节盘移位', 'history of joint noise + a click found on examination', '关节音病史 + 检查摸到弹响', 'Schiffman 2014', 34, 92, 'D'),
    ('Myalgia', '肌痛', 'history + familiar pain on muscle palpation or opening', '病史 + 肌肉触诊或张口引出熟悉的疼痛', 'Schiffman 2014', 90, 99, 'D'),
    ('Myofascial pain with referral', '伴牵涉的肌筋膜痛', 'as myalgia + pain beyond the muscle pressed', '同肌痛 + 疼痛超出被按肌肉', 'Schiffman 2014', 86, 98, 'D'),
    ('Familiar headache on temporalis palpation', '触诊颞肌引出熟悉的头痛', 'for headache attributed to TMD; palpation was part of the reference', '对 TMD 相关头痛；触诊本身是参考标准的一部分', 'Schiffman 2012', 97, 83, 'S'),
    ('Algometer at the lateral pole', '外侧极处的压力痛觉计', '1.36 kgf/cm², for moderate to severe joint pain (a device, not a finger)', '1.36 kgf/cm²，对中重度关节痛（仪器，不是手指）', 'Cunha 2014 †', 70, 89.7, 'S'),
    ('Facial sensory deficit', '面部感觉缺失', 'for a secondary cause in people with trigeminal neuralgia', '在三叉神经痛患者中提示继发性原因', 'Cruccu 2008', 37, 98, 'S'),
]
REL7 = [   # (name en, zh, statistic, value or None, lo, hi, study en, note zh)
    ('Mouth opening, three measures', '张口度，三种测量', 'ICC', None, 0.96, 0.99, 'Skeie 2018: 2 trainees vs a reference examiner', '2 位受训者对照参照检查者'),
    ('Arthralgia (whole diagnosis)', '关节痛（整条诊断）', 'kappa', 0.86, 0.75, 0.97, 'Schiffman 2014: 46 patients, 6 examiners', '46 名患者、6 位检查者'),
    ('Disc displacement with reduction', '可复性关节盘移位', 'kappa', 0.58, 0.33, 0.84, 'Schiffman 2014: same sample', '同一样本'),
    ('Joint pain on palpation (single finding)', '触诊关节痛（单项发现）', 'kappa', 0.42, 0.29, 0.55, 'Look 2010: 180 participants, 6 examiners per exercise', '180 名受试者、每次 6 位检查者'),
    ('Familiar joint pain on palpation (single finding)', '触诊引出熟悉的关节痛（单项发现）', 'kappa', None, 0.86, 0.89, 'Schiffman 2010: calibration sample of 27 participants; 1 lb and 2 lb', '校准样本 27 人；1 磅和 2 磅压力'),
    ('Myalgia (whole diagnosis)', '肌痛（整条诊断）', 'kappa', 0.94, 0.83, 1.00, 'Schiffman 2014: 46 patients, 6 examiners', '46 名患者、6 位检查者'),
    ('Pain on palpation, one muscle zone', '触诊疼痛，单个肌肉分区', 'kappa', None, 0.27, 0.87, 'Skeie 2018: six zones, 2 trainees', '六个分区、2 位受训者'),
    ('House-Brackmann grade, from videos', 'House-Brackmann 分级，看视频', 'kappa', None, 0.403, 0.495, 'Mengi 2024: 35 adults, 6 raters', '35 名成人、6 位评估者'),
    ('NIHSS facial palsy item', 'NIHSS 面瘫项目', 'modified kappa', 0.65, None, None, 'Josephson 2006 †: 7,405 raters, videos', '7405 名评分者，录像'),
]


def fig07():
    RH = 96
    top = 330
    f = Fig('07', 1000, 3000, 'How far do the numbers go? The six tests', '数字能说明多少：六项检查')
    panel(f, 40, 120, 'A. Accuracy against a reference standard', 'A. 与参考标准比较的准确性')
    f.raw(f'<rect x="40" y="176" width="24" height="15" fill="{SENS_C}"/>')
    f.bi(72, 189, 'Sensitivity: people with the target condition who test positive', '敏感度：有目标疾病的人中检查阳性的比例', 13, INK, 'start', '400', gap=19, zsize=12)
    f.raw(f'<rect x="40" y="226" width="24" height="15" fill="{SPEC_C}"/>')
    f.bi(72, 239, 'Specificity: people without it who test negative', '特异度：没有这个病的人中检查阴性的比例', 13, INK, 'start', '400', gap=19, zsize=12)
    x0, x1 = 600, 900
    sx = lambda v: x0 + (x1 - x0) * v / 100
    yb = top + len(ACC7) * RH
    for v in range(0, 101, 25):
        x = sx(v)
        f.raw(f'<line x1="{x:.0f}" y1="{top - 16}" x2="{x:.0f}" y2="{yb - 22}" stroke="#ddd8cc" stroke-width="1.2"/>')
        f.text(x, top - 24, f'{v}%', 12, GREY, 'middle', '400')
    for i, (en, zh, wen, wzh, study, se, sp, kind) in enumerate(ACC7):
        y = top + i * RH
        if i == 5:
            f.raw(f'<line x1="40" y1="{y - 22}" x2="960" y2="{y - 22}" stroke="{GREY}" stroke-width="1.4" stroke-dasharray="6 4"/>')
        col = NUM if kind == 'D' else GLI
        badge_en = 'whole diagnosis' if kind == 'D' else 'single finding'
        f.raw(f'<rect x="40" y="{y - 4}" width="5" height="{RH - 30}" fill="{col}"/>')
        f.text(54, y + 8, en, 14, INK, 'start', '700')
        f.text(54, y + 26, zh, 12.5, ZH, 'start', '600', 'zh-CN')
        f.text(54, y + 44, wen, 12, INK, 'start', '400')
        f.text(54, y + 60, wzh + f'  ·  {study}', 11.5, GREY, 'start', '400', 'zh-CN')
        for k, (val, c) in enumerate(((se, SENS_C), (sp, SPEC_C))):
            yy = y + k * 28
            f.raw(f'<rect x="{x0}" y="{yy}" width="{max(sx(val) - x0, 2):.1f}" height="21" rx="3" fill="{c}"/>')
            f.text(sx(val) + 7, yy + 16, f'{val:g}%', 13, INK, 'start', '700')
        if i < len(ACC7) - 1 and i != 4:
            f.raw(f'<line x1="40" y1="{y + RH - 22}" x2="960" y2="{y + RH - 22}" stroke="#ece7dc" stroke-width="1"/>')
    f.bi(54, top - 40, 'Above the dashed line: whole DC/TMD diagnoses (history plus examination) against expert consensus', '虚线以上：DC/TMD 整条诊断（病史加检查），参照专家共识', 12.5, NUM, 'start', '600', gap=17, zsize=12)
    y = yb + 4
    y = cardn(f, 40, y, 920, None, "Below the line: single findings, each with a narrow question. † Abstract only. No accuracy figure was found for the opening path alone (in adults with TMD), palpation through the ear canal, the three-finger screen (only a correlation, r = 0.75), the bedside sensory tests against a clinical reference (the sensory-deficit bar above answers only whether trigeminal neuralgia has a secondary cause), the corneal reflex, the jaw jerk, or forehead sparing.",
              '虚线以下：单项发现，各自回答一个较窄的问题。† 只读了摘要。以下检查没有找到准确性数据：单看张口轨迹（成人 TMD）、经外耳道触诊、三指法（只有相关性 r = 0.75）、床旁感觉检查相对临床参考标准的准确性（上面的感觉缺失只回答三叉神经痛是否有继发性原因）、角膜反射、下颌反射、前额不受累。', GREY)
    y += 30
    # ---- B: reliability
    panel(f, 40, y, 'B. Do two examiners agree? Reliability', 'B. 两位检查者是否一致：信度')
    y += 50
    f.text(40, y, 'ICC for millimetres, kappa for yes-or-no findings and grades; 1 = perfect agreement, 0 = chance (kappa) or none (ICC)', 12, GREY, 'start', '400')
    f.text(40, y + 18, '毫米数据用 ICC，是或否的发现和分级用 kappa；1 = 完全一致，0 = 只靠机会（kappa）或毫无一致（ICC）', 11.5, ZH, 'start', '400', 'zh-CN')
    rx0, rx1 = 620, 920
    rsx = lambda v: rx0 + (rx1 - rx0) * v
    rt = y + 80
    RB = 96
    rb = rt + len(REL7) * RB
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        x = rsx(v)
        f.raw(f'<line x1="{x:.0f}" y1="{rt - 16}" x2="{x:.0f}" y2="{rb - 22}" stroke="#ddd8cc" stroke-width="1.2"/>')
        f.text(x, rt - 24, f'{v:g}', 12, GREY, 'middle', '400')
    for i, (men, mzh, stat, val, lo, hi, sen, szh) in enumerate(REL7):
        yy = rt + i * RB
        if i:
            f.raw(f'<line x1="40" y1="{yy - 24}" x2="960" y2="{yy - 24}" stroke="#ece7dc" stroke-width="1"/>')
        f.text(40, yy + 4, men, 14, INK, 'start', '700')
        f.text(40, yy + 23, mzh, 12.5, ZH, 'start', '600', 'zh-CN')
        f.text(40, yy + 41, sen, 12, GREY, 'start', '400')
        f.text(40, yy + 58, szh, 11.5, GREY, 'start', '400', 'zh-CN')
        if val is None:
            f.raw(f'<rect x="{rsx(lo):.1f}" y="{yy + 1}" width="{max(rsx(hi) - rsx(lo), 6):.1f}" height="14" rx="7" fill="{REL_C}"/>')
            f.text((rsx(lo) + rsx(hi)) / 2, yy + 36, f'{stat} {lo:g}–{hi:g}', 13, INK, 'middle', '700')
            continue
        if lo is not None:
            f.raw(f'<line x1="{rsx(lo):.1f}" y1="{yy + 8}" x2="{rsx(hi):.1f}" y2="{yy + 8}" stroke="{REL_C}" stroke-width="3"/>')
        f.raw(f'<circle cx="{rsx(val):.1f}" cy="{yy + 8}" r="8" fill="{REL_C}"/>')
        f.text(rsx(val), yy + 36, f'{stat} {val:g}', 13, INK, 'middle', '700')
    y = rb
    y = cardn(f, 40, y, 920, None, 'Dot: one value; line: its 95% confidence interval; bar: the range of several values. The rows come from several different studies; compare values only within one study. Within one study, pain on palpation mostly agreed a little less well than the matching pain diagnosis (Look 2010: joint pain 0.42, arthralgia 0.55); familiar joint pain in the revised RDC/TMD (0.86 and 0.89, arthralgia 0.81) is the exception. Disc displacement with reduction reached only 0.58, and the opening measurement (ICC 0.96 to 0.99) is highly reliable but uses a different statistic. Other House-Brackmann studies report 93% raw same-day agreement † (not corrected for chance) and weighted kappa above 0.80 on photographs; a review reports lower NIHSS values (0.38, 0.25). † Abstract only.',
              '圆点：单个数值；线：95% 置信区间；条：几个数值的范围。各行来自几项不同的研究，只在同一研究内比较数值。在同一研究内，触诊引出的疼痛，一致性大多比相应的疼痛诊断略低（Look 2010：触诊关节痛 0.42，关节痛诊断 0.55）；修订版 RDC/TMD 中触诊引出熟悉的关节痛（0.86 和 0.89，关节痛诊断 0.81）是例外。可复性关节盘移位只有 0.58；张口度测量（ICC 0.96～0.99）信度很高，但用的是另一种统计量。另有 House-Brackmann 研究报告同日原始一致率 93% †（未校正机会一致）、看照片加权 kappa 高于 0.80；一篇综述报告的 NIHSS 数值更低（0.38、0.25）。† 只读了摘要。', GREY)
    f.h = y + 60
    return refoot(f.save('六项检查的准确性与信度'), 'Numbers as reported by the cited studies; chapter 01 gives each study\'s participants and reference standard.',
                  '数字按所引研究的报告；每项研究的受试者和参考标准见 01 章。', std=False)


def build(out_dir):
    set_out(out_dir)
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
    fig06()
    fig07()
    opening()
    excursion_fig()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
