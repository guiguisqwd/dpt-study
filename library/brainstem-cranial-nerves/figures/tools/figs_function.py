"""Figures 11-14: sideways gaze, two reflex arcs, the deviation signs, and the two medullary syndromes. All hand-drawn schematics."""
from bsfig import Fig, label, blob, curve, cord, tag, note, card, NERVE, INK, ZH, RED, BLUE, GREY, BONE_E, SKIN, SKIN_F, tint, shade
from figs_brainstem import BRAIN, BRAIN_E, ell, MOTOR, BRANCH, PARA, SENS, VISC, SPEC, CST, ML, STT, MLF

IN_C, OUT_C, OFF = '#3f6fb5', '#c2573a', '#b9b3a6'


def eye_top(f, x, y, r=86, turn=0):
    """Eyeball seen from above; the cornea faces up and is turned by `turn` pixels."""
    f.circle(x, y, r, '#fdfbf6', BONE_E, 2.2)
    f.raw(f'<path d="M{x - 46 + turn},{y - r + 14 - abs(turn) * .1} Q{x + turn * 1.4},{y - r - 30} {x + 46 + turn},{y - r + 14 + abs(turn) * .1}" fill="#dfe8ee" stroke="{BONE_E}" stroke-width="2"/>')
    f.circle(x + turn * 1.3, y - r + 6, 12, '#2f2a25', 'none', 0)


def arrow(f, pts, col, w=4, dash=None):
    d = curve(pts) if len(pts) > 2 else 'M%.1f,%.1f L%.1f,%.1f' % (*pts[0], *pts[1])
    f.arrow(d, col, w, dash)


def face(f, x, y, s=1.0):
    """Head outline seen from the front; returns nothing."""
    f.raw(f'<ellipse cx="{x}" cy="{y}" rx="{120 * s}" ry="{155 * s}" fill="{SKIN_F}" stroke="{SKIN}" stroke-width="2.4"/>')
    f.text(x - 150 * s, y - 150 * s, 'R', 17, ZH, 'middle', '700'); f.text(x + 150 * s, y - 150 * s, 'L', 17, ZH, 'middle', '700')


def medulla(f, cx, cy, k=1.0):
    P = lambda dx, dy: (cx + dx * k, cy + dy * k)
    f.path(blob([P(-150, -140), P(0, -104), P(150, -140), P(222, -60), P(215, 60), P(150, 150), P(60, 200), P(0, 180), P(-60, 200), P(-150, 150), P(-215, 60), P(-222, -60)], .4), BRAIN_E, 1.8, BRAIN)

    def e(dx, dy, rx, ry, col, rot=0, fill=None):
        x, y = P(dx, dy)
        f.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx * k:.1f}" ry="{ry * k:.1f}" fill="{fill or tint(col, .3)}" stroke="{shade(col)}" stroke-width="1.5" transform="rotate({rot} {x:.1f} {y:.1f})"/>')
    for s in (-1, 1):
        e(s * 44, 152, 36, 34, CST); e(s * 16, 30, 11, 64, ML); e(s * 186, 50, 13, 24, STT, s * 14); e(s * 14, -58, 9, 15, MLF)
        f.path(blob([P(s * 70, 60), P(s * 110, 40), P(s * 150, 70), P(s * 140, 118), P(s * 100, 128), P(s * 110, 90)], .5), '#8a7462', 2.2, '#ecd9c4')
        e(s * 30, -92, 15, 12, MOTOR); e(s * 66, -100, 14, 11, PARA); e(s * 100, -84, 13, 12, VISC); e(s * 150, -104, 26, 16, SPEC)
        e(s * 180, -30, 16, 26, SENS); e(s * 116, -6, 11, 11, BRANCH); e(s * 206, -86, 16, 30, BRAIN_E, 0, '#f7ebdd'); e(s * 150, 14, 9, 9, '#777f8a')
        cord(f, [P(s * 32, -84), P(s * 50, 30), P(s * 78, 150), P(s * 92, 196)], NERVE, 2.4)
    return P


def register(fig):
    @fig('11')
    def gaze():
        f = Fig('11', 1900, 1300, 'Looking to the left: the pathway for sideways gaze', '向左看：水平凝视通路')
        f.path(blob([(720, 470), (1180, 470), (1230, 800), (1180, 1130), (720, 1130), (670, 800)], .3), BRAIN_E, 1.8, BRAIN)
        f.raw(f'<path d="M950,480 L950,1120" stroke="{BRAIN_E}" stroke-width="1.4" stroke-dasharray="3 6"/><path d="M690,700 L1210,700" stroke="{BRAIN_E}" stroke-width="1.2" stroke-dasharray="8 6"/>')
        f.bi(1196, 520, 'Midbrain', '中脑', 15, ZH, 'end', '600'); f.bi(1196, 1070, 'Pons', '脑桥', 15, ZH, 'end', '600')
        for x in (925, 975):
            f.raw(f'<rect x="{x - 11}" y="610" width="22" height="330" rx="11" fill="{tint(MLF, .4)}" stroke="{shade(MLF)}" stroke-width="1.5"/>')
        for x in (890, 1010): ell(f, x, 570, 26, 22, shade(MOTOR), tint(MOTOR, .3))
        for x in (872, 1028): ell(f, x, 968, 26, 22, shade(MOTOR), tint(MOTOR, .3))
        ell(f, 780, 1010, 34, 26, '#5f6a75', '#d9dee3')
        for x, t in ((650, -22), (1250, -22)): eye_top(f, x, 250, 86, t)
        # muscles: active ones in red, the others pale
        for pts, col in [([(566, 250), (560, 330), (600, 430)], OUT_C), ([(734, 250), (740, 330), (700, 430)], OFF), ([(1166, 250), (1160, 330), (1200, 430)], OUT_C), ([(1334, 250), (1340, 330), (1300, 430)], OFF)]:
            f.path(curve(pts), col, 20, op=.8, rough=False)
        arrow(f, [(812, 1000), (846, 980)], INK, 3.5)
        arrow(f, [(852, 950), (700, 860), (560, 640), (556, 350)], shade(NERVE, .9), 4.5)
        arrow(f, [(892, 952), (940, 930), (975, 900), (975, 640), (1004, 596)], OUT_C, 4.5)
        arrow(f, [(1016, 548), (1090, 480), (1150, 400), (1160, 350)], shade(NERVE, .9), 4.5)
        arrow(f, [(600, 130), (520, 130)], INK, 4); arrow(f, [(1200, 130), (1120, 130)], INK, 4)
        f.bi(650, 100, 'Left eye turns out', '左眼外展', 16, INK, 'middle', '700'); f.bi(1250, 100, 'Right eye turns in', '右眼内收', 16, INK, 'middle', '700')
        for n, (sx, sy) in enumerate([(780, 1052), (640, 820), (990, 780), (1108, 440)], 1): f.step(sx, sy, n)
        label(f, 60, 330, 'Left lateral rectus', '左外直肌', shade(OUT_C), 'start', 15, to=(552, 300))
        label(f, 60, 620, 'Left abducens nerve (CN VI)', '左展神经（CN VI）', shade(NERVE, .7), 'start', 15, to=(580, 680))
        label(f, 60, 900, 'Left abducens nucleus', '左展神经核', shade(MOTOR), 'start', 15, to=(848, 972))
        label(f, 60, 1060, 'Gaze centre in the pons (paramedian pontine reticular formation)', '脑桥凝视中枢（脑桥旁正中网状结构）', INK, 'start', 15, to=(750, 1016))
        label(f, 1400, 330, 'Right medial rectus', '右内直肌', shade(OUT_C), 'start', 15, to=(1172, 300), dot=False)
        label(f, 1400, 470, 'Right oculomotor nerve (CN III)', '右动眼神经（CN III）', shade(NERVE, .7), 'start', 15, to=(1130, 430))
        label(f, 1400, 590, 'Right oculomotor nucleus, medial rectus part', '右动眼神经核的内直肌部分', shade(MOTOR), 'start', 15, to=(1036, 570))
        label(f, 1400, 760, 'Right medial longitudinal fasciculus', '右内侧纵束', shade(MLF), 'start', 15, to=(986, 760))
        label(f, 1400, 900, 'Interneuron crosses the midline', '中间神经元越过中线', shade(OUT_C), 'start', 15, to=(950, 922))
        card(f, 1290, 1000, 570, 'A lesion of the right medial longitudinal fasciculus cuts step 3: on looking left the right eye fails to turn in, and the left eye shows nystagmus.',
             '右内侧纵束受损会切断第 3 步：向左看时右眼不能内收，左眼出现眼球震颤。', OUT_C, 14, title=('Internuclear ophthalmoplegia', '核间性眼肌麻痹'))
        note(f, 60, 1190, ['Seen from above; the left of the figure is the left side of the body. 1 gaze centre, 2 abducens nerve, 3 crossing interneuron in the medial longitudinal fasciculus, 4 oculomotor nerve.'],
             ['上面观；图的左边是身体左侧。1 凝视中枢，2 展神经，3 经内侧纵束的交叉中间神经元，4 动眼神经。'])
        f.save('水平凝视通路')

    @fig('12')
    def reflexes():
        f = Fig('12', 1900, 1280, 'Pupillary light reflex and corneal reflex', '瞳孔对光反射与角膜反射')
        f.raw(f'<path d="M950,110 L950,1100" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="4 8"/>')
        # ---- A: pupillary light reflex
        f.bi(475, 120, 'A. Pupillary light reflex', 'A. 瞳孔对光反射', 19, INK, 'middle', '700')
        for x in (300, 650): eye_top(f, x, 330, 70)
        f.path('M130,150 L250,236', '#d6a400', 5, rough=False); f.path('M150,120 L268,224', '#d6a400', 3, rough=False)
        f.bi(60, 200, 'Light', '光', 15, '#8a6a00', 'start', '700')
        f.path(blob([(330, 800), (620, 800), (650, 930), (620, 1050), (330, 1050), (300, 930)], .3), BRAIN_E, 1.8, BRAIN)
        f.bi(475, 1090, 'Midbrain', '中脑', 15, ZH, 'middle', '600')
        for x in (390, 560): ell(f, x, 860, 30, 20, shade(SENS), tint(SENS, .3))
        for x in (440, 510): ell(f, x, 980, 20, 24, shade(PARA), tint(PARA, .3))
        arrow(f, [(300, 400), (330, 520), (475, 600)], IN_C, 4.5); f.path(curve([(650, 400), (620, 520), (475, 600)]), OFF, 4, rough=False)
        arrow(f, [(475, 600), (420, 720), (392, 836)], IN_C, 4); arrow(f, [(475, 600), (530, 720), (558, 836)], IN_C, 4)
        for a, b in [((390, 880), (436, 956)), ((390, 880), (504, 960)), ((560, 880), (514, 956)), ((560, 880), (446, 960))]: arrow(f, [a, b], IN_C, 2.6)
        for s, ex in ((-1, 300), (1, 650)):
            xn = 475 + s * 35
            arrow(f, [(xn, 1000), (475 + s * 250, 960), (475 + s * 290, 700), (ex + s * 40, 470)], OUT_C, 4)
            f.circle(ex + s * 40, 452, 10, PARA, '#fff', 2)
            arrow(f, [(ex + s * 40, 442), (ex + s * 36, 410)], OUT_C, 3)
        label(f, 60, 560, 'In: optic nerve (CN II)', '传入：视神经（CN II）', shade(IN_C), 'start', 15, to=(318, 500))
        label(f, 380, 660, 'Optic chiasm', '视交叉', INK, 'start', 14, to=(475, 606))
        label(f, 40, 800, 'Pretectal area', '顶盖前区', shade(SENS), 'start', 15, to=(362, 860))
        label(f, 40, 1150, 'Edinger-Westphal nucleus, both sides', '双侧动眼神经副核', shade(PARA), 'start', 15, to=(432, 1000))
        label(f, 620, 1150, 'Out: oculomotor nerve (CN III)', '传出：动眼神经（CN III）', shade(OUT_C), 'start', 15, to=(716, 986), dot=False)
        label(f, 740, 480, 'Ciliary ganglion', '睫状神经节', shade(PARA), 'start', 15, to=(700, 452), dot=False)
        f.bi(475, 210, 'Both pupils constrict', '双侧瞳孔缩小', 16, shade(OUT_C), 'middle', '700')
        # ---- B: corneal reflex
        ox = 950
        f.bi(ox + 475, 120, 'B. Corneal reflex', 'B. 角膜反射', 19, INK, 'middle', '700')
        for x in (ox + 300, ox + 650): eye_top(f, x, 330, 70)
        f.path(f'M{ox + 150},160 L{ox + 286},246', '#6b706a', 3, rough=False); f.bi(ox + 70, 190, 'Touch', '轻触', 15, INK, 'start', '700')
        f.path(blob([(ox + 330, 760), (ox + 620, 760), (ox + 650, 910), (ox + 620, 1050), (ox + 330, 1050), (ox + 300, 910)], .3), BRAIN_E, 1.8, BRAIN)
        f.bi(ox + 475, 1090, 'Pons and medulla', '脑桥和延髓', 15, ZH, 'middle', '600')
        f.raw(f'<rect x="{ox + 352}" y="800" width="26" height="210" rx="13" fill="{tint(SENS, .35)}" stroke="{shade(SENS)}" stroke-width="1.6"/>')
        for x in (ox + 440, ox + 540): ell(f, x, 880, 24, 22, shade(BRANCH), tint(BRANCH, .3))
        f.circle(ox + 250, 600, 16, '#e2b84a', shade(NERVE), 2)
        arrow(f, [(ox + 290, 404), (ox + 256, 500), (ox + 250, 580)], IN_C, 4.5); arrow(f, [(ox + 254, 618), (ox + 300, 760), (ox + 362, 830)], IN_C, 4.5)
        arrow(f, [(ox + 380, 900), (ox + 414, 886)], IN_C, 3); arrow(f, [(ox + 380, 940), (ox + 470, 960), (ox + 530, 906)], IN_C, 3)
        for s, ex, nx in ((-1, ox + 300, ox + 440), (1, ox + 650, ox + 540)):
            arrow(f, [(nx, 858), (nx + s * 10, 760) if s > 0 else (nx + 30, 700), (ex + s * 70 if s > 0 else ex + 60, 560), (ex + (60 if s > 0 else 46), 420)], OUT_C, 4)
        for x in (ox + 300, ox + 650):
            f.path(f'M{x - 62},{256} Q{x},{214} {x + 62},{256}', COLOR_OO, 9, rough=False)
        label(f, ox + 40, 480, 'In: ophthalmic nerve (CN V1)', '传入：眼神经（CN V1）', shade(IN_C), 'start', 15, to=(ox + 262, 480))
        label(f, ox + 40, 640, 'Trigeminal ganglion', '三叉神经节', INK, 'start', 15, to=(ox + 234, 606))
        label(f, ox + 40, 900, 'Spinal trigeminal nucleus', '三叉神经脊束核', shade(SENS), 'start', 15, to=(ox + 352, 900))
        label(f, ox + 40, 1150, 'Facial nucleus, both sides', '双侧面神经核', shade(BRANCH), 'start', 15, to=(ox + 430, 898))
        label(f, ox + 690, 700, 'Out: facial nerve (CN VII)', '传出：面神经（CN VII）', shade(OUT_C), 'start', 15, to=(ox + 668, 700), dot=False)
        label(f, ox + 740, 250, 'Orbicularis oculi', '眼轮匝肌', shade(COLOR_OO), 'start', 15, to=(ox + 712, 256), dot=False)
        f.bi(ox + 475, 210, 'Both eyes blink', '双眼同时眨眼', 16, shade(OUT_C), 'middle', '700')
        note(f, 60, 1200, ['Seen from above. Blue arrows carry the signal in; red arrows carry the response out. Because the centre connects to both sides, a stimulus on one side gives a response on both.'],
             ['上面观。蓝色箭头为传入，红色箭头为传出。中枢与两侧都有联系，所以一侧的刺激会引起双侧反应。'])
        f.save('瞳孔对光反射与角膜反射')


    @fig('13')
    def deviations():
        f = Fig('13', 1900, 1060, 'Facial weakness, tongue deviation and uvula deviation', '面瘫、伸舌偏斜与腭垂偏斜')
        WEAK = '#c2573a'

        def brow(x, y, wrinkled):
            f.path(f'M{x - 34},{y} Q{x},{y - (14 if wrinkled else 2)} {x + 34},{y}', INK, 3, rough=False)
            if wrinkled:
                for k in (1, 2): f.path(f'M{x - 30},{y - 16 * k - 8} Q{x},{y - 16 * k - 18} {x + 30},{y - 16 * k - 8}', '#8d7a66', 1.6, rough=False)

        def eye(x, y, closed):
            if closed: f.path(f'M{x - 24},{y} Q{x},{y + 12} {x + 24},{y}', INK, 3, rough=False)
            else:
                f.raw(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="13" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'); f.circle(x, y, 7, '#2f2a25', 'none', 0)

        def shade_half(x, y, lower_only):
            y0 = y + 10 if lower_only else y - 150
            f.raw(f'<path d="M{x},{y0} L{x},{y + 152} Q{x - 110},{y + 130} {x - 118},{y + (10 if lower_only else -30)} ' + (f'Z' if lower_only else f'Q{x - 110},{y - 140} {x},{y - 153} Z') + f'" fill="{WEAK}" opacity=".16"/>')

        # 1: facial nerve lesion, right side (viewer's left)
        x, y = 250, 400
        f.bi(x, 150, 'Right facial nerve lesion', '右侧面神经损伤', 17, INK, 'middle', '700')
        face(f, x, y); shade_half(x, y, False)
        brow(x - 48, y - 62, False); brow(x + 48, y - 62, True); eye(x - 48, y - 30, False); eye(x + 48, y - 30, True)
        f.path(f'M{x - 44},{y + 84} Q{x},{y + 78} {x + 50},{y + 56}', INK, 3.4, rough=False)
        f.path(f'M{x},{y - 6} L{x - 4},{y + 34} L{x + 10},{y + 36}', '#8d7a66', 2, rough=False)
        card(f, 60, 640, 400, 'Asked to raise the eyebrows, close the eyes and smile: the whole right half is weak. The forehead does not wrinkle, the eye does not close and the mouth is pulled to the left.',
             '让患者抬眉、闭眼、微笑：右半边面部全部无力。额纹消失，眼闭不上，口角被拉向左侧。', WEAK, 14)
        # 2: lesion above the nucleus (left hemisphere)
        x = 720
        f.bi(x, 150, 'Stroke in the left hemisphere', '左侧大脑半球卒中', 17, INK, 'middle', '700')
        face(f, x, y); shade_half(x, y, True)
        brow(x - 48, y - 62, True); brow(x + 48, y - 62, True); eye(x - 48, y - 30, True); eye(x + 48, y - 30, True)
        f.path(f'M{x - 44},{y + 84} Q{x},{y + 78} {x + 50},{y + 56}', INK, 3.4, rough=False)
        f.path(f'M{x},{y - 6} L{x - 4},{y + 34} L{x + 10},{y + 36}', '#8d7a66', 2, rough=False)
        card(f, 530, 640, 400, 'Only the lower right face is weak. Both sides of the forehead wrinkle and both eyes close, because the forehead part of the facial nucleus receives fibres from both hemispheres.',
             '只有右侧下半面部无力。两侧额纹都在，双眼都能闭合，因为面神经核支配额部的部分接受双侧大脑半球的纤维。', WEAK, 14)
        # 3: tongue
        x = 1190
        f.bi(x, 150, 'Right hypoglossal nerve lesion', '右侧舌下神经损伤', 17, INK, 'middle', '700')
        face(f, x, y); brow(x - 48, y - 62, False); brow(x + 48, y - 62, False); eye(x - 48, y - 30, False); eye(x + 48, y - 30, False)
        f.path(f'M{x},{y - 6} L{x - 4},{y + 34} L{x + 10},{y + 36}', '#8d7a66', 2, rough=False)
        f.raw(f'<ellipse cx="{x}" cy="{y + 76}" rx="44" ry="20" fill="#7a3b36" stroke="{INK}" stroke-width="2.4"/>')
        f.path(blob([(x - 20, y + 70), (x + 18, y + 72), (x + 2, y + 120), (x - 40, y + 150), (x - 62, y + 138), (x - 46, y + 104)], .45), '#b9655e', 2, '#e9a39b')
        arrow(f, [(x + 30, y + 190), (x - 50, y + 190)], WEAK, 4)
        card(f, 1000, 640, 400, 'The tongue is pushed out by genioglossus, so it swings toward the weak side: here to the right. The weak half may be wasted.',
             '舌由颏舌肌推出，所以偏向无力的一侧：这里偏向右侧。无力的一半可见萎缩。', WEAK, 14)
        # 4: uvula
        x = 1660
        f.bi(x, 150, 'Right vagus nerve lesion', '右侧迷走神经损伤', 17, INK, 'middle', '700')
        f.raw(f'<ellipse cx="{x}" cy="{y}" rx="150" ry="120" fill="#7a3b36" stroke="{INK}" stroke-width="3"/>')
        f.text(x - 180, y - 120, 'R', 17, ZH, 'middle', '700'); f.text(x + 180, y - 120, 'L', 17, ZH, 'middle', '700')
        f.path(f'M{x - 120},{y - 20} Q{x - 60},{y - 50} {x + 14},{y - 64} Q{x + 80},{y - 100} {x + 122},{y - 30}', '#f0b9b0', 9, rough=False)
        f.path(blob([(x + 4, y - 66), (x + 26, y - 66), (x + 30, y - 22), (x + 16, y - 6), (x + 2, y - 24)], .45), '#b9655e', 2, '#e9a39b')
        f.path(blob([(x - 110, y + 50), (x, y + 30), (x + 110, y + 50), (x + 80, y + 104), (x - 80, y + 104)], .4), '#b9655e', 2, '#e9a39b')
        arrow(f, [(x - 50, y - 100), (x + 30, y - 110)], WEAK, 4)
        card(f, 1470, 640, 400, 'On saying "ah" the palate is pulled up by the healthy side, so the uvula moves away from the weak side: here to the left. The right half of the palate stays low.',
             '发“啊”音时，腭被健侧拉起，所以腭垂偏离无力侧：这里偏向左侧。右半软腭不上抬。', WEAK, 14)
        label(f, 1610, 232, 'Uvula', '腭垂', INK, 'start', 14, to=(x + 16, y - 44))
        note(f, 60, 870, ['Each face is seen from the front, so the right side of the body (R) is on the left of the picture. The shaded area is the weak part.',
                          'Rule: the tongue and the jaw are pushed, so they point toward the weak side; the uvula and the mouth are pulled, so they move toward the strong side.'],
             ['每张脸都是正面观，所以身体右侧（R）在图的左边。阴影为无力的部分。', '规律：舌和下颌是被推出去的，偏向患侧；腭垂和口角是被拉过去的，偏向健侧。'])
        f.save('面瘫舌偏与腭垂偏')

    @fig('14')
    def medullary():
        f = Fig('14', 1900, 1200, 'Lateral and medial medullary syndromes', '延髓外侧综合征与内侧综合征')
        cx, cy, k = 905, 560, 1.5
        P = medulla(f, cx, cy, k)
        LAT, MED = '#d9822b', '#3f6fb5'
        f.path(blob([P(86, -122), P(200, -138), P(232, -60), P(222, 40), P(170, 96), P(120, 30), P(84, -40)], .4), LAT, 3, LAT, dash='10 6', op=.22)
        f.path(blob([P(86, -122), P(200, -138), P(232, -60), P(222, 40), P(170, 96), P(120, 30), P(84, -40)], .4), LAT, 3, dash='10 6', rough=False)
        f.path(blob([P(-4, -110), P(-48, -104), P(-60, 20), P(-96, 150), P(-60, 204), P(-4, 184)], .35), MED, 3, MED, dash='10 6', op=.2)
        f.path(blob([P(-4, -110), P(-48, -104), P(-60, 20), P(-96, 150), P(-60, 204), P(-4, 184)], .35), MED, 3, dash='10 6', rough=False)
        f.bi(1290, 170, 'Lateral medullary (Wallenberg) syndrome', '延髓外侧综合征（Wallenberg 综合征）', 18, shade(LAT, .8), 'start', '700')
        R = [('Vestibular nuclei: vertigo, nausea, nystagmus', '前庭神经核：眩晕、恶心、眼球震颤', P(150, -104)),
             ('Inferior cerebellar peduncle: ataxia of the limbs, same side', '小脑下脚：同侧肢体共济失调', P(206, -86)),
             ('Solitary nucleus: loss of taste, same side', '孤束核：同侧味觉丧失', P(100, -84)),
             ('Spinal trigeminal nucleus and tract: pain and temperature lost on the face, same side', '三叉神经脊束核和脊束：同侧面部痛温觉丧失', P(180, -30)),
             ('Nucleus ambiguus: hoarseness and difficulty swallowing, same side', '疑核：同侧声音嘶哑和吞咽困难', P(116, -6)),
             ('Descending sympathetic fibres: Horner syndrome, same side', '下行交感纤维：同侧 Horner 综合征', P(150, 14)),
             ('Spinothalamic tract: pain and temperature lost on the body, opposite side', '脊髓丘脑束：对侧躯体痛温觉丧失', P(186, 50))]
        for i, (en, zh, to) in enumerate(R):
            label(f, 1290, 250 + i * 86, en, zh, INK, 'start', 14, to=to)
        f.bi(40, 170, 'Medial medullary syndrome', '延髓内侧综合征', 18, shade(MED, .8), 'start', '700')
        Lm = [('Hypoglossal nucleus and nerve: weak tongue, deviates to the same side', '舌下神经核和舌下神经：舌无力，偏向同侧', P(-34, -84)),
              ('Medial lemniscus: vibration and position sense lost, opposite side', '内侧丘系：对侧振动觉和位置觉丧失', P(-18, 30)),
              ('Pyramid (corticospinal tract): weak arm and leg, opposite side', '锥体（皮质脊髓束）：对侧上下肢无力', P(-50, 152))]
        for i, (en, zh, to) in enumerate(Lm):
            label(f, 40, 300 + i * 150, en, zh, INK, 'start', 14, to=to)
        f.bi(cx, cy + 215 * k, 'Front (ventral)', '腹侧', 14, ZH, 'middle', '400'); f.bi(cx, cy - 170 * k, 'Back (dorsal)', '背侧', 14, ZH, 'middle', '400')
        card(f, 40, 900, 520, 'The pyramid lies medially, so the limbs are not weak in the lateral syndrome; the spinal trigeminal nucleus lies laterally, so the face is spared in the medial syndrome.',
             '锥体在内侧，所以外侧综合征没有肢体无力；三叉神经脊束核在外侧，所以内侧综合征不累及面部。', INK, 14)
        note(f, 60, 1070, ['Cross-section of the upper medulla. Each zone is drawn on one side only; the same structures exist on both sides. "Same side" and "opposite side" refer to the side of the lesion.'],
             ['延髓上部横切面。两个受累区各只画在一侧；两侧结构相同。“同侧”“对侧”都相对于病灶一侧而言。'])
        f.save('延髓外侧与内侧综合征')


COLOR_OO = '#5b8fd1'
