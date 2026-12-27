"""Figures 08-09: the corticospinal and corticonuclear fibres from cortex to cord, and the relay through the thalamus."""
from cerebfig import *  # noqa: F401,F403

CN = '#b8383a'   # corticonuclear fibres
TH = NUC_C['thalamus']


def brainstem_front(f, st):
    """Midbrain and pons of the coronal section, with the medulla of the anterior view under them (same coordinates)."""
    sa = Stage(f, 'ant', 0.0, 0.0, 0, 0, st.k); sa.fx, sa.fy, sa.mx, sa.my = st.fx, st.fy, st.mx, st.my
    for side in ('r', 'l'):
        sa.shape('Medulla oblongata', '#8a8170', '#f1e9d8', 1.3, side=side)
        sa.shape('Olive', '#a59c88', '#e9dfc8', 1.0, side=side)
        sa.shape('Pyramid of medulla oblongata', '#a08a55', '#f3e3b4', 1.1, side=side)
    for side in ('r', 'l'):
        st.shape('Midbrain', '#8a8170', '#f1e9d8', 1.3, side=side)
        st.shape('Base of peduncle', '#a08a55', '#f3e3b4', 1.1, side=side)
        st.shape('Pons', '#8a8170', '#efe6d2', 1.3, side=side)


def register(fig):

    @fig('08')
    def corticospinal():
        f = Fig('08', 2000, 1400, 'Corticospinal and corticonuclear fibres: from the motor cortex to the spinal cord', '皮质脊髓束与皮质核束：从运动皮质到脊髓')
        st = Stage(f, 'cor', 0.0, 1.62, 560, 640, 6200)
        L = st.L
        # spinal cord stub under the medulla
        a, b = L(-0.0075, 1.541), L(0.0075, 1.541)
        f.path(f'M{a[0]:.1f},{a[1]:.1f} L{a[0] + 6:.1f},1318 L{b[0] - 6:.1f},1318 L{b[0]:.1f},{b[1]:.1f}Z', '#8a8170', 1.3, '#f1e9d8')
        brainstem_front(f, st); section(st)
        f.bi(L(-0.0105, 1.6265)[0], L(-0.0105, 1.6265)[1], 'Thalamus', '丘脑', 13, shade(TH, 0.55), 'middle', '700', zcol=shade(TH, 0.55))
        TEXTS.setdefault('08', []).append(('Thalamus', '丘脑'))
        compass(f, 560, 1352, [(-1, 0, 'Right', '右'), (1, 0, 'Left', '左')])
        # corticospinal fibres of the right hemisphere
        hub = [L(-0.0235, 1.647), L(-0.0215, 1.630), L(-0.0162, 1.609), L(-0.0055, 1.590), L(-0.0038, 1.566), L(-0.003, 1.548)]
        for origin in (L(-0.0065, 1.690), L(-0.022, 1.686), L(-0.045, 1.679)):
            cord(f, [origin, lerp(origin, hub[0], 0.6), hub[0]], TRACT, 3.2)
        cord(f, hub, TRACT, 5.5)
        cross = [hub[-1], L(0.001, 1.540), (L(0.0045, 1.535)[0], 1195), (L(0.0045, 1.535)[0], 1300)]
        cord(f, cross, TRACT, 4.5)
        cord(f, [hub[-1], (L(-0.0028, 1.54)[0], 1200), (L(-0.0028, 1.54)[0], 1300)], TRACT, 2.2, dash='6 5')
        # corticonuclear fibres to the facial nuclei
        nr, nl = L(-0.0125, 1.5835), L(0.0125, 1.5835)
        face = L(-0.0635, 1.648)
        cn = [face, L(-0.04, 1.6505), L(-0.027, 1.643), L(-0.0185, 1.630), L(-0.0118, 1.609), L(-0.0085, 1.596)]
        cord(f, cn, CN, 3.2)
        arrow(f, [cn[-1], L(0.002, 1.590), (nl[0] - 12, nl[1] - 6)], CN, 2.6)
        arrow(f, [cn[-1], (nr[0] + 4, nr[1] - 14)], CN, 2.2, dash='5 4')
        for p in (nr, nl): f.circle(p[0], p[1], 9, '#fff', CN, 2.5)
        # numbered course (AN-12)
        for n, p, dx in [(1, L(-0.045, 1.679), -30), (2, hub[0], -34), (3, hub[1], -36), (4, hub[2], -34), (5, hub[3], 36), (6, hub[4], -30), (7, L(0.001, 1.540), 34)]:
            f.step(p[0] + dx, p[1], n, shade(TRACT, 0.85))
        label(f, 40, 1010, 'Facial nucleus', '面神经核', to=(nr[0] - 9, nr[1]), col=CN)
        label(f, 700, 1010, 'Corticonuclear fibres to both sides', '皮质核束到两侧', to=L(0.004, 1.5895), col=CN)
        label(f, 700, 1230, 'Lateral corticospinal tract (crossed, about 90%)', '皮质脊髓侧束（已交叉，约 90%）', to=(cross[-2][0] + 3, 1232), col=shade(TRACT))
        label(f, 40, 1230, 'Anterior corticospinal tract (uncrossed, about 10%)', '皮质脊髓前束（未交叉，约 10%）', to=(L(-0.0028, 1.54)[0] - 2, 1232), col=shade(TRACT))
        label(f, 40, 300, 'Face area', '面部代表区', to=face, col=CN)
        label(f, 40, 170, 'Arm and hand area', '上肢和手代表区', to=L(-0.045, 1.6805), col=shade(TRACT))
        label(f, 700, 150, 'Leg area (medial surface)', '下肢代表区（内侧面）', to=L(-0.0065, 1.691), col=shade(TRACT))
        y = 120
        steps = [
            (('Motor cortex', '运动皮质'), 'Upper motor neurons lie in layer V of the precentral gyrus, the premotor and supplementary motor areas and the parietal cortex.', '上运动神经元位于中央前回、运动前区、辅助运动区和顶叶皮质的第 V 层。'),
            (('Corona radiata', '放射冠'), 'The fibres fan down through the white matter and converge towards the capsule.', '纤维在白质里呈扇形下行，向内囊汇聚。'),
            (('Posterior limb of the internal capsule', '内囊后肢'), 'All fibres are packed between the thalamus and the lentiform nucleus: a small lesion here weakens face, arm and leg together.', '全部纤维挤在丘脑与豆状核之间：这里的小病灶会让面、上肢、下肢一起无力。'),
            (('Base of the cerebral peduncle (midbrain)', '大脑脚底（中脑）'), 'The fibres occupy the middle part of the peduncle on the front of the midbrain.', '纤维占大脑脚底的中间部分，位于中脑前面。'),
            (('Basilar part of the pons', '脑桥基底部'), 'The bundle is split into small fascicles between the pontine nuclei.', '纤维束被脑桥核分隔成许多小束。'),
            (('Pyramid of the medulla', '延髓锥体'), 'The fibres gather again into one bundle on the front of the medulla.', '纤维在延髓前面重新聚成一束。'),
            (('Pyramidal decussation', '锥体交叉'), 'About 90% of the fibres cross to the opposite side and descend as the lateral corticospinal tract; about 10% stay on the same side as the anterior corticospinal tract.', '约 90% 的纤维交叉到对侧，成为皮质脊髓侧束下行；约 10% 留在同侧，成为皮质脊髓前束。')]
        for n, (title, en, zh) in enumerate(steps, 1):
            y = card(f, 1090, y, 870, en, zh, shade(TRACT, 0.85), 13, title, num=n)
        card(f, 1090, y + 6, 870, 'Corticonuclear (corticobulbar) fibres leave the bundle in the brainstem and reach the motor nuclei of the cranial nerves on both sides. The lower face is the main exception: its neurons receive fibres from the opposite hemisphere only.',
             '皮质核束（皮质延髓束）在脑干离开纤维束，到达两侧的脑神经运动核。主要的例外是下半面部：支配它的神经元只接受对侧半球的纤维。', CN, 13, ('Corticonuclear fibres', '皮质核束'))
        f.save('皮质脊髓束与皮质核束走行')

    @fig('09')
    def thalamic_relay():
        f = Fig('09', 2000, 1180, 'The thalamus as a relay: each nucleus and the cortex it projects to', '丘脑的中继：各核团及其投射的皮质')
        st = Stage(f, 'lat', -0.009, 1.622, 540, 560, 5000); hindbrain(st); hemisphere(st, op=0.75)
        L = st.L
        c = L(-0.008, 1.6255)
        ell(f, c, 92, 60, shade(TH), tint(TH, 0.45), 2, dash='6 4', op=0.92)
        f.bi(c[0], c[1] + 84, 'Thalamus (deep to the surface)', '丘脑（位于深部）', 13, shade(TH, 0.55), 'middle', '700', zcol=shade(TH, 0.55))
        TEXTS.setdefault('09', []).append(('Thalamus (deep to the surface)', '丘脑（位于深部）'))
        rows = [
            (1, SENS, L(-0.013, 1.624), L(-0.029, 1.666), ('VPL and VPM: body and face sensation', '腹后外侧核与腹后内侧核：躯体与面部感觉'),
             'In: medial lemniscus and spinothalamic tract (VPL), trigeminal pathways and taste (VPM). Out: postcentral gyrus.', '传入：内侧丘系和脊髓丘脑束（腹后外侧核），三叉神经通路和味觉（腹后内侧核）。传出：中央后回。'),
            (2, shade(TRACT, 0.9), L(0.001, 1.629), L(0.004, 1.672), ('VA and VL: movement', '腹前核与腹外侧核：运动'),
             'In: basal ganglia and cerebellum. Out: premotor, supplementary motor and primary motor cortex.', '传入：基底节和小脑。传出：运动前区、辅助运动区和初级运动皮质。'),
            (3, AREA_C['v1'], L(-0.021, 1.6175), L(-0.092, 1.611), ('Lateral geniculate body: vision', '外侧膝状体：视觉'),
             'In: optic tract. Out: optic radiation to the primary visual cortex around the calcarine sulcus.', '传入：视束。传出：经视辐射到距状沟周围的初级视皮质。'),
            (4, AREA_C['a1'], L(-0.0155, 1.6165), L(-0.014, 1.6335), ('Medial geniculate body: hearing', '内侧膝状体：听觉'),
             'In: inferior colliculus. Out: auditory radiation to the primary auditory cortex inside the lateral sulcus.', '传入：下丘。传出：经听辐射到外侧沟内的初级听皮质。'),
            (5, '#5f7f3f', L(-0.005, 1.632), L(0.058, 1.664), ('Medial dorsal nucleus: planning and emotion', '背内侧核：计划与情绪'),
             'In: amygdala, hypothalamus and olfactory cortex. Out: prefrontal cortex.', '传入：杏仁核、下丘脑和嗅皮质。传出：前额叶皮质。'),
            (6, AREA_C['39-40'], L(-0.022, 1.628), L(-0.062, 1.666), ('Pulvinar and lateral posterior nucleus: attention', '丘脑枕与后外侧核：注意'),
             'In: superior colliculus and association cortex. Out: parietal, occipital and temporal association cortex.', '传入：上丘和联合皮质。传出：顶、枕、颞叶联合皮质。'),
            (7, LOBE_C['limbic'], None, None, ('Anterior nucleus: memory', '前核：记忆'),
             'In: mammillary body through the mammillothalamic tract. Out: cingulate gyrus on the medial surface (not seen in this view).', '传入：乳头体，经乳头丘脑束。传出：内侧面的扣带回（此视图看不到）。')]
        y = 120
        for n, col, a, b, title, en, zh in rows:
            if a:
                arrow(f, [a, b], col, 3.2)
                m = lerp(a, b, 0.62); f.step(m[0], m[1], n, col)
            y = card(f, 1100, y, 860, en, zh, col, 13, title, num=n)
        note(f, 40, 1040, ['Every sensory pathway except smell relays in the thalamus before it reaches the cortex. Arrows show direction only; the fibres run through the internal capsule.'],
             ['除嗅觉外，所有感觉通路都先在丘脑中继再到皮质。箭头只表示方向；纤维实际经内囊走行。'])
        f.save('丘脑中继与皮质投射')
