"""Figures 04-07: sternocleidomastoid and scalenes, prevertebral muscles, splenius and semispinalis, suboccipital muscles.
O/I label texts are the short figure labels; content.json diagram labels repeat them (figure-labels.json)."""
from cervfig import *  # noqa: F401,F403

ALLV = ['Vertebra T6', 'Vertebra T5', 'Vertebra T4', 'Vertebra T3'] + CERV


def register(fig):

    @fig('04')
    def scm_scalenes():
        f = Fig('04', 1900, 1420, 'Sternocleidomastoid and the scalene muscles', '胸锁乳突肌与斜角肌')
        title(f, 470, 150, 'Sternocleidomastoid, right lateral view', '胸锁乳突肌，右侧面观')
        clip_begin(f, 40, 190, 860, 700)
        st = Stage(f, 'lat', 0.0, -1.485, 470, 540, 2950); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
        spine_lat(st)
        st.muscle('sternocleidomastoid', op=0.82)
        top, bot = edge(st, 'Sternocleidomastoid muscle', 'top', 0.05, 4), edge(st, 'Sternocleidomastoid muscle', 'bottom', 0.07, 5)
        fibres(f, bot, top, COLOR['sternocleidomastoid'], 6, 0.5, 1.1)
        f.end()
        oi(f, bot, top, LETTER['sternocleidomastoid'], LETTER['sternocleidomastoid'], line=False)
        label(f, 60, 250, 'Mastoid process and superior nuchal line', '乳突和上项线', INK, 'start', 14, to=centroid(top))
        label(f, 60, 925, 'Clavicular head', '锁骨头', COLOR['sternocleidomastoid'], 'start', 14, to=bot[1])
        label(f, 300, 925, 'Sternal head', '胸骨头', COLOR['sternocleidomastoid'], 'start', 14, to=bot[-1])
        label(f, 540, 925, 'Manubrium of the sternum', '胸骨柄', INK, 'start', 14, to=L(0.060, 1.380))
        label(f, 640, 560, 'Anterior triangle in front', '前方是颈前三角', ZH, 'start', 14)
        label(f, 60, 480, 'Posterior triangle behind', '后方是颈后三角', ZH, 'start', 14)
        # ---- scalenes, anterior view
        title(f, 1400, 150, 'Scalene muscles, anterior view', '斜角肌，前面观')
        clip_begin(f, 960, 190, 900, 700)
        st = Stage(f, 'ant', 0.0, -1.462, 1400, 530, 4900); L = st.L
        spine_front(st, skull=False, low=['Vertebra T2', 'Vertebra T1', 'Vertebra C7', 'Vertebra C6', 'Vertebra C5', 'Vertebra C4', 'Vertebra C3', 'Axis (C2)', 'Atlas (C1)'])
        for m in ('scalenus-posterior', 'scalenus-medius', 'scalenus-anterior'): st.muscle(m, op=0.85, side='r')
        f.end()
        O = {'scalenus-anterior': [L(0.026, y) for y in (1.503, 1.490, 1.477, 1.465)],
             'scalenus-medius': [L(0.033, y) for y in (1.522, 1.503, 1.484, 1.466, 1.452)],
             'scalenus-posterior': [L(0.040, y) for y in (1.478, 1.465, 1.452)]}
        for m, nm in [('scalenus-anterior', 'Scalenus anterior muscle'), ('scalenus-medius', 'Scalenus medius muscle'), ('scalenus-posterior', 'Scalenus posterior muscle')]:
            ins = edge(st, nm, 'bottom', 0.08, 3, side='l')
            f.raw(f'<path d="M{centroid(O[m])[0]:.1f},{centroid(O[m])[1]:.1f} L{centroid(ins)[0]:.1f},{centroid(ins)[1]:.1f}" stroke="{COLOR[m]}" stroke-width="2.2" stroke-dasharray="7 5" fill="none"/>')
            oi(f, O[m], ins, LETTER[m], LETTER[m], line=False)
        for m, nm, y in [('scalenus-anterior', 'Scalenus anterior muscle', 250), ('scalenus-medius', 'Scalenus medius muscle', 330), ('scalenus-posterior', 'Scalenus posterior muscle', 410)]:
            label(f, 975, y, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 'start', 14, to=mid(st, nm, 'r'))
        label(f, 975, 925, 'First rib', '第 1 肋', INK, 'start', 14, to=L(-0.050, 1.405))
        label(f, 1180, 925, 'Second rib', '第 2 肋', INK, 'start', 14, to=L(-0.075, 1.385))
        label(f, 1650, 250, 'Right side: muscles', '图左侧（身体右侧）：肌肉', ZH, 'start', 14)
        label(f, 1650, 320, 'Left side: attachments', '图右侧（身体左侧）：只画附着区', ZH, 'start', 14)
        label(f, 1500, 925, 'Transverse processes of C2–C7', 'C2–C7 横突', INK, 'start', 14, to=L(0.030, 1.494))
        key_oi(f, 60, 1010)
        legend_oi(f, 40, 1075, [('sternocleidomastoid', 'manubrium of the sternum (sternal head) and medial third of the clavicle (clavicular head)', '胸骨柄（胸骨头）和锁骨内侧三分之一（锁骨头）',
                                 'mastoid process and lateral part of the superior nuchal line', '乳突和上项线外侧部')])
        legend_oi(f, 960, 1020, [('scalenus-anterior', 'anterior tubercles of the transverse processes of C3–C6', 'C3–C6 横突前结节', 'scalene tubercle of the first rib', '第 1 肋斜角肌结节'),
                                 ('scalenus-medius', 'posterior tubercles of the transverse processes of C2–C7', 'C2–C7 横突后结节', 'first rib behind the groove for the subclavian artery', '第 1 肋，锁骨下动脉沟后方'),
                                 ('scalenus-posterior', 'posterior tubercles of the transverse processes of C5–C7', 'C5–C7 横突后结节', 'outer surface of the second rib', '第 2 肋外面')])
        f.save('胸锁乳突肌与斜角肌')

    @fig('05')
    def prevertebral():
        f = Fig('05', 1900, 1340, 'Longus colli and longus capitis (anterior view)', '颈长肌与头长肌（前面观）')
        clip_begin(f, 480, 110, 940, 880)
        st = Stage(f, 'ant', 0.0, -1.478, 950, 540, 4300); L = st.L
        st.shape('Occipital bone', BONE_E, BONE, 1.4, outer=True)
        spine_front(st, skull=False, low=['Vertebra T4', 'Vertebra T3'] + CERV)
        st.muscle('rectus-capitis-lateralis', op=0.7, side='r'); st.muscle('rectus-capitis-anterior', op=0.7, side='r')
        st.muscle('longus-colli', op=0.85, side='r'); st.muscle('longus-capitis', op=0.85, side='l')
        f.end()
        lc_o = [L(-0.006, 1.395), L(-0.008, 1.42), L(-0.010, 1.445), L(-0.012, 1.47)]
        lc_i = [L(-0.003, 1.543), L(-0.006, 1.525), L(-0.007, 1.505)]
        oi(f, lc_o, lc_i, LETTER['longus-colli'], LETTER['longus-colli'], line=False)
        cap_o = [L(0.026, y) for y in (1.503, 1.490, 1.477, 1.465)]
        cap_i = edge(st, 'Longus capitis muscle', 'top', 0.06, 3, side='l')
        oi(f, cap_o, cap_i, LETTER['longus-capitis'], LETTER['longus-capitis'])
        column(f, 470, 240, 90, [
            ('Rectus capitis lateralis', '头外侧直肌', mid(st, 'Rectus lateralis capitis muscle', 'r')),
            ('Rectus capitis anterior', '头前直肌', mid(st, 'Rectus anterior capitis muscle', 'r')),
            ('Longus colli: superior oblique part', '颈长肌：上斜部', L(-0.014, 1.522)),
            ('Longus colli: vertical part', '颈长肌：垂直部', L(-0.007, 1.47)),
            ('Longus colli: inferior oblique part', '颈长肌：下斜部', L(-0.016, 1.435)),
            ('Body of T3', 'T3 椎体', L(-0.004, 1.395)),
        ], 'end', 14)
        column(f, 1430, 240, 90, [
            ('Basilar part of the occipital bone', '枕骨基底部', centroid(cap_i)),
            ('Anterior tubercle of the atlas', '寰椎前结节', L(0.0, 1.545)),
            ('Longus capitis', '头长肌', mid(st, 'Longus capitis muscle', 'l')),
            ('Transverse processes of C3–C6', 'C3–C6 横突', L(0.028, 1.484)),
            ('First rib', '第 1 肋', L(0.050, 1.405)),
        ], 'start', 14)
        note(f, 60, 800, ['Both muscles are paired. Longus colli is drawn on', 'the right side of the body, longus capitis on the left.'], ['两块肌都成对。图中颈长肌画在身体右侧，', '头长肌画在身体左侧。'], size=13)
        key_oi(f, 60, 1035)
        legend_oi(f, 40, 1100, [('longus-colli', 'bodies of C5–T3 and transverse processes of C3–C5', 'C5–T3 椎体和 C3–C5 横突',
                                 'anterior tubercle of the atlas, bodies of C2–C4 and transverse processes of C5–C6', '寰椎前结节、C2–C4 椎体和 C5–C6 横突')])
        legend_oi(f, 1000, 1100, [('longus-capitis', 'anterior tubercles of the transverse processes of C3–C6', 'C3–C6 横突前结节', 'basilar part of the occipital bone', '枕骨基底部')])
        f.save('颈长肌与头长肌')

    @fig('06')
    def posterior():
        f = Fig('06', 1900, 1500, 'Splenius and semispinalis muscles (posterior view)', '夹肌与半棘肌（后面观）')
        clip_begin(f, 470, 110, 960, 920)
        st = Stage(f, 'post', 0.0, -1.445, 950, 570, 2850); L = st.L
        spine_front(st, low=ALLV)
        for n in ('Scapula.r', 'Scapula.l'): st.shape(n, BONE_E, BONE, 1.2, op=0.5, outer=True)
        st.muscle('splenius-cervicis', op=0.85, side='l'); st.muscle('splenius-capitis', op=0.85, side='l')
        # semispinalis capitis: the model mesh ends at C7, so the lower part is drawn by hand down to T6
        sc = COLOR['semispinalis-capitis']
        st.muscle('semispinalis-cervicis', op=0.8, side='r')
        f.path(smooth_band([L(-0.034, 1.315), L(-0.043, 1.315)], [L(-0.012, 1.458), L(-0.036, 1.458)], 6), sc, 1.6, tint(sc), dash='7 5', op=0.6)
        st.muscle('semispinalis-capitis', op=0.85, side='r')
        f.end()
        oi(f, [L(0.001, y) for y in (1.47, 1.44, 1.41, 1.385)], edge(st, 'Splenius capitis muscle', 'top', 0.05, 3, side='l'), LETTER['splenius-capitis'], LETTER['splenius-capitis'], line=False)
        oi(f, [L(0.004, y) for y in (1.36, 1.335, 1.31, 1.29)], [L(0.040, 1.543), L(0.029, 1.522), L(0.028, 1.506)], LETTER['splenius-cervicis'], LETTER['splenius-cervicis'], line=False)
        oi(f, [L(-0.024, 1.487), L(-0.030, 1.455), L(-0.037, 1.41), L(-0.038, 1.36), L(-0.038, 1.318)], edge(st, 'Spinalis capitis muscle', 'top', 0.04, 3, side='r'), LETTER['semispinalis-capitis'], LETTER['semispinalis-capitis'], line=False)
        oi(f, [L(-0.030, 1.425), L(-0.032, 1.40), L(-0.033, 1.375)], [L(-0.004, y) for y in (1.515, 1.50, 1.485, 1.47)], LETTER['semispinalis-cervicis'], LETTER['semispinalis-cervicis'], line=False)
        column(f, 460, 240, 96, [
            ('Mastoid process', '乳突', tip(st, 'Temporal bone', 'bottom', side='l')),
            ('Splenius capitis', '头夹肌', L(0.030, 1.50)),
            ('Transverse processes of C1–C3', 'C1–C3 横突', L(0.036, 1.535)),
            ('Splenius cervicis', '颈夹肌', L(0.022, 1.40)),
            ('Spinous process of C7', '第 7 颈椎棘突', L(0.0, 1.447)),
            ('Spinous processes of T3–T6', 'T3–T6 棘突', L(0.0, 1.33)),
        ], 'end', 14)
        column(f, 1440, 240, 96, [
            ('Superior nuchal line', '上项线', L(-0.035, 1.585)),
            ('Semispinalis capitis', '头半棘肌', L(-0.020, 1.53)),
            ('Spinous processes of C2–C5', 'C2–C5 棘突', L(-0.004, 1.50)),
            ('Semispinalis cervicis', '颈半棘肌', L(-0.020, 1.44)),
            ('Lower part of semispinalis capitis (drawn by hand)', '头半棘肌下部（手绘补全）', L(-0.036, 1.39)),
            ('Transverse processes of T1–T6', 'T1–T6 横突', L(-0.039, 1.345)),
        ], 'start', 14)
        note(f, 60, 860, ['Left of the midline: the splenius layer.', 'Right of the midline: the deeper semispinalis layer.'], ['中线左侧：夹肌层。', '中线右侧：更深的半棘肌层。'], size=13)
        key_oi(f, 60, 1065)
        legend_oi(f, 40, 1130, [('splenius-capitis', 'lower half of the nuchal ligament and spinous processes of C7–T3', '项韧带下半和 C7–T3 棘突', 'mastoid process and occipital bone below the superior nuchal line', '乳突和上项线下方的枕骨'),
                                ('splenius-cervicis', 'spinous processes of T3–T6', 'T3–T6 棘突', 'transverse processes of C1–C3', 'C1–C3 横突')])
        legend_oi(f, 980, 1130, [('semispinalis-capitis', 'articular processes of C4–C7 and transverse processes of T1–T6', 'C4–C7 关节突和 T1–T6 横突', 'occipital bone between the superior and inferior nuchal lines', '枕骨上、下项线之间'),
                                 ('semispinalis-cervicis', 'transverse processes of T1–T6', 'T1–T6 横突', 'spinous processes of C2–C5', 'C2–C5 棘突')])
        f.save('夹肌与半棘肌')

    @fig('07')
    def suboccipital():
        f = Fig('07', 1900, 1440, 'Suboccipital muscles and the suboccipital triangle (posterior view)', '枕下肌与枕下三角（后面观）')
        clip_begin(f, 330, 110, 1240, 800)
        st = Stage(f, 'post', 0.0, -1.540, 950, 520, 9600); L = st.L
        for n in ('Temporal bone.r', 'Temporal bone.l', 'Occipital bone', 'Vertebra C3', 'Axis (C2)', 'Atlas (C1)'): st.shape(n, BONE_E, BONE, 1.5, outer=True)
        # nuchal lines (schematic)
        for yy, sp in ((1.588, 0.058), (1.570, 0.050)):
            a, b, c = L(-sp, yy - 0.006), L(0, yy), L(sp, yy - 0.006)
            f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{b[0]:.1f},{b[1] - 14:.1f} {c[0]:.1f},{c[1]:.1f}" fill="none" stroke="#8c8370" stroke-width="2" stroke-dasharray="2 5"/>')
        M4 = ['obliquus-capitis-inferior', 'obliquus-capitis-superior', 'rectus-capitis-posterior-minor', 'rectus-capitis-posterior-major']
        for m in M4: st.muscle(m, op=0.88, side='r')
        for m in M4: st.muscle(m, op=0.75, side='l', fill=False, dash='6 4', w=1.3)
        # suboccipital triangle on the left of the figure, with its contents
        tri = [L(0.012, 1.520), L(0.040, 1.546), L(0.031, 1.558)]
        f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % p for p in tri) + f' Z" fill="#f6d56a" fill-opacity=".35" stroke="#a37b00" stroke-width="2.2" stroke-dasharray="8 5"/>')
        cord(f, [L(0.047, 1.5395), L(0.036, 1.5415), L(0.026, 1.5425), L(0.018, 1.5445), L(0.015, 1.548)], ARTERY, 6)
        nerve(f, [L(0.024, 1.5445), L(0.027, 1.548), L(0.031, 1.5515)], 3.2)
        nerve(f, [L(0.022, 1.5165), L(0.017, 1.519), L(0.0135, 1.525), L(0.013, 1.534), L(0.0155, 1.548), L(0.019, 1.565), L(0.021, 1.592)], 4)
        f.end()
        O4 = {'rectus-capitis-posterior-major': ([L(-0.003, 1.518)], [L(-0.022, 1.561), L(-0.034, 1.559)]),
              'rectus-capitis-posterior-minor': ([L(-0.002, 1.541)], [L(-0.006, 1.565), L(-0.020, 1.564)]),
              'obliquus-capitis-superior': ([L(-0.041, 1.545)], [L(-0.030, 1.563), L(-0.041, 1.560)]),
              'obliquus-capitis-inferior': ([L(-0.005, 1.513)], [L(-0.040, 1.540)])}
        for m, (o, i) in O4.items(): oi(f, o, i, LETTER[m], LETTER[m], line=False)
        column(f, 320, 220, 92, [
            ('Greater occipital nerve (C2)', '枕大神经（C2）', L(0.020, 1.572)),
            ('Suboccipital triangle', '枕下三角', L(0.030, 1.553)),
            ('Vertebral artery on the posterior arch', '寰椎后弓上的椎动脉', L(0.036, 1.5415)),
            ('Suboccipital nerve (C1)', '枕下神经（C1）', L(0.027, 1.548)),
            ('Transverse process of the atlas', '寰椎横突', L(0.042, 1.537)),
            ('Spinous process of the axis', '枢椎棘突', L(0.0, 1.512)),
            ('Third cervical vertebra', '第 3 颈椎', L(0.012, 1.500)),
        ], 'end', 14)
        column(f, 1580, 220, 92, [
            ('Superior nuchal line', '上项线', L(-0.050, 1.583)),
            ('Inferior nuchal line', '下项线', L(-0.044, 1.566)),
            (name_of('rectus-capitis-posterior-minor')['en'], name_of('rectus-capitis-posterior-minor')['zh'], L(-0.011, 1.553)),
            (name_of('rectus-capitis-posterior-major')['en'], name_of('rectus-capitis-posterior-major')['zh'], L(-0.020, 1.543)),
            (name_of('obliquus-capitis-superior')['en'], name_of('obliquus-capitis-superior')['zh'], L(-0.037, 1.553)),
            (name_of('obliquus-capitis-inferior')['en'], name_of('obliquus-capitis-inferior')['zh'], L(-0.024, 1.527)),
            ('Posterior tubercle of the atlas', '寰椎后结节', L(0.0, 1.5405)),
        ], 'start', 14)
        key_oi(f, 60, 965)
        legend_oi(f, 40, 1030, [('rectus-capitis-posterior-major', 'spinous process of the axis', '枢椎棘突', 'lateral part of the inferior nuchal line', '下项线外侧部'),
                                ('rectus-capitis-posterior-minor', 'posterior tubercle of the atlas', '寰椎后结节', 'medial part of the inferior nuchal line', '下项线内侧部')])
        legend_oi(f, 980, 1030, [('obliquus-capitis-superior', 'transverse process of the atlas', '寰椎横突', 'occipital bone between the nuchal lines', '枕骨上、下项线之间'),
                                 ('obliquus-capitis-inferior', 'spinous process of the axis', '枢椎棘突', 'transverse process of the atlas', '寰椎横突')])
        note(f, 60, 1290, ['Right of the midline: the four muscles. Left of the midline: muscle outlines only, to show the triangle (yellow), the vertebral artery (red) and the nerves (gold); the greater occipital nerve hooks under the obliquus capitis inferior.'],
             ['中线右侧：四块肌。中线左侧：只画肌肉轮廓，以显示枕下三角（黄色）、椎动脉（红色）和神经（金色）；枕大神经绕过头下斜肌下缘。'], size=14)
        f.save('枕下肌与枕下三角')
