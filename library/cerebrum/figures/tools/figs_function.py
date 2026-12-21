"""Figures 10-12: the body map of the motor cortex, the steps from plan to movement, and the three kinds of white-matter fibres."""
import math
from cerebfig import *  # noqa: F401,F403

TH = NUC_C['thalamus']
G_LEG, G_TRUNK, G_ARM, G_FACE = '#4f8a4a', '#8a8170', '#365e91', '#b8383a'
COMM, ASSOC = '#7a5aa6', '#2f7f8f'


def crown(st, ring, centre, deg):
    """Vertex of the outer cortical contour that lies farthest out along the ray from `centre` at `deg` degrees."""
    cx, cy = centre; best, score = None, -1e9
    ux, uy = math.cos(math.radians(deg)), -math.sin(math.radians(deg))
    for x, y in ring:
        px, py = st.P2(x, y); dx, dy = px - cx, py - cy
        along, across = dx * ux + dy * uy, abs(-dx * uy + dy * ux)
        if along > 0 and along - 4 * across > score: best, score = (px, py), along - 4 * across
    return best


def register(fig):

    @fig('10')
    def body_map():
        f = Fig('10', 2000, 1260, 'Body map of the primary motor cortex (coronal section, right hemisphere)', '初级运动皮质的身体代表区（冠状切面，右半球）')
        X, Y, W, H = 250, 215, 780, 880
        st = Stage(f, 'cor', -0.034, 1.652, 600, 660, 9300)
        clip_begin(f, X, Y, W, H); section(st, both=True); clip_end(f)
        L = st.L
        ring = max(st.rings('Cortex', 'r'), key=area_of)
        c = L(-0.028, 1.645)
        f.bi(L(-0.0105, 1.6265)[0], L(-0.0105, 1.6265)[1], 'Thalamus', '丘脑', 14, shade(TH, 0.55), 'middle', '700', zcol=shade(TH, 0.55))
        TEXTS.setdefault('10', []).append(('Thalamus', '丘脑'))
        parts = [(40, 'Toes and foot', '足趾和足', G_LEG), (52, 'Knee', '膝', G_LEG), (66, 'Hip', '髋', G_LEG), (80, 'Trunk', '躯干', G_TRUNK), (93, 'Shoulder', '肩', G_ARM),
                 (106, 'Elbow', '肘', G_ARM), (118, 'Wrist', '腕', G_ARM), (130, 'Hand', '手', G_ARM), (141, 'Fingers', '手指', G_ARM), (151, 'Thumb', '拇指', G_ARM),
                 (161, 'Eye and brow', '眼和眉', G_FACE), (170, 'Face', '面部', G_FACE), (179, 'Lips', '唇', G_FACE), (188, 'Tongue', '舌', G_FACE)]
        pts = [crown(st, ring, c, deg) for deg, *_ in parts]
        left_y = None
        for (deg, en, zh, col), p in zip(parts, pts):
            if deg < 60: lx, ly, anchor = 1050, p[1] - 30, 'start'
            elif deg < 112: lx, ly, anchor = p[0] + (20 if deg > 90 else 0), 140 + (0 if deg in (66, 93) else 34), 'middle'
            else:
                ly = p[1] - 8 if left_y is None else max(p[1] - 8, left_y + 50); left_y = ly; lx, anchor = 232, 'end'
            if anchor == 'middle': f.leader(p[0], p[1], lx, ly + 24, '#5a564c')
            else: f.leader(p[0], p[1], lx - 6 if anchor == 'start' else lx + 6, ly - 4, '#5a564c')
            f.circle(p[0], p[1], 6.5, col, '#fff', 1.6)
            TEXTS.setdefault('10', []).append((en, zh)); f.bi(lx, ly, en, zh, 15, shade(col, 0.8), anchor, '700')
        for i, (col, en, zh) in enumerate([(G_LEG, 'Lower limb: medial surface and upper edge', '下肢：内侧面和上缘'), (G_TRUNK, 'Trunk: top of the hemisphere', '躯干：半球顶部'),
                                         (G_ARM, 'Upper limb: upper convexity', '上肢：外侧面上部'), (G_FACE, 'Face and tongue: lower convexity', '面部和舌：外侧面下部')]):
            TEXTS.setdefault('10', []).append((en, zh))
            f.circle(1260, 130 + i * 46, 7, col, '#fff', 1.6); f.bi(1280, 135 + i * 46, en, zh, 14, shade(col, 0.8), 'start', '600')
        y = 620
        y = card(f, 1090, y, 870, 'From the midline outwards the order is leg, trunk, arm, hand, face, tongue. The same order is found in the postcentral gyrus for sensation.',
                 '从中线向外，依次是下肢、躯干、上肢、手、面部、舌。中央后回的感觉代表区顺序相同。', INK, 13, ('Order', '顺序'))
        y = card(f, 1090, y, 870, 'The area for a body part follows how finely it is controlled, not how big it is: the hand, lips and tongue take far more cortex than the trunk.',
                 '代表区的大小取决于控制的精细程度，而不是身体部位的大小：手、唇、舌占的皮质远多于躯干。', INK, 13, ('Size', '大小'))
        y = card(f, 1090, y, 870, 'Each hemisphere maps the opposite side of the body, because most corticospinal fibres cross in the medulla.',
                 '每侧半球代表对侧身体，因为大部分皮质脊髓纤维在延髓交叉。', INK, 13, ('Side', '侧别'))
        y = card(f, 1090, y, 870, 'A lesion near the midline weakens the leg more than the arm; a lesion on the convexity weakens the face and arm more than the leg.',
                 '靠近中线的病灶，下肢无力重于上肢；外侧面的病灶，面部和上肢无力重于下肢。', '#b3261e', 13, ('Reading a lesion', '看病灶'))
        note(f, 1090, y + 20, ['The section of the model does not pass exactly along the precentral gyrus; dots show the order only.'], ['模型切面并不正好沿中央前回；圆点只表示顺序。'], size=12)
        compass(f, 140, 1140, [(0, -1, 'Superior', '上'), (1, 0, 'Midline', '中线'), (-1, 0, 'Lateral', '外侧')])
        f.save('运动皮质身体代表区')

    @fig('11')
    def plan_to_movement():
        f = Fig('11', 2000, 1200, 'From intention to movement: the cortical steps and the two loops', '从意图到动作：皮质的几步与两个环路')
        st = Stage(f, 'lat', -0.009, 1.622, 540, 500, 5000); hindbrain(st); hemisphere(st, lobes=False, fill='#f6efe0')
        for n in ('5-7', 's1', 'm1', '6'): st.shape('area|' + n, shade(AREA_C[n]), tint(AREA_C[n], 0.35), 1.2, op=0.9)
        L = st.L
        pf, pp, pm, m1, s1 = L(0.058, 1.662), L(-0.06, 1.68), L(0.014, 1.68), L(-0.004, 1.667), L(-0.028, 1.664)
        f.bi(pf[0], pf[1] + 40, 'Prefrontal cortex', '前额叶皮质', 14, shade(AREA_C['prefrontal'], 0.6), 'middle', '700'); TEXTS.setdefault('11', []).append(('Prefrontal cortex', '前额叶皮质'))
        arrow(f, [pp, L(-0.03, 1.696), (pm[0] - 22, pm[1] - 14)], shade(AREA_C['5-7'], 0.8), 3.2)
        arrow(f, [pf, L(0.04, 1.682), (pm[0] + 26, pm[1] - 4)], shade(AREA_C['prefrontal'], 0.8), 3.2)
        arrow(f, [pm, (m1[0] + 8, m1[1] - 22)], shade(AREA_C['6'], 0.75), 3.2)
        down = [m1, L(-0.008, 1.64), L(-0.012, 1.60), L(-0.018, 1.558), L(-0.024, 1.535)]
        cord(f, down[:-1], TRACT, 4.5); arrow(f, [down[-2], down[-1]], shade(TRACT, 0.85), 4)
        arrow(f, [s1, (m1[0] - 22, m1[1] + 4)], shade(AREA_C['s1'], 0.9), 2.4, dash='5 4')
        for n, p, col in [(1, pp, AREA_C['5-7']), (2, pf, AREA_C['prefrontal']), (3, pm, AREA_C['6']), (4, m1, AREA_C['m1']), (5, L(-0.012, 1.60), TRACT)]:
            f.step(p[0], p[1], n, shade(col, 0.8))
        # the two loops under the hemisphere
        bx, by = 60, 985
        for i, (en, zh, col) in enumerate([('Basal ganglia loop', '基底节环路', NUC_C['putamen']), ('Cerebellar loop', '小脑环路', '#8a8170')]):
            x = bx + i * 520
            f.box(x, by, 230, 62, shade(col), tint(col, 0.75)); f.bi(x + 115, by + 26, en, zh, 14, shade(col, 0.6), 'middle', '700'); TEXTS.setdefault('11', []).append((en, zh))
        f.box(bx + 290, by, 180, 62, shade(TH), tint(TH, 0.7)); f.bi(bx + 380, by + 26, 'Thalamus: VA, VL', '丘脑：腹前核、腹外侧核', 14, shade(TH, 0.6), 'middle', '700'); TEXTS.setdefault('11', []).append(('Thalamus: VA, VL', '丘脑：腹前核、腹外侧核'))
        arrow(f, [(bx + 230, by + 31), (bx + 284, by + 31)], shade(NUC_C['putamen']), 2.6)
        arrow(f, [(bx + 520, by + 31), (bx + 476, by + 31)], '#6b6355', 2.6)
        arrow(f, [(bx + 420, by), (720, 860), (760, 560), (pm[0] + 14, pm[1] + 24)], shade(TH), 2.6, dash='7 5')
        f.step(720, 860, 6, shade(TH))
        y = 120
        steps = [
            (AREA_C['5-7'], ('Posterior parietal cortex: where', '顶叶后部皮质：在哪里'), 'Combines vision, touch and joint sense into a map of the body and the target.', '把视觉、触觉和关节觉合成身体与目标的位置图。'),
            (AREA_C['prefrontal'], ('Prefrontal cortex: whether and what', '前额叶皮质：做不做、做什么'), 'Chooses the goal and holds it while the movement is prepared.', '选定目标，并在准备动作期间保持这个目标。'),
            (AREA_C['6'], ('Premotor and supplementary motor areas: how', '运动前区与辅助运动区：怎么做'), 'Build the plan. The premotor cortex uses outside cues such as a seen target; the supplementary motor area runs learned sequences from memory and two-handed tasks.',
             '制定计划。运动前区依靠外界线索（如看到的目标）；辅助运动区负责凭记忆完成的熟练序列和双手协调动作。'),
            (AREA_C['m1'], ('Primary motor cortex: go', '初级运动皮质：执行'), 'Sends the command for force and direction. Neighbouring sensory cortex reports the result back (dashed arrow).', '发出力量和方向的指令。邻近的感觉皮质把结果反馈回来（虚线箭头）。'),
            (TRACT, ('Corticospinal and corticonuclear fibres', '皮质脊髓束与皮质核束'), 'Carry the command through the internal capsule to the brainstem and spinal cord.', '把指令经内囊送到脑干和脊髓。'),
            (TH, ('Loops through the thalamus', '经丘脑的环路'), 'The basal ganglia and the cerebellum receive a copy of the plan, adjust it, and return it to the motor areas through the ventral anterior and ventral lateral nuclei.',
             '基底节和小脑收到计划的副本，加以调整，再经腹前核和腹外侧核送回运动区。')]
        for n, (col, title, en, zh) in enumerate(steps, 1):
            y = card(f, 1100, y, 860, en, zh, shade(col, 0.8), 13, title, num=n)
        f.save('从意图到动作')

    @fig('12')
    def white_matter():
        f = Fig('12', 2000, 1240, 'Three kinds of white-matter fibres: commissural, projection and association', '白质纤维的三类：连合纤维、投射纤维与联络纤维')
        st = Stage(f, 'cor', 0.0, 1.645, 470, 520, 5200); section(st)
        L = st.L
        f.bi(470, 125, 'Coronal section', '冠状切面', 17, INK, 'middle', '700'); TEXTS.setdefault('12', []).append(('Coronal section', '冠状切面'))
        for x, y in [(0.012, 1.690), (0.03, 1.682), (0.05, 1.668)]:
            d = curve([L(-x, y), L(-x * 0.75, y - 0.014), L(-0.013, 1.6535), L(0, 1.6505), L(0.013, 1.6535), L(x * 0.75, y - 0.014), L(x, y)])
            f.path(d, COMM, 3, rough=False)
        for x, y in [(0.008, 1.692), (0.024, 1.686), (0.045, 1.678), (0.06, 1.655)]:
            cord(f, [L(x, y), lerp(L(x, y), L(0.0235, 1.647), 0.6), L(0.0235, 1.647)], TRACT, 2.6)
        cord(f, [L(0.0235, 1.647), L(0.0215, 1.630), L(0.017, 1.612)], TRACT, 5); arrow(f, [L(0.017, 1.612), L(0.0145, 1.602)], shade(TRACT, 0.85), 4)
        label(f, 40, 215, 'Corpus callosum fibres', '胼胝体纤维', to=L(-0.0262, 1.676), col=shade(COMM))
        label(f, 700, 890, 'Corona radiata', '放射冠', to=L(0.031, 1.662), col=shade(TRACT))
        label(f, 480, 890, 'Internal capsule', '内囊', to=L(0.0215, 1.630), col=shade(TRACT))
        sl = Stage(f, 'lat', -0.009, 1.622, 1420, 575, 5000); hindbrain(sl); hemisphere(sl, op=0.7)
        M = sl.L
        f.bi(1420, 125, 'Lateral surface', '外侧面', 17, INK, 'middle', '700'); TEXTS.setdefault('12', []).append(('Lateral surface', '外侧面'))
        arc = [M(-0.03, 1.627), M(-0.047, 1.636), M(-0.05, 1.652), M(-0.034, 1.662), M(-0.008, 1.661), M(0.014, 1.654), M(0.03, 1.647)]
        f.path(curve(arc), shade(ASSOC, 0.8), 9, rough=False, op=0.35); f.path(curve(arc), ASSOC, 4.5, rough=False)
        for p in (arc[0], arc[-1]): f.circle(p[0], p[1], 8, ASSOC, '#fff', 2)
        for a, b in [((-0.004, 1.679), (-0.026, 1.676)), ((0.03, 1.688), (0.046, 1.668)), ((-0.062, 1.678), (-0.067, 1.657)), ((-0.006, 1.623), (-0.02, 1.611))]:
            pa, pb = M(*a), M(*b); mid = lerp(pa, pb, 0.5)
            f.path(curve([pa, (mid[0] + (pb[1] - pa[1]) * 0.25, mid[1] - (pb[0] - pa[0]) * 0.25), pb]), '#5f8f3f', 3, rough=False)
        label(f, 1010, 890, 'Language comprehension area (Wernicke)', '语言理解区（Wernicke 区）', to=arc[0], col=shade(AREA_C['wernicke']))
        label(f, 1560, 890, 'Speech production area (Broca)', '语言表达区（Broca 区）', to=arc[-1], col=shade(AREA_C['broca']))
        label(f, 1010, 215, 'Arcuate fasciculus', '弓状束', to=arc[3], col=shade(ASSOC))
        label(f, 1700, 215, 'Short association (U) fibres', '短联络纤维（U 形纤维）', to=M(0.039, 1.681), col='#3f6f2f')
        y0 = 970
        card(f, 40, y0, 620, 'Join matching areas of the two hemispheres. The corpus callosum is the largest bundle.', '连接两侧半球的对应区域。胼胝体是其中最大的一束。', shade(COMM), 13, ('Commissural fibres', '连合纤维'))
        card(f, 690, y0, 620, 'Join the cortex with lower centres: thalamus, brainstem and spinal cord. They form the corona radiata and the internal capsule.', '连接皮质与低位中枢：丘脑、脑干和脊髓。它们组成放射冠和内囊。', shade(TRACT), 13, ('Projection fibres', '投射纤维'))
        card(f, 1340, y0, 620, 'Join areas inside one hemisphere: short U fibres between neighbouring gyri, long bundles such as the arcuate fasciculus between lobes.', '连接同一半球内的区域：短的 U 形纤维连接相邻脑回，长束（如弓状束）连接不同脑叶。', shade(ASSOC), 13, ('Association fibres', '联络纤维'))
        f.save('白质纤维三类')
