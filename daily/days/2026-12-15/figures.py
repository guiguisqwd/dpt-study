#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 10 Tuesday 2026-12-15: temporomandibular disorder from first visit to discharge (N-2) and the bony landmarks of
the mandible, the temporal bone and the zygomatic arch (O-2), tmj chapter. Run via pipeline (figures step) or:
python3 figures.py <out_dir>.

Figure 01 is new: the pathway as a branching chart (where a patient leaves the physiotherapy path for referral).
Figures 02 and 03 are lettered self-test versions drawn on the chapter's base art (library/tmj/figures/tools, read
only: the same outlines, hand-drawn foramina, lines and fossae, and the same schematic joint section as the chapter's
figures 01, 02 and 03); only the labels are replaced by letters, and the panels are stacked so the figures stay about
1000 px wide."""
import pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
sys.path.insert(0, str(REPO / "library" / "tmj" / "figures" / "tools"))
import tmjfig as T  # noqa: E402

LET = "#1f5f8b"      # letter tags
DARK = "#5b5448"     # hand-drawn foramina (as in the chapter)
LINEC = "#8a8170"    # hand-drawn lines and fossa outlines (as in the chapter)


def tagto(f, x, y, txt, to, col=LET):
    """Letter tag at (x, y) with a straight leader to the figure point `to`."""
    dx, dy = to[0] - x, to[1] - y
    d = max((dx * dx + dy * dy) ** 0.5, 1.0)
    f.path(f"M{x + dx / d * 15:.1f},{y + dy / d * 15:.1f} L{to[0]:.1f},{to[1]:.1f}", col, 1.2, rough=False)
    f.circle(to[0], to[1], 3.4, col, "#fff", 1.2)
    T.tag(f, x, y, txt, col, 14)


def title(f, x, y, en, zh, size=18):
    f.bi(x, y, en, zh, size, INK, "middle", "700")


# ------------------------------------------------------------------ 01 the pathway as a branching chart
PINK = "#fbeeea"
MX, MW = 70, 580          # main column (the six steps)
EX, EW = 690, 290         # exit column (referral)
BH, PITCH, Y0 = 196, 230, 128


def step_box(f, k, en, zh, lines):
    """Step k (1-6): numbered box with a bilingual title and three bilingual lines."""
    y = Y0 + (k - 1) * PITCH
    f.box(MX, y, MW, BH, INK, "#fffdf7")
    f.step(MX + 28, y + 30, k)
    f.bi(MX + 52, y + 34, en, zh, 18, INK, weight="700", gap=22, zsize=15)
    yy = y + 88
    for le, lz in lines:
        f.bi(MX + 52, yy, le, lz, 15, INK, weight="400", gap=18, zsize=13)
        yy += 40
    return y


def exit_box(f, y, ten, tzh, items):
    """Red exit box; items = [([en lines], [zh lines])]. Returns (top, bottom)."""
    h = 58 + sum(17 * len(e) + 16 * len(z) + 10 for e, z in items)
    f.box(EX, y, EW, h, RED, PINK)
    f.bi(EX + 14, y + 26, ten, tzh, 15, RED, weight="700", gap=19, zsize=13, zcol=RED)
    yy = y + 70
    for e, z in items:
        for t in e:
            f.text(EX + 14, yy, t, 13.5, INK); yy += 17
        for t in z:
            f.text(EX + 14, yy, t, 12.5, ZH, lang="zh-CN"); yy += 16
        yy += 10
    return y, y + h


def exit_arrow(f, pts):
    f.arrow("M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts), RED, 1.8, dash="6 4")


def f01():
    f = Fig("01", 1000, 1600, "Temporomandibular disorder: the pathway in six steps",
            "颞下颌关节紊乱：六步流程")
    R = MX + MW
    ys = []
    ys.append(step_box(f, 1, "History and screening", "问诊与筛查", [
        ("Where is the pain, and does jaw use change it?", "哪里痛？下颌活动会改变疼痛吗？"),
        ("Clicking, locking, clenching or grinding, sleep, headache, ears", "弹响、绞锁、紧咬或磨牙、睡眠、头痛、耳部症状"),
        ("TMD Pain Screener; PHQ-4 at the first visit; red-flag questions", "TMD 疼痛筛查问卷；首诊做 PHQ-4；询问红旗征")]))
    ys.append(step_box(f, 2, "Observation and palpation", "观察与触诊", [
        ("Posture, facial symmetry, muscle bulk, tooth wear", "姿势、面部对称性、肌肉体积、牙齿磨耗"),
        ("Temporalis and masseter 1 kg for 2 s or more; joint 0.5 kg", "颞肌和咬肌 1 kg、至少 2 秒；关节 0.5 kg"),
        ("Each time: is it the familiar pain?", "每次都问：是不是熟悉的疼痛？")]))
    ys.append(step_box(f, 3, "Movement and tests", "活动度与检查", [
        ("Opening in mm: pain-free, unassisted, assisted (+ overlap)", "张口毫米数：无痛、主动、被动（加覆咬合）"),
        ("Path of the chin; clicks and crepitus; sideways and forward", "颏部轨迹；弹响和摩擦音；侧方与前伸"),
        ("Resisted tests, joint play, neck screen", "抗阻检查、关节附属运动、颈部筛查")]))
    ys.append(step_box(f, 4, "Name it", "命名", [
        ("Pain: myalgia, arthralgia, headache attributed to TMD", "疼痛类：肌痛、关节痛、TMD 相关头痛"),
        ("Joint: disc displacement, degenerative joint disease, subluxation", "关节类：关节盘移位、退行性关节病、半脱位"),
        ("MRI or CT only when the result would change care", "只在结果会改变处理时才做 MRI 或 CT")]))
    ys.append(step_box(f, 5, "Treatment", "治疗", [
        ("Self-management first: reassurance, habits, diet, heat, exercise", "先自我管理：宣教安心、改习惯、饮食、热敷、运动"),
        ("Supervised jaw and postural exercise, mobilisation, CBT", "有指导的下颌与姿势训练、关节松动、CBT"),
        ("Acupuncture conditional; dry needling very low; splints disputed", "针刺有条件推荐；干针证据很低；咬合板有争议")]))
    ys.append(step_box(f, 6, "Review and return", "复评与回归", [
        ("CPI at every review; re-measure opening (mm); JFLS for function", "每次复查记录 CPI；复测张口度；JFLS 评估功能"),
        ("Dose by irritability; re-test after each treatment", "按激惹程度定剂量；每次治疗后复测"),
        ("Maintenance when comfortable and happy: no objective test", "舒适且愿意时转入维持：没有客观标准")]))
    for k in range(5):  # main flow
        x = MX + MW / 2
        f.arrow(f"M{x:.0f},{ys[k] + BH + 2} L{x:.0f},{ys[k + 1] - 4}", INK, 2.2)
    # review loop: back from step 6 to step 5
    y5, y6 = ys[4], ys[5]
    f.arrow(f"M{MX},{y6 + 60} C{MX - 44},{y6 + 40} {MX - 44},{y5 + BH - 40} {MX - 3},{y5 + BH - 60}", TEAL, 2)
    f.bi(MX + 16, y5 + BH + 15, "re-test and adjust", "复测后调整", 12.5, TEAL, weight="700", gap=14, zsize=11.5, zcol=TEAL)

    # exits
    t1, b1 = exit_box(f, ys[0], "Red flags: urgent referral", "红旗征：紧急转诊", [
        (["Jaw claudication over age 50"], ["50 岁以上的颌跛行"]),
        (["Past cancer, a lump, weight loss"], ["肿瘤史、肿块、体重下降"]),
        (["Fever, or new neurological signs"], ["发热，或新出现的神经体征"]),
        (["Worsening trismus, change in bite"], ["牙关紧闭加重、咬合改变"]),
        (["Cancer signs: suspected-cancer pathway;", "all others: urgent referral"], ["肿瘤征象：走疑似癌症紧急转诊通道；", "其余：紧急转诊"])])
    exit_arrow(f, [(R + 2, ys[0] + 60), (EX - 4, ys[0] + 60)])
    t2, b2 = exit_box(f, b1 + 26, "PHQ-4 of 9 or more", "PHQ-4 9 分或以上", [
        (["Urgent written referral to the GP"], ["书面紧急转介全科医生"])])
    exit_arrow(f, [(R + 2, ys[0] + 170), (R + 20, ys[0] + 170), (R + 20, t2 + 40), (EX - 4, t2 + 40)])
    t3, b3 = exit_box(f, ys[3] - 40, "Oral and maxillofacial surgery", "转口腔颌面外科", [
        (["Early: severe joint TMD (CPI above 50,", "diet limited by pain, opening < 30 mm)"],
         ["尽早：严重关节源性 TMD（CPI 大于 50、", "因痛限制饮食、张口小于 30 mm）"]),
        (["Urgent: under 25 with opening < 25 mm"], ["紧急：25 岁以下且张口小于 25 mm"])])
    exit_arrow(f, [(R + 2, ys[3] + 60), (EX - 4, ys[3] + 60)])
    t4, b4 = exit_box(f, ys[5] + 20, "No better, or worse, at 6 to 8 weeks", "6～8 周没有好转或加重", [
        (["Seek a specialist opinion sooner"], ["尽早请专科意见"])])
    exit_arrow(f, [(R + 2, t4 + 40), (EX - 4, t4 + 40)])

    # legend
    ly = ys[5] + BH + 44
    f.path(f"M{MX},{ly - 5} L{MX + 46},{ly - 5}", RED, 1.8, dash="6 4", rough=False)
    f.bi(MX + 58, ly, "Exit to referral; red flags can appear at any step (routes from the UK TMD guideline and its short guide)",
         "转诊出口；红旗征在任何一步都可能出现（途径取自英国 TMD 指南及其简明版）", 13, INK, weight="400", gap=17, zsize=12)
    p = f.save("颞下颌关节紊乱六步流程")
    svg = p.read_text(encoding="utf-8")
    svg = svg.replace("Schematic; pathway and layers are simplified.",
                      "Simplified chart: the red boxes show only some red flags and referral routes; the full red-flag table is under Step 4.")
    svg = svg.replace("解剖示意；走行与层次经过简化。", "简化流程图：红框只列出部分红旗征和转诊途径，完整的红旗征表格见第 4 步。")
    p.write_text(svg, encoding="utf-8")


# ------------------------------------------------------------------ 02 lettered skull and joint section (chapter figures 01 and 03)
def f02():
    f = Fig("02", 1000, 1870, "Self-test: the temporal bone and zygomatic arch around the jaw joint",
            "自测：颞下颌关节周围的颞骨与颧弓")
    # A: the chapter's figure 01 base art, cropped to the region around the jaw
    title(f, 500, 128, "A. Skull, right lateral view (front to the right), cropped to the jaw region",
          "A. 颅骨右侧面观（前方在右），只截取下颌周围")
    K, FY = 5200, 560
    st = T.Stage(f, "lat", 0.025, -1.5675, 500, FY, K)
    L = st.L
    T.clip_begin(f, 110, 190, 780, 750)
    T.skull_lat(st, hyoid=False)
    m = L(-0.009, 1.5725)
    f.raw(f'<ellipse cx="{m[0]:.1f}" cy="{m[1]:.1f}" rx="13" ry="11" fill="{DARK}" opacity=".75"/>')
    f.end()
    f.raw('<rect x="110" y="190" width="780" height="750" fill="none" stroke="#c9bfa9" stroke-width="1"/>')
    for txt, (x, y), to in (("A", (945, 300), L(0.016, 1.612)),
                            ("B", (945, 470), L(0.027, 1.5785)),
                            ("C", (55, 520), m),
                            ("D", (55, 640), L(-0.021, 1.558)),
                            ("E", (55, 760), L(-0.003, 1.557)),
                            ("F", (55, 400), L(0.007, 1.572))):
        tagto(f, x, y, txt, to)
    # B: the chapter's schematic joint section (figure 03, left panel)
    title(f, 500, 1040, "B. Sagittal section of the right joint, mouth closed (front to the right)",
          "B. 右侧颞下颌关节矢状切面，闭口位（前方在右）")
    p = T.tmj_sag(f, 470, 1360, 1.5, muscles=False)
    for txt, (x, y), to in (("G", (470, 1110), p["fossa"]),
                            ("H", (945, 1280), p["tubercle"]),
                            ("I", (55, 1210), p["postglenoid"])):
        tagto(f, x, y, txt, to)
    T.note(f, 40, 1700, ["In B, the blue crescent with a dark outline is the articular disc, and the thick grey-blue line along the fossa,",
                         "tubercle and top of the head is fibrocartilage; the dashed line is the capsule; the pink wedge is the retrodiscal",
                         "tissue (Thursday's topic). The round opening behind the joint is the ear canal. Bones in A come from the 3D model."],
           ["B 图中带深色轮廓的蓝色新月形是关节盘；沿下颌窝、关节结节和下颌头顶面的粗灰蓝色线是关节面的纤维软骨；",
            "从关节盘向前的虚线是关节囊；粉色楔形是盘后组织（周四的内容）；关节后方的圆形开口是外耳道。",
            "A 图的骨骼由 3D 模型投影得到。"])
    f.save("颞骨与颧弓标志-看图标注")


# ------------------------------------------------------------------ 03 lettered mandible (chapter figure 02)
def f03():
    f = Fig("03", 1000, 1800, "Self-test: landmarks of the mandible, right half",
            "自测：下颌骨右半的骨性标志")
    K = 7600

    def lower_teeth(st):
        for n in T.OUTLINES[st.view]:
            if n.endswith(".r") and n.startswith("Lower"):
                st.shape(n, BONE_E, "#fffdf8", 1.0, rough=False, outer=True)

    # lateral surface (the chapter's left panel)
    title(f, 500, 128, "A. Lateral surface (front to the right)", "A. 外侧面（前方在右）")
    st = T.Stage(f, "lat", 0.043, -1.545, 520, 530, K)
    L = st.L
    lower_teeth(st)
    st.bone("Mandible|right", outer=True)
    mf = L(0.066, 1.5105)
    f.raw(f'<ellipse cx="{mf[0]:.1f}" cy="{mf[1]:.1f}" rx="7" ry="5.5" fill="{DARK}"/>')
    obl = [L(0.0446, 1.550), L(0.0440, 1.539), L(0.047, 1.530), L(0.054, 1.520), L(0.062, 1.511), L(0.0725, 1.5025)]
    f.path(T.curve(obl), LINEC, 1.4, dash="5 4", rough=False)
    for txt, (x, y), to in (("J", (55, 230), L(0.006, 1.5775)),
                            ("K", (55, 350), L(0.010, 1.566)),
                            ("L", (945, 250), L(0.045, 1.566)),
                            ("M", (440, 190), L(0.031, 1.5585)),
                            ("N", (55, 520), L(0.025, 1.545)),
                            ("O", (55, 760), L(0.0139, 1.5243)),
                            ("P", (420, 905), L(0.05, 1.5165)),
                            ("Q", (720, 905), mf),
                            ("R", (945, 420), obl[3])):
        tagto(f, x, y, txt, to)
    # medial surface (the chapter's right panel)
    title(f, 500, 970, "B. Medial surface (front to the left)", "B. 内侧面（前方在左）")
    st = T.Stage(f, "med", -0.043, -1.545, 480, 1330, K)
    L = st.L
    lower_teeth(st)
    st.bone("Mandible", outer=True)
    fo = L(0.027, 1.5475)
    f.raw(f'<ellipse cx="{fo[0]:.1f}" cy="{fo[1]:.1f}" rx="9" ry="12" fill="{DARK}" transform="rotate(-25 {fo[0]:.1f} {fo[1]:.1f})"/>')
    f.path(T.curve([L(0.030, 1.5445), L(0.036, 1.537), L(0.046, 1.5295)]), LINEC, 1.6, dash="4 4", rough=False)
    ml = [L(0.0493, 1.5276), L(0.058, 1.5213), L(0.068, 1.5165), L(0.0745, 1.5125)]
    f.path(T.curve(ml), "#7a5f3a", 2.6, rough=False)
    pf = L(0.011, 1.5695)
    f.raw(f'<ellipse cx="{pf[0]:.1f}" cy="{pf[1]:.1f}" rx="10" ry="7" fill="{T.SHADE}" stroke="{LINEC}" stroke-width="1.4" stroke-dasharray="3 3"/>')
    df = L(0.0785, 1.505)
    f.raw(f'<ellipse cx="{df[0]:.1f}" cy="{df[1]:.1f}" rx="13" ry="7" fill="{T.SHADE}" stroke="{LINEC}" stroke-width="1.4" stroke-dasharray="3 3"/>')
    sl = L(0.069, 1.5195)   # sublingual and submandibular fossae: dashed ovals drawn in for today (the chapter marks only points)
    f.raw(f'<ellipse cx="{sl[0]:.1f}" cy="{sl[1]:.1f}" rx="20" ry="9" fill="{T.SHADE}" stroke="{LINEC}" stroke-width="1.4" stroke-dasharray="3 3" transform="rotate(-20 {sl[0]:.1f} {sl[1]:.1f})"/>')
    sm = L(0.052, 1.5185)
    f.raw(f'<ellipse cx="{sm[0]:.1f}" cy="{sm[1]:.1f}" rx="38" ry="15" fill="{T.SHADE}" stroke="{LINEC}" stroke-width="1.4" stroke-dasharray="3 3" transform="rotate(-30 {sm[0]:.1f} {sm[1]:.1f})"/>')
    ms = L(0.0785, 1.5155)
    f.raw(f'<path d="M{ms[0] - 4:.1f},{ms[1] - 7:.1f} l8,4 l-8,4 l8,4 l-8,4" fill="none" stroke="{DARK}" stroke-width="2"/>')
    for txt, (x, y), to in (("S", (945, 1060), pf),
                            ("T", (945, 1190), fo),
                            ("U", (945, 1320), L(0.036, 1.537)),
                            ("V", (55, 1130), ml[1]),
                            ("W", (55, 1290), sl),
                            ("X", (945, 1560), sm),
                            ("Y", (300, 1740), df),
                            ("Z", (55, 1450), ms)):
        tagto(f, x, y, txt, to)
    f.save("下颌骨标志-看图标注")


def build(out_dir):
    set_out(out_dir)
    f01()
    f02()
    f03()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
