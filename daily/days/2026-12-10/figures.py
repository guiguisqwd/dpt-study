#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 9 Thursday 2026-12-10: reading a randomised trial on postpartum diastasis recti abdominis (N-5) and the
costovertebral and costotransverse joints (O-3), thorax-abdomen chapter. Run via pipeline (figures step) or:
python3 figures.py <out_dir>.

Figure 01 (the trial's prevalence results) is a new chart drawn from the paper record. Figure 02 is new: the ligaments of
the two posterior joints of the right seventh rib, drawn on the chapter's base art (library/thorax-abdomen/figures/tools,
read only); panel C is a schematic section. Figure 03 is figure 02 with letters in place of the names, for the self-test."""
import pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
sys.path.insert(0, str(REPO / "library" / "thorax-abdomen" / "figures" / "tools"))
import trunkfig as T  # noqa: E402

RAD, RAD_F = "#2f6f8f", "#cfe3ee"      # radiate ligament of the head of the rib
IAL, IAL_F = "#8c2f39", "#f1d6d9"      # intra-articular ligament
CTL, CTL_F = "#4f7a3a", "#d8e8cf"      # costotransverse ligament
LCT, LCT_F = "#b8730f", "#f6e3c4"      # lateral costotransverse ligament
SCT, SCT_F = "#5b4a7a", "#e0d8ec"      # superior costotransverse ligament
CAP = "#6f6a60"                        # joint capsule
JNT = "#8c2f39"                        # joint markers (as in the chapter's figure 02)
DISC, DISC_E = T.CART, T.CART_E        # intervertebral disc
SYN = "#9fd0e6"                        # synovial cavity


def refoot(p, en, zh):
    """Replace the engine's default footer with the figure's own."""
    svg = p.read_text(encoding="utf-8")
    svg = svg.replace("Schematic; pathway and layers are simplified.", en).replace("解剖示意；走行与层次经过简化。", zh)
    p.write_text(svg, encoding="utf-8")
    return p


def clip_poly(f, pts):
    cid = f.id("cp" + str(len(f.p)))
    f.raw(f'<clipPath id="{cid}"><path d="M' + " L".join("%.1f,%.1f" % p for p in pts) + f'Z"/></clipPath><g clip-path="url(#{cid})">')


def along(pts, t):
    seg = len(pts) - 1
    k = min(int(t * seg), seg - 1)
    u = t * seg - k
    return (pts[k][0] + (pts[k + 1][0] - pts[k][0]) * u, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * u)


def lig(f, a_pts, b_pts, col, fill, n=5, op=0.92):
    """A ligament band between attachment edge a and attachment edge b (figure points), with its fibres."""
    poly = list(a_pts) + list(b_pts)[::-1]
    f.path(T.blob(poly, 0.12), col, 1.4, fill, op=op, rough=False)
    for i in range(n):
        t = (i + 0.5) / n
        a, b = along(a_pts, t), along(b_pts, t)
        f.path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}", col, 1.1, op=0.8, rough=False)


def joint_ring(f, x, y, r=13):
    f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{JNT}" fill-opacity=".14" stroke="{JNT}" stroke-width="2" stroke-dasharray="5 4"/>')


def label2(f, x, y, en1, en2, zh, col, to):
    """A name label whose English runs over two lines, with its leader from the end of the first line."""
    T.TEXTS.setdefault(f.n, []).append((en1 + " " + en2, zh))
    f.text(x, y, en1, 15, col, "start", "600")
    f.bi(x, y + 19, en2, zh, 15, col, "start", "600")
    f.leader(x + T.text_width(en1, "", 15) + 6, y - 5, to[0], to[1], col)
    f.circle(to[0], to[1], 3.2, col, "#fff", 1)


class Labeller:
    """Draws a name label (EN over ZH) or, for the self-test copy, a lettered badge; records the letter key."""
    def __init__(s, f, lettered):
        s.f, s.lettered, s.key, s.n = f, lettered, [], 0

    def __call__(s, x, y, en, zh, col=INK, to=None, anchor="start", size=15, letter=True, key=None):
        if not s.lettered or not letter:
            T.label(s.f, x, y, en, zh, col, anchor, size, to=to)
            return
        key = key or (en, zh)
        old = [k for k in s.key if (k[1], k[2]) == key]
        if old:                       # the same structure shown again keeps its letter
            L = old[0][0]
        else:
            L = "ABCDEFGHIJKLMNOP"[s.n]
            s.n += 1
            s.key.append((L,) + key)
        bx = x + (14 if anchor == "start" else -14)
        if to:
            s.f.leader(bx, y - 5, to[0], to[1], col)
            s.f.circle(to[0], to[1], 3.2, col, "#fff", 1)
        s.f.circle(bx, y - 5, 14, col, "#fff", 2)
        s.f.text(bx, y, L, 15, "#fff", "middle", "700")


# ------------------------------------------------------------------ 01 the trial's results (new chart from the paper record)
EXE, EXE_F = "#2f6f8f", "#cfe3ee"     # exercise group
CON, CON_F = "#6f6a60", "#e4ded3"     # control group
ROWS = [("6 weeks (baseline)", "产后 6 周（基线）", 48, 87, 55.2, 48, 88, 54.5, 1.01, 0.77, 1.32),
        ("6 months (end of training)", "产后 6 个月（训练结束）", 38, 87, 43.7, 39, 88, 44.3, 0.99, 0.71, 1.38),
        ("12 months (follow-up)", "产后 12 个月（随访）", 36, 87, 41.4, 35, 88, 39.8, 1.04, 0.73, 1.49)]


def results():
    import math
    f = Fig("01", 1000, 1310, "Gluppe 2018: women with DRA in each group, and the relative risks",
            "Gluppe 2018：两组中有腹直肌分离的女性比例与相对危险度")
    # ---- A: bars
    T.title(f, 500, 126, "A. Women with DRA (intention to treat, Table 3)", "A. 有腹直肌分离的女性比例（意向治疗分析，表 3）", 17)
    X0, BASE, H = 120, 520, 5.0          # y of 0%, px per percentage point
    for pct in (0, 20, 40, 60):
        y = BASE - pct * H
        f.path(f"M{X0 - 10},{y:.1f} L960,{y:.1f}", "#d8d2c6" if pct else INK, 1 if pct else 1.6, rough=False)
        f.text(X0 - 18, y + 5, f"{pct}%", 14, GREY, "end", "600")
    for k, (en, zh, ne, Ne, pe, nc, Nc, pc, *_r) in enumerate(ROWS):
        cx = 260 + k * 280
        for dx, pct, n, N, col, fill in ((-48, pe, ne, Ne, EXE, EXE_F), (48, pc, nc, Nc, CON, CON_F)):
            h = pct * H
            f.raw(f'<rect x="{cx + dx - 40}" y="{BASE - h:.1f}" width="80" height="{h:.1f}" rx="3" fill="{fill}" stroke="{col}" stroke-width="1.6"/>')
            f.text(cx + dx, BASE - h - 30, f"{pct}%", 17, col, "middle", "700")
            f.text(cx + dx, BASE - h - 10, f"{n} of {N}", 13, col, "middle", "600")
        f.bi(cx, BASE + 30, en, zh, 15, INK, "middle", "700")
    # key
    for k, (col, fill, en, zh) in enumerate(((EXE, EXE_F, "Exercise group (n = 87)", "训练组（87 人）"), (CON, CON_F, "Control group (n = 88)", "对照组（88 人）"))):
        x = 150 + k * 380
        f.raw(f'<rect x="{x}" y="{BASE + 76}" width="26" height="18" rx="3" fill="{fill}" stroke="{col}" stroke-width="1.6"/>')
        f.bi(x + 36, BASE + 90, en, zh, 14, INK, "start", "600")
    # ---- B: relative risks on a log scale
    T.title(f, 500, 700, "B. Relative risk with 95% confidence interval (log scale)", "B. 相对危险度及 95% 置信区间（对数刻度）", 17)
    LX0, LX1, top = 330, 940, 760
    lo, hi = math.log(0.4), math.log(2.5)

    def lx(v):
        return LX0 + (math.log(v) - lo) / (hi - lo) * (LX1 - LX0)
    bottom = top + 3 * 70 + 10
    for v in (0.5, 1, 2):
        f.path(f"M{lx(v):.1f},{top - 10} L{lx(v):.1f},{bottom}", INK if v == 1 else "#c9c1b2", 1.8 if v == 1 else 1.2,
               dash=None if v == 1 else "5 5", rough=False)
        f.text(lx(v), bottom + 22, f"{v:g}", 14, INK, "middle", "700")
    for v in (0.7, 1.4):
        f.path(f"M{lx(v):.1f},{bottom - 6} L{lx(v):.1f},{bottom}", INK, 1.2, rough=False)
        f.text(lx(v), bottom + 22, f"{v:g}", 13, GREY, "middle", "600")
    for k, (en, zh, *_m, rr, a, b) in enumerate(ROWS):
        y = top + 30 + k * 70
        f.bi(40, y, en, zh, 14, INK, "start", "700")
        f.path(f"M{lx(a):.1f},{y - 4} L{lx(b):.1f},{y - 4}", EXE, 3, rough=False)
        for v in (a, b):
            f.path(f"M{lx(v):.1f},{y - 12} L{lx(v):.1f},{y + 4}", EXE, 2, rough=False)
        f.raw(f'<rect x="{lx(rr) - 7:.1f}" y="{y - 11}" width="14" height="14" fill="{EXE}"/>')
        f.text(lx(b) + 12, y + 1, f"{rr:.2f} ({a:.2f}–{b:.2f})", 14, INK, "start", "700")
    f.text(lx(0.5), bottom + 44, "half as many", 13, GREY, "middle", "600")
    f.text(lx(0.5), bottom + 60, "人数减半", 12, ZH, "middle", "400", "zh-CN")
    f.text(lx(2), bottom + 44, "twice as many", 13, GREY, "middle", "600")
    f.text(lx(2), bottom + 60, "人数加倍", 12, ZH, "middle", "400", "zh-CN")
    f.text(lx(1), bottom + 44, "no difference", 13, INK, "middle", "700")
    f.text(lx(1), bottom + 60, "没有差别", 12, ZH, "middle", "400", "zh-CN")
    T.note(f, 40, bottom + 104,
           ["Left of 1: fewer women with DRA in the exercise group; right of 1: more.",
            "The paper does not name the reference group; exercise ÷ control gives all three values (our arithmetic).",
            "It prints the ranges in brackets without naming them; the usual 95% method reproduces them (our arithmetic).",
            "Every interval crosses 1 and stays to the right of 0.5."],
           ["1 的左边表示训练组有腹直肌分离的人更少，右边表示更多。",
            "文中没有写明以哪组为参照；用训练组除以对照组，三个数值都能算出来（我们的计算）。",
            "文中只把这些范围印在方括号里，没有说明是什么；按常用方法算 95% 置信区间正好得到它们（我们的计算）。",
            "每个区间都跨过 1，并且都在 0.5 的右边。"], INK, 14)
    return refoot(f.save("Gluppe-2018-两组腹直肌分离比例与相对危险度"),
                  "Numbers from the PMC full text (Table 3 and the Results); bars are drawn to scale.",
                  "数字取自 PMC 全文（表 3 和结果部分）；柱高按比例绘制。")


# ------------------------------------------------------------------ 02 / 03 ligaments of the two posterior joints
def ligaments(lettered=False):
    if lettered:
        f = Fig("03", 1000, 2130, "Self-test: the drawing of figure 02 with letters in place of the names",
                "自测：图 02 的同一张图，名称换成字母")
    else:
        f = Fig("02", 1000, 2130, "The two joints behind a rib and their ligaments: right seventh rib",
                "肋后方的两个关节及其韧带：右侧第 7 肋")
    lab = Labeller(f, lettered)

    # ---------------- A: from above (model base art, superior view; front at the top, the body's right on the right).
    # The left half of the vertebra is cut away at the midline to leave room for the labels.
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
    # costotransverse ligament: fills the narrow gap between the back of the neck and the front of the transverse process
    up = [A(-0.0170, -0.0690), A(-0.0185, -0.0710), A(-0.0223, -0.0731), A(-0.0248, -0.0753), A(-0.0285, -0.0771)]
    lo = [A(-0.0170, -0.0700), A(-0.0178, -0.0725), A(-0.0210, -0.0753), A(-0.0238, -0.0764), A(-0.0285, -0.0773)]
    lig(f, up, lo, CTL, CTL_F, 7)
    # lateral costotransverse ligament: tip of the transverse process to the lateral, non-articular part of the tubercle
    lig(f, [A(-0.0383, -0.0840), A(-0.0382, -0.0856)], [A(-0.0471, -0.0872), A(-0.0488, -0.0884)], LCT, LCT_F, 4)
    # radiate ligament: from the front of the head onto the side of the body (seen edge-on from above)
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

    # ---------------- B: from the right side (model base art, lateral view; front to the right)
    T.title(f, 500, 872, "B. From the right side: T6 and T7; the rib is cut beyond the tubercle",
            "B. 右侧面观：第 6、7 胸椎；肋在肋结节外侧切断", 17)
    DX, DY = -120, 680
    b = T.Stage(f, "lat", -0.07, -1.305, 560 + DX, 500 + DY, 8000)

    def B(x, y):          # point given in the frame of the first layout test (t4.py), shifted into place
        return (x + DX, y + DY)
    # intervertebral discs T6/T7 and T7/T8 (the model has none; drawn in the gaps between the bodies)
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
    # radiate ligament: three bands from the front of the head (to T6 above, the disc, T7 below)
    lig(f, [B(642, 445), B(653, 468)], [B(716, 398), B(733, 428)], RAD, RAD_F, 4)
    lig(f, [B(654, 469), B(654, 491)], [B(735, 462), B(735, 496)], RAD, RAD_F, 4)
    lig(f, [B(653, 492), B(642, 518)], [B(733, 532), B(716, 562)], RAD, RAD_F, 4)
    # superior costotransverse ligament: upper border of the neck to the underside of the transverse process above (T6)
    lig(f, [B(458, 512), B(494, 470)], [B(398, 346), B(432, 340)], SCT, SCT_F, 5)
    lab(28, 960, "Transverse process of T6", "第 6 胸椎横突", INK, to=B(410, 318))
    if lettered:
        lab(28, 1100, "Superior costotransverse ligament", "肋横突上韧带", SCT, to=B(452, 420))
    else:                 # two English lines, so the label stays clear of the bone outline
        label2(f, 28, 1068, "Superior costotransverse", "ligament", "肋横突上韧带", SCT, to=B(452, 420))
    lab(28, 1432, "Tubercle (rib cut here)", "肋结节（肋在此切断）", INK, to=B(425, 625), key=("Tubercle of the rib", "肋结节"))
    lab(28, 1346, "Spinous process of T6", "第 6 胸椎棘突", GREY, to=B(322, 610), letter=False)
    lab(780, 1030, "Body of T6", "第 6 胸椎椎体", GREY, to=B(800, 380), letter=False)
    lab(780, 1110, "Radiate ligament", "肋头辐状韧带", RAD, to=B(728, 480))
    lab(780, 1204, "Intervertebral disc", "椎间盘", DISC_E, to=B(805, 476))
    lab(780, 1292, "Body of T7", "第 7 胸椎椎体", GREY, to=B(800, 600), letter=False)

    if not lettered:
        T.note(f, 40, 1478, ["In this view the tubercle hides the transverse process of T7, which lies medial to it."],
               ["这个视角下第 7 胸椎横突被肋结节挡住，横突在肋结节内侧。"], INK, 14)

    # ---------------- C: section through the joint of the head, seen from behind (schematic)
    T.title(f, 500, 1530, "C. Section through the joint of the head, seen from behind (schematic)",
            "C. 经肋头关节的切面，从后方看（示意）", 17)
    f.bi(250, 1596, "Ribs 2–9 (here rib 7)", "第 2–9 肋（此处为第 7 肋）", 15, INK, "middle", "700")
    f.bi(750, 1596, "Ribs 1, 10, 11 and 12", "第 1、10、11、12 肋", 15, INK, "middle", "700")
    _section(f, lab, 250, 1760, two=True)
    _section(f, lab, 750, 1760, two=False)
    if not lettered:
        T.note(f, 40, 1985, ["Two facets meet two bodies;", "the ligament splits the cavity in two."],
               ["两个关节面对两个椎体；", "关节内韧带把关节腔分成两半。"], INK, 14)
        T.note(f, 540, 1985, ["One facet meets one body (sources differ on rib 10);", "one cavity, no intra-articular ligament."],
               ["一个关节面对一个椎体（第 10 肋各来源说法不一）；", "一个关节腔，没有关节内韧带。"], INK, 14)
    if lettered:
        T.note(f, 40, 1985, ["Each letter marks the same place as the name in figure 02.",
                             "A repeated letter has the same name each time; in panel C, the two Ks and the two Ls are in two different joints."],
               ["每个字母标的位置和图 02 中的名称相同。", "重复出现的字母名称都相同；C 图中的两个 K、两个 L 分属两个不同的关节。"], INK, 14)
        refoot(f.save("肋头关节与肋横突关节的韧带-看图标注"),
               "Same drawing as figure 02; the answers are in the labelling question of the quiz.",
               "与图 02 为同一张图；答案见自测题里的看图标注题。")
        return lab.key
    return refoot(f.save("肋头关节与肋横突关节的韧带"),
                  "Schematic on the 3D model's bones; ligaments, discs and the section in C are drawn in by hand.",
                  "以 3D 模型的骨为底图的示意；韧带、椎间盘和 C 图的切面为手绘补画。")


def _section(f, lab, cx, cy, two=True):
    """Schematic coronal section of the joint of the head of a rib, seen from behind: vertebral body or bodies on the
    left (medial), the rib coming in from the right (lateral)."""
    bx0, bx1 = cx - 200, cx - 40
    hx = bx1 + 200
    if two:
        P1, P2, P3, P4, P5 = (bx1, cy - 46), (bx1 - 40, cy - 12), (bx1 - 38, cy), (bx1 - 40, cy + 12), (bx1, cy + 46)
        T.poly(f, [(bx0, cy - 140), (bx1, cy - 140), P1, P2, (bx0, cy - 12)], BONE_E, BONE, 1.5)
        T.poly(f, [(bx0, cy + 12), P4, P5, (bx1, cy + 140), (bx0, cy + 140)], BONE_E, BONE, 1.5)
        T.poly(f, [(bx0, cy - 12), P2, P3, P4, (bx0, cy + 12)], DISC_E, DISC, 1.2)
        # rib head: a wedge whose two facets lie against the two bevelled corners; its crest points at the disc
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


def build(out_dir):
    set_out(out_dir)
    results()
    ligaments(False)
    ligaments(True)


if __name__ == "__main__":
    build(sys.argv[1])
