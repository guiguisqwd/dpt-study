"""Figures 01-03: where the basal ganglia lie (lateral view, coronal section, horizontal section)."""
from bgcfig import *

CB = ['superior-semilunar-lobule-right', 'inferior-semilunar-lobule-right', 'gracile-lobule-right', 'biventral-lobule-right',
      'posterior-quadrangular-lobule-right', 'anterior-quadrangular-lobule-right', 'tonsil-of-cerebellum-right']


def clip_half(f, st, name, key, side):
    """Recolour the medial part of a shape (GPi inside the globus pallidus outline)."""
    x0, x1, y0, y1 = st.box(name)
    a, b = st.P(x0, y0), st.P(x1, y1)
    w = (b[0] - a[0]) * 0.48
    cx = b[0] - w if side == 'right-of-figure' else a[0]
    cid = f.id('clip-' + name + str(len(f.p)))
    f.raw(f'<clipPath id="{cid}"><rect x="{cx:.1f}" y="{a[1] - 4:.1f}" width="{w:.1f}" height="{b[1] - a[1] + 8:.1f}"/></clipPath><g clip-path="url(#{cid})">')
    st.organ(name, key, k=0.45)
    f.end()


def register(fig):
    @fig('01')
    def f01():
        f = Fig('01', 1180, 800, 'Basal ganglia inside the right hemisphere: lateral view', '右侧大脑半球内的基底节：外侧面观')
        st = Stage(f, 'lat', -0.01, -1.64, 430, 392, 4300)
        st.shape('cortex-right', BRAIN_E, BRAIN, 1.6)
        for n in CB: st.shape(n, BRAIN_E, '#efe6d6', 1.1, rough=False)
        for n in ['midbrain-right', 'pons-right', 'medulla-oblongata-right']: st.shape(n, BRAIN_E, '#ece2cc', 1.2, rough=False)
        st.shape('lateral-ventricle-right', C['ventricle'], tint(C['ventricle'], 0.55), 1.3, op=0.9)
        st.organ('thalamus-right', 'thalamus', op=0.95)
        st.organ('caudate-nucleus-right', 'caudate', 1.8, k=0.5)
        st.organ('amygdaloid-body-right', 'stn', 1.4)
        st.organ('globus-pallidus-right', 'gpe', 1.3, dash='5 4', op=0.9)
        st.organ('putamen-right', 'putamen', 1.8, op=0.82, k=0.5)
        X = 860
        label(f, X, 150, 'Caudate nucleus: body', '尾状核体', C['caudate'], to=st.at('caudate-nucleus-right', 0.45, 0.06))
        label(f, X, 215, 'Caudate nucleus: head', '尾状核头', C['caudate'], to=st.at('caudate-nucleus-right', 0.93, 0.45))
        label(f, X, 280, 'Putamen (lateral, in front)', '壳核（在外侧，位于最前面）', C['putamen'], to=st.at('putamen-right', 0.8, 0.4))
        label(f, X, 345, 'Globus pallidus (medial to the putamen)', '苍白球（在壳核内侧）', C['gpe'], to=st.at('globus-pallidus-right', 0.75, 0.75))
        label(f, X, 410, 'Nucleus accumbens (below the caudate head)', '伏隔核（在尾状核头下方）', INK, to=st.at('caudate-nucleus-right', 0.9, 0.86))
        label(f, X, 475, 'Amygdala (at the end of the tail)', '杏仁体（在尾状核尾的末端）', C['stn'], to=st.at('amygdaloid-body-right', 0.7, 0.5))
        label(f, 40, 150, 'Lateral ventricle', '侧脑室', '#3f6f96', to=st.at('lateral-ventricle-right', 0.1, 0.55))
        label(f, 40, 215, 'Thalamus', '丘脑', C['thalamus'], to=st.at('thalamus-right', 0.25, 0.4))
        label(f, 40, 560, 'Caudate nucleus: tail', '尾状核尾', C['caudate'], to=st.at('caudate-nucleus-right', 0.3, 0.72))
        label(f, 40, 650, 'Cerebellum', '小脑', ZH, to=st.at('superior-semilunar-lobule-right', 0.4, 0.5))
        label(f, 560, 690, 'Pons', '脑桥', ZH, to=st.at('pons-right', 0.7, 0.6))
        compass(f, 700, 110, 'Anterior →', '前 →'); compass(f, 100, 110, '← Posterior', '← 后')
        note(f, 860, 590, ['The C-shaped caudate nucleus follows', 'the lateral ventricle from head to tail.'], ['C 形的尾状核从头到尾', '沿侧脑室走行。'])
        f.save('基底节外侧面观')

    @fig('02')
    def f02():
        f = Fig('02', 1180, 880, 'Coronal section through the lentiform nucleus and thalamus', '经豆状核和丘脑的冠状切面')
        st = Stage(f, 'coronal', 0, -1.64, 590, 420, 4700)
        for side in ('right', 'left'):
            st.shape('cortex-' + side, BRAIN_E, '#e4dccb', 1.0, rough=False, solid=False)
        st.shape('corpus-callosum', BRAIN_E, '#f7f1e4', 1.3)
        for side in ('right', 'left'):
            st.shape('lateral-ventricle-' + side, C['ventricle'], tint(C['ventricle'], 0.5), 1.2)
            st.shape('insula-' + side, BRAIN_E, '#d8cfbc', 1.0, rough=False, solid=False)
            st.shape('midbrain-' + side, BRAIN_E, '#ece2cc', 1.2, rough=False)
            st.shape('base-of-peduncle-' + side, BRAIN_E, '#f3ecdf', 1.1, rough=False)
            st.shape('pons-' + side, BRAIN_E, '#ece2cc', 1.2, rough=False)
            st.organ('thalamus-' + side, 'thalamus')
            st.organ('caudate-nucleus-' + side, 'caudate', k=0.5)
            st.organ('putamen-' + side, 'putamen', k=0.5)
            st.organ('globus-pallidus-' + side, 'gpe', k=0.5)
            clip_half(f, st, 'globus-pallidus-' + side, 'gpi', 'right-of-figure' if side == 'right' else 'left-of-figure')
            st.organ('red-nucleus-' + side, 'red')
        st.shape('third-ventricle', C['ventricle'], tint(C['ventricle'], 0.5), 1.2)
        # subthalamic nucleus and substantia nigra are not in the model: schematic
        for sgn in (-1, 1):
            a = st.P(sgn * 0.0125, -1.6135); nucleus(f, a[0], a[1], 22, 9, 'stn', rot=sgn * 0.5)
            b = st.P(sgn * 0.0115, -1.6065); nucleus(f, b[0], b[1], 27, 7, 'sn', rot=sgn * 0.75)
        L, R = 40, 930
        label(f, L, 150, 'Corpus callosum', '胼胝体', ZH, to=st.P(-0.012, -1.6535))
        label(f, L, 215, 'Caudate nucleus (body)', '尾状核（体）', C['caudate'], to=st.at('caudate-nucleus-right', 0.62, 0.12))
        label(f, L, 280, 'Lateral ventricle', '侧脑室', '#3f6f96', to=st.at('lateral-ventricle-right', 0.45, 0.25))
        label(f, L, 345, 'Insula', '岛叶', ZH, to=st.at('insula-right', 0.5, 0.35))
        label(f, L, 410, 'Putamen', '壳核', C['putamen'], to=st.at('putamen-right', 0.35, 0.5))
        label(f, L, 475, 'Globus pallidus, external segment (GPe)', '苍白球外侧部（GPe）', C['gpe'], to=st.at('globus-pallidus-right', 0.25, 0.6))
        label(f, L, 540, 'Globus pallidus, internal segment (GPi)', '苍白球内侧部（GPi）', C['gpi'], to=st.at('globus-pallidus-right', 0.8, 0.75))
        label(f, L, 640, 'Subthalamic nucleus (STN), schematic', '底丘脑核（STN），示意', C['stn'], to=st.P(-0.0135, -1.6135))
        label(f, L, 705, 'Substantia nigra, schematic', '黑质，示意', C['sn'], to=st.P(-0.0125, -1.6060))
        label(f, R, 150, 'Cerebral cortex', '大脑皮质', ZH, to=st.P(0.047, -1.668))
        label(f, R, 280, 'Internal capsule', '内囊', C['capsule'], to=st.P(0.0205, -1.6335))
        label(f, R, 345, 'Thalamus', '丘脑', C['thalamus'], to=st.at('thalamus-left', 0.55, 0.45))
        label(f, R, 410, 'Third ventricle', '第三脑室', '#3f6f96', to=st.at('third-ventricle', 0.5, 0.5))
        label(f, R, 540, 'Red nucleus', '红核', C['red'], to=st.at('red-nucleus-left', 0.5, 0.5))
        label(f, R, 605, 'Cerebral peduncle', '大脑脚', ZH, to=st.at('base-of-peduncle-left', 0.6, 0.5))
        label(f, R, 705, 'Pons', '脑桥', ZH, to=st.at('pons-left', 0.6, 0.5))
        note(f, 40, 790, ['Lateral to medial: insula, putamen, GPe, GPi, internal capsule, thalamus.'], ['从外到内：岛叶、壳核、GPe、GPi、内囊、丘脑。'], INK)
        f.save('冠状切面豆状核与丘脑')

    @fig('03')
    def f03():
        f = Fig('03', 1180, 960, 'Horizontal section: the internal capsule between the nuclei', '水平切面：核团之间的内囊')
        st = Stage(f, 'axial', 0, 0.008, 590, 470, 3700)
        for side in ('right', 'left'):
            st.shape('cortex-' + side, BRAIN_E, '#e4dccb', 1.0, rough=False, solid=False)
        st.shape('corpus-callosum', BRAIN_E, '#f7f1e4', 1.2, solid=False)
        for side in ('right', 'left'):
            st.shape('lateral-ventricle-' + side, C['ventricle'], tint(C['ventricle'], 0.5), 1.2)
            st.shape('insula-' + side, BRAIN_E, '#d8cfbc', 1.0, rough=False, solid=False)
            st.organ('thalamus-' + side, 'thalamus')
            st.organ('caudate-nucleus-' + side, 'caudate', k=0.5)
            st.organ('putamen-' + side, 'putamen', k=0.5)
            st.organ('globus-pallidus-' + side, 'gpe', k=0.5)
        st.shape('third-ventricle', C['ventricle'], tint(C['ventricle'], 0.5), 1.2)
        L, R = 40, 930
        label(f, R, 190, 'Caudate nucleus (head)', '尾状核（头）', C['caudate'], to=st.P(0.014, -0.022))
        label(f, R, 265, 'Internal capsule, anterior limb', '内囊前肢', C['capsule'], to=st.P(0.0138, -0.0147))
        label(f, R, 340, 'Putamen', '壳核', C['putamen'], to=st.at('putamen-right', 0.75, 0.4))
        label(f, R, 415, 'Globus pallidus', '苍白球', C['gpe'], to=st.at('globus-pallidus-right', 0.6, 0.55))
        label(f, R, 490, 'Internal capsule, posterior limb', '内囊后肢', C['capsule'], to=st.P(0.0235, 0.012))
        label(f, R, 565, 'Thalamus', '丘脑', C['thalamus'], to=st.at('thalamus-right', 0.5, 0.5))
        label(f, R, 640, 'Caudate nucleus (tail)', '尾状核（尾）', C['caudate'], to=st.P(0.027, 0.0245))
        label(f, L, 190, 'Frontal lobe', '额叶', ZH, to=st.P(-0.035, -0.055))
        label(f, L, 340, 'Insula', '岛叶', ZH, to=st.at('insula-left', 0.4, 0.5))
        label(f, L, 490, 'Third ventricle', '第三脑室', '#3f6f96', to=st.at('third-ventricle', 0.5, 0.5))
        label(f, L, 640, 'Lateral ventricle (atrium)', '侧脑室（三角区）', '#3f6f96', to=st.at('lateral-ventricle-left', 0.45, 0.85))
        compass(f, 560, 108, 'Anterior ↑', '前 ↑')
        note(f, 40, 815, ['Seen from above; the right side of the brain is on the right.', 'The caudate head and thalamus are medial to the internal capsule, the lentiform nucleus lateral.'],
             ['上面观；脑的右侧在图的右边。', '尾状核头和丘脑在内囊内侧，豆状核在内囊外侧。'], INK)
        f.save('水平切面内囊与基底节')
