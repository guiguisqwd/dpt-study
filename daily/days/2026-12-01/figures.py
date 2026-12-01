#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 8 Tuesday 2026-12-01: lumbar radiculopathy pathway (N-2) and bony landmarks of the lumbar vertebra, sacrum
and pelvis (O-2), lumbar chapter. Run via pipeline (figures step) or: python3 figures.py <out_dir>.

Figures 01 and 02 are chapter figures reused unchanged (DL-03). Figures 03 and 04 are lettered self-test versions
of the chapter's figures 02 and 01, drawn on the chapter's base art (library/lumbar/figures/tools, read only: the
same outlines, stages and landmark points); only the labels are replaced by letters."""
import pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
from engine.figlib.library import copy_library_figure  # noqa: E402
sys.path.insert(0, str(REPO / "library" / "lumbar" / "figures" / "tools"))
import lumbarfig as L  # noqa: E402

# The chapter's own fix to a computed midline point (library/lumbar/figures/tools/figs_bones.py), copied here.
L.LM["sacral-promontory"] = [0.0, 0.948, -0.005]

LET = "#1f5f8b"      # letter tags
LINE = "#8c2f39"     # the dashed level line


def tagto(f, x, y, txt, to, col=LET):
    """Letter tag at (x, y) with a leader to the figure point `to`."""
    dx, dy = to[0] - x, to[1] - y
    d = max((dx * dx + dy * dy) ** 0.5, 1.0)
    f.leader(x + dx / d * 15, y + dy / d * 15, to[0], to[1], col)
    f.circle(to[0], to[1], 3.4, col, "#fff", 1.2)
    L.tag(f, x, y, txt, col, 14)


# ------------------------------------------------------------------ 03 lettered typical lumbar vertebra (chapter fig 02)
def f03():
    f = Fig("03", 1700, 1000, "Self-test: a typical lumbar vertebra (L4) from above and the L4–L5 segment from the right",
            "自测：典型腰椎（第 4 腰椎）上面观与 L4–L5 右侧观")
    s = L.Stage(f, "sup", 0.0, 0.025, 470, 560, 6400)
    s.shape("skeleton-vertebra-l4", L.BONE_E, L.SHADE, 2.0)
    s.shape("skeleton-vertebra-l4", L.BONE_E, L.BONE, 1.6, layer="sup-1")
    s.shape("skeleton-vertebra-l4", L.BONE_E, "#fffaf0", 1.6, layer="sup-2")
    f.bi(470, 150, "L4 seen from above (anterior up)", "第 4 腰椎上面观（前方在上）", 18, INK, "middle", "700")
    sp = lambda x, z: s.P([x, 1.02, z])
    # same target points as the chapter's figure 02; letters replace the labels
    for txt, (x, y), to in (("A", (820, 250), sp(0.0, -0.002)),      # vertebral body
                            ("B", (240, 206), sp(0.016, -0.019)),    # pedicle
                            ("C", (820, 420), sp(0.0, -0.030)),      # vertebral canal
                            ("D", (200, 330), sp(0.021, -0.036)),    # superior articular process
                            ("E", (90, 611), sp(0.040, -0.033)),     # transverse process
                            ("F", (150, 470), sp(0.028, -0.032)),     # accessory process
                            ("G", (90, 770), sp(0.024, -0.045)),     # mammillary process
                            ("H", (820, 640), sp(-0.011, -0.045)),   # lamina
                            ("I", (820, 880), sp(0.0, -0.062))):     # spinous process
        tagto(f, x, y, txt, to)

    l = L.Stage(f, "lat", -0.02, -1.0, 1320, 560, 5200)
    for lv in ("l4", "l5"):
        l.shape(L.VERT[lv], L.BONE_E, L.BONE, 1.8)
    l.shape(L.VERT["l5"], L.BONE_E, "#fffaf0", 1.6, layer="lat-2")
    f.bi(1320, 150, "L4–L5 from the right (anterior to the right)", "L4–L5 右侧观（前方在右）", 18, INK, "middle", "700")
    f.bi(1320, 210, "Upper bone L4, lower bone L5", "上方为第 4 腰椎，下方为第 5 腰椎", 13, GREY, "middle", "400")
    mid = lambda a, b: [(p + q) / 2 for p, q in zip(L.LM[a], L.LM[b])]
    pars = l.P([-0.0165, 1.015, -0.0365])
    ivf = mid("l4-pedicle", "l5-pedicle"); ivf[2] -= 0.003
    for txt, (x, y), to in (("J", (1040, 300), pars),                 # pars interarticularis (L4)
                            ("K", (1040, 760), l.at("l4-iap")),       # inferior articular process of L4
                            ("L", (1560, 330), l.P(ivf))):            # intervertebral foramen L4–L5
        tagto(f, x, y, txt, to)
    f.save("典型腰椎-看图标注")


# ------------------------------------------------------------------ 04 lettered sacrum and pelvis (chapter fig 01)
def f04():
    f = Fig("04", 1700, 1060, "Self-test: lower lumbar spine, sacrum and pelvis, posterior and right lateral views",
            "自测：下腰椎、骶骨与骨盆的后面观与右侧面观")
    K = 3000
    p = L.Stage(f, "post", 0.0, -0.97, 560, 530, K)
    low = p.P2(0, -0.862)[1]
    p.bones(("coccyx",))
    p.spine(("l3", "l4", "l5"))
    L.clip_begin(f, 0, 0, 1000, low); p.bones(("hip-bone", "hip-bone-left")); f.end()
    f.bi(560, 120, "Posterior view", "后面观", 18, INK, "middle", "700")
    # dashed line 1 across the highest points of the two iliac crests (drawn 30 px past each crest)
    a, b = p.at("iliac-crest-top"), p.P(L.mirror(L.LM["iliac-crest-top"]))
    x0, x1 = min(a[0], b[0]) - 30, max(a[0], b[0]) + 30
    f.path(f"M{x0:.1f},{a[1]:.1f} L{x1:.1f},{b[1]:.1f}", LINE, 1.8, dash="9 6", rough=False)
    L.tag(f, x0 - 20, a[1], "1", LINE, 13)
    for txt, (x, y), to in (("M", (1000, 330), p.P2(0.118, -1.0045)),      # iliac crest (on its upper margin)
                            ("N", (1000, 600), p.at("psis")),                  # PSIS
                            ("O", (160, 760), p.at("median-sacral-crest")),   # median sacral crest
                            ("P", (1000, 760), p.P([-0.0172, 0.908, -0.09]))):  # posterior sacral foramina
        tagto(f, x, y, txt, to)
    l = L.Stage(f, "lat", -0.035, -0.97, 1360, 530, K)
    l.spine(("l3", "l4", "l5"))
    l.bones(("coccyx",))
    f.bi(1360, 120, "Right lateral view (anterior to the right)", "右侧面观（前方在右）", 18, INK, "middle", "700")
    tagto(f, 1600, 690, "Q", l.at("sacral-promontory"))                      # sacral promontory
    f.save("骶骨与骨盆-看图标注")


CHAPTER_FIGS = [("11-椎间盘突出与受压神经根", "01-椎间盘突出与受压神经根-章节图"),
                ("15-神经根感觉点与反射", "02-神经根感觉点与反射-章节图")]


def build(out_dir):
    set_out(out_dir)
    for src, dst in CHAPTER_FIGS:
        copy_library_figure("lumbar", src, out_dir, dst)
    f03()
    f04()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
