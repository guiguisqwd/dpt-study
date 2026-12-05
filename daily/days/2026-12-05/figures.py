#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 8 Saturday 2026-12-05: the weekly quiz (new and old mixed) and spaced review, lumbar chapter.
Run via pipeline (figures step) or: python3 figures.py <out_dir>.

All three figures are numbered self-test versions of figures the week already showed, drawn on the chapter's base art
(library/lumbar/figures/tools, read only: the same outlines, stages and landmark points); no new anatomy is added.
01 redraws Monday's figure 01 (days/2026-11-30/figures.py) without its codes, labels and side panel;
02 redraws Tuesday's lettered figure 03 (days/2026-12-01/figures.py) with the letters replaced by numbers in a new order;
03 redraws the chapter's figure 15 (figs_clinical.py, root_map) in one colour, numbered, without labels or the key-muscle table."""
import math, pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
sys.path.insert(0, str(REPO / "library" / "lumbar" / "figures" / "tools"))
import lumbarfig as L  # noqa: E402

NUM = "#1f5f8b"      # number tags
GV_C, BL_C, EX_C = "#7a3e9d", "#1f5f8b", "#a3271a"
DOT = "#c0392b"
CUN = 0.021          # schematic B-cun, as in Monday's figure 01 and the chapter's figure 16


def numto(f, x, y, txt, to, col=NUM, mark=True, gap=16):
    """Number tag at (x, y) with a leader to the figure point `to` (a small ring marks the point unless mark=False)."""
    dx, dy = to[0] - x, to[1] - y
    d = max(math.hypot(dx, dy), 1.0)
    end = (to[0] - dx / d * (0 if mark else 11), to[1] - dy / d * (0 if mark else 11))
    f.leader(x + dx / d * gap, y + dy / d * gap, end[0], end[1], col)
    if mark:
        f.circle(to[0], to[1], 3.4, col, "#fff", 1.2)
    L.tag(f, x, y, txt, col, 15)


def footnote(f, y, en, zh):
    f.bi(40, y, en, zh, 13, GREY, "start", "400")


# ------------------------------------------------------------------ 01 the four points, numbered (Monday's figure 01)
def f01():
    f = Fig("01", 1400, 1240, "Self-test: four acupoints and the deep structures of the lower back (posterior view)",
            "自测：下背部的四个穴位与深部结构（后面观）")
    st = L.Stage(f, "post", 0.0, -1.04, 650, 640, 3300)

    def below(lvl):  # just under the lowest midline point of the spinous process (posterior view), as on Monday
        rings = L.OUTLINES["post-3"][L.VERT[lvl]]
        return min(-p[1] for r in rings for p in r if abs(p[0]) < 0.004) - 0.001
    L.clip_begin(f, 250, 150, 800, 900)
    st.bones(("hip-bone", "hip-bone-left", "rib11", "rib11-left", "rib12", "rib12-left"), op=0.55)
    st.spine(("t12", "l1", "l2", "l3", "l4", "l5"), op=0.75)
    for side in ("quadratus-lumborum", "quadratus-lumborum-left"):          # deep: quadratus lumborum (outline from the 3D model)
        st.muscle(side, op=0.35, dash="6 4")
    for sg in (1, -1):                                                        # kidneys, about T12–L3, deep to quadratus lumborum
        kid = [st.P([sg * (0.055 + 0.022 * math.cos(t)), 1.075 + 0.05 * math.sin(t), 0.0]) for t in [k * math.pi / 8 for k in range(16)]]
        f.path(L.blob(kid), "#8c5a4a", 1.6, "none", dash="6 5", rough=False, op=0.8)
    top, bot = 1.16, 0.95
    for xc, col, w, dash in ((0, GV_C, 2.4, None), (1.5, BL_C, 2.0, None), (3.0, BL_C, 2.0, "8 5"), (3.5, EX_C, 1.6, "3 5")):
        for sg in ((1, -1) if xc else (1,)):
            a, b = st.P([sg * xc * CUN, top, -0.08]), st.P([sg * xc * CUN, bot, -0.08])
            f.path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}", col, w, dash=dash, rough=False, op=0.85)
    crest_y = L.LM["iliac-crest-top"][1]                                      # the iliac crest line (≈ L4); Monday's L1 line is left out
    ca, cb = st.P([0.11, crest_y, -0.06]), st.P([-0.11, crest_y, -0.06])
    f.path(f"M{ca[0]:.1f},{ca[1]:.1f} L{cb[0]:.1f},{cb[1]:.1f}", "#8c2f39", 1.4, dash="9 6", rough=False, op=0.8)
    f.end()
    # the points, drawn on both sides as on Monday; numbered on one side only
    pts = {"GV5": (0, below("l1")), "BL22": (1.5, below("l1")), "BL51": (3.0, below("l1")), "EX-B7": (3.5, below("l4"))}
    xy = {}
    for code, (c, y) in pts.items():
        for sg in ((-1, 1) if c else (1,)):
            p = st.P([sg * c * CUN, y, -0.08]); f.circle(p[0], p[1], 8, DOT, "#fff", 2.2)
            xy[(code, sg)] = p
    p = xy[("BL51", 1)];  numto(f, p[0] - 70, p[1] - 95, "1", p, mark=False)     # viewer's left
    p = xy[("GV5", 1)];   numto(f, p[0], p[1] - 92, "2", p, mark=False)
    p = xy[("EX-B7", -1)]; numto(f, p[0] + 150, p[1] + 70, "3", p, mark=False)   # viewer's right
    p = xy[("BL22", -1)]; numto(f, p[0] + 60, p[1] - 95, "4", p, mark=False)
    numto(f, 170, 330, "5", st.P([0.055, 1.125, 0.0]))                  # kidney: its upper pole, viewer's left
    q = st.P([0.056, 1.019, 0.0]); numto(f, 170, q[1], "6", q)          # quadratus lumborum, viewer's left, below the kidney
    numto(f, 1150, cb[1] - 40, "7", cb)                                                   # the dashed line, right end
    L.label(f, 40, 525, "12th rib", "第 12 肋", INK, "start", 14, to=st.P(L.mirror(L.LM["rib12-low"])))
    # line key without codes, and the usual caveat
    ky = 1140
    for i, (en, zh, col, dash) in enumerate([("Posterior midline", "后正中线", GV_C, None), ("1.5 cun lateral", "旁开 1.5 寸", BL_C, None),
                                              ("3 cun lateral", "旁开 3 寸", BL_C, "8 5"), ("3.5 cun lateral", "旁开 3.5 寸", EX_C, "3 5")]):
        x = 40 + i * 330
        f.path(f"M{x},{ky - 5} L{x + 50},{ky - 5}", col, 2.4, dash=dash, rough=False)
        f.bi(x + 60, ky, en, zh, 13, col, "start", "600")
    footnote(f, 1080, "Schematic cun (3 cun = posterior midline to the medial border of the scapula); a learning reference, not a needling depth, direction or path.",
             "图中的寸为示意（3 寸 = 后正中线到肩胛骨内侧缘）；只作学习参照，不表示进针深度、方向或路径。")
    f.save("下背部四穴-编号自测")


# ------------------------------------------------------------------ 02 numbered typical lumbar vertebra (Tuesday's figure 03)
# number, tag position, structure; the tag positions and target points are Tuesday's (letter in the comment), except 11
def f02():
    f = Fig("02", 1700, 1080, "Self-test: a typical lumbar vertebra (L4) from above and the L4–L5 segment from the right",
            "自测：典型腰椎（第 4 腰椎）上面观与 L4–L5 右侧观")
    s = L.Stage(f, "sup", 0.0, 0.025, 470, 560, 6400)
    s.shape("skeleton-vertebra-l4", L.BONE_E, L.SHADE, 2.0)
    s.shape("skeleton-vertebra-l4", L.BONE_E, L.BONE, 1.6, layer="sup-1")
    s.shape("skeleton-vertebra-l4", L.BONE_E, "#fffaf0", 1.6, layer="sup-2")
    f.bi(470, 150, "L4 seen from above (anterior up)", "第 4 腰椎上面观（前方在上）", 18, INK, "middle", "700")
    sp = lambda x, z: s.P([x, 1.02, z])
    for txt, (x, y), to in (("3", (820, 250), sp(0.0, -0.002)),      # A vertebral body
                            ("12", (240, 206), sp(0.016, -0.019)),   # B pedicle
                            ("7", (820, 420), sp(0.0, -0.030)),      # C vertebral canal
                            ("8", (200, 330), sp(0.021, -0.036)),    # D superior articular process
                            ("5", (90, 611), sp(0.040, -0.033)),     # E transverse process
                            ("10", (150, 470), sp(0.028, -0.032)),   # F accessory process
                            ("4", (90, 770), sp(0.024, -0.045)),     # G mammillary process
                            ("1", (820, 640), sp(-0.011, -0.045)),   # H lamina
                            ("9", (820, 880), sp(0.0, -0.062))):     # I spinous process
        numto(f, x, y, txt, to)

    l = L.Stage(f, "lat", -0.02, -1.0, 1320, 560, 5200)
    for lv in ("l4", "l5"):
        l.shape(L.VERT[lv], L.BONE_E, L.BONE, 1.8)
    l.shape(L.VERT["l5"], L.BONE_E, "#fffaf0", 1.6, layer="lat-2")
    f.bi(1320, 150, "L4–L5 from the right (anterior to the right)", "L4–L5 右侧观（前方在右）", 18, INK, "middle", "700")
    f.bi(1320, 210, "Upper bone L4, lower bone L5", "上方为第 4 腰椎，下方为第 5 腰椎", 13, GREY, "middle", "400")
    mid = lambda a, b: [(p + q) / 2 for p, q in zip(L.LM[a], L.LM[b])]
    pars = l.P([-0.0165, 1.015, -0.0365])
    ivf = mid("l4-pedicle", "l5-pedicle"); ivf[2] -= 0.003
    for txt, (x, y), to in (("6", (1040, 300), pars),                 # J pars interarticularis (L4)
                            ("11", (1040, 560), l.P([-0.021, 1.0035, -0.0452])),  # K inferior articular process of L4, moved up and back: l4-iap itself is hidden under L5
                            ("2", (1560, 330), l.P(ivf))):            # L intervertebral foramen L4–L5
        numto(f, x, y, txt, to)
    footnote(f, 990, "Each number points to the same place as the letter in Tuesday's figure 03, except 11, which is drawn a little higher and further back; the numbers are in a new order.",
             "除 11 号画得略高、略靠后以外，每个编号指的位置和周二图 03 的字母相同；编号顺序已打乱。")
    f.save("典型腰椎-编号自测")


# ------------------------------------------------------------------ 03 numbered root map (chapter figure 15)
def f03():
    f = Fig("03", 1300, 1300, "Self-test: key sensory points and reflexes on the right leg",
            "自测：右下肢的关键感觉点与反射")
    a = L.Stage(f, "ant", -0.075, -0.52, 400, 650, 980)
    p = L.Stage(f, "post", 0.075, -0.52, 900, 650, 980)
    f.bi(400, 150, "Right leg, front", "右下肢前面", 17, INK, "middle", "700")
    f.bi(900, 150, "Right leg, back", "右下肢后面", 17, INK, "middle", "700")
    for st in (a, p):
        L.clip_begin(f, st.fx - 240, 300, 480, 925)
        st.skin(key="leg-skin")
        for b in L.LEG:
            st.shape(b, L.BONE_E, L.BONE, 1.0, op=0.45, rough=False)
        f.end()

    def dot(st, xyz, r=11):
        x, y = st.P(xyz); f.circle(x, y, r, NUM, "#fff", 2.5); return (x, y)

    def hammer(x, y):
        f.raw(f'<g stroke="{NUM}" stroke-width="3" fill="none" stroke-linecap="round"><path d="M{x + 14:.1f},{y - 14:.1f} L{x + 40:.1f},{y - 40:.1f}"/>'
              f'<path d="M{x + 30:.1f},{y - 50:.1f} L{x + 50:.1f},{y - 30:.1f}" stroke-width="7"/></g>')
        f.circle(x, y, 6, NUM, "#fff", 2)
        return (x, y)
    # the chapter's points: L2, L3, L4, L5 on the front; S1 on the back
    l2, l3 = dot(a, [-0.062, 0.69, 0.06]), dot(a, [-0.035, 0.47, 0.03])
    l4, l5 = dot(a, [-0.043, 0.085, 0.0]), dot(a, [-0.10, 0.035, 0.08])
    s1 = dot(p, [-0.10, 0.035, -0.06])
    knee = hammer(*a.P([-0.075, 0.395, 0.06]))      # patellar
    ham = hammer(*p.P([-0.035, 0.5, -0.06]))        # medial hamstring
    ach = hammer(*p.P([-0.075, 0.1, -0.06]))        # Achilles
    numto(f, 90, 480, "2", l2, mark=False, gap=16)
    numto(f, 90, 640, "4", l3, mark=False)
    numto(f, 90, 830, "7", knee, mark=False)
    numto(f, 90, 1010, "1", l4, mark=False)
    numto(f, 90, 1170, "5", l5, mark=False)
    numto(f, 640, 560, "8", ham, mark=False)
    numto(f, 1210, ach[1], "6", ach, mark=False)
    numto(f, 1210, 1170, "3", s1, mark=False)
    footnote(f, 1230, "Dots 1–5: ISNCSCI key sensory points (the dermatome itself is a wider band). Hammers 6–8: tendon reflexes.",
             "圆点 1–5：ISNCSCI 关键感觉点（皮节本身是更宽的带状区域）。小锤 6–8：腱反射。")
    f.save("神经根感觉点与反射-编号自测")


def build(out_dir):
    set_out(out_dir)
    f01()
    f02()
    f03()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
