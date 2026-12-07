#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 9 Monday 2026-12-07: CV6, CV3, SP15, GB25 and four trunk wall muscles (thorax-abdomen chapter).
Run via pipeline (figures step) or: python3 figures.py <out_dir>.

Figure 01 is drawn on the thorax-abdomen chapter's base art (library/thorax-abdomen/figures/tools, read only: the same
outlines, landmarks and cun scales as the chapter's figure 14). Figure 02 is a layer stack (engine.figlib.stack2).
Figures 03-06 are chapter figures reused unchanged (DL-03)."""
import pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *
from engine.figlib.library import copy_library_figure  # noqa: E402
sys.path.insert(0, str(REPO / "library" / "thorax-abdomen" / "figures" / "tools"))
import trunkfig as T  # noqa: E402

CV_C, SP_C, GB_C = "#7a3e9d", "#b0652a", "#2f7f6f"
REF = "#8a8174"      # this week's chapter points, drawn as references
DOT = "#c0392b"
# the chapter's figure 14 scales (model metres): umbilicus placed schematically, cun proportional to this model
UM, XT, PS = 1.02, T.LM["xiphoid-tip"][1], T.LM["pubic-symphysis-top"][1]
LOW = (UM - PS) / 5          # 1 cun below the umbilicus (umbilicus to upper border of the pubic symphysis = 5 cun)
WIDE = 0.19 / 8              # 1 transverse cun (between the nipples = 8 cun)
RIB12_TIP = (-0.0815, 1.0564, -0.038)   # lowest point of the right 12th rib outline (its free end) in this model
RIB11_TIP = (-0.1128, 1.0590, -0.0022)  # lowest point of the right 11th rib outline


def halo(f, x, y, txt, col, size=13, anchor="middle"):
    f.raw(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="700" '
          f'stroke="#fcfaf4" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{esc(txt)}</text>')


def halo_bi(f, x, y, en, zh, col, size=13, anchor="start"):
    for k, (txt, sz, w, lang) in enumerate(((en, size, "700", "en"), (zh, size - 1, "400", "zh-CN"))):
        f.raw(f'<text x="{x:.1f}" y="{y + k * (size + 5):.1f}" font-size="{sz}" fill="{col}" text-anchor="{anchor}" font-weight="{w}" lang="{lang}" '
              f'stroke="#fcfaf4" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{esc(txt)}</text>')


def dot(f, x, y, col=DOT, r=8):
    f.circle(x, y, r, col, "#fff", 2.2)


# ------------------------------------------------------------------ 01 the four points on the trunk wall
# Panel A on top, panel B below it, so the figure is about as wide as the page column and its labels are not scaled down.
BX, BY = -720, 1000   # shift of panel B from its side-by-side position


def f01():
    f = Fig("01", 900, 2080, "CV6, CV3, SP15 and GB25 on the abdominal wall", "气海、中极、大横、京门在腹壁上的位置")
    # A. anterior view of the abdomen
    T.title(f, 450, 128, "A. Anterior view: CV6, CV3 and SP15", "A. 前面观：气海、中极、大横")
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
    # cun scale: umbilicus to the upper border of the pubic symphysis = 5 cun
    a, b = P(-0.15, UM), P(-0.15, PS)
    f.path(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}", "#8c2f39", 2.0, rough=False)
    for k in range(6):
        yy = a[1] + (b[1] - a[1]) * k / 5
        f.path(f"M{a[0] - 7:.1f},{yy:.1f} L{a[0] + 7:.1f},{yy:.1f}", "#8c2f39", 1.6, rough=False)
        halo(f, a[0] - 12, yy + 5, f"{k}", "#8c2f39", 13, "end")
    halo_bi(f, a[0] + 14, (a[1] + b[1]) / 2 + 40, "5 cun", "5 寸", "#8c2f39", 14, "start")
    for yy in (UM - 1.5 * LOW, UM - 4 * LOW):
        p, q = P(-0.15, yy), P(0.0, yy)
        f.path(f"M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}", CV_C, 1.0, dash="4 5", rough=False, op=0.6)
    # level of the umbilicus with the 2 and 4 cun marks (8 cun between the nipples)
    l, r = P(-0.14, UM), P(0.14, UM)
    f.path(f"M{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f}", SP_C, 1.4, dash="9 6", rough=False, op=0.8)
    a2, b2 = P(0, UM + 0.018), P(-4 * WIDE, UM + 0.018)
    f.path(f"M{a2[0]:.1f},{a2[1]:.1f} L{b2[0]:.1f},{b2[1]:.1f}", SP_C, 1.8, rough=False)
    for c in (0, 2, 4):
        p = P(-c * WIDE, UM + 0.018)
        f.path(f"M{p[0]:.1f},{p[1] - 6:.1f} L{p[0]:.1f},{p[1] + 6:.1f}", SP_C, 1.8, rough=False)
    halo_bi(f, (a2[0] + b2[0]) / 2, a2[1] - 30, "4 cun", "4 寸", SP_C, 14, "middle")
    # reference points from this week's chapter (CV4, ST25)
    q = P(0, UM - 3 * LOW); dot(f, *q, REF, 6); halo(f, q[0] + 14, q[1] + 5, "CV4", REF, 13, "start")
    q = P(-2 * WIDE, UM); dot(f, *q, REF, 6); halo(f, q[0], q[1] + 26, "ST25", REF, 13)
    # today's points
    for y, code in ((UM - 1.5 * LOW, "CV6"), (UM - 4 * LOW, "CV3")):
        q = P(0, y); dot(f, *q); halo(f, q[0] + 16, q[1] + 5, code, CV_C, 15, "start")
    for sg in (-1, 1):
        q = P(sg * 4 * WIDE, UM); dot(f, *q)
        halo(f, q[0], q[1] + 28, "SP15", SP_C, 15)
    halo_bi(f, um[0] + 14, um[1] - 34, "Umbilicus (CV8)", "脐中（神阙）", "#6b5f4c", 13, "start")
    pq = P(0, PS); f.circle(pq[0], pq[1], 4, "#6b5f4c", "#fff", 1.4)
    # label below the drawing, clear of the pelvic outlines, with a leader to the point
    f.path(f"M{pq[0] + 3:.1f},{pq[1] + 5:.1f} L{pq[0] + 96:.1f},1040", "#6b5f4c", 1.2, rough=False)
    halo_bi(f, pq[0] + 100, 1056, "Upper border of the pubic symphysis", "耻骨联合上缘", "#6b5f4c", 13, "start")
    q = P(0.002, 1.12); halo_bi(f, q[0] + 12, q[1], "Linea alba", "白线", "#6b5f4c", 13, "start")
    q = P(0.05, 0.946); halo_bi(f, q[0], q[1], "Rectus abdominis", "腹直肌", T.COLOR["rectus-abdominis"], 13, "middle")
    halo_bi(f, 60, 205, "Person's right", "受检者右侧", T.GREY, 13, "start")

    # B. posterior view of the lower right trunk: free ends of the 11th and 12th ribs
    T.title(f, 1160 + BX, 128 + BY, "B. Posterior view, right side: GB25", "B. 后面观（右侧）：京门")
    t = T.Stage(f, "post", 0.055, -1.05, 1160 + BX, 560 + BY, 3000)
    T.clip_begin(f, 890 + BX, 175 + BY, 560, 700)
    t.cage(ribs=range(9, 13), vertebrae=["t9", "t10", "t11", "t12"], sternum=False, w=1.4, op=0.7)
    t.spine(["l1", "l2", "l3", "l4", "l5"], sacrum=True, w=1.4, op=0.7)
    t.bones(("hip-bone", "hip-bone-left"), 1.4, 0.7)
    f.end()
    tip12, tip11 = t.P(list(RIB12_TIP)), t.P(list(RIB11_TIP))
    g = t.P([RIB12_TIP[0], RIB12_TIP[1] - 0.008, RIB12_TIP[2]])
    lr = t.P([RIB11_TIP[0], RIB11_TIP[1] - 0.008, RIB11_TIP[2]])
    dot(f, *lr, REF, 6); halo(f, lr[0] + 12, lr[1] + 18, "LR13", REF, 13, "start")
    dot(f, *g); halo(f, g[0] - 14, g[1] + 20, "GB25", GB_C, 15, "end")
    f.arrow(f"M{tip12[0] + 6:.1f},{tip12[1] - 30:.1f} Q{(tip12[0] + tip11[0]) / 2:.1f},{tip12[1] - 70:.1f} {tip11[0] - 4:.1f},{tip11[1] - 30:.1f}", GB_C, 2.2)
    halo_bi(f, (tip12[0] + tip11[0]) / 2, tip12[1] + 92, "Find the 12th rib tip first, then the 11th", "先找第 12 肋尖，再找第 11 肋尖", GB_C, 13, "middle")
    for (lx, ly), (sx, sy), en, zh, to in (((1095 + BX, 495 + BY), (1095 + BX, 477 + BY), "12th rib", "第 12 肋", t.at("rib12-angle")),
                                           ((1425 + BX, 420 + BY), (1388 + BX, 412 + BY), "11th rib", "第 11 肋", t.P([-0.112, 1.085, -0.03]))):
        f.path(f"M{sx:.1f},{sy:.1f} L{to[0]:.1f},{to[1]:.1f}", T.INK, 1.2, rough=False)
        f.circle(to[0], to[1], 3, T.INK, T.INK, 1)
        halo_bi(f, lx, ly, en, zh, T.INK, 14, "middle")
    q = t.P([-0.096, 1.0119, -0.03]); halo_bi(f, q[0] + 10, q[1] + 30, "Iliac crest", "髂嵴", T.INK, 13, "start")
    # vertebral labels at the height of each vertebral body (a spinous process tip lies lower than its own body),
    # in the margin left of the panel so they do not sit on the bones
    for lvl in ("t12", "l1", "l2", "l3", "l4"):
        q = t.P([0.0, T.LM[f"{lvl}-body"][1], T.LM[f"{lvl}-body"][2]])
        halo(f, 890 + BX - 10, q[1] + 5, lvl.upper(), T.GREY, 13, "end")
    halo_bi(f, 1440 + BX, 205 + BY, "Person's right", "受检者右侧", T.GREY, 13, "end")

    notes_en = ["Grey points (CV4, ST25, LR13) are from this week's chapter, for orientation.",
                "Umbilicus placed schematically, as in the chapter; cun are proportional to this model only.",
                "Learning reference only, not clinically calibrated; it does not show needle depth, direction or path."]
    notes_zh = ["灰色点（关元、天枢、章门）取自本周章节，只作参照。",
                "脐的位置为示意（与章节相同）；寸按本模型的比例折量。",
                "仅作学习参照，未经临床校准；不表示进针深度、方向或路径。"]
    T.note(f, 50, 1920, notes_en, notes_zh)
    f.save("气海中极大横京门-叠加图")


# ------------------------------------------------------------------ 02 layers under the four points
SKIN, SUB = ("#f6e7da", "#d8c3ae"), ("#fbf2e3", "#e0d2b8")
FASC, LIG = ("#e4e8f0", "#5a6f95"), ("#efe5cf", "#9a958a")
MUS, DEEP, HOT = ("#f4d6cd", "#c9897a"), ("#ead3e0", "#9b4f7a"), ("#f2c9c3", RED)


def lay(en, zh, h, c, note=""):
    return (en, zh, h, c[0], c[1], note)


LAYERS = {
    "CV6": ("Qihai (CV6) · 1.5 cun below the umbilicus, midline", "气海 · 脐中下 1.5 寸，前正中线上",
            [lay("Skin", "皮肤", 44, SKIN),
             lay("Subcutaneous: Camper's fascia (fatty), Scarpa's fascia (membranous)", "皮下组织：Camper 筋膜（脂肪层）、Scarpa 筋膜（膜性层）", 52, SUB),
             lay("Linea alba (rectus abdominis on each side)", "白线（两侧为腹直肌）", 48, LIG),
             lay("Transversalis fascia", "腹横筋膜", 48, FASC),
             lay("Extraperitoneal fat", "腹膜外脂肪", 48, SUB),
             lay("Parietal peritoneum; deep: small intestine (textbook)", "壁腹膜；深部为小肠（教材）", 52, HOT, ("Caution", "留意"))],
            "Textbook: perpendicular 1–2 cun.", "教材：直刺 1～2 寸。"),
    "CV3": ("Zhongji (CV3) · 4 cun below the umbilicus, midline", "中极 · 脐中下 4 寸，前正中线上",
            [lay("Skin", "皮肤", 44, SKIN),
             lay("Subcutaneous: Camper's fascia, Scarpa's fascia", "皮下组织：Camper 筋膜、Scarpa 筋膜", 48, SUB),
             lay("Linea alba (pyramidalis and rectus abdominis on each side)", "白线（两侧为锥状肌和腹直肌）", 52, LIG),
             lay("Transversalis fascia", "腹横筋膜", 48, FASC),
             lay("Extraperitoneal fat of the retropubic (prevesical) space", "腹膜外脂肪（属耻骨后间隙，即膀胱前间隙）", 52, SUB),
             lay("(a) Bladder empty: parietal peritoneum, then the peritoneal cavity", "（a）膀胱空虚时：壁腹膜，其后是腹膜腔", 52, DEEP),
             lay("(b) Bladder full: the bladder itself, no peritoneum between", "（b）膀胱充盈时：就是膀胱，中间没有腹膜", 52, HOT, ("Danger", "危险"))],
            "Textbook: perpendicular 1–1.5 cun; not in pregnancy; empty the bladder first.", "教材：直刺 1～1.5 寸，孕妇不宜针，针前排尿。"),
    "SP15": ("Daheng (SP15) · 4 cun lateral to the umbilicus", "大横 · 脐中旁开 4 寸",
             [lay("Skin (T10 dermatome at the umbilical level)", "皮肤（脐平面属 T10 皮节）", 44, SKIN),
              lay("Subcutaneous tissue", "皮下组织", 44, SUB),
              lay("External abdominal oblique", "腹外斜肌", 44, MUS),
              lay("Internal abdominal oblique", "腹内斜肌", 44, MUS),
              lay("Thoraco-abdominal nerves and vessels (textbook: 10th intercostal\nartery, vein and nerve); which nerve lies under SP15 is not given",
                  "胸腹神经和血管（教材：第 10 肋间动、静脉及神经）；哪一条在本穴深面，资料未给出", 72, ("#f7f0d8", "#c69014")),
              lay("Transversus abdominis", "腹横肌", 44, MUS),
              lay("Transversalis fascia; extraperitoneal fat", "腹横筋膜；腹膜外脂肪", 48, FASC),
              lay("Parietal peritoneum; colon nearby (textbook: transverse colon)", "壁腹膜；附近有结肠（教材释名：横结肠）", 52, HOT, ("Caution", "留意"))],
             "Textbook: perpendicular 0.7–1 cun.", "教材：直刺 0.7～1 寸。"),
    "GB25": ("Jingmen (GB25) · below the free end of the 12th rib", "京门 · 第 12 肋游离端下际",
             [lay("Skin", "皮肤", 44, SKIN),
              lay("Subcutaneous tissue", "皮下组织", 44, SUB),
              lay("External abdominal oblique (attached to the 12th rib)", "腹外斜肌（附着于第 12 肋）", 44, MUS),
              lay("Internal abdominal oblique (inserts on ribs 10–12)", "腹内斜肌（止于第 10–12 肋）", 44, MUS),
              lay("Subcostal nerve (T12) and vessels under the 12th rib (textbook: 11th intercostal\nartery, vein and nerve)", "肋下神经（T12）和血管，沿第 12 肋下缘（教材：第 11 肋间动、静脉及神经）", 72, ("#f7f0d8", "#c69014")),
              lay("Transversus abdominis", "腹横肌", 44, MUS),
              lay("Transversalis fascia; extraperitoneal fat", "腹横筋膜；腹膜外脂肪", 48, FASC),
              lay("Parietal peritoneum (paracolic gutter), or the retroperitoneal\nkidney and colon: which lies under the point is not given",
                  "壁腹膜（结肠旁沟）或腹膜后的肾、结肠：本穴深面是哪一种，资料未给出", 72, HOT, ("Danger", "危险"))],
             "Not drawn as a layer: the pleura crosses the 12th rib posteriorly;\nwhether it reaches under GB25 is not given (the rib's length varies).\n"
             "Textbook: oblique 0.5–0.8 cun; “not too deep,\nto avoid injuring the internal organs”.",
             "未画成层次：胸膜在后方越过第 12 肋；是否伸到京门深面资料未给出（第 12 肋长短差异很大）。\n教材：斜刺 0.5～0.8 寸；“刺本穴不可过深，免伤内脏”。"),
}


def f02():
    f = Fig("02", 1300, 1380, "What lies beneath CV6, CV3, SP15 and GB25", "气海、中极、大横、京门深面有什么：层次示意")
    f.bi(38, 104, "Learning reference only, not clinically calibrated. Not to scale; layers only, assembled from the textbook entries and regional anatomy.",
         "仅作学习参照，没有临床校准。不按比例，只表示层次（按教材条目和局部解剖整理）。", 14, RED, weight="400")
    f.bi(38, 142, "Not a needling depth, direction or path; the textbook needling lines are quoted as a record, not as instructions.",
         "不表示进针深度、方向或路径；图中教材的刺灸记载只作文献引用，不是操作指导。", 14, RED, weight="400")
    for (x, y), key in zip(((40, 205), (680, 205), (40, 705), (680, 705)), ("CV6", "CV3", "SP15", "GB25")):
        title_en, title_zh, layers, foot_en, foot_zh = LAYERS[key]
        stack2(f, x, y, 580, title_en, title_zh, layers, foot_en, foot_zh)
    f.save("四穴深面层次示意")


# ------------------------------------------------------------------ 03-06 chapter figures, reused unchanged (DL-03)
CHAPTER_FIGS = [("04-膈与三个裂孔", "03-膈与三个裂孔-章节图"),
                ("05-腹前外侧壁的肌", "04-腹前外侧壁的肌-章节图"),
                ("06-弓状线上下的腹直肌鞘", "05-弓状线上下的腹直肌鞘-章节图"),
                ("12-呼吸与核心圆筒", "06-呼吸与核心圆筒-章节图")]


def build(out_dir):
    set_out(out_dir)
    f01()
    if LAYERS:
        f02()
    for src, dst in CHAPTER_FIGS:
        copy_library_figure("thorax-abdomen", src, out_dir, dst)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent / "资源")
