"""Figures 03 and 15-17: tunnels and compartments at the wrist, lines of pull, the two carpal rows and tenodesis,
and the hand postures after nerve lesions. Mostly schematic drawings; 03 (right panel) and 16 use the model outlines."""
from handfig import *  # noqa: F401,F403

ROW_P, ROW_D = '#4f7fb5', '#c9892b'


def dot(f, x, y, r, col, txt=None, ry=None):
    f.raw(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="{tint(col)}" stroke="{col}" stroke-width="2"/>')
    if txt: f.text(x, y + 4, txt, 11, shade(col, 0.55), 'middle', '700')


def blob_bone(f, pts): f.path(blob(pts, 0.9), BONE_E, 1.8, BONE)


def chain(f, x, y, ang, segs, w, fill=SKIN_F, edge=SKIN, draw=True):
    """Jointed limb seen from the side: segs = [(length, bend in degrees at its base)]; positive bends turn toward the palm (down)."""
    pts, a = [(x, y)], ang
    for ln, bend in segs:
        a += bend
        pts.append((pts[-1][0] + ln * math.cos(math.radians(a)), pts[-1][1] + ln * math.sin(math.radians(a))))
    if draw:
        d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
        f.raw(f'<path d="{d}" fill="none" stroke="{edge}" stroke-width="{w + 5}" stroke-linecap="round" stroke-linejoin="round"/>')
        f.raw(f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    return pts


def joints(f, pts, idx, w):
    for i in idx: f.raw(f'<circle cx="{pts[i][0]:.1f}" cy="{pts[i][1]:.1f}" r="{w * 0.16:.1f}" fill="none" stroke="{SKIN}" stroke-width="1.6"/>')


def register(fig):

    @fig('03')
    def tunnels():
        f = Fig('03', 1900, 1010, 'Carpal tunnel, ulnar canal and the six extensor compartments', '腕管、腕尺管与伸肌的六个骨纤维管')
        f.bi(480, 120, 'Cross-section at the distal carpal row (schematic)', '远侧列腕骨水平的横断面（示意）', 17, INK, 'middle', '700')
        f.bi(480, 165, 'Seen from the fingers; palm at the top, thumb side on the left', '从手指一端看；掌侧在上，拇指侧在左', 14, ZH, 'middle', '600')
        # bones of the arch
        blob_bone(f, [(170, 600), (190, 500), (236, 440), (290, 452), (300, 520), (330, 590), (300, 660), (220, 670)])      # trapezium with tubercle
        blob_bone(f, [(335, 610), (350, 570), (420, 570), (440, 630), (420, 690), (350, 690)])                               # trapezoid
        blob_bone(f, [(445, 640), (460, 590), (560, 590), (580, 650), (560, 720), (470, 720)])                               # capitate
        blob_bone(f, [(585, 640), (600, 585), (680, 575), (700, 500), (722, 440), (762, 452), (760, 540), (750, 640), (700, 690), (610, 690)])  # hamate with hook
        blob_bone(f, [(840, 470), (880, 450), (915, 480), (905, 530), (860, 540), (835, 510)])                               # pisiform
        # retinaculum and the roof of the ulnar canal
        f.path('M236,446 Q480,418 742,446 L742,468 Q480,440 240,470 Z', '#6b6257', 1.6, '#d9d2c4', op=0.95)
        f.path('M742,452 Q800,470 845,490 L845,508 Q800,490 742,470 Z', '#6b6257', 1.4, '#d9d2c4', op=0.8)
        f.raw('<path d="M700,436 Q800,392 880,452" fill="none" stroke="#6b6257" stroke-width="3" stroke-dasharray="8 5"/>')
        FDS, FDP, FPL, FCR, PL = (COLOR[k] for k in ('flexor-digitorum-superficialis', 'flexor-digitorum-profundus', 'flexor-pollicis-longus', 'flexor-carpi-radialis', 'palmaris-longus'))
        for x in (470, 528, 586, 644): dot(f, x, 505, 23, FDS)
        for x in (441, 499, 557, 615): dot(f, x, 556, 23, FDP)
        dot(f, 372, 540, 22, FPL)
        dot(f, 405, 488, 26, NERVE, ry=15)
        dot(f, 308, 498, 15, FCR)
        dot(f, 500, 410, 26, PL, ry=9)
        dot(f, 420, 414, 7, NERVE)
        dot(f, 782, 440, 13, ARTERY); dot(f, 818, 452, 15, NERVE, ry=11)
        label(f, 60, 240, 'Flexor retinaculum (roof of the tunnel)', '屈肌支持带（腕管的顶）', INK, 'start', 14, to=(300, 452))
        label(f, 60, 300, 'Palmar cutaneous branch of the median nerve', '正中神经掌皮支', shade(NERVE), 'start', 14, to=(420, 414))
        label(f, 430, 240, 'Palmaris longus', '掌长肌腱', PL, 'start', 14, to=(505, 408))
        label(f, 760, 300, 'Ulnar canal: ulnar artery and ulnar nerve', '腕尺管：尺动脉和尺神经', INK, 'start', 14, to=(800, 425))
        label(f, 640, 240, 'Hook of the hamate', '钩骨钩', INK, 'start', 14, to=(735, 470))
        label(f, 60, 800, 'Flexor carpi radialis (own compartment)', '桡侧腕屈肌腱（独立的管）', FCR, 'start', 14, to=(308, 498))
        label(f, 360, 860, 'Median nerve', '正中神经', shade(NERVE), 'start', 14, to=(400, 500))
        label(f, 180, 860, 'Flexor pollicis longus', '拇长屈肌腱', FPL, 'start', 14, to=(372, 545))
        label(f, 470, 860, 'Flexor digitorum superficialis (4 tendons)', '指浅屈肌腱（4 条）', FDS, 'start', 14, to=(528, 505))
        label(f, 545, 800, 'Flexor digitorum profundus (4 tendons)', '指深屈肌腱（4 条）', FDP, 'start', 14, to=(557, 566))
        for x, y, en, zh in ((236, 628, 'Trapezium', '大多角骨'), (388, 650, 'Trapezoid', '小多角骨'), (488, 690, 'Capitate', '头状骨'), (668, 644, 'Hamate', '钩骨'), (876, 578, 'Pisiform', '豌豆骨')):
            f.bi(x, y, en, zh, 12, '#6b6257', 'middle', '600'); TEXTS.setdefault(f.n, []).append((en, zh))
        # extensor compartments on the dorsal view
        f.bi(1420, 120, 'Six extensor compartments (dorsal view)', '伸肌的六个骨纤维管（背侧面观）', 17, INK, 'middle', '700')
        clip_begin(f, 1010, 190, 820, 560)
        st = Stage.at(f, 'dor', 0.0, -0.022, 1420, 500, 6600); L = st.L
        skeleton(st)
        for k in ('ecu', 'edm', 'ed', 'ei', 'epl', 'ecrb', 'ecrl', 'epb', 'apl'): st.muscle(k, op=0.8)
        band_ = [L(0.034, -0.046), L(0.030, -0.022), L(-0.032, -0.012), L(-0.036, -0.036)]
        f.path('M' + ' L'.join('%.1f,%.1f' % p for p in band_) + 'Z', '#6b6257', 1.6, '#d9d2c4', op=0.5)
        f.end()
        groups = [(('apl', 'epb'), 1), (('ecrl', 'ecrb'), 2), (('epl',), 3), (('ed', 'ei'), 4), (('edm',), 5), (('ecu',), 6)]
        for keys, n in groups:
            p = centroid([cross(st, MESH[k][0], -0.024) for k in keys])
            dx, dy = {1: (-20, 12), 2: (14, -14)}.get(n, (0, 0))
            f.step(p[0] + dx, p[1] + dy, n, INK)
        label(f, 1030, 800, 'Extensor retinaculum', '伸肌支持带', INK, 'start', 14, to=L(0.030, -0.034))
        label(f, 1030, 860, 'Dorsal tubercle of the radius (between 2 and 3)', '桡骨背结节（在第 2、3 管之间）', INK, 'start', 14, to=L(0.0075, -0.027))
        rows = [('1  Abductor pollicis longus, extensor pollicis brevis', '1  拇长展肌、拇短伸肌'), ('2  Extensor carpi radialis longus and brevis', '2  桡侧腕长伸肌、桡侧腕短伸肌'),
                ('3  Extensor pollicis longus', '3  拇长伸肌'), ('4  Extensor digitorum, extensor indicis', '4  指伸肌、示指伸肌'),
                ('5  Extensor digiti minimi', '5  小指伸肌'), ('6  Extensor carpi ulnaris', '6  尺侧腕伸肌')]
        y = 796
        for en, zh in rows:
            TEXTS.setdefault(f.n, []).append((en, zh))
            f.bi(1470, y, en, zh, 12, INK, 'start', '600'); y += 33
        f.save('腕管腕尺管与伸肌六管')

    @fig('15')
    def pull():
        f = Fig('15', 1900, 960, 'Lines of pull of the wrist muscles', '腕部肌肉的拉力方向')
        f.bi(560, 120, 'Right wrist, back of the hand up, looking from the forearm toward the fingers (schematic)', '右腕，手背朝上，从前臂向手指方向看（示意）', 17, INK, 'middle', '700')
        cx, cy = 560, 530
        f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="270" ry="165" fill="{SKIN_F}" stroke="{SKIN}" stroke-width="3"/>')
        f.raw(f'<path d="M{cx - 285},{cy} L{cx + 285},{cy} M{cx},{cy - 290} L{cx},{cy + 290}" stroke="#999" stroke-width="1.4" stroke-dasharray="4 6"/>')
        for x, y, en, zh, anc in ((cx, cy - 305, 'Extension (back of the hand)', '伸（手背侧）', 'middle'), (cx, cy + 322, 'Flexion (palm)', '屈（手掌侧）', 'middle'),
                                  (cx - 290, cy - 14, 'Radial deviation', '桡偏', 'end'), (cx + 290, cy - 14, 'Ulnar deviation', '尺偏', 'start')):
            f.bi(x, y, en, zh, 15, INK, anc, '700'); TEXTS.setdefault(f.n, []).append((en, zh))
        T = [('flexor-carpi-radialis', -150, 120, 'Flexor carpi radialis', '桡侧腕屈肌', 100, 760, 'start'),
             ('flexor-carpi-ulnaris', 185, 110, 'Flexor carpi ulnaris', '尺侧腕屈肌', 800, 760, 'start'),
             ('extensor-carpi-radialis-longus', -200, -92, 'Extensor carpi radialis longus', '桡侧腕长伸肌', 60, 330, 'start'),
             ('extensor-carpi-radialis-brevis', -120, -135, 'Extensor carpi radialis brevis', '桡侧腕短伸肌', 150, 250, 'start'),
             ('extensor-carpi-ulnaris', 215, -90, 'Extensor carpi ulnaris', '尺侧腕伸肌', 800, 280, 'start')]
        for mid_, dx, dy, en, zh, lx, ly, anc in T:
            col = COLOR[mid_]
            n = math.hypot(dx, dy)
            f.arrow(f'M{cx + dx * 0.15:.1f},{cy + dy * 0.15:.1f} L{cx + dx * (1 - 30 / n):.1f},{cy + dy * (1 - 30 / n):.1f}', col, 4)
            dot(f, cx + dx, cy + dy, 19, col, LETTER[mid_])
            label(f, lx, ly, en, zh, col, anc, 14, to=(cx + dx, cy + dy), dot=False)
        f.bi(1480, 120, 'A straight movement needs a pair', '正向动作需要两块肌配对', 17, INK, 'middle', '700')
        def pair(y, ten, tzh, en, zh):
            TEXTS.setdefault(f.n, []).append((ten, tzh))
            return card(f, 1090, y, 770, en, zh, INK, 13, title=(ten, tzh))
        y = pair(165, 'Flexion', '屈腕', 'Flexor carpi radialis + flexor carpi ulnaris. Their sideways pulls cancel.', '桡侧腕屈肌 + 尺侧腕屈肌。两者的侧向拉力互相抵消。')
        y = pair(y + 6, 'Extension', '伸腕', 'Extensor carpi radialis longus and brevis + extensor carpi ulnaris.', '桡侧腕长、短伸肌 + 尺侧腕伸肌。')
        y = pair(y + 6, 'Radial deviation', '桡偏', 'Flexor carpi radialis + extensor carpi radialis longus and brevis. Their flexion and extension cancel.', '桡侧腕屈肌 + 桡侧腕长、短伸肌。两者的屈和伸互相抵消。')
        y = pair(y + 6, 'Ulnar deviation', '尺偏', 'Flexor carpi ulnaris + extensor carpi ulnaris.', '尺侧腕屈肌 + 尺侧腕伸肌。')
        f.save('腕部肌肉的拉力方向')

    @fig('16')
    def rows_tenodesis():
        f = Fig('16', 1900, 1080, 'Two carpal rows share wrist movement; the tenodesis effect', '两排腕骨分担腕的运动；腱固定效应')
        # A: side view, the central column
        f.bi(300, 120, 'Flexion and extension: two joints in series', '屈和伸：两个关节串联', 17, INK, 'middle', '700')
        f.bi(300, 165, 'Radial side view; palm on the right', '桡侧面观；掌侧在右', 14, ZH, 'middle', '600')
        clip_begin(f, 40, 190, 560, 560)
        st = Stage.at(f, 'rad', 0.0, 0.012, 300, 470, 6000); L = st.L
        st.bone('Radius'); st.bone('Third metacarpal bone')
        st.shape('Lunate bone', ROW_P, tint(ROW_P), 1.8); st.shape('Capitate bone', ROW_D, tint(ROW_D), 1.8)
        f.end()
        pr, pm = L(-0.001, -0.019), L(-0.001, -0.007)
        for p, col in ((pr, ROW_P), (pm, ROW_D)):
            f.raw(f'<path d="M{p[0] - 150:.1f},{p[1]:.1f} L{p[0] + 150:.1f},{p[1]:.1f}" stroke="{col}" stroke-width="3" stroke-dasharray="9 6"/>')
        for p, col, en, zh in ((pr, ROW_P, 'Radiocarpal joint', '桡腕关节'), (pm, ROW_D, 'Midcarpal joint', '腕中关节')):
            f.bi(p[0] + 162, p[1] + 2, en, zh, 14, shade(col), 'start', '700'); TEXTS.setdefault(f.n, []).append((en, zh))
        label(f, 50, 250, 'Third metacarpal', '第 3 掌骨', INK, 'start', 14, to=L(0.0, 0.04))
        label(f, 50, 500, 'Capitate (distal row)', '头状骨（远侧列）', shade(ROW_D), 'start', 14, to=st.P(C('Capitate bone')))
        label(f, 50, 630, 'Lunate', '月骨', shade(ROW_P), 'start', 14, to=st.P(C('Lunate bone')))
        label(f, 50, 720, 'Radius', '桡骨', INK, 'start', 14, to=L(0.004, -0.036))
        card(f, 40, 780, 560, 'Total wrist movement is the sum of the two joints; stiffness of either one costs range.', '腕的总活动度是两个关节之和；任何一个僵硬，活动度都会减少。', INK, 13)
        # B: palmar view, rows coloured
        f.bi(930, 120, 'Side-to-side movement: the proximal row tilts', '侧偏：近侧列会倾斜', 17, INK, 'middle', '700')
        f.bi(930, 165, 'Palmar view; blue = proximal row, amber = distal row', '掌侧面观；蓝色 = 近侧列，琥珀色 = 远侧列', 14, ZH, 'middle', '600')
        clip_begin(f, 660, 190, 540, 420)
        s2 = Stage.at(f, 'pal', -0.002, 0.004, 930, 400, 6400)
        for n in ['Radius', 'Ulna'] + METACARPALS: s2.bone(n)
        for n in ('Scaphoid bone', 'Lunate bone', 'Triquetrum bone', 'Pisiform bone'): s2.shape(n, ROW_P, tint(ROW_P), 1.8)
        for n in ('Trapezium bone', 'Trapezoid bone', 'Capitate bone', 'Hamate bone'): s2.shape(n, ROW_D, tint(ROW_D), 1.8)
        f.end()
        f.arrow('M1010,300 Q1100,290 1150,350', INK, 3); f.arrow('M850,300 Q760,290 710,350', INK, 3)
        y = card(f, 660, 640, 540, 'Radial deviation (toward the thumb): the proximal row flexes; the scaphoid flexes about 15°.', '桡偏（向拇指侧）：近侧列屈，手舟骨屈约 15°。', INK, 13)
        y = card(f, 660, y, 540, 'Ulnar deviation (toward the little finger): the proximal row extends; the lunate extends about 20°.', '尺偏（向小指侧）：近侧列伸，月骨伸约 20°。', INK, 13)
        card(f, 660, y, 540, 'The lunate is held between the scaphoid, which pulls it into flexion, and the triquetrum, which pulls it into extension.', '月骨夹在手舟骨和三角骨之间：手舟骨把它带向屈，三角骨把它带向伸。', INK, 13)
        # C: tenodesis
        f.bi(1560, 120, 'Tenodesis: wrist position moves the fingers', '腱固定效应：腕的位置带动手指', 17, INK, 'middle', '700')
        FL, EX = COLOR['flexor-digitorum-profundus'], COLOR['extensor-digitorum']
        def hand(y, wrist, fing, title, zh, col, palmar, cap):
            fore = chain(f, 1290, y, 0, [(210, 0)], 62)
            pts = chain(f, fore[-1][0], fore[-1][1], 0, [(120, wrist)] + [(l, b) for l, b in zip((66, 44, 32), fing)], 0, draw=False)
            chain(f, fore[-1][0], fore[-1][1], 0, [(120, wrist)], 56)
            chain(f, pts[1][0], pts[1][1], wrist, [(l, b) for l, b in zip((66, 44, 32), fing)], 26)
            chain(f, fore[0][0], fore[0][1], 0, [(210, 0)], 62)
            off = 20 if palmar else -20
            d = 'M' + ' L'.join('%.1f,%.1f' % (p[0], p[1] + off) for p in [fore[0]] + pts[:3])
            f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>')
            f.bi(1270, y + cap, title, zh, 14, INK, 'start', '700'); TEXTS.setdefault(f.n, []).append((title, zh))
        hand(350, -38, (55, 60, 35), 'Wrist extended: the flexor tendons tighten and the fingers close', '伸腕：屈肌腱被拉紧，手指合拢', FL, True, 90)
        hand(650, 50, (-8, 5, 5), 'Wrist flexed: the extensor tendons tighten and the fingers open', '屈腕：伸肌腱被拉紧，手指张开', EX, False, -80)
        f.save('两排腕骨的运动与腱固定效应')

    @fig('17')
    def postures():
        f = Fig('17', 1900, 1180, 'Hand postures after nerve lesions, and three finger deformities', '神经损伤后的手部姿势与三种手指畸形')
        F = (62, 42, 30)
        def base(x, y, wrist=0):
            fore = chain(f, x, y, 0, [(200, 0)], 64)
            hand_ = chain(f, fore[-1][0], fore[-1][1], 0, [(125, wrist)], 58, draw=False)
            return fore, hand_
        def finger(hand_, wrist, bends, w=25, dy=0, fill=SKIN_F):
            return chain(f, hand_[1][0], hand_[1][1] + dy, wrist, list(zip(F, bends)), w, fill)
        def finish(fore, hand_, wrist):
            chain(f, fore[-1][0], fore[-1][1], 0, [(125, wrist)], 58); chain(f, fore[0][0], fore[0][1], 0, [(200, 0)], 64)
        def head(x, en, zh, sub_en, sub_zh, col):
            f.bi(x, 130, en, zh, 17, col, 'start', '700'); TEXTS.setdefault(f.n, []).append((en, zh))
            f.bi(x, 178, sub_en, sub_zh, 13, INK, 'start', '600')
        # ulnar claw
        head(60, 'Ulnar nerve: claw of the ring and little fingers', '尺神经：环指和小指呈爪形', 'Knuckles hyperextended, finger joints flexed', '掌指关节过伸，指间关节屈曲', shade(NERVE))
        fore, h = base(80, 360)
        finger(h, 0, (12, 18, 10), dy=-10, fill='#efe6d6')
        finish(fore, h, 0)
        p = finger(h, 0, (-32, 85, 45), dy=8); joints(f, p, (0, 1, 2), 25)
        label(f, 60, 545, 'Lost: interossei and the third and fourth lumbricals', '瘫痪：骨间肌和第 3、4 蚓状肌', INK, 'start', 13)
        # benediction
        head(680, 'Median nerve at the elbow: hand of benediction', '正中神经（肘部）：祝福手', 'On trying to make a fist, index and middle stay straight', '试图握拳时，示指和中指伸着不动', shade(NERVE))
        fore, h = base(700, 360)
        finger(h, 0, (88, 95, 55), dy=-8, fill='#efe6d6')
        finish(fore, h, 0)
        p = finger(h, 0, (4, 4, 2), dy=6); joints(f, p, (0, 1, 2), 25)
        chain(f, h[0][0] + 50, h[0][1] + 26, 0, [(48, 30), (34, 5)], 24)
        label(f, 680, 545, 'Lost: long flexors of the index and middle fingers, thenar muscles', '瘫痪：示指和中指的屈指长肌、鱼际肌', INK, 'start', 13)
        # wrist drop
        head(1300, 'Radial nerve in the arm: wrist drop', '桡神经（上臂）：垂腕', 'The wrist and fingers hang in flexion', '腕和手指下垂于屈曲位', shade(NERVE))
        fore, h = base(1420, 290, 62)
        finish(fore, h, 62)
        p = finger(h, 62, (22, 22, 12)); joints(f, p, (0, 1, 2), 25)
        label(f, 1300, 545, 'Lost: every extensor of the wrist and digits', '瘫痪：腕和手指的全部伸肌', INK, 'start', 13)
        f.raw('<path d="M40,590 L1860,590" stroke="#cfc8b8" stroke-width="1.5"/>')
        # finger deformities
        G = (150, 100, 70)
        def one(x, bends, en, zh, sub_en, sub_zh, tear=None):
            f.bi(x, 650, en, zh, 17, INK, 'start', '700'); TEXTS.setdefault(f.n, []).append((en, zh))
            pts = chain(f, x + 20, 820, 0, [(130, 0)] + list(zip(G, bends)), 46)
            joints(f, pts, (1, 2, 3), 46)
            for i, (jen, jzh) in ((1, ('MCP', '掌指')), (2, ('PIP', '近侧指间')), (3, ('DIP', '远侧指间'))):
                f.text(pts[i][0], pts[i][1] + 62, jen, 12, '#6b6257', 'middle', '700')
            if tear is not None:
                q = pts[tear]
                f.raw(f'<path d="M{q[0] - 11:.1f},{q[1] - 39:.1f} L{q[0] + 11:.1f},{q[1] - 17:.1f} M{q[0] + 11:.1f},{q[1] - 39:.1f} L{q[0] - 11:.1f},{q[1] - 17:.1f}" stroke="#c0392b" stroke-width="4.5" stroke-linecap="round"/>')
            label(f, x, 1010, sub_en, sub_zh, INK, 'start', 13)
        one(60, (0, 0, 48), 'Mallet finger', '锤状指', 'Torn terminal tendon: the fingertip droops', '终末腱撕裂：指尖下垂', 3)
        one(680, (0, 58, -32), 'Boutonnière deformity', '纽扣畸形', 'Torn central slip: PIP flexed, DIP hyperextended', '中央束撕裂：近侧指间关节屈，远侧指间关节过伸', 2)
        one(1300, (8, -30, 50), 'Swan neck deformity', '鹅颈畸形', 'PIP hyperextended, DIP flexed', '近侧指间关节过伸，远侧指间关节屈')
        label(f, 60, 1085, 'Red cross: site of the tendon tear. MCP = knuckle joint; PIP, DIP = proximal and distal finger joints', '红叉：肌腱撕裂处。MCP = 掌指关节；PIP、DIP = 近侧、远侧指间关节', '#a3271a', 'start', 13)
        f.save('神经损伤的手部姿势与手指畸形')
