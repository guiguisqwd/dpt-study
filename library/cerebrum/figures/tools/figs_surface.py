"""Figures 01-04: lobes, gyri and sulci of the lateral and medial surfaces, and the functional areas."""
from cerebfig import *  # noqa: F401,F403

K = 4300


def lat_stage(f, fx, fy, k=K): return Stage(f, 'lat', -0.009, 1.622, fx, fy, k)
def med_stage(f, fx, fy, k=K): return Stage(f, 'med', -0.009, 1.622, fx, fy, k)


def areas(st, names, op=0.9):
    for n in names:
        st.shape('area|' + n, shade(AREA_C[n]), tint(AREA_C[n], 0.35), 1.2, op=op)


def register(fig):

    @fig('01')
    def lobes():
        f = Fig('01', 2000, 1080, 'Lobes of the cerebral hemisphere: lateral and medial views of the right hemisphere', '大脑半球的分叶：右半球外侧面与内侧面')
        st = lat_stage(f, 520, 540); hindbrain(st); hemisphere(st)
        f.bi(520, 140, 'Lateral surface (anterior to the right)', '外侧面（前方在右）', 18, INK, 'middle', '700')
        inlabel(f, st.L(0.04, 1.672), 'Frontal lobe', '额叶', LOBE_C['frontal'])
        inlabel(f, st.L(-0.055, 1.672), 'Parietal lobe', '顶叶', LOBE_C['parietal'])
        inlabel(f, st.L(-0.012, 1.612), 'Temporal lobe', '颞叶', LOBE_C['temporal'])
        inlabel(f, st.L(-0.083, 1.618), 'Occipital', '枕叶', LOBE_C['occipital'], 15)
        column(f, 40, 215, 75, [('Central sulcus', '中央沟', st.L(-0.0215, 1.683)), ('Precentral gyrus', '中央前回', st.L(-0.004, 1.672), shade(LOBE_C['frontal'])),
                               ('Postcentral gyrus', '中央后回', st.L(-0.028, 1.667), shade(LOBE_C['parietal']))])
        label(f, 660, 965, 'Lateral sulcus', '外侧沟', to=st.L(0.012, 1.634))
        label(f, 40, 900, 'Cerebellum', '小脑', to=st.L(-0.055, 1.578))
        label(f, 380, 965, 'Brainstem', '脑干', to=st.L(-0.02, 1.557))
        sm = med_stage(f, 1450, 540); hindbrain(sm); hemisphere(sm); midline(sm)
        f.bi(1450, 140, 'Medial surface (anterior to the left)', '内侧面（前方在左）', 18, INK, 'middle', '700')
        inlabel(f, sm.L(0.047, 1.682), 'Frontal lobe', '额叶', LOBE_C['frontal'])
        inlabel(f, sm.L(-0.063, 1.668), 'Parietal', '顶叶', LOBE_C['parietal'], 15)
        inlabel(f, sm.L(-0.08, 1.612), 'Occipital lobe', '枕叶', LOBE_C['occipital'], 15)
        column(f, 1850, 215, 70, [('Central sulcus', '中央沟', sm.L(-0.022, 1.699)), ('Parieto-occipital', '顶枕沟', sm.L(-0.066, 1.652)), ('Calcarine sulcus', '距状沟', sm.L(-0.058, 1.617))])
        column(f, 985, 215, 64, [('Cingulate gyrus', '扣带回（边缘叶）', sm.L(0.022, 1.661), shade(LOBE_C['limbic'])), ('Corpus callosum', '胼胝体', sm.L(0.03, 1.643)),
                                 ('Thalamus', '丘脑', sm.L(-0.004, 1.628), shade(NUC_C['thalamus'])), ('Hypothalamus', '下丘脑', sm.L(0.012, 1.619), shade(NUC_C['hypothalamus']))])
        label(f, 1180, 965, 'Temporal lobe (medial part)', '颞叶（内侧部）', to=sm.L(0.022, 1.597), col=shade(LOBE_C['temporal']))
        label(f, 1700, 930, 'Cerebellum', '小脑', to=sm.L(-0.05, 1.583))
        note(f, 40, 1000, ['Surface patches are projected from the 3D model. The insular lobe lies in the depth of the lateral sulcus and is not seen from outside.'],
             ['表面分区由 3D 模型投影得到。岛叶位于外侧沟深部，从表面看不到。'])
        f.save('大脑半球分叶')

    @fig('02')
    def lateral_gyri():
        f = Fig('02', 1960, 1200, 'Gyri and sulci of the lateral surface (right hemisphere)', '外侧面的脑回与脑沟（右半球）')
        st = Stage(f, 'lat', -0.009, 1.622, 980, 620, 5600); hindbrain(st); hemisphere(st)
        L = st.L
        column(f, 1560, 190, 78, [
            ('Superior frontal gyrus', '额上回', L(0.03, 1.69)), ('Middle frontal gyrus', '额中回', L(0.045, 1.664)),
            ('Inferior frontal gyrus: opercular part', '额下回：岛盖部', L(0.022, 1.648)), ('Inferior frontal gyrus: triangular part', '额下回：三角部', L(0.039, 1.646)),
            ('Inferior frontal gyrus: orbital part', '额下回：眶部', L(0.042, 1.627)), ('Orbital gyri', '眶回', L(0.062, 1.624)),
            ('Temporal pole', '颞极', L(0.03, 1.596))])
        column(f, 40, 190, 78, [
            ('Postcentral gyrus', '中央后回', L(-0.03, 1.672)), ('Superior parietal lobule', '顶上小叶', L(-0.062, 1.68)),
            ('Supramarginal gyrus', '缘上回', L(-0.03, 1.652)), ('Angular gyrus', '角回', L(-0.066, 1.655)),
            ('Occipital gyri', '枕回', L(-0.085, 1.622)), ('Inferior temporal gyrus', '颞下回', L(-0.04, 1.599)),
            ('Occipital pole', '枕极', L(-0.096, 1.607)), ('Cerebellum', '小脑', L(-0.055, 1.578))])
        label(f, 720, 150, 'Central sulcus', '中央沟', to=L(-0.019, 1.688))
        label(f, 930, 150, 'Precentral gyrus', '中央前回', to=L(-0.004, 1.676))
        label(f, 1160, 1090, 'Lateral sulcus (Sylvian fissure)', '外侧沟（西尔维厄斯裂）', to=L(0.01, 1.6345))
        label(f, 830, 1090, 'Superior temporal gyrus', '颞上回', to=L(-0.004, 1.626))
        label(f, 560, 1090, 'Middle temporal gyrus', '颞中回', to=L(-0.02, 1.612))
        label(f, 1200, 150, 'Subcentral gyrus', '中央下回', to=L(-0.002, 1.642))
        note(f, 40, 1000, ['The dark patch is the floor of the lateral sulcus,', 'seen through the opened sulcus of the model.'], ['深色区域是外侧沟的底，', '在模型里透过张开的外侧沟可以看到。'])
        f.save('外侧面脑回与脑沟')

    @fig('03')
    def medial_gyri():
        f = Fig('03', 1960, 1200, 'Medial surface of the right hemisphere: gyri, corpus callosum and diencephalon', '右半球内侧面：脑回、胼胝体与间脑')
        st = Stage(f, 'med', -0.009, 1.622, 980, 620, 5600); hindbrain(st); hemisphere(st); midline(st)
        L = st.L
        column(f, 40, 190, 76, [
            ('Superior frontal gyrus (medial part)', '额上回（内侧部）', L(0.05, 1.68)), ('Cingulate gyrus', '扣带回', L(0.028, 1.6615), shade(LOBE_C['limbic'])),
            ('Septum pellucidum', '透明隔', L(0.017, 1.640)), ('Corpus callosum: genu', '胼胝体膝', L(0.0385, 1.636)),
            ('Corpus callosum: rostrum', '胼胝体嘴', L(0.024, 1.6245)), ('Hypothalamus', '下丘脑', L(0.0125, 1.6185), shade(NUC_C['hypothalamus'])),
            ('Optic chiasm', '视交叉', L(0.0165, 1.6115)), ('Pituitary gland', '垂体', L(0.0165, 1.600)), ('Pons', '脑桥', L(-0.002, 1.59))])
        column(f, 1590, 190, 76, [
            ('Paracentral lobule', '中央旁小叶', L(-0.03, 1.69)), ('Precuneus', '楔前叶', L(-0.058, 1.668), shade(LOBE_C['parietal'])),
            ('Parieto-occipital sulcus', '顶枕沟', L(-0.066, 1.652)), ('Cuneus', '楔叶', L(-0.082, 1.633), shade(LOBE_C['occipital'])),
            ('Calcarine sulcus', '距状沟', L(-0.058, 1.617)), ('Lingual gyrus', '舌回', L(-0.075, 1.606), shade(LOBE_C['occipital'])),
            ('Fourth ventricle', '第四脑室', L(-0.024, 1.585)), ('Cerebellum', '小脑', L(-0.05, 1.578))])
        label(f, 500, 150, 'Corpus callosum: body', '胼胝体干', to=L(0.0, 1.6473))
        label(f, 760, 150, 'Fornix', '穹窿', to=L(-0.0063, 1.636))
        label(f, 890, 150, 'Thalamus', '丘脑', to=L(-0.0083, 1.6253), col=shade(NUC_C['thalamus']))
        label(f, 1020, 150, 'Pineal gland', '松果体', to=L(-0.0237, 1.616))
        label(f, 1180, 150, 'Corpus callosum: splenium', '胼胝体压部', to=L(-0.035, 1.627))
        label(f, 500, 1090, 'Mammillary body', '乳头体', to=L(0.0055, 1.613))
        label(f, 730, 1090, 'Midbrain', '中脑', to=L(-0.006, 1.609))
        label(f, 900, 1090, 'Parahippocampal gyrus', '海马旁回', to=L(0.009, 1.592), col=shade(LOBE_C['limbic']))
        f.save('内侧面脑回胼胝体与间脑')

    @fig('04')
    def functional():
        f = Fig('04', 2000, 1260, 'Functional areas of the cortex with Brodmann numbers', '皮质功能区与布罗德曼分区编号')
        st = lat_stage(f, 500, 500); hindbrain(st); hemisphere(st, lobes=False, fill='#f6efe0')
        areas(st, ['v-assoc', '5-7', '39-40', 'wernicke', 's1', 'm1', '6', '8', 'broca'])
        f.bi(500, 130, 'Lateral surface', '外侧面', 18, INK, 'middle', '700')
        sm = med_stage(f, 1480, 500); hindbrain(sm); hemisphere(sm, lobes=False, fill='#f6efe0'); midline(sm)
        areas(sm, ['v-assoc', '5-7', 's1', 'm1', '6', '8', 'v1']); sm.shape('area|paracentral', shade(AREA_C['m1']), tint(AREA_C['m1'], 0.55), 1.2, dash='4 3')
        f.bi(1480, 130, 'Medial surface', '内侧面', 18, INK, 'middle', '700')
        L = st.L
        for p, t in [(L(-0.003, 1.668), '4'), (L(0.012, 1.682), '6'), (L(0.03, 1.69), '8'), (L(-0.027, 1.666), '3,1,2'), (L(-0.058, 1.682), '5,7'), (L(-0.036, 1.653), '40'), (L(-0.067, 1.655), '39'),
                     (L(-0.03, 1.626), '22'), (L(0.022, 1.647), '44'), (L(0.039, 1.646), '45'), (L(-0.083, 1.62), '18,19')]:
            f.text(p[0], p[1] + 5, t, 15, '#2b2b2b', 'middle', '700')
        M = sm.L
        for p, t in [(M(-0.031, 1.692), '4'), (M(-0.014, 1.684), '6'), (M(0.006, 1.684), '8'), (M(-0.044, 1.684), '3,1,2'), (M(-0.058, 1.668), '7'), (M(-0.062, 1.617), '17'), (M(-0.082, 1.628), '18,19')]:
            f.text(p[0], p[1] + 5, t, 15, '#2b2b2b', 'middle', '700')
        label(f, 1010, 230, 'Supplementary motor area (medial area 6)', '辅助运动区（6 区内侧部）', to=M(-0.012, 1.676), col=shade(AREA_C['6']))
        label(f, 1560, 900, 'Primary visual cortex (calcarine banks)', '初级视皮质（距状沟两岸）', to=M(-0.055, 1.6165), col=shade(AREA_C['v1']))
        label(f, 1690, 190, 'Paracentral lobule: leg and foot', '中央旁小叶：下肢和足的代表区', to=M(-0.037, 1.695), col=shade(AREA_C['m1']))
        label(f, 40, 900, 'Primary auditory cortex (41, 42) lies inside the lateral sulcus', '初级听皮质（41、42 区）在外侧沟内', to=L(-0.022, 1.637), col=shade(AREA_C['a1']))
        rows = [('m1', 'Primary motor cortex (4): precentral gyrus', '初级运动皮质（4 区）：中央前回'), ('6', 'Premotor cortex and supplementary motor area (6)', '运动前皮质与辅助运动区（6 区）'),
                ('8', 'Frontal eye field (8)', '额叶眼区（8 区）'), ('broca', 'Broca area (44, 45): inferior frontal gyrus', 'Broca 区（44、45 区）：额下回'),
                ('s1', 'Primary somatosensory cortex (3, 1, 2): postcentral gyrus', '初级躯体感觉皮质（3、1、2 区）：中央后回'), ('5-7', 'Somatosensory association cortex (5, 7)', '躯体感觉联合皮质（5、7 区）'),
                ('39-40', 'Supramarginal (40) and angular (39) gyri', '缘上回（40 区）与角回（39 区）'), ('wernicke', 'Wernicke area (posterior 22)', 'Wernicke 区（22 区后部）'),
                ('v1', 'Primary visual cortex (17)', '初级视皮质（17 区）'), ('v-assoc', 'Visual association cortex (18, 19)', '视觉联合皮质（18、19 区）')]
        for i, (k, en, zh) in enumerate(rows):
            swatch(f, 60 + (i % 2) * 960, 1000 + (i // 2) * 44, AREA_C[k], en, zh, 14)
        note(f, 40, 944, ['Areas are approximated from the gyri of the model; real borders do not follow the sulci exactly. Language areas are shown on this right hemisphere only for position: they are usually on the left.'],
             ['各区按模型的脑回近似画出，真实边界并不完全沿脑沟。语言区画在右半球只为示意位置，实际多在左半球。'])
        f.save('皮质功能区')
