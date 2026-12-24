"""Figures 04-07: the cerebellum (surface views, midsagittal section, deep nuclei and peduncles, cortical circuit)."""
from bgcfig import *

ANT = ['anterior-quadrangular-lobule', 'wing-of-central-lobule']
SUP_POST = ['posterior-quadrangular-lobule', 'superior-semilunar-lobule']
INF_POST = ['inferior-semilunar-lobule', 'gracile-lobule', 'biventral-lobule']
V_ANT = ['lingula-of-cerebellum', 'central-lobule', 'culmen']
V_POST = ['declive', 'folium-of-vermis', 'tuber-of-vermis', 'pyramis-of-vermis', 'uvula-of-vermis']
LOBE = {**{n: 'antlobe' for n in ANT + V_ANT}, **{n: 'postlobe' for n in SUP_POST + INF_POST + V_POST + ['tonsil-of-cerebellum']},
        'flocculus': 'floc', 'nodule-of-vermis': 'floc'}


def both(name): return [name + '-right', name + '-left']


def lobe_shape(st, name, w=1.2, k=0.6, op=None):
    key = LOBE[re.sub(r'-(right|left)$', '', name)]
    st.shape(name, C[key], tint(C[key], k), w, op=op)


def envelope(st, name, lower=True, n=14, x0=None, x1=None):
    """Posterior (lower=True) or anterior edge of a shape, as figure points from left to right."""
    pts = [p for r in st.rings(name) for p in r]
    a, b = min(p[0] for p in pts), max(p[0] for p in pts)
    a, b = (a if x0 is None else x0), (b if x1 is None else x1)
    out = []
    for i in range(n):
        lo, hi = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
        col = [p for p in pts if lo <= p[0] <= hi]
        if col: out.append(st.P((lo + hi) / 2, (max if lower else min)(p[1] for p in col)))
    return out


def cb_silhouette(st, fill='#efe6d6'):
    for base in INF_POST + ['tonsil-of-cerebellum'] + SUP_POST + ANT:
        for n in both(base): st.shape(n, BRAIN_E, fill, 1.0, rough=False)
    for n in V_ANT + V_POST: st.shape(n, BRAIN_E, fill, 1.0, rough=False)


def register(fig):
    @fig('04')
    def f04():
        f = Fig('04', 1180, 1180, 'Cerebellum from above and from below: lobes, fissures and zones', '小脑上面观和下面观：分叶、裂和纵区')
        # --- superior view
        st = Stage(f, 'sup', 0, 0.046, 590, 330, 5400)
        f.bi(40, 120, 'A. Superior surface', 'A. 上面', 15, INK, 'start', '700')
        for base in INF_POST:
            for n in both(base): lobe_shape(st, n, 1.0, 0.75)
        for base in SUP_POST:
            for n in both(base): lobe_shape(st, n)
        for n in ['declive', 'folium-of-vermis']: lobe_shape(st, n, 1.4, 0.45)
        for n in both('anterior-quadrangular-lobule'): lobe_shape(st, n)
        for n in ['culmen', 'central-lobule']: lobe_shape(st, n, 1.4, 0.45)
        for side in ('left', 'right'):
            pts = shared_border(st, 'anterior-quadrangular-lobule-' + side, 'posterior-quadrangular-lobule-' + side)
            f.path('M' + ' L'.join('%.1f,%.1f' % p for p in pts), '#a3271a', 3.2, 'none', dash='9 6', rough=False)
        for x in (0.0075, 0.021):  # zone borders on the right half only
            a, b = st.P(x, 0.010), st.P(x, 0.083)
            f.path('M%.1f,%.1f L%.1f,%.1f' % (*a, *b), INK, 1.6, 'none', dash='3 5', rough=False)
        zy = st.P(0, 0.089)[1]
        for x, en, zh, key in ((0.0, 'Vermis', '蚓部', 'vermis'), (0.0145, 'Intermediate zone', '中间区', 'intermediate'), (0.038, 'Lateral hemisphere', '外侧半球', 'lateral')):
            TEXTS.setdefault(f.n, []).append((en, zh))
            f.bi(st.P(x, 0)[0], zy, en, zh, 12, C[key], 'middle', '700', gap=15)
        L, R = 40, 905
        label(f, L, 190, 'Anterior lobe', '前叶', C['antlobe'], to=st.at('anterior-quadrangular-lobule-left', 0.45, 0.4))
        label(f, L, 255, 'Primary fissure', '原裂', '#a3271a', to=(lambda b: b[len(b) // 2])(shared_border(st, 'anterior-quadrangular-lobule-left', 'posterior-quadrangular-lobule-left')))
        label(f, L, 320, 'Posterior lobe', '后叶', C['postlobe'], to=st.at('superior-semilunar-lobule-left', 0.35, 0.55))
        label(f, L, 420, 'Superior semilunar lobule', '上半月小叶', C['postlobe'], to=st.at('superior-semilunar-lobule-left', 0.2, 0.75))
        label(f, R, 190, 'Culmen (vermis)', '山顶（蚓部）', C['antlobe'], to=st.at('culmen', 0.6, 0.5))
        label(f, R, 255, 'Quadrangular lobule', '方形小叶', C['antlobe'], to=st.at('anterior-quadrangular-lobule-right', 0.6, 0.55))
        label(f, R, 320, 'Declive (vermis)', '山坡（蚓部）', C['postlobe'], to=st.at('declive', 0.6, 0.45))
        label(f, R, 385, 'Simple lobule', '单小叶', C['postlobe'], to=st.at('posterior-quadrangular-lobule-right', 0.72, 0.62))
        label(f, R, 450, 'Folium (vermis)', '蚓叶（蚓部）', C['postlobe'], to=st.at('folium-of-vermis', 0.6, 0.75))
        compass(f, 560, 108, 'Anterior ↑', '前 ↑')
        # --- inferior view
        y0 = 560
        f.bi(40, y0 + 60, 'B. Inferior surface (brainstem cut away)', 'B. 下面（脑干已切除）', 15, INK, 'start', '700')
        sb = Stage(f, 'inf', 0, 0.046, 590, y0 + 320, 5400)
        for base in SUP_POST + ANT:
            for n in both(base): sb.shape(n, C['postlobe'], tint(C['postlobe'], 0.8), 1.0)
        for base in INF_POST:
            for n in both(base): lobe_shape(sb, n)
        for n in ['tuber-of-vermis', 'pyramis-of-vermis', 'uvula-of-vermis']: lobe_shape(sb, n, 1.4, 0.45)
        for n in both('tonsil-of-cerebellum'): sb.shape(n, C['tonsil'], tint(C['tonsil'], 0.55), 1.6)
        for n in both('pons') + both('medulla-oblongata'): sb.shape(n, BRAIN_E, '#f6f1e6', 1.2, dash='5 4', rough=False, op=0.85)
        lobe_shape(sb, 'nodule-of-vermis', 1.6, 0.4)
        for n in both('flocculus'): lobe_shape(sb, n, 1.6, 0.4)
        label(f, L, y0 + 140, 'Flocculus', '绒球', C['floc'], to=sb.at('flocculus-right', 0.4, 0.5))
        label(f, L, y0 + 205, 'Posterolateral fissure', '后外侧裂', '#a3271a', to=sb.at('flocculus-right', 0.5, 1.12))
        label(f, L, y0 + 270, 'Biventral lobule', '二腹小叶', C['postlobe'], to=sb.at('biventral-lobule-right', 0.3, 0.6))
        label(f, L, y0 + 335, 'Inferior semilunar lobule', '下半月小叶', C['postlobe'], to=sb.at('inferior-semilunar-lobule-right', 0.25, 0.6))
        label(f, L, y0 + 420, 'Horizontal fissure (at the rim)', '水平裂（在边缘）', '#a3271a', to=sb.at('inferior-semilunar-lobule-right', 0.12, 0.86))
        label(f, R, y0 + 140, 'Brainstem (cut)', '脑干（切面）', ZH, to=sb.at('pons-left', 0.6, 0.5))
        label(f, R, y0 + 205, 'Nodule (vermis)', '小结（蚓部）', C['floc'], to=sb.at('nodule-of-vermis', 0.6, 0.5))
        label(f, R, y0 + 270, 'Tonsil', '小脑扁桃体', C['tonsil'], to=sb.at('tonsil-of-cerebellum-left', 0.6, 0.55))
        label(f, R, y0 + 335, 'Uvula (vermis)', '蚓垂（蚓部）', C['postlobe'], to=sb.at('uvula-of-vermis', 0.6, 0.6))
        label(f, R, y0 + 400, 'Pyramid (vermis)', '蚓锥体（蚓部）', C['postlobe'], to=sb.at('pyramis-of-vermis', 0.6, 0.6))
        label(f, R, y0 + 465, 'Tuber (vermis)', '蚓结节（蚓部）', C['postlobe'], to=sb.at('tuber-of-vermis', 0.6, 0.7))
        legend(f, 40, 1085, [(C['floc'], 'Flocculonodular lobe = nodule + both flocculi', '绒球小结叶 = 小结 + 两侧绒球', 'fill')])
        f.save('小脑上面观与下面观')

    @fig('05')
    def f05():
        f = Fig('05', 1180, 900, 'Midsagittal section: the vermis, the fourth ventricle and the brainstem', '正中矢状切面：蚓部、第四脑室和脑干')
        P0 = dict(cx=-0.040, cy=-1.592, fx=650, fy=455, k=5600)
        st = Stage(f, 'midsag', **P0); sl = Stage(f, 'lat', **P0)
        clip_begin(f, 250, 128, 660, 632)
        st.shape('cortex-right', BRAIN_E, '#e9e2d3', 1.0, rough=False)
        st.shape('occipital-bone', BONE_E, BONE, 1.3)
        for n in ('atlas', 'axis'): st.shape(n, BONE_E, BONE, 1.2)
        for n in ['midbrain-right', 'pons-right', 'medulla-oblongata-right']: st.shape(n, BRAIN_E, '#ece2cc', 1.3)
        for n in ['superior-colliculus-right', 'inferior-colliculus-right']: st.shape(n, BRAIN_E, '#e3d7bd', 1.1)
        st.shape('fourth-ventricle', C['ventricle'], tint(C['ventricle'], 0.5), 1.3)
        st.shape('aqueduct-of-midbrain', C['ventricle'], tint(C['ventricle'], 0.5), 1.1)
        for n in ['superior-semilunar-lobule-right', 'inferior-semilunar-lobule-right', 'posterior-quadrangular-lobule-right', 'anterior-quadrangular-lobule-right']:
            st.shape(n, BRAIN_E, '#efe6d6', 1.0, rough=False)
        for n in V_ANT + V_POST + ['nodule-of-vermis']: lobe_shape(st, n, 1.5, 0.5)
        sl.shape('tonsil-of-cerebellum-right', C['tonsil'], tint(C['tonsil'], 0.6), 1.6, dash='6 4', op=0.75)
        f.end()
        L, R = 40, 930
        label(f, L, 150, 'Declive', '山坡', C['postlobe'], to=st.at('declive', 0.35, 0.4))
        label(f, L, 215, 'Folium', '蚓叶', C['postlobe'], to=st.at('folium-of-vermis', 0.3, 0.5))
        label(f, L, 280, 'Tuber', '蚓结节', C['postlobe'], to=st.at('tuber-of-vermis', 0.3, 0.5))
        label(f, L, 345, 'Pyramid', '蚓锥体', C['postlobe'], to=st.at('pyramis-of-vermis', 0.3, 0.5))
        label(f, L, 410, 'Uvula', '蚓垂', C['postlobe'], to=st.at('uvula-of-vermis', 0.35, 0.6))
        label(f, L, 500, 'Tonsil (beside the midline, dashed)', '小脑扁桃体（在正中线旁，虚线）', C['tonsil'], to=sl.at('tonsil-of-cerebellum-right', 0.3, 0.7))
        label(f, L, 590, 'Occipital bone', '枕骨', ZH, to=st.P(-0.070, -1.5655))
        label(f, L, 680, 'Foramen magnum', '枕骨大孔', ZH, to=st.P(-0.026, -1.5545))
        label(f, R, 150, 'Primary fissure', '原裂', '#a3271a', to=st.P(-0.0455, -1.6095))
        label(f, R, 215, 'Culmen', '山顶', C['antlobe'], to=st.at('culmen', 0.6, 0.3))
        label(f, R, 280, 'Central lobule', '中央小叶', C['antlobe'], to=st.at('central-lobule', 0.7, 0.4))
        label(f, R, 345, 'Lingula', '小舌', C['antlobe'], to=st.at('lingula-of-cerebellum', 0.8, 0.5))
        label(f, R, 410, 'Midbrain', '中脑', ZH, to=st.at('midbrain-right', 0.75, 0.5))
        label(f, R, 475, 'Fourth ventricle', '第四脑室', '#3f6f96', to=st.at('fourth-ventricle', 0.6, 0.35))
        label(f, R, 540, 'Pons', '脑桥', ZH, to=st.at('pons-right', 0.7, 0.5))
        label(f, R, 605, 'Nodule', '小结', C['floc'], to=st.at('nodule-of-vermis', 0.6, 0.5))
        label(f, R, 670, 'Posterolateral fissure', '后外侧裂', '#a3271a', to=st.at('nodule-of-vermis', 0.05, 0.55))
        label(f, R, 735, 'Medulla oblongata', '延髓', ZH, to=st.at('medulla-oblongata-right', 0.6, 0.55))
        compass(f, 700, 108, 'Anterior →', '前 →')
        legend(f, 40, 790, [(C['antlobe'], 'Anterior lobe', '前叶', 'fill'), (C['postlobe'], 'Posterior lobe', '后叶', 'fill')], gap=40)
        legend(f, 330, 790, [(C['floc'], 'Flocculonodular lobe', '绒球小结叶', 'fill')])
        f.save('小脑正中矢状切面')

    @fig('06')
    def f06():
        f = Fig('06', 1180, 1380, 'Deep cerebellar nuclei and the three peduncles', '小脑深部核团与三对小脑脚')
        f.bi(40, 120, 'A. Deep nuclei seen from above (schematic positions)', 'A. 深部核团上面观（位置为示意）', 15, INK, 'start', '700')
        st = Stage(f, 'sup', 0, 0.046, 590, 420, 5200)
        clip_begin(f, 250, 150, 700, 470)
        cb_silhouette(st)
        for n in both('pons'): st.shape(n, BRAIN_E, '#ece2cc', 1.1, rough=False)
        f.end()
        st.shape('fourth-ventricle', C['ventricle'], tint(C['ventricle'], 0.5), 1.2)
        for x in (0.0075, 0.021, -0.0075, -0.021):
            a, b = st.P(x, 0.012), st.P(x, 0.082)
            f.path('M%.1f,%.1f L%.1f,%.1f' % (*a, *b), INK, 1.2, 'none', dash='3 5', rough=False, op=0.6)
        for s in (-1, 1):
            c = st.P(s * 0.0225, 0.0455)
            pts = [(c[0] + (44 + (7 if k % 2 else -5)) * math.cos(2 * math.pi * k / 18), c[1] + (27 + (6 if k % 2 else -4)) * math.sin(2 * math.pi * k / 18)) for k in range(18)]
            f.path(blob(pts, 0.6), C['dentate'], 1.8, tint(C['dentate'], 0.5))
            for x, y, rx, ry, key in ((0.0125, 0.0415, 9, 15, 'interposed'), (0.0085, 0.0405, 8, 9, 'interposed'), (0.0035, 0.0395, 11, 11, 'fastigial')):
                p = st.P(s * x, y); nucleus(f, p[0], p[1], rx, ry, key)
        zy = st.P(0, 0.089)[1]
        for x, en, zh, key in ((0.0, 'Vermis', '蚓部', 'vermis'), (0.0143, 'Interm.', '中间区', 'intermediate'), (0.036, 'Lateral hemisphere', '外侧半球', 'lateral')):
            f.bi(st.P(x, 0)[0], zy, en, zh, 12, C[key], 'middle', '700', gap=15)
        TEXTS.setdefault(f.n, []).extend([('Vermis', '蚓部'), ('Lateral hemisphere', '外侧半球')])
        label(f, 40, 300, 'Dentate nucleus', '齿状核', C['dentate'], to=st.P(-0.026, 0.047))
        label(f, 40, 400, 'Emboliform nucleus', '栓状核', C['interposed'], to=st.P(-0.0125, 0.0425))
        label(f, 40, 500, 'Pons', '脑桥', ZH, to=st.at('pons-left', 0.4, 0.7))
        label(f, 930, 230, 'Fourth ventricle', '第四脑室', '#3f6f96', to=st.at('fourth-ventricle', 0.6, 0.4))
        label(f, 930, 330, 'Fastigial nucleus', '顶核', C['fastigial'], to=st.P(0.0035, 0.0395))
        label(f, 930, 430, 'Globose nucleus', '球状核', C['interposed'], to=st.P(0.0085, 0.0405))
        label(f, 930, 530, 'Cerebellar hemisphere', '小脑半球', ZH, to=st.P(0.038, 0.060))
        # --- panel B: lateral view
        y0 = 720
        f.bi(40, y0, 'B. The three peduncles seen from the right side', 'B. 右侧面观的三对小脑脚', 15, INK, 'start', '700')
        sl = Stage(f, 'lat', -0.028, -1.585, 560, y0 + 290, 5400)
        for n in ['superior-semilunar-lobule-right', 'inferior-semilunar-lobule-right', 'gracile-lobule-right', 'biventral-lobule-right',
                  'posterior-quadrangular-lobule-right', 'anterior-quadrangular-lobule-right', 'tonsil-of-cerebellum-right']:
            sl.shape(n, BRAIN_E, '#f4eee2', 1.0, rough=False, dash='4 4', op=0.8)
        for n in ['midbrain-right', 'pons-right', 'medulla-oblongata-right']: sl.shape(n, BRAIN_E, '#ece2cc', 1.3)
        for n in ['superior-colliculus-right', 'inferior-colliculus-right']: sl.shape(n, BRAIN_E, '#e3d7bd', 1.1)
        hub = sl.P(-0.040, -1.590)
        f.path(blob(ell(hub[0], hub[1], 34, 26, 12)), C['dentate'], 1.5, tint(C['dentate'], 0.6))
        scp = [sl.P(-0.036, -1.593), sl.P(-0.027, -1.602), sl.P(-0.017, -1.609), sl.P(-0.010, -1.612)]
        mcp = [sl.P(-0.036, -1.589), sl.P(-0.026, -1.590), sl.P(-0.016, -1.590), sl.P(-0.006, -1.590)]
        icp = [sl.P(-0.037, -1.586), sl.P(-0.029, -1.580), sl.P(-0.023, -1.570), sl.P(-0.020, -1.556)]
        tract(f, mcp, C['intermediate'], 20); tract(f, scp, C['sca'], 11); tract(f, icp, C['pica'], 11)
        R = 880
        label(f, R, y0 + 110, 'Superior peduncle: to the midbrain', '小脑上脚：连中脑', C['sca'], to=scp[2])
        label(f, R, y0 + 180, 'Midbrain', '中脑', ZH, to=sl.at('midbrain-right', 0.8, 0.5))
        label(f, R, y0 + 260, 'Middle peduncle: to the pons', '小脑中脚：连脑桥', C['intermediate'], to=mcp[3])
        label(f, R, y0 + 330, 'Pons', '脑桥', ZH, to=sl.at('pons-right', 0.85, 0.7))
        label(f, R, y0 + 410, 'Inferior peduncle: to the medulla', '小脑下脚：连延髓', C['pica'], to=icp[2])
        label(f, R, y0 + 480, 'Medulla oblongata', '延髓', ZH, to=sl.at('medulla-oblongata-right', 0.75, 0.75))
        label(f, 40, y0 + 180, 'Cerebellum (outline)', '小脑（轮廓）', ZH, to=sl.at('superior-semilunar-lobule-right', 0.3, 0.5))
        label(f, 40, y0 + 300, 'Deep nuclei', '深部核团', C['dentate'], to=(hub[0] - 20, hub[1]))
        compass(f, 700, y0 + 60, 'Anterior →', '前 →')
        note(f, 40, 1290, ['Lateral to medial: dentate, emboliform, globose, fastigial. Each zone of cortex projects to the nucleus beneath it.'],
             ['从外到内：齿状核、栓状核、球状核、顶核。每个纵区的皮质投射到它下方的核团。'], INK)
        f.save('小脑深部核团与小脑脚')
