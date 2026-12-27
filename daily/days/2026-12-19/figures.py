#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 10 Saturday 2026-12-19: the weekly quiz (new and old mixed) and spaced review, tmj chapter.
Run via pipeline (figures step) or: python3 figures.py <out_dir>.

All four figures are numbered self-test versions of figures the week already showed. They are drawn with the week's own
figure code (days/2026-12-14 to 2026-12-17/figures.py, loaded here and only read) on the chapter's base art
(library/tmj/figures/tools, read only), so every outline, point and leader end is where the week's figure put it; only the
labels change and no new anatomy is added.
01 redraws Monday's figure 01 (the face) with numbers in place of the point codes and of eight structure names, without the
   1 cun bracket, the pupil-to-point guide lines and the meridian colours;
02 redraws Tuesday's lettered figure 03 (mandible) with the letters J-Z replaced by numbers in a new order;
03 redraws Wednesday's figure 04 (V3 in the infratemporal fossa) with its numbers in a new order, without its key and with
   the close-up's labels removed;
04 redraws Thursday's lettered figure 03 (joint and ligaments) with the letters A-U replaced by numbers in a new order; the
   articular tubercle, lettered twice on Thursday, has one number in both panels."""
import importlib.util, math, pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
sys.path.insert(0, str(REPO / "library" / "tmj" / "figures" / "tools"))
import tmjfig as T  # noqa: E402

NUM = "#1f5f8b"      # number tags
DOT = "#c0392b"      # Monday's four points (red, as on Monday)
REF = "#8a8174"      # the chapter's points that Monday showed for orientation (grey, as on Monday)


def load_day(date):
    """Load one of the week's figures.py modules under its own name (read only)."""
    p = DAILY / "days" / date / "figures.py"
    spec = importlib.util.spec_from_file_location("figs_" + date.replace("-", "_"), p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def renamed(num, en, zh, name):
    """A Fig class that ignores the number, title and file name the week's code passes and uses today's."""
    class F(Fig):
        def __init__(s, _num, w, h, _en, _zh, *a, **k):
            super().__init__(num, w, h, en, zh, *a, **k)

        def save(s, _name):
            return Fig.save(s, name)
    return F


def numto(f, x, y, n, to, col=NUM, r=13):
    """Number tag at (x, y) with a straight leader to the figure point `to` (a small ring marks the point)."""
    dx, dy = to[0] - x, to[1] - y
    d = max(math.hypot(dx, dy), 1.0)
    f.path(f"M{x + dx / d * (r + 2):.1f},{y + dy / d * (r + 2):.1f} L{to[0]:.1f},{to[1]:.1f}", col, 1.2, rough=False)
    f.circle(to[0], to[1], 3.2, col, "#fff", 1.1)
    T.tag(f, x, y, str(n), col, r)


# ------------------------------------------------------------------ 01 the face (Monday's figure 01), numbered
M14 = load_day("2026-12-14")


def f01():
    halo, halo_bi, dot, lead = M14.halo, M14.halo_bi, M14.dot, M14.lead
    f = Fig("01", 900, 2140, "Self-test: seven acupoints of the face", "自测：面部的七个穴位")
    # A. anterior view (Monday's panel A); points on both sides, numbered on the person's right only
    f.bi(450, 128, "A. Anterior view", "A. 前面观", 17, T.INK, "middle", "700")
    s = T.Stage(f, "ant", 0.0, -1.585, 450, 600, 4700)
    P = lambda x, y: s.P([x, y, 0])
    T.clip_begin(f, 40, 175, 820, 820)
    s.shape("skin", T.SKIN, T.SKIN_F, 1.5, rough=False)
    T.skull_ant(s, op=0.22)
    for side in ("r", "l"):
        s.shape("Frontalis muscle", T.COLOR["occipitofrontalis"], T.tint(T.COLOR["occipitofrontalis"], 0.72), 1.2, op=0.6, side=side, outer=True)
        s.shape("Levator labii superioris", "#a8506a", T.tint("#a8506a", 0.72), 1.1, op=0.6, side=side, outer=True)
        s.shape("Orbicularis oris muscle", T.COLOR["orbicularis-oris"], T.tint(T.COLOR["orbicularis-oris"], 0.8), 1.0, op=0.4, side=side, outer=True)
        s.shape("Eyebrow", "#6b5a44", "#a8916f", 1.2, op=0.9, side=side, outer=True, rough=False)
        s.shape("Cornea", "#5a6f95", "#e4e8f0", 1.2, side=side, outer=True, rough=False)
        s.shape("Major alar cartilage", "#8a7d6a", "#efe3cf", 1.3, side=side, outer=True, rough=False)
        for pl in s.curve3("Supra-orbital artery", side=side):
            T.cord(f, pl, M14.ART, 2.2)
    f.end()
    for sg in (1, -1):
        g = [P(sg * x, y) for x, y in M14.GROOVE]
        f.path(T.curve(g), "#7a5a44", 2.0, dash="7 5", rough=False)
        c = P(sg * M14.PUPIL_X, 1.5925)
        f.circle(c[0], c[1], 4.5, "#2b3a55", "#2b3a55", 1)          # pupil
    for sg in (1, -1):
        q = P(sg * M14.GB14[0], M14.GB14[1]); dot(f, *q)
        q = P(sg * M14.LI20[0], M14.LI20[1]); dot(f, *q)
    q = P(*M14.GB14); halo(f, q[0], q[1] - 16, "3", DOT, 17)
    q = P(*M14.LI20); halo(f, q[0] - 14, q[1] + 6, "1", DOT, 17, "end")
    # structures on the person's left half: numbers for three, names kept for the four landmarks used to find the points
    for (lx, ly), n, en, zh, to, col in (((738, 268), 10, None, None, P(0.046, 1.650), T.COLOR["occipitofrontalis"]),
                                         ((655, 400), 8, None, None, P(0.0228, 1.622), M14.ART),
                                         ((655, 470), None, "Eyebrow", "眉", P(0.044, 1.618), "#6b5a44"),
                                         ((655, 560), None, "Pupil", "瞳孔", P(-M14.PUPIL_X, 1.5925), "#2b3a55"),
                                         ((655, 645), 12, None, None, P(0.033, 1.566), "#a8506a"),
                                         ((655, 722), None, "Ala of the nose", "鼻翼", P(0.010, 1.5605), "#7a6a54"),
                                         ((655, 845), None, "Nasolabial groove (schematic)", "鼻唇沟（示意）", P(0.0262, 1.5365), "#7a5a44")):
        if n:
            numto(f, lx + 12, ly - 2, n, to)
        else:
            lead(f, (lx - 6, ly - 5), to, col)
            halo_bi(f, lx, ly, en, zh, col, 13, "start")
    halo_bi(f, 60, 205, "Person's right", "受检者右侧", T.GREY, 13, "start")
    halo_bi(f, 840, 205, "Person's left", "受检者左侧", T.GREY, 13, "end")

    # B. right lateral view (Monday's panel B)
    f.bi(450, 1060, "B. Right lateral view", "B. 右侧面观", 17, T.INK, "middle", "700")
    t = T.Stage(f, "lat", 0.047, -1.548, 450, 1520, 5600); L = t.L
    T.clip_begin(f, 40, 1105, 820, 800)
    T.skin_lat(t); T.skull_lat(t, op=0.45)
    t.shape("Parotid gland", "#9a8f7c", "#e8dcc6", 1.3, op=0.45, outer=True)
    t.muscle("masseter", op=0.45)
    for nm in ("Temporal bone.r|arch", "Zygomatic bone.r"):
        r = T.OUTLINES["lat"].get(nm)
        if r: f.path(t.d([max(r, key=len)]), "#5a4a36", 2.2, "#efe2c6", op=0.95)
    T.ear_lat(t, op=0.9, region=False)
    for pl in t.curve3("Facial artery"):
        T.cord(f, pl, M14.ART, 3.0)
    for pl in t.curve3("Superficial temporal artery", splines=[0]):
        T.cord(f, pl, M14.ART, 2.4)
    for pl in t.curve3("Transverse facial artery"):
        T.cord(f, pl, M14.ART, 1.8)
    f.end()
    for code, n in (("ST7", "6"), ("ST6", "5"), ("ST4", "7")):
        q = L(*M14.REFS[code]); dot(f, *q, REF, 6)
        if code == "ST7":    # below and to the left, clear of the transverse facial artery that runs just above the dot
            halo(f, q[0] - 6, q[1] + 24, n, REF, 15, "end")
        else:
            halo(f, q[0] + 12, q[1] + 6, n, REF, 15, "start")
    q = L(*M14.GB3); dot(f, *q); halo(f, q[0], q[1] - 16, "4", DOT, 17)
    q = L(*M14.ST5); dot(f, *q); halo(f, q[0] + 14, q[1] + 22, "2", DOT, 17, "start")
    for (tx, ty), n, to in (((80, 1150), 13, L(0.0033, 1.6026)),
                            ((820, 1150), 9, L(0.040, 1.5790)),
                            ((820, 1240), 15, L(0.0620, 1.5640)),
                            ((80, 1850), 11, L(0.030, 1.530)),
                            ((660, 1850), 14, L(0.0653, 1.5437))):
        numto(f, tx, ty, n, to)
    lx, ly, en = 300, 1855, "Lower border of the mandible"
    lead(f, (lx + 7.4 * len(en) / 2, ly - 18), L(0.062, 1.4995), T.INK)
    halo_bi(f, lx, ly, en, "下颌骨下缘", T.INK, 13, "start")
    T.note(f, 40, 1950, ["Red dots 1 to 4 are Monday's four points; grey dots 5 to 7 are three points of this week's chapter, placed as in the chapter's figure 15.",
                         "Each point is on both sides; panel A numbers it on the person's right only. Numbers 8 to 15 mark structures.",
                         "The nasolabial groove is drawn by hand. Learning reference only; not a needle depth, direction or path."],
           ["红点 1–4 是周一的四个穴位；灰点 5–7 是本周章节的三个穴位，位置与章节图 15 相同。",
            "每个穴位左右各一；A 图只在受检者右侧编号。编号 8–15 标的是结构。",
            "鼻唇沟为手绘示意。仅作学习参照，不表示进针深度、方向或路径。"], size=12)
    f.save("面部七穴-编号自测")


# ------------------------------------------------------------------ 02 the mandible (Tuesday's figure 03), renumbered
MAND = {"N": 1, "L": 2, "P": 3, "R": 4, "J": 5, "Q": 6, "M": 7, "O": 8, "K": 9,
        "X": 10, "T": 11, "V": 12, "Z": 13, "S": 14, "Y": 15, "U": 16, "W": 17}


def f02():
    m = load_day("2026-12-15")
    orig = m.tagto
    m.tagto = lambda f, x, y, txt, to, col=m.LET: orig(f, x, y, str(MAND[txt]), to, NUM)
    m.Fig = renamed("02", "Self-test: landmarks of the mandible, right half", "自测：下颌骨右半的骨性标志", "下颌骨标志-编号自测")
    m.f03()


# ------------------------------------------------------------------ 03 the mandibular nerve (Wednesday's figure 04), renumbered
V3NEW = {1: 4, 2: 9, 3: 15, 4: 12, 5: 1, 6: 7, 7: 3, 8: 14, 9: 10, 10: 6, 11: 2, 12: 16, 13: 11, 14: 5, 15: 17, 16: 13, 17: 8}


def v3_inset_plain(f, x, y, w=262, h=262):
    """Wednesday's close-up of the short trunk below the foramen ovale (schematic), drawn the same way without its three labels."""
    DARK = "#5b5448"
    f.box(x, y, w, h, '#365e91', '#fffdf7')
    f.bi(x + 12, y + 24, 'Close-up of the trunk (schematic)', '主干放大（示意）', 13, '#365e91', 'start', '700', gap=17, zsize=12)
    cx = x + 118
    fo = (cx, y + 80)
    f.raw(f'<ellipse cx="{fo[0]:.1f}" cy="{fo[1]:.1f}" rx="22" ry="7" fill="{DARK}" opacity=".8"/>')
    T.cord(f, [(cx - 6, y + 56), (cx, fo[1]), (cx + 2, y + 150)], T.NERVE, 7, smooth=True)
    fork = (cx + 2, y + 150)
    T.cord(f, [fork, (cx + 40, y + 200), (cx + 62, y + 238)], T.NERVE, 5.5)
    T.cord(f, [fork, (cx - 4, y + 200), (cx - 8, y + 248)], T.NERVE, 5.5)
    men = [(cx + 1, y + 104), (cx - 40, y + 98), (cx - 72, y + 74)]
    mp = [(cx + 2, y + 124), (cx + 40, y + 136), (cx + 96, y + 146)]
    T.cord(f, men, T.NERVE, 3.2); T.cord(f, mp, T.NERVE, 3.2)
    return {'fo': fo, 'trunk': (cx + 1, y + 138), 'men': men[-1], 'mp': mp[-1], 'ant': (cx + 50, y + 217), 'post': (cx - 6, y + 225)}


def f03():
    m = load_day("2026-12-16")
    m.Fig = renamed("03", "Self-test: mandibular nerve (CN V3) branches", "自测：下颌神经（CN V3）在颞下窝内的分支",
                    "下颌神经颞下窝分支-编号自测")
    f, st, hand, fo, mfo, mef = m.v3_anatomy()
    ins = v3_inset_plain(f, 690, 122)
    for n, tp, to in m.v3_tags(st, hand, fo, mfo, mef, ins):
        m.numtag(f, tp[0], tp[1], V3NEW[n], to)
    T.note(f, 40, 1075, ["Redrawn from Wednesday's figure 04 (the chapter's figure 09 base art, right side), with Wednesday's hand-drawn corrections. Numbers are in a new order.",
                         "12 and 15 leave the short trunk before it divides and are shown only in the close-up. The lateral pterygoid is shown faintly; the nerve lies deep to it.",
                         "Purple dashed line: a nerve that is not a branch of V3 and joins one of its branches."],
           ["由周三图 04 重画（章节图 09 的底图，右侧），保留周三手工修正的走行；编号顺序已打乱。",
            "12 和 15 在分干之前发自短主干，只在放大图中画出。翼外肌以浅色显示，神经位于其深面。",
            "紫色虚线：一条不属于 V3 的神经，它加入 V3 的一个分支。"], size=12)
    f.h = 1250
    f.save("下颌神经颞下窝分支-编号自测")


# ------------------------------------------------------------------ 04 the joint and its ligaments (Thursday's figure 03), renumbered
JOINT = {"H": 1, "C": 2, "K": 3, "F": 4, "N": 5, "A": 6, "M": 7, "I": 8, "D": 9, "L": 10, "B": 11, "J": 12, "E": 13, "G": 14,
         "P": 15, "R": 16, "U": 17, "O": 18, "S": 19, "Q": 20, "T": 4}


def f04():
    m = load_day("2026-12-17")
    orig = m.tag
    m.tag = lambda f, x, y, txt, to, col=m.NUM: orig(f, x, y, str(JOINT[txt]), to, col)
    m.Fig = renamed("04", "Self-test: the temporomandibular joint and its ligaments", "自测：颞下颌关节及其韧带", "颞下颌关节与韧带-编号自测")
    m.joint_fig("04", True).save("")


def build(out_dir):
    set_out(out_dir)
    f01()
    f02()
    f03()
    f04()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
