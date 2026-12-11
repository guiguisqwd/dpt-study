#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 9 Friday 2026-12-11: five trunk wall examinations (N-7) and the pump-handle and bucket-handle movements with
the core cylinder said aloud (O-6), thorax-abdomen chapter. Run via pipeline (figures step) or: python3 figures.py <out_dir>.

01 to 05 are new schematics of each examination, drawn from the descriptions opened for this pack (content.sources); body
shapes are simplified and angles illustrative. The person-drawing helpers are copied from the 2026-12-04 pack, and the
front view of the two recti from the 2026-12-09 pack. 06 is a new chart of the numbers quoted in chapter 01. 07 is the
chapter's figure 11, copied unchanged (DL-03). 08 is a new schematic of the core cylinder drawn from the chapter's text,
because the chapter's figure 12 has label defects that a copy would carry over. This project does not edit
library/thorax-abdomen, so the new drawings stay with the daily pack."""
import math, pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
from engine.figlib.library import copy_library_figure  # noqa: E402
sys.path.insert(0, str(REPO / "library" / "thorax-abdomen" / "figures" / "tools"))
import trunkfig as T  # noqa: E402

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





def mid(a, b, t=0.5):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def lab(f, x, y, en, zh, col=INK, to=None, anchor="start", size=15):
    T.label(f, x, y, en, zh, col, anchor, size, to=to)


def refoot(p, en, zh):
    """Replace the engine's default footer with a figure's own."""
    svg = p.read_text(encoding="utf-8")
    svg = svg.replace("Schematic; pathway and layers are simplified.", en).replace("解剖示意；走行与层次经过简化。", zh)
    p.write_text(svg, encoding="utf-8")
    return p



DIA, DIA_F = "#a23b72", "#f1d9e6"          # diaphragm (roof)
ABD, ABD_F = "#4f8a4a", "#dcebd6"          # abdominal wall (front and sides)
BACKM, BACK_F = "#365e91", "#d8e3f1"       # deep back muscles (back)
PF, PF_F = "#6b4fa0", "#e3dbf0"            # pelvic floor (floor)
PRESS = "#b94334"                          # pressure and pull arrows


def cyl_geom(cx, cy, bulge=18, dome=78, floor=50):
    x0, x1 = cx - 150, cx + 110
    y0, y1 = cy - 180, cy + 180
    return dict(cx=cx, cy=cy, x0=x0, x1=x1, y0=y0, y1=y1,
                ft=(x0 + 8, y0 + 40), bt=(x1, y0 + 30), fb=(x0 + 12, y1 - 40), bb=(x1, y1 - 30),
                dome=(cx - 20, y0 - dome), floor=(cx - 20, y1 + floor), front=(x0 - bulge, cy))


def cyl_paths(g):
    ft, bt, fb, bb = g["ft"], g["bt"], g["fb"], g["bb"]
    roof = f"M{ft[0]:.1f},{ft[1]:.1f} Q{g['dome'][0]:.1f},{g['dome'][1]:.1f} {bt[0]:.1f},{bt[1]:.1f}"
    floor = f"M{fb[0]:.1f},{fb[1]:.1f} Q{g['floor'][0]:.1f},{g['floor'][1]:.1f} {bb[0]:.1f},{bb[1]:.1f}"
    front = f"M{ft[0]:.1f},{ft[1]:.1f} Q{g['front'][0]:.1f},{g['front'][1]:.1f} {fb[0]:.1f},{fb[1]:.1f}"
    return roof, floor, front


def cylinder(f, g, ghost=None):
    """Side view of the cylinder, front to the LEFT. ghost: geometry drawn dashed underneath (an earlier position)."""
    ft, bt, fb, bb = g["ft"], g["bt"], g["fb"], g["bb"]
    roof, floor, front = cyl_paths(g)
    f.raw(f'<path d="{roof} L{bb[0]:.1f},{bb[1]:.1f} Q{g["floor"][0]:.1f},{g["floor"][1]:.1f} {fb[0]:.1f},{fb[1]:.1f} '
          f'Q{g["front"][0]:.1f},{g["front"][1]:.1f} {ft[0]:.1f},{ft[1]:.1f} Z" fill="#fbf6ec" stroke="none"/>')
    if ghost:
        for d in cyl_paths(ghost):
            f.path(d, "#9a958a", 2, dash="7 6", rough=False)
    # lumbar vertebral bodies at the back of the cavity; deep back muscles behind them
    vx = g["x1"] - 30
    for k in range(5):
        vy = g["y0"] + 70 + k * 52
        f.raw(f'<rect x="{vx - 22:.1f}" y="{vy:.1f}" width="44" height="40" rx="6" fill="#f7f0e0" stroke="#3a3a3a" stroke-width="1.6"/>')
    x1 = g["x1"]
    f.raw(f'<path d="M{x1:.1f},{bt[1]:.1f} L{x1 + 36:.1f},{bt[1] + 8:.1f} L{x1 + 40:.1f},{bb[1] + 6:.1f} L{x1:.1f},{bb[1]:.1f} Z" '
          f'fill="{BACK_F}" stroke="{BACKM}" stroke-width="2.4" stroke-linejoin="round"/>')
    f.path(roof, DIA, 7, rough=False)
    f.path(floor, PF, 7, rough=False)
    f.path(front, ABD, 7, rough=False)
    g["vx"] = vx
    return g


def qpt(a, c, b, t):
    """Point at t on the quadratic curve a-c-b."""
    return ((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * b[1])


def f08():
    f = Fig("08", 1000, 1640, "The core cylinder: four walls and a cough", "核心圆筒：四面壁与一次咳嗽")
    # ---------------- A
    T.title(f, 500, 128, "A. The four walls (side view, front to the left)", "A. 四面壁（侧面观，前方在左）")
    g = cylinder(f, cyl_geom(520, 440))
    c = (g["cx"] - 40, g["cy"])
    f.raw(f'<rect x="{c[0] - 62:.1f}" y="{c[1] - 26:.1f}" width="124" height="52" rx="8" fill="#fffdf7" stroke="{INK}" stroke-width="1.4"/>')
    f.text(c[0], c[1] - 6, "Intra-abdominal", 13, INK, "middle", "700")
    f.text(c[0], c[1] + 10, "pressure", 13, INK, "middle", "700")
    f.text(c[0], c[1] + 23, "腹内压", 11, ZH, "middle", "400", lang="zh-CN")
    for (x_a, y_a, x_b, y_b) in ((c[0] - 64, c[1], c[0] - 120, c[1]), (c[0], c[1] - 28, c[0], c[1] - 130),
                                 (c[0], c[1] + 28, c[0], c[1] + 130), (c[0] + 64, c[1], c[0] + 96, c[1])):
        f.arrow(f"M{x_a:.1f},{y_a:.1f} L{x_b:.1f},{y_b:.1f}", INK, 2.6)
    roof_pt = qpt(g["ft"], g["dome"], g["bt"], 0.3)
    lab(f, 40, 236, "Roof: diaphragm", "顶：膈", DIA, to=roof_pt)
    front_pt = qpt(g["ft"], g["front"], g["fb"], 0.62)
    f.text(40, 470, "Front and sides: transversus abdominis", 15, ABD, "start", "600")
    f.text(40, 490, "and the other abdominal muscles", 15, ABD, "start", "600")
    f.text(40, 510, "前壁和侧壁：腹横肌和其他腹肌", 13, ZH, "start", "400", lang="zh-CN")
    f.leader(250, 516, front_pt[0] - 6, front_pt[1], ABD)
    f.circle(front_pt[0] - 4, front_pt[1], 3, ABD, "#fff", 1)
    lab(f, 730, 330, "Back: deep back muscles", "后壁：背部深层肌", BACKM, to=(g["x1"] + 20, 350))
    lab(f, 730, 470, "Lumbar spine", "腰椎", "#6b706a", to=(g["vx"] + 10, 490))
    floor_pt = qpt(g["fb"], g["floor"], g["bb"], 0.72)
    lab(f, 730, 640, "Floor: pelvic floor", "底：盆底", PF, to=floor_pt)
    T.note(f, 40, 730, ["Black arrows: the pressure inside pushes on every wall.",
                        "When the four walls contract together, intra-abdominal pressure rises and the lumbar spine is stiffened.",
                        "A Valsalva manoeuvre, a forced expiration against a closed glottis, is the extreme case."],
           ["黑色箭头：里面的压力推向每一面壁。", "四面壁一起收缩时，腹内压升高，腰椎随之变得稳固。",
            "Valsalva 动作（声门关闭时用力呼气）是极端的例子。"], INK, 14)
    # ---------------- B
    f.path("M40,908 L960,908", "#ddd8cc", 1.4, rough=False)
    T.title(f, 500, 960, "B. A cough: pressure from above is met from below", "B. 咳嗽：上面来的压力要有下面的力顶住")
    cy2 = 1250
    ghost = cyl_geom(520, cy2)
    g2 = cylinder(f, cyl_geom(520, cy2, bulge=-34, dome=128, floor=50), ghost=ghost)
    # abdominal wall pulls in, diaphragm pushed up, pressure presses down on the floor, floor contracts up
    fp = qpt(g2["ft"], g2["front"], g2["fb"], 0.5)
    f.arrow(f"M{fp[0] - 86:.1f},{fp[1]:.1f} L{fp[0] - 12:.1f},{fp[1]:.1f}", PRESS, 3.6)
    dp = qpt(g2["ft"], g2["dome"], g2["bt"], 0.45)
    f.arrow(f"M{dp[0]:.1f},{dp[1] + 64:.1f} L{dp[0]:.1f},{dp[1] + 12:.1f}", PRESS, 3.6)
    c2 = (g2["cx"] - 40, g2["cy"] + 10)
    f.arrow(f"M{c2[0]:.1f},{c2[1]:.1f} L{c2[0]:.1f},{c2[1] + 140:.1f}", INK, 2.6)
    f.text(c2[0], c2[1] - 30, "Pressure presses down", 14, INK, "middle", "700")
    f.text(c2[0], c2[1] - 12, "压力向下压", 12, ZH, "middle", "400", lang="zh-CN")
    flp = qpt(g2["fb"], g2["floor"], g2["bb"], 0.5)
    f.arrow(f"M{flp[0]:.1f},{flp[1] + 92:.1f} L{flp[0]:.1f},{flp[1] + 14:.1f}", PF, 3.6)
    lab(f, 40, 1050, "Diaphragm pushed up", "膈被向上推", DIA, to=(dp[0] - 8, dp[1] - 6))
    f.text(40, 1210, "Abdominal wall pulls in", 15, ABD, "start", "600")
    f.text(40, 1230, "(transversus abdominis, internal oblique)", 14, ABD, "start", "400")
    f.text(40, 1250, "腹壁向内收（腹横肌、腹内斜肌）", 13, ZH, "start", "400", lang="zh-CN")
    f.text(700, 1466, "Pelvic floor contracts", 15, PF, "start", "600")
    f.text(700, 1486, "at the same time", 15, PF, "start", "600")
    f.text(700, 1506, "盆底同时收缩", 13, ZH, "start", "400", lang="zh-CN")
    f.leader(694, 1472, flp[0] + 10, flp[1] + 70, PF)
    f.circle(flp[0] + 8, flp[1] + 70, 3, PF, "#fff", 1)
    lab(f, 730, 1080, "Dashed: before the cough", "虚线：咳嗽之前", "#6b706a", to=(ghost["dome"][0] + 70, ghost["y0"] - 20))
    foot = ("Schematic drawn from the chapter's text (sections 3.2–3.4); shapes and arrow sizes are not to scale.",
            "按章节正文（3.2–3.4 节）绘制的示意；形状和箭头大小不按比例。")
    refoot(f.save("核心圆筒-四面壁与咳嗽"), *foot)


# ------------------------------------------------------------------ side view lying on the back with the knees bent
def crook_J(sh0, s=1.0, curl=0, hip_flex=48, table_dy=34):
    """Crook lying, head to the LEFT; sh0 = shoulder when flat. curl lifts the head and shoulders by curl degrees
    (the lumbar part lifts a fifth as much). The feet rest on the table top (sh0[1] + table_dy)."""
    hip = (sh0[0] + (LUMB + THOR) * s, sh0[1] + 2 * s)
    chest = P(hip, 180 + curl * 0.2, LUMB * s)
    sh = P(chest, 180 + curl, THOR * s)
    knee = P(hip, -hip_flex, TH * s)
    ank_y = sh0[1] + table_dy - 11 * s
    k = math.degrees(math.asin(max(-1, min(1, (ank_y - knee[1]) / (SH * s)))))
    ankle = P(knee, k, SH * s)
    # arms folded on the chest, so the abdomen stays in view: upper arm along the trunk, forearm back across the chest
    t = ang_of(sh, chest)
    el = P(sh, t + 14, UA * 0.92 * s); wr = P(el, t + 14 + 205, FA * 0.92 * s)
    fel = P(sh, t + 8, UA * 0.92 * s); fwr = P(fel, t + 8 + 200, FA * 0.92 * s)
    return dict(hip=hip, chest=chest, sh=sh, head=P(sh, 186 + curl * 1.25, 58 * s), face=-90 + curl * 1.25,
                nleg=(knee, ankle, 0), fleg=((knee[0] + 7 * s, knee[1] - 5 * s), (ankle[0] + 7 * s, ankle[1]), 0),
                narm=(el, wr), farm=(fel, fwr))


def side_person(f, J, s=1.0, fill=SKIN, edge=EDGE, far=FAR, far_e=FAR_E, op=None, legs=True, arms=True):
    if arms:
        arm(f, J["sh"], *J["farm"], s, far, far_e, op)
    if legs:
        leg(f, J["hip"], *J["fleg"], s, far, far_e, op)
    b = Body(f, fill, edge, op)
    b.seg(J["hip"], J["chest"], 32 * s, 36 * s).seg(J["chest"], J["sh"], 36 * s, 32 * s)
    c, r = J["head"], HR * s
    b.seg(J["sh"], P(c, ang_of(c, J["sh"]), r * 0.5), 13 * s, 12 * s)
    b.circ(c, r)
    fa = J["face"]
    b.poly([P(c, fa - 26, r - 3 * s), P(c, fa, r + 10 * s), P(c, fa + 26, r - 3 * s)])
    b.draw()
    if legs:
        leg(f, J["hip"], *J["nleg"], s, fill, edge, op)
    if arms:
        arm(f, J["sh"], *J["narm"], s, fill, edge, op)


def belly(J, t=0.55, s=1.0):
    """Point on the front of the abdomen (top surface) between the hip and the chest; t from the hip."""
    m = mid(J["hip"], J["chest"], t)
    a = ang_of(J["hip"], J["chest"]) + 90   # normal pointing up (the hip-to-chest vector points left)
    return P(m, a, 34 * s)


# ------------------------------------------------------------------ front view from the 3D model outlines
RA_C = T.COLOR["rectus-abdominis"]
UMB_Y = 1.02          # the chapter's umbilicus height in model metres (placed schematically, figure 14)


def front_stage(f, cx, cy, K, box, my=-1.02, ribs=range(5, 13), recti=True, op=0.42):
    """Anterior view centred on model height -my at (cx, cy), clipped to box = (x, y, w, h)."""
    s = T.Stage(f, "ant", 0.0, my, cx, cy, K)
    T.clip_begin(f, *box)
    s.skin()
    T.torso(s, ribs=ribs, op=op, pelvis=True, lumbar=False)
    if recti:
        s.muscle("rectus-abdominis", op=0.55); s.muscle("rectus-abdominis-left", op=0.55)
        s.shape("linea-alba", "#8a7d6a", "#f3ead8", 1.0, op=0.75)
    f.end()
    return s


def umbilicus(f, p, r=7, ghost=False):
    if ghost:
        f.raw(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="none" stroke="#6b5f4c" stroke-width="1.6" stroke-dasharray="3 3"/>')
    else:
        f.circle(p[0], p[1], r, "#6b5f4c", "#fff", 1.6)


def hatch_clip(f, s, mids, y_top, y_bot, col, box):
    """Hatch the model muscles mids between figure heights y_top and y_bot (a weak part)."""
    cid = f.id("hc" + str(len(f.p)))
    rings = "".join(f'<path d="{s.d(T.OUTLINES["ant"][T.MODEL_MUSCLES[m]])}"/>' for m in mids)
    cid2 = f.id("hr" + str(len(f.p)))
    f.raw(f'<clipPath id="{cid}">{rings}</clipPath><clipPath id="{cid2}"><rect x="{box[0]}" y="{y_top:.1f}" width="{box[2]}" height="{y_bot - y_top:.1f}"/></clipPath>'
          f'<g clip-path="url(#{cid})"><g clip-path="url(#{cid2})">')
    f.raw(f'<rect x="{box[0]}" y="{y_top:.1f}" width="{box[2]}" height="{y_bot - y_top:.1f}" fill="#fbf6ec" opacity="0.8"/>')
    x0, x1 = box[0], box[0] + box[2]
    yy = y_top - (x1 - x0)
    while yy < y_bot:
        f.raw(f'<line x1="{x0}" y1="{yy:.1f}" x2="{x1}" y2="{yy + (x1 - x0) * 0.6:.1f}" stroke="{col}" stroke-width="1.3" opacity="0.7"/>')
        yy += 9
    f.end(); f.end()


def lab2(f, x, y, en_lines, zh, col=INK, to=None, size=15, anchor="start"):
    """Label of several English lines and one Chinese line; the leader leaves from the first line."""
    if to:
        w = max(len(t) for t in en_lines) * size * 0.52
        left = x - w if anchor == "end" else x
        lx = left - 6 if to[0] < left else left + w + 6
        f.leader(lx, y - 5, to[0], to[1], col)
        f.circle(to[0], to[1], 3.2, col, "#fff", 1)
    for i, t in enumerate(en_lines):
        f.text(x, y + i * (size + 4), t, size, col, anchor, "600")
    f.text(x, y + len(en_lines) * (size + 4) + 1, zh, size - 2, ZH, anchor, "400", "zh-CN")


# ------------------------------------------------------------------ 01 Beevor sign (new)
def f01():
    f = Fig("01", 1000, 1330, "Beevor sign: does the umbilicus move as the head lifts?", "Beevor 征：抬头时脐会不会移动？")
    legend(f, 40, 118, ("patient", "start"))
    T.title(f, 500, 178, "A. Lying on the back, arms crossed on the chest, the patient lifts the head",
            "A. 仰卧，双臂交叉放在胸前，患者抬头", 17)
    sh0 = (200, 448)
    table(f, 60, 910, sh0[1] + 34, legs=False)
    J0, J1 = crook_J(sh0, 1.0, 0, hip_flex=0), crook_J(sh0, 1.0, 30, hip_flex=0)   # the sources say supine, legs not bent
    side_person(f, J0, fill=PALE, edge=PALE_E, far=PALE, far_e=PALE_E, legs=False, arms=False)
    side_person(f, J1)
    arc_arrow(f, J1["chest"], 205, 188, 214, BLUE, 3.4)
    b = belly(J1, 0.42)
    lab(f, 330, 250, "The examiner watches the umbilicus", "检查者看脐的位置", INK, to=(b[0] + 2, b[1] - 4))
    note(f, 60, 530, "Some examiners ask the patient to try to sit up instead of only lifting the head.", "也有检查者让患者试着坐起，而不只是抬头。")
    # ---------------- B
    f.path("M40,556 L960,556", "#ddd8cc", 1.4, rough=False)
    T.title(f, 500, 604, "B. Front view during the head lift", "B. 抬头时的前面观", 17)
    K, CY = 820, 900
    box_n, box_p = (50, 650, 320, 470), (420, 650, 320, 470)
    sn = front_stage(f, 210, CY, K, box_n)
    sp = front_stage(f, 580, CY, K, box_p)
    un, up0 = sn.P([0, UMB_Y, 0]), sp.P([0, UMB_Y, 0])
    rise = 22
    up1 = (up0[0], up0[1] - rise)
    hatch_clip(f, sp, ("rectus-abdominis", "rectus-abdominis-left"), up1[1] + 10, box_p[1] + box_p[3], RA_C, box_p)
    # reference line where the umbilicus started
    f.path(f"M60,{un[1]:.1f} L740,{un[1]:.1f}", "#8a8274", 1.6, dash="8 6", rough=False)
    umbilicus(f, un)
    umbilicus(f, up0, ghost=True); umbilicus(f, up1)
    f.arrow(f"M{up0[0] + 26:.1f},{up0[1] + 4:.1f} L{up0[0] + 26:.1f},{up1[1] - 8:.1f}", BLUE, 3.2)
    for dx in (-34, 34):
        f.arrow(f"M{up0[0] + dx:.1f},{up0[1] - 80:.1f} L{up0[0] + dx:.1f},{up0[1] - 128:.1f}", RA_C, 2.6)
    f.bi(210, 1150, "Negative: the umbilicus stays put", "阴性：脐保持原位", 15, INK, "middle", "700")
    f.bi(580, 1150, "Positive: the umbilicus moves up", "阳性：脐向上移动", 15, INK, "middle", "700")
    lab2(f, 770, 700, ["Upper rectus abdominis", "contracts and pulls up"], "腹直肌上部收缩，向上拉", RA_C, to=(up0[0] + 46, up0[1] - 104))
    lab(f, 770, 830, "Umbilicus pulled up", "脐被拉向上", BLUE, to=(up1[0] + 10, up1[1]))
    lab(f, 770, 930, "Dashed line: where it started", "虚线：脐原来的高度", "#6b706a", to=(712, un[1]))
    lab(f, 770, 1030, "Lower rectus abdominis weak", "腹直肌下部无力", RA_C, to=(up0[0] + 44, up0[1] + 90))
    T.note(f, 40, 1210, ["Normally the whole rectus abdominis contracts together, so the umbilicus does not move.",
                         "The umbilicus marks about the T10 dermatome."],
           ["正常时整块腹直肌一起收缩，脐不动。", "脐大约是 T10 皮节的位置。"], INK, 14)
    return refoot(f.save("Beevor征"), "Schematic: the body and the 3D-model trunk are simplified; the rise of the umbilicus is drawn larger than life.",
                  "示意图：人体和 3D 模型躯干经过简化；脐上移的幅度画得比实际大。")


# ------------------------------------------------------------------ 02 Carnett sign (new)
def press(f, J, t, s, star=1.0, star_op=None):
    b = belly(J, t, s)
    a = ang_of(J["hip"], J["chest"]) + 90           # the outward normal of the belly surface
    hand_c = P(b, a, 30 * s)
    exam_hand(f, hand_c[0], hand_c[1], a + 180, 0.95 * s)
    tail, tip = P(b, a, 112 * s), P(b, a, 62 * s)
    f.arrow(f"M{tail[0]:.1f},{tail[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f}", RED, 3.4)
    q = P(b, a + 180, 16 * s)
    pain(f, q[0] - 30 * s, q[1], star, op=star_op)
    return b


def f02():
    f = Fig("02", 1000, 1250, "Carnett sign: press again while the abdominal wall is tense", "Carnett 征：腹壁绷紧时再按一次")
    legend(f, 40, 118)
    s = 0.95
    T.title(f, 500, 182, "A. Relaxed: find the most tender point and press on it", "A. 放松时：找到压痛最明显的点并按压", 17)
    sh0 = (190, 400)
    table(f, 60, 860, sh0[1] + 34 * s, legs=False)
    JA = crook_J(sh0, s, 0, table_dy=34 * s)
    side_person(f, JA, s)
    press(f, JA, 0.5, s)
    f.path("M40,486 L960,486", "#ddd8cc", 1.4, rough=False)
    T.title(f, 500, 532, "B. Tensed: the patient lifts the head and shoulders; press the same point again",
            "B. 绷紧时：患者抬起头和肩，再按同一个点", 17)
    sh1 = (190, 790)
    table(f, 60, 860, sh1[1] + 34 * s, legs=False)
    JB0, JB = crook_J(sh1, s, 0, table_dy=34 * s), crook_J(sh1, s, 28, table_dy=34 * s)
    side_person(f, JB0, s, fill=PALE, edge=PALE_E, far=PALE, far_e=PALE_E, legs=False, arms=False)
    side_person(f, JB, s)
    arc_arrow(f, JB["chest"], 190 * s, 188, 212, BLUE, 3.4)
    press(f, JB, 0.5, s)
    notes(f, 620, 600, ["Some examiners have the patient lift", "both straight legs instead."], ["也有检查者让患者伸直双腿抬起。"], MUTE, 14)
    # ---------------- C: reading the result
    f.path("M40,872 L960,872", "#ddd8cc", 1.4, rough=False)
    T.title(f, 500, 918, "C. Reading the result", "C. 怎么判断", 17)
    rows = [(1.35, None, "Pain the same or worse: positive", "疼痛不变或加重：阳性",
             ["Tensing the wall cannot shield a tender spot in the wall itself.", "The pain more likely comes from the abdominal wall,",
              "for example a trapped anterior cutaneous nerve."],
             ["痛点在腹壁本身时，绷紧腹壁护不住它；", "疼痛更可能来自腹壁，例如前皮支被卡压。"]),
            (0.7, 0.55, "Pain less: negative", "疼痛减轻：阴性",
             ["The tense wall shields the organs underneath from the hand,", "so the pain more likely comes from inside the abdomen."],
             ["绷紧的腹壁替下面的脏器挡住了按压，", "所以疼痛更可能来自腹腔里面。"])]
    y = 972
    for k, (sz, op, en, zh, l_en, l_zh) in enumerate(rows):
        pain(f, 78, y + 2, sz, op=op)
        f.bi(118, y + 8, en, zh, 16, INK, "start", "700")
        notes(f, 470, y - 4, l_en, l_zh, INK, 14)
        y += 140
    return refoot(f.save("Carnett征"), FOOT_EN, FOOT_ZH)


# ------------------------------------------------------------------ 03 superficial abdominal reflex (new)
def stroke(f, a, b, col=RED, w=3.4):
    f.arrow(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}", col, w)


def f03():
    f = Fig("03", 1000, 1110, "Superficial abdominal reflex: a light stroke toward the umbilicus", "腹壁浅反射：向脐的方向轻划")
    f.markers = getattr(f, "markers", set()) | {RED, BLUE}
    f.raw(f'<line x1="40" y1="118" x2="80" y2="118" stroke="{RED}" stroke-width="3.4" marker-end="url(#{f.id("m" + RED.strip("#"))})"/>')
    f.bi(92, 123, "Examiner's stroke (blunt object)", "检查者轻划（钝物）", 14, INK, weight="400")
    f.raw(f'<line x1="420" y1="118" x2="460" y2="118" stroke="{BLUE}" stroke-width="3.4" marker-end="url(#{f.id("m" + BLUE.strip("#"))})"/>')
    f.bi(472, 123, "Umbilicus moves (normal response)", "脐移动（正常反应）", 14, INK, weight="400")
    T.title(f, 300, 186, "Lying on the back, abdomen relaxed (front view)", "仰卧，腹部放松（前面观）", 16)
    K, CX, CY = 1180, 300, 640
    box = (40, 220, 520, 760)
    s = front_stage(f, CX, CY, K, box, my=-1.03, ribs=range(6, 13), recti=True, op=0.32)
    u = s.P([0, UMB_Y, 0])
    # quadrant lines
    f.path(f"M{u[0]:.1f},{box[1] + 70:.1f} L{u[0]:.1f},{box[1] + box[3] - 60:.1f}", "#8a8274", 1.4, dash="6 6", rough=False)
    f.path(f"M{box[0] + 40:.1f},{u[1]:.1f} L{box[0] + box[2] - 40:.1f},{u[1]:.1f}", "#8a8274", 1.4, dash="6 6", rough=False)
    umbilicus(f, u)
    # four diagonal strokes toward the umbilicus
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        a = (u[0] + sx * 158, u[1] + sy * 118)
        b = (u[0] + sx * 50, u[1] + sy * 38)
        stroke(f, a, b)
    # the umbilicus twitches toward the upper quadrant on the viewer's right (the patient's left)
    f.arrow(f"M{u[0] + 4:.1f},{u[1] - 3:.1f} L{u[0] + 30:.1f},{u[1] - 24:.1f}", BLUE, 3.2)
    lab2(f, 600, 410, ["Stroke each quadrant lightly,", "diagonally toward the umbilicus"], "四个象限都斜着向脐的方向轻划", RED,
         to=(u[0] + 158, u[1] - 118))
    lab2(f, 600, 592, ["Normal: the umbilicus moves", "toward the stroked quadrant"], "正常：脐移向被划的象限", BLUE, to=(u[0] + 32, u[1] - 26))
    lab(f, 600, 300, "Above the umbilicus: upper reflex", "脐以上：上腹壁反射", INK, to=(u[0] + 64, u[1] - 150))
    lab(f, 600, 682, "Umbilicus: about the T10 dermatome", "脐：约 T10 皮节", "#6b5f4c", to=(u[0] + 8, u[1] + 4))
    lab(f, 600, 800, "Below the umbilicus: lower reflex", "脐以下：下腹壁反射", INK, to=(u[0] + 64, u[1] + 150))
    T.note(f, 40, 990, ["Compare the right and left sides, and the upper and lower quadrants."],
           ["比较左右两侧，以及上下两个象限。"], INK, 14)
    return refoot(f.save("腹壁浅反射"), "Schematic on the 3D-model trunk; the umbilicus movement is drawn larger than life.",
                  "示意图，画在 3D 模型躯干上；脐的移动画得比实际大。")


# ------------------------------------------------------------------ 04 chest expansion (new)
TAPE, TAPE_E = "#f2d27a", "#a77d12"


def tape(f, st, y, half, label=None):
    """A tape measure around the chest at model height y, seen from the front (half = half-width in metres)."""
    a, b = st.P([-half, y, 0.1]), st.P([half, y, 0.1])
    f.raw(f'<rect x="{a[0]:.1f}" y="{a[1] - 7:.1f}" width="{b[0] - a[0]:.1f}" height="14" rx="3" fill="{TAPE}" stroke="{TAPE_E}" stroke-width="1.4" opacity="0.95"/>')
    x = a[0] + 6
    while x < b[0] - 4:
        f.raw(f'<line x1="{x:.1f}" y1="{a[1] - 7:.1f}" x2="{x:.1f}" y2="{a[1] - 2:.1f}" stroke="{TAPE_E}" stroke-width="1"/>')
        x += 9
    return a, b


def back_hand(f, st, side, y, dx=0.0, op=None, ghost=False):
    """Examiner's hand on the posterolateral lower ribs, seen from behind; side = 1 for the viewer's right.
    The fingers wrap round the side of the chest; the thumb reaches toward the spine. dx moves the hand outward (metres)."""
    P2 = lambda x, yy: st.P([-(side * x), yy, -0.09])       # post view: figure x = -model x
    k = st.k
    palm = P2(0.092 + dx, y)
    fill, edge = (PALE, PALE_E) if ghost else (EXAM, EXAM_E)
    b = Body(f, fill, edge, op)
    for i, dy in enumerate((0.022, 0.008, -0.006, -0.019)):
        base = P2(0.106 + dx, y + dy * 0.9)
        tip = P2(0.140 + dx - abs(dy) * 0.3, y + dy * 1.2 + 0.01)
        b.seg(base, tip, 0.0068 * k, 0.0056 * k)
    b.ell(palm[0], palm[1], 0.024 * k, 0.027 * k, 0)
    thumb0 = P2(0.078 + dx, y - 0.016)
    thumb1 = P2(0.014 + dx, y - 0.008)
    b.seg(thumb0, thumb1, 0.0085 * k, 0.007 * k)
    b.draw()
    return thumb1


def f04():
    f = Fig("04", 1000, 1500, "Chest expansion: a tape measure, or the hands on the lower ribs", "胸廓扩张度：用卷尺，或者把手放在下位肋骨上")
    T.title(f, 500, 128, "A. Tape measure round the chest: full inspiration minus full expiration", "A. 卷尺绕胸一周：最大吸气减最大呼气", 17)
    K = 1050
    a = T.Stage(f, "ant", 0.0, -1.27, 300, 430, K)
    T.clip_begin(f, 40, 160, 520, 560)
    a.skin()
    a.cage(); T.cartilages(a)
    a.bones(("manubrium", "sternum-body", "xiphoid"))
    a.bones(("clavicle", "clavicle-left"), op=0.8)
    f.end()
    ics4 = (T.LM["rib4-end"][1] + T.LM["rib5-end"][1]) / 2 + 0.012
    t1 = tape(f, a, ics4, 0.155)
    t2 = tape(f, a, T.LM["xiphisternal"][1] - 0.006, 0.16)
    lab(f, 600, 300, "Fourth intercostal space (ASAS)", "第 4 肋间隙（ASAS）", TAPE_E, to=(t1[1][0] + 4, t1[1][1]))
    lab(f, 600, 470, "Xiphoid (lower level of two-level methods)", "剑突平面（两个高度做法的下部）", TAPE_E, to=(t2[1][0] + 4, t2[1][1]))
    T.note(f, 600, 528, ["Breathe all the way out: read the tape.", "Breathe all the way in: read it again.", "The difference, in cm, is the expansion.",
                         "ASAS method: hands on or behind the head,", "fourth space, the better of two tries."],
           ["尽量呼气到底：读卷尺。", "尽量吸气到最大：再读一次。", "两次之差（cm）就是扩张度。", "ASAS 做法：双手放在头上或脑后，", "量第 4 肋间隙，两次取较好的一次。"], INK, 14)
    # ---------------- B
    f.path("M40,760 L960,760", "#ddd8cc", 1.4, rough=False)
    T.title(f, 500, 808, "B. Hands on the posterolateral lower ribs, thumbs near the spine (from behind)",
            "B. 双手放在后外侧下位肋骨上，拇指靠近脊柱（后面观）", 17)
    Kb = 1000
    yb = 1.185
    tips = []
    for cx, title_en, title_zh, dx in ((260, "Breathed out", "呼气末", 0.0), (720, "Deep breath in", "深吸气", 0.02)):
        st = T.Stage(f, "post", 0.0, -1.2, cx, 1110, Kb)
        T.clip_begin(f, cx - 225, 900, 450, 420)
        st.skin()
        st.cage(ribs=range(1, 13), sternum=False)
        f.end()
        f.bi(cx, 862, title_en, title_zh, 15, INK, "middle", "700")
        if dx:
            back_hand(f, st, 1, yb, 0.0, ghost=True, op=0.6); back_hand(f, st, -1, yb, 0.0, ghost=True, op=0.6)
        r = back_hand(f, st, 1, yb, dx); l = back_hand(f, st, -1, yb, dx)
        tips.append((l, r, st))
    (l0, r0, s0), (l1, r1, s1) = tips
    # spine line and the thumbs moving apart
    for (l, r, st) in tips:
        top, bot = st.P([0, 1.31, -0.09]), st.P([0, 1.05, -0.09])
        f.path(f"M{top[0]:.1f},{top[1]:.1f} L{bot[0]:.1f},{bot[1]:.1f}", "#8a8274", 1.3, dash="5 5", rough=False)
    yy = l1[1] - 40
    f.arrow(f"M{(l1[0] + r1[0]) / 2 - 4:.1f},{yy:.1f} L{l1[0] + 2:.1f},{yy:.1f}", RED, 2.6)
    f.arrow(f"M{(l1[0] + r1[0]) / 2 + 4:.1f},{yy:.1f} L{r1[0] - 2:.1f},{yy:.1f}", RED, 2.6)
    T.note(f, 40, 1352, ["Red arrows: the thumbs move apart as the lower ribs swing outward. Watch how far, and whether both sides move the same.",
                         "One side less: its lower ribs move less (bucket handle, chapter 02); the cause is usually in the lung or pleura, or rib trauma."],
           ["红色箭头：下位肋骨向外摆，两拇指随之分开。看分开多少，也看两侧是否一样。", "一侧较少：该侧下位肋骨移动较少（桶柄运动，02 章）；原因多在肺或胸膜，也可能是肋骨外伤。"], INK, 14)
    return refoot(f.save("胸廓扩张度测量"), "Schematic on the 3D-model thorax; hands, tape and the thumb movement are simplified, not drawn to a measured scale.",
                  "示意图，画在 3D 模型胸廓上；手、卷尺和拇指移动都经过简化，不是按测量值的比例画的。")


# ------------------------------------------------------------------ 05 inter-rectus distance by finger widths (new)
# front() is copied from the 2026-12-09 pack (figure 01 there), so the three levels look the same.
RA = RA_C
APO, APO_E = "#f3efe4", "#8a8577"        # aponeurosis, rectus sheath and linea alba
FING, FING_E = "#f3d9c4", "#9b6b4e"      # fingertips
LINE_C = "#8c2f39"                       # measuring levels


def front(f, cx, gap, title_en, title_zh, fingers=None, dy=0):
    """Schematic front view of the rectus abdominis pair from the xiphoid to the pubis.
    gap: linea alba width in px at the heights ys; fingers: {y: number of finger widths} drawn as fingertips."""
    top, bot, umb = 210 + dy, 660 + dy, 487 + dy   # umbilicus 8/13 of the way down (8 cun above, 5 cun below)
    ys = [top, 330 + dy, 433 + dy, umb, 568 + dy, 620 + dy, bot]
    rw = [58, 74, 74, 70, 58, 44, 30]                # width of each rectus belly
    T.title(f, cx, top - 52, title_en, title_zh, 16)
    # trunk outline, costal margins and inguinal ligaments (schematic)
    for sg in (-1, 1):
        f.path(T.curve([(cx + sg * 8, top - 6), (cx + sg * 60, top + 22), (cx + sg * 105, top + 48), (cx + sg * 140, top + 58)]), BONE_E, 2.2, rough=False)
        f.path(T.curve([(cx + sg * 135, bot - 70), (cx + sg * 90, bot - 28), (cx + sg * 30, bot + 4)]), "#9a8f80", 1.6, dash="6 5", rough=False)
    pts_l, pts_r = [], []
    for y, g, w in zip(ys, gap, rw):
        pts_l.append(((cx - g / 2, y), (cx - g / 2 - w, y)))
        pts_r.append(((cx + g / 2, y), (cx + g / 2 + w, y)))
    for pts in (pts_l, pts_r):
        inner = [p[0] for p in pts]; outer = [p[1] for p in pts]
        d = T.curve(inner) + " L" + T.curve(outer[::-1])[1:] + "Z"
        f.path(d, RA, 1.8, T.tint(RA, 0.7), rough=False)
        for t in (0.33, 0.66):
            fib = [(i[0] + (o[0] - i[0]) * t, i[1]) for i, o in zip(inner, outer)]
            f.path(T.curve(fib), RA, 0.9, op=0.45, rough=False)
    la = [p[0] for p in pts_l] + [p[0] for p in pts_r][::-1]
    f.path(T.blob(la, 0.2), APO_E, 1.2, APO, rough=False)
    f.circle(cx, umb, 6, "#c9b8a3", APO_E, 1.4)
    for y, n in (fingers or {}).items():
        fw = 26
        x0 = cx - n * fw / 2
        k = 0
        while n - k > 0.01:
            part = min(1, n - k)
            f.raw(f'<rect x="{x0 + k * fw + 1:.1f}" y="{y - 11:.1f}" width="{fw * part - 2:.1f}" height="22" rx="{min(10, fw * part / 2 - 1):.1f}" fill="{FING}" stroke="{FING_E}" stroke-width="1.3"/>')
            k += 1
    return ys, umb


def f05():
    f = Fig("05", 1000, 1440, "Inter-rectus distance by palpation: finger widths at three levels",
            "触诊腹直肌间距：在三个高度数指宽")
    legend(f, 40, 118, ("patient", "hand", "start"))
    T.title(f, 500, 182, "A. Crook lying, arms crossed: lift the head and shoulders until the shoulder blades leave the bed",
            "A. 屈膝仰卧、双臂交叉：抬起头和肩，直到肩胛骨离开床面", 16)
    s = 0.95
    sh0 = (190, 420)
    table(f, 60, 860, sh0[1] + 34 * s, legs=False)
    J0, J1 = crook_J(sh0, s, 0, table_dy=34 * s), crook_J(sh0, s, 26, table_dy=34 * s)
    side_person(f, J0, s, fill=PALE, edge=PALE_E, far=PALE, far_e=PALE_E, legs=False, arms=False)
    side_person(f, J1, s)
    arc_arrow(f, J1["chest"], 190 * s, 188, 210, BLUE, 3.4)
    b = belly(J1, 0.5, s)
    a = ang_of(J1["hip"], J1["chest"]) + 90
    hc = P(b, a, 30 * s)
    exam_hand(f, hc[0], hc[1], a + 180, 0.95 * s)
    lab2(f, 40, 236, ["Fingertips pressed into the midline,", "between the inner edges of the recti"], "指尖压进中线，放在两侧腹直肌内缘之间", INK,
         to=(hc[0] + 14, hc[1] - 10))
    # ---------------- B
    f.path("M40,520 L960,520", "#ddd8cc", 1.4, rough=False)
    T.title(f, 500, 566, "B. Count the finger widths in the gap at each level", "B. 在每个高度数间隙里能放几指", 17)
    DY = 470
    typ = [12, 16, 22, 22, 15, 10, 7]
    dra = [16, 40, 54, 64, 26, 14, 8]
    cm = 22.0
    umb = 487 + DY
    up, dn = umb - 4.5 * cm, umb + 4.5 * cm
    front(f, 250, typ, "Under 2 finger widths at every level", "每个高度都不到 2 指", dy=DY, fingers={up: 1, umb: 1, dn: 0.5})
    front(f, 640, dra, "2 or more at any level: DRA", "任一高度 ≥2 指：腹直肌分离", dy=DY, fingers={up: 2, umb: 2.5, dn: 1})
    for y in (up, umb, dn):
        f.path(f"M110,{y:.1f} L795,{y:.1f}", LINE_C, 1.4, dash="7 5", rough=False)
    f.bi(804, up + 5, "4.5 cm above", "脐上 4.5 cm", 14, LINE_C, "start", "700")
    f.bi(804, umb + 5, "Umbilicus", "脐", 14, LINE_C, "start", "700")
    f.bi(804, dn + 5, "4.5 cm below", "脐下 4.5 cm", 14, LINE_C, "start", "700")
    lab(f, 30, 770, "Rectus abdominis", "腹直肌", RA, to=(195, 860))
    lab(f, 30, 1050, "Linea alba", "白线", APO_E, to=(248, 1040))
    T.note(f, 40, 1200, ["Fingertips: finger widths that fit between the inner edges of the recti during the lift.",
                         "In Sperstad 2016 and in Gluppe 2018 (the trial read on 12-10), a visible midline bulge also counted as DRA.",
                         "There is no single agreed cut-off; centimetre cut-offs differ between sources."],
           ["指尖：抬头时两侧腹直肌内缘之间能放下的指宽。", "Sperstad 2016 和 Gluppe 2018（12-10 精读的试验）里，中线看得见隆起也算腹直肌分离。",
            "没有统一的界值；各来源按厘米判断的标准也不同。"], INK, 14)
    return refoot(f.save("腹直肌间距的指宽触诊"), "Schematic: widths are not to scale; the tendinous intersections are not drawn.",
                  "示意图：宽度不按比例；腱划未画出。")


def f07():
    copy_library_figure("thorax-abdomen", "11-泵柄与桶柄运动", OUT, "07-泵柄与桶柄运动")


# ------------------------------------------------------------------ 06 chart of the numbers in chapter 01
SENS_C, SPEC_C = BLUE, GOLD
# (test en, test zh, target en, target zh, study, sensitivity, specificity, computed?)
ACC = [
    ("Beevor sign", "Beevor 征", "FSHD among neuromuscular diseases", "神经肌肉病中的 FSHD", "Shahrizaila 2005, n 20 + 28 (of 68)", 95, 93, False),
    ("Beevor sign", "Beevor 征", "Same question; 28 genetically proven, 15 of them atypical", "同一问题；28 名基因确诊，其中 15 名不典型", "Eger 2010, n 28 + 65", 54, 97, True),
    ("Carnett sign", "Carnett 征", "Non-specific abdominal pain, inpatients", "住院腹痛患者中的非特异性腹痛", "Gray 1988, n 158", 28, 95, True),
    ("Abdominal reflex", "腹壁浅反射", "Syrinx; absent or weak on either side", "脊髓空洞；任一侧消失或减弱", "Fujimori 2010, n 55", 89, 95, False),
    ("Abdominal reflex", "腹壁浅反射", "Syrinx; abnormal reflex (not defined)", "脊髓空洞；反射异常（未定义）", "Saifuddin 2005, n 73", 22, 91, True),
    ("Abdominal reflex", "腹壁浅反射", "Neuroaxial abnormality on MRI; asymmetry", "MRI 上的神经轴异常；不对称", "Karami 2014, n 143", 35, 100, True),
    ("Chest expansion", "胸廓扩张度", "Pleural effusion; asymmetric expansion", "胸腔积液；扩张不对称", "Kalantri 2007 via a review, n 278 †", 74, 91, False),
    ("Rectus gap", "腹直肌间距", "Gap over 2 cm on ultrasound; >2 fingers", "超声间隙 >2 cm；>2 指", "Roehling 2020 thesis, n 49 ‡", 4.5, 100, False),
]
# (measure en, measure zh, statistic, value, low, high, study en, study zh)
REL = [
    ("Chest expansion, tape", "胸廓扩张度，卷尺", "ICC", 0.85, 0.734, 0.911, "Upper level, 2 physiotherapists, 53 healthy young adults (Debouche 2016)", "上部，2 位物理治疗师，53 名健康年轻人"),
    ("Chest expansion, tape", "胸廓扩张度，卷尺", "ICC", 0.82, 0.691, 0.897, "Lower level, same study", "下部，同一研究"),
    ("Chest expansion, tape", "胸廓扩张度，卷尺", "ICC", None, 0.78, 0.84, "Between examiners, 70 men (Reddy 2019); range of four ICCs", "检查者之间，70 名男性；四个 ICC 的范围"),
    ("Chest expansion, tape", "胸廓扩张度，卷尺", "ICC", 0.66, None, None, "2 rheumatologists, 33 with ankylosing spondylitis (Calvo-Gutierrez 2016)", "2 位风湿科医生，33 名强直性脊柱炎患者"),
    ("Rectus gap, finger widths", "腹直肌间距，指宽", "kappa", 0.53, None, None, "2 physiotherapists, 20 women, 2 cm sites (Mota 2013)", "2 位物理治疗师，20 名女性，2 cm 位置"),
    ("Rectus gap, finger widths", "腹直肌间距，指宽", "kappa", None, 0.73, 0.77, "Same examiner a few days later, same study", "同一检查者几天后重测，同一研究"),
    ("Rectus gap, finger widths converted to mm", "腹直肌间距，指宽换算为毫米", "ICC", None, 0.66, 0.92, "2 physiotherapists, 90 parous women, three sites (Ojukwu 2023)", "2 位物理治疗师，90 名经产妇，三个位置"),
    ("Rectus gap, palpation vs ultrasound", "腹直肌间距，触诊对超声", "ICC", None, 0.007, 0.27, "Validity: agreement with ultrasound, not between examiners (Ojukwu 2023)", "效度：与超声的一致性，不是检查者之间"),
]


def f06():
    rows = len(ACC)
    RH = 92
    top = 300
    yb_acc = top + rows * RH
    rel_top = yb_acc + 370
    h = rel_top + 50 + len(REL) * 78 + 200
    f = Fig("06", 1000, h, "How far do the numbers go? Accuracy and reliability in chapter 01",
            "数字能说明多少：01 章引用的准确性与信度")
    panel_title(f, 40, 120, "A. Accuracy against a reference standard", "A. 与参考标准比较的准确性")
    f.raw(f'<rect x="40" y="176" width="24" height="15" fill="{SENS_C}"/>')
    f.bi(72, 189, "Sensitivity: people with the target condition who test positive", "敏感度：有目标疾病的人中检查阳性的比例", 13, INK, weight="400", gap=19, zsize=12)
    f.raw(f'<rect x="40" y="226" width="24" height="15" fill="{SPEC_C}"/>')
    f.bi(72, 239, "Specificity: people without it who test negative", "特异度：没有这个病的人中检查阴性的比例", 13, INK, weight="400", gap=19, zsize=12)
    x0, x1 = 560, 900
    sx = lambda v: x0 + (x1 - x0) * v / 100
    for v in range(0, 101, 25):
        x = sx(v)
        f.raw(f'<line x1="{x:.0f}" y1="{top - 16}" x2="{x:.0f}" y2="{yb_acc - 14}" stroke="#ddd8cc" stroke-width="1.2"/>')
        f.text(x, top - 24, f"{v}%", 12, MUTE, "middle", "400")
    for i, (ten, tzh, gen, gzh, study, se, sp, calc) in enumerate(ACC):
        y = top + i * RH
        f.bi(40, y + 12, ten, tzh, 15, INK, gap=20, zsize=13)
        f.text(186, y + 12, gen, 12, INK, "start", "400")
        f.text(186, y + 31, gzh, 12, ZH, "start", "400", lang="zh-CN")
        f.text(186, y + 50, study + (" *" if calc else ""), 12, MUTE, "start", "400")
        for k, (val, col) in enumerate(((se, SENS_C), (sp, SPEC_C))):
            yy = y + k * 28
            f.raw(f'<rect x="{x0}" y="{yy}" width="{max(sx(val) - x0, 2):.1f}" height="21" rx="3" fill="{col}"/>')
            f.text(sx(val) + 7, yy + 16, f"{val:g}%", 13, INK, "start", "700")
        if i < rows - 1:
            f.raw(f'<line x1="40" y1="{y + RH - 20}" x2="960" y2="{y + RH - 20}" stroke="#ece7dc" stroke-width="1"/>')
    yb = yb_acc + 6
    notes(f, 40, yb, ["* By our calculation from the counts the study prints.  † As reported by a review; we read only the original's abstract.",
                      "Shahrizaila 2005: 20 with FSHD and 28 with other neuromuscular diseases; 20 neurological controls not shown (specificity 100% in them).",
                      "Saifuddin 2005: the abstract does not define 'abnormal'; Fujimori 2010 (Table 9) lists it as asymmetry,",
                      "but of the two true positives one had one-sided absence and the other complete absence.",
                      "‡ A doctoral thesis, not peer reviewed; umbilicus, head just lifted (the thesis's 'rest'); 0% at the other three readings.",
                      "Carnett sign, Takada 2011 (130 enrolled; 19 + 22 + 62 = 103 by final diagnosis, by our calculation): LR+ 2.62 and",
                      "LR− 0.23 for abdominal wall pain; the abstract gives no sensitivity or specificity, so it has no bars."],
          ["* 按研究印出的人数由我们计算。† 转引自一篇综述；原文我们只读了摘要。",
           "Shahrizaila 2005：共 68 人，图中为 20 名 FSHD 和 28 名其他神经肌肉病患者；20 名神经科对照未画出（其特异度 100%）。",
           "Saifuddin 2005：摘要没有定义“异常”；Fujimori 2010 表 9 列为不对称，",
           "但两名真阳性中一人单侧消失、另一人完全消失。",
           "‡ 博士论文，未经同行评审；脐部，头刚抬离枕头（论文所称的放松位）；另外三种读法为 0%。",
           "Carnett 征，Takada 2011（纳入 130 人；按最终诊断分组的 19 + 22 + 62 = 103 人，按我们的计算）：",
           "对腹壁痛 LR+ 2.62、LR− 0.23；摘要没有敏感度和特异度，所以不画条。"], INK, 13)
    # ---- B reliability
    panel_title(f, 40, rel_top - 70, "B. Do two measurements agree? Reliability, and validity in the last row", "B. 两次测量是否一致：信度；最后一行为对照超声的效度")
    f.text(40, rel_top - 14, "ICC for centimetres, kappa for grades; 1 = perfect agreement, 0 = chance (kappa) or none (ICC)", 12, MUTE, "start", "400")
    f.text(40, rel_top + 4, "厘米数据用 ICC，分级用 kappa；1 = 完全一致，0 = 只靠机会（kappa）或毫无一致（ICC）", 11, ZH, "start", "400", lang="zh-CN")
    rx0, rx1 = 620, 920
    rsx = lambda v: rx0 + (rx1 - rx0) * v
    rt = rel_top + 50
    rb = rt + max(1, len(REL)) * 78
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        x = rsx(v)
        f.raw(f'<line x1="{x:.0f}" y1="{rt - 16}" x2="{x:.0f}" y2="{rb - 20}" stroke="#ddd8cc" stroke-width="1.2"/>')
        f.text(x, rt - 24, f"{v:g}", 12, MUTE, "middle", "400")
    for i, (men, mzh, stat, val, lo, hi, sen, szh) in enumerate(REL):
        y = rt + i * 78
        if i:
            f.raw(f'<line x1="40" y1="{y - 22}" x2="960" y2="{y - 22}" stroke="#ece7dc" stroke-width="1"/>')
        f.text(40, y + 4, men, 14, INK, "start", "700")
        f.text(40, y + 23, sen, 12, MUTE, "start", "400")
        f.text(40, y + 41, f"{mzh}：{szh}", 12, ZH, "start", "400", lang="zh-CN")
        if val is None:
            f.raw(f'<rect x="{rsx(lo):.1f}" y="{y + 1}" width="{rsx(hi) - rsx(lo):.1f}" height="14" rx="7" fill="{TEAL}"/>')
            f.text((rsx(lo) + rsx(hi)) / 2, y + 36, f"{stat} {lo:g}–{hi:g}", 13, INK, "middle", "700")
            continue
        if lo is not None:
            f.raw(f'<line x1="{rsx(lo):.1f}" y1="{y + 8}" x2="{rsx(hi):.1f}" y2="{y + 8}" stroke="{TEAL}" stroke-width="3"/>')
        f.raw(f'<circle cx="{rsx(val):.1f}" cy="{y + 8}" r="8" fill="{TEAL}"/>')
        f.text(rsx(val), y + 36, f"{stat} {val:g}", 13, INK, "middle", "700")
    notes(f, 40, rb + 6, ["Dot: one value; line: its 95% confidence interval; bar: the range of several values.",
                          "Calvo-Gutierrez 2016 prints only a lower 95% bound (above 0.41); Mota 2013 prints no interval.",
                          "Ojukwu 2023 converted finger counts to mm with average finger widths (index 1.4 cm, middle 1.6 cm), so it gives ICCs."],
          ["圆点：单个数值；线：95% 置信区间；条：几个数值的范围。",
           "Calvo-Gutierrez 2016 只给出 95% 区间的下限（高于 0.41）；Mota 2013 没有给出区间。",
           "Ojukwu 2023 按平均指宽（食指 1.4 cm、中指 1.6 cm）把指数换算成毫米，所以用 ICC。"], INK, 13)
    foot(f.save("五项检查的准确性与信度"), "Numbers as reported by the cited studies or calculated from their counts; chapter 01 gives each study's details.",
         "数字按所引研究的报告，或由其人数计算；每项研究的细节见 01 章。")


def build(out_dir):
    set_out(out_dir)
    global OUT
    OUT = pathlib.Path(out_dir)
    for fn in (f01, f02, f03, f04, f05, f06, f07, f08):
        fn()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "资源")
