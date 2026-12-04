#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 8 Friday 2026-12-04: six lumbar special tests, and the lumbopelvic rhythm with feedforward activation said aloud.
Run via pipeline (figures step) or: python3 figures.py <out_dir>.
01 to 05 are new schematic drawings of the test positions; the positions follow the descriptions opened for this pack
(see content.sources), and the angles are illustrative, not to scale. The library chapter has no test figures, and this
project does not edit library/lumbar, so these drawings stay with the daily pack. 06 is a new chart that plots only the
accuracy numbers quoted in chapter 1. 07 is the chapter's figure 14, reused unchanged (DL-03)."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from engine.figlib import *
from engine.figlib.library import copy_library_figure

MUTE = "#6b706a"
SKIN, EDGE = "#fbf1e4", "#3d3a35"            # patient
FAR, FAR_E = "#efe4d4", "#8d867b"            # the patient's far-side limbs
TEST = "#f2c6b4"                             # the limb being tested
EXAM, EXAM_E = "#d9d5cc", "#6f6b63"          # examiner's hands
PALE, PALE_E = "#ece8df", "#b3ada1"          # start position
TABLE, TABLE_E = "#e4ddcf", "#8a8274"
SW = 2.2
FOOT_EN, FOOT_ZH = "Schematic of the test position; body shapes are simplified.", "检查体位示意；人体形状经过简化。"

# body proportions (px at scale 1)
UA, FA, TH, SH, LUMB, THOR, HR = 120, 112, 190, 182, 118, 132, 29


def foot(p, en=FOOT_EN, zh=FOOT_ZH):
    svg = p.read_text(encoding="utf-8")
    svg = svg.replace("Schematic; pathway and layers are simplified.", en).replace("解剖示意；走行与层次经过简化。", zh)
    p.write_text(svg, encoding="utf-8")


def P(p, ang, length):
    """Point at distance length from p along ang (degrees; 0 = viewer's right, 90 = down, -90 = up)."""
    a = math.radians(ang)
    return (p[0] + math.cos(a) * length, p[1] + math.sin(a) * length)


def ang_of(a, b):
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


# ------------------------------------------------------------------ silhouettes drawn as unions
class Body:
    """Every part is drawn twice, first in the outline colour with a thick stroke, then filled on top,
    so overlapping parts merge into one shape with a single outline."""
    def __init__(s, f, fill=SKIN, edge=EDGE, op=None):
        s.f, s.fill, s.edge, s.op, s.parts = f, fill, edge, op, []

    def seg(s, a, b, ra, rb):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        d = (f"M{a[0] + nx * ra:.1f},{a[1] + ny * ra:.1f} L{b[0] + nx * rb:.1f},{b[1] + ny * rb:.1f} "
             f"L{b[0] - nx * rb:.1f},{b[1] - ny * rb:.1f} L{a[0] - nx * ra:.1f},{a[1] - ny * ra:.1f} Z")
        s.parts += [("path", d), ("circle", (a[0], a[1], ra)), ("circle", (b[0], b[1], rb))]
        return s

    def ell(s, cx, cy, rx, ry, rot=0):
        s.parts.append(("ellipse", (cx, cy, rx, ry, rot)))
        return s

    def circ(s, c, r):
        s.parts.append(("circle", (c[0], c[1], r)))
        return s

    def poly(s, pts):
        s.parts.append(("path", "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"))
        return s

    def _el(s, kind, v, fill, stroke, sw):
        st = f'fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else "")
        if kind == "path":
            return f'<path d="{v}" {st}/>'
        if kind == "circle":
            return f'<circle cx="{v[0]:.1f}" cy="{v[1]:.1f}" r="{v[2]:.1f}" {st}/>'
        cx, cy, rx, ry, rot = v
        return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})" {st}/>'

    def draw(s):
        op = f' opacity="{s.op}"' if s.op is not None else ""
        s.f.raw(f"<g{op}>" + "".join(s._el(k, v, s.edge, s.edge, SW * 2) for k, v in s.parts)
                + "".join(s._el(k, v, s.fill, None, 0) for k, v in s.parts) + "</g>")


def leg(f, hip, knee, ankle, foot_ang, s=1.0, fill=SKIN, edge=EDGE, op=None):
    """Thigh, shank and a foot from the ankle along foot_ang (the direction the toes point)."""
    b = Body(f, fill, edge, op)
    b.seg(hip, knee, 25 * s, 17 * s).seg(knee, ankle, 16 * s, 10 * s)
    b.seg(P(ankle, foot_ang + 180, 8 * s), P(ankle, foot_ang, 44 * s), 10 * s, 7 * s)
    b.draw()


def arm(f, sh, el, wr, s=1.0, fill=SKIN, edge=EDGE, op=None, hand=True):
    b = Body(f, fill, edge, op)
    b.seg(sh, el, 13 * s, 11 * s).seg(el, wr, 10.5 * s, 8.5 * s)
    if hand:
        a = ang_of(el, wr)
        hc = P(wr, a, 13 * s)
        b.ell(hc[0], hc[1], 16 * s, 10 * s, a)
    b.draw()


def trunk(f, hip, chest, sh, s=1.0, fill=SKIN, edge=EDGE):
    """Trunk as two capsules (lumbar part hip->chest, thoracic part chest->shoulder), so it can bend."""
    b = Body(f, fill, edge)
    b.seg(hip, chest, 32 * s, 36 * s).seg(chest, sh, 36 * s, 32 * s)
    b.draw()


def head(f, c, face_ang, s=1.0, neck_from=None):
    """Head at c; face_ang is the direction the nose points; optional neck from neck_from."""
    b = Body(f)
    r = HR * s
    if neck_from is not None:
        b.seg(neck_from, P(c, ang_of(c, neck_from), r * 0.5), 13 * s, 12 * s)
    b.circ(c, r)
    n0, n1, n2 = P(c, face_ang - 26, r - 3 * s), P(c, face_ang, r + 10 * s), P(c, face_ang + 26, r - 3 * s)
    b.poly([n0, n1, n2])
    b.draw()


def exam_hand(f, x, y, ang=0, s=1.0, op=None):
    """Examiner's hand: a mitt centred at (x, y); the fingers point along ang."""
    b = Body(f, EXAM, EXAM_E, op)
    tip, base = P((x, y), ang, 24 * s), P((x, y), ang + 180, 20 * s)
    b.seg(base, tip, 14 * s, 11.5 * s)
    b.seg(P(base, ang - 70, 5 * s), P(base, ang - 30, 27 * s), 6 * s, 5 * s)
    b.draw()


def table(f, x0, x1, y, h=24, legs=True, leg_h=110):
    f.raw(f'<rect x="{x0:.1f}" y="{y:.1f}" width="{x1 - x0:.1f}" height="{h}" rx="6" fill="{TABLE}" stroke="{TABLE_E}" stroke-width="2"/>')
    if legs:
        for x in (x0 + 26, x1 - 26):
            f.raw(f'<rect x="{x - 7:.1f}" y="{y + h:.1f}" width="14" height="{leg_h}" fill="{TABLE}" stroke="{TABLE_E}" stroke-width="2"/>')


def floor(f, x0, x1, y):
    f.path(f"M{x0},{y} L{x1},{y}", "#b8b1a3", 2, rough=False)
    for x in range(int(x0) + 14, int(x1), 26):
        f.path(f"M{x},{y} L{x - 10},{y + 10}", "#cfc8ba", 1.2, rough=False)


def straight(f, a, b, col, w=3.4, dash=None):
    f.arrow(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}", col, w, dash=dash)


def arc_arrow(f, c, r, a0, a1, col, w=3.2, dash=None):
    x0, y0 = P(c, a0, r); x1, y1 = P(c, a1, r)
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    f.arrow(f"M{x0:.1f},{y0:.1f} A{r},{r} 0 {large} {sweep} {x1:.1f},{y1:.1f}", col, w, dash=dash)


def angle_arc(f, c, r, a0, a1, col, text=None, lab_r=None, size=15):
    x0, y0 = P(c, a0, r); x1, y1 = P(c, a1, r)
    sweep = 1 if a1 > a0 else 0
    f.path(f"M{x0:.1f},{y0:.1f} A{r},{r} 0 0 {sweep} {x1:.1f},{y1:.1f}", col, 2, rough=False)
    if text:
        lx, ly = P(c, (a0 + a1) / 2, lab_r or r + 24)
        f.text(lx, ly + 5, text, size, col, "middle", "700")


def pain(f, x, y, s=1.0, col=RED, op=None):
    """A small star marking where a positive test hurts."""
    pts = []
    for k in range(10):
        r = (13 if k % 2 == 0 else 5.5) * s
        a = math.radians(-90 + k * 36)
        pts.append(f"{x + math.cos(a) * r:.1f},{y + math.sin(a) * r:.1f}")
    o = f' opacity="{op}"' if op is not None else ""
    f.raw(f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="#fff" stroke-width="1.5"{o}/>')


def legend(f, x, y, items=("exam", "patient", "hand", "pain")):
    f.markers = getattr(f, "markers", set()) | {RED, BLUE}
    cx = x
    for it in items:
        if it == "exam":
            f.raw(f'<line x1="{cx}" y1="{y}" x2="{cx + 40}" y2="{y}" stroke="{RED}" stroke-width="3.4" marker-end="url(#{f.id("m" + RED.strip("#"))})"/>')
            f.bi(cx + 52, y + 5, "Examiner moves or presses", "检查者移动或施压", 14, INK, weight="400"); cx += 290
        elif it == "patient":
            f.raw(f'<line x1="{cx}" y1="{y}" x2="{cx + 40}" y2="{y}" stroke="{BLUE}" stroke-width="3.4" marker-end="url(#{f.id("m" + BLUE.strip("#"))})"/>')
            f.bi(cx + 52, y + 5, "Patient moves", "病人自己动", 14, INK, weight="400"); cx += 210
        elif it == "hand":
            exam_hand(f, cx + 16, y, 0, 0.6)
            f.bi(cx + 46, y + 5, "Examiner's hand", "检查者的手", 14, INK, weight="400"); cx += 210
        elif it == "pain":
            pain(f, cx + 10, y)
            f.bi(cx + 30, y + 5, "Where a positive test hurts", "阳性时疼痛的部位", 14, INK, weight="400"); cx += 270
        elif it == "start":
            b = Body(f, PALE, PALE_E); b.seg((cx, y), (cx + 34, y), 8, 8); b.draw()
            f.bi(cx + 50, y + 5, "Start position", "起始位置", 14, INK, weight="400"); cx += 200


def panel_title(f, x, y, en, zh, col=INK):
    f.bi(x, y, en, zh, 19, col, gap=25, zsize=15)


def note(f, x, y, en, zh, col=MUTE, size=14, anchor="start"):
    f.bi(x, y, en, zh, size, col, weight="400", anchor=anchor)


def notes(f, x, y, en_lines, zh_lines, col=INK, size=13, gap=None):
    """Several English lines, then the Chinese lines beneath."""
    gap = gap or size + 6
    for i, t in enumerate(en_lines):
        f.text(x, y + i * gap, t, size, col, "start", "400")
    y2 = y + len(en_lines) * gap + 2
    for i, t in enumerate(zh_lines):
        f.text(x, y2 + i * gap, t, size - 1, ZH, "start", "400", lang="zh-CN")
    return y2 + len(zh_lines) * gap


def label(f, x, y, en, zh, col=INK, size=14, anchor="start", weight="600"):
    f.bi(x, y, en, zh, size, col, anchor=anchor, weight=weight)


# ------------------------------------------------------------------ poses
def person(f, J, s=1.0, near_leg_fill=SKIN, far_leg_fill=FAR, near_arm=True, far_arm=True, arms_front=True):
    """Draw a side-view person from joints: hip, chest, sh, head (centre), face (nose direction),
    nleg/fleg = (knee, ankle, toe direction), narm/farm = (elbow, wrist). Far-side limbs are paler."""
    fe = FAR_E if far_leg_fill == FAR else EDGE
    if far_arm and "farm" in J:
        arm(f, J["sh"], *J["farm"], s, FAR, FAR_E)
    leg(f, J["hip"], *J["fleg"], s, far_leg_fill, fe)
    trunk(f, J["hip"], J["chest"], J["sh"], s)
    head(f, J["head"], J["face"], s, neck_from=J["sh"])
    if not arms_front and near_arm and "narm" in J:
        arm(f, J["sh"], *J["narm"], s)
    leg(f, J["hip"], *J["nleg"], s, near_leg_fill)
    if arms_front and near_arm and "narm" in J:
        arm(f, J["sh"], *J["narm"], s)


def straight_leg(hip, theta, s):
    """Leg with the knee straight, raised theta degrees from horizontal toward the viewer's right (lying, feet right)."""
    k = P(hip, -theta, TH * s); a = P(k, -theta, SH * s)
    return k, a, -theta - 90


def supine_J(sh, s=1.0, near=0, far=0, dorsi=False):
    """Supine, head to the LEFT; sh = shoulder joint. near/far = hip flexion of each straight leg."""
    hip = (sh[0] + (LUMB + THOR) * s, sh[1] + 2 * s)
    chest = (sh[0] + THOR * s, sh[1] - 2 * s)
    nk, na, nf = straight_leg(hip, near, s)
    fk, fa, ff = straight_leg(hip, far, s)
    el = P(sh, 5, UA * s); wr = P(el, 2, FA * s)
    fel = P(sh, -2, UA * s); fwr = P(fel, -1, FA * s)
    return dict(hip=hip, chest=chest, sh=sh, head=(sh[0] - 58 * s, sh[1] - 6 * s), face=-90,
                nleg=(nk, na, nf - (22 if dorsi else 0)), fleg=(fk, fa, ff), narm=(el, wr), farm=(fel, fwr))


def prone_J(sh, s=1.0, knee_flex=0, hip_ext=0):
    """Prone, head to the LEFT, face down; the near leg may bend at the knee and lift into hip extension."""
    hip = (sh[0] + (LUMB + THOR) * s, sh[1] + 2 * s)
    chest = (sh[0] + THOR * s, sh[1] + 1 * s)
    fk = P(hip, 0, TH * s); fa = P(fk, 0, SH * s)
    d = -hip_ext
    nk = P(hip, d, TH * s); na = P(nk, d - knee_flex, SH * s)
    toe = (d - knee_flex) + 90 if knee_flex else 90
    el = P(sh, 6, UA * s); wr = P(el, 3, FA * s)
    return dict(hip=hip, chest=chest, sh=sh, head=(sh[0] - 58 * s, sh[1] + 2 * s), face=90,
                nleg=(nk, na, toe), fleg=(fk, fa, 90), narm=(el, wr), farm=(P(sh, 2, UA * s), P(P(sh, 2, UA * s), 1, FA * s)))



# ------------------------------------------------------------------ 01 straight leg raise and crossed straight leg raise
def f01():
    f = Fig("01", 1400, 1000, "Straight leg raise and crossed straight leg raise", "直腿抬高试验与交叉直腿抬高试验")
    legend(f, 40, 118)
    sc = 0.78
    # A
    panel_title(f, 40, 192, "A. Straight leg raise", "A. 直腿抬高试验")
    note(f, 40, 250, "Supine, no pillow. The symptomatic leg is raised with the knee straight.",
         "仰卧，不垫枕。伸直膝关节，抬起有症状的一侧下肢。", INK, 14)
    ty = 640
    table(f, 50, 740, ty)
    th = 50
    J = supine_J((150, ty - 30), sc, near=th, dorsi=True)
    hip0 = J["hip"]
    band = [hip0, P(hip0, -30, 300), P(hip0, -50, 300), P(hip0, -70, 300)]
    f.raw(f'<path d="M{hip0[0]:.1f},{hip0[1]:.1f} L{band[1][0]:.1f},{band[1][1]:.1f} A300,300 0 0 0 {band[3][0]:.1f},{band[3][1]:.1f} Z" '
          f'fill="{GOLD}" opacity="0.13"/>')
    for a_ in (-30, -70):
        e = P(hip0, a_, 300)
        f.path(f"M{hip0[0]:.1f},{hip0[1]:.1f} L{e[0]:.1f},{e[1]:.1f}", GOLD, 1.2, dash="3 5", rough=False)
    for a_, lab in ((-30, "30°"), (-70, "70°")):
        e = P(hip0, a_, 322)
        f.text(e[0], e[1] + 5, lab, 14, GOLD, "middle", "700")
    person(f, J, sc, near_leg_fill=TEST)
    hip, (knee, ank, toe) = J["hip"], J["nleg"]
    exam_hand(f, *P(ank, -th + 90, 20 * sc), -th, 0.8)                 # distal hand cups the heel from behind
    exam_hand(f, *P(mid(hip, knee, 0.86), -th - 90, 30 * sc), -th, 0.75)   # proximal hand on the front of the distal thigh
    f.path(f"M{hip[0]:.1f},{hip[1]:.1f} L{hip[0] + 170:.1f},{hip[1]:.1f}", GOLD, 1.6, dash="6 5", rough=False)
    angle_arc(f, hip, 120, 0, -th, GOLD, "θ", 150, 17)
    arc_arrow(f, hip, 345, -14, -44, RED)
    pain(f, *P(mid(knee, ank), -th + 90, 30))
    pain(f, *P(mid(hip, knee), -th + 90, 32))
    tp = P(ank, toe, 48)
    arc_arrow(f, ank, 62, toe + 46, toe + 6, RED, 2.6)
    label(f, 560, 300, "Sensitising: ankle dorsiflexion", "加强动作：踝背屈", RED, 14)
    f.leader(600, 314, tp[0] + 4, tp[1] + 4, RED)
    note(f, 40, 790, "θ: the hip angle at which the leg pain appears is recorded.", "θ：记录出现腿痛时的屈髋角度。", MUTE, 14)
    note(f, 40, 832, "One hand lifts at the heel; the other, on the front of the thigh, keeps the knee straight.",
         "一只手托住足跟抬腿，另一只手放在大腿前面，保持膝关节伸直。", MUTE, 14)
    note(f, 40, 874, "Shaded: the 30° to 70° range Physiopedia gives; other sources use other angles.",
         "阴影：Physiopedia 给的 30° 到 70°；其他来源用的角度不同。", MUTE, 14)
    # B
    f.path("M770,170 L770,900", "#ddd8cc", 1.4, rough=False)
    panel_title(f, 800, 192, "B. Crossed straight leg raise", "B. 交叉直腿抬高试验")
    note(f, 800, 250, "The leg WITHOUT symptoms is raised (far leg here);", "抬起的是没有症状的那一侧（图中远侧下肢）；", INK, 14)
    note(f, 800, 290, "a positive test reproduces pain in the symptomatic leg.", "阳性时疼痛出现在有症状的一侧。", INK, 14)
    s2 = 0.62
    ty2 = 640
    table(f, 790, 1370, ty2, legs=True)
    J2 = supine_J((875, ty2 - 24), s2, far=40)
    person(f, J2, s2, near_leg_fill=SKIN, far_leg_fill=TEST)
    fk, fa = J2["fleg"][0], J2["fleg"][1]
    exam_hand(f, *P(fa, 50, 16 * s2), -40, 0.65)
    h2 = J2["hip"]
    f.path(f"M{h2[0]:.1f},{h2[1]:.1f} L{h2[0] + 150:.1f},{h2[1]:.1f}", GOLD, 1.6, dash="6 5", rough=False)
    angle_arc(f, h2, 100, 0, -40, GOLD, "40°", 132, 15)
    arc_arrow(f, h2, 280, -12, -36, RED, 2.8)
    nk, na = J2["nleg"][0], J2["nleg"][1]
    pain(f, *P(mid(J2["hip"], nk), 90, 22), 0.9)
    pain(f, *P(mid(nk, na), 90, 18), 0.9)
    label(f, 1000, 712, "Symptomatic leg: pain appears here", "有症状的一侧：疼痛出现在这里", RED, 14)
    label(f, 1120, 360, "Raised: the leg without symptoms", "被抬起：没有症状的一侧", INK, 14)
    foot(f.save("直腿抬高与交叉直腿抬高"))


def mid(a, b, t=0.5):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


# ------------------------------------------------------------------ 02 slump test
def sitting_J(hip, s=1.0, slump=True, neck_flex=False, knee_ext=0, dorsi=False):
    """Sitting on the table edge, facing RIGHT; thighs along the table, shanks hanging. knee_ext: 0 = knee at 90 degrees,
    90 = knee fully extended."""
    if slump:
        chest = P(hip, -70, LUMB * s); sh = P(chest, -36, THOR * s)
    else:
        chest = P(hip, -91, LUMB * s); sh = P(chest, -88, THOR * s)
    if neck_flex:
        hd, face = P(sh, 8 if slump else -40, 50 * s), 62
    else:
        hd, face = P(sh, -52 if slump else -86, 52 * s), (-8 if slump else 0)
    knee = P(hip, 0, TH * s)
    sd = 90 - knee_ext
    ank = P(knee, sd, SH * s)
    toe = sd - 90 - (20 if dorsi else -8)
    back = P(hip, -100, 70 * s)
    el = P(sh, 128, UA * s) if slump else P(sh, 112, UA * s)
    wr = (back[0] - 24 * s, back[1] + 6 * s)
    return dict(hip=hip, chest=chest, sh=sh, head=hd, face=face, nleg=(knee, ank, toe), fleg=(P(knee, -3, 4), P(ank, -3, 4), toe),
                narm=(el, wr), farm=(P(el, -170, 6), P(wr, -170, 6)))


def f02():
    f = Fig("02", 1400, 980, "Slump test: add one component at a time", "坍塌试验：一次只加一个动作")
    legend(f, 40, 118)
    s = 0.6
    steps = [
        (("1. Slump, then chin to chest", "1. 弓背坍塌，再低头下颌贴胸"),
         (["Hands behind the back. The examiner gives", "gentle overpressure over the shoulders."],
          ["双手放在背后；检查者在双肩上轻轻加压。"]), dict(neck_flex=True, knee_ext=0, dorsi=False)),
        (("2. Extend the knee, then dorsiflex the ankle", "2. 伸膝，再踝背屈"),
         (["The examiner adds each one passively and", "stops adding as soon as the symptoms increase."],
          ["检查者被动地逐个加上，症状一加重就不再往下加。"]), dict(neck_flex=True, knee_ext=86, dorsi=True)),
        (("3. Release the neck: look up", "3. 松开颈部：抬头"),
         (["The examiner lifts the hand off the neck;", "the leg stays as it is. If the reproduced", "symptoms ease, the source is more likely neural."],
          ["检查者把颈部的手拿开，下肢保持不动；", "若诱发的症状减轻，更可能来自神经组织。"]), dict(neck_flex=False, knee_ext=86, dorsi=True)),
    ]
    for i, (ttl, sub, kw) in enumerate(steps):
        x0 = 40 + i * 455
        if i:
            f.path(f"M{x0 - 22},180 L{x0 - 22},880", "#ddd8cc", 1.4, rough=False)
        panel_title(f, x0, 192, *ttl)
        notes(f, x0, 250, sub[0], sub[1])
        ty = 620
        table(f, x0 + 10, x0 + 190, ty, leg_h=150)
        hip = (x0 + 70, ty - 26 * s)
        J = sitting_J(hip, s, slump=True, **kw)
        person(f, J, s, near_leg_fill=TEST if kw["knee_ext"] else SKIN, far_leg_fill=FAR, arms_front=True)
        sh = J["sh"]
        if kw["neck_flex"]:                                                  # step 3: the hand is lifted away (Walsh 2007)
            exam_hand(f, *P(sh, -100, 30 * s), 80, 0.7)
            straight(f, P(sh, -96, 120 * s), P(sh, -96, 58 * s), RED, 3)
        knee, ank, toe = J["nleg"]
        if kw["knee_ext"]:
            exam_hand(f, *P(ank, 90, 22 * s), -90, 0.62)
            if kw["neck_flex"]:                                              # step 3 only holds the leg
                arc_arrow(f, knee, SH * s + 26, 84, 10, RED, 2.6)
            pain(f, *P(mid(knee, ank), 90, 26 * s), 0.9, op=None if kw["neck_flex"] else 0.35)
        if not kw["neck_flex"]:
            arc_arrow(f, sh, 92 * s, 4, -46, BLUE, 2.6)
            label(f, x0 + 250, 700, "Symptoms ease", "症状减轻", RED, 14)
    note(f, 40, 900, "Order follows the sequence the chapter describes; drawings show only the side nearest you.",
         "顺序依照章节描述的步骤；图中只画出靠近你的一侧。", MUTE, 13)
    foot(f.save("坍塌试验"))


# ------------------------------------------------------------------ 03 femoral nerve tension test
def f03():
    f = Fig("03", 1400, 950, "Femoral nerve tension test (prone knee bend)", "股神经牵拉试验（俯卧屈膝试验）")
    legend(f, 40, 118)
    s = 0.66
    for i, (ttl, sub, kf, he) in enumerate([
            (("A. Bend the knee to end range", "A. 屈膝至最大范围"),
             ("The examiner stabilises the pelvis so it cannot tilt forward.", "检查者固定骨盆，防止其向前旋转。"), 115, 0),
            (("B. If nothing yet: extend the hip, knee still bent", "B. 仍无症状：保持屈膝，再伸髋"),
             ("Hip extension stretches the femoral nerve further.", "伸髋进一步牵拉股神经。"), 115, 16)]):
        x0 = 40 + i * 690
        if i:
            f.path(f"M{x0 - 24},180 L{x0 - 24},740", "#ddd8cc", 1.4, rough=False)
        panel_title(f, x0, 192, *ttl)
        note(f, x0, 252, sub[0], sub[1], INK, 13)
        ty = 600
        table(f, x0 + 10, x0 + 640, ty)
        J = prone_J((x0 + 110, ty - 26 * s), s, knee_flex=kf, hip_ext=he)
        person(f, J, s, near_leg_fill=TEST)
        hip, (knee, ank, toe) = J["hip"], J["nleg"]
        exam_hand(f, hip[0] - 40 * s, hip[1] - 44 * s, 90, 0.7)               # on the pelvis
        straight(f, (hip[0] - 40 * s, hip[1] - 150 * s), (hip[0] - 40 * s, hip[1] - 82 * s), RED, 3)
        if not he:                                                           # B: two hands only (pelvis, thigh)
            exam_hand(f, *P(ank, ang_of(knee, ank) + 90, 26 * s), ang_of(knee, ank) + 180 + 90 - 90, 0.66)
            arc_arrow(f, knee, SH * s + 30, -50, -100, RED, 2.6)
        if he:
            exam_hand(f, *P(knee, 90, 30 * s), -90, 0.66)
            straight(f, P(knee, 90, 120 * s), P(knee, 90, 56 * s), RED, 3)
        pain(f, *P(mid(hip, knee), ang_of(hip, knee) + 90, 30 * s), 0.9)
    notes(f, 40, 770, ["Positive: the patient's typical leg pain is reproduced (Suri 2011). Sources differ on where: shooting pain down the leg or into",
                       "the front of the thigh (Physiotutors); the low back, buttock or back of the thigh (Physiopedia's technique section); the groin, the front",
                       "or back of the thigh, the buttock or the low back (Physiopedia's research section, which adds that the pain is usually only in the groin",
                       "and front of the thigh). The star marks the front of the thigh."],
          ["阳性：诱发病人平常的腿痛（Suri 2011）。部位各说不一：沿腿向下或到大腿前侧的窜痛（Physiotutors）；腰、臀、大腿后侧（Physiopedia 操作部分）；",
           "腹股沟、大腿前侧或后侧、臀部或腰部任一处（Physiopedia 研究部分，并说通常只在腹股沟和大腿前侧）。星号标在大腿前侧。"], MUTE, 13)
    foot(f.save("股神经牵拉试验"))


# ------------------------------------------------------------------ 04 prone instability test
def f04():
    f = Fig("04", 1400, 960, "Prone instability test: the same pressure, muscles relaxed and then working",
            "俯卧不稳定试验：同样的按压，先在肌肉放松时，再在肌肉收缩时")
    legend(f, 40, 118)
    s = 0.6
    for i, (ttl, sub, lifted) in enumerate([
            (("A. Feet on the floor: press each spinous process", "A. 双足着地：逐个按压腰椎棘突"),
             ("Trunk on the table, legs over the edge; the patient says which level hurts.", "躯干伏在床上，双腿垂在床沿外；病人说出哪一节痛。"), False),
            (("B. Legs lifted: press the painful level again", "B. 抬起双腿：再按压疼痛的节段"),
             ("The patient lifts the legs (holding the table if needed), so the back muscles work.", "病人把双腿抬起（需要时可抓住床沿），背部肌肉收缩。"), True)]):
        x0 = 40 + i * 690
        if i:
            f.path(f"M{x0 - 24},180 L{x0 - 24},880", "#ddd8cc", 1.4, rough=False)
        panel_title(f, x0, 192, *ttl)
        note(f, x0, 252, sub[0], sub[1], INK, 13)
        ty = 520
        x_edge = x0 + 420
        table(f, x0 + 30, x_edge, ty, leg_h=200)
        floor(f, x0 + 10, x0 + 660, ty + 24 + 200)
        sh = (x_edge - (LUMB + THOR) * s - 6, ty - 26 * s)
        hip = (sh[0] + (LUMB + THOR) * s, sh[1] + 2 * s)
        chest = (sh[0] + THOR * s, sh[1] + 1 * s)
        if lifted:
            k = P(hip, 76, TH * s); a = P(k, 76, SH * s); toe = 166
        else:
            k = P(hip, 82, TH * s); a = (k[0] + 6, ty + 224 - 14 * s); toe = 180
        J = dict(hip=hip, chest=chest, sh=sh, head=(sh[0] - 58 * s, sh[1] + 2 * s), face=90,
                 nleg=(k, a, toe), fleg=(P(k, -10, 6), P(a, -10, 6), toe),
                 narm=(P(sh, 100 if lifted else 6, UA * s), P(P(sh, 100 if lifted else 6, UA * s), -20 if lifted else 4, FA * s)),
                 farm=(P(sh, 96 if lifted else 2, UA * s), P(P(sh, 96 if lifted else 2, UA * s), -22 if lifted else 2, FA * s)))
        person(f, J, s, near_leg_fill=TEST if lifted else SKIN)
        level = P(hip, 180, 84 * s)
        hy = level[1] - 20 * s - 5                                           # flat hand on the back
        exam_hand(f, level[0] + 20 * 0.66, hy, 0, 0.66)                      # heel (hypothenar) over the spinous process
        straight(f, (level[0], level[1] - 190 * s), (level[0], hy - 18), RED, 3)
        if not lifted:
            label(f, level[0] - 250, level[1] - 150, "Hypothenar eminence", "小鱼际按压", INK, 13, weight="400")
            f.leader(level[0] - 120, level[1] - 140, level[0] - 10, hy, INK)
        if lifted:
            straight(f, (a[0] + 40, ty + 24 + 200 - 4), (a[0] + 40, a[1] - 46), BLUE, 3)
            label(f, a[0] + 58, a[1] - 6, "Feet just off the floor", "双脚刚离地", BLUE, 13)
            pain(f, level[0] + 30, level[1] - 4, 1.0, op=0.35)
            label(f, level[0] + 40, level[1] - 170, "Pain subsides: positive", "疼痛消退：阳性", RED, 14)
        else:
            pain(f, level[0] + 30, level[1] - 4)
            label(f, level[0] + 40, level[1] - 170, "Pain at this level", "这一节段疼痛", RED, 14)
    foot(f.save("俯卧不稳定试验"))


# ------------------------------------------------------------------ 05 stork test
def mirror(J, ax):
    """Mirror a joint dict left-right about x = ax (angles become 180 - angle)."""
    m = lambda q: (2 * ax - q[0], q[1])
    out = {}
    for k, v in J.items():
        if k == "face":
            out[k] = 180 - v
        elif k in ("nleg", "fleg"):
            out[k] = (m(v[0]), m(v[1]), 180 - v[2])
        elif k in ("narm", "farm"):
            out[k] = (m(v[0]), m(v[1]))
        else:
            out[k] = m(v)
    return out


def standing_J(ankle, s=1.0, ext=0, lift_hip=20, lift_knee=80):
    """Standing on the NEAR leg, facing RIGHT; the far leg is lifted (hip slightly flexed, knee bent), arms hanging.
    ext tilts the trunk back through the lumbar spine; the stance knee stays straight."""
    knee = P(ankle, -90, SH * s); hip = P(knee, -90, TH * s)
    chest = P(hip, -90 - ext * 0.6, LUMB * s); sh = P(chest, -90 - ext, THOR * s)
    hd = P(sh, -90 - ext * 1.1, 50 * s)
    fk = P(hip, 90 - lift_hip, TH * s); sa = 90 - lift_hip + lift_knee; fa = P(fk, sa, SH * s)
    el = P(sh, 90 + ext * 0.5, UA * s); wr = P(el, 88 + ext * 0.4, FA * s)
    return dict(hip=hip, chest=chest, sh=sh, head=hd, face=-ext * 0.7,
                nleg=(knee, ankle, 0), fleg=(fk, fa, sa - 70), narm=(el, wr), farm=(P(el, -10, 6), P(wr, -10, 6)))


def f05():
    f = Fig("05", 1400, 1060, "Stork test (single-leg hyperextension test)", "单腿过伸试验（鹳立试验）")
    legend(f, 40, 118, items=("patient", "pain"))
    s = 0.72
    for i, (ttl, sub, flip) in enumerate([
            (("A. Stand on the left leg and lean back", "A. 左腿单腿站立，向后仰"),
             ("Right hip slightly bent, right knee bent to about 80°; arms relaxed.", "右髋稍屈，右膝屈约 80° 抬起；双臂放松。"), True),
            (("B. Repeat standing on the right leg", "B. 换右腿站立，重复一次"),
             ("Each side is tested; note whether the usual pain is reproduced.", "两侧都要测；记下是否诱发平常的疼痛。"), False)]):
        x0 = 40 + i * 690
        if i:
            f.path(f"M{x0 - 24},180 L{x0 - 24},900", "#ddd8cc", 1.4, rough=False)
        panel_title(f, x0, 192, *ttl)
        note(f, x0, 252, sub[0], sub[1], INK, 13)
        fy = 800
        floor(f, x0 + 10, x0 + 640, fy)
        ax = x0 + 320
        J = standing_J((ax, fy - 10 * s), s, ext=24)
        if flip:
            J = mirror(J, ax)
        person(f, J, s, near_leg_fill=TEST, far_leg_fill=FAR)
        up = ang_of(J["hip"], J["chest"])
        back = up - 90 if not flip else up + 90
        pain(f, *P(mid(J["hip"], J["chest"], 0.5), back, 40 * s))
        if not flip:
            arc_arrow(f, J["hip"], 230 * s, -98, -124, BLUE, 2.8)
        else:
            arc_arrow(f, J["hip"], 230 * s, -82, -56, BLUE, 2.8)
        st = "Stance leg: left" if flip else "Stance leg: right"
        stz = "支撑腿：左" if flip else "支撑腿：右"
        label(f, ax, fy + 44, st, stz, INK, 14, anchor="middle")
    notes(f, 40, 930, ["The patient stands with the back to the examiner, who watches and asks about pain; no hands-on support is described",
                       "(Masci 2006). The figure is a side view, so the examiner is not drawn. The star marks the low back on the stance side."],
          ["病人背对检查者站立；检查者只观察并询问疼痛，原文没有描述用手扶（Masci 2006）。图为侧面观，没有画出检查者。星号标在支撑侧的下腰部。"],
          MUTE, 13)
    foot(f.save("单腿过伸试验"))


# ------------------------------------------------------------------ 06 accuracy chart
ACC = [
    ("Straight leg raise", "直腿抬高试验", "disc herniation at surgery, pooled", "手术证实的椎间盘突出，多项合并", "Cochrane 2010", 92, 28),
    ("Straight leg raise", "直腿抬高试验", "radiculopathy on electrodiagnosis, symptoms reproduced below 70°", "电诊断证实的神经根病，70° 以下复现病人的症状", "Montaner-Cuello 2023", 75.6, 28.3),
    ("Crossed straight leg raise", "交叉直腿抬高试验", "disc herniation, mostly at surgery, pooled", "椎间盘突出（多为手术证实），多项合并", "Cochrane 2010", 28, 90),
    ("Slump test", "坍塌试验", "disc herniation on MRI or CT, pain below the knee", "MRI 或 CT 显示的椎间盘突出，疼痛到膝以下", "Stankovic 1999 (Cochrane)", 44, 58),
    ("Slump test", "坍塌试验", "disc herniation on MRI, case-control", "MRI 显示的椎间盘突出，病例对照", "Majlesi 2008", 84, 83),
    ("Slump test", "坍塌试验", "neuropathic leg pain, 21 people", "神经病理性腿痛，21 人", "Urban & MacNeil 2015", 91, 70),
    ("Femoral nerve tension test", "股神经牵拉试验", "L2–L4 rather than L5/S1 impingement on MRI", "MRI 上 L2–L4（相对 L5/S1）受压", "Suri 2011", 50, 100),
    ("Prone instability test", "俯卧不稳定试验", "success with stabilisation exercise", "稳定性训练成功", "Hicks 2005", 72, 58),
    ("Stork test, left leg", "单腿过伸试验，左腿", "active spondylolysis on SPECT", "SPECT 证实的活动性椎弓峡部裂", "Masci 2006", 50, 32.4),
    ("Stork test, right leg", "单腿过伸试验，右腿", "active spondylolysis on SPECT", "SPECT 证实的活动性椎弓峡部裂", "Masci 2006", 55.2, 45.5),
]
SENS_C, SPEC_C = BLUE, GOLD


def f06():
    rows = len(ACC)
    h = 330 + rows * 120 + 210
    f = Fig("06", 1400, h, "How accurate are the six tests? The numbers quoted in chapter 1", "六项检查有多准：01 章引用的数字")
    x0, x1 = 600, 1300
    sx = lambda v: x0 + (x1 - x0) * v / 100
    f.raw(f'<rect x="40" y="112" width="26" height="16" fill="{SENS_C}"/>')
    f.bi(76, 126, "Sensitivity: of people who have the target condition, how many test positive", "敏感度：有目标疾病的人里，检查阳性的比例", 14, INK, weight="400")
    f.raw(f'<rect x="40" y="166" width="26" height="16" fill="{SPEC_C}"/>')
    f.bi(76, 180, "Specificity: of people who do not have it, how many test negative", "特异度：没有这个病的人里，检查阴性的比例", 14, INK, weight="400")
    top = 300
    for v in range(0, 101, 25):
        x = sx(v)
        f.raw(f'<line x1="{x:.0f}" y1="{top - 30}" x2="{x:.0f}" y2="{top + rows * 120 - 10}" stroke="#ddd8cc" stroke-width="1.2"/>')
        f.text(x, top - 40, f"{v}%", 13, MUTE, "middle", "400")
    for i, (en, zh, ten, tzh, src, se, sp) in enumerate(ACC):
        y = top + i * 120
        f.bi(40, y + 4, en, zh, 16, INK, gap=24, zsize=14)
        f.bi(40, y + 56, f"{ten} · {src}", f"{tzh} · {src}", 12, MUTE, weight="400", gap=20, zsize=12)
        for k, (val, col) in enumerate(((se, SENS_C), (sp, SPEC_C))):
            yy = y - 14 + k * 34
            f.raw(f'<rect x="{x0}" y="{yy}" width="{sx(val) - x0:.1f}" height="24" rx="3" fill="{col}"/>')
            f.text(sx(val) + 8, yy + 18, f"{val:g}%", 15, INK, "start", "700")
    yb = top + rows * 120 + 20
    note(f, 40, yb, "Rows differ in patients, target condition and reference standard.",
         "各行的病人、目标疾病和参考标准都不一样。", INK, 15)
    note(f, 40, yb + 40, "Read a test's sensitivity against its own specificity; do not rank the rows against each other.",
         "看同一行里敏感度和特异度的关系，不要把不同行拿来排名。", INK, 15)
    note(f, 40, yb + 80, "Stork test, left leg: specificity from the study's own counts (12 of 37); its summary table prints 67.6%.",
         "单腿过伸试验左腿：特异度按原文人数计算（37 人中 12 人）；原文汇总表印的是 67.6%。", INK, 15)
    foot(f.save("检查准确性对比"), "Numbers as reported by the cited studies; chapter 1 gives each study's details.",
         "数字按所引研究的报告；每项研究的细节见 01 章。")


def build(out_dir):
    set_out(out_dir)
    f01()
    f02()
    f03()
    f04()
    f05()
    f06()
    copy_library_figure("lumbar", "14-腰椎骨盆节律与前馈激活", out_dir, "07-腰椎骨盆节律与前馈激活")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "资源")
