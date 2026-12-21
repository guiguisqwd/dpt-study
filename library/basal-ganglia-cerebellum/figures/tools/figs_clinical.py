"""Figures 10, 12, 13: blood supply, cerebellar signs by region, acupoints over the posterior cranial fossa."""
from bgcfig import *
from figs_cb import cb_silhouette, both, INF_POST, SUP_POST, ANT, V_ANT, V_POST


def vessel(f, pts, col, w=5, arrow=False):
    d = curve(pts)
    f.raw(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w + 2.5}" stroke-linecap="round" opacity=".75"/>')
    if arrow: f.arrow(d, col, w)
    else: f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def register(fig):
    @fig('10')
    def f10():
        f = Fig('10', 1180, 1440, 'Blood supply of the basal ganglia and the cerebellum', '基底节和小脑的血供')
        f.bi(40, 120, 'A. Perforating arteries to the basal ganglia (coronal section; arteries drawn projected from in front)', 'A. 进入基底节的穿支动脉（冠状切面；动脉在切面前方，投影画出）', 15, INK, 'start', '700')
        st = Stage(f, 'coronal', 0, -1.636, 590, 400, 4300)
        clip_begin(f, 250, 150, 680, 465)
        for side in ('right', 'left'):
            st.shape('cortex-' + side, BRAIN_E, '#e4dccb', 1.0, rough=False, solid=False)
        st.shape('corpus-callosum', BRAIN_E, '#f7f1e4', 1.3)
        for side in ('right', 'left'):
            st.shape('lateral-ventricle-' + side, C['ventricle'], tint(C['ventricle'], 0.5), 1.2)
            st.organ('thalamus-' + side, 'thalamus'); st.organ('caudate-nucleus-' + side, 'caudate', k=0.5)
            st.organ('putamen-' + side, 'putamen', k=0.5); st.organ('globus-pallidus-' + side, 'gpe', k=0.5)
        st.shape('third-ventricle', C['ventricle'], tint(C['ventricle'], 0.5), 1.2)
        f.end()
        ica = st.P(-0.0215, -1.6035)
        vessel(f, [st.P(-0.0215, -1.594), ica], '#7a2a22', 9)
        mca = [ica, st.P(-0.030, -1.6085), st.P(-0.040, -1.6095), st.P(-0.050, -1.613)]
        aca = [ica, st.P(-0.014, -1.6085), st.P(-0.006, -1.6105), st.P(-0.003, -1.618)]
        vessel(f, mca, C['mca'], 7); vessel(f, aca, C['aca'], 6)
        for x, tx, ty in ((-0.027, -0.0265, -1.632), (-0.031, -0.0295, -1.635), (-0.035, -0.0315, -1.630)):
            vessel(f, [st.P(x, -1.6088), st.P(x + 0.001, -1.618), st.P(tx, ty)], C['mca'], 2.4, arrow=True)
        for x, tx, ty in ((-0.0165, -0.0185, -1.6235), (-0.0125, -0.0165, -1.6275)):
            vessel(f, [st.P(x, -1.6082), st.P(x - 0.001, -1.616), st.P(tx, ty)], C['aca'], 2.4, arrow=True)
        vessel(f, [st.P(-0.004, -1.6135), st.P(-0.009, -1.6145), st.P(-0.0135, -1.622), st.P(-0.0125, -1.640), st.P(-0.0145, -1.6455)], '#7a5aa6', 2.8, arrow=True)
        L, R = 40, 920
        label(f, L, 200, 'Caudate nucleus', '尾状核', C['caudate'], to=st.at('caudate-nucleus-right', 0.6, 0.15))
        label(f, L, 265, 'Putamen', '壳核', C['putamen'], to=st.at('putamen-right', 0.3, 0.4))
        label(f, L, 330, 'Lateral lenticulostriate arteries', '外侧豆纹动脉', C['mca'], to=st.P(-0.0345, -1.620))
        label(f, L, 395, 'Middle cerebral artery (MCA)', '大脑中动脉（MCA）', C['mca'], to=st.P(-0.046, -1.611))
        label(f, L, 500, 'Internal carotid artery', '颈内动脉', '#7a2a22', to=st.P(-0.0215, -1.597))
        label(f, R, 200, 'Thalamus', '丘脑', C['thalamus'], to=st.at('thalamus-left', 0.55, 0.45))
        label(f, R, 265, 'Globus pallidus', '苍白球', C['gpe'], to=st.at('globus-pallidus-left', 0.5, 0.5))
        label(f, R, 330, 'Recurrent artery of Heubner', 'Heubner 返动脉', '#7a5aa6', to=st.P(-0.0128, -1.633))
        label(f, R, 395, 'Medial lenticulostriate arteries', '内侧豆纹动脉', C['aca'], to=st.P(-0.0135, -1.617))
        label(f, R, 460, 'Anterior cerebral artery (A1)', '大脑前动脉（A1 段）', C['aca'], to=st.P(-0.007, -1.6103))
        note(f, 40, 650, ["Heubner's artery ends in the head of the caudate nucleus, which lies in front of this section."], ['Heubner 返动脉的终点是尾状核头，位置在这个切面的前方。'], INK)
        # --- panel B
        y0 = 735
        f.bi(40, y0, 'B. Three cerebellar arteries seen from the right side', 'B. 右侧面观的三条小脑动脉', 15, INK, 'start', '700')
        sl = Stage(f, 'lat', -0.028, -1.583, 560, y0 + 320, 5600)
        terr = {'sca': ['anterior-quadrangular-lobule-right', 'posterior-quadrangular-lobule-right', 'superior-semilunar-lobule-right'],
                'pica': ['inferior-semilunar-lobule-right', 'gracile-lobule-right', 'biventral-lobule-right', 'tonsil-of-cerebellum-right']}
        for n in terr['pica']: sl.shape(n, C['pica'], tint(C['pica'], 0.7), 1.1)
        for n in terr['sca']: sl.shape(n, C['sca'], tint(C['sca'], 0.72), 1.1)
        for n in ['midbrain-right', 'pons-right', 'medulla-oblongata-right']: sl.shape(n, BRAIN_E, '#ece2cc', 1.3)
        sl.shape('flocculus-right', C['aica'], tint(C['aica'], 0.55), 1.4)
        vert = [sl.P(-0.005, -1.541), sl.P(-0.002, -1.558), sl.P(0.003, -1.571), sl.P(0.0085, -1.5775)]
        bas = [sl.P(0.0085, -1.5775), sl.P(0.0105, -1.590), sl.P(0.0095, -1.6035)]
        vessel(f, vert, '#7a2a22', 7); vessel(f, bas, '#7a2a22', 8)
        sca = [sl.P(0.0095, -1.602), sl.P(-0.004, -1.6035), sl.P(-0.022, -1.6085), sl.P(-0.040, -1.607), sl.P(-0.056, -1.600)]
        aica = [sl.P(0.0102, -1.584), sl.P(-0.004, -1.5825), sl.P(-0.017, -1.581), sl.P(-0.030, -1.5835)]
        pica = [sl.P(-0.0015, -1.560), sl.P(-0.012, -1.557), sl.P(-0.024, -1.563), sl.P(-0.034, -1.5615), sl.P(-0.050, -1.570), sl.P(-0.062, -1.580)]
        vessel(f, sca, C['sca'], 4.5, arrow=True); vessel(f, aica, C['aica'], 4.5, arrow=True); vessel(f, pica, C['pica'], 4.5, arrow=True)
        R = 880
        label(f, R, y0 + 110, 'Superior cerebellar artery (SCA)', '小脑上动脉（SCA）', C['sca'], to=sca[2])
        label(f, R, y0 + 190, 'Basilar artery', '基底动脉', '#7a2a22', to=bas[1])
        label(f, R, y0 + 270, 'Anterior inferior cerebellar artery (AICA)', '小脑下前动脉（AICA）', '#8a6510', to=aica[1])
        label(f, R, y0 + 350, 'Flocculus', '绒球', '#8a6510', to=sl.at('flocculus-right', 0.6, 0.5))
        label(f, R, y0 + 430, 'Posterior inferior cerebellar artery (PICA)', '小脑下后动脉（PICA）', C['pica'], to=pica[1])
        label(f, R, y0 + 510, 'Vertebral artery', '椎动脉', '#7a2a22', to=vert[1])
        label(f, 40, y0 + 150, 'SCA territory: superior surface', 'SCA 供血区：上面', C['sca'], to=sl.at('posterior-quadrangular-lobule-right', 0.3, 0.3))
        label(f, 40, y0 + 250, 'Horizontal fissure', '水平裂', '#a3271a', to=sl.at('superior-semilunar-lobule-right', 0.08, 0.7))
        label(f, 40, y0 + 440, 'PICA territory: posteroinferior surface', 'PICA 供血区：后下面', C['pica'], to=sl.at('inferior-semilunar-lobule-right', 0.3, 0.7))
        compass(f, 700, y0 + 60, 'Anterior →', '前 →')
        note(f, 40, 1350, ['The AICA and PICA territories vary from person to person; the picture shows the usual pattern.'], ['AICA 和 PICA 的供血区因人而异；图中是常见的分布。'], INK)
        f.save('基底节与小脑的血供')

    @fig('12')
    def f12():
        f = Fig('12', 1180, 900, 'Cerebellar signs by region', '按部位区分的小脑体征')
        st = Stage(f, 'sup', 0, 0.046, 300, 380, 5000)
        bands = [(-0.0075, 0.0075, 'vermis'), (0.0075, 0.021, 'intermediate'), (-0.021, -0.0075, 'intermediate'), (0.021, 0.06, 'lateral'), (-0.06, -0.021, 'lateral')]
        for lo, hi, key in bands:
            a, b = st.P(lo, 0.005), st.P(hi, 0.09)
            clip_begin(f, a[0], a[1], b[0] - a[0], b[1] - a[1])
            cb_silhouette(st, tint(C[key], 0.55))
            f.end()
        for x in (0.0075, 0.021, -0.0075, -0.021):
            a, b = st.P(x, 0.012), st.P(x, 0.082)
            f.path('M%.1f,%.1f L%.1f,%.1f' % (*a, *b), INK, 1.3, 'none', dash='3 5', rough=False, op=0.7)
        fl = st.P(0, 0.095)
        f.box(fl[0] - 150, fl[1] - 6, 300, 44, C['floc'], tint(C['floc'], 0.6), sw=1.8)
        TEXTS.setdefault(f.n, []).append(('Flocculonodular lobe (on the underside)', '绒球小结叶（在下面）'))
        f.bi(fl[0], fl[1] + 12, 'Flocculonodular lobe (on the underside)', '绒球小结叶（在下面）', 12, C['floc'], 'middle', '700', zcol=C['floc'], gap=15)
        compass(f, 270, 128, 'Anterior ↑ (seen from above)', '前 ↑（上面观）')
        cards = [('vermis', st.P(0.0, 0.050), 'Vermis → fastigial nucleus', '蚓部 → 顶核', 'Truncal ataxia, wide-based unsteady gait, titubation', '躯干共济失调、宽基不稳步态、躯干或头部摆动'),
                 ('intermediate', st.P(0.014, 0.036), 'Intermediate zone → interposed nuclei', '中间区 → 中间核（栓状核、球状核）', 'Limb ataxia on the same side', '同侧肢体共济失调'),
                 ('lateral', st.P(0.038, 0.050), 'Lateral hemisphere → dentate nucleus', '外侧半球 → 齿状核', 'Same side: dysmetria, intention tremor, dysdiadochokinesia, decomposed movement; dysarthria', '同侧：辨距不良、意向性震颤、轮替运动障碍、动作分解；构音障碍'),
                 ('floc', (fl[0] + 150, fl[1] + 16), 'Flocculonodular lobe → vestibular nuclei', '绒球小结叶 → 前庭神经核', 'Loss of balance, nystagmus, vertigo', '平衡丧失、眼球震颤、眩晕')]
        X, W = 640, 500
        ys = [150, 300, 450, 620]
        for (key, pt, en, zh, s_en, s_zh), y in zip(cards, ys):
            col = C[key]
            le, lz = wrap(s_en, 62), wrap(s_zh, 34)
            h = 62 + (len(le) + len(lz)) * 19
            f.box(X, y, W, h, col, tint(col, 0.88), sw=2)
            f.raw(f'<rect x="{X}" y="{y}" width="10" height="{h}" rx="4" fill="{col}"/>')
            TEXTS.setdefault(f.n, []).append((en, zh))
            f.bi(X + 26, y + 26, en, zh, 14, col, 'start', '700', zcol=col)
            ty = y + 68
            for ln in le: f.text(X + 26, ty, ln, 13, INK, 'start', '600'); ty += 19
            for ln in lz: f.text(X + 26, ty, ln, 12, ZH, 'start', '400', 'zh-CN'); ty += 19
            f.leader(X, y + h / 2, pt[0], pt[1], col); f.circle(pt[0], pt[1], 3.5, col, '#fff', 1)
        note(f, 40, 730, ['A lesion of one hemisphere gives signs in the limbs of the same side.', 'A midline lesion affects the trunk and gait on both sides.'],
             ['一侧半球的病变，体征出现在同侧肢体。', '中线病变影响躯干和步态，两侧都受累。'], INK)
        f.save('小脑体征分区')

    @fig('13')
    def f13():
        f = Fig('13', 1180, 960, 'Five acupoints at the back of the head, over the posterior cranial fossa', '枕项部的五个穴位与颅后窝')
        st = Stage(f, 'post', 0, -1.592, 590, 480, 4700)
        clip_begin(f, 220, 128, 740, 690)
        for n in ('parietal-bone-left', 'parietal-bone-right', 'temporal-bone-left', 'temporal-bone-right'): st.shape(n, BONE_E, BONE, 1.3)
        for n in ('axis', 'atlas'): st.shape(n, BONE_E, BONE, 1.2)
        st.shape('occipital-bone', BONE_E, '#f6eedb', 1.6)
        for base in INF_POST + ['tonsil-of-cerebellum'] + SUP_POST:
            for n in both(base): st.shape(n, C['lateral'], tint(C['lateral'], 0.75), 1.0, dash='5 4', op=0.6, rough=False)
        for n in ['declive', 'folium-of-vermis', 'tuber-of-vermis', 'pyramis-of-vermis', 'uvula-of-vermis']: st.shape(n, C['vermis'], tint(C['vermis'], 0.7), 1.0, dash='5 4', op=0.6, rough=False)
        f.end()
        YU, YL = -1.6085, -1.557
        a, b = st.P(-0.062, YU), st.P(0.062, YU)
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*a, *b), '#a3271a', 1.4, 'none', dash='6 5', rough=False)
        eop = st.P(0, -1.6045)
        f.path(blob(ell(eop[0], eop[1], 13, 8, 10)), BONE_E, 1.5, '#e6dcc2')
        pts = {'GV17': (0, YU), 'BL9': (0.0145, YU), 'GB19': (0.033, YU), 'GV16': (0, YL), 'GB20': (0.036, YL)}
        for code, (x, y) in pts.items():
            for sgn in ((1,) if x == 0 else (1, -1)):
                p = st.P(sgn * x, y); f.circle(p[0], p[1], 7, '#c0392b', '#fff', 2)
        L, R = 40, 930
        label(f, R, 230, 'GV17 Naohu', 'GV17 脑户', '#a3271a', to=st.P(0, YU))
        label(f, R, 300, 'BL9 Yuzhen', 'BL9 玉枕', '#a3271a', to=st.P(0.0145, YU))
        label(f, R, 370, 'GB19 Naokong', 'GB19 脑空', '#a3271a', to=st.P(0.033, YU))
        label(f, R, 560, 'GB20 Fengchi', 'GB20 风池', '#a3271a', to=st.P(0.036, YL))
        label(f, R, 630, 'GV16 Fengfu', 'GV16 风府', '#a3271a', to=st.P(0, YL))
        label(f, R, 720, 'Atlas (C1)', '寰椎（C1）', ZH, to=st.at('atlas', 0.8, 0.5))
        label(f, L, 200, 'Parietal bone', '顶骨', ZH, to=st.P(-0.035, -1.655))
        label(f, L, 290, 'Occipital bone', '枕骨', ZH, to=st.P(-0.028, -1.630))
        label(f, L, 380, 'Upper border of the protuberance', '枕外隆凸上缘水平', '#a3271a', to=st.P(-0.055, YU))
        label(f, L, 470, 'External occipital protuberance', '枕外隆凸', INK, to=(eop[0] - 8, eop[1]))
        label(f, L, 560, 'Cerebellum (inside the skull, dashed)', '小脑（在颅内，虚线）', C['lateral'], to=st.P(-0.030, -1.588))
        label(f, L, 650, 'Mastoid process', '乳突', ZH, to=st.at('temporal-bone-left', 0.35, 0.93))
        label(f, L, 740, 'Axis (C2)', '枢椎（C2）', ZH, to=st.at('axis', 0.3, 0.6))
        compass(f, 520, 108, 'Seen from behind', '后面观')
        note(f, 40, 850, ['Learning reference only: point positions are schematic and show no needle depth or direction.'], ['仅供学习参考：穴位位置为示意，不表示进针深度或方向。'], INK)
        f.save('枕项部穴位与颅后窝')
