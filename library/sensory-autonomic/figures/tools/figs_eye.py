"""Figures 01-02: the eyeball in horizontal section; the muscles of the right orbit with origins and insertions."""
from sensfig import *  # noqa: F401,F403


def register(fig):

    @fig('01')
    def eyeball():
        f = Fig('01', 1600, 1080, 'Right eyeball in horizontal section, seen from above', '右眼球水平切面，上面观')
        cx, cy, R = 800, 580, 260
        f.raw(f'<circle cx="{cx}" cy="{cy}" r="{R - 8}" fill="#f4f8fa"/>')
        # cornea and anterior chamber
        cornea = [(587, 431), (548, 478), (528, 580), (548, 682), (587, 729)]
        f.raw(f'<path d="{curve(cornea)} L598,630 L598,530 Z" fill="{FLUID}"/>')
        f.path(curve(cornea), '#5f8fa8', 9, rough=False, op=0.55); f.path(curve(cornea), '#3d6b82', 1.6)
        # sclera, choroid, retina rings
        f.path(line(ring(cx, cy, R, 215, 505, 80)), '#d9d2c0', 18, rough=False); f.path(line(ring(cx, cy, R + 9, 215, 505, 80)), BONE_E, 1.6)
        f.path(line(ring(cx, cy, R - 15, 226, 494, 80)), '#b9584f', 8, rough=False)
        f.path(line(ring(cx, cy, R - 24, 228, 492, 80)), '#e0b54a', 7, rough=False)
        # optic nerve leaving on the nasal side (below in this view)
        disc = pol(cx, cy, R - 22, 20)
        f.raw(f'<path d="{line([pol(cx, cy, R - 26, 15), pol(cx, cy, R + 12, 14), (1235, 705), (1255, 760), pol(cx, cy, R + 12, 27), pol(cx, cy, R - 26, 25)])}Z" fill="{tint(NERVE, 0.25)}" stroke="{shade(NERVE)}" stroke-width="1.6"/>')
        f.raw(f'<circle cx="{disc[0]:.1f}" cy="{disc[1]:.1f}" r="13" fill="#f6e3a8" stroke="{shade(NERVE)}" stroke-width="1.4"/>')
        fov = pol(cx, cy, R - 24, 0)
        f.raw(f'<path d="M{fov[0] + 2:.1f},{fov[1] - 26:.1f} q-14,26 0,52" fill="none" stroke="#a8791a" stroke-width="7" stroke-linecap="round"/>')
        # ciliary body, zonular fibres, lens, iris
        for sg in (-1, 1):
            y0 = cy + sg * 150
            shape(f, [(612, cy + sg * 172), (640, cy + sg * 160), (662, cy + sg * 128), (640, cy + sg * 120), (618, cy + sg * 140)], shade('#b9584f'), '#d9968f', 1.4)
            for k in range(4): f.raw(f'<path d="M{640 + k * 5},{cy + sg * 124} L{632 + k * 6},{cy + sg * 98}" stroke="#7d8a99" stroke-width="1.1"/>')
            f.raw(f'<path d="M612,{cy + sg * 166} L598,{cy + sg * 50}" stroke="#6b4a2f" stroke-width="11" stroke-linecap="round"/>')
        f.raw(f'<ellipse cx="646" cy="{cy}" rx="40" ry="100" fill="#fbf3d0" stroke="#a8963f" stroke-width="1.8"/>')
        # direction markers
        f.bi(800, 150, 'Temporal (lateral) side', '颞侧（外侧）', 15, ZH, 'middle', '600')
        f.bi(800, 990, 'Nasal (medial) side', '鼻侧（内侧）', 15, ZH, 'middle', '600')
        arrow(f, [(500, 580), (400, 580)], GREY, 2.5); f.bi(392, 560, 'Light enters', '光线进入', 13, ZH, 'end', '600')
        column(f, 40, 250, 92, [
            ('Anterior chamber (aqueous humour)', '前房（房水）', (565, 545)),
            ('Cornea', '角膜', (531, 562)),
            ('Pupil', '瞳孔', (598, 585)),
            ('Iris', '虹膜', (603, 665)),
            ('Posterior chamber', '后房', (618, 700)),
            ('Ciliary body and zonular fibres', '睫状体和睫状小带', (636, 722)),
        ], 'start', 15)
        label(f, 610, 215, 'Lens', '晶状体', INK, 'start', 15, to=(650, 500))
        column(f, 1180, 250, 92, [
            ('Sclera', '巩膜', pol(cx, cy, R, -52)),
            ('Choroid', '脉络膜', pol(cx, cy, R - 15, -38)),
            ('Retina', '视网膜', pol(cx, cy, R - 24, -24)),
            ('Fovea centralis, in the macula', '黄斑中央凹', (fov[0] - 4, fov[1])),
        ], 'start', 15)
        label(f, 1290, 660, 'Optic disc (blind spot)', '视神经盘（生理盲点）', INK, 'start', 15, to=(disc[0] + 8, disc[1] + 4))
        label(f, 1290, 770, 'Optic nerve (CN II)', '视神经（CN II）', shade(NERVE), 'start', 15, to=(1225, 722))
        label(f, 800, 590, 'Vitreous body', '玻璃体', '#5d7785', 'middle', 16)
        # layer key
        for k, (col, en, zh) in enumerate([('#d9d2c0', 'Fibrous layer: sclera and cornea', '纤维膜：巩膜和角膜'), ('#b9584f', 'Vascular layer: choroid, ciliary body and iris', '血管膜：脉络膜、睫状体和虹膜'), ('#e0b54a', 'Inner layer: retina', '内膜：视网膜')]):
            x = 60 + k * 500
            f.raw(f'<rect x="{x}" y="905" width="34" height="14" rx="3" fill="{col}" stroke="#6b6458" stroke-width="1"/>'); f.bi(x + 46, 916, en, zh, 13, INK, 'start', '600')
        f.save('眼球水平切面')

    @fig('02')
    def orbit():
        f = Fig('02', 1900, 1590, 'Muscles of the right orbit: origins and insertions', '右眼眶的肌肉：起点与止点')
        C = COLOR
        # ---- panel A: from above
        f.bi(470, 150, 'From above (roof of the orbit removed)', '上面观（去掉眶顶）', 17, INK, 'middle', '700')
        shape(f, [(250, 250), (850, 330), (840, 470), (420, 900), (250, 900)], '#b7ab95', '#f6efe2', 1.6, smooth=False)
        f.path(line([(292, 880), (292, 285)]), BONE_E, 3); f.path(line([(372, 880), (760, 492)]), BONE_E, 3)
        G, r = (520, 410), 150
        A = (330, 835)
        back = (459, 547)
        cord(f, [back, (410, 660), (350, 760), A], NERVE, 16)
        f.raw(f'<circle cx="{G[0]}" cy="{G[1]}" r="{r}" fill="#fbfaf6" stroke="{BONE_E}" stroke-width="1.8"/>')
        f.raw(f'<path d="M372,318 L640,490" stroke="{C["inferior-oblique"]}" stroke-width="12" stroke-dasharray="10 8" stroke-linecap="round" opacity=".45"/>')
        f.path(curve([pol(*G, r, 245), (500, 238), (560, 240), pol(*G, r, 295)]), '#3d6b82', 2, FLUID)
        band(f, [(316, 800), (318, 620), (345, 450), (392, 322)], C['medial-rectus'], 24)
        band(f, [(350, 805), (520, 650), (650, 520), (680, 410), (648, 322)], C['lateral-rectus'], 24)
        band(f, [(306, 800), (300, 600), (300, 420), (306, 318)], C['superior-oblique'], 13)
        T = (308, 300)
        f.raw(f'<path d="{curve([T, (400, 330), (500, 400), (552, 462)])}" fill="none" stroke="{shade(C["superior-oblique"])}" stroke-width="6" stroke-linecap="round"/>')
        f.raw(f'<circle cx="{T[0]}" cy="{T[1]}" r="12" fill="#fff" stroke="{BONE_E}" stroke-width="2.5"/>')
        band(f, [(336, 800), (400, 660), (462, 530), (505, 340)], C['superior-rectus'], 40, 0.6)
        f.raw(f'<path d="{curve([(322, 792), (392, 640), (455, 500), (500, 330), (512, 246)])}" fill="none" stroke="{C["levator-palpebrae-superioris"]}" stroke-width="56" stroke-linecap="butt" opacity=".16"/>')
        for off in (-28, 28): f.raw(f'<path d="{curve([(322 + off * 0.9, 792 + off * 0.4), (392 + off * 0.9, 640 + off * 0.4), (455 + off * 0.95, 500 + off * 0.3), (500 + off, 330), (512 + off, 246)])}" fill="none" stroke="{C["levator-palpebrae-superioris"]}" stroke-width="2" stroke-dasharray="8 5"/>')
        f.raw(f'<ellipse cx="{A[0]}" cy="{A[1] - 14}" rx="40" ry="24" fill="none" stroke="{ORIGIN_C}" stroke-width="3" stroke-dasharray="6 4"/>')
        f.raw(f'<path d="M378,852 L420,838" stroke="{BONE_E}" stroke-width="7" stroke-linecap="round"/><path d="M470,800 L560,712" stroke="{BONE_E}" stroke-width="5" stroke-dasharray="9 6" stroke-linecap="round"/>')
        for mid, o, i in [('medial-rectus', (316, 790), (392, 322)), ('lateral-rectus', (356, 800), (648, 322)), ('superior-rectus', (338, 775), (505, 345)), ('superior-oblique', (303, 760), (552, 462))]:
            oi_mark(f, o, i, dash=False); tag(f, *{'medial-rectus': (322, 560), 'lateral-rectus': (590, 590), 'superior-rectus': (440, 590), 'superior-oblique': (285, 480)}[mid], LETTER[mid], C[mid])
        tag(f, 520, 262, 'LP', C['levator-palpebrae-superioris']); tag(f, 610, 470, 'IO', C['inferior-oblique'])
        column(f, 40, 250, 0, [('Trochlea', '滑车', (T[0] - 10, T[1] - 6))], 'start', 14)
        column(f, 610, 215, 0, [('Cornea', '角膜', (540, 240))], 'start', 14)
        column(f, 800, 500, 78, [
            ('Inferior oblique (below)', '下斜肌（在下方）', (628, 482), C['inferior-oblique']),
            ('Optic nerve (CN II)', '视神经（CN II）', (420, 650), shade(NERVE)),
            ('Inferior orbital fissure', '眶下裂', (520, 752)),
            ('Superior orbital fissure', '眶上裂', (402, 845)),
        ], 'start', 14)
        label(f, 40, 880, 'Common tendinous ring around the optic canal', '围绕视神经管的总腱环', ORIGIN_C, 'start', 14, to=(296, 828))
        f.bi(110, 420, 'Medial (nose)', '内侧（鼻）', 13, ZH, 'middle', '600'); f.bi(800, 250, 'Lateral', '外侧', 13, ZH, 'middle', '600'); f.bi(690, 180, 'Anterior', '前', 13, ZH, 'middle', '600')
        # ---- panel B: from the lateral side
        f.bi(1400, 150, 'From the lateral side (lateral wall removed, lateral rectus cut)', '外侧面观（去掉外侧壁，切断外直肌）', 17, INK, 'middle', '700')
        shape(f, [(1010, 420), (1300, 300), (1660, 215), (1700, 250), (1700, 640), (1300, 600), (1010, 540)], '#b7ab95', '#f6efe2', 1.6, smooth=False)
        G2 = (1560, 430); A2 = (1070, 478)
        cord(f, [(1412, 440), (1300, 470), (1180, 470), A2], NERVE, 16)
        band(f, [(1090, 500), (1300, 572), (1480, 590), (1590, 582), (1640, 560)], C['inferior-rectus'], 26)
        f.raw(f'<circle cx="{G2[0]}" cy="{G2[1]}" r="{r}" fill="#fbfaf6" stroke="{BONE_E}" stroke-width="1.8"/>')
        f.path(curve([pol(*G2, r, -25), (1728, 400), (1728, 460), pol(*G2, r, 25)]), '#3d6b82', 2, FLUID)
        band(f, [(1480, 590), (1590, 582), (1640, 560)], C['inferior-rectus'], 26)
        band(f, [(1090, 462), (1300, 352), (1480, 284), (1580, 278), (1636, 298)], C['superior-rectus'], 26)
        band(f, [(1085, 446), (1300, 318), (1500, 240), (1640, 232), (1722, 300)], C['levator-palpebrae-superioris'], 18)
        f.raw(f'<path d="{curve([(1610, 238), (1560, 300), (1505, 345)])}" fill="none" stroke="{shade(C["superior-oblique"])}" stroke-width="6" stroke-dasharray="9 6" stroke-linecap="round"/>')
        band(f, [(1672, 606), (1600, 566), (1520, 492)], C['inferior-oblique'], 18)
        band(f, [(1095, 478), (1215, 462)], C['lateral-rectus'], 24); band(f, [(1535, 430), (1632, 420)], C['lateral-rectus'], 24)
        for x in (1222, 1528): f.raw(f'<path d="M{x},{446 if x < 1400 else 414} l0,32" stroke="#fff" stroke-width="3"/>')
        f.raw(f'<path d="{curve([(1700, 250), (1740, 300), (1748, 360)])}" fill="none" stroke="{SKIN}" stroke-width="9" stroke-linecap="round"/><path d="{curve([(1700, 640), (1736, 560), (1744, 500)])}" fill="none" stroke="{SKIN}" stroke-width="9" stroke-linecap="round"/>')
        for mid, o, i in [('superior-rectus', (1096, 462), (1636, 298)), ('inferior-rectus', (1096, 500), (1640, 560)), ('lateral-rectus', (1100, 480), (1632, 420)),
                          ('levator-palpebrae-superioris', (1088, 440), (1722, 300)), ('inferior-oblique', (1672, 606), (1520, 492))]:
            oi_mark(f, o, i, dash=False)
        for mid, p in [('superior-rectus', (1390, 318)), ('inferior-rectus', (1390, 585)), ('lateral-rectus', (1160, 470)), ('levator-palpebrae-superioris', (1400, 278)), ('inferior-oblique', (1600, 566)), ('superior-oblique', (1560, 300))]:
            tag(f, *p, LETTER[mid], C[mid])
        tag(f, 1582, 425, 'LR', C['lateral-rectus'])
        column(f, 1010, 660, 78, [
            ('Optic nerve (CN II)', '视神经（CN II）', (1290, 470), shade(NERVE)),
            ('SO tendon coming from the trochlea on the medial side', '上斜肌腱，来自内侧的滑车', (1548, 312), C['superior-oblique']),
        ], 'start', 14)
        label(f, 1500, 800, 'Floor of the orbit (maxilla)', '眶底（上颌骨）', INK, 'start', 14, to=(1660, 636))
        f.bi(1790, 440, 'Anterior', '前', 13, ZH, 'middle', '600'); f.bi(1200, 250, 'Roof of the orbit', '眶顶', 13, ZH, 'middle', '600')
        # ---- legend
        y0 = 1010
        legend_oi(f, 40, y0, [
            ('levator-palpebrae-superioris', 'lesser wing of the sphenoid bone, above the optic canal', '蝶骨小翼，视神经管上方', 'superior tarsal plate of the upper eyelid', '上睑的上睑板'),
            ('superior-rectus', 'common tendinous ring, superior part', '总腱环上部', 'sclera, anterior superior surface', '巩膜前上面'),
            ('inferior-rectus', 'common tendinous ring, inferior part', '总腱环下部', 'sclera, anterior inferior surface', '巩膜前下面'),
            ('medial-rectus', 'common tendinous ring, medial part', '总腱环内侧部', 'sclera, anteromedial surface', '巩膜前内侧面'),
        ])
        legend_oi(f, 980, y0, [
            ('lateral-rectus', 'common tendinous ring, lateral part', '总腱环外侧部', 'sclera, anterolateral surface', '巩膜前外侧面'),
            ('superior-oblique', 'body of the sphenoid bone', '蝶骨体', 'through the trochlea to the sclera, posterior superior lateral surface', '经滑车止于巩膜后上外侧面'),
            ('inferior-oblique', 'floor of the orbit on the maxilla', '眶底的上颌骨', 'sclera, posterior inferior lateral surface', '巩膜后下外侧面'),
        ])
        key_oi(f, 1010, y0 + 3 * 118 + 30)
        f.save('眼眶肌肉起点与止点')
