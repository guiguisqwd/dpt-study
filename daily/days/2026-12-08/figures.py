#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 9 Tuesday 2026-12-08: stress urinary incontinence from assessment to treatment (N-2) and the bony landmarks
of the thoracic cage and the pelvic outlet (O-2), thorax-abdomen chapter. Run via pipeline (figures step) or:
python3 figures.py <out_dir>.

Figure 01 is new: a schematic of how the urethra is supported and closed during a cough (sagittal view, then two
sections across the mid-urethra), after DeLancey's 1994 hammock description. Figures 02-04 are lettered self-test
versions drawn on the chapter's base art (library/thorax-abdomen/figures/tools, read only: the same outlines, stages,
landmark points and schematic shapes as the chapter's figures 01, 03 and 10); only the labels are replaced by letters,
and the panels are stacked so the figures stay about 1000 px wide."""
import pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
sys.path.insert(0, str(REPO / "library" / "thorax-abdomen" / "figures" / "tools"))
import trunkfig as T  # noqa: E402

LET = "#1f5f8b"      # letter tags
LINE = "#8c2f39"     # dashed level and boundary lines
# colours of the soft tissues in figure 01 (the chapter's own colours where it has them)
URE, URE_F = "#a8572a", "#f6e2cc"          # bladder and urethra
VAG, VAG_F = "#b0567a", "#f2d5d9"          # vagina (as in chapter figure 07)
FAS, FAS_F = "#4f666d", "#cfdde0"          # endopelvic fascia and ligaments (as in chapter figure 10)
LA = T.COLOR["pubococcygeus"]               # levator ani
OI, OI_F = "#7a6f60", "#e7dfd2"             # obturator internus (side wall)
REC, REC_F = "#8a6a40", "#e9d3b8"           # rectum and anal canal (as in chapter figure 07)
PUSH = "#444444"                            # pressure arrows


def tagto(f, x, y, txt, to, col=LET):
    """Letter tag at (x, y) with a leader to the figure point `to`."""
    dx, dy = to[0] - x, to[1] - y
    d = max((dx * dx + dy * dy) ** 0.5, 1.0)
    f.leader(x + dx / d * 15, y + dy / d * 15, to[0], to[1], col)
    f.circle(to[0], to[1], 3.4, col, "#fff", 1.2)
    T.tag(f, x, y, txt, col, 14)


def lab(f, x, y, en, zh, col=INK, to=None, anchor="start", size=15):
    """Bilingual label with an optional leader (same drawing as the chapter's label())."""
    T.label(f, x, y, en, zh, col, anchor, size, to=to)


def smooth(f, pts, col, w, fill="none", dash=None, closed=False, op=None):
    d = T.blob(pts) if closed else T.curve(pts)
    f.path(d, col, w, fill, dash=dash, rough=False, op=op)


def tube(f, pts, width, col, fill, lumen=None):
    """A hollow organ in long section: a thick stroke with an outline and an optional lumen line."""
    d = T.curve(pts)
    f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{width + 3}" stroke-linecap="round" stroke-linejoin="round"/>')
    f.raw(f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')
    if lumen:
        f.raw(f'<path d="{d}" fill="none" stroke="{lumen}" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="1 0"/>')


# ------------------------------------------------------------------ 01 how the urethra is closed in a cough (new, schematic)
def f01():
    f = Fig("01", 1000, 1900, "How the urethra stays closed in a cough", "咳嗽时尿道如何保持关闭")
    # Panel A: sagittal section, anterior to the left (standing)
    T.title(f, 500, 118, "A. Side view of the female pelvis, front to the left", "A. 女性盆腔侧面观，前方在左")
    # sacrum and coccyx (a curved bar at the back)
    sac = [(742, 250), (764, 310), (768, 370), (756, 425), (734, 465), (708, 494)]
    f.raw(f'<path d="{T.curve(sac)}" fill="none" stroke="{BONE_E}" stroke-width="34" stroke-linecap="round"/>')
    f.raw(f'<path d="{T.curve(sac)}" fill="none" stroke="{BONE}" stroke-width="30" stroke-linecap="round"/>')
    for k in range(1, 5):  # segment lines
        p, q = sac[k], sac[k + 1]
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        f.leader(mx - 12, my - 6, mx + 12, my + 6, "#b9ae98")
    # levator ani: from the back of the pubis, beside the organs (dashed: off the midline), behind the anorectal
    # junction, then the levator plate to the anococcygeal raphe and coccyx; drawn before the organs so they cover it
    la_side = [(286, 446), (360, 470), (450, 500), (552, 516)]
    la_back = [(552, 516), (610, 508), (668, 498), (708, 494)]
    f.raw(f'<path d="{T.curve(la_side)}" fill="none" stroke="{LA}" stroke-width="12" stroke-opacity=".28" stroke-linecap="butt" stroke-dasharray="16 9"/>')
    f.raw(f'<path d="{T.curve(la_back)}" fill="none" stroke="{LA}" stroke-width="14" stroke-opacity=".6" stroke-linecap="round"/>')
    f.path(T.curve(la_back), LA, 1.4, rough=False)
    # pubic symphysis: a bony bar, lower end further back
    sym = [(208, 300), (232, 286), (262, 330), (290, 420), (284, 452), (258, 446), (228, 368)]
    smooth(f, sym, BONE_E, 1.8, BONE, closed=True)
    # rectum and anal canal
    rec = [(648, 236), (652, 300), (628, 380), (584, 444), (536, 494), (532, 540), (556, 598)]
    tube(f, rec, 34, REC, REC_F)
    # perineal body between the vagina and the anal canal
    smooth(f, [(378, 566), (420, 540), (478, 552), (494, 594), (440, 612), (392, 600)], "#7a6a55", 1.6, "#e6dccb", closed=True)
    # vagina: anterior wall (the support layer) lies against the urethra, the posterior wall faces the rectum
    vag_a = [(334, 560), (340, 500), (350, 440), (372, 394), (410, 362), (458, 342)]
    vag_p = [(364, 566), (370, 506), (382, 450), (404, 408), (440, 382), (486, 364)]
    f.path(T.blob(vag_a + vag_p[::-1], 0.3), VAG, 2, VAG_F, rough=False)
    f.raw(f'<path d="{T.curve([(349, 562), (355, 503), (366, 445), (388, 401), (425, 372), (468, 354)])}" fill="none" stroke="{VAG}" stroke-width="1.4" stroke-dasharray="6 5"/>')
    # bladder, resting on the upper vagina
    bl = [(276, 250), (322, 212), (408, 210), (456, 246), (462, 296), (440, 332), (392, 352), (350, 372), (314, 352), (284, 312)]
    smooth(f, bl, URE, 2, URE_F, closed=True)
    # urethra: from the bladder neck down and forward, its back wall against the front wall of the vagina
    ure = [(340, 370), (336, 430), (330, 490), (322, 552)]
    tube(f, ure, 20, URE, URE_F, lumen=URE)
    # pressure arrows (cough)
    for x in (300, 360, 420):
        f.arrow(f"M{x},160 L{x},204", PUSH, 3)
    f.bi(470, 178, "Cough: pressure in the abdomen rises", "咳嗽：腹内压升高", 15, PUSH, "start", "700")
    # section line across the mid-urethra
    f.path("M298,454 L412,474", LINE, 2.2, dash="8 6", rough=False)
    f.bi(40, 420, "Section shown in B and C", "B、C 的切面", 15, LINE, "start", "700")
    f.leader(234, 430, 296, 452, LINE)
    # labels
    lab(f, 40, 200, "Bladder", "膀胱", URE, to=(292, 236))
    lab(f, 40, 300, "Pubic symphysis", "耻骨联合", INK, to=(232, 322))
    lab(f, 40, 540, "Urethra", "尿道", URE, to=(325, 530))
    lab(f, 498, 292, "Rectum", "直肠", REC, to=(636, 300))
    lab(f, 812, 330, "Sacrum", "骶骨", INK, to=(768, 352))
    lab(f, 812, 470, "Coccyx", "尾骨", INK, to=(714, 488))
    lab(f, 812, 570, "Levator ani", "肛提肌", LA, to=(640, 503))
    lab(f, 70, 660, "Vagina (front wall: part of the support layer)", "阴道（前壁属于支撑层的一部分）", VAG, to=(352, 545))
    lab(f, 420, 660, "Perineal body", "会阴体", "#7a6a55", to=(440, 596))
    lab(f, 640, 660, "Anal canal", "肛管", REC, to=(552, 584))

    # Panels B and C: schematic sections across the mid-urethra, cough push drawn from the top
    def section(cx, cy, weak):
        for sg in (-1, 1):  # side walls: hip bone and obturator internus
            bone = [(cx + sg * 218, cy - 170), (cx + sg * 226, cy - 40), (cx + sg * 214, cy + 120), (cx + sg * 192, cy + 170)]
            f.raw(f'<path d="{T.curve(bone)}" fill="none" stroke="{BONE_E}" stroke-width="26" stroke-linecap="round"/>')
            f.raw(f'<path d="{T.curve(bone)}" fill="none" stroke="{BONE}" stroke-width="22" stroke-linecap="round"/>')
            oi = [(cx + sg * 200, cy - 150), (cx + sg * 172, cy - 120), (cx + sg * 168, cy - 10), (cx + sg * 184, cy + 50),
                  (cx + sg * 204, cy + 30), (cx + sg * 208, cy - 60)]
            smooth(f, oi, OI, 1.5, OI_F, closed=True)
        atfp = {sg: (cx + sg * 168, cy - 30) for sg in (-1, 1)}
        sag = 120 if weak else 26
        vy = cy + sag + 20
        # levator ani: from the side wall below the arch, down and in to the side of the vagina
        for sg in (-1, 1):
            o = [(cx + sg * 182, cy + 16), (cx + sg * 174, cy + 44)]
            i = [(cx + sg * 82, vy - 6), (cx + sg * 74, vy + 18)]
            f.path(T.smooth_band(o, i, 6), LA, 1.5, T.tint(LA), op=0.9)
        # vagina in section (flattened tube) under the urethra
        vg = [(cx - 86, vy), (cx - 40, vy - 16), (cx, vy - 14), (cx + 40, vy - 16), (cx + 86, vy), (cx + 40, vy + 22), (cx, vy + 20), (cx - 40, vy + 22)]
        smooth(f, vg, VAG, 2, VAG_F, closed=True)
        f.path(f"M{cx - 58},{vy + 3} Q{cx},{vy - 4} {cx + 58},{vy + 3}", VAG, 1.4, rough=False)
        # support layer: front wall of the vagina continued sideways as endopelvic fascia to the arcus tendineus fasciae pelvis
        hm = [atfp[-1], (cx - 110, cy - 4 + sag * 0.45), (cx - 60, cy + sag * 0.85), (cx, cy + sag), (cx + 60, cy + sag * 0.85),
              (cx + 110, cy - 4 + sag * 0.45), atfp[1]]
        f.raw(f'<path d="{T.curve(hm)}" fill="none" stroke="{FAS}" stroke-width="13" stroke-linecap="round"/>')
        f.raw(f'<path d="{T.curve(hm)}" fill="none" stroke="{FAS_F}" stroke-width="9" stroke-linecap="round"' + (' stroke-dasharray="10 7"' if weak else '') + '/>')
        for sg in (-1, 1):
            f.raw(f'<ellipse cx="{atfp[sg][0]:.1f}" cy="{atfp[sg][1]:.1f}" rx="11" ry="8" fill="{FAS}" stroke="#fff" stroke-width="1.5"/>')
        # urethra resting on the support layer
        uy = cy + sag - 30
        if weak:
            f.raw(f'<circle cx="{cx}" cy="{uy - 2}" r="30" fill="{URE_F}" stroke="{URE}" stroke-width="2.4"/>')
            f.raw(f'<circle cx="{cx}" cy="{uy - 2}" r="9" fill="#fff" stroke="{URE}" stroke-width="1.6"/>')
        else:
            f.raw(f'<ellipse cx="{cx}" cy="{uy + 6}" rx="40" ry="20" fill="{URE_F}" stroke="{URE}" stroke-width="2.4"/>')
            f.path(f"M{cx - 16},{uy + 6} L{cx + 16},{uy + 6}", URE, 2.2, rough=False)
        for dx in (-34, 0, 34):  # pressure from above
            f.arrow(f"M{cx + dx},{cy - 160} L{cx + dx},{uy - (16 if not weak else 40)}", PUSH, 2.6)
        return uy, atfp, vy

    cx = 270
    # B: firm support
    T.title(f, 500, 740, "B. Firm support: schematic section across the mid-urethra (the push of the cough drawn from the top)", "B. 支撑牢固：经尿道中段的示意切面（咳嗽的压力画在上方）", 17)
    cy = 990
    uy, at, vy = section(cx, cy, False)
    R = 560
    lab(f, R, 820, "Obturator internus (side wall)", "闭孔内肌（盆侧壁）", OI, to=(cx + 186, cy - 90))
    lab(f, R, 890, "Tendinous arch of pelvic fascia", "盆筋膜腱弓", FAS, to=(at[1][0] + 10, at[1][1]))
    lab(f, R, 960, "Urethra squeezed shut", "尿道被压扁、关闭", URE, to=(cx + 40, uy + 6))
    lab(f, R, 1030, "Endopelvic fascia (part of the support layer)", "盆内筋膜（支撑层的一部分）", FAS, to=(cx + 110, cy + 9))
    lab(f, R, 1100, "Levator ani", "肛提肌", LA, to=(cx + 130, cy + 40))
    lab(f, R, 1170, "Vagina (front wall: part of the support layer)", "阴道（前壁属于支撑层的一部分）", VAG, to=(cx + 84, vy + 2))
    # C: weak support
    T.title(f, 500, 1250, "C. Weak support: the same section", "C. 支撑薄弱：同一切面", 17)
    cy = 1500
    uy, at, vy = section(cx, cy, True)
    f.path(T.curve([at[-1], (cx - 110, cy + 8), (cx, cy + 26), (cx + 110, cy + 8), at[1]]), FAS, 1.6, dash="4 6", rough=False)
    lab(f, R, 1380, "Dashed: where firm support would be", "虚线：支撑牢固时的位置", FAS, to=(cx + 110, cy + 8))
    lab(f, R, 1450, "Urethra pushed down, less well compressed", "尿道被推低，压得不紧", URE, to=(cx + 30, uy - 2))
    lab(f, R, 1520, "Stretched support layer: less firm backing", "支撑层被拉松：后面的“垫板”不够坚实", FAS, to=(cx + 92, cy + 90))
    lab(f, R, 1590, "Vagina (front wall: part of the support layer)", "阴道（前壁属于支撑层的一部分）", VAG, to=(cx + 84, vy + 2))
    T.note(f, 40, 1720, ["After DeLancey 1994 (the hammock hypothesis; abstract only). Sizes and layers are simplified. The uterus is not drawn.",
                         "In A, the part of levator ani beside the organs lies off the midline and is drawn dashed;",
                         "the solid band behind the anorectal junction, running to the coccyx, is where the two sides meet in the midline."],
           ["参照 DeLancey 1994（吊床假说；只读到摘要）绘制。大小与层次均经简化。未画子宫。",
            "A 图中，肛提肌在器官两侧的部分不在正中面上，以虚线表示；",
            "肛管直肠连接处后方、走向尾骨的实线带，是两侧在正中线会合的部分。"])
    f.save("咳嗽时尿道如何保持关闭")


# ------------------------------------------------------------------ 02 lettered thoracic cage (chapter figure 01)
def f02():
    f = Fig("02", 1000, 1760, "Self-test: landmarks of the thoracic cage", "自测：胸廓的骨性标志")
    K = 1800
    a = T.Stage(f, "ant", 0.0, -1.25, 500, 545, K)
    a.cage(); T.cartilages(a, w=10)
    a.bones(("manubrium", "sternum-body", "xiphoid"))
    T.title(f, 500, 128, "Anterior view", "前面观")
    m = lambda p: [-p[0], p[1], p[2]]   # the same point on the left side (figure right)
    for txt, (x, y), to in (("A", (90, 190), a.at("jugular-notch")),
                            ("B", (90, 280), a.P([0.008, 1.38, 0.05])),
                            ("C", (910, 300), a.P([0.012, 1.3589, 0.09])),
                            ("D", (90, 420), a.P([0.006, 1.30, 0.1])),
                            ("E", (90, 600), a.P([0.0, 1.232, 0.1])),
                            ("F", (910, 440), a.P(m(T.cartilage_line(4)[5]))),
                            ("G", (910, 700), a.P(m(T.cartilage_line(9)[4]))),
                            ("H", (910, 860), a.P(m(T.LM["rib11-end"])))):
        tagto(f, x, y, txt, to)
    b = T.Stage(f, "lat", 0.0, -1.25, 470, 1320, 1500)
    b.cage(sides=("",)); T.cartilages(b, sides=(1,), w=9)
    b.bones(("manubrium", "sternum-body", "xiphoid"))
    T.title(f, 500, 945, "Right lateral view (front to the right)", "右侧面观（前方在右）")
    p1, p2 = b.at("sternal-angle"), b.P([0, 1.3589, -0.042])
    f.path(f"M{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}", LINE, 1.8, dash="8 6", rough=False)
    tagto(f, 840, 1140, "C", p1)
    tagto(f, 120, 1100, "I", p2)
    T.note(f, 40, 1640, ["The pale blue bars are drawn in schematically (the model lacks them).",
                         "C is the same landmark in both views; the dashed line runs straight back from it."],
           ["浅蓝色条为示意补画（模型里没有）。", "两幅图中的 C 是同一个标志；虚线从它水平向后。"])
    f.save("胸廓骨性标志-看图标注")


# ------------------------------------------------------------------ 03 lettered intercostal space (chapter figure 03, panel B)
def f03():
    f = Fig("03", 820, 900, "Self-test: a vertical section through one intercostal space", "自测：一个肋间隙的纵切面")
    EI, II, IM = (T.COLOR[k] for k in ("external-intercostals", "internal-intercostals", "innermost-intercostals"))
    VEIN, ART = "#3f6fb0", "#c0392b"   # the chapter's vein and artery colours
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
    for yy, col in ((398, VEIN), (426, ART), (454, T.NERVE)):   # the bundle, without its V / A / N letters
        f.circle(cx + 27, Y(yy), 11, col, "#fff", 2)
    for yy, col in ((606, T.NERVE), (620, ART)):
        f.circle(cx + 27, Y(yy), 5, col, "#fff", 1.5)
    f.arrow(f"M{cx - 330},{Y(585)} L{cx - 60},{Y(630)}", "#444", 2.2, dash="7 5")
    for txt, (x, yy), to in (("J", (640, Y(300)), (cx + 30, Y(372))),
                             ("K", (640, Y(380)), (cx + 38, Y(398))),
                             ("L", (640, Y(450)), (cx + 38, Y(426))),
                             ("M", (640, Y(520)), (cx + 38, Y(454))),
                             ("P", (640, Y(600)), (cx + 56, Y(520))),
                             ("Q", (640, Y(680)), (cx + 88, Y(690))),
                             ("N", (150, Y(420)), (cx - 30, Y(440))),
                             ("O", (150, Y(500)), (cx + 4, Y(500)))):
        tagto(f, x, yy, txt, to)
    tagto(f, 70, Y(540), "R", (cx - 330, Y(585)))
    T.note(f, 40, 770, ["R is the path of a needle or chest drain."],
           ["R 是穿刺针或胸腔引流管进入的路径。"])
    f.save("肋间隙纵切面-看图标注")


# ------------------------------------------------------------------ 04 lettered pelvic outlet (chapter figures 10 and 14)
def f04():
    f = Fig("04", 1000, 1560, "Self-test: landmarks around the pelvic outlet", "自测：骨盆下口周围的标志")
    T.title(f, 500, 128, "A. Posterior view, with the two ligaments drawn in", "A. 后面观，示意画出两条韧带")
    s = T.Stage(f, "post", 0.0, -0.9, 500, 470, 2700)
    s.bones(("hip-bone", "hip-bone-left", "sacrum", "coccyx"))
    P = lambda x, y: s.P([x, y, -0.05])
    for sgn in (1, -1):   # the chapter's schematic ligaments; the sacrotuberous drawn last because it lies behind (nearer the viewer)
        f.path(T.smooth_band([P(0.022 * sgn, 0.884), P(0.012 * sgn, 0.852)], [P(0.046 * sgn, 0.87), P(0.044 * sgn, 0.861)]), "#5b4a7a", 1.4, "#d9d0e6", op=0.92)
        f.path(T.smooth_band([P(0.03 * sgn, 0.915), P(0.016 * sgn, 0.868)], [P(0.05 * sgn, 0.805), P(0.038 * sgn, 0.8)]), "#4f666d", 1.4, "#cfdde0", op=0.55)
    for txt, (x, y), to in (("S", (70, 480), P(0.024, 0.868)),
                            ("T", (70, 630), s.P(T.mirror(T.LM["ischial-spine"]))),
                            ("U", (70, 360), P(0.05, 0.895)),
                            ("V", (930, 600), P(-0.042, 0.812)),
                            ("W", (930, 720), s.at("ischial-tuberosity")),
                            ("X", (503, 770), s.at("coccyx-tip"))):
        tagto(f, x, y, txt, to)
    T.title(f, 500, 830, "B. The outlet from below (front at the top)", "B. 从下方看骨盆下口（前方在上）")
    i = T.Stage(f, "inf", 0.0, 0.02, 500, 1080, 2800)
    for sid in T.OUTLINES["inf-low"]:
        i.shape(sid, BONE_E, BONE, 1.4, layer="inf-low")
    Q = lambda x, z: i.P([x, 0.82, z])
    for sgn in (1, -1):   # sacrotuberous ligament from the side of the sacrum and coccyx to the ischial tuberosity (schematic)
        f.path(T.smooth_band([Q(0.012 * sgn, -0.083), Q(0.024 * sgn, -0.076)], [Q(0.046 * sgn, -0.036), Q(0.036 * sgn, -0.034)]), "#4f666d", 1.4, "#cfdde0", op=0.75)
    ps, ct = i.at("pubic-symphysis-low"), i.at("coccyx-tip")
    it_r, it_l = i.at("ischial-tuberosity"), i.P(T.mirror(T.LM["ischial-tuberosity"]))
    f.path(f"M{ps[0]:.1f},{ps[1]:.1f} L{it_r[0]:.1f},{it_r[1]:.1f} L{ct[0]:.1f},{ct[1]:.1f} L{it_l[0]:.1f},{it_l[1]:.1f} Z", LINE, 1.8, dash="9 6", rough=False)
    f.path(f"M{it_r[0]:.1f},{it_r[1]:.1f} L{it_l[0]:.1f},{it_l[1]:.1f}", LINE, 2.2, rough=False)
    T.tag(f, 500, (it_r[1] + ps[1]) / 2 + 18, "1", LINE, 13)
    T.tag(f, 500, (it_r[1] + ct[1]) / 2 + 4, "2", LINE, 13)
    for txt, (x, y), to in (("Z", (760, 900), ps),
                            ("Y", (240, 920), Q(-0.017, 0.006)),
                            ("W", (130, 1140), it_r),
                            ("W", (870, 1140), it_l),
                            ("X", (760, 1330), ct),
                            ("V", (240, 1330), Q(-0.03, -0.058))):
        tagto(f, x, y, txt, to)
    T.note(f, 40, 1420, ["The same letter marks the same landmark in A and B. The dashed outline joins the outlet landmarks;",
                         "1 and 2 are the two triangles on either side of the line between W and W."],
           ["A、B 两图中相同的字母是同一个标志。虚线连起下口的各标志；", "1 和 2 是 W–W 连线前后的两个三角。"])
    f.save("骨盆下口标志-看图标注")


def build(out_dir):
    set_out(out_dir)
    f01()
    f02()
    f03()
    f04()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
