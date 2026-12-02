#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 8 Wednesday 2026-12-02: a teaching case of L4–L5 disc herniation with L5 radiculopathy (N-4), and the lumbar
spinal nerve and the dorsal ramus (O-4), lumbar chapter. Run via pipeline (figures step) or: python3 figures.py <out_dir>.

02 is new (the case's timeline: visits above the axis, the pathways' time points below). 01, 03, 04 and 05 are chapter
figures 15, 11, 09 and 10 of library/lumbar, reused unchanged (DL-03)."""
import pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
from engine.figlib.library import copy_library_figure  # noqa: E402

CHAPTER_FIGS = [("15-神经根感觉点与反射", "01-神经根感觉点与反射-章节图"),
                ("11-椎间盘突出与受压神经根", "03-椎间盘突出与受压神经根-章节图"),
                ("09-脊髓圆锥马尾与神经根出口", "04-脊髓圆锥马尾与神经根出口-章节图"),
                ("10-后支分支与窦椎神经", "05-后支分支与窦椎神经-章节图")]

MUTE = "#6b706a"
AMBER = "#b8730f"
X0, STEP, AXIS_Y = 90, 100, 350          # week 0 at X0; one week = STEP px


def wx(week):
    return X0 + week * STEP


def lines(f, x, y, rows, gap=20):
    """rows: (text, size, colour, weight, lang); one line each, top to bottom."""
    for k, (t, size, col, weight, lang) in enumerate(rows):
        f.text(x, y + k * gap, t, size, col, "start", weight, lang)


def callout(f, x, y, w, h, col, fill, rows, gap=20):
    f.box(x, y, w, h, col, fill, sw=1.8)
    lines(f, x + 14, y + 26, rows, gap)


def en(t, size=15, weight="400", col=INK):
    return (t, size, col, weight, "en")


def zh(t, size=14, col=ZH):
    return (t, size, col, "400", "zh-CN")


# ------------------------------------------------------------------ 02 the case on a timeline of weeks since onset
def f02():
    f = Fig("02", 1500, 962, "Teaching case: visits and the time points that change the plan",
            "教学案例：每次就诊，以及会改变方案的时间节点")
    # visits, above the axis
    callout(f, 30, 104, 340, 191, GOLD, "#fff8e6", [
        en("Week 3 · first visit", 16, "700"),
        en("Root-by-root examination: L5."),
        en("Explain, warning card, exercise."),
        en("No routine imaging outside"),
        en("specialist care (NICE NG59)."),
        zh("第 3 周 · 首诊：逐根查体定位 L5；"),
        zh("解释、警示卡、开始训练；"),
        zh("非专科场合不常规做影像（NICE NG59）")], 21)
    callout(f, 395, 104, 340, 191, BLUE, "#eef3fa", [
        en("Week 5 · review", 16, "700"),
        en("Back to lighter rounds;"),
        en("exercise progressed;"),
        en("same neurological checks."),
        zh("第 5 周 · 复查：回去跑较轻的路线；"),
        zh("训练进阶；重复同样的神经检查")], 21)
    callout(f, 760, 104, 340, 191, AMBER, "#fdf3e4", [
        en("Week 7 · review", 16, "700"),
        en("Leg pain 6/10, neurological"),
        en("signs unchanged: referred for"),
        en("early review by an advanced"),
        en("practice physiotherapist (APP)."),
        zh("第 7 周 · 复查：腿痛 6/10、神经体征没变，"),
        zh("提前转诊高级实践物理治疗师")], 21)
    callout(f, 1125, 104, 340, 191, GREEN, "#f1f7ef", [
        en("Week 9 · APP review and MRI", 16, "700"),
        en("Left paracentral L4–L5 extrusion"),
        en("meeting the traversing L5 root."),
        en("Three options discussed."),
        zh("第 9 周 · 高级实践物理治疗师评估和磁共振："),
        zh("左侧 L4–L5 旁中央型脱出，压到 L5 走行根；"),
        zh("讨论三个选择")], 21)
    f.leader(300, 295, wx(3) - 6, AXIS_Y - 12, GOLD)
    f.leader(wx(5), 295, wx(5), AXIS_Y - 10, BLUE)
    f.leader(wx(7), 295, wx(7), AXIS_Y - 12, AMBER)
    f.leader(1190, 295, wx(9) + 6, AXIS_Y - 12, GREEN)
    f.text(wx(0) - 12, AXIS_Y - 40, "Onset: lifting a parcel", 14, INK, "start", "700")
    f.text(wx(0) - 12, AXIS_Y - 22, "发病：搬包裹", 13, ZH, "start", "400", "zh-CN")
    # axis: weeks since onset; the pathways' time points are shaded
    for w in (6, 12):
        f.raw(f'<rect x="{wx(w) - 30}" y="{AXIS_Y - 12}" width="60" height="24" rx="6" fill="#f6dfb8" stroke="{AMBER}" stroke-width="1.2"/>')
    f.path(f"M{wx(0) - 20},{AXIS_Y} L{wx(13) + 30},{AXIS_Y}", INK, 2.4)
    for w in range(14):
        f.leader(wx(w), AXIS_Y - 6, wx(w), AXIS_Y + 6, INK)
        f.text(wx(w), AXIS_Y + 30, str(w), 15, INK, "middle", "700")
    f.text(wx(13) + 40, AXIS_Y + 6, "weeks", 13, INK, "start", "700")
    f.circle(wx(0), AXIS_Y, 8, INK)
    f.circle(wx(3), AXIS_Y, 11, GOLD)
    f.circle(wx(5), AXIS_Y, 8, BLUE)
    f.circle(wx(7), AXIS_Y, 11, AMBER)
    f.circle(wx(9), AXIS_Y, 11, GREEN)
    f.circle(wx(12), AXIS_Y, 11, PURP)
    # how to read the axis, below it on the left
    lines(f, 30, AXIS_Y + 74, [
        en("Weeks count from onset (the lift).", 14, col=MUTE),
        en("NHS GGC counts weeks of neurological", 14, col=MUTE),
        en("change with pain, or of persistent pain;", 14, col=MUTE),
        en("here both began within days of onset.", 14, col=MUTE),
        zh("周数从发病（搬包裹）算起。NHS GGC", 13, MUTE),
        zh("算的是神经改变伴疼痛、或持续疼痛的", 13, MUTE),
        zh("周数；本例两者都在发病几天内开始。", 13, MUTE)], 21)
    # the pathways' time points, below the axis
    f.leader(wx(6), AXIS_Y + 40, wx(6), AXIS_Y + 58, AMBER)
    callout(f, 400, AXIS_Y + 58, 440, 250, AMBER, "#fdf3e4", [
        en("6 weeks (NHS GGC 2026)", 16, "700"),
        en("Significant or progressive neurological"),
        en("changes with pain for 6 weeks: consider"),
        en("early review by an advanced practice"),
        en("physiotherapist. Expect 80% better."),
        zh("6 周：显著或进行性神经改变伴疼痛持续 6 周，"),
        zh("考虑提前转给高级实践物理治疗师评估；"),
        zh("预计 80% 的人好转（NHS GGC 2026）")], 21)
    f.leader(wx(12), AXIS_Y + 40, wx(12), AXIS_Y + 58, PURP)
    callout(f, 870, AXIS_Y + 58, 595, 250, PURP, "#f4f0f9", [
        en("12 weeks · Mr Novak's planned review", 16, "700"),
        en("Persistent pain for 12 weeks, with or without loss of power or sensation:"),
        en("consider early APP review; expect 90% better (NHS GGC 2026). Good practice"),
        en("if severe, disabling pain persists: a back surgeon within 12 weeks"),
        en("(Stochkendahl 2018). His plan (our choice): week-12 review, surgical opinion"),
        en("if the leg pain persists; sooner if severe and disabling (our reading)."),
        zh("12 周 · Novak 先生计划复查。持续疼痛 12 周（无论有无肌力或感觉减退）："),
        zh("考虑提前转给高级实践物理治疗师评估，预计 90% 的人好转（NHS GGC 2026）。"),
        zh("良好实践：仍有严重致残性疼痛时，12 周内由脊柱外科医生评估（Stochkendahl 2018）。"),
        zh("他的计划（我们定的）：第 12 周复查，届时腿痛仍未缓解就请外科意见；"),
        zh("疼痛若变得严重致残则提前（我们的理解）。")], 21)
    # exercise and activity run the whole time
    y = AXIS_Y + 320
    f.raw(f'<rect x="{wx(3)}" y="{y}" width="{wx(13) + 30 - wx(3)}" height="58" rx="10" fill="#e3f0ee" stroke="{TEAL}" stroke-width="1.6"/>')
    f.text(wx(3) + 18, y + 24, "From the first visit: exercise and staying active (George 2021; NICE NG59), progressed at each review (our suggestion)", 15, INK, "start", "600")
    f.text(wx(3) + 18, y + 46, "从首诊起：训练并保持活动（George 2021；NICE NG59），每次复查时进阶（我们的建议）", 14, ZH, "start", "400", "zh-CN")
    # at any time
    y = AXIS_Y + 394
    f.box(30, y, 1435, 146, RED, "#fbefed", sw=1.8)
    lines(f, 44, y + 26, [
        en("At any time · new cauda equina symptoms: emergency referral (GIRFT 2023)", 15, "700"),
        en("Sciatica spreading to both legs without cauda equina symptoms: urgent referral (GIRFT 2023); the NHS patient page sends people with sciatica on both sides to A&E (NHS 2024)", 15),
        en("Acute foot drop, or a worsening radiculopathy with weakness of grade 3 or less: red flag (NHS Lothian 2024b; NHS Lothian RefHelp 2026)", 15),
        zh("任何时候：新出现马尾综合征症状，急诊转诊（GIRFT 2023）"),
        zh("坐骨神经痛扩展到双腿、但没有马尾综合征症状：紧急转诊（GIRFT 2023）；NHS 患者页则让两侧都有坐骨神经痛的人去急诊（NHS 2024）"),
        zh("急性足下垂，或伴 3 级及以下无力的进行性加重神经根病：红旗征（NHS Lothian 2024b；NHS Lothian RefHelp 2026）")], 21)
    p = f.save("案例复查时间线")
    svg = p.read_text(encoding="utf-8")
    svg = svg.replace("Schematic; pathway and layers are simplified.", "Teaching case, not a real patient; time points from the sources named.") \
             .replace("解剖示意；走行与层次经过简化。", "教学案例，不是真实病人；时间点取自图中注明的来源。")
    p.write_text(svg, encoding="utf-8")


def build(out_dir):
    set_out(out_dir)
    for src, dst in CHAPTER_FIGS:
        copy_library_figure("lumbar", src, out_dir, dst)
    f02()


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
