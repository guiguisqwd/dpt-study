#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 8 Monday 2026-11-30: GV5, BL22, BL51, EX-B7 and four back muscles (lumbar chapter).
Run via pipeline (figures step) or: python3 figures.py <out_dir>.

Figure 01 is drawn on the lumbar chapter's base art (library/lumbar/figures/tools, read only: the same
outlines and helpers as the chapter's figure 16). Figure 02 is a layer stack (engine.figlib.stack2). Figures 03-07 are chapter figures reused unchanged (DL-03)."""
import math, pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *
from engine.figlib.library import copy_library_figure  # noqa: E402
sys.path.insert(0, str(REPO / "library" / "lumbar" / "figures" / "tools"))
import lumbarfig as L  # noqa: E402

GV_C, BL_C, EX_C = "#7a3e9d", "#1f5f8b", "#a3271a"
DOT = "#c0392b"
CUN = 0.021          # schematic B-cun, as in the chapter's figure 16


def halo(f, x, y, txt, col, size=13, anchor="middle"):
    f.raw(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="700" '
          f'stroke="#fcfaf4" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{esc(txt)}</text>')


def halo_bi(f, x, y, en, zh, col, size=13, anchor="end"):
    """Bilingual label on a paper-coloured halo (it sits over the bones)."""
    for k, (txt, sz, w, lang) in enumerate(((en, size, "700", "en"), (zh, size - 1, "400", "zh-CN"))):
        f.raw(f'<text x="{x:.1f}" y="{y + k * (size + 5):.1f}" font-size="{sz}" fill="{col}" text-anchor="{anchor}" font-weight="{w}" lang="{lang}" '
              f'stroke="#fcfaf4" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{esc(txt)}</text>')


# ------------------------------------------------------------------ 01 the four points on the lumbar region
def f01():
    f = Fig("01", 1700, 1330, "GV5, BL22, BL51 and EX-B7 on the lower back (posterior view)",
            "悬枢、三焦俞、肓门、腰眼在下背部的位置（后面观）")
    st = L.Stage(f, "post", 0.0, -1.04, 700, 640, 3300)
    def below(lvl):  # just under the lowest midline point of the spinous process (posterior view)
        rings = L.OUTLINES["post-3"][L.VERT[lvl]]
        return min(-p[1] for r in rings for p in r if abs(p[0]) < 0.004) - 0.001
    L.clip_begin(f, 300, 150, 800, 950)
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
    # level lines: below L1 (GV5, BL22, BL51) and the iliac crests (≈ L4)
    for y, col in ((below("l1"), "#5b4a8a"), (L.LM["iliac-crest-top"][1], "#8c2f39")):
        a, b = st.P([0.11, y, -0.06]), st.P([-0.11, y, -0.06])
        f.path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}", col, 1.4, dash="9 6", rough=False, op=0.8)
    f.end()
    # points (bilateral points drawn on both sides; codes on the person's right side)
    pts = {"GV5": (0, below("l1"), GV_C), "BL22": (1.5, below("l1"), BL_C), "BL51": (3.0, below("l1"), BL_C), "EX-B7": (3.5, below("l4"), EX_C)}
    for code, (c, y, col) in pts.items():
        for sg in ((-1, 1) if c else (1,)):
            x_, y_ = st.P([sg * c * CUN, y, -0.08]); f.circle(x_, y_, 8, DOT, "#fff", 2.2)
            if sg == -1 or not c:
                halo(f, x_, y_ - 14, code, EX_C)
    # levels on the left margin
    for lvl in ("t12", "l1", "l2", "l3", "l4", "l5"):
        x, y = st.P([0.0, L.LM[f"{lvl}-sp"][1], -0.08])
        f.bi(292, y - 2, f"{lvl.upper()} spinous process", f"第 {lvl[1:]} {'胸' if lvl[0] == 't' else '腰'}椎棘突", 12, ZH, "end", "600")
    a = st.P([0.11, below("l1"), -0.06]); halo_bi(f, a[0] + 6, a[1] - 30, "Level: below the L1 spinous process", "平第 1 腰椎棘突下", "#5b4a8a", anchor="start")
    a = st.P([-0.11, L.LM["iliac-crest-top"][1], -0.06]); halo_bi(f, a[0], a[1] - 30, "Iliac crests ≈ L4", "髂嵴连线 ≈ L4", "#8c2f39")
    L.label(f, 40, 630, "Kidney (deep, about T12–L3)", "肾（深部，约 T12–L3）", "#8c5a4a", "start", 14, to=st.P([0.070, 1.055, 0.0]))
    L.label(f, 40, 930, "Quadratus lumborum (deep, dashed)", "腰方肌（深层，虚线）", L.COLOR["quadratus-lumborum"], "start", 14, to=st.P([0.045, 1.05, 0.0]))
    L.label(f, 40, 525, "12th rib", "第 12 肋", INK, "start", 14, to=st.P(L.mirror(L.LM["rib12-low"])))
    # right panel: the four points
    rows = [("GV5", "Xuanshu", "悬枢", "Governor Vessel · posterior midline, in the depression below the L1 spinous process", "督脉 · 后正中线上，第 1 腰椎棘突下凹陷中"),
            ("BL22", "Sanjiaoshu", "三焦俞", "Bladder meridian · below the L1 spinous process, 1.5 cun lateral", "膀胱经 · 第 1 腰椎棘突下，旁开 1.5 寸"),
            ("BL51", "Huangmen", "肓门", "Bladder meridian · below the L1 spinous process, 3 cun lateral", "膀胱经 · 第 1 腰椎棘突下，旁开 3 寸"),
            ("EX-B7", "Yaoyan", "腰眼", "Extra point · level with the lower border of the L4 spinous process, 3.5 cun lateral, in a depression (1988 textbook: 3.8 cun)", "经外奇穴 · 横平第 4 腰椎棘突下缘，旁开 3.5 寸凹陷中（1988 年版教材：3.8 寸）")]
    for i, (code, en, zh, loc_en, loc_zh) in enumerate(rows):
        y = 220 + i * 150
        L.label(f, 1130, y, f"{code} {en}", f"{code} {zh}", EX_C, "start", 16)
        lines_en, lines_zh = L.wrap(loc_en, 58), L.wrap(loc_zh, 30)
        for k, ln in enumerate(lines_en):
            f.text(1130, y + 46 + k * 18, ln, 13, INK, "start", "600")
        for k, ln in enumerate(lines_zh):
            f.text(1130, y + 46 + len(lines_en) * 18 + k * 18, ln, 13, ZH, "start", "400", "zh-CN")
    # line key
    ky = 1120
    for i, (en, zh, col, dash) in enumerate([("Posterior midline: Governor Vessel (GV5)", "后正中线：督脉（悬枢）", GV_C, None),
                                              ("1.5 cun: Bladder meridian (BL22)", "旁开 1.5 寸：膀胱经（三焦俞）", BL_C, None),
                                              ("3 cun: Bladder meridian (BL51)", "旁开 3 寸：膀胱经（肓门）", BL_C, "8 5"),
                                              ("3.5 cun: Yaoyan (EX-B7)", "旁开 3.5 寸：腰眼", EX_C, "3 5")]):
        x = 40 + (i % 2) * 560; y = ky + (i // 2) * 50
        f.path(f"M{x},{y - 5} L{x + 50},{y - 5}", col, 2.4, dash=dash, rough=False)
        f.bi(x + 60, y, en, zh, 13, col, "start", "600")
    for k, ln in enumerate(["Cun here is schematic (3 cun = posterior midline", "to the medial border of the scapula).", "Learning reference only, not clinically calibrated;",
                            "it does not show needle depth, direction or path."]):
        f.text(1130, 860 + k * 19, ln, 13, ZH, "start", "400")
    for k, ln in enumerate(["图中的寸为示意（3 寸 = 后正中线到肩胛骨内侧缘）。", "仅作学习参照，未经临床校准；", "不表示进针深度、方向或路径。"]):
        f.text(1130, 950 + k * 19, ln, 13, ZH, "start", "400", "zh-CN")
    f.save("悬枢三焦俞肓门腰眼-叠加图")


# ------------------------------------------------------------------ 02 layers under the four points
SKIN, SUB = ("#f6e7da", "#d8c3ae"), ("#fbf2e3", "#e0d2b8")
FASC, LIG = ("#e4e8f0", "#5a6f95"), ("#efe5cf", "#9a958a")
MUS, DEEP, HOT = ("#f4d6cd", "#c9897a"), ("#ead3e0", "#9b4f7a"), ("#f2c9c3", RED)


def lay(en, zh, h, c, note=""):
    return (en, zh, h, c[0], c[1], note)


def f02():
    f = Fig("02", 1300, 1230, "What lies beneath GV5, BL22, BL51 and EX-B7", "悬枢、三焦俞、肓门、腰眼深面有什么：层次示意")
    f.bi(38, 104, "Learning reference only, not clinically calibrated. Not to scale; layers only, assembled from the textbook entries and regional anatomy.",
         "仅作学习参照，没有临床校准。不按比例，只表示层次（按教材条目和局部解剖整理）。", 14, RED, weight="400")
    f.bi(38, 142, "Not a needling depth, direction or path; the textbook needling lines are quoted as a record, not as instructions.",
         "不表示进针深度、方向或路径；图中教材的刺灸记载只作文献引用，不是操作指导。", 14, RED, weight="400")
    stack2(f, 40, 205, 580, "Xuanshu (GV5) · below L1, posterior midline", "悬枢 · 第 1 腰椎棘突下，后正中线上",
           [lay("Skin", "皮肤", 40, SKIN),
            lay("Subcutaneous tissue", "皮下组织", 44, SUB),
            lay("Supraspinous ligament (posterior layer of the thoracolumbar fascia attached on each side)", "棘上韧带（两侧有胸腰筋膜后层附着）", 52, LIG),
            lay("Interspinous ligament (between the L1 and L2 spinous processes)", "棘间韧带（第 1、2 腰椎棘突之间）", 52, LIG),
            lay("Ligamentum flavum", "黄韧带", 48, LIG),
            lay("Vertebral canal: dura; conus medullaris or cauda equina", "椎管：硬脊膜；脊髓圆锥或马尾", 56, HOT, "危险")],
           "Textbook: perpendicular 0.5–1 cun.", "教材：直刺 0.5～1 寸。")
    stack2(f, 680, 205, 580, "Sanjiaoshu (BL22) · below L1, 1.5 cun lateral", "三焦俞 · 第 1 腰椎棘突下，旁开 1.5 寸",
           [lay("Skin", "皮肤", 40, SKIN),
            lay("Subcutaneous: end of the T10 dorsal ramus lateral cutaneous branch", "皮下组织：第 10 胸神经后支外侧皮支末端", 52, SUB),
            lay("Posterior layer of the thoracolumbar fascia", "胸腰筋膜后层", 48, FASC),
            lay("Erector spinae: between longissimus and iliocostalis (textbook)", "竖脊肌：最长肌与髂肋肌之间（教材）", 56, MUS),
            lay("Middle layer of the thoracolumbar fascia", "胸腰筋膜中层", 48, FASC),
            lay("Quadratus lumborum", "腰方肌", 48, DEEP),
            lay("Kidney, in front of quadratus lumborum (about T12–L3)", "肾，在腰方肌前方（约 T12–L3）", 56, HOT, "危险")],
           "Textbook: oblique insertion 0.5–0.8 cun.", "教材：斜刺 0.5～0.8 寸。")
    stack2(f, 40, 705, 580, "Huangmen (BL51) · below L1, 3 cun lateral", "肓门 · 第 1 腰椎棘突下，旁开 3 寸",
           [lay("Skin", "皮肤", 40, SKIN),
            lay("Subcutaneous: T12 dorsal ramus lateral branch (textbook)", "皮下组织：第 12 胸神经后支外侧支（教材）", 52, SUB),
            lay("Posterior layer of the thoracolumbar fascia; latissimus dorsi", "胸腰筋膜后层；背阔肌", 52, FASC),
            lay("Iliocostalis, the lateral column of the erector spinae", "髂肋肌（竖脊肌最外侧一柱）", 52, MUS),
            lay("Middle layer of the thoracolumbar fascia", "胸腰筋膜中层", 48, FASC),
            lay("Quadratus lumborum", "腰方肌", 48, DEEP),
            lay("Kidney; pleura at this level: no source either way", "肾；此处有无胸膜，资料未说明", 56, HOT, "危险")],
           "Textbook: perpendicular 0.5–1 cun.", "教材：直刺 0.5～1 寸。")
    stack2(f, 680, 705, 580, "Yaoyan (EX-B7) · below L4, 3.5 cun lateral", "腰眼 · 第 4 腰椎棘突下缘，旁开 3.5 寸",
           [lay("Skin", "皮肤", 40, SKIN),
            lay("Subcutaneous tissue", "皮下组织", 44, SUB),
            lay("Posterior layer of the thoracolumbar fascia; latissimus dorsi (textbook)", "胸腰筋膜后层；背阔肌（教材）", 52, FASC),
            lay("Iliocostalis (textbook)", "髂肋肌（教材）", 48, MUS),
            lay("Middle layer of the thoracolumbar fascia", "胸腰筋膜中层", 48, FASC),
            lay("Quadratus lumborum (from the iliac crest)", "腰方肌（起于髂嵴）", 48, DEEP),
            lay("In front: iliohypogastric and ilioinguinal nerves; colon", "前方：髂腹下神经、髂腹股沟神经；结肠", 56, HOT, "留意")],
           "Textbook: perpendicular 0.5–1 cun.", "教材：直刺 0.5～1 寸。")
    f.save("四穴深面层次示意")


# ------------------------------------------------------------------ 03-07 chapter figures, reused unchanged (DL-03)
CHAPTER_FIGS = [("04-竖脊肌起点与止点", "03-竖脊肌-章节图"),
                ("05-多裂肌与回旋肌起点与止点", "04-多裂肌与回旋肌-章节图"),
                ("07-腰方肌与腰大肌起点与止点", "05-腰方肌与腰大肌-章节图"),
                ("08-下背部横断面与胸腰筋膜", "06-下背部横断面-章节图"),
                ("10-后支分支与窦椎神经", "07-后支分支-章节图")]


def build(out_dir):
    set_out(out_dir)
    f01()
    f02()
    for src, dst in CHAPTER_FIGS:
        copy_library_figure("lumbar", src, out_dir, dst)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent / "资源")
