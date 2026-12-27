#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 10 Thursday 2026-12-17: reading the DC/TMD paper (Schiffman et al. 2014) (N-5) and consolidating the
temporomandibular joint itself (O-3), tmj chapter. Run via pipeline (figures step) or: python3 figures.py <out_dir>.

Figure 01 is new: the validity figures the paper prints for each Axis I diagnosis, against the targets it set.
Figures 02 and 03 redraw the chapter's figure 03 (library/tmj/figures/tools/figs_bones.py, read only) on a 1000 px
canvas with numbered tags and a key (02) or letters only (03, the self-test), so that no leaders cross; the chapter
figure is 1900 px wide and its text shows at about half size on the page."""
import math, pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
sys.path.insert(0, str(REPO / "library" / "tmj" / "figures" / "tools"))
import tmjfig as T  # noqa: E402

NUM = "#1f5f8b"      # number and letter tags
DEBUG = False


def refoot(p, en, zh):
    """Replace the engine's default footer with the figure's own."""
    svg = p.read_text(encoding='utf-8')
    svg = svg.replace('Schematic; pathway and layers are simplified.', en).replace('解剖示意；走行与层次经过简化。', zh)
    p.write_text(svg, encoding='utf-8')
    return p


def tag(f, x, y, txt, to, col=NUM):
    """Round tag at (x, y) with a straight leader to figure point `to`."""
    dx, dy = to[0] - x, to[1] - y
    d = max((dx * dx + dy * dy) ** 0.5, 1.0)
    if d > 16:
        f.path(f"M{x + dx / d * 13:.1f},{y + dy / d * 13:.1f} L{to[0]:.1f},{to[1]:.1f}", col, 1.2, rough=False)
        f.circle(to[0], to[1], 3.0, col, "#fff", 1.1)
    f.circle(x, y, 12, col, "#fff", 2)
    f.text(x, y + 4.5, str(txt), 13 if len(str(txt)) < 2 else 11.5, "#fff", "middle", "700")


def key(f, x, y, items, colw=460, rows=None, dy=40, size=13):
    """Numbered bilingual key in columns; items = [(n, en, zh)]."""
    rows = rows or math.ceil(len(items) / 2)
    for i, (n, en, zh) in enumerate(items):
        cx, cy = x + (i // rows) * colw, y + (i % rows) * dy
        f.circle(cx + 10, cy - 5, 10, NUM, "#fff", 1.6)
        f.text(cx + 10, cy - 1, str(n), 11 if len(str(n)) < 2 else 10, "#fff", "middle", "700")
        f.bi(cx + 28, cy, en, zh, size, INK, "start", "600", gap=size + 3, zsize=size - 1)
    return y + rows * dy


# ------------------------------------------------------------------ figure 01: validity against the targets
# (group, en, zh, sensitivity, lower, upper, specificity, lower, upper), as printed in the Results of Schiffman 2014
VALID = [
    (0, 'Myalgia', '肌痛', 0.90, 0.87, 0.94, 0.99, 0.97, 1.00),
    (0, 'Myofascial pain with referral', '伴牵涉痛的肌筋膜痛', 0.86, 0.79, 0.94, 0.98, 0.97, 0.99),
    (0, 'Arthralgia', '关节痛', 0.89, 0.84, 0.92, 0.98, 0.95, 0.99),
    (1, 'DD without reduction, with limited opening', '不可复性关节盘移位伴张口受限', 0.80, 0.63, 0.90, 0.97, 0.95, 0.98),
    (1, 'DD with reduction', '可复性关节盘移位', 0.34, 0.28, 0.41, 0.92, 0.89, 0.94),
    (1, 'DD with reduction, with intermittent locking', '可复性关节盘移位伴间歇性绞锁', 0.38, 0.24, 0.54, 0.98, 0.96, 0.99),
    (1, 'DD without reduction, without limited opening', '不可复性关节盘移位不伴张口受限', 0.54, 0.44, 0.62, 0.79, 0.74, 0.83),
    (1, 'Degenerative joint disease', '退行性关节病', 0.55, 0.47, 0.62, 0.61, 0.56, 0.65),
]
GROUPS = [('Pain-related TMD', '疼痛相关的颞下颌关节紊乱'), ('Intra-articular disorders (DD = disc displacement)', '关节内紊乱（DD = 关节盘移位）')]
OK_C, LOW_C = GREEN, RED


def validity():
    f = Fig('01', 1000, 1560, 'DC/TMD Axis I criteria: validity against the targets', 'DC/TMD 第一轴诊断标准：效度与目标值')
    f.bi(40, 122, 'Validation Project dataset (705 participants: 614 TMD cases, 91 controls); estimate with 95% confidence limits',
         '验证项目数据集（705 人：614 名颞下颌关节紊乱病例，91 名对照）；估计值及 95% 置信限', 14, ZH, 'start', '400', zcol=ZH)
    X0, X1 = 380, 800          # axis: 0.2-1.0 for sensitivity, 0.5-1.0 for specificity
    rng = {'sens': (0.2, 1.0, (0.2, 0.4, 0.6, 0.8, 1.0)), 'spec': (0.5, 1.0, (0.5, 0.6, 0.7, 0.8, 0.9, 1.0))}

    def panel(y0, title_en, title_zh, which, target):
        lo_v, hi_v, ticks = rng[which]

        def xv(v):
            return X0 + (v - lo_v) / (hi_v - lo_v) * (X1 - X0)
        f.bi(40, y0, title_en, title_zh, 17, INK, 'start', '700', gap=22, zsize=14)
        top = y0 + 84
        rows, y, g_prev = [], top, None
        for r in VALID:
            if r[0] != g_prev:
                y += 8
                f.text(40, y + 14, GROUPS[r[0]][0], 13, GREY, 'start', '700')
                f.text(40, y + 31, GROUPS[r[0]][1], 12, GREY, 'start', '400', 'zh-CN')
                y += 58; g_prev = r[0]
            rows.append((y, r)); y += 54
        bottom = y + 2
        for v in ticks:
            f.path(f'M{xv(v):.1f},{top} L{xv(v):.1f},{bottom}', '#ddd6c8', 1, rough=False)
            f.text(xv(v), bottom + 20, f'{v:.1f}', 13, GREY, 'middle', '600')
        f.path(f'M{X0},{bottom} L{X1},{bottom}', INK, 1.4, rough=False)
        f.path(f'M{xv(target):.1f},{top - 6} L{xv(target):.1f},{bottom}', INK, 1.8, dash='6 5', rough=False)
        f.bi(xv(target), top - 30, f'target ≥ {target:.2f}', f'目标 ≥ {target:.2f}', 13, INK, 'middle', '700', gap=16, zsize=12)
        f.bi(850, top - 30, 'Estimate (95% CL)', '估计值（95% 置信限）', 12.5, GREY, 'start', '700', gap=16, zsize=11.5)
        for y, r in rows:
            est, a, b = (r[3], r[4], r[5]) if which == 'sens' else (r[6], r[7], r[8])
            col = OK_C if est >= target else LOW_C
            f.bi(40, y + 2, r[1], r[2], 13.5, INK, 'start', '600', gap=17, zsize=12)
            f.path(f'M{xv(a):.1f},{y} L{xv(b):.1f},{y}', col, 3, rough=False)
            for v in (a, b):
                f.path(f'M{xv(v):.1f},{y - 8} L{xv(v):.1f},{y + 8}', col, 2, rough=False)
            f.circle(xv(est), y, 7, col, '#fff', 1.6)
            f.text(850, y + 5, f'{est:.2f} ({a:.2f}, {b:.2f})', 14, col, 'start', '700')
        f.bi(X1, bottom + 44, f'scale {lo_v:.1f} to {hi_v:.1f}', f'刻度 {lo_v:.1f} 至 {hi_v:.1f}', 12, GREY, 'end', '600', gap=15, zsize=11)
        return bottom + 70

    y = panel(190, 'A. Sensitivity: the share of people with the disorder whom the criteria pick up',
              'A. 敏感度：有这种紊乱的人中，被标准判为阳性的比例', 'sens', 0.70)
    y = panel(y + 30, 'B. Specificity: the share of people without the disorder whom the criteria rule out',
              'B. 特异度：没有这种紊乱的人中，被标准判为阴性的比例', 'spec', 0.95)
    # key
    for k, (col, en, zh) in enumerate(((OK_C, 'Meets the target', '达到目标值'), (LOW_C, 'Below the target', '低于目标值'))):
        x = 40 + k * 300
        f.circle(x + 8, y + 18, 7, col, '#fff', 1.6)
        f.bi(x + 24, y + 23, en, zh, 14, INK, 'start', '600')
    f.raw(f'<path d="M640,{y + 18} L690,{y + 18}" stroke="{INK}" stroke-width="1.8" stroke-dasharray="6 5"/>')
    f.bi(700, y + 23, 'Target set before the study', '研究前设定的目标值', 14, INK, 'start', '600')
    T.note(f, 40, y + 84,
           ['Of the disc displacements and degenerative joint disease, only DD without reduction with limited opening reaches both targets.',
            'Local myalgia and myofascial pain are not drawn: their criterion validity has not been established.',
            'The Results text names no sensitivity or specificity for headache attributed to TMD or subluxation.',
            'Tables 2 and 3, which may print them, are images on PMC and could not be read.',
            'The two panels use different scales, so that the specificities near 1 can be told apart.'],
           ['关节盘移位和退行性关节病中，只有不可复性关节盘移位伴张口受限两个目标都达到。',
            '局部肌痛和肌筋膜痛没有画：它们的效标效度尚未确立。',
            '结果部分的正文没有给出 TMD 所致头痛和半脱位的敏感度或特异度。',
            '可能印有这些数字的表 2 和表 3 在 PMC 上是图片，无法读取。',
            '两部分的刻度不同，以便区分接近 1 的特异度。'], INK, 13)
    f.h = y + 348
    return refoot(f.save('DC-TMD第一轴诊断效度与目标值'),
                  'Numbers as printed in the Results of the PMC author manuscript; points and bars drawn to scale.',
                  '数字照录 PMC 作者稿的结果部分；点和线段按比例绘制。')


# ------------------------------------------------------------------ figures 02 and 03: the joint
SAG = [  # (tag position relative to the panel, structure point key, en, zh)
    ('fossa', 'Mandibular fossa', '下颌窝'),
    ('upper', 'Upper joint compartment (gliding)', '关节上腔（滑动）'),
    ('post-band', 'Articular disc: posterior band', '关节盘：后带'),
    ('disc', 'Articular disc: intermediate zone', '关节盘：中间带'),
    ('ant-band', 'Articular disc: anterior band', '关节盘：前带'),
    ('tubercle', 'Articular tubercle', '关节结节'),
    ('lower', 'Lower joint compartment (hinge)', '关节下腔（铰链）'),
    ('head', 'Head of the mandible (condyle)', '下颌头（髁突）'),
    ('neck', 'Neck of the mandible', '下颌颈'),
    ('retro', 'Retrodiscal tissue (bilaminar zone)', '盘后组织（双板区）'),
    ('postglenoid', 'Postglenoid tubercle', '关节后结节'),
    ('meatus', 'External acoustic meatus', '外耳道'),
    ('lp-sup', 'Lateral pterygoid, superior head', '翼外肌上头'),
    ('lp-inf', 'Lateral pterygoid, inferior head', '翼外肌下头'),
]
LIG = [  # (model point, en, zh)
    ((0.0065, 1.5745), 'Capsule', '关节囊'),
    ((0.0060, 1.5660), 'Lateral (temporomandibular) ligament', '外侧韧带（颞下颌韧带）'),
    ((0.0035, 1.5430), 'Stylomandibular ligament', '茎突下颌韧带'),
    ((0.0160, 1.5530), 'Sphenomandibular ligament (dashed)', '蝶下颌韧带（虚线）'),
    ((-0.0030, 1.5570), 'Styloid process', '茎突'),
    ((0.0135, 1.5765), 'Articular tubercle', '关节结节'),
    ((0.0105, 1.5235), 'Angle of the mandible', '下颌角'),
]


def soft_parts(f, p, cx, cy, k, n0):
    """Disc, retrodiscal tissue, front of the capsule and the two heads of the lateral pterygoid, redrawn here over
    the bones that tmj_sag draws (its own versions, drawn after element n0, are removed). In the chapter's figure 03:
    the superior head's upper edge crosses the lower edge of the articular tubercle; the dashed front of the capsule
    runs through the bone of the tubercle; the disc's thick posterior band sits behind the top of the condyle (about
    11 o'clock) and the two bands are equally thick; the retrodiscal tissue does not reach the temporal bone. Here, closed mouth as in chapter 1.2 and 3.2: posterior band over
    the crest of the condyle and thicker than the anterior band (about 3 mm against 2 mm), the capsule passes under
    the tubercle to the front margin of its articular surface, the superior head runs under the tubercle to the anterior band, and the retrodiscal tissue runs from the back of the
    fossa to the back of the neck. The chapter's figure also lays the disc directly on the condyle's cartilage (5k wide), so no lower
    compartment shows; here the cartilage is redrawn 3k wide and the disc sits 1.5 units higher, leaving a thin lower space."""
    def drop(e):
        return ('fill="#bcd6e6"' in e or ('stroke="#3f6f8f"' in e and 'fill="none"' in e)   # disc + its pencil twin
                or 'fill="#f2c9c4"' in e                                                     # retrodiscal tissue
                or ('stroke="#7a6f5c"' in e and 'stroke-dasharray="3 3"' in e)               # front of the capsule
                or ('stroke="#8fb4c9"' in e and ' A' in e))                                   # condyle cartilage (arc)
    f.p[n0:] = [e for e in f.p[n0:] if not drop(e)]
    P = lambda x, y: (cx + x * k, cy + y * k)
    HC = (0, -14); R = 34                      # head of the mandible, local units (tmj_sag, mouth closed)
    C, SPAN = 36, 89                           # disc centre and span in degrees from straight up, anterior positive

    def ring(u, outer):
        a = math.radians(C - SPAN / 2 + SPAN * u)
        w = 4.5 + (9.0 if u < 0.5 else 4.5) * abs(2 * u - 1) ** 1.6      # posterior band 13.5, anterior 9, middle 4.5
        r = R + 4.5 + (0.9 * w if outer else 0)
        return P(HC[0] + r * math.sin(a), HC[1] - r * math.cos(a))
    # condyle cartilage, thinner than tmj_sag's so that the lower compartment shows between it and the disc
    sa = [P(HC[0] + (R - 0.5) * math.sin(math.radians(t)), HC[1] - (R - 0.5) * math.cos(math.radians(t))) for t in range(-62, 63, 4)]
    f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % q for q in sa) + '" fill="none" stroke="#8fb4c9" stroke-width="%.1f" stroke-linecap="round" opacity=".8"/>' % (3 * k))
    us = [i / 20 for i in range(21)]
    poly = [ring(u, True) for u in us] + [ring(u, False) for u in reversed(us)]
    disc = T.blob(poly, 0.35)
    mid = lambda u: tuple((a + b) / 2 for a, b in zip(ring(u, True), ring(u, False)))
    post, ant = mid(0.0), mid(1.0)
    # retrodiscal tissue: upper lamina along the back of the fossa to the postglenoid region, lower lamina down the
    # back of the condyle to the neck
    retro = [ring(0.0, True), P(-20, -58), P(-38, -44), P(-54, -29), P(-63, -15), P(-50, 4), P(-31, 18),
             P(-35, 2), P(-38, -16), P(-31, -36), ring(0.0, False)]
    f.raw(f'<path d="{T.curve(retro)} Z" fill="#f2c9c4" stroke="#c0706a" stroke-width="1.4" opacity=".85"/>')
    f.path(disc, '#3f6f8f', 1.6, '#bcd6e6')
    # front of the capsule: from the anterior band under the tubercle to the front margin of its articular surface
    f.path(T.curve([ant, P(70, -10), P(96, 2), P(126, -8), P(150, -22), P(170, -39)]), '#7a6f5c', 1.4, dash='3 3', rough=False)
    col = T.COLOR['lateral-pterygoid']
    sup_top = [ant, P(66, -4), P(96, 9), P(140, 18), P(250, 28)]
    sup_bot = [P(250, 54), P(150, 36), P(80, 18), P(33, 0)]
    inf_top = [P(32, 8), P(90, 32), P(170, 58), P(250, 74)]
    inf_bot = [P(250, 124), P(150, 92), P(80, 62), P(34, 44)]
    for top, bot in ((sup_top, sup_bot), (inf_top, inf_bot)):
        f.path(T.curve(top) + ' L' + T.curve(bot)[1:] + ' Z', col, 1.6, T.tint(col), op=0.85)
    a_low = math.radians(C - SPAN / 2 + SPAN * 0.32)                       # lower compartment: between disc and condyle
    lower = P(HC[0] + (R + 2.5) * math.sin(a_low), HC[1] - (R + 2.5) * math.cos(a_low))
    p.update({'post-band': mid(0.04), 'disc': mid(0.5), 'ant-band': mid(0.93), 'lower': lower,
              'retro': P(-44, -18), 'lp-sup': P(215, 37), 'lp-inf': P(215, 96)})


def joint_fig(num, letters):
    """The chapter's figure 03 on a 1000 px canvas. letters=True: letters, no key (self-test)."""
    H = 1560 if letters else 1980
    if letters:
        f = Fig(num, 1000, H, 'Self-test: the temporomandibular joint and its ligaments', '自测：颞下颌关节及其韧带')
    else:
        f = Fig(num, 1000, H, 'Temporomandibular joint: sagittal section (mouth closed) and ligaments', '颞下颌关节：矢状切面（闭口位）与韧带')
    labels = [chr(65 + i) for i in range(len(SAG) + len(LIG))] if letters else [str(i + 1) for i in range(len(SAG) + len(LIG))]
    # panel A: sagittal section
    f.bi(40, 128, 'A. Sagittal section through the right joint, mouth closed, front to the right', 'A. 右侧关节矢状切面，闭口位，右侧为前方', 16, INK, 'start', '700', gap=20, zsize=13)
    cx, cy, k = 430, 470, 1.9
    T.clip_begin(f, 30, 165, 940, 545)
    n0 = len(f.p)
    p = T.tmj_sag(f, cx, cy, k, muscles=False)
    soft_parts(f, p, cx, cy, k, n0)
    f.end()
    p['upper'] = (521.0, 393.0)  # the upper compartment in front of the disc, where the gap is widest
    if DEBUG: print({kk: tuple(round(v, 1) for v in vv) for kk, vv in p.items()})
    # tag positions from a search that keeps every leader from crossing another or passing within 9 px of another dot
    pos = {'post-band': (260, 330), 'lower': (310, 215), 'fossa': (460, 215), 'disc': (510, 215), 'upper': (710, 215), 'ant-band': (700, 300),
           'tubercle': (930, 430), 'lp-sup': (930, 530), 'lp-inf': (930, 640), 'head': (560, 600), 'neck': (330, 690), 'meatus': (110, 680),
           'postglenoid': (110, 580), 'retro': (110, 280)}
    for i, (kk, en, zh) in enumerate(SAG):
        tag(f, *pos[kk], labels[i], p[kk])
    f.raw(f'<rect x="60" y="737" width="26" height="12" fill="#8fb4c9"/>')
    f.bi(96, 749, *(('Covering of the joint surfaces', '关节面的覆盖层') if letters else ('Fibrocartilage on the joint surfaces', '关节面的纤维软骨')), 13, INK, 'start', '600')  # the self-test legend does not give away quiz item 2
    f.raw(f'<path d="M560,743 L600,743" stroke="#7a6f5c" stroke-width="1.4" stroke-dasharray="3 3"/>')
    f.bi(610, 749, 'Front of the capsule', '关节囊前部', 13, INK, 'start', '600')
    y = 800
    if not letters:
        y = key(f, 40, 815, [(labels[i], en, zh) for i, (_, en, zh) in enumerate(SAG)], colw=470, dy=40) + 10
    # panel B: ligaments, lateral view from the 3D model
    yb = y + 30
    f.bi(40, yb, 'B. Ligaments of the right joint, seen from the right', 'B. 右侧关节的韧带，右侧面观', 16, INK, 'start', '700', gap=20, zsize=13)
    T.clip_begin(f, 40, yb + 40, 600, 720)
    st = T.Stage(f, 'lat', 0.012, -1.556, 360, yb + 320, 9000); L = st.L
    T.skull_lat(st, calvaria=False)
    st.shape('Sphenomandibular ligament', '#7a5aa6', '#d9cdea', 1.6, op=0.55, dash='5 4', outer=True)
    st.shape('Stylomandibular ligament', '#2f7f8f', '#c5e0e5', 1.6, op=0.9, outer=True)
    st.shape('Articular capsule of temporomandibular joint', '#8a6d3b', '#eadfc8', 1.6, op=0.85, outer=True)
    st.shape('Lateral temporomandibular ligament', '#b94334', '#efc4bd', 1.8, op=0.9, outer=True)
    f.end()
    lpos = [(250, yb + 90), (560, yb + 330), (110, yb + 560), (600, yb + 520), (90, yb + 360), (470, yb + 90), (310, yb + 690)]
    nudge = {1: (50, -15), 2: (25, 0), 5: (36, -8), 6: (26, -19)}  # tag points moved into the red band (lateral ligament), into the teal band (stylomandibular ligament), onto the bone of the tubercle and onto the angle
    pts = []
    for j, ((a, b), en, zh) in enumerate(LIG):
        pt = L(a, b); pt = (pt[0] + nudge.get(j, (0, 0))[0], pt[1] + nudge.get(j, (0, 0))[1]); pts.append(pt)
        tag(f, *lpos[j], labels[len(SAG) + j], pt)
    if DEBUG: print('lig pts', [tuple(round(v, 1) for v in q) for q in pts])
    if not letters:
        key(f, 660, yb + 120, [(labels[len(SAG) + j], en, zh) for j, (_, en, zh) in enumerate(LIG)], colw=330, rows=len(LIG), dy=52, size=12.5)
    f.h = yb + 900
    if letters:
        T.note(f, 40, yb + 800, ['Panel A is a schematic section; panel B is projected from the 3D model, with the dashed ligament seen through the ramus.'],
               ['A 图为示意切面；B 图由 3D 模型投影，虚线所示的韧带透过下颌支显示。'])
    else:
        T.note(f, 40, yb + 800, ['Panel A is a schematic section; panel B is projected from the 3D model, with the sphenomandibular ligament seen through the ramus.'],
               ['A 图为示意切面；B 图由 3D 模型投影，蝶下颌韧带透过下颌支显示。'])
    return f


def build(out_dir):
    set_out(out_dir)
    validity()
    joint_fig('02', False).save('颞下颌关节矢状切面与韧带-编号')
    joint_fig('03', True).save('颞下颌关节自测-字母')


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
