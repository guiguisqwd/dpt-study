#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 9 Wednesday 2026-12-09: a postpartum diastasis recti case (N-4) and the intercostal and pudendal nerves (O-4),
thorax-abdomen chapter. Run via pipeline (figures step) or: python3 figures.py <out_dir>.

Figures 01 (the gap between the two recti and how it is measured) and 02 (case timeline) are new schematics.
Figures 03 and 04 are the chapter's figures 08 and 09, copied unchanged (DL-03). Figure 05 is new: the pudendal nerve
drawn on the chapter's base art (library/thorax-abdomen/figures/tools, read only) in a right side view, where the
greater and lesser sciatic foramina show as notches of the hip bone; the chapter's figure 10 shows the course from
behind."""
import pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
from engine.figlib.library import copy_library_figure  # noqa: E402
sys.path.insert(0, str(REPO / "library" / "thorax-abdomen" / "figures" / "tools"))
import trunkfig as T  # noqa: E402

TRAP = "#b3261e"                         # places where a nerve can be compressed
LIG, LIG_F = "#4f666d", "#cfdde0"        # sacrotuberous ligament (as in chapter figure 10)
SSP, SSP_F = "#5b4a7a", "#d9d0e6"        # sacrospinous ligament (as in chapter figure 10)
PIR, PIR_F = "#7a6f60", "#e7dfd2"        # piriformis (as in chapter figure 10)
NV = T.NERVE                             # nerves gold (AN-11)
LINE_C = "#8c2f39"                       # measuring levels
CAL = "#1f5f8b"                          # calipers / ultrasound level


def lab(f, x, y, en, zh, col=INK, to=None, anchor="start", size=15):
    T.label(f, x, y, en, zh, col, anchor, size, to=to)


def refoot(p, en, zh):
    """Replace the engine's default footer ('Schematic; pathway and layers are simplified.') with a figure's own."""
    svg = p.read_text(encoding="utf-8")
    svg = svg.replace("Schematic; pathway and layers are simplified.", en).replace("解剖示意；走行与层次经过简化。", zh)
    p.write_text(svg, encoding="utf-8")
    return p


def trap(f, x, y, n, side=1):
    """Numbered red ring: a place where the nerve can be compressed (number badge to the right, or left if side=-1)."""
    f.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="none" stroke="{TRAP}" stroke-width="3"/>')
    bx = x + 19 * side
    f.circle(bx, y - 17, 11, TRAP, "#fff", 2)
    f.text(bx, y - 12.5, str(n), 13, "#fff", "middle", "700")


RA = T.COLOR["rectus-abdominis"]
EO, IO, TA = T.COLOR["external-oblique"], T.COLOR["internal-oblique"], T.COLOR["transversus-abdominis"]
APO, APO_E = "#f3efe4", "#8a8577"        # aponeurosis, rectus sheath and linea alba
SKIN, SKIN_E = "#f7efe2", "#b7ab95"
FING, FING_E = "#f3d9c4", "#9b6b4e"      # fingertips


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


def section(f, cx, cy, gap, thick, la_path=None, scale=1.0):
    """Schematic cross-section of the front abdominal wall above the arcuate line (front at the top).
    gap: linea alba width; thick: rectus thickness; la_path: points of a linea alba pulled out of line."""
    s = scale
    rw = 92 * s
    for sg in (-1, 1):
        x_in = cx + sg * gap / 2
        x_out = x_in + sg * rw
        pts = [(x_in, cy), (x_in + sg * rw * 0.18, cy - thick / 2), (x_in + sg * rw * 0.6, cy - thick / 2 - 2),
               (x_out, cy - 4), (x_in + sg * rw * 0.6, cy + thick / 2 + 2), (x_in + sg * rw * 0.18, cy + thick / 2)]
        f.path(T.blob(pts, 0.35), RA, 1.6, T.tint(RA, 0.66), rough=False)
        # rectus sheath in front of and behind the muscle, meeting at the linea alba and at the lateral edge
        for sv in (-1, 1):
            f.path(T.curve([(x_in - sg * 2, cy + sv * 3), (x_in + sg * rw * 0.2, cy + sv * (thick / 2 + 6)),
                            (x_in + sg * rw * 0.62, cy + sv * (thick / 2 + 8)), (x_out + sg * 8, cy - 2 + sv * 4)]), APO_E, 1.3, rough=False)
        # the three flat muscles lateral to the sheath: external oblique outermost, transversus abdominis deepest
        x0 = x_out + sg * 8
        for k, (col, off) in enumerate(((EO, -13), (IO, 0), (TA, 13))):
            yy = cy - 2 + off
            band = [(x0 + sg * (22 + 8 * k), yy - 4), (x0 + sg * 118 * s, yy - 6 - k), (x0 + sg * 118 * s, yy + 6 + k), (x0 + sg * (22 + 8 * k), yy + 4)]
            f.path(T.blob(band, 0.2), col, 1.3, T.tint(col, 0.6), rough=False)
            f.path(T.curve([(x0, cy - 2), (x0 + sg * (22 + 8 * k), yy)]), col, 1.0, rough=False)
    if la_path:
        f.path(T.curve(la_path), APO_E, 5, rough=False)
        f.path(T.curve(la_path), APO, 2.6, rough=False)
    else:
        f.raw(f'<rect x="{cx - gap / 2 - 1:.1f}" y="{cy - 3:.1f}" width="{gap + 2:.1f}" height="6" fill="{APO}" stroke="{APO_E}" stroke-width="1.2"/>')
    f.path(T.curve([(cx - 225, cy - 38), (cx, cy - 44), (cx + 225, cy - 38)]), SKIN_E, 1.4, dash="2 5", rough=False)


# ------------------------------------------------------------------ 01 the two recti and the gap (new)
def f01():
    f = Fig("01", 1000, 1430, "The linea alba between the two recti, and where the gap is measured",
            "两侧腹直肌之间的白线，以及间距在哪里测量")
    DY = 30
    cm = 22.0
    T.title(f, 500, 112, "A. Front of the abdominal wall (schematic)", "A. 腹前壁前面观（示意）", 17)
    typ = [12, 16, 22, 22, 15, 10, 7]
    dra = [16, 40, 54, 64, 26, 14, 8]
    umb = 487 + DY
    up, dn, y3 = umb - 4.5 * cm, umb + 4.5 * cm, umb - 3 * cm
    front(f, 250, typ, "Typical width", "通常宽度", dy=DY)
    front(f, 640, dra, "Diastasis: wider, thinner linea alba", "腹直肌分离：白线变宽变薄", dy=DY,
          fingers={up: 2, umb: 2.5, dn: 1})
    for y in (up, umb, dn):
        f.path(f"M520,{y:.1f} L795,{y:.1f}", LINE_C, 1.4, dash="7 5", rough=False)
    # calipers across the gap 3 cm above the umbilicus
    g3 = 48
    f.path(f"M{640 - g3 / 2:.1f},{y3:.1f} L{640 + g3 / 2:.1f},{y3:.1f}", CAL, 2.4, rough=False)
    for x in (640 - g3 / 2, 640 + g3 / 2):
        f.path(f"M{x:.1f},{y3 - 9:.1f} L{x:.1f},{y3 + 9:.1f}", CAL, 2.4, rough=False)
    f.path(f"M{640 + g3 / 2 + 4:.1f},{y3:.1f} L795,{y3:.1f}", CAL, 1.2, dash="3 4", rough=False)
    f.bi(804, up - 24, "4.5 cm above", "脐上 4.5 cm", 13, LINE_C, "start", "700")
    f.text(804, y3 + 5, "3 cm above: calipers", 13, CAL, "start", "700")
    f.text(804, y3 + 22, "or ultrasound", 13, CAL, "start", "700")
    f.text(804, y3 + 39, "脐上 3 cm：卡尺或超声", 11, ZH, "start", "400", "zh-CN")
    f.bi(804, umb + 5, "Umbilicus", "脐", 13, LINE_C, "start", "700")
    f.bi(804, dn + 5, "4.5 cm below", "脐下 4.5 cm", 13, LINE_C, "start", "700")
    lab(f, 30, 232, "Costal margin", "肋弓", INK, to=(150, 290))
    lab(f, 30, 360, "Rectus abdominis", "腹直肌", RA, to=(195, 390))
    lab(f, 30, 470, "Umbilicus", "脐", INK, to=(244, umb))
    lab(f, 30, 590, "Linea alba", "白线", APO_E, to=(248, 570))
    f.bi(520, 760, "Fingertips: the case's finger widths (2, 2.5, 1)", "指尖：本例测得的指宽（2、2.5、1）", 13, FING_E, "start", "700")
    # Panel B
    T.title(f, 500, 830, "B. Cross-section above the umbilicus, front at the top", "B. 脐上横断面，前方在上", 17)
    section(f, 255, 950, 18, 40, scale=0.9)
    section(f, 745, 950, 58, 32, scale=0.9)
    f.bi(255, 872, "Typical", "通常", 14, INK, "middle", "700")
    f.bi(745, 872, "Diastasis", "腹直肌分离", 14, INK, "middle", "700")
    lab(f, 40, 1030, "Rectus sheath", "腹直肌鞘", APO_E, to=(190, 926))
    lab(f, 290, 1030, "Linea alba", "白线", APO_E, to=(255, 953))
    # the three flat-muscle bands: a tag at the end of each band of the diastasis section, spelled out in a key
    for col, off, tag in ((EO, -13, "EO"), (IO, 0, "IO"), (TA, 13, "TA")):
        f.text(944, 950 - 2 + off + 4, tag, 11, INK, "middle", "700")
    f.text(420, 1030, "EO external oblique, IO internal oblique,", 14, INK, "start", "700")
    f.text(420, 1048, "TA transversus abdominis (outermost to deepest)", 14, INK, "start", "700")
    f.text(420, 1068, "EO 腹外斜肌、IO 腹内斜肌、TA 腹横肌（由浅入深）", 13, ZH, "start", "400", "zh-CN")
    # Panel C
    T.title(f, 500, 1120, "C. Diastasis during a curl-up (after Lee and Hodges 2016)", "C. 腹直肌分离者卷腹时（据 Lee 和 Hodges 2016）", 17)
    cyc = 1250
    wav = [(255 - 18, cyc), (255 - 9, cyc - 9), (255, cyc), (255 + 9, cyc + 9), (255 + 18, cyc)]
    section(f, 255, cyc, 36, 32, la_path=wav, scale=0.9)
    section(f, 745, cyc, 50, 32, scale=0.9)
    f.bi(255, 1172, "Curl-up straight away", "直接卷腹", 14, INK, "middle", "700")
    f.bi(745, 1172, "Draw in gently first, then curl up", "先轻轻收腹，再卷腹", 14, INK, "middle", "700")
    T.note(f, 40, 1318, ["The gap narrows more; the linea alba bends."], ["间距缩得更多；白线被拉弯。"], INK, 14)
    T.note(f, 530, 1318, ["The gap narrows less; the linea alba stays straighter."], ["间距缩得较少；白线更接近直线。"], INK, 14)
    return refoot(f.save("腹直肌之间的白线与测量位置"),
                  "Schematic: widths are not to scale; the tendinous intersections and the arcuate line are not drawn.",
                  "示意图：宽度不按比例；腱划和弓状线未画出。")


# ------------------------------------------------------------------ 02 the case on a timeline of weeks after the birth (new)
# 1000 px wide so that the page shows the labels near full size (a wider figure is scaled down on the page).
AMBER = "#b8730f"
XB, S = 80, 11                           # week -20 at XB; S px per week


def wx(week):
    return XB + (week + 20) * S


def lines(f, x, y, rows, gap=20):
    """rows: (text, size, colour, weight, lang); one line each, top to bottom."""
    for k, (t, size, col, weight, lang) in enumerate(rows):
        f.text(x, y + k * gap, t, size, col, "start", weight, lang)


def en(t, size=15, weight="400", col=INK):
    return (t, size, col, weight, "en")


def zh(t, size=14, col=ZH):
    return (t, size, col, "400", "zh-CN")


def rich(f, x, y, bold, rest, size=15, col=INK, lang="en"):
    """One line: a bold lead-in followed by plain text."""
    f.raw(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" lang="{lang}">'
          f'<tspan font-weight="700">{esc(bold)}</tspan>{esc(rest)}</text>')


def f02():
    f = Fig("02", 1000, 1360, "Teaching case: visits and time points from the sources",
            "教学案例：各次就诊与来源给出的时间节点")
    # the visits, numbered as on the axis below
    visits = [
        (8, GREY, "8 weeks · GP check: ", "she mentions a ridge down her tummy; the GP refers her to physiotherapy (NICE NG194).",
         "8 周 · 全科医生产后检查：", "她提到肚子中线有一道隆起；医生转介物理治疗（NICE NG194）。"),
        (10, GOLD, "10 weeks · first physio visit: ", "diastasis, mild by finger widths; leaks on sneezing. Explain; pelvic floor",
         "10 周 · 首次物理治疗：", "腹直肌分离（按指宽属轻度）；打喷嚏漏尿。解释；盆底和分级腹肌训练。"),
        (18, BLUE, "18 weeks · review: ", "no leaks for 3 weeks; load and impact tests passed (Goom 2019); starts walk–run.",
         "18 周 · 复查：", "3 周没有漏尿；负荷与冲击测试通过（Goom 2019）；开始走跑交替。"),
        (26, AMBER, "26 weeks · review (note 2): ", "runs 25 min three times a week; no doming. Asks about surgery:",
         "26 周 · 复查（第 2 份记录）：", "每周跑 3 次、每次 25 分钟；不再隆起。问手术：现在不做，她还打算再生。"),
        (52, PURP, "52 weeks · planned review: ", "sooner if a lump appears at the belly button, the leaks come back,",
         "52 周 · 计划复查：", "如脐部出现肿块、漏尿复发，或疼痛影响活动，就提前。"),
    ]
    more = {10: "and graded abdominal training.", 26: "not now, she plans another baby.", 52: "or pain limits her."}
    y = 124
    for k, (w, col, b_en, t_en, b_zh, t_zh) in enumerate(visits, 1):
        f.circle(44, y - 5, 13, col, "#fff", 2)
        f.text(44, y, str(k), 14, "#fff", "middle", "700")
        rich(f, 68, y, b_en, t_en)
        dy = 20
        if w in more:
            f.text(68, y + dy, more[w], 15, INK, "start", "400", "en")
            dy += 20
        rich(f, 68, y + dy, b_zh, t_zh, 14, ZH, "zh-CN")
        y += dy + 34
    # the axis: pregnancy, birth, the visits (numbered), ticks
    AX = y + 26
    f.raw(f'<rect x="{wx(-20)}" y="{AX - 14}" width="{wx(0) - wx(-20)}" height="28" rx="6" fill="#f1ece2"/>')
    f.text(wx(-10), AX + 30, "Pregnancy 孕期", 14, GREY, "middle", "700")
    f.path(f"M{wx(-20)},{AX} L{wx(57)},{AX}", INK, 2.4, rough=False)
    for w, t in ((0, "Birth 出生"), (6, "6 wk"), (13, "3 mo"), (26, "6 mo"), (39, "9 mo"), (52, "12 mo")):
        f.leader(wx(w), AX - 6, wx(w), AX + 6, INK)
        f.text(wx(w), AX + 30, t, 14, INK, "middle", "700")
    for w, z in ((6, "6 周"), (13, "3 个月"), (26, "6 个月"), (39, "9 个月"), (52, "12 个月")):
        f.text(wx(w), AX + 46, z, 12, ZH, "middle", "400", "zh-CN")
    f.text(wx(57) + 6, AX + 5, "weeks", 13, INK, "start", "700")
    f.text(wx(57) + 6, AX + 22, "产后周数", 12, ZH, "start", "400", "zh-CN")
    f.circle(wx(0), AX, 6, INK)
    for k, (w, col, *_rest) in enumerate(visits, 1):
        f.circle(wx(w), AX - 18 if k == 2 else AX, 10, col, "#fff", 2)
        f.text(wx(w), (AX - 18 if k == 2 else AX) + 4.5, str(k), 12, "#fff", "middle", "700")
    f.leader(wx(10), AX - 8, wx(10), AX - 2, GOLD)
    # band A: how common a diastasis is in first-time mothers (Sperstad 2016)
    y0 = AX + 84
    rich(f, 30, y0, "First-time mothers with a diastasis ", "(≥2 finger widths; Sperstad 2016, 300 first-time mothers)")
    f.text(30, y0 + 20, "初产妇中有腹直肌分离的比例（≥2 指宽；Sperstad 2016，300 名初产妇）", 14, ZH, "start", "400", "zh-CN")
    base = y0 + 236
    for w, pct, t_en, t_zh in ((-19, 33.1, "Week 21 of pregnancy", "孕 21 周"), (6, 60.0, "", ""), (26, 45.5, "", ""), (52, 32.6, "", "")):
        h = pct * 1.9
        f.raw(f'<rect x="{wx(w) - 12}" y="{base - h:.1f}" width="24" height="{h:.1f}" rx="3" fill="{T.tint(RA, 0.55)}" stroke="{RA}" stroke-width="1.4"/>')
        f.text(wx(w) + {-19: 6, 6: -6}.get(w, 0), base - h - 8, f"{pct:.1f}%", 15, RA, "middle", "700")
        if t_en:
            f.text(wx(w) + 20, base - 4, t_en, 13, INK, "start", "600")
            f.text(wx(w) + 20, base + 13, t_zh, 12, ZH, "start", "400", "zh-CN")
    f.path(f"M{wx(-20)},{base} L{wx(57)},{base}", GREY, 1.2, rough=False)
    # the NHS patient page's claim, for contrast
    f.leader(wx(8), base, wx(8), y0 + 44, GREY, dash="4 4")
    lines(f, wx(8) + 10, y0 + 56, [en("NHS patient page: the gap “will usually go back", 14, "600"),
                                   en("to normal by the time your baby is 8 weeks old”", 14, "600"),
                                   zh("NHS 患者页：间距“通常在宝宝 8 周大时恢复正常”", 13)], 19)
    # band B: return to running (Goom 2019)
    y1 = base + 44
    lines(f, 30, y1 + 20, [en("Return to running", 15, "700"), en("(Goom 2019, expert"), en("consensus)"),
                           zh("恢复跑步（Goom 2019，"), zh("专家共识）")], 19)
    f.raw(f'<rect x="{wx(0)}" y="{y1}" width="{wx(13) - wx(0)}" height="92" rx="8" fill="#e3f0ee" stroke="{TEAL}" stroke-width="1.6"/>')
    lines(f, wx(0) + 10, y1 + 24, [en("Low impact", 14, "700"), en("only", 14, "700"), zh("只做低冲击运动", 13)], 19)
    f.raw(f'<rect x="{wx(13)}" y="{y1}" width="{wx(26) - wx(13)}" height="92" rx="8" fill="#fdf3e4" stroke="{AMBER}" stroke-width="1.6"/>')
    lines(f, wx(13) + 10, y1 + 24, [en("Running from", 14, "700"), en("3–6 months,", 14, "700"), en("at the earliest", 14, "700"),
                                    zh("最早 3–6 个月开始跑", 12)], 18)
    lines(f, wx(26) + 14, y1 + 20, [en("Only without pelvic floor symptoms, with any", 14),
                                    en("diastasis functional, and after the load and", 14),
                                    en("impact tests (walking, hopping, bounding)", 14),
                                    zh("前提：没有盆底症状；如有腹直肌分离须属功能性；", 13),
                                    zh("并通过负荷与冲击测试（走、单脚跳、跨步跳）", 13)], 18)
    # band C: surgery, only if still a problem
    y2 = y1 + 130
    lines(f, 30, y2 + 16, [en("Surgery, only if it is", 15, "700"), en("still a problem", 15, "700"), en("(see the text)", 15, "700"),
                           zh("手术：只在仍有问题时"), zh("考虑（见正文）")], 19)
    lines(f, wx(0), y2 + 16, [en("Jessen 2019: surgery can be considered 6–12 months after the birth,", 14),
                              en("but better to wait at least 1 year if possible", 14),
                              en("Swedish guideline (Carlstedt 2021): at least 2 years after the last birth,", 14),
                              en("after 6 months of core training, and no further pregnancy planned", 14),
                              zh("Jessen 2019：产后 6–12 个月可考虑；如可能，最好至少等 1 年", 13),
                              zh("瑞典指南（Carlstedt 2021）：末次分娩后至少 2 年、先做 6 个月核心训练、", 13),
                              zh("不再计划怀孕", 13)], 18)
    f.raw(f'<rect x="{wx(52)}" y="{y2}" width="{985 - wx(52)}" height="58" rx="8" fill="#f4f0f9" stroke="{PURP}" stroke-width="1.6"/>')
    f.bi(wx(52) + 10, y2 + 24, "≥ 1 year", "产后 ≥ 1 年", 14, INK, "start", "700")
    f.arrow(f"M{wx(57)},{y2 + 76} L{985},{y2 + 76}", PURP, 2.4, rough=False)
    f.text(985, y2 + 98, "≥ 2 years (off the scale) →", 13, PURP, "end", "700")
    f.text(985, y2 + 114, "≥ 2 年（超出本轴）", 12, ZH, "end", "400", "zh-CN")
    # at any time
    y3 = y2 + 150
    f.box(30, y3, 940, 172, RED, "#fbefed", sw=1.8)
    f.bi(46, y3 + 28, "At any time · get it checked", "任何时候都要就医检查", 16, INK, "start", "700")
    items = [("a new lump at or near the belly button (a hernia can occur with a diastasis; StatPearls)",
              "脐部或附近新出现的肿块（疝可以与腹直肌分离并存；StatPearls）"),
             ("heaviness or dragging in the pelvis (Goom 2019)", "盆腔沉重或下坠感（Goom 2019）"),
             ("ongoing or increased blood loss beyond 8 weeks after the birth that is not linked to periods (Goom 2019)",
              "产后 8 周以后仍在出血或出血增多、且与月经无关（Goom 2019）")]
    for k, (e, z) in enumerate(items):
        yy = y3 + 74 + k * 34
        f.circle(52, yy - 5, 3, RED, RED, 0)
        f.bi(62, yy, e, z, 15, INK, "start", "400", gap=17, zsize=13)
    return refoot(f.save("案例时间线与来源中的时间节点"),
                  "Teaching case, not a real patient; time points from the sources named.",
                  "教学案例，不是真实病人；时间点取自图中注明的来源。")


# ------------------------------------------------------------------ 05 pudendal nerve, right side view (new)
def f05():
    f = Fig("05", 1000, 1540, "Pudendal nerve (S2–S4) from the right side", "从右侧看阴部神经（S2–S4）")
    K = 4300
    FX, FY = 600, 452
    k = K / 5200

    def Q(xt, yt):
        """Point given in the 5200 px-per-metre layout frame (the model's right side view, anterior to the right)."""
        return (FX + (xt - 520) * k, FY + (yt - 440) * k)

    s = T.Stage(f, "lat", -0.02, -0.88, FX, FY, K)
    T.clip_begin(f, 150, 150, 820, 760)
    s.bones(("sacrum", "coccyx"))
    s.bones(("hip-bone",))
    # S2–S4 anterior rami: inside the pelvis, on the inner side of the hip bone (dashed)
    for p in ((372, 196), (330, 268), (300, 336)):
        T.nerve(f, [Q(*p), Q(p[0] - 6, (p[1] + 440) / 2 + 18), Q(334, 446)], 2.6, dash="7 5", smooth=True)
    # sacrotuberous ligament: back of the sacrum and coccyx to the ischial tuberosity
    st = [(176, 236), (232, 330), (272, 470), (308, 590), (334, 660), (362, 730), (374, 792), (338, 786),
          (262, 690), (204, 580), (168, 440), (160, 300)]
    f.path(T.blob([Q(*p) for p in st], 0.25), LIG, 1.4, LIG_F, op=0.72, rough=False)
    # piriformis: through the upper part of the greater sciatic foramen, cut where it leaves for the greater trochanter
    f.path(T.smooth_band([Q(276, 300), Q(286, 410)], [Q(446, 300), Q(420, 372)], 6), PIR, 1.4, PIR_F, op=0.92)
    # sacrospinous ligament: side of the lower sacrum and coccyx to the ischial spine
    f.path(T.smooth_band([Q(234, 470), Q(238, 572)], [Q(358, 506), Q(366, 528)], 6), SSP, 1.4, SSP_F, op=0.92)
    # the nerve: out below piriformis, round the back of the spine, in through the lesser sciatic foramen
    T.nerve(f, [Q(334, 446), Q(332, 486), Q(340, 522), Q(344, 562), Q(342, 602), Q(348, 638)], 5, smooth=True)
    # pudendal canal on the inner side of the ischium (dashed), then the branches
    T.nerve(f, [Q(348, 638), Q(380, 690), Q(440, 740), Q(520, 772), Q(590, 786)], 5, dash="9 6", smooth=True)
    T.nerve(f, [Q(356, 652), Q(318, 704), Q(290, 756), Q(270, 800)], 3, dash="7 5", smooth=True)        # inferior rectal
    T.nerve(f, [Q(590, 786), Q(640, 816), Q(690, 850)], 3, dash="7 5", smooth=True)                    # perineal
    T.nerve(f, [Q(590, 786), Q(680, 756), Q(770, 714), Q(850, 684)], 3, dash="7 5", smooth=True)      # dorsal nerve
    f.end()
    # places where the nerve can be trapped (chapter: sciatic notch, between the ligaments at the spine,
    # pudendal canal, end branches)
    for n, (p, side) in enumerate((((334, 448), 1), ((336, 530), -1), ((450, 750), 1), ((760, 718), 1)), 1):
        trap(f, *Q(*p), n, side)

    L = 28
    lab(f, L, 140, "Sacrum", "骶骨", INK, to=Q(250, 360))
    lab(f, L, 300, "Sacrotuberous ligament", "骶结节韧带", LIG, to=Q(222, 440))
    lab(f, L, 446, "Sacrospinous ligament", "骶棘韧带", SSP, to=Q(258, 516))
    lab(f, L, 536, "Lesser sciatic foramen", "坐骨小孔", INK, to=Q(320, 583))
    lab(f, L, 626, "Coccyx", "尾骨", INK, to=Q(232, 640))
    lab(f, L, 716, "Inferior rectal nerve", "肛（直肠下）神经", "#8a6a10", to=Q(270, 784))
    lab(f, 560, 150, "S2–S4 anterior rami (inside the pelvis)", "S2–S4 前支（在盆腔内）", "#8a6a10", to=Q(331, 272))
    lab(f, 560, 214, "Piriformis (cut)", "梨状肌（切断）", PIR, to=Q(420, 336))
    lab(f, 620, 390, "Greater sciatic foramen", "坐骨大孔", INK, to=Q(376, 432))
    lab(f, 620, 470, "Ischial spine", "坐骨棘", INK, to=Q(370, 546))
    lab(f, 700, 556, "Obturator foramen", "闭孔", GREY, to=Q(612, 668))
    lab(f, 480, 905, "Ischial tuberosity", "坐骨结节", INK, to=Q(432, 852))
    lab(f, 650, 846, "Perineal nerve", "会阴神经", "#8a6a10", to=Q(676, 842))
    lab(f, 650, 906, "Dorsal nerve of the clitoris or penis", "阴蒂（阴茎）背神经", "#8a6a10", to=Q(830, 692))
    lab(f, 150, 846, "Pudendal canal (inner side of the bone)", "阴部管（在骨的内侧面）", "#8a6a10", to=Q(404, 722))

    # key
    y0 = 990
    f.raw(f'<path d="M40,{y0} L96,{y0}" stroke="{NV}" stroke-width="5" stroke-linecap="round"/>')
    f.bi(110, y0 + 5, "Nerve on the outer (lateral) side", "神经在外侧（看得见的一面）", 14, INK, "start", "600")
    f.raw(f'<path d="M520,{y0} L576,{y0}" stroke="{NV}" stroke-width="5" stroke-linecap="round" stroke-dasharray="9 6"/>')
    f.bi(590, y0 + 5, "Nerve on the inner side of the hip bone", "神经在髋骨内侧面", 14, INK, "start", "600")
    T.title(f, 500, 1072, "Where the nerve can be compressed (red rings)", "神经可能受压的位置（红圈）", 17)
    rows = [("At the sciatic notch, where it leaves below piriformis", "坐骨大切迹处，在梨状肌下方穿出的地方"),
            ("Between the sacrospinous and sacrotuberous ligaments at the ischial spine", "坐骨棘处，夹在骶棘韧带和骶结节韧带之间"),
            ("In the pudendal (Alcock) canal", "阴部管（Alcock 管）内"),
            ("In the end branches", "末梢分支")]
    for n, (en, zh) in enumerate(rows):
        yy = 1130 + n * 58
        f.circle(52, yy - 6, 12, TRAP, "#fff", 2); f.text(52, yy - 1.5, str(n + 1), 13, "#fff", "middle", "700")
        f.bi(76, yy, en, zh, 15, INK, "start", "600")
    T.note(f, 40, 1392, ["Side view of the right hip bone, front to the right. Ligament, muscle and nerve paths are schematic;",
                         "the S2–S4 rami and the pudendal canal lie on the inner side of the bone and are dashed."],
           ["右侧髋骨侧面观，前方在右。韧带、肌肉和神经的走行为示意；", "S2–S4 前支和阴部管在骨的内侧面，用虚线表示。"])
    return f.save("阴部神经侧面观与受压点")


CHAPTER_FIGS = (("08-肋间神经的走行", "03-肋间神经的走行-章节图"),
                ("09-躯干壁的神经与皮节标志", "04-躯干壁的神经与皮节标志-章节图"))


def build(out_dir):
    set_out(out_dir)
    for src, dst in CHAPTER_FIGS:
        copy_library_figure("thorax-abdomen", src, out_dir, dst)
    f01()
    f02()
    f05()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
