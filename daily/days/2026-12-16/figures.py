#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Week 10 Wednesday 2026-12-16: a teaching case of TMJ disc displacement without reduction (closed lock) (N-4) and the
mandibular and facial nerves (O-4), tmj chapter. Run via pipeline (figures step) or: python3 figures.py <out_dir>.

Figure 01 is the chapter's figure 13 drawn with the same joint code on a 1000 px canvas (the chapter figure is 1900 px wide, so its text
shows at about half size on the page), with its 'Condyle' leader moved onto the lower part of the condylar head (in the chapter figure it
ends inside the retrodiscal wedge), its retrodiscal leader ending lower in the wedge and its 'Click' label moved off the bone outline. Figure 02 is new: the case's mouth-opening values
against the thresholds the sources use, and the case on a timeline. Figures 03-06 are drawn with the chapter's figure
tools (library/tmj/figures/tools, read only): 03 is a branching tree of the mandibular nerve from chapter section 2.2;
04 redraws the chapter's figure 09 with the meningeal branch and the nerve to medial pterygoid leaving the short trunk
(chapter 2.2; the chapter figure starts them on the posterior division) and shows them in a schematic close-up; 05
redraws the chapter's figure 10 with numbered tags so the leaders do not cross; 06 redraws the left panel of the
chapter's figure 08 at 1000 px."""
import math, pathlib, sys
DAILY = pathlib.Path(__file__).resolve().parents[2]
REPO = DAILY.parent
sys.path.insert(0, str(DAILY))
from engine.figlib import *  # noqa: F401,F403
from engine.figlib.library import copy_library_figure  # noqa: E402
sys.path.insert(0, str(REPO / "library" / "tmj" / "figures" / "tools"))
import tmjfig as T  # noqa: E402

NUM = "#1f5f8b"      # number tags
DARK = "#5b5448"     # hand-drawn foramina (as in the chapter)
DEBUG = False


def numtag(f, x, y, n, to, col=NUM):
    """Numbered tag at (x, y) with a straight leader to figure point `to`."""
    dx, dy = to[0] - x, to[1] - y
    d = max((dx * dx + dy * dy) ** 0.5, 1.0)
    if d > 16:
        f.path(f"M{x + dx / d * 13:.1f},{y + dy / d * 13:.1f} L{to[0]:.1f},{to[1]:.1f}", col, 1.2, rough=False)
        f.circle(to[0], to[1], 3.0, col, "#fff", 1.1)
    f.circle(x, y, 12, col, "#fff", 2)
    f.text(x, y + 4.5, str(n), 13 if n < 10 else 11.5, "#fff", "middle", "700")


def key(f, x, y, items, colw=460, rows=None, dy=40, size=13):
    """Numbered bilingual key in columns; items = [(n, en, zh)]."""
    rows = rows or math.ceil(len(items) / 2)
    for i, (n, en, zh) in enumerate(items):
        cx, cy = x + (i // rows) * colw, y + (i % rows) * dy
        f.circle(cx + 10, cy - 5, 10, NUM, "#fff", 1.6)
        f.text(cx + 10, cy - 1, str(n), 11 if n < 10 else 10, "#fff", "middle", "700")
        f.bi(cx + 28, cy, en, zh, size, INK, "start", "600", gap=size + 3, zsize=size - 1)
    return y + rows * dy


def v3_anatomy():
    f = Fig('04', 1000, 1682, 'Mandibular nerve (CN V3): branches in the infratemporal fossa', '下颌神经（CN V3）：颞下窝内的分支')
    T.clip_begin(f, 40, 110, 920, 918)
    st = T.Stage(f, 'lat', 0.035, -1.550, 500, 569, 10200); L = st.L
    T.skull_lat(st, op=0.55)
    st.muscle('lateral-pterygoid', op=0.22)
    fo = L(0.0142, 1.5797)
    f.raw(f'<ellipse cx="{fo[0]:.1f}" cy="{fo[1]:.1f}" rx="11" ry="4.5" fill="{DARK}" opacity=".8"/>')
    T.cord(f, st.curve3('Chorda tympani')[0][:6], '#b06fb0', 2.4, dash='6 4')
    hand = {
        'meningeal': [L(0.0144, 1.5788), L(0.0105, 1.5800), L(0.0060, 1.5850), L(0.0040, 1.5900)],
        'mp': [L(0.0148, 1.5778), L(0.0185, 1.5705), L(0.0230, 1.5620), L(0.0260, 1.5560)],
        'masseteric': [L(0.021, 1.568), L(0.027, 1.5625), L(0.031, 1.557)],
        'dt-post': [L(0.020, 1.570), L(0.018, 1.583), L(0.012, 1.602)], 'dt-ant': [L(0.021, 1.568), L(0.030, 1.580), L(0.036, 1.602)],
        'lp': [L(0.021, 1.568), L(0.0225, 1.5675), L(0.0235, 1.5678)],
        'at': [L(0.0175, 1.571), L(0.009, 1.566), L(0.003, 1.5655), L(-0.001, 1.573), L(-0.001, 1.590), L(0.001, 1.606)]}
    for k, pts in hand.items():
        if k not in ('meningeal', 'mp'): T.cord(f, pts, T.NERVE, 3.0)
    for nm, sp, w in [('Trigeminal nerve (V)', [1], 6), ('Anterior division of mandibular nerve', None, 5), ('Posterior division of mandibular nerve', None, 5),
                      ('Buccal nerve', None, 3.4), ('Inferior alveolar nerve', None, 3.2), ('Mental nerve', None, 3.2)]:
        st.cord(nm, w=w, splines=sp)
    # nerve to mylohyoid: the model starts it at the mandibular foramen; chapter 2.2 has it leave the inferior alveolar
    # nerve before the nerve enters the foramen, so its start is drawn by hand above and behind the foramen
    my = st.curve3('Nerve to mylohyoid muscle')
    hand['mylohyoid'] = [(340.3, 578.0), (329, 596), (325, 616), (331, 640), (347, 668), (372, 703), (402, 735)] + list(my[0][3:])
    T.cord(f, hand['mylohyoid'], T.NERVE, 3.0)
    T.cord(f, my[1], T.NERVE, 3.0)
    # lingual nerve: stays in front of the inferior alveolar nerve and clear of the mandibular foramen (chapter 2.2);
    # the chapter's figure 09 draws its upper part behind the inferior alveolar nerve and across the foramen
    hand['lingual'] = [(319.2, 362.0), (352, 425), (370, 520), (392, 620), (430, 700), (500, 790), (560, 850), (592.8, 868.6), (687.8, 842.1), (770.9, 836.1)]
    T.cord(f, hand['lingual'], T.NERVE, 3.6)
    # chorda tympani: the model curve ends below the lateral pterygoid; its last part is drawn by hand to meet the lingual
    # nerve inside the shaded lower head (chapter 2.2: the chorda joins the lingual nerve deep to the lateral pterygoid)
    hand['ct-end'] = [st.curve3('Chorda tympani')[0][5], (356.5, 441.9)]
    T.cord(f, hand['ct-end'], '#b06fb0', 2.4, dash='6 4', smooth=False)
    mfo = L(0.0195, 1.546); f.raw(f'<ellipse cx="{mfo[0]:.1f}" cy="{mfo[1]:.1f}" rx="8" ry="11" fill="none" stroke="{DARK}" stroke-width="2"/>')
    mef = L(0.067, 1.510); f.raw(f'<ellipse cx="{mef[0]:.1f}" cy="{mef[1]:.1f}" rx="7" ry="6" fill="none" stroke="{DARK}" stroke-width="2"/>')
    if DEBUG: st.grid(-0.01, 0.09, 1.50, 1.60, 0.005)
    f.end()
    return f, st, hand, fo, mfo, mef




V3_ITEMS = [
    (1, 'Foramen ovale', '卵圆孔'),
    (2, 'Mandibular nerve trunk', '下颌神经主干'),
    (3, 'Meningeal branch (back through the foramen spinosum)', '脑膜支（经棘孔返回颅内）'),
    (4, 'Nerve to medial pterygoid (from the trunk)', '翼内肌神经（发自主干）'),
    (5, 'Anterior division', '前干'),
    (6, 'Masseteric nerve (through the mandibular notch)', '咬肌神经（穿下颌切迹）'),
    (7, 'Deep temporal nerves (to temporalis)', '颞深神经（至颞肌）'),
    (8, 'Nerve to lateral pterygoid', '翼外肌神经'),
    (9, 'Buccal nerve (sensory, to the cheek)', '颊神经（感觉，至面颊）'),
    (10, 'Posterior division', '后干'),
    (11, 'Auriculotemporal nerve (behind the joint, then up)', '耳颞神经（经关节后方，再沿耳前上行）'),
    (12, 'Lingual nerve (anterior two-thirds of the tongue)', '舌神经（舌前三分之二）'),
    (13, 'Chorda tympani (CN VII) joins the lingual nerve', '鼓索（CN VII）加入舌神经'),
    (14, 'Inferior alveolar nerve, entering the mandibular foramen', '下牙槽神经，进入下颌孔'),
    (15, 'Nerve to mylohyoid (mylohyoid, anterior belly of digastric)', '下颌舌骨肌神经（下颌舌骨肌、二腹肌前腹）'),
    (16, 'Inferior dental branches (lower teeth)', '下牙支（下牙）'),
    (17, 'Mental nerve, leaving the mental foramen', '颏神经，出颏孔'),
]


def v3_inset(f, x, y, w=262, h=262):
    """Close-up of the short trunk below the foramen ovale (schematic, not to scale)."""
    f.box(x, y, w, h, '#365e91', '#fffdf7')
    f.bi(x + 12, y + 24, 'Close-up of the trunk (schematic)', '主干放大（示意）', 13, '#365e91', 'start', '700', gap=17, zsize=12)
    cx = x + 118
    fo = (cx, y + 80)
    f.raw(f'<ellipse cx="{fo[0]:.1f}" cy="{fo[1]:.1f}" rx="22" ry="7" fill="{DARK}" opacity=".8"/>')
    T.cord(f, [(cx - 6, y + 56), (cx, fo[1]), (cx + 2, y + 150)], T.NERVE, 7, smooth=True)
    fork = (cx + 2, y + 150)
    T.cord(f, [fork, (cx + 40, y + 200), (cx + 62, y + 238)], T.NERVE, 5.5)   # anterior division
    T.cord(f, [fork, (cx - 4, y + 200), (cx - 8, y + 248)], T.NERVE, 5.5)     # posterior division
    men = [(cx + 1, y + 104), (cx - 40, y + 98), (cx - 72, y + 74)]
    mp = [(cx + 2, y + 124), (cx + 40, y + 136), (cx + 96, y + 146)]
    T.cord(f, men, T.NERVE, 3.2); T.cord(f, mp, T.NERVE, 3.2)
    f.bi(fo[0] + 30, fo[1] + 4, 'Foramen ovale', '卵圆孔', 11, ZH, 'start', '600', gap=13, zsize=10)
    f.bi(cx + 50, y + 186, 'Anterior division', '前干', 10.5, ZH, 'start', '600', gap=13, zsize=10)
    f.bi(cx - 14, y + 232, 'Posterior division', '后干', 10.5, ZH, 'end', '600', gap=13, zsize=10)
    return {'fo': fo, 'trunk': (cx + 1, y + 138), 'men': men[-1], 'mp': mp[-1], 'ant': (cx + 50, y + 217), 'post': (cx - 6, y + 225)}


def v3_full(tags):
    f, st, hand, fo, mfo, mef = v3_anatomy()
    L = st.L
    ins = v3_inset(f, 690, 122)
    for n, tp, to in tags(st, hand, fo, mfo, mef, ins):
        numtag(f, tp[0], tp[1], n, to)
    y = key(f, 40, 1068, V3_ITEMS, colw=470, rows=9, dy=38, size=13)
    T.note(f, 40, y + 14, ['Redrawn on the base art of the chapter\'s figure 09, right side. Drawn by hand: auriculotemporal, masseteric and deep temporal nerves, nerve to lateral pterygoid, lingual nerve.',
                           'The meningeal branch and the nerve to medial pterygoid leave the short trunk below the foramen ovale (chapter 2.2); they are shown only in the close-up.',
                           'The lateral pterygoid is shown faintly; the nerve lies deep to it. Purple dashed line: chorda tympani.',
                           'The end of the chorda tympani is drawn by hand so that it joins the lingual nerve deep to the lateral pterygoid (chapter 2.2).',
                           'The nerve to mylohyoid is moved by hand to leave the inferior alveolar nerve above the mandibular foramen (chapter 2.2); the 3D model starts it at the foramen.'],
           ['用章节图 09 的底图重画，右侧。手工绘制：耳颞神经、咬肌神经、颞深神经、翼外肌神经和舌神经。', '脑膜支和翼内肌神经在卵圆孔下方发自短主干（章节 2.2 节），只在放大图中画出。', '翼外肌以浅色显示，下颌神经位于其深面。紫色虚线：鼓索。',
            '鼓索末段为手工绘制，使它在翼外肌深面加入舌神经（章节 2.2 节）。',
            '下颌舌骨肌神经的起点为手工移动，使它在下颌孔上方从下牙槽神经发出（章节 2.2 节）；3D 模型中它从下颌孔处发出。'], size=12)
    return f


VII_ITEMS = [
    (1, 'Inside the temporal bone (dashed line): facial canal', '颞骨内（虚线）：面神经管'),
    (2, 'Stylomastoid foramen', '茎乳孔'),
    (3, 'Posterior auricular nerve (occipital belly)', '耳后神经（至枕腹）'),
    (4, 'Branches to the posterior belly of digastric and stylohyoid', '至二腹肌后腹和茎突舌骨肌的分支'),
    (5, 'Parotid gland (crossed, not supplied)', '腮腺（穿过但不支配）'),
    (6, 'Temporal branches → frontal belly, upper orbicularis oculi', '颞支 → 额腹、眼轮匝肌上部'),
    (7, 'Zygomatic branches → lower orbicularis oculi', '颧支 → 眼轮匝肌下部'),
    (8, 'Buccal branches → buccinator, orbicularis oris, zygomaticus major', '颊支 → 颊肌、口轮匝肌、颧大肌'),
    (9, 'Marginal mandibular branch → lower lip and chin', '下颌缘支 → 下唇和颏部'),
    (10, 'Cervical branch → platysma', '颈支 → 颈阔肌'),
]


def vii_anatomy(debug=False):
    f = Fig('05', 1000, 1730, 'Facial nerve (CN VII): course and five terminal branches', '面神经（CN VII）：走行与五条终末支')
    T.clip_begin(f, 40, 110, 920, 900)
    st = T.Stage(f, 'lat', 0.014, -1.568, 500, 560, 5600); L = st.L
    T.skin_lat(st); T.skull_lat(st, op=0.5)
    st.shape('Parotid gland', '#9a8f7c', '#e8dcc6', 1.5, op=0.75, outer=True)
    T.ear_lat(st, op=0.6)
    fn = st.curve3('Facial nerve (VII)')
    exit_i = min(range(len(fn[0])), key=lambda i: math.dist(fn[0][i], L(-0.008, 1.559)))
    T.cord(f, fn[0][:exit_i + 1], T.NERVE, 3, dash='5 4', op=0.75)
    T.cord(f, fn[0][exit_i:], T.NERVE, 4.6)
    for i in (1, 4, 5, 6, 8): T.cord(f, fn[i], T.NERVE, 3.6)
    # the model splits the trunks at the stylomastoid foramen; chapter 2.3 has the nerve divide inside the parotid,
    # so the upper trunk (and the zygomatic-temporal stem off it) and the cervical branch start inside the gland
    T.cord(f, [fn[0][19]] + fn[2][2:], T.NERVE, 3.6)
    T.cord(f, [fn[0][18]] + fn[3][5:], T.NERVE, 3.6)
    T.cord(f, [fn[3][5]] + fn[7][2:], T.NERVE, 3.6)
    pa = [L(-0.008, 1.559), L(-0.022, 1.566), L(-0.036, 1.580), L(-0.052, 1.592)]
    T.cord(f, pa, T.NERVE, 3)
    dg = [L(-0.006, 1.557), L(-0.004, 1.548), L(0.001, 1.540)]
    T.cord(f, dg, T.NERVE, 2.6)
    sm = L(-0.008, 1.559); f.circle(sm[0], sm[1], 7, DARK, '#fff', 2)
    if debug: st.grid(-0.07, 0.10, 1.48, 1.66, 0.01)
    f.end()
    return f, st, fn, pa, dg, sm


def vii_full():
    f, st, fn, pa, dg, sm = vii_anatomy()
    L = st.L
    tags = [(1, (390, 420), fn[0][4]), (2, (330, 680), sm), (3, (200, 580), pa[2]), (4, (400, 790), dg[-1]),
            (5, (440, 870), (470, 722)), (6, (740, 215), fn[8][-1]), (7, (840, 300), fn[7][-1]), (8, (935, 690), fn[5][-3]),
            (9, (775, 905), fn[0][-1]), (10, (560, 935), fn[2][-2])]
    for n, tp, to in tags: numtag(f, tp[0], tp[1], n, to)
    y = key(f, 40, 1058, VII_ITEMS, colw=470, rows=5, dy=38, size=13)
    y = T.card(f, 40, y + 6, 920, 'Greater petrosal nerve: lacrimal gland and glands of the nose and palate. Nerve to stapedius: damps loud sound. Chorda tympani: taste from the anterior two-thirds of the tongue; submandibular and sublingual glands.',
               '岩大神经：泪腺及鼻、腭腺体。镫骨肌神经：缓冲强声。鼓索：舌前三分之二的味觉；下颌下腺和舌下腺。', T.NERVE, 13, ('Branches inside the temporal bone (not drawn)', '颞骨内的分支（图中未画）'))
    y = T.card(f, 40, y, 920, 'From top to bottom: Temporal, Zygomatic, Buccal, Marginal mandibular, Cervical ("To Zanzibar By Motor Car").',
               '从上到下：颞支、颧支、颊支、下颌缘支、颈支（英文口诀 To Zanzibar By Motor Car）。', INK, 13, ('Order of the five branches', '五条终末支的顺序'))
    T.note(f, 40, y + 18, ['Redrawn on the base art of the chapter\'s figure 10, right side; the nerve lines follow the 3D model.',
                           'The posterior auricular nerve and the branches to digastric and stylohyoid are added by hand.',
                           'The starts of the upper trunk and of the cervical branch are moved by hand so that the nerve divides inside the parotid gland into an upper and a lower trunk (chapter 2.3).',
                           'In the 3D model the nerve divides at the stylomastoid foramen.'],
           ['用章节图 10 的底图重画，右侧；神经走行依照 3D 模型。', '耳后神经以及到二腹肌后腹、茎突舌骨肌的分支为手工添加。',
            '上干和颈支的起点为手工移动，使面神经在腮腺内分为上、下两干（章节 2.3 节）。',
            '3D 模型中面神经在茎乳孔处就分干。'], size=12)
    return f


V1C, V2C, V3C, CC = '#365e91', '#4f8a4a', '#7a5aa6', '#8d8779'


def poly(st, pts): return 'M' + ' L'.join('%.1f,%.1f' % st.L(*p) for p in pts) + ' Z'


def skin_fig():
    """Left panel of the chapter's figure 08 (skin territories), redrawn at 1000 px with the chapter's zones."""
    f = Fig('06', 1000, 1110, 'Skin supplied by the three trigeminal divisions and by C2–C3', '三叉神经三个分支与 C2–C3 的皮肤分布')
    T.clip_begin(f, 40, 110, 920, 690)
    st = T.Stage(f, 'lat', 0.0, -1.62, 500, 400, 2850); L = st.L
    cid = f.id('skin')
    f.raw(f'<clipPath id="{cid}"><path d="{st.d(st.rings("skin"))}"/></clipPath><g clip-path="url(#{cid})">')
    f.raw('<rect x="0" y="100" width="1000" height="1100" fill="#f7efe2"/>')
    zones = [
        (V1C, [(-0.02, 1.76), (0.14, 1.76), (0.14, 1.566), (0.113, 1.566), (0.087, 1.600), (0.060, 1.598), (0.045, 1.630), (0.0, 1.700)]),
        (V2C, [(0.060, 1.598), (0.087, 1.600), (0.113, 1.566), (0.14, 1.566), (0.14, 1.546), (0.083, 1.545), (0.060, 1.560), (0.040, 1.585), (0.030, 1.620), (0.045, 1.630)]),
        (V3C, [(0.083, 1.545), (0.14, 1.546), (0.14, 1.47), (0.075, 1.492), (0.040, 1.512), (0.012, 1.540), (-0.002, 1.575), (-0.012, 1.610), (-0.020, 1.660), (0.0, 1.700),
               (0.045, 1.630), (0.030, 1.620), (0.040, 1.585), (0.060, 1.560)]),
        (CC, [(-0.002, 1.575), (0.012, 1.540), (0.040, 1.512), (0.075, 1.492), (0.14, 1.47), (0.14, 1.40), (-0.16, 1.40), (-0.16, 1.76), (-0.02, 1.76), (0.0, 1.700),
              (-0.020, 1.660), (-0.012, 1.610)])]
    for col, pts in zones: f.raw(f'<path d="{poly(st, pts)}" fill="{col}" fill-opacity=".30" stroke="{col}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    f.end()
    st.shape('skin', T.SKIN, 'none', 1.8, rough=False)
    T.ear_lat(st, op=0.9)
    eye = L(0.074, 1.598); f.raw(f'<path d="M{eye[0] - 22:.1f},{eye[1]:.1f} q22,-14 44,0 q-22,12 -44,0" fill="#fff" stroke="#6b6458" stroke-width="1.4"/><circle cx="{eye[0] + 4:.1f}" cy="{eye[1]:.1f}" r="5" fill="#6b6458"/>')
    mo = L(0.085, 1.545); f.raw(f'<path d="M{mo[0]:.1f},{mo[1]:.1f} l30,3" stroke="#6b6458" stroke-width="1.6"/>')
    for col, code, p in [(V1C, 'V1', L(0.06, 1.66)), (V2C, 'V2', L(0.072, 1.572)), (V3C, 'V3', L(0.055, 1.522)), (CC, 'C2–C3', L(-0.05, 1.62))]:
        f.text(p[0], p[1], code, 26, T.shade(col, 0.75), 'middle', '700')
    f.text(*L(-0.012, 1.512), 'C2–C3', 18, T.shade(CC, 0.7), 'middle', '700')
    f.end()
    y = 840
    for col, en, zh in [(V1C, 'V1 Ophthalmic nerve: forehead and scalp to the vertex, upper eyelid, cornea, bridge and tip of the nose', 'V1 眼神经：前额和头皮至头顶、上睑、角膜、鼻背和鼻尖'),
                        (V2C, 'V2 Maxillary nerve: lower eyelid, side of the nose, cheek, upper lip', 'V2 上颌神经：下睑、鼻侧、面颊、上唇'),
                        (V3C, 'V3 Mandibular nerve: lower lip, chin, lower jaw, the area in front of the ear and the temple', 'V3 下颌神经：下唇、颏部、下颌、耳前区和颞部'),
                        (CC, 'Skin over the angle of the mandible: C2–C3 (cervical plexus), not CN V', '下颌角表面的皮肤：C2–C3（颈丛），不是 CN V')]:
        f.raw(f'<rect x="40" y="{y - 13}" width="26" height="16" rx="3" fill="{col}" fill-opacity=".30" stroke="{col}" stroke-dasharray="4 3"/>')
        f.bi(78, y, en, zh, 14, T.shade(col, 0.7) if col == CC else col, 'start', '600', gap=18, zsize=13)
        y += 46
    T.note(f, 40, y + 6, ['Redrawn from the left panel of the chapter\'s figure 08, right lateral view. Borders between the zones are schematic.'],
           ['按章节图 08 左图重画，右侧面观。分区边界为示意。'], size=12)
    return f


MOT, SEN, JNT = '#b94334', '#365e91', '#2b6c7c'


def badge(f, x, y, txt, col):
    w = 9 + len(txt) * 7.2
    f.raw(f'<rect x="{x:.1f}" y="{y - 13:.1f}" width="{w:.1f}" height="18" rx="9" fill="{col}"/>')
    f.text(x + w / 2, y, txt, 11, '#fff', 'middle', '700')
    return x + w + 6


PUNCT = '，。；：、）」』！？'


def wrap_zh(text, n):
    """Wrap Chinese text at n characters without starting a line with punctuation."""
    lines, i = [], 0
    while i < len(text):
        j = min(i + n, len(text))
        while j < len(text) and text[j] in PUNCT: j += 1
        lines.append(text[i:j]); i = j
    return lines


def pcard(f, x, y, w, en, zh, col=INK, size=12.5, title=None, fill='#fffdf7'):
    """Like the chapter's card(), with Chinese lines that never start with punctuation."""
    le, lz = T.wrap(en, int((w - 30) / (size * 0.52))), wrap_zh(zh, int((w - 30) / size))
    th = 44 if title else 0
    h = 20 + th + (len(le) + len(lz)) * (size + 6)
    f.box(x, y, w, h, col, fill)
    ty = y + 24
    if title:
        f.bi(x + 14, ty, title[0], title[1], size + 2, col, 'start', '700'); ty += th
    for ln in le: f.text(x + 14, ty, ln, size, INK, 'start', '600'); ty += size + 6
    for ln in lz: f.text(x + 14, ty, ln, size - 1, ZH, 'start', '400', 'zh-CN'); ty += size + 6
    return y + h + 10


def tcard(f, x, y, w, title, en, zh, kinds):
    """Branch card: title, badges (M motor, S sensory, J joint), then the chapter's text."""
    y2 = pcard(f, x, y, w, en, zh, INK, 12.5, title)
    bx = x + w - 10
    for k in reversed(kinds):
        txt, col = {'M': ('motor 运动', MOT), 'S': ('sensory 感觉', SEN), 'J': ('jaw joint 关节', JNT)}[k]
        bw = 9 + len(txt) * 7.2
        badge(f, bx - bw, y + 26, txt, col); bx -= bw + 6
    return y2


def v3_tree():
    f = Fig('03', 1000, 1380, 'Mandibular nerve (CN V3): the branches as a tree', '下颌神经（CN V3）：分支树')
    N = T.NERVE
    tx = 500
    fo_y = 140
    f.raw(f'<ellipse cx="{tx}" cy="{fo_y}" rx="34" ry="11" fill="{DARK}" opacity=".85"/>')
    f.bi(tx + 46, fo_y + 5, 'Foramen ovale', '卵圆孔', 13, ZH, 'start', '600', gap=16, zsize=12)
    T.cord(f, [(tx, 112), (tx, 290)], N, 9, smooth=False)
    f.bi(tx - 16, 232, 'Short trunk', '短主干', 13, INK, 'end', '700', gap=16, zsize=12)
    # trunk branches
    yb = tcard(f, 40, 160, 360, ('Meningeal branch', '脑膜支'), 'Back through the foramen spinosum to the dura of the middle cranial fossa.', '经棘孔返回颅内，支配颅中窝的硬脑膜。', ['S'])
    T.cord(f, [(tx, 186), (400, 186)], N, 3.4, smooth=False)
    tcard(f, 600, 160, 360, ('Nerve to medial pterygoid', '翼内肌神经'), 'Medial pterygoid, and also tensor veli palatini and tensor tympani.', '翼内肌，也支配腭帆张肌和鼓膜张肌。', ['M'])
    T.cord(f, [(tx, 205), (600, 205)], N, 3.4, smooth=False)
    # fork
    fy = 290
    PX, AX = 60, 540
    T.cord(f, [(tx, fy), (PX, fy + 40)], N, 7, smooth=False)
    T.cord(f, [(tx, fy), (AX, fy + 40)], N, 5, smooth=False)
    f.bi(PX + 16, fy + 78, 'Posterior division: large, mostly sensory', '后干：较粗，以感觉为主', 16, INK, 'start', '700', gap=19, zsize=13)
    f.bi(AX + 16, fy + 78, 'Anterior division: small, mostly motor', '前干：较细，以运动为主', 16, INK, 'start', '700', gap=19, zsize=13)
    cw = 410
    # posterior division column
    y = fy + 118
    post = [(('Auriculotemporal nerve', '耳颞神经'), 'Two roots encircle the middle meningeal artery; it passes behind the neck of the mandible and the joint and climbs in front of the ear. Back of the joint capsule, tragus, external acoustic meatus, outer surface of the eardrum, skin of the temple; carries secretory fibres to the parotid gland (from CN IX, relayed in the otic ganglion).',
             '两个根环绕脑膜中动脉；经下颌颈和关节的后方，在耳前上行。支配关节囊后部、耳屏、外耳道、鼓膜外面和颞部皮肤；带有到腮腺的分泌纤维（来自 CN IX，在耳神经节换元）。', ['S', 'J']),
            (('Lingual nerve', '舌神经'), 'Runs deep to the lateral pterygoid, where the chorda tympani (CN VII) joins it. General sensation from the anterior two-thirds of the tongue, the floor of the mouth and the inner gum; taste and the fibres for the submandibular and sublingual glands belong to the chorda tympani.',
             '走在翼外肌深面，鼓索（CN VII）在此加入。传导舌前三分之二、口底和舌侧牙龈的一般感觉；味觉以及到下颌下腺、舌下腺的纤维属于鼓索。', ['S']),
            (('Inferior alveolar nerve', '下牙槽神经'), 'Runs between the ramus and the sphenomandibular ligament, enters the mandibular foramen and supplies the lower teeth; ends as the mental nerve, which leaves the mental foramen for the chin and lower lip.',
             '走在下颌支与蝶下颌韧带之间，进入下颌孔，支配下牙；末端成为颏神经，出颏孔分布于颏部和下唇。', ['S'])]
    ys = []
    for title, en, zh, kinds in post:
        ys.append(y); y = tcard(f, PX + 26, y, cw, title, en, zh, kinds)
    # nerve to mylohyoid from the inferior alveolar nerve, before the foramen
    ymh = y + 14
    ymh_end = tcard(f, PX + 76, ymh, cw - 50, ('Nerve to mylohyoid', '下颌舌骨肌神经'),
                    'Given off by the inferior alveolar nerve before it enters the mandibular foramen; supplies mylohyoid and the anterior belly of digastric.',
                    '下牙槽神经进入下颌孔之前发出；支配下颌舌骨肌和二腹肌前腹。', ['M'])
    T.cord(f, [(PX, fy + 40), (PX, ys[-1] + 22)], N, 5, smooth=False)
    for yy in ys: T.cord(f, [(PX, yy + 22), (PX + 26, yy + 22)], N, 3.4, smooth=False)
    T.cord(f, [(PX + 50, y - 10), (PX + 50, ymh + 22), (PX + 76, ymh + 22)], N, 2.6, smooth=False)
    # anterior division column
    y = fy + 118
    ant = [(('Masseteric nerve', '咬肌神经'), 'Passes above the lateral pterygoid and through the mandibular notch to the deep surface of masseter; gives a branch to the front of the joint.',
            '从翼外肌上方经过，穿下颌切迹到咬肌深面；发出一支到关节前部。', ['M', 'J']),
           (('Deep temporal nerves', '颞深神经'), 'An anterior and a posterior nerve climb to the deep surface of temporalis.', '前、后两条，上行至颞肌深面。', ['M']),
           (('Nerve to lateral pterygoid', '翼外肌神经'), 'Supplies both heads.', '支配上、下两头。', ['M']),
           (('Buccal nerve', '颊神经'), 'Passes between the two heads of the lateral pterygoid to the skin of the cheek and the mucosa and gum inside it. It does not supply buccinator.',
            '从翼外肌两头之间穿出，分布于面颊皮肤及其内面的黏膜和牙龈。它不支配颊肌。', ['S'])]
    ys = []
    for title, en, zh, kinds in ant:
        ys.append(y); y = tcard(f, AX + 26, y, cw, title, en, zh, kinds)
    T.cord(f, [(AX, fy + 40), (AX, ys[-1] + 22)], N, 4, smooth=False)
    for yy in ys: T.cord(f, [(AX, yy + 22), (AX + 26, yy + 22)], N, 3.4, smooth=False)
    yl = max(y, ymh_end) + 20
    T.note(f, 40, yl, ['From this week\'s chapter, section 2.2. A branching diagram: it shows where each nerve comes from, not where it lies (figure 04).',
                       'Badges: motor or sensory as the chapter describes each branch; "jaw joint" marks the two nerves the chapter names for the joint.'],
           ['取自本周章节 2.2 节。这是分支示意图：表示每条神经从哪里发出，不表示它的位置（见图 04）。',
            '标签：运动或感觉按章节对各分支的描述；“关节”标出章节点名支配颞下颌关节的两条神经。'], size=12)
    return f


def v3_tags(st, hand, fo, mfo, mef, ins):
    L = st.L
    ct = st.curve3('Chorda tympani')[0]
    pdv = st.curve3('Posterior division of mandibular nerve')[0]
    adv = st.curve3('Anterior division of mandibular nerve')[0]
    return [
        (1, (215, 262), (279, 266)),
        (2, (225, 325), L(0.0147, 1.5783)),
        (3, (ins['men'][0] - 20, ins['men'][1] + 42), ins['men']),
        (4, (ins['mp'][0] + 30, ins['mp'][1] - 4), ins['mp']),
        (5, (406, 457), (adv[1][0] + (adv[2][0] - adv[1][0]) * 0.8, adv[1][1] + (adv[2][1] - adv[1][1]) * 0.8)),
        (6, (560, 600), hand['masseteric'][-1]),
        (7, (560, 210), hand['dt-ant'][1]),
        (8, (420, 355), hand['lp'][-1]),
        (9, (530, 735), st.curve3('Buccal nerve')[0][3]),
        (10, (280, 329), (pdv[0][0] + (pdv[1][0] - pdv[0][0]) * 0.8, pdv[0][1] + (pdv[1][1] - pdv[0][1]) * 0.8)),
        (11, (80, 300), hand['at'][3]),
        (12, (560, 800), hand['lingual'][4]),
        (13, (225, 565), (316.0, 445.5)),
        (14, (377, 630), mfo),
        (15, (470, 1000), st.curve3('Nerve to mylohyoid muscle')[1][2]),
        (16, (779, 815), st.curve3('Inferior alveolar nerve')[3][-1]),
        (17, (826, 877), mef),
    ]




# ------------------------------------------------------------------ 02 the case: opening against the thresholds, chin path, timeline
OVERLAP = 2                     # vertical incisal overlap in this case (mm)
VISITS = [  # label, pain-free, max unassisted, max assisted (all measured edge to edge, mm)
    (('Day 10 (first visit)', '第 10 天（首诊）'), 24, 30, 31),
    (('Week 8 (review)', '第 8 周（复查）'), 34, 37, 39),
]
CASE_C, OVER_C, PF_C = '#9b3b2f', '#d9a79e', '#c9b48a'
MM0, MM1, RX0, RX1 = 0, 60, 300, 930     # ruler: mm range and x range
THRESH = [(40, 'DC/TMD: assisted opening including the overlap under 40 mm means "with limited opening"', 'DC/TMD：含覆咬合的被动辅助张口度小于 40 mm，即“伴张口受限”', '#1f5f8b'),
          (30, 'MSD Manual: when the disc does not reduce, the jaw opens about 30 mm or less. UK guideline: opening under 30 mm is one feature of severe arthrogenous TMD, for early referral to oral and maxillofacial surgery', 'MSD 手册：关节盘不可复时，张口约 30 mm 或更小。英国指南：张口小于 30 mm 是重度关节源性 TMD 的表现之一，应尽早转诊口腔颌面外科', '#7a5aa6'),
          (25, 'UK guideline: under 25 years old and under 25 mm means urgent referral to oral and maxillofacial surgery', '英国指南：25 岁以下且小于 25 mm，需紧急转诊口腔颌面外科', '#b94334')]


def mmx(v): return RX0 + (v - MM0) * (RX1 - RX0) / (MM1 - MM0)


def ruler(f, y):
    f.path(f'M{RX0},{y} L{RX1},{y}', INK, 1.4, rough=False)
    for v in range(0, 61, 5):
        x = mmx(v)
        f.path(f'M{x:.1f},{y} L{x:.1f},{y + (8 if v % 10 == 0 else 5)}', INK, 1.2, rough=False)
        if v % 10 == 0: f.text(x, y + 24, str(v), 13, INK, 'middle', '600')
    f.text(RX1 - 4, y + 44, 'mm', 13, INK, 'end', '600')


def opening_panel(f, y0):
    f.bi(40, y0, 'A. Mouth opening, measured between the upper and lower incisal edges', 'A. 张口度：上下切牙切缘之间的距离', 16, INK, 'start', '700', gap=20, zsize=13)
    y = y0 + 62
    ytop = y - 22
    for (a, b), en, zh, col in [((40, 50), 'Normal, this week\'s chapter', '正常，本周章节', '#4f8a4a'),
                                ((45, 50), 'Normal, MSD Manual', '正常，MSD 手册', '#2b6c7c')]:
        f.raw(f'<rect x="{mmx(a):.1f}" y="{y - 13}" width="{mmx(b) - mmx(a):.1f}" height="16" rx="4" fill="{col}" fill-opacity=".25" stroke="{col}"/>')
        f.text(RX0 - 14, y, f'{en} · {zh}', 12.5, col, 'end', '600')
        f.text(mmx(b) + 8, y, f'{a}–{b} mm', 12, col, 'start', '600')
        y += 30
    y += 14
    for (lab, pf, un, asst) in VISITS:
        f.text(40, y + 2, f'{lab[0]} · {lab[1]}', 13.5, CASE_C, 'start', '700')
        y += 26
        for k, (val, en, zh) in enumerate([(pf, 'Pain-free', '无痛'), (un, 'Unassisted', '主动'), (asst, 'Assisted', '被动辅助')]):
            col = PF_C if k == 0 else CASE_C
            f.raw(f'<rect x="{RX0}" y="{y - 10}" width="{mmx(val) - RX0:.1f}" height="13" fill="{col}" fill-opacity="{0.6 if k == 0 else 0.85}"/>')
            if k:
                f.raw(f'<rect x="{mmx(val):.1f}" y="{y - 10}" width="{mmx(val + OVERLAP) - mmx(val):.1f}" height="13" fill="{OVER_C}" stroke="{CASE_C}" stroke-width=".8" stroke-dasharray="2 2"/>')
                txt = f'{en} {zh}  {val} + {OVERLAP} = {val + OVERLAP}'
            else:
                txt = f'{en} {zh}  {val}'
            f.text(RX0 - 14, y + 1, txt, 12, '#7a6a45' if k == 0 else CASE_C, 'end', '600')
            y += 24
        y += 20
    ybot = y - 14
    ruler(f, ybot)
    for v, en, zh, col in THRESH:
        x = mmx(v)
        f.path(f'M{x:.1f},{ytop} L{x:.1f},{ybot}', col, 1.6, dash='6 4', rough=False)
        f.text(x, ytop - 6, f'{v}', 12, col, 'middle', '700')
    ly = ybot + 66
    for v, en, zh, col in THRESH:
        f.path(f'M40,{ly - 5} L66,{ly - 5}', col, 2, dash='6 4', rough=False)
        f.text(80, ly, f'{v}', 13, col, 'start', '700')
        for ln in T.wrap(en, 128): f.text(108, ly, ln, 12.5, col, 'start', '600'); ly += 16
        for ln in wrap_zh(zh, 66): f.text(108, ly, ln, 11.5, ZH, 'start', '400', 'zh-CN'); ly += 16
        ly += 8
    f.raw(f'<rect x="40" y="{ly - 12}" width="26" height="13" fill="{OVER_C}" stroke="{CASE_C}" stroke-width=".8" stroke-dasharray="2 2"/>')
    f.bi(80, ly, f'Light, dashed segment: the {OVERLAP} mm vertical incisal overlap, added as the DC/TMD protocol does before the 40 mm rule is applied.',
         f'浅色虚线段：{OVERLAP} mm 的垂直覆咬合；按 DC/TMD 规程，先加上它，再与 40 mm 比较。', 12.5, INK, 'start', '400', gap=15, zsize=11.5)
    return ly + 40


def chin_panel(f, y0):
    f.bi(40, y0, 'B. Path of the chin on opening, seen from the front (her right is on your left)', 'B. 张口时颏部的轨迹，正面观（她的右侧在你的左侧）', 16, INK, 'start', '700', gap=20, zsize=13)
    items = [('Straight', '直线', 'Deviation under 2 mm (DC/TMD).', '偏移 < 2 mm（DC/TMD）。', [(0, 0), (1, 60), (-1, 120), (0, 170)], None),
             ('Corrected deviation', '偏移后回正', 'Disc displacement with reduction: swings toward the affected side until the click, then returns (chapter 4.2).', '可复性关节盘移位：弹响前偏向患侧，弹响后回到中线（章节 4.2 节）。',
              [(0, 0), (-14, 50), (-22, 85), (-6, 120), (0, 170)], (-22, 85)),
             ('Uncorrected deviation (this case)', '偏斜不回正（本例）', 'Closed lock: deflects toward the affected side and stays there (chapter 4.2); here to her right.', '闭锁：偏向患侧且不回到中线（章节 4.2 节）；本例偏向她的右侧。',
              [(0, 0), (-8, 40), (-18, 80), (-26, 120), (-30, 150)], None)]
    cw = 300
    for i, (en, zh, den, dzh, pts, click) in enumerate(items):
        x = 40 + i * (cw + 10)
        cx, cy = x + cw / 2 + 20, y0 + 60
        f.path(f'M{cx:.1f},{cy - 8} L{cx:.1f},{cy + 186}', '#8d8779', 1.2, dash='4 4', rough=False)
        f.text(cx, cy + 202, 'midline 中线', 11, '#8d8779', 'middle', '600')
        d = T.curve([(cx + px, cy + py) for px, py in pts])
        f.arrow(d, CASE_C if i == 2 else NUM, 3)
        if click:
            f.circle(cx + click[0], cy + click[1], 6, '#c0392b', '#fff', 1.6)
            f.text(cx + click[0] - 10, cy + click[1] + 4, 'click 弹响', 11, '#c0392b', 'end', '700')
        f.text(x + 30, cy + 24, 'R', 13, '#8d8779', 'middle', '700'); f.text(x + cw - 10, cy + 24, 'L', 13, '#8d8779', 'middle', '700')
        yb = cy + 226
        f.bi(x + 10, yb, en, zh, 13.5, CASE_C if i == 2 else NUM, 'start', '700', gap=17, zsize=12)
        le, lz = T.wrap(den, 44), wrap_zh(dzh, 22)
        yy = yb + 40
        for ln in le: f.text(x + 10, yy, ln, 12, INK, 'start', '400'); yy += 16
        for ln in lz: f.text(x + 10, yy, ln, 11.5, ZH, 'start', '400', 'zh-CN'); yy += 16
    return y0 + 400


TIMELINE = [  # day (-1 = before), title en, zh, text en, zh, above?, optional (en wrap, zh wrap)
    (-1, 'About 2 years before', '约 2 年前', 'Painless click on opening and closing, right side', '右侧开闭口时无痛弹响', True),
    (0, 'Day 0', '第 0 天', 'Wakes up unable to open fully; the click has gone', '醒来张不大口；弹响消失', False, 18, 7),  # narrower, clear of Day 10
    (5, 'Day 5', '第 5 天', 'Dentist finds no tooth or gum infection and refers her', '牙医：牙齿牙龈无感染，转介', True),
    (10, 'Day 10', '第 10 天', 'First physiotherapy visit (first note)', '物理治疗首诊（记录一）', False),
    (31, 'Day 31', '第 31 天', 'Fourth weekly visit', '第 4 次每周复诊', True),
    (56, 'Week 8', '第 8 周', 'Review on day 56 (second note)', '第 56 天复查（记录二）', False),
]


def timeline_panel(f, y0):
    f.bi(40, y0, 'C. The case on a timeline (days and weeks after the lock)', 'C. 病程时间线（闭锁后的天数和周数）', 16, INK, 'start', '700', gap=20, zsize=13)
    ax_y = y0 + 190
    X0, X1 = 70, 950
    def tx(day): return 190 + day * 12.86 if day >= 0 else 100
    f.path(f'M{X0},{ax_y} L150,{ax_y}', INK, 1.4, dash='4 4', rough=False)
    f.path(f'M150,{ax_y} L{X1},{ax_y}', INK, 1.6, rough=False)
    for day, ten, tzh, en, zh, above, *wn in TIMELINE:
        x = tx(day)
        le, lz = T.wrap(en, wn[0] if wn else 22), wrap_zh(zh, wn[1] if wn else 13)
        h = 36 + 15 * (len(le) + len(lz))
        top = ax_y - 22 - h if above else ax_y + 30
        f.circle(x, ax_y, 6, CASE_C if day >= 0 else '#8d8779', '#fff', 1.8)
        f.path(f'M{x:.1f},{ax_y + (-8 if above else 8)} L{x:.1f},{(top + h + 4) if above else (top - 4)}', '#8d8779', 1, rough=False)
        f.bi(x, top + 12, ten, tzh, 13, CASE_C if day >= 0 else '#6b6458', 'middle', '700', gap=16, zsize=11.5)
        yy = top + 46
        for ln in le: f.text(x, yy, ln, 12, INK, 'middle', '400'); yy += 15
        for ln in lz: f.text(x, yy, ln, 11.5, ZH, 'middle', '400', 'zh-CN'); yy += 15
    return ax_y + 150


def f02():
    f = Fig('02', 1000, 1590, 'The case: mouth opening, the path of the chin and the timeline', '本例：张口度、颏部轨迹和时间线')
    y = opening_panel(f, 130)
    y = chin_panel(f, y + 10)
    y = timeline_panel(f, y + 30)
    refoot(f.save('闭锁病例张口度与时间线'),
           'Teaching case with invented values. A: bars to scale in mm; B: chin paths are schematic; C: days to scale, except the click about 2 years before.',
           '教学案例，数值为虚构。A：条形按毫米比例；B：颏部轨迹为示意；C：天数按比例，约 2 年前的弹响除外。')
    return f




def refoot(p, en, zh):
    """Replace the engine's default footer with the figure's own (as in the 12-10 pack)."""
    svg = p.read_text(encoding='utf-8')
    svg = svg.replace('Schematic; pathway and layers are simplified.', en).replace('解剖示意；走行与层次经过简化。', zh)
    p.write_text(svg, encoding='utf-8')
    return p


# ------------------------------------------------------------------ figure 01
def capbi(f, x, y, en, zh, w, size=13, col=INK):
    """Centred bilingual caption wrapped to width w: the English lines, then the Chinese lines; returns the y below."""
    le, lz = T.wrap(en, int(w / (size * 0.53))), wrap_zh(zh, int(w / (size - 1)))
    for ln in le: f.text(x, y, ln, size, col, 'middle', '600'); y += size + 4
    for ln in lz: f.text(x, y, ln, size - 1, ZH, 'middle', '400', 'zh-CN'); y += size + 3
    return y


def f01():
    """The chapter's figure 13 (figs_function.disc_displacement), drawn with the same joint code (T.tmj_sag) on a
    1000 px canvas like the pack's other figures, so its labels show at full size on the page (the chapter figure is
    1900 px wide and its text shows at about half size). The panels are drawn at R = 0.49 of their chapter size.
    Leader ends moved: 'Condyle' on the lower part of the condylar head, coming from below the external acoustic
    meatus (in the chapter figure it ends inside the pink wedge); 'Retrodiscal tissue under load' lower in the wedge.
    The 'Click' label sits below the bone with a leader to the click strokes (in the chapter figure it straddles the
    outline of the temporal bone)."""
    BLUE_, RED_ = '#3f6f8f', '#c0392b'
    R_ = 0.49
    K = 0.92 * R_
    f = Fig('01', 1000, 1090, 'Disc displacement: with reduction and without reduction', '关节盘移位：可复性与不可复性')
    xs = [338, 588, 838]
    PW, PH = 470 * R_, 430 * R_
    rows = [(160, 'With reduction', '可复性移位', BLUE_, [('anterior', 0, 0.0), ('recaptured', 12, 0.45), ('recaptured', 26, 1.0)],
             [('Closed: the disc lies in front of the condyle', '闭口：关节盘位于髁突前方'), ('Opening: the condyle slips back under the disc, with a click', '张口：髁突滑回关节盘下方，出现弹响'),
              ('Fully open: normal range', '完全张口：张口度正常')]),
            (520, 'Without reduction (closed lock)', '不可复性移位（闭锁）', RED_, [('anterior', 0, 0.0), ('anterior', 11, 0.12), None],
             [('Closed: the disc lies in front of the condyle', '闭口：关节盘位于髁突前方'), ('Opening: the disc stays in front and blocks the glide', '张口：关节盘留在前方，挡住滑动'), None])]
    for y0, en, zh, col, states, caps in rows:
        f.bi(20, y0 - 36, en, zh, 17, col, 'start', '700', gap=21, zsize=14)
        for cx, stt, cap in zip(xs, states, caps):
            if not stt: continue
            T.clip_begin(f, cx - 200 * R_, y0, PW, PH)
            p = T.tmj_sag(f, cx, y0 + 190 * R_, K, stt[1], stt[2], disc=stt[0], muscles=False)
            f.end()
            capbi(f, cx + 30 * R_, y0 + PH + 22, cap[0], cap[1], PW - 6)
            if y0 == 160 and stt[1] == 0:
                T.label(f, 20, y0 + 40, 'Displaced disc', '移位的关节盘', BLUE_, 'start', 14, to=p['disc'])
                T.label(f, 20, y0 + 96, 'Retrodiscal tissue under load', '盘后组织受压', '#c0706a', 'start', 14, to=(p['retro'][0] - 20 * R_, p['retro'][1] + 10 * R_))
                # 'Condyle' comes from below and behind so its leader passes under the external acoustic meatus
                T.label(f, 20, y0 + 235, 'Condyle', '髁突', INK, 'start', 14, to=(p['head'][0] + 4 * R_, p['head'][1] + 29 * R_))
                if DEBUG: print('f01 points', {k: tuple(round(v, 1) for v in p[k]) for k in ('disc', 'retro', 'head', 'meatus')})
            if stt[0] == 'recaptured' and stt[1] == 12:
                q = p['disc']; s_ = R_ / 1.0
                f.raw(f'<path d="M{q[0] + 46 * s_:.1f},{q[1] - 52 * s_:.1f} l{14 * s_:.1f},{-18 * s_:.1f} M{q[0] + 60 * s_:.1f},{q[1] - 36 * s_:.1f} l{22 * s_:.1f},{-10 * s_:.1f} '
                      f'M{q[0] + 28 * s_:.1f},{q[1] - 62 * s_:.1f} l{4 * s_:.1f},{-22 * s_:.1f}" stroke="{RED_}" stroke-width="2.6" stroke-linecap="round"/>')
                T.label(f, cx + 66, y0 + 190 * R_ + 44, 'Click', '弹响', RED_, 'start', 14, to=(q[0] + 64 * s_, q[1] - 38 * s_))
            if y0 == 520 and stt[1]:
                q = p['disc']; s_ = R_
                f.raw(f'<path d="M{q[0] + 30 * s_:.1f},{q[1] - 26 * s_:.1f} l{26 * s_:.1f},{26 * s_:.1f} m0,{-26 * s_:.1f} l{-26 * s_:.1f},{26 * s_:.1f}" stroke="{RED_}" stroke-width="3" stroke-linecap="round"/>')
    y = T.card(f, xs[2] - 200 * R_, 520, 240, 'Opening is limited, typically to 30 mm or less when the lock is recent. The chin deflects toward the affected side and stays there. The earlier click has disappeared.',
               '闭锁初期张口受限，通常不超过 30 mm。颏部偏向患侧且不回到中线。原有的弹响消失。', RED_, 13, ('Result', '结果'))
    y2 = T.card(f, 20, 845, 700, 'With reduction: range is normal; the chin swings toward the affected side until the click and then returns to the midline.',
                '可复性移位：张口度正常；弹响之前颏部偏向患侧，弹响后回到中线。', BLUE_, 13, ('Compare', '对比'))
    if DEBUG: print('f01 cards end', y, y2)
    T.note(f, 20, max(y, y2) + 22, ['Blue band: articular disc. Pink: retrodiscal tissue. The joint is drawn as a schematic sagittal section, anterior to the right.'],
           ['蓝色带：关节盘。粉色：盘后组织。关节为矢状切面示意图，右侧为前方。'])
    f.save('关节盘移位可复性与不可复性-重画')
    return f


# ------------------------------------------------------------------ build
CHAPTER_FIGS = []


def build(out_dir):
    set_out(out_dir)
    for src, dst in CHAPTER_FIGS:
        copy_library_figure("tmj", src, out_dir, dst)
    f01()
    f02()
    v3_tree().save("下颌神经分支树")
    v3_full(v3_tags).save("下颌神经颞下窝分支-重画")
    vii_full().save("面神经走行与终末支-重画")
    skin_fig().save("三叉神经与C2-C3皮肤分布-重画")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parent / "build" / "资源"))
