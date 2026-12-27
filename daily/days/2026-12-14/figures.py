#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 10 Monday 2026-12-14: ST5, GB3, GB14, LI20 and the four muscles of mastication (tmj chapter).
Run via pipeline (figures step) or: python3 figures.py <out_dir>.

Figure 01 is drawn on the tmj chapter's base art (library/tmj/figures/tools, read only: the same outlines, vessels and
helpers as the chapter's figure 15). Figure 02 is a layer stack (engine.figlib.stack2).
Figures 03-06 are chapter figures reused unchanged (DL-03)."""
import pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
from engine.figlib.common import stack2  # noqa: E402
from engine.figlib.library import copy_library_figure  # noqa: E402
sys.path.insert(0, str(REPO / "library" / "tmj" / "figures" / "tools"))
import tmjfig as T  # noqa: E402

DOT = "#c0392b"
REF = "#8a8174"          # this week's chapter points, drawn as references
ST_C, GB_C, LI_C = "#b0652a", "#2f7f6f", "#7a3e9d"
ART = T.ARTERY
CUN = 0.019              # schematic 1 cun on the forehead of this model (the model has no hairline)


def halo(f, x, y, txt, col, size=13, anchor="middle", weight="700"):
    f.raw(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="{weight}" '
          f'stroke="#fcfaf4" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{esc(txt)}</text>')


def halo_bi(f, x, y, en, zh, col, size=13, anchor="start"):
    for k, (txt, sz, w, lang) in enumerate(((en, size, "700", "en"), (zh, size - 1, "400", "zh-CN"))):
        f.raw(f'<text x="{x:.1f}" y="{y + k * (size + 5):.1f}" font-size="{sz}" fill="{col}" text-anchor="{anchor}" font-weight="{w}" lang="{lang}" '
              f'stroke="#fcfaf4" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{esc(txt)}</text>')


def dot(f, x, y, col=DOT, r=8):
    f.circle(x, y, r, col, "#fff", 2.2)


def lead(f, a, b, col=T.INK):
    f.path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}", col, 1.2, rough=False)
    f.circle(b[0], b[1], 3, col, col, 1)


# ------------------------------------------------------------------ 01 the four points on the face
def ring_y_top(view, name, x, side="r"):
    """Highest model y of an outline near model x (anterior view: x; lateral view: z)."""
    o = T.OUTLINES[view]
    r = max(o.get(f"{name}.{side}") or o[name], key=len)
    near = sorted(r, key=lambda p: abs(p[0] - x))[:4]
    return max(-p[1] for p in near)


PUPIL_X = -0.0312                                   # centre of the right cornea outline (anterior view)
BROW_TOP = ring_y_top("ant", "Eyebrow", PUPIL_X)    # upper edge of the right eyebrow above the pupil
GB14 = (PUPIL_X, BROW_TOP + CUN)
LI20 = (-0.0185, 1.555)                             # beside the midpoint of the lateral border of the ala
GROOVE = [(-0.0162, 1.5625), (-0.0185, 1.555), (-0.0222, 1.5455), (-0.0262, 1.5365), (-0.0298, 1.528)]
GB3 = (0.027, 1.5835)                               # above the middle of the zygomatic arch, directly above ST7
ST5 = (0.0485, 1.5140)                              # in front of the lower masseter attachment, over the facial artery
REFS = {"ST7": (0.027, 1.5725), "ST6": (0.022, 1.534), "ST4": (0.081, 1.545)}   # chapter figure 15 positions


def f01():
    f = Fig("01", 900, 2140, "ST5, GB3, GB14 and LI20 on the face", "大迎、上关、阳白、迎香在面部的位置")
    # A. anterior view: GB14 and LI20, drawn on both sides (acupoints are bilateral)
    f.bi(450, 128, "A. Anterior view: GB14 and LI20", "A. 前面观：阳白、迎香", 17, T.INK, "middle", "700")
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
            T.cord(f, pl, ART, 2.2)
    f.end()
    for sg in (1, -1):
        g = [P(sg * x, y) for x, y in GROOVE]
        f.path(T.curve(g), "#7a5a44", 2.0, dash="7 5", rough=False)
        c = P(sg * PUPIL_X, 1.5925)
        f.circle(c[0], c[1], 4.5, "#2b3a55", "#2b3a55", 1)          # pupil
        f.path(f"M{c[0]:.1f},{c[1] - 12:.1f} L{c[0]:.1f},{P(0, GB14[1] + 0.006)[1]:.1f}", GB_C, 1.4, dash="3 5", rough=False)
    # 1 cun bracket above the right eyebrow
    lo, hi = P(PUPIL_X - 0.0065, BROW_TOP), P(PUPIL_X - 0.0065, GB14[1])
    f.path(f"M{lo[0]:.1f},{lo[1]:.1f} L{hi[0]:.1f},{hi[1]:.1f}", GB_C, 2.0, rough=False)
    for q in (lo, hi):
        f.path(f"M{q[0] - 6:.1f},{q[1]:.1f} L{q[0] + 6:.1f},{q[1]:.1f}", GB_C, 2.0, rough=False)
    halo_bi(f, lo[0] - 10, (lo[1] + hi[1]) / 2 + 2, "1 cun", "1 寸", GB_C, 14, "end")
    for sg in (1, -1):
        q = P(sg * GB14[0], GB14[1]); dot(f, *q)
        q = P(sg * LI20[0], LI20[1]); dot(f, *q)
    q = P(*GB14); halo(f, q[0], q[1] - 16, "GB14", GB_C, 15)
    q = P(*LI20); halo(f, q[0] - 14, q[1] + 5, "LI20", LI_C, 15, "end")
    # structure labels on the person's left half (the points are bilateral); leaders kept apart from the points
    for (lx, ly), en, zh, to, col in (((738, 268), "Frontalis", "额肌", P(0.046, 1.650), T.COLOR["occipitofrontalis"]),
                                      ((655, 400), "Supra-orbital artery", "眶上动脉", P(0.0228, 1.622), ART),
                                      ((655, 470), "Eyebrow", "眉", P(0.044, 1.618), "#6b5a44"),
                                      ((655, 560), "Pupil", "瞳孔", P(-PUPIL_X, 1.5925), "#2b3a55"),
                                      ((655, 645), "Levator labii superioris", "提上唇肌", P(0.033, 1.566), "#a8506a"),
                                      ((655, 722), "Ala of the nose", "鼻翼", P(0.010, 1.5605), "#7a6a54"),
                                      ((655, 845), "Nasolabial groove (schematic)", "鼻唇沟（示意）", P(0.0262, 1.5365), "#7a5a44")):
        lead(f, (lx - 6, ly - 5), to, col)
        halo_bi(f, lx, ly, en, zh, col, 13, "start")
    halo_bi(f, 60, 205, "Person's right", "受检者右侧", T.GREY, 13, "start")
    halo_bi(f, 840, 205, "Person's left", "受检者左侧", T.GREY, 13, "end")

    # B. right lateral view: GB3 and ST5
    f.bi(450, 1060, "B. Right lateral view: GB3 and ST5", "B. 右侧面观：上关、大迎", 17, T.INK, "middle", "700")
    t = T.Stage(f, "lat", 0.047, -1.548, 450, 1520, 5600); L = t.L
    T.clip_begin(f, 40, 1105, 820, 800)
    T.skin_lat(t); T.skull_lat(t, op=0.45)
    t.shape("Parotid gland", "#9a8f7c", "#e8dcc6", 1.3, op=0.45, outer=True)
    t.muscle("masseter", op=0.45)
    for n in ("Temporal bone.r|arch", "Zygomatic bone.r"):
        r = T.OUTLINES["lat"].get(n)
        if r: f.path(t.d([max(r, key=len)]), "#5a4a36", 2.2, "#efe2c6", op=0.95)
    T.ear_lat(t, op=0.9, region=False)
    for pl in t.curve3("Facial artery"):
        T.cord(f, pl, ART, 3.0)
    for pl in t.curve3("Superficial temporal artery", splines=[0]):
        T.cord(f, pl, ART, 2.4)
    for pl in t.curve3("Transverse facial artery"):
        T.cord(f, pl, ART, 1.8)
    f.end()
    for code, (z, y) in REFS.items():
        q = L(z, y); dot(f, *q, REF, 6)
        halo(f, q[0] + 12, q[1] + 5, code, REF, 13, "start")
    q = L(*GB3); dot(f, *q); halo(f, q[0], q[1] - 16, "GB3", GB_C, 15)
    q = L(*ST5); dot(f, *q); halo(f, q[0] + 14, q[1] + 22, "ST5", ST_C, 15, "start")
    for (lx, ly), en, zh, to, col, anc in (((60, 1150), "Superficial temporal artery", "颞浅动脉", L(0.0033, 1.6026), ART, "start"),
                                           ((840, 1150), "Zygomatic arch", "颧弓", L(0.040, 1.5790), "#5a4a36", "end"),
                                           ((840, 1240), "Transverse facial artery", "面横动脉", L(0.0620, 1.5640), ART, "end"),
                                           ((60, 1855), "Masseter", "咬肌", L(0.030, 1.530), T.COLOR["masseter"], "start"),
                                           ((300, 1855), "Lower border of the mandible", "下颌骨下缘", L(0.062, 1.4995), T.INK, "start"),
                                           ((640, 1855), "Facial artery", "面动脉", L(0.0653, 1.5437), ART, "start")):
        w = 7.4 * len(en)
        sx = lx + (w / 2 if anc == "start" else -w / 2)
        lead(f, (sx, ly - 18 if to[1] < ly else ly + 26), to, col)
        halo_bi(f, lx, ly, en, zh, col, 13, anc)
    T.note(f, 40, 1950, ["Grey points (ST7, ST6, ST4) are this week's chapter points, placed as in the chapter's figure 15.",
                         "1 cun on the forehead = one third of glabella to anterior hairline; the model has no hairline, so GB14's height is schematic.",
                         "The nasolabial groove is drawn by hand. Learning reference only; not a needle depth, direction or path."],
           ["灰色点（下关、颊车、地仓）取自本周章节，位置与章节图 15 相同。",
            "前额 1 寸 = 眉间至前发际正中的三分之一；模型没有发际，阳白的高度为示意。",
            "鼻唇沟为手绘示意。仅作学习参照，不表示进针深度、方向或路径。"], size=12)
    f.save("大迎上关阳白迎香-叠加图")


# ------------------------------------------------------------------ 02 layers under the four points
SKIN, SUB = ("#f6e7da", "#d8c3ae"), ("#fbf2e3", "#e0d2b8")
FASC, BONE = ("#e4e8f0", "#5a6f95"), ("#efe9dc", "#8a8174")
MUS, NERVE, HOT = ("#f4d6cd", "#c9897a"), ("#f7f0d8", "#c69014"), ("#f2c9c3", RED)


def lay(en, zh, h, c, note=""):
    return (en, zh, h, c[0], c[1], note)


LAYERS = {
    "ST5": ("Daying (ST5) · front edge of masseter, at the facial artery pulse", "大迎 · 咬肌附着部前缘，面动脉搏动处",
            [lay("Skin", "皮肤", 44, SKIN),
             lay("Subcutaneous tissue", "皮下组织", 44, SUB),
             lay("Platysma\n(its medial fibres insert on the lower border of the mandible)", "颈阔肌（内侧纤维止于下颌骨下缘）", 72, MUS),
             lay("Marginal mandibular branch of the facial nerve, deep to\nplatysma, crossing over the facial artery and vein", "面神经下颌缘支：在颈阔肌深面，从面动、静脉浅面越过", 72, NERVE),
             lay("Facial artery (the pulse), with the facial vein behind it", "面动脉（搏动处），面静脉在其后方", 52, HOT, ("Caution", "留意")),
             lay("Body of the mandible (bone); the anterior border of\nmasseter lies just behind the point", "下颌体（骨）；咬肌前缘就在穴位后方", 72, BONE)],
            "Textbook: avoid the artery; perpendicular 0.2–0.3 cun\nor oblique 0.3–0.5 cun.", "教材：避开动脉，直刺 0.2～0.3 寸，或斜刺 0.3～0.5 寸。"),
    "GB3": ("Shangguan (GB3) · above the middle of the zygomatic arch", "上关 · 颧弓上缘中央凹陷中",
            [lay("Skin", "皮肤", 44, SKIN),
             lay("Subcutaneous tissue and superficial (temporoparietal) fascia:\nthe temporal branches of the facial nerve run within it above\nthe arch (Spiriev 2014); their distance from GB3 is not given",
                 "皮下组织和浅筋膜（颞顶筋膜）：面神经颞支在颧弓上方\n走在此筋膜内（Spiriev 2014）；与上关的距离资料未给出", 108, NERVE),
             lay("Temporal fascia (attaches to the zygomatic arch);\nthe zygomatico-orbital artery runs on the arch's\nupper border between its two layers (Elsevier)",
                 "颞筋膜（附着于颧弓）；颧眶动脉在其两层之间\n沿颧弓上缘走行（Elsevier）", 108, FASC),
             lay("Temporalis (its tendon passes deep to the arch)", "颞肌（肌腱从颧弓深面通过）", 52, MUS),
             lay("Deep surface of temporalis: the deep temporal nerves (V3)\nclimb here; their distance from GB3 is not given",
                 "颞肌深面：颞深神经（V3）上行至此；与上关的距离资料未给出", 72, NERVE, ("Caution", "留意")),
             lay("Floor of the temporal fossa (bone)", "颞窝底（骨）", 44, BONE)],
            "Textbook: perpendicular 0.5–0.8 cun; “not to be needled deep with\na thick needle: branches of the trigeminal nerve lie beneath”.",
            "教材：直刺 0.5～0.8 寸；“本穴不宜用粗针深刺，因穴下有三叉神经的分支”。"),
    "GB14": ("Yangbai (GB14) · 1 cun above the eyebrow, above the pupil", "阳白 · 眉上 1 寸，瞳孔直上",
             [lay("Skin", "皮肤", 44, SKIN),
              lay("Dense connective tissue: the supraorbital artery (Kenhub pages\ndiffer: over frontalis, or its branches across the periosteum);\nthe supraorbital vein runs medially above the orbit (Elsevier)",
                  "致密结缔组织：眶上动脉（两个 Kenhub 页面所记不同：在额肌浅面，\n或其分支分布在骨膜上）；眶上静脉在眶上方向内侧走行（Elsevier）", 108, SUB),
              lay("Frontalis (frontal belly of occipitofrontalis). Supraorbital\nnerve (V1): two Kenhub pages differ, over frontalis or\ndividing deep to it; its depth at GB14 is not given",
                  "额肌（枕额肌额腹）。眶上神经（V1）：两个 Kenhub 页面所记不同，\n在额肌浅面或在其深面分支；在阳白处的深浅资料未给出", 108, MUS, ("Caution", "留意")),
              lay("Periosteum of the frontal bone; a loose areolar layer lies\nabove it (TeachMeAnatomy); bleeding in it can track down\nto orbicularis oculi (StatPearls, Scalp)",
                  "额骨骨膜；其上方有一层疏松结缔组织（TeachMeAnatomy）；\n其中的出血可向下流到眼轮匝肌（StatPearls 头皮条目）", 108, FASC),
              lay("Frontal bone", "额骨", 44, BONE)],
             "Textbook: horizontal insertion 0.5–0.8 cun.", "教材：平刺 0.5～0.8 寸。"),
    "LI20": ("of the ala, in the nasolabial sulcus", "迎香 · 鼻翼外缘中点旁，鼻唇沟中",
             [lay("Skin", "皮肤", 44, SKIN),
              lay("Subcutaneous tissue", "皮下组织", 44, SUB),
              lay("Lip elevators (levator labii superioris alaeque nasi,\nlevator labii superioris) and orbicularis oris fibres;\nwhich one lies under LI20 is not given",
                  "提上唇的肌和口轮匝肌纤维（提上唇鼻翼肌、提上唇肌）；\n本穴深面是哪一块，资料未给出", 108, MUS),
              lay("Facial artery ending as the angular artery, with the facial\nvein; sources place them at different depths",
                  "面动脉（末段为内眦动脉）及面静脉；\n各资料所记的深浅位置不同", 90, HOT, ("Caution", "留意")),
              lay("Infraorbital nerve (V2): nasal and superior labial branches;\nthe nerve passes between levator labii superioris and\nlevator anguli oris (Kenhub)",
                  "眶下神经（V2）：鼻支和上唇支；\n眶下神经从提上唇肌与提口角肌之间穿出（Kenhub）", 108, NERVE),
              lay("Levator anguli oris: the third lip elevator, deeper than the\nother two; the facial artery stays superficial to it (StatPearls)",
                  "提口角肌：第三块提唇的肌，比另外两块更深；\n面动脉在其浅面（StatPearls）", 90, MUS),
              lay("Maxilla (bone)", "上颌骨", 44, BONE)],
             "Textbook: oblique or horizontal insertion 0.3–0.5 cun;\nno moxibustion.", "教材：斜刺或平刺 0.3～0.5 寸，禁灸。"),
}


def f02():
    f = Fig("02", 1300, 1540, "What lies beneath ST5, GB3, GB14 and LI20", "大迎、上关、阳白、迎香深面有什么：层次示意")
    f.bi(38, 104, "Learning reference only, not clinically calibrated. Not to scale; layers only, assembled from the textbook entries and regional anatomy.",
         "仅作学习参照，没有临床校准。不按比例，只表示层次（按教材条目和局部解剖整理）。", 14, RED, weight="400")
    f.bi(38, 142, "Not a needling depth, direction or path; the textbook needling lines are quoted as a record, not as instructions.",
         "不表示进针深度、方向或路径；图中教材的刺灸记载只作文献引用，不是操作指导。", 14, RED, weight="400")
    for (x, y), key in zip(((40, 205), (680, 205), (40, 820), (680, 820)), ("ST5", "GB3", "GB14", "LI20")):
        title_en, title_zh, layers, foot_en, foot_zh = LAYERS[key]
        if key == "LI20":  # this heading needs two English lines; stack2 draws the second with the Chinese
            f.text(x, y - 21, "Yingxiang (LI20) · beside the midpoint of the lateral border", 17, INK, "start", "600")
        stack2(f, x, y, 580, title_en, title_zh, layers, foot_en, foot_zh)
    f.save("四穴深面层次示意")


# ------------------------------------------------------------------ 03-06 chapter figures, reused unchanged (DL-03)
CHAPTER_FIGS = [("04-颞肌与咬肌起点与止点", "03-颞肌与咬肌起点与止点-章节图"),
                ("05-翼外肌与翼内肌起点与止点", "04-翼外肌与翼内肌起点与止点-章节图"),
                ("09-下颌神经分支", "05-下颌神经分支-章节图"),
                ("12-下颌运动肌的拉力方向", "06-下颌运动肌的拉力方向-章节图")]


def build(out_dir):
    set_out(out_dir)
    f01()
    f02()
    for src, dst in CHAPTER_FIGS:
        copy_library_figure("tmj", src, out_dir, dst)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent / "资源")
