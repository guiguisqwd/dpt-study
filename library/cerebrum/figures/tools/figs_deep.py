"""Figures 05-07: the diencephalon, the horizontal section through the internal capsule, and the fibres of the capsule."""
from cerebfig import *  # noqa: F401,F403

TH, HY = NUC_C['thalamus'], NUC_C['hypothalamus']


def capsule_pts(st):
    """Figure points along the right internal capsule on the axial stage (read from the section, model x, z)."""
    L = st.L
    return {'ant': [L(-0.0205, 0.0285), L(-0.0185, 0.022), L(-0.0162, 0.0165)], 'genu': L(-0.0142, 0.0122),
            'post': [L(-0.0158, 0.0085), L(-0.0185, 0.003), L(-0.0212, -0.003), L(-0.0238, -0.009)], 'retro': L(-0.0268, -0.0155)}


def register(fig):

    @fig('05')
    def diencephalon():
        f = Fig('05', 2000, 1220, 'Diencephalon in the midsagittal plane, and the nuclei of the thalamus', '正中矢状面上的间脑，以及丘脑的核团')
        X, Y, W, H = 40, 110, 1120, 960
        clip_begin(f, X, Y, W, H)
        st = Stage(f, 'med', -0.004, 1.621, X + W / 2, Y + H / 2, 15000); hindbrain(st); hemisphere(st); midline(st)
        clip_end(f, X, Y, W, H)
        L = st.L
        def tagbox(p, en, zh, col, anchor='middle', size=15):
            TEXTS.setdefault(f.n, []).append((en, zh)); f.bi(p[0], p[1], en, zh, size, shade(col, 0.55), anchor, '700', zcol=shade(col, 0.55))
        tagbox(L(-0.009, 1.627), 'Thalamus', '丘脑', TH, size=18)
        tagbox(L(0.004, 1.648), 'Corpus callosum', '胼胝体', '#8a7a55')
        tagbox(L(-0.007, 1.598), 'Pons', '脑桥', '#7d7566')
        tagbox(L(-0.004, 1.6105), 'Midbrain', '中脑', '#7d7566')
        column(f, 1180, 170, 70, [
            ('Fornix', '穹窿', L(-0.012, 1.634)), ('Interventricular foramen (in front of the thalamus)', '室间孔（丘脑前方）', L(0.0045, 1.6285)),
            ('Septum pellucidum', '透明隔', L(0.012, 1.639)),
            ('Hypothalamus', '下丘脑', L(0.0115, 1.620), shade(HY)), ('Optic chiasm', '视交叉', L(0.0165, 1.6115)), ('Infundibulum (pituitary stalk)', '漏斗（垂体柄）', L(0.0135, 1.607)),
            ('Mammillary body', '乳头体', L(0.0055, 1.613)), ('Pituitary gland: anterior and posterior lobes', '垂体：前叶与后叶', L(0.0165, 1.6005)),
            ('Pineal gland (epithalamus)', '松果体（上丘脑）', L(-0.0237, 1.616)), ('Cerebral aqueduct', '中脑水管', L(-0.0128, 1.6093)),
            ('Subthalamus (lateral to this plane)', '底丘脑（位于此切面外侧）', L(-0.006, 1.6165))], size=14)
        ell(f, L(0.0045, 1.6285), 7, 9, '#3f6f8f', CSF, 1.4)
        hs = [L(0.0035, 1.6235), L(-0.004, 1.6205), L(-0.012, 1.6185), L(-0.0185, 1.6185)]
        f.path(curve(hs), '#7a4a3a', 2.2, dash='7 5', rough=False)
        label(f, 60, 1040, 'Hypothalamic sulcus: border between thalamus and hypothalamus on the wall of the third ventricle', '下丘脑沟：第三脑室侧壁上丘脑与下丘脑的分界', to=None, size=13, col='#7a4a3a')
        f.raw(f'<path d="M60,1018 L120,1018" stroke="#7a4a3a" stroke-width="2.2" stroke-dasharray="7 5"/>')
        # thalamic nuclei, schematic (right thalamus seen from above and behind)
        ox, oy = 1640, 760
        f.bi(1610, 150, 'Nuclei of the thalamus (schematic)', '丘脑核团（示意）', 17, INK, 'start', '700')
        TEXTS.setdefault(f.n, []).append(('Nuclei of the thalamus (schematic)', '丘脑核团（示意）'))
        note(f, 1610, 196, ['Left thalamus from above; anterior is up.'], ['左侧丘脑上面观，前方在上。'], size=12)
        body = [(ox - 60, oy - 290), (ox + 30, oy - 300), (ox + 120, oy - 210), (ox + 165, oy - 40), (ox + 150, oy + 130), (ox + 60, oy + 215), (ox - 60, oy + 215), (ox - 130, oy + 120), (ox - 140, oy - 60), (ox - 120, oy - 210)]
        f.path(blob(body), shade(TH), 2, tint(TH, 0.72))
        f.path(curve([(ox - 10, oy + 190), (ox - 5, oy + 40), (ox - 5, oy - 120), (ox - 60, oy - 230)]), '#fff', 9, rough=False)
        f.path(curve([(ox - 5, oy - 120), (ox + 40, oy - 240)]), '#fff', 9, rough=False)
        f.path(curve([(ox + 20, oy + 40), (ox + 150, oy + 20)]), '#fff', 4, rough=False, dash='2 6')
        def nuc(dx, dy, code, col=TH):
            f.raw(f'<ellipse cx="{ox + dx}" cy="{oy + dy}" rx="30" ry="21" fill="#fff" fill-opacity=".8" stroke="{shade(col)}" stroke-width="1.5"/>')
            f.text(ox + dx, oy + dy + 5, code, 14, shade(col, 0.6), 'middle', '700')
        for dx, dy, code in [(-15, -255, 'A'), (-70, -60, 'MD'), (70, -165, 'VA'), (95, -95, 'VL'), (110, -25, 'VPL'), (48, -25, 'VPM'), (60, 55, 'LD'), (85, 110, 'LP'), (0, 160, 'Pul'), (-5, -20, 'CM')]:
            nuc(dx, dy, code)
        nuc(150, 195, 'LGB', '#7a6a3a'); nuc(80, 235, 'MGB', '#7a6a3a')
        f.path(curve([(ox + 150, oy - 250), (ox + 200, oy - 60), (ox + 195, oy + 120)]), shade(TH), 2.2, dash='5 4', rough=False)
        f.text(ox + 212, oy - 150, 'R', 14, shade(TH, 0.6), 'start', '700')
        rows = [('A', 'Anterior', '前核'), ('MD', 'Medial dorsal', '背内侧核'), ('VA', 'Ventral anterior', '腹前核'), ('VL', 'Ventral lateral', '腹外侧核'), ('VPL', 'Ventral posterolateral', '腹后外侧核'),
                ('VPM', 'Ventral posteromedial', '腹后内侧核'), ('LD', 'Lateral dorsal', '背外侧核'), ('LP', 'Lateral posterior', '后外侧核'), ('Pul', 'Pulvinar', '丘脑枕'), ('CM', 'Centromedian (intralaminar)', '中央中核（板内核）'),
                ('LGB', 'Lateral geniculate body', '外侧膝状体'), ('MGB', 'Medial geniculate body', '内侧膝状体'), ('R', 'Reticular nucleus (lateral shell)', '网状核（外侧薄壳）')]
        for i, (code, en, zh) in enumerate(rows):
            yy = 1030 + (i // 4) * 38; xx = 1180 + (i % 4) * 200
            TEXTS.setdefault(f.n, []).append((en, zh))
            f.text(xx, yy, code, 13, shade(TH, 0.6), 'start', '700'); f.bi(xx + 36, yy, en, zh, 11, INK, 'start', '600', gap=14, zsize=11)
        f.bi(ox - 5, oy - 322, 'White band: internal medullary lamina', '白色带：内髓板', 12, ZH, 'middle', '600')
        TEXTS.setdefault(f.n, []).append(('White band: internal medullary lamina', '内髓板'))
        f.save('间脑正中矢状面与丘脑核团')

    @fig('06')
    def horizontal_section():
        f = Fig('06', 2000, 1320, 'Horizontal section through the thalamus: the internal capsule and its neighbours', '经丘脑的水平切面：内囊及其毗邻')
        st = Stage(f, 'axial', 0.0, -0.009, 1000, 690, 6100)
        L = st.L
        def band():
            for side in (1, -1):
                pts = [L(side * x, z) for x, z in [(-0.0205, 0.0285), (-0.0185, 0.022), (-0.0162, 0.0165), (-0.0142, 0.0122), (-0.0158, 0.0085), (-0.0185, 0.003), (-0.0212, -0.003), (-0.0238, -0.009), (-0.0268, -0.0155)]]
                f.raw(f'<path d="{curve(pts)}" fill="none" stroke="{TRACT}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round" opacity=".6"/>')
        section(st, pre=band)
        cp = capsule_pts(st)
        compass(f, 1000, 160, [(0, -1, 'Anterior', '前'), (1, 0, 'Right', '右'), (-1, 0, 'Left', '左')])
        column(f, 1490, 300, 78, [
            ('Head of the caudate nucleus', '尾状核头', L(-0.0117, 0.0253), shade(NUC_C['caudate'])), ('Anterior limb of the internal capsule', '内囊前肢', cp['ant'][1], shade(TRACT)),
            ('Putamen', '壳', L(-0.0275, 0.012), shade(NUC_C['putamen'])), ('Genu of the internal capsule', '内囊膝', cp['genu'], shade(TRACT)),
            ('Globus pallidus', '苍白球', L(-0.0222, 0.004), shade(NUC_C['pallidus'])), ('Posterior limb of the internal capsule', '内囊后肢', cp['post'][2], shade(TRACT)),
            ('Thalamus', '丘脑', L(-0.011, -0.008), shade(TH)), ('Retrolentiform part of the internal capsule', '内囊豆状核后部', cp['retro'], shade(TRACT)),
            ('Lateral ventricle (posterior part)', '侧脑室（后部）', L(-0.022, -0.03))], size=15)
        ring = st.rings('Cortex', 'l'); outer = max(ring, key=area_of); tgt = L(0.058, 0.03)
        po = min((st.P2(*p) for p in outer), key=lambda p: (p[0] - tgt[0]) ** 2 + (p[1] - tgt[1]) ** 2)
        pi = min((st.P2(*p) for r in ring if r is not outer for p in r), key=lambda p: (p[0] - po[0]) ** 2 + (p[1] - po[1]) ** 2)
        cortex_pt = lerp(po, pi, 0.5)
        column(f, 40, 300, 78, [
            ('Cerebral cortex (grey matter)', '大脑皮质（灰质）', cortex_pt), ('White matter of the hemisphere', '半球白质', L(0.04, 0.045)),
            ('Corpus callosum (genu)', '胼胝体（膝）', L(0.004, 0.0385)), ('Lateral ventricle (anterior horn)', '侧脑室（前角）', L(0.0065, 0.027)),
            ('Septum pellucidum', '透明隔', L(0.0, 0.025)), ('Lentiform nucleus = putamen + globus pallidus', '豆状核 = 壳 + 苍白球', L(0.0245, 0.008)),
            ('Third ventricle', '第三脑室', L(0.0, -0.004)), ('Corpus callosum (splenium)', '胼胝体（压部）', L(0.004, -0.037))], size=15)
        note(f, 40, 1150, ['Section cut from the 3D model at the level of the thalamus. The cortex is drawn as a band of even thickness around the white matter.',
                           'The gold band marks the internal capsule: the white matter between the caudate nucleus and thalamus (medial) and the lentiform nucleus (lateral).'],
             ['切面取自 3D 模型的丘脑平面。皮质按等厚的一圈画在白质外面。', '金色带表示内囊：内侧是尾状核和丘脑，外侧是豆状核，中间的白质就是内囊。'])
        f.save('水平切面内囊及其毗邻')

    @fig('07')
    def capsule_fibres():
        f = Fig('07', 2000, 1280, 'Internal capsule (right side): fibres in each part and their arteries', '内囊（右侧）：各部的纤维与供血动脉')
        X, Y, W, H = 40, 110, 900, 1040
        clip_begin(f, X, Y, W, H)
        st = Stage(f, 'axial', -0.0215, 0.006, X + W / 2 + 30, Y + H / 2, 16500); section(st, both=True)
        L = st.L
        cp = capsule_pts(st)
        pts = cp['ant'] + [cp['genu']] + cp['post'] + [cp['retro']]
        f.raw(f'<path d="{curve(pts)}" fill="none" stroke="{TRACT}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" opacity=".35"/>')
        clip_end(f, X, Y, W, H)
        def dot(p, n, col):
            f.circle(p[0], p[1], 15, col, '#fff', 2.5); f.text(p[0], p[1] + 5.5, str(n), 15, '#fff', 'middle', '700')
        dot(cp['ant'][1], 1, '#8a9a6a'); dot(cp['genu'], 2, AREA_C['m1'])
        dot(cp['post'][1], 3, TRACT); dot(cp['post'][3], 4, SENS); dot(cp['retro'], 5, AREA_C['v1'])
        for p, en, zh, col in [(L(-0.0117, 0.0253), 'Caudate', '尾状核头', NUC_C['caudate']), (L(-0.0275, 0.014), 'Putamen', '壳', NUC_C['putamen']),
                               (L(-0.0228, 0.0035), 'GP', '苍白球', NUC_C['pallidus']), (L(-0.0105, -0.008), 'Thalamus', '丘脑', TH)]:
            f.bi(p[0], p[1], en, zh, 15, shade(col, 0.55), 'middle', '700', zcol=shade(col, 0.55))
        # somatotopy of the corticospinal fibres in the posterior limb
        a, b = cp['post'][0], cp['post'][2]
        for t, en in [(0.05, 'A'), (0.5, 'T'), (0.95, 'L')]:
            p = lerp(a, b, t); f.text(p[0] - 34, p[1] + 5, en, 14, shade(TRACT, 0.6), 'middle', '700')
        compass(f, 130, 200, [(0, -1, 'Anterior', '前'), (1, 0, 'Lateral', '外侧'), (-1, 0, 'Medial', '内侧')])
        y = 120
        y = card(f, 980, y, 980, 'Between the head of the caudate nucleus and the lentiform nucleus. Frontopontine fibres (frontal cortex to the pons) and the anterior thalamic radiation (thalamus to and from the frontal lobe).',
                 '位于尾状核头与豆状核之间。含额桥纤维（额叶皮质到脑桥）和丘脑前辐射（丘脑与额叶之间的往返纤维）。', '#6f7f4f', 13, ('Anterior limb', '前肢'), num=1)
        y = card(f, 980, y, 980, 'The bend, medial to the apex of the lentiform nucleus. Corticonuclear (corticobulbar) fibres to the motor nuclei of the cranial nerves: face, tongue, pharynx and larynx.',
                 '转折处，在豆状核尖的内侧。含皮质核束（皮质延髓束），到脑神经运动核：面部、舌、咽喉。', shade(AREA_C['m1']), 13, ('Genu', '膝'), num=2)
        y = card(f, 980, y, 980, 'Between the thalamus and the lentiform nucleus. Corticospinal fibres run in its anterior two-thirds, arranged from front to back as arm (A), trunk (T) and leg (L).',
                 '位于丘脑与豆状核之间。皮质脊髓束走在前三分之二，由前向后依次为上肢（A）、躯干（T）、下肢（L）。', shade(TRACT), 13, ('Posterior limb: motor part', '后肢：运动部分'), num=3)
        y = card(f, 980, y, 980, 'Behind the corticospinal fibres. Somatosensory fibres from the ventral posterior nucleus of the thalamus to the postcentral gyrus (middle thalamic radiation).',
                 '在皮质脊髓束后方。躯体感觉纤维由丘脑腹后核到中央后回（丘脑中央辐射）。', shade(SENS), 13, ('Posterior limb: sensory part', '后肢：感觉部分'), num=4)
        y = card(f, 980, y, 980, 'Behind the lentiform nucleus: optic radiation from the lateral geniculate body to the visual cortex. The sublentiform part lies below this section and carries the auditory radiation from the medial geniculate body.',
                 '豆状核后方：视辐射由外侧膝状体到视皮质。豆状核下部在此切面下方，含由内侧膝状体发出的听辐射。', shade(AREA_C['v1']), 13, ('Retrolentiform and sublentiform parts', '豆状核后部与豆状核下部'), num=5)
        y += 8
        f.bi(980, y + 16, 'Arteries (supply varies between people)', '供血动脉（个体间有差异）', 16, INK, 'start', '700'); y += 58
        TEXTS.setdefault(f.n, []).append(('Arteries (supply varies between people)', '供血动脉（个体间有差异）'))
        y = card(f, 980, y, 980, 'Lenticulostriate arteries from the middle cerebral artery: upper parts of both limbs and the genu. Recurrent artery of Heubner from the anterior cerebral artery: lower part of the anterior limb. Anterior choroidal artery from the internal carotid artery: lower part of the posterior limb and the retrolentiform part.',
                 '大脑中动脉的豆纹动脉：前肢、后肢的上部和膝。大脑前动脉的 Heubner 返动脉：前肢下部。颈内动脉的脉络丛前动脉：后肢下部和豆状核后部。', '#b8383a', 13)
        note(f, 40, 1170, ['Enlarged from the horizontal section of the model (figure 06). Numbers mark the middle of each part; fibre groups overlap in reality.'],
             ['由模型水平切面（图 06）放大。数字标在各部中间；实际各纤维束之间有重叠。'])
        f.save('内囊各部纤维与供血')
