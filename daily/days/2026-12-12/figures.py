#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 9 Saturday 2026-12-12: the weekly quiz (new and old mixed) and spaced review, thorax-abdomen chapter.
Run via pipeline (figures step) or: python3 figures.py <out_dir>.

All four figures are numbered self-test versions of figures the week already showed, drawn on the chapter's base art
(library/thorax-abdomen/figures/tools, read only: the same outlines, stages, landmark points and schematic shapes);
no new anatomy is added and every numbered point is where the week's figure put it.
01 redraws Monday's figure 01 (days/2026-12-07/figures.py) with numbers in place of the point codes, without the
   labels of the linea alba and rectus abdominis and without the "find the 12th rib tip first" arrow;
02 redraws Tuesday's lettered figure 03 (days/2026-12-08/figures.py) with the letters J-R replaced by numbers in a new order;
03 redraws Thursday's lettered figure 03 (days/2026-12-10/figures.py) with the letters A-M replaced by numbers in a new order;
04 redraws Wednesday's figure 05 (days/2026-12-09/figures.py) with numbers in place of the structure names and letters in
   a new order on the four red rings, without the list that names the rings."""
import math, pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
sys.path.insert(0, str(REPO / "library" / "thorax-abdomen" / "figures" / "tools"))
import trunkfig as T  # noqa: E402

NUM = "#1f5f8b"      # number tags
LINE = "#8c2f39"     # scales and dashed lines


def numto(f, x, y, txt, to, col=NUM, mark=True, gap=16, r=15):
    """Number tag at (x, y) with a leader to the figure point `to` (a small ring marks the point unless mark=False)."""
    dx, dy = to[0] - x, to[1] - y
    d = max(math.hypot(dx, dy), 1.0)
    end = (to[0] - dx / d * (0 if mark else 11), to[1] - dy / d * (0 if mark else 11))
    f.leader(x + dx / d * gap, y + dy / d * gap, end[0], end[1], col)
    if mark:
        f.circle(to[0], to[1], 3.4, col, "#fff", 1.2)
    T.tag(f, x, y, txt, col, r)


def refoot(p, en, zh):
    """Replace the engine's default footer ('Schematic; pathway and layers are simplified.') with a figure's own."""
    svg = p.read_text(encoding="utf-8")
    svg = svg.replace("Schematic; pathway and layers are simplified.", en).replace("解剖示意；走行与层次经过简化。", zh)
    p.write_text(svg, encoding="utf-8")
    return p


def halo(f, x, y, txt, col, size=13, anchor="middle"):
    f.raw(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="700" '
          f'stroke="#fcfaf4" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{esc(txt)}</text>')


def halo_bi(f, x, y, en, zh, col, size=13, anchor="start"):
    for k, (txt, sz, w, lang) in enumerate(((en, size, "700", "en"), (zh, size - 1, "400", "zh-CN"))):
        f.raw(f'<text x="{x:.1f}" y="{y + k * (size + 5):.1f}" font-size="{sz}" fill="{col}" text-anchor="{anchor}" font-weight="{w}" lang="{lang}" '
              f'stroke="#fcfaf4" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{esc(txt)}</text>')


# ------------------------------------------------------------------ 01 the week's acupoints, numbered (Monday's figure 01)
CV_C, SP_C = "#7a3e9d", "#b0652a"
REF = "#8a8174"      # this week's chapter points (grey on Monday)
DOT = "#c0392b"      # Monday's four points (red on Monday)
UM, PS = 1.02, T.LM["pubic-symphysis-top"][1]   # Monday's (and the chapter's figure 14) schematic umbilicus and pubic symphysis
LOW = (UM - PS) / 5          # 1 cun below the umbilicus (umbilicus to upper border of the pubic symphysis = 5 cun)
WIDE = 0.19 / 8              # 1 transverse cun (between the nipples = 8 cun)
RIB12_TIP = (-0.0815, 1.0564, -0.038)   # lowest point of the right 12th rib outline (its free end), as on Monday
RIB11_TIP = (-0.1128, 1.0590, -0.0022)  # lowest point of the right 11th rib outline, as on Monday
BX, BY = -720, 1000          # shift of panel B, as on Monday


def dot(f, x, y, col=DOT, r=8):
    f.circle(x, y, r, col, "#fff", 2.2)


def f01():
    f = Fig("01", 900, 2080, "Self-test: seven acupoints of the trunk wall", "自测：躯干壁上的七个穴位")
    # A. anterior view of the abdomen (Monday's panel A)
    T.title(f, 450, 128, "A. Anterior view", "A. 前面观")
    s = T.Stage(f, "ant", 0.0, -0.975, 450, 630, 2300)
    T.clip_begin(f, 40, 175, 820, 860)
    s.skin(); T.torso(s, ribs=range(7, 13), op=0.4)
    s.shape("linea-alba", "#8a7d6a", "#f3ead8", 1.0, op=0.75)
    for side in ("rectus-abdominis", "rectus-abdominis-left"):
        s.muscle(side, op=0.25, dash="6 4")
    f.end()
    P = lambda x, y: s.P([x, y, 0])
    um = P(0, UM)
    f.circle(um[0], um[1], 7, "#6b5f4c", "#fff", 1.6)
    # cun scale: umbilicus to the upper border of the pubic symphysis = 5 cun (as on Monday)
    a, b = P(-0.15, UM), P(-0.15, PS)
    f.path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}", LINE, 2.0, rough=False)
    for k in range(6):
        yy = a[1] + (b[1] - a[1]) * k / 5
        f.path(f"M{a[0] - 7:.1f},{yy:.1f} L{a[0] + 7:.1f},{yy:.1f}", LINE, 1.6, rough=False)
        halo(f, a[0] - 12, yy + 5, f"{k}", LINE, 13, "end")
    halo_bi(f, a[0] + 14, (a[1] + b[1]) / 2 + 40, "5 cun", "5 寸", LINE, 14, "start")
    for yy in (UM - 1.5 * LOW, UM - 4 * LOW):
        p, q = P(-0.15, yy), P(0.0, yy)
        f.path(f"M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}", CV_C, 1.0, dash="4 5", rough=False, op=0.6)
    # level of the umbilicus with the 2 and 4 cun marks (8 cun between the nipples), as on Monday
    l, r = P(-0.14, UM), P(0.14, UM)
    f.path(f"M{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f}", SP_C, 1.4, dash="9 6", rough=False, op=0.8)
    a2, b2 = P(0, UM + 0.018), P(-4 * WIDE, UM + 0.018)
    f.path(f"M{a2[0]:.1f},{a2[1]:.1f} L{b2[0]:.1f},{b2[1]:.1f}", SP_C, 1.8, rough=False)
    for c in (0, 2, 4):
        p = P(-c * WIDE, UM + 0.018)
        f.path(f"M{p[0]:.1f},{p[1] - 6:.1f} L{p[0]:.1f},{p[1] + 6:.1f}", SP_C, 1.8, rough=False)
    halo_bi(f, (a2[0] + b2[0]) / 2, a2[1] - 30, "4 cun", "4 寸", SP_C, 14, "middle")
    # the points, where Monday drew them; numbered without codes
    cv4, st25 = P(0, UM - 3 * LOW), P(-2 * WIDE, UM)
    dot(f, *cv4, REF, 6); dot(f, *st25, REF, 6)
    cv6, cv3 = P(0, UM - 1.5 * LOW), P(0, UM - 4 * LOW)
    dot(f, *cv6); dot(f, *cv3)
    sp = {sg: P(sg * 4 * WIDE, UM) for sg in (-1, 1)}
    for q in sp.values():
        dot(f, *q)
    numto(f, cv6[0] + 70, cv6[1] - 22, "4", cv6, mark=False)
    numto(f, cv4[0] + 70, cv4[1] + 4, "7", cv4, mark=False)
    numto(f, cv3[0] + 70, cv3[1] + 30, "2", cv3, mark=False)
    numto(f, sp[1][0] + 30, sp[1][1] + 70, "1", sp[1], mark=False)        # viewer's right (the person's left)
    numto(f, st25[0] + 8, st25[1] + 70, "5", st25, mark=False)
    halo_bi(f, um[0] + 14, um[1] - 34, "Umbilicus", "脐", "#6b5f4c", 13, "start")
    pq = P(0, PS); f.circle(pq[0], pq[1], 4, "#6b5f4c", "#fff", 1.4)
    f.path(f"M{pq[0] + 3:.1f},{pq[1] + 5:.1f} L{pq[0] + 96:.1f},1040", "#6b5f4c", 1.2, rough=False)
    halo_bi(f, pq[0] + 100, 1056, "Upper border of the pubic symphysis", "耻骨联合上缘", "#6b5f4c", 13, "start")
    halo_bi(f, 60, 205, "Person's right", "受检者右侧", T.GREY, 13, "start")

    # B. posterior view of the lower right trunk (Monday's panel B)
    T.title(f, 1160 + BX, 128 + BY, "B. Posterior view, right side", "B. 后面观（右侧）")
    t = T.Stage(f, "post", 0.055, -1.05, 1160 + BX, 560 + BY, 3000)
    T.clip_begin(f, 890 + BX, 175 + BY, 560, 700)
    t.cage(ribs=range(9, 13), vertebrae=["t9", "t10", "t11", "t12"], sternum=False, w=1.4, op=0.7)
    t.spine(["l1", "l2", "l3", "l4", "l5"], sacrum=True, w=1.4, op=0.7)
    t.bones(("hip-bone", "hip-bone-left"), 1.4, 0.7)
    f.end()
    g = t.P([RIB12_TIP[0], RIB12_TIP[1] - 0.008, RIB12_TIP[2]])
    lr = t.P([RIB11_TIP[0], RIB11_TIP[1] - 0.008, RIB11_TIP[2]])
    dot(f, *lr, REF, 6)
    dot(f, *g)
    numto(f, lr[0] + 60, lr[1] + 70, "3", lr, mark=False)
    numto(f, g[0] - 70, g[1] + 70, "6", g, mark=False)
    for (lx, ly), (sx, sy), en, zh, to in (((1095 + BX, 495 + BY), (1095 + BX, 477 + BY), "12th rib", "第 12 肋", t.at("rib12-angle")),
                                           ((1425 + BX, 420 + BY), (1388 + BX, 412 + BY), "11th rib", "第 11 肋", t.P([-0.112, 1.085, -0.03]))):
        f.path(f"M{sx:.1f},{sy:.1f} L{to[0]:.1f},{to[1]:.1f}", T.INK, 1.2, rough=False)
        f.circle(to[0], to[1], 3, T.INK, T.INK, 1)
        halo_bi(f, lx, ly, en, zh, T.INK, 14, "middle")
    q = t.P([-0.096, 1.0119, -0.03]); halo_bi(f, q[0] + 10, q[1] + 30, "Iliac crest", "髂嵴", T.INK, 13, "start")
    for lvl in ("t12", "l1", "l2", "l3", "l4"):
        q = t.P([0.0, T.LM[f"{lvl}-body"][1], T.LM[f"{lvl}-body"][2]])
        halo(f, 890 + BX - 10, q[1] + 5, lvl.upper(), T.GREY, 13, "end")
    halo_bi(f, 1440 + BX, 205 + BY, "Person's right", "受检者右侧", T.GREY, 13, "end")

    T.note(f, 50, 1892,
           ["Red dots: Monday's four points; a point on both sides is numbered on one side only.",
            "Grey dots: three points of this week's chapter that Monday showed for orientation.",
            "Umbilicus placed schematically, as in the chapter; cun are proportional to this model only.",
            "Learning reference only, not clinically calibrated; it does not show a needle depth, direction or path."],
           ["红点：周一的四个穴位；两侧都有的穴只在一侧编号。",
            "灰点：周一作为参照画出的、本周章节中的三个穴位。",
            "脐的位置为示意（与章节相同）；寸按本模型的比例折量。",
            "仅作学习参照，未经临床校准；不表示进针深度、方向或路径。"])
    refoot(f.save("躯干壁七穴-编号自测"),
           "Same points as Monday's figure 01; the answers are in the quiz.", "点位与周一图 01 相同；答案见小测题。")


# ------------------------------------------------------------------ 02 numbered intercostal space (Tuesday's figure 03)
def f02():
    f = Fig("02", 820, 900, "Self-test: one intercostal space in section", "自测：一个肋间隙的纵切面")
    EI, II, IM = (T.COLOR[k] for k in ("external-intercostals", "internal-intercostals", "innermost-intercostals"))
    VEIN, ART = "#3f6fb0", "#c0392b"
    dy = -60
    cx = 380
    Y = lambda y: y + dy
    f.bi(cx - 250, Y(205), "Outside (skin)", "外（皮肤侧）", 14, GREY, "middle", "700")
    f.bi(cx + 310, Y(205), "Inside (lung)", "内（肺侧）", 14, GREY, "middle", "700")
    up = f"M{cx - 46},{Y(250)} Q{cx + 60},{Y(240)} {cx + 52},{Y(330)} Q{cx + 50},{Y(372)} {cx + 34},{Y(384)} Q{cx + 20},{Y(360)} {cx - 2},{Y(372)} Q{cx - 40},{Y(380)} {cx - 50},{Y(330)} Z"
    lo = f"M{cx - 46},{Y(640)} Q{cx + 56},{Y(628)} {cx + 52},{Y(720)} Q{cx + 40},{Y(776)} {cx},{Y(772)} Q{cx - 44},{Y(770)} {cx - 50},{Y(715)} Z"
    ext = [(cx - 44, Y(372)), (cx - 10, Y(374)), (cx - 10, Y(640)), (cx - 44, Y(646))]
    inn = [(cx - 8, Y(374)), (cx + 18, Y(362)), (cx + 18, Y(636)), (cx - 8, Y(640))]
    im = [(cx + 36, Y(384)), (cx + 54, Y(330)), (cx + 62, Y(330)), (cx + 60, Y(700)), (cx + 50, Y(660)), (cx + 36, Y(636))]
    T.poly(f, ext, EI, T.tint(EI)); T.poly(f, inn, II, T.tint(II)); T.poly(f, im, IM, T.tint(IM))
    f.path(up, BONE_E, 1.8, BONE); f.path(lo, BONE_E, 1.8, BONE)
    f.bi(cx - 10, Y(310), "Rib above", "上位肋", 13, "#7a6a55", "middle", "700")
    f.bi(cx - 2, Y(708), "Rib below", "下位肋", 13, "#7a6a55", "middle", "700")
    f.path(f"M{cx + 74},{Y(240)} L{cx + 74},{Y(790)}", "#8a8f6a", 2.2, rough=False)
    f.path(f"M{cx + 88},{Y(240)} L{cx + 88},{Y(790)}", "#b0567a", 2.6, rough=False)
    for yy, col in ((398, VEIN), (426, ART), (454, T.NERVE)):
        f.circle(cx + 27, Y(yy), 11, col, "#fff", 2)
    for yy, col in ((606, T.NERVE), (620, ART)):
        f.circle(cx + 27, Y(yy), 5, col, "#fff", 1.5)
    f.arrow(f"M{cx - 330},{Y(585)} L{cx - 60},{Y(630)}", "#444", 2.2, dash="7 5")
    # Tuesday's tag positions and target points; the letter it replaces is in the comment
    for txt, (x, yy), to in (("5", (640, Y(300)), (cx + 30, Y(372))),     # J
                             ("9", (640, Y(380)), (cx + 38, Y(398))),     # K
                             ("7", (640, Y(450)), (cx + 38, Y(426))),     # L
                             ("2", (640, Y(520)), (cx + 38, Y(454))),     # M
                             ("8", (640, Y(600)), (cx + 56, Y(520))),     # P
                             ("3", (640, Y(680)), (cx + 88, Y(690))),     # Q
                             ("6", (150, Y(420)), (cx - 30, Y(440))),     # N
                             ("1", (150, Y(500)), (cx + 4, Y(500)))):     # O
        numto(f, x, yy, txt, to)
    numto(f, 70, Y(540), "4", (cx - 330, Y(585)))                          # R
    T.note(f, 40, 770, ["Each number points to the same place as a letter in Tuesday's figure 03; the numbers are in a new order.",
                        "4 marks a path, not a structure."],
           ["每个编号指的位置和周二图 03 的一个字母相同；编号顺序已打乱。", "4 号标的是一条路径，不是结构。"])
    f.save("肋间隙纵切面-编号自测")


# ------------------------------------------------------------------ 03 numbered rib-joint ligaments (Thursday's figure 03)
RAD, RAD_F = "#2f6f8f", "#cfe3ee"
IAL = "#8c2f39"
CTL, CTL_F = "#4f7a3a", "#d8e8cf"
LCT, LCT_F = "#b8730f", "#f6e3c4"
SCT, SCT_F = "#5b4a7a", "#e0d8ec"
CAP = "#6f6a60"
JNT = "#8c2f39"
DISC, DISC_E = T.CART, T.CART_E
SYN = "#9fd0e6"
# Thursday's letters (first-appearance order) → today's numbers
RIB_NUM = {("Head of the rib", "肋头"): "9",                       # A
           ("Radiate ligament", "肋头辐状韧带"): "4",              # B
           ("Neck of the rib", "肋颈"): "7",                        # C
           ("Costotransverse ligament", "肋横突韧带"): "11",        # D
           ("Transverse process of T7", "第 7 胸椎横突"): "13",     # E
           ("Tubercle of the rib", "肋结节"): "3",                  # F
           ("Lateral costotransverse ligament", "肋横突外侧韧带"): "8",   # G
           ("Transverse process of T6", "第 6 胸椎横突"): "5",      # H
           ("Superior costotransverse ligament", "肋横突上韧带"): "1",    # I
           ("Intervertebral disc", "椎间盘"): "10",                 # J
           ("Synovial cavity", "关节腔"): "2",                       # K
           ("Capsule", "关节囊"): "12",                               # L
           ("Intra-articular ligament (crest to disc)", "肋头关节内韧带（肋头嵴至椎间盘）"): "6"}   # M


def clip_poly(f, pts):
    cid = f.id("cp" + str(len(f.p)))
    f.raw(f'<clipPath id="{cid}"><path d="M' + " L".join("%.1f,%.1f" % p for p in pts) + f'Z"/></clipPath><g clip-path="url(#{cid})">')


def along(pts, t):
    seg = len(pts) - 1
    k = min(int(t * seg), seg - 1)
    u = t * seg - k
    return (pts[k][0] + (pts[k + 1][0] - pts[k][0]) * u, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * u)


def lig(f, a_pts, b_pts, col, fill, n=5, op=0.92):
    poly = list(a_pts) + list(b_pts)[::-1]
    f.path(T.blob(poly, 0.12), col, 1.4, fill, op=op, rough=False)
    for i in range(n):
        t = (i + 0.5) / n
        a, b = along(a_pts, t), along(b_pts, t)
        f.path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}", col, 1.1, op=0.8, rough=False)


def joint_ring(f, x, y, r=13):
    f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{JNT}" fill-opacity=".14" stroke="{JNT}" stroke-width="2" stroke-dasharray="5 4"/>')


class Numberer:
    """Thursday's lettered badge, with today's number from RIB_NUM in place of the letter; unnumbered labels stay names."""
    def __init__(s, f):
        s.f, s.used = f, set()

    def __call__(s, x, y, en, zh, col=INK, to=None, anchor="start", size=15, letter=True, key=None):
        if not letter:
            T.label(s.f, x, y, en, zh, col, anchor, size, to=to)
            return
        n = RIB_NUM[key or (en, zh)]
        s.used.add(n)
        bx = x + (14 if anchor == "start" else -14)
        if to:
            s.f.leader(bx, y - 5, to[0], to[1], col)
            s.f.circle(to[0], to[1], 3.2, col, "#fff", 1)
        s.f.circle(bx, y - 5, 15, col, "#fff", 2)
        s.f.text(bx, y, n, 15 if len(n) < 2 else 14, "#fff", "middle", "700")


def f03():
    f = Fig("03", 1000, 2130, "Self-test: the two joints behind the right seventh rib", "自测：右侧第 7 肋后方的两个关节")
    lab = Numberer(f)
    # ---------------- A: from above (as on Thursday)
    T.title(f, 500, 126, "A. From above: T7 and the right seventh rib (left half of the vertebra removed)",
            "A. 上面观：第 7 胸椎与右侧第 7 肋（去掉椎骨左半）", 17)
    MID = 360
    s = T.Stage(f, "sup", 0.04, 0.06, MID + 340, 430, 8500)
    T.clip_begin(f, MID, 170, 985 - MID, 600)
    s.shape("skeleton-vertebra-t7", BONE_E, BONE, 1.5)
    s.bones(("rib7",))
    f.end()
    cid = f.id("vt")
    f.raw(f'<clipPath id="{cid}"><path d="{s.d(T.OUTLINES["sup"]["skeleton-vertebra-t7"])}" fill-rule="evenodd"/></clipPath>'
          f'<path d="M{MID},170 L{MID},770" stroke="{BONE_E}" stroke-width="1.6" stroke-dasharray="6 4" clip-path="url(#{cid})"/>')

    def A(x, z):
        return s.P([x, 1.29, z])
    up = [A(-0.0170, -0.0690), A(-0.0185, -0.0710), A(-0.0223, -0.0731), A(-0.0248, -0.0753), A(-0.0285, -0.0771)]
    lo = [A(-0.0170, -0.0700), A(-0.0178, -0.0725), A(-0.0210, -0.0753), A(-0.0238, -0.0764), A(-0.0285, -0.0773)]
    lig(f, up, lo, CTL, CTL_F, 7)
    lig(f, [A(-0.0383, -0.0840), A(-0.0382, -0.0856)], [A(-0.0471, -0.0872), A(-0.0488, -0.0884)], LCT, LCT_F, 4)
    lig(f, [A(-0.0212, -0.0582), A(-0.0190, -0.0622)], [A(-0.0168, -0.0520), A(-0.0164, -0.0590)], RAD, RAD_F, 4)
    hd = T.LM["rib7-head"]
    cv = s.P([hd[0], hd[1], hd[2] + 0.002])
    ct = A(-0.0395, -0.0843)
    joint_ring(f, *cv)
    joint_ring(f, *ct)
    lab(28, 236, "Body of T7 (cut at the midline)", "第 7 胸椎椎体（在正中切开）", GREY, to=A(-0.006, -0.040), letter=False)
    lab(28, 430, "Head of the rib", "肋头", INK, to=(cv[0] + 22, cv[1] + 12))
    lab(28, 540, "Vertebral canal", "椎管", GREY, to=A(-0.004, -0.075), letter=False)
    lab(28, 700, "Spinous process", "棘突", GREY, to=s.at("t7-sp", dx=-0.002, dz=0.006), letter=False)
    lab(545, 196, "Radiate ligament (front of the head; face-on in B)", "肋头辐状韧带（在肋头前方；B 图正面可见）", RAD,
        to=A(-0.0185, -0.0560), key=("Radiate ligament", "肋头辐状韧带"))
    lab(560, 262, "Costovertebral joint", "肋头关节（肋椎关节）", JNT, to=(cv[0] + 10, cv[1] - 9), letter=False)
    lab(700, 404, "Neck of the rib", "肋颈", INK, to=A(-0.032, -0.0715))
    lab(700, 338, "Costotransverse ligament", "肋横突韧带", CTL, to=A(-0.0236, -0.0757))
    lab(200, 800, "Transverse process of T7", "第 7 胸椎横突", INK, to=A(-0.031, -0.0815))
    lab(840, 560, "Tubercle of the rib", "肋结节", INK, to=A(-0.0468, -0.0861))
    lab(745, 772, "Lateral costotransverse ligament", "肋横突外侧韧带", LCT, to=A(-0.0435, -0.0864))
    lab(800, 478, "Costotransverse joint", "肋横突关节", JNT, to=(ct[0] + 8, ct[1] - 10), letter=False)

    # ---------------- B: from the right side (as on Thursday)
    T.title(f, 500, 872, "B. From the right side: T6 and T7; the rib is cut beyond the tubercle",
            "B. 右侧面观：第 6、7 胸椎；肋在肋结节外侧切断", 17)
    DX, DY = -120, 680
    b = T.Stage(f, "lat", -0.07, -1.305, 560 + DX, 500 + DY, 8000)

    def B(x, y):
        return (x + DX, y + DY)
    for pts in ([(600, 455), (805, 451), (846, 441), (856, 432), (856, 496), (838, 487), (785, 498), (600, 499)],
                [(605, 686), (680, 684), (866, 651), (872, 696), (710, 724), (600, 736)]):
        f.path("M" + " L".join("%.1f,%.1f" % B(*p) for p in pts) + "Z", DISC_E, 1.2, DISC, rough=False)
    T.clip_begin(f, 20, 930, 960, 520)
    for lv in ("t6", "t7", "t8"):
        b.shape(T.VERT[lv], BONE_E, BONE, 1.5)
    f.end()
    cut = [(500, 390), (690, 390), (690, 560), (560, 575), (500, 620), (462, 665), (395, 585), (470, 480)]
    clip_poly(f, [B(*p) for p in cut])
    b.shape("skeleton-seventh-rib-right", BONE_E, T.SHADE, 1.5)
    f.end()
    c1, c2 = B(462, 665), B(395, 585)
    f.path(f"M{c1[0]:.1f},{c1[1]:.1f} L{c2[0]:.1f},{c2[1]:.1f}", BONE_E, 1.6, dash="5 4", rough=False)
    lig(f, [B(642, 445), B(653, 468)], [B(716, 398), B(733, 428)], RAD, RAD_F, 4)
    lig(f, [B(654, 469), B(654, 491)], [B(735, 462), B(735, 496)], RAD, RAD_F, 4)
    lig(f, [B(653, 492), B(642, 518)], [B(733, 532), B(716, 562)], RAD, RAD_F, 4)
    lig(f, [B(458, 512), B(494, 470)], [B(398, 346), B(432, 340)], SCT, SCT_F, 5)
    lab(28, 960, "Transverse process of T6", "第 6 胸椎横突", INK, to=B(410, 318))
    lab(28, 1100, "Superior costotransverse ligament", "肋横突上韧带", SCT, to=B(452, 420))
    lab(28, 1432, "Tubercle (rib cut here)", "肋结节（肋在此切断）", INK, to=B(425, 625), key=("Tubercle of the rib", "肋结节"))
    lab(28, 1346, "Spinous process of T6", "第 6 胸椎棘突", GREY, to=(224, 1306), letter=False)  # inside the tip, so the leader does not lie on the outline
    lab(780, 1030, "Body of T6", "第 6 胸椎椎体", GREY, to=B(800, 380), letter=False)
    lab(780, 1110, "Radiate ligament", "肋头辐状韧带", RAD, to=B(728, 480))
    lab(780, 1204, "Intervertebral disc", "椎间盘", DISC_E, to=B(805, 476))
    lab(780, 1292, "Body of T7", "第 7 胸椎椎体", GREY, to=B(800, 600), letter=False)

    # ---------------- C: section through the joint of the head, seen from behind (schematic, as on Thursday)
    T.title(f, 500, 1530, "C. Section through the joint of the head, seen from behind (schematic)",
            "C. 经肋头关节的切面，从后方看（示意）", 17)
    f.bi(250, 1596, "Ribs 2–9 (here rib 7)", "第 2–9 肋（此处为第 7 肋）", 15, INK, "middle", "700")
    f.bi(750, 1596, "Ribs 1, 10, 11 and 12", "第 1、10、11、12 肋", 15, INK, "middle", "700")
    _section(f, lab, 250, 1760, two=True)
    _section(f, lab, 750, 1760, two=False)
    T.note(f, 40, 1985, ["Each number marks the same place as a letter in Thursday's figure 03; the numbers are in a new order.",
                         "A repeated number has the same name each time; in panel C, the two 2s and the two 12s are in two different joints."],
           ["每个编号标的位置和周四图 03 的一个字母相同；编号顺序已打乱。", "重复出现的编号名称都相同；C 图中的两个 2、两个 12 分属两个不同的关节。"], INK, 14)
    assert lab.used == set(RIB_NUM.values()), sorted(set(RIB_NUM.values()) - lab.used)
    refoot(f.save("肋头关节与肋横突关节-编号自测"),
           "Same drawing as Thursday's figures 02 and 03; the answers are in the quiz.",
           "与周四图 02、03 为同一张图；答案见小测题。")


def _section(f, lab, cx, cy, two=True):
    """Thursday's schematic coronal section of the joint of the head of a rib, seen from behind."""
    bx0, bx1 = cx - 200, cx - 40
    hx = bx1 + 200
    if two:
        P1, P2, P3, P4, P5 = (bx1, cy - 46), (bx1 - 40, cy - 12), (bx1 - 38, cy), (bx1 - 40, cy + 12), (bx1, cy + 46)
        T.poly(f, [(bx0, cy - 140), (bx1, cy - 140), P1, P2, (bx0, cy - 12)], BONE_E, BONE, 1.5)
        T.poly(f, [(bx0, cy + 12), P4, P5, (bx1, cy + 140), (bx0, cy + 140)], BONE_E, BONE, 1.5)
        T.poly(f, [(bx0, cy - 12), P2, P3, P4, (bx0, cy + 12)], DISC_E, DISC, 1.2)

        def off(p, sg):
            return (p[0] + 5.5, p[1] + sg * 5.8)
        Q1, Q2 = off(P1, 1), off((P1[0] - 24, P1[1] + 22.6), 1)
        R1, R2 = off(P5, -1), off((P5[0] - 24, P5[1] - 22.6), -1)
        crest = (bx1 - 16, cy)
        T.poly(f, [Q1, (bx1 + 60, cy - 50), (hx, cy - 36), (hx, cy + 36), (bx1 + 60, cy + 50), R1, R2, crest, Q2], BONE_E, T.SHADE, 1.5)
        for a, b2, c, d in ((P1, (P1[0] - 24, P1[1] + 22.6), Q2, Q1), (P5, (P5[0] - 24, P5[1] - 22.6), R2, R1)):
            T.poly(f, [a, b2, c, d], SYN, SYN, 0.8)
        f.path(f"M{P3[0] + 1:.1f},{cy} L{crest[0] - 1:.1f},{cy}", IAL, 9, rough=False)
        for sg in (-1, 1):
            f.path(T.curve([(bx1 - 2, cy + sg * 50), (bx1 + 22, cy + sg * 62), (bx1 + 50, cy + sg * 48)]), CAP, 1.8, dash="6 4", rough=False)
        f.bi((bx0 + bx1) / 2, cy - 84, "Body of T6", "第 6 胸椎椎体", 13, GREY, "middle", "700")
        f.bi((bx0 + bx1) / 2, cy - 54, "(vertebra above)", "（上位椎骨）", 12, GREY, "middle", "400")
        f.bi((bx0 + bx1) / 2, cy + 62, "Body of T7", "第 7 胸椎椎体", 13, GREY, "middle", "700")
        f.bi((bx0 + bx1) / 2, cy + 92, "(own vertebra)", "（同序数椎骨）", 12, GREY, "middle", "400")
        lab(bx1 + 40, cy - 112, "Synovial cavity (one of two)", "关节腔（两个之一）", "#2f7fa3", to=(bx1 - 8, cy - 32), size=13,
            key=("Synovial cavity", "关节腔"))
        lab(bx1 + 96, cy - 66, "Capsule", "关节囊", CAP, to=(bx1 + 22, cy - 62), size=13)
        lab(bx1 + 40, cy + 112, "Intra-articular ligament (crest to disc)", "肋头关节内韧带（肋头嵴至椎间盘）", IAL, to=(bx1 - 22, cy + 3), size=13)
        lab(bx0, cy + 182, "Intervertebral disc", "椎间盘", DISC_E, to=(bx0 + 14, cy + 5), size=13)
    else:
        T.poly(f, [(bx0, cy - 140), (bx1, cy - 140), (bx1, cy - 34), (bx1 - 22, cy - 18), (bx1 - 26, cy),
                   (bx1 - 22, cy + 18), (bx1, cy + 34), (bx1, cy + 140), (bx0, cy + 140)], BONE_E, BONE, 1.5)
        head = [(bx1 - 18, cy), (bx1 - 14, cy - 16), (bx1 + 4, cy - 32), (bx1 + 60, cy - 50), (hx, cy - 36), (hx, cy + 36),
                (bx1 + 60, cy + 50), (bx1 + 4, cy + 32), (bx1 - 14, cy + 16)]
        T.poly(f, head, BONE_E, T.SHADE, 1.5)
        f.path(T.curve([(bx1 + 2, cy - 36), (bx1 - 20, cy - 20), (bx1 - 25, cy), (bx1 - 20, cy + 20), (bx1 + 2, cy + 36)]), SYN, 4, rough=False)
        for sg in (-1, 1):
            f.path(T.curve([(bx1 - 2, cy + sg * 38), (bx1 + 22, cy + sg * 56), (bx1 + 50, cy + sg * 47)]), CAP, 1.8, dash="6 4", rough=False)
        f.text((bx0 + bx1) / 2, cy - 22, "Body of the rib's", 13, GREY, "middle", "700")
        f.text((bx0 + bx1) / 2, cy - 4, "own vertebra", 13, GREY, "middle", "700")
        f.text((bx0 + bx1) / 2, cy + 16, "同序数椎骨的椎体", 12, ZH, "middle", "400", "zh-CN")
        lab(bx1 + 40, cy - 112, "One synovial cavity", "一个关节腔", "#2f7fa3", to=(bx1 - 18, cy - 22), size=13,
            key=("Synovial cavity", "关节腔"))
        lab(bx1 + 96, cy - 66, "Capsule", "关节囊", CAP, to=(bx1 + 22, cy - 56), size=13)


# ------------------------------------------------------------------ 04 numbered pudendal nerve (Wednesday's figure 05)
TRAP = "#b3261e"
LIG, LIG_F = "#4f666d", "#cfdde0"
SSP, SSP_F = "#5b4a7a", "#d9d0e6"
PIR, PIR_F = "#7a6f60", "#e7dfd2"
NV = T.NERVE


def trap(f, x, y, letter, side=1, dy=-17):
    """Red ring at a place where the nerve can be compressed, with a letter badge (Wednesday's numbers 1-4 replaced)."""
    f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="none" stroke="{TRAP}" stroke-width="3"/>')
    bx = x + 19 * side
    f.circle(bx, y + dy, 11, TRAP, "#fff", 2)
    f.text(bx, y + dy + 4.5, letter, 13, "#fff", "middle", "700")


def f04():
    f = Fig("04", 1000, 1270, "Self-test: the pudendal nerve from the right side", "自测：从右侧看阴部神经")
    K = 4300
    FX, FY = 600, 452
    k = K / 5200

    def Q(xt, yt):
        return (FX + (xt - 520) * k, FY + (yt - 440) * k)

    s = T.Stage(f, "lat", -0.02, -0.88, FX, FY, K)
    T.clip_begin(f, 150, 150, 820, 760)
    s.bones(("sacrum", "coccyx"))
    s.bones(("hip-bone",))
    for p in ((372, 196), (330, 268), (300, 336)):
        T.nerve(f, [Q(*p), Q(p[0] - 6, (p[1] + 440) / 2 + 18), Q(334, 446)], 2.6, dash="7 5", smooth=True)
    st = [(176, 236), (232, 330), (272, 470), (308, 590), (334, 660), (362, 730), (374, 792), (338, 786),
          (262, 690), (204, 580), (168, 440), (160, 300)]
    f.path(T.blob([Q(*p) for p in st], 0.25), LIG, 1.4, LIG_F, op=0.72, rough=False)
    f.path(T.smooth_band([Q(276, 300), Q(286, 410)], [Q(446, 300), Q(420, 372)], 6), PIR, 1.4, PIR_F, op=0.92)
    f.path(T.smooth_band([Q(234, 470), Q(238, 572)], [Q(358, 506), Q(366, 528)], 6), SSP, 1.4, SSP_F, op=0.92)
    T.nerve(f, [Q(334, 446), Q(332, 486), Q(340, 522), Q(344, 562), Q(342, 602), Q(348, 638)], 5, smooth=True)
    T.nerve(f, [Q(348, 638), Q(380, 690), Q(440, 740), Q(520, 772), Q(590, 786)], 5, dash="9 6", smooth=True)
    T.nerve(f, [Q(356, 652), Q(318, 704), Q(290, 756), Q(270, 800)], 3, dash="7 5", smooth=True)
    T.nerve(f, [Q(590, 786), Q(640, 816), Q(690, 850)], 3, dash="7 5", smooth=True)
    T.nerve(f, [Q(590, 786), Q(680, 756), Q(770, 714), Q(850, 684)], 3, dash="7 5", smooth=True)
    f.end()
    # Wednesday's four rings (1 sciatic notch, 2 at the ischial spine, 3 pudendal canal, 4 end branches), lettered in a new order
    # (C's badge sits below the ring, not above it as on Wednesday, so that it stays clear of the point numbered 3)
    for letter, (p, side, dy) in (("C", ((334, 448), 1, 16)), ("D", ((336, 530), -1, -17)), ("A", ((450, 750), 1, -17)), ("B", ((760, 718), 1, -17))):
        trap(f, *Q(*p), letter, side, dy)
    # Wednesday's labels: the orientation labels stay, the others become numbers at the start of the label
    L = 44
    lab = lambda x, y, en, zh, col, to: T.label(f, x, y, en, zh, col, "start", 15, to=to)
    lab(28, 140, "Sacrum", "骶骨", INK, Q(250, 360))
    numto(f, L, 300, "4", Q(222, 440))                 # sacrotuberous ligament
    numto(f, L, 446, "8", Q(258, 516))                 # sacrospinous ligament
    numto(f, L, 536, "9", Q(320, 583))                 # lesser sciatic foramen
    lab(28, 626, "Coccyx", "尾骨", INK, Q(232, 640))
    numto(f, L, 716, "2", Q(270, 784))                 # inferior rectal nerve
    numto(f, 576, 150, "10", Q(331, 272))              # S2–S4 anterior rami
    numto(f, 576, 214, "6", Q(420, 336))               # piriformis (cut)
    numto(f, 636, 390, "3", Q(376, 432))               # greater sciatic foramen
    numto(f, 636, 470, "1", Q(370, 546))               # ischial spine
    lab(700, 556, "Obturator foramen", "闭孔", GREY, Q(612, 668))
    numto(f, 496, 905, "12", Q(432, 852))              # ischial tuberosity
    numto(f, 666, 846, "11", Q(676, 842))              # perineal nerve
    numto(f, 666, 906, "7", Q(830, 692))               # dorsal nerve of the clitoris or penis
    numto(f, 300, 905, "5", Q(404, 722))               # pudendal canal (inner side of the bone); tag moved so its leader clears 2
    y0 = 990
    f.raw(f'<path d="M40,{y0} L96,{y0}" stroke="{NV}" stroke-width="5" stroke-linecap="round"/>')
    f.bi(110, y0 + 5, "Nerve on the outer (lateral) side", "神经在外侧（看得见的一面）", 14, INK, "start", "600")
    f.raw(f'<path d="M520,{y0} L576,{y0}" stroke="{NV}" stroke-width="5" stroke-linecap="round" stroke-dasharray="9 6"/>')
    f.bi(590, y0 + 5, "Nerve on the inner side of the hip bone", "神经在髋骨内侧面", 14, INK, "start", "600")
    T.note(f, 40, 1066, ["Side view of the right hip bone, front to the right; the nerve paths are schematic.",
                         "Each number replaces one of Wednesday's labels.",
                         "Red rings A–D are Wednesday's four places where the nerve can be compressed, in a new order."],
           ["右侧髋骨侧面观，前方在右；神经走行为示意。", "每个编号代替周三图上的一个名称。",
            "红圈 A–D 是周三图中神经可能受压的四个位置，顺序已打乱。"])
    refoot(f.save("阴部神经侧面观-编号自测"),
           "Same drawing as Wednesday's figure 05; the answers are in the quiz.", "与周三图 05 为同一张图；答案见小测题。")


def build(out_dir):
    set_out(out_dir)
    f01()
    f02()
    f03()
    f04()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
