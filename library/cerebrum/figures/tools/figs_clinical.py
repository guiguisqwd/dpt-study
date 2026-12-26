"""Figures 13-15: where a lesion sits and what it does, central against peripheral facial weakness, and the scalp points over the cortex."""
from cerebfig import *  # noqa: F401,F403
from figs_deep import capsule_pts

TH = NUC_C['thalamus']
RC, LC = '#c47a1a', '#365e91'      # fibres from the right / left hemisphere
A_COL, B_COL = '#b3261e', '#6a4c93'

# Scalp points on the midline in model coordinates (z, y), from tools/scalp-points.py (proportional measurement, approximate).
SCALP = {'glabella': (0.0869, 1.6192), 'hairline': (0.0681, 1.6745), 'GV24': (0.0612, 1.6818), 'GV21': (0.0057, 1.7035), 'MS6': (-0.0043, 1.7052),
         'GV20': (-0.0244, 1.7047), 'GV17': (-0.0989, 1.5938)}
SIDE = {'ST8': (0.043, 1.668), 'GB6': (0.017, 1.622), 'GB7': (0.0, 1.607)}   # placed by eye from the standard's description


def register(fig):

    @fig('13')
    def lesions():
        f = Fig('13', 2000, 1330, 'Where the lesion is: cortical lesions and small deep (lacunar) lesions', '病灶在哪里：皮质病灶与深部小（腔隙性）病灶')
        st = Stage(f, 'lat', -0.009, 1.622, 500, 520, 4700); hemisphere(st, lobes=False, fill='#f6efe0')
        for n in ('v-assoc', '39-40', 'wernicke', 's1', 'm1', 'broca'): st.shape('area|' + n, shade(AREA_C[n]), tint(AREA_C[n], 0.4), 1.2, op=0.9)
        L = st.L
        f.bi(500, 135, 'Cortex (lateral surface)', '皮质（外侧面）', 17, INK, 'middle', '700'); TEXTS.setdefault('13', []).append(('Cortex (lateral surface)', '皮质（外侧面）'))
        for n, p in [(1, L(-0.003, 1.662)), (2, L(-0.028, 1.660)), (3, L(0.031, 1.646)), (4, L(-0.03, 1.627)), (5, L(-0.052, 1.655)), (6, L(-0.088, 1.616))]: lesion(f, p, n)
        X, Y, W, H = 1010, 160, 470, 560
        f.bi(X + W / 2, 135, 'Deep structures (horizontal section)', '深部结构（水平切面）', 17, INK, 'middle', '700'); TEXTS.setdefault('13', []).append(('Deep structures (horizontal section)', '深部结构（水平切面）'))
        clip_begin(f, X, Y, W, H)
        sa = Stage(f, 'axial', -0.0195, 0.004, X + W / 2, Y + H / 2, 9800)
        cp = capsule_pts(sa)
        def band():
            f.raw(f'<path d="{curve(cp["ant"] + [cp["genu"]] + cp["post"] + [cp["retro"]])}" fill="none" stroke="{TRACT}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round" opacity=".6"/>')
        section(sa, pre=band)
        clip_end(f, X, Y, W, H)
        lesion(f, cp['post'][1], 7); lesion(f, sa.L(-0.0135, -0.0125), 8)
        for p, en, zh, col in [(sa.L(-0.0117, 0.0253), 'Caudate', '尾状核', NUC_C['caudate']), (sa.L(-0.0285, 0.017), 'Lentiform', '豆状核', NUC_C['putamen']), (sa.L(-0.0085, -0.002), 'Thalamus', '丘脑', TH)]:
            f.bi(p[0], p[1], en, zh, 13, shade(col, 0.55), 'middle', '700', zcol=shade(col, 0.55)); TEXTS.setdefault('13', []).append((en, zh))
        y = card(f, 1510, 160, 450, 'Cortical lesions add cortical signs: aphasia, neglect, apraxia, or loss of half the visual field. Weakness is uneven: face and arm more than leg, or the reverse.',
                 '皮质病灶会带来皮质体征：失语、忽略、失用或偏盲。无力不均匀：面部和上肢重于下肢，或相反。', '#5a564c', 13, ('Cortical pattern', '皮质型'))
        card(f, 1510, y + 6, 450, 'Small deep lesions give no cortical signs. Because the fibres are packed together, face, arm and leg are affected about equally.',
             '深部小病灶没有皮质体征。因为纤维挤在一起，面部、上肢、下肢受累程度相近。', '#5a564c', 13, ('Lacunar pattern', '腔隙型'))
        cards = [
            (('Precentral gyrus', '中央前回'), 'Weakness of the opposite face and arm, less of the leg.', '对侧面部和上肢无力，下肢较轻。'),
            (('Postcentral gyrus', '中央后回'), 'Loss of fine touch and position sense on the opposite side; objects cannot be recognised by feel.', '对侧精细触觉和位置觉减退；摸物不能辨认。'),
            (('Inferior frontal gyrus, dominant side (Broca)', '优势侧额下回（Broca 区）'), 'Non-fluent, effortful speech; comprehension mostly kept; repetition poor.', '言语不流利、费力；理解大致保留；复述差。'),
            (('Superior temporal gyrus, dominant (Wernicke)', '优势侧颞上回后部（Wernicke 区）'), 'Fluent speech with little meaning; comprehension and repetition poor.', '言语流利但内容空洞；理解和复述差。'),
            (('Inferior parietal lobule, usually right', '顶下小叶（多为右侧）'), 'Neglect of the left side of space and of the body.', '忽略左侧空间和左侧身体。'),
            (('Occipital lobe', '枕叶'), 'Loss of the opposite half of the visual field in both eyes.', '双眼对侧半视野缺损。'),
            (('Posterior limb of the internal capsule', '内囊后肢'), 'Pure motor weakness of the opposite face, arm and leg; no sensory or cortical signs.', '对侧面部、上肢、下肢单纯运动性无力；无感觉障碍和皮质体征。'),
            (('Ventral posterior nucleus of the thalamus', '丘脑腹后核'), 'Pure sensory loss of the opposite half of the body; burning pain may follow weeks later.', '对侧半身单纯感觉障碍；数周后可出现烧灼样疼痛。')]
        for i, (title, en, zh) in enumerate(cards):
            card(f, 40 + (i % 4) * 485, 830 + (i // 4) * 170, 465, en, zh, '#b3261e', 13, title, num=i + 1)
        f.save('病灶定位')

    @fig('14')
    def facial():
        f = Fig('14', 2000, 1160, 'Central and peripheral facial weakness: why the forehead is spared', '中枢性与周围性面瘫：为什么额部不受累')
        def mx(x, side): return x if side == 'r' else 1180 - x
        f.bi(330, 150, 'Right hemisphere', '右半球', 16, shade(RC), 'middle', '700'); f.bi(850, 150, 'Left hemisphere', '左半球', 16, shade(LC), 'middle', '700')
        for side, col in (('r', RC), ('l', LC)):
            x = mx(330, side)
            f.path(blob([(x - 110, 250), (x - 60, 205), (x + 40, 200), (x + 110, 240), (x + 90, 290), (x, 305), (x - 90, 295)]), shade(col), 2, tint(col, 0.7))
            f.bi(x, 248, 'Face area of the motor cortex', '运动皮质面部代表区', 13, shade(col, 0.6), 'middle', '700')
            f.box(x - 105, 465, 210, 170, '#8a8170', '#f4eddc', sw=1.3)
            ell(f, (x, 505), 78, 26, '#5a564c', '#fff'); ell(f, (x, 590), 78, 26, '#5a564c', '#fff')
            f.bi(x, 503, 'Upper-face cells', '上半面部神经元', 12, INK, 'middle', '700', gap=14, zsize=11); f.bi(x, 588, 'Lower-face cells', '下半面部神经元', 12, INK, 'middle', '700', gap=14, zsize=11)
        f.bi(590, 665, 'Facial nuclei in the pons', '脑桥的面神经核', 14, '#5a564c', 'middle', '700')
        for t in [('Right hemisphere', '右半球'), ('Left hemisphere', '左半球'), ('Face area of the motor cortex', '运动皮质面部代表区'), ('Upper-face cells', '上半面部神经元'), ('Lower-face cells', '下半面部神经元'), ('Facial nuclei in the pons', '脑桥的面神经核')]:
            TEXTS.setdefault('14', []).append(t)
        for side, col in (('r', RC), ('l', LC)):
            o = (mx(330, side), 306)
            arrow(f, [o, (mx(318, side), 400), (mx(318, side), 476)], col, 2.8)                                  # same side, upper cells
            arrow(f, [o, (mx(520, side), 400), (mx(790, side), 472), (mx(826, side), 480)], col, 2.8)             # opposite side, upper cells
            arrow(f, [o, (mx(500, side), 430), (mx(700, side), 560), (mx(768, side), 588)], col, 2.8)             # opposite side, lower cells
        # facial nerves to the face
        fx, fy = 590, 920
        f.raw(f'<ellipse cx="{fx}" cy="{fy}" rx="150" ry="135" fill="#f6efe0" stroke="#6b6355" stroke-width="2"/>')
        f.raw(f'<path d="M{fx - 150},{fy} L{fx + 150},{fy} M{fx},{fy - 135} L{fx},{fy + 135}" stroke="#8a8170" stroke-width="1.2" stroke-dasharray="5 4"/>')
        quad = {('r', 'u'): (fx - 70, fy - 55), ('r', 'd'): (fx - 70, fy + 60), ('l', 'u'): (fx + 70, fy - 55), ('l', 'd'): (fx + 70, fy + 60)}
        f.raw(f'<path d="M{fx - 150},{fy} A150,135 0 0 0 {fx},{fy + 135} L{fx},{fy} Z" fill="{tint(A_COL, 0.55)}" stroke="none"/>')
        f.raw(f'<path d="M{fx},{fy - 135} A150,135 0 0 1 {fx},{fy + 135} Z" fill="{tint(B_COL, 0.6)}" stroke="none"/>')
        for (side, half), p in quad.items():
            en, zh = ('Forehead, eye closure', '额部、闭眼') if half == 'u' else ('Mouth, cheek', '口、颊')
            f.bi(p[0], p[1], en, zh, 12, INK, 'middle', '600', gap=14, zsize=11)
        TEXTS.setdefault('14', []).extend([('Forehead, eye closure', '额部、闭眼'), ('Mouth, cheek', '口、颊')])
        f.bi(fx - 215, fy + 150, "Patient's right", '患者右侧', 13, '#6b706a', 'middle', '600'); f.bi(fx + 215, fy + 150, "Patient's left", '患者左侧', 13, '#6b706a', 'middle', '600')
        TEXTS.setdefault('14', []).extend([("Patient's right", '患者右侧'), ("Patient's left", '患者左侧')])
        for side in ('r', 'l'):
            hub = (mx(215, side), 730)
            f.path(curve([(mx(252, side), 505), (mx(205, side), 600), hub]), '#5a564c', 2.4, rough=False)
            f.path(curve([(mx(300, side), 616), (mx(250, side), 680), hub]), '#5a564c', 2.4, rough=False)
            arrow(f, [hub, (mx(300, side), 820), (mx(455, side), 868)], '#5a564c', 2.4)
            arrow(f, [hub, (mx(250, side), 900), (mx(452, side), 975)], '#5a564c', 2.4)
        f.bi(110, 690, 'Right facial nerve', '右面神经', 13, '#5a564c', 'middle', '700'); f.bi(1070, 690, 'Left facial nerve', '左面神经', 13, '#5a564c', 'middle', '700')
        TEXTS.setdefault('14', []).extend([('Right facial nerve', '右面神经'), ('Left facial nerve', '左面神经')])
        for p, t, col in [((850, 345), 'A', A_COL), ((965, 730), 'B', B_COL)]:
            f.raw(f'<circle cx="{p[0]}" cy="{p[1]}" r="21" fill="#fff" fill-opacity=".9" stroke="{col}" stroke-width="3.5"/>'); f.text(p[0], p[1] + 6, t, 18, col, 'middle', '700')
        y = 130
        y = card(f, 1270, y, 690, 'Cortex or internal capsule on the left. The right lower face loses its only supply and droops. The right forehead still wrinkles and the eye still closes, because the upper-face cells also receive fibres from the right hemisphere.',
                 '左侧皮质或内囊。右下半面部失去唯一的支配而下垂。右侧额部仍能皱起、眼仍能闭合，因为上半面部神经元还接受右半球的纤维。', A_COL, 13, ('Lesion A: central (upper motor neuron)', '病灶 A：中枢性（上运动神经元）'))
        y = card(f, 1270, y, 690, 'Facial nucleus or facial nerve on the left. Every muscle of the left half of the face is weak: the forehead does not wrinkle and the eye does not close.',
                 '左侧面神经核或面神经。左半面部所有肌肉都无力：额纹消失，眼不能闭合。', B_COL, 13, ('Lesion B: peripheral (lower motor neuron)', '病灶 B：周围性（下运动神经元）'))
        y = card(f, 1270, y, 690, 'Ask the patient to raise the eyebrows and close the eyes tightly, then to show the teeth. Forehead normal with a drooping mouth points above the nucleus, to the opposite hemisphere.',
                 '让患者抬眉、用力闭眼，再示齿。额部正常而口角下垂，提示病灶在面神经核以上、对侧半球。', '#5a564c', 13, ('At the bedside', '床旁检查'))
        for i, (col, en, zh) in enumerate([(RC, 'Fibres from the right hemisphere', '来自右半球的纤维'), (LC, 'Fibres from the left hemisphere', '来自左半球的纤维')]):
            f.raw(f'<path d="M1270,{y + 30 + i * 46} L1320,{y + 30 + i * 46}" stroke="{col}" stroke-width="3"/>'); f.bi(1335, y + 35 + i * 46, en, zh, 14, shade(col, 0.8), 'start', '600')
            TEXTS.setdefault('14', []).append((en, zh))
        f.save('中枢性与周围性面瘫')

    @fig('15')
    def scalp():
        f = Fig('15', 2000, 1340, 'Scalp points over the cerebral cortex (right side and top of the head)', '头皮穴位与大脑皮质的位置关系（右侧面与顶面）')
        st = Stage(f, 'lat', -0.009, 1.64, 560, 520, 4300)
        L = st.L
        for b in ('Maxilla', 'Zygomatic bone', 'Nasal bone', 'Sphenoid bone', 'Temporal bone', 'Occipital bone', 'Parietal bone', 'Frontal bone'):
            st.shape(b, BONE_E, BONE, 1.4, op=0.95)
        hindbrain(st, op=0.55); hemisphere(st, lobes=False, fill='#f3ead8', op=0.6, w=1.2)
        st.shape('area|m1', shade(AREA_C['m1']), tint(AREA_C['m1'], 0.35), 1.1, op=0.75); st.shape('area|s1', shade(AREA_C['s1']), tint(AREA_C['s1'], 0.35), 1.1, op=0.75)
        f.bi(560, 135, 'Right side', '右侧面', 17, INK, 'middle', '700'); TEXTS.setdefault('15', []).append(('Right side', '右侧面'))
        P = {k: L(*v) for k, v in {**SCALP, **SIDE}.items()}
        f.path(curve([P['MS6'], lerp(P['MS6'], P['GB6'], 0.5), P['GB6']]), '#a3271a', 3, dash='9 5', rough=False)
        f.path(curve([P['GV20'], lerp(P['GV20'], P['GB7'], 0.5), P['GB7']]), '#365e91', 3, dash='9 5', rough=False)
        f.path(curve([P['ST8'], (lerp(P['ST8'], P['GB7'], 0.5)[0] + 26, lerp(P['ST8'], P['GB7'], 0.5)[1] + 6), P['GB7']]), '#8a8170', 1.4, dash='3 4', rough=False)
        for code, dx, dy, anchor in [('GV24', -12, -10, 'end'), ('GV21', 6, -14, 'start'), ('GV20', -6, -14, 'end'), ('GV17', -14, 4, 'end'), ('ST8', 14, 4, 'start'), ('GB6', 14, 6, 'start'), ('GB7', -4, 26, 'middle')]:
            point(f, P[code][0], P[code][1], code, 7, dx, dy, anchor)
        f.circle(P['MS6'][0], P['MS6'][1], 4, '#a3271a', '#fff', 1.5)
        label(f, 40, 250, 'Precentral gyrus', '中央前回', to=L(-0.006, 1.672), col=shade(AREA_C['m1']))
        label(f, 40, 330, 'Postcentral gyrus', '中央后回', to=L(-0.029, 1.668), col=shade(AREA_C['s1']))
        label(f, 40, 880, 'External occipital protuberance', '枕外隆凸', to=(P['GV17'][0] + 3, P['GV17'][1] + 10))
        label(f, 880, 560, 'Glabella', '眉间', to=P['glabella'])
        label(f, 900, 215, 'Anterior hairline (3 cun above the glabella)', '前发际（眉间上 3 寸）', to=P['hairline'])
        # top view
        sv = Stage(f, 'sup', 0.0, -0.008, 1560, 500, 3600)
        V = sv.L
        for b in ('Nasal bone', 'Temporal bone', 'Occipital bone', 'Parietal bone', 'Frontal bone'):
            for side in ('r', 'l'): sv.shape(b, BONE_E, BONE, 1.4, op=0.95, side=side)
        for side in ('r', 'l'):
            for n, rings in OUTLINES['sup'].items():
                if n.endswith('.' + side) and is_cortex(n): f.path(sv.d(rings), '#8d8472', 0.8, '#f3ead8', rough=False, op=0.55)
            for n, col in (('Precentral gyrus', AREA_C['m1']), ('Postcentral gyrus', AREA_C['s1'])):
                rings = OUTLINES['sup'].get(f'{n}.{side}')
                if rings: f.path(sv.d(rings), shade(col), 1.1, tint(col, 0.35), rough=False, op=0.75)
        f.bi(1220, 135, 'Top of the head (front is up)', '顶面（前方在上）', 17, INK, 'start', '700'); TEXTS.setdefault('15', []).append(('Top of the head (front is up)', '顶面（前方在上）'))
        T = {k: V(0.0, SCALP[k][0]) for k in ('GV24', 'GV21', 'MS6', 'GV20')}
        for sx in (-1, 1):
            st8, gb6, gb7 = V(sx * 0.052, 0.043), V(sx * 0.066, 0.017), V(sx * 0.069, 0.0)
            f.path(curve([T['MS6'], lerp(T['MS6'], gb6, 0.5), gb6]), '#a3271a', 3, dash='9 5', rough=False)
            f.path(curve([T['GV20'], lerp(T['GV20'], gb7, 0.5), gb7]), '#365e91', 3, dash='9 5', rough=False)
            for code, p, dx, anchor in (('ST8', st8, -sx * 12, 'end' if sx > 0 else 'start'), ('GB6', gb6, -sx * 12, 'end' if sx > 0 else 'start'), ('GB7', gb7, -sx * 12, 'end' if sx > 0 else 'start')):
                point(f, p[0], p[1], code, 6, dx, 5, anchor)
        for code, dx, anchor in (('GV24', 12, 'start'), ('GV21', 12, 'start'), ('GV20', 12, 'start')):
            point(f, T[code][0], T[code][1], code, 7, dx, -8, anchor)
        f.circle(T['MS6'][0], T['MS6'][1], 4, '#a3271a', '#fff', 1.5)
        compass(f, 1900, 200, [(0, -1, 'Anterior', '前'), (1, 0, 'Left', '左'), (-1, 0, 'Right', '右')])
        # legend
        y0 = 1010
        for i, (col, en, zh) in enumerate([('#a3271a', 'MS6: from 1 cun in front of GV20 to GB6', 'MS6（顶颞前斜线）：百会前 1 寸至悬厘'), ('#365e91', 'MS7: from GV20 to GB7', 'MS7（顶颞后斜线）：百会至曲鬓')]):
            f.raw(f'<path d="M40,{y0 + i * 48} L100,{y0 + i * 48}" stroke="{col}" stroke-width="3" stroke-dasharray="9 5"/>'); f.bi(115, y0 + 5 + i * 48, en, zh, 14, shade(col, 0.85), 'start', '600')
            TEXTS.setdefault('15', []).append((en, zh))
        rows = [('GV24', 'Shenting', '神庭'), ('GV21', 'Qianding', '前顶'), ('GV20', 'Baihui', '百会'), ('GV17', 'Naohu', '脑户'), ('ST8', 'Touwei', '头维'), ('GB6', 'Xuanli', '悬厘'), ('GB7', 'Qubin', '曲鬓')]
        for i, (code, en, zh) in enumerate(rows):
            x = 700 + (i % 4) * 300; y = y0 + (i // 4) * 48
            f.circle(x, y - 4, 6, '#c0392b', '#fff', 1.6); f.text(x + 14, y, code, 14, '#a3271a', 'start', '700'); f.bi(x + 66, y, en, zh, 14, INK, 'start', '600')
            TEXTS.setdefault('15', []).append((en, zh))
        note(f, 40, 1135, ['Points are placed on the skull of the model by proportional measurement and by eye, so they are approximate; real hairlines and head shapes differ.',
                           'Learning reference only: the figure shows surface position and does not indicate needle depth, direction or path.'],
             ['穴位按骨度分寸和目测标在模型颅骨上，位置为近似；真实发际和头型因人而异。', '仅供学习参考：本图只表示体表位置，不表示进针深度、方向或路径。'])
        f.save('头皮穴位与皮质')
