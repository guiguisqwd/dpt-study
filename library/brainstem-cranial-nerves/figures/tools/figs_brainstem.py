"""Figures 01-04: the brainstem from the front and from behind, three cross-sections, and the floor of the skull.
All four are hand-drawn schematics; positions are approximate."""
from bsfig import (Fig, label, blob, curve, cord, tag, note, NERVE, INK, ZH, RED, BLUE, GREEN, PURP, GOLD, GREY, TEAL, BONE, BONE_E,
                   tint, shade)

BRAIN, BRAIN_E, BRAIN_D = '#f3e3d3', '#a98f78', '#e6cfb8'
MOTOR, BRANCH, PARA, SENS, VISC, SPEC = '#c2573a', '#7a5aa6', '#3f8f5f', '#3f6fb5', '#2f8f8f', '#b8862b'
CST, ML, STT, MLF = '#c2573a', '#3f6fb5', '#3f8f5f', '#7a5aa6'


def capsule(f, x, y0, y1, col, w=22):
    f.raw(f'<rect x="{x - w / 2:.1f}" y="{y0:.1f}" width="{w}" height="{y1 - y0:.1f}" rx="{w / 2}" fill="{tint(col, .35)}" stroke="{shade(col)}" stroke-width="1.6"/>')


def ell(f, x, y, rx, ry, col, fill, w=1.6, op=None, dash=None):
    f.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{col}" stroke-width="{w}"'
          + (f' opacity="{op}"' if op else '') + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def ventral(f, cx, top=170):
    """Front of the brainstem; returns nothing, draws around the centre line cx."""
    y = top
    for s in (-1, 1):  # cerebral peduncles
        f.path(blob([(cx + s * 95, y), (cx + s * 235, y + 5), (cx + s * 215, y + 120), (cx + s * 150, y + 232), (cx + s * 22, y + 232), (cx + s * 40, y + 120)], .35), BRAIN_E, 1.8, BRAIN)
        for k in range(5):
            f.raw(f'<path d="M{cx + s * (110 + k * 26)},{y + 12} L{cx + s * (40 + k * 24)},{y + 222}" stroke="{BRAIN_E}" stroke-width="1" opacity=".45" fill="none"/>')
    # medulla and cord
    f.path(blob([(cx - 150, y + 520), (cx + 150, y + 520), (cx + 135, y + 660), (cx + 92, y + 840), (cx + 82, y + 960), (cx - 82, y + 960), (cx - 92, y + 840), (cx - 135, y + 660)], .3), BRAIN_E, 1.8, BRAIN)
    f.raw(f'<path d="M{cx},{y + 520} L{cx},{y + 960}" stroke="{BRAIN_E}" stroke-width="1.4" fill="none"/>')
    for s in (-1, 1):
        f.path(blob([(cx + s * 12, y + 535), (cx + s * 62, y + 540), (cx + s * 58, y + 700), (cx + s * 30, y + 800), (cx + s * 10, y + 790)], .4), BRAIN_E, 1.4, BRAIN_D)  # pyramid
        ell(f, cx + s * 108, y + 625, 25, 62, BRAIN_E, '#ecd9c4')  # olive
    for k in range(4):  # pyramidal decussation
        yy = y + 800 + k * 14
        f.raw(f'<path d="M{cx - 16},{yy} L{cx + 16},{yy + 12} M{cx + 16},{yy} L{cx - 16},{yy + 12}" stroke="{BRAIN_E}" stroke-width="1.2" fill="none"/>')
    # pons on top of both
    f.path(blob([(cx - 225, y + 225), (cx + 225, y + 225), (cx + 300, y + 300), (cx + 318, y + 420), (cx + 235, y + 520), (cx - 235, y + 520), (cx - 318, y + 420), (cx - 300, y + 300)], .4), BRAIN_E, 1.8, '#f0dcc8')
    for k in range(7):
        yy = y + 262 + k * 36
        f.raw(f'<path d="M{cx - 262},{yy + 14} Q{cx},{yy - 22} {cx + 262},{yy + 14}" stroke="{BRAIN_E}" stroke-width="1" opacity=".5" fill="none"/>')
    f.raw(f'<path d="M{cx},{y + 232} L{cx},{y + 516}" stroke="{BRAIN_E}" stroke-width="5" opacity=".35" fill="none"/>')


def register(fig):
    @fig('01')
    def ventral_view():
        f = Fig('01', 1900, 1290, 'Brainstem from the front: where each cranial nerve leaves', '脑干腹侧面：各脑神经的出脑部位')
        cx, y = 950, 170
        ventral(f, cx, y)
        N = {  # right-of-figure offsets (dx, dy from top); mirrored on the left
            'III': [(26, 236), (52, 180), (118, 128)], 'IV': [(196, 150), (236, 186), (262, 236)], 'V': [(268, 352), (330, 338), (392, 318)],
            'VI': [(42, 522), (50, 470), (62, 420)], 'VII': [(160, 524), (240, 512), (318, 508)], 'VIII': [(186, 540), (262, 546), (330, 552)],
            'IX': [(136, 590), (220, 596), (300, 598)], 'X': [(136, 632), (222, 648), (300, 654)], 'XIc': [(132, 690), (215, 700), (300, 706)],
            'XIs': [(84, 930), (150, 850), (232, 740), (300, 706)], 'XII': [(72, 600), (92, 700), (170, 770), (260, 800)]}
        W = {'V': 9, 'VII': 5, 'VIII': 6, 'X': 5.5, 'IV': 2.6, 'VI': 3.2, 'XIc': 3, 'XIs': 3, 'XII': 3.6}
        for s in (-1, 1):
            for k, pts in N.items():
                cord(f, [(cx + s * dx, y + dy) for dx, dy in pts], NERVE, W.get(k, 4.2))
            for dy in (615, 650, 668):  # vagus rootlets
                cord(f, [(cx + s * 134, y + dy), (cx + s * 190, y + 644)], NERVE, 2)
            for dy in (570, 640, 680):  # hypoglossal rootlets
                cord(f, [(cx + s * 72, y + dy), (cx + s * 90, y + 705)], NERVE, 2)
        L = lambda k, i=-1: (cx - N[k][i][0], y + N[k][i][1])
        rows = [('CN III, oculomotor nerve', 'CN III 动眼神经', L('III')), ('CN IV, trochlear nerve (comes round from the back)', 'CN IV 滑车神经（从背侧绕到前面）', L('IV')),
                ('CN V, trigeminal nerve', 'CN V 三叉神经', L('V')), ('CN VI, abducens nerve', 'CN VI 展神经', L('VI')),
                ('CN VII, facial nerve', 'CN VII 面神经', L('VII')), ('CN VIII, vestibulocochlear nerve', 'CN VIII 前庭蜗神经', L('VIII')),
                ('CN IX, glossopharyngeal nerve', 'CN IX 舌咽神经', L('IX')), ('CN X, vagus nerve', 'CN X 迷走神经', L('X')),
                ('CN XI, accessory nerve (spinal root climbs from the cervical cord)', 'CN XI 副神经（脊髓根自颈髓上行）', L('XIs', 2)),
                ('CN XII, hypoglossal nerve', 'CN XII 舌下神经', L('XII'))]
        ys = [300, 370, 480, 560, 640, 715, 790, 865, 950, 1040]
        for (en, zh, to), yy in zip(rows, ys):
            label(f, 520, yy, en, zh, shade(NERVE, .75), 'end', 15, to=to)
        R = [('Cerebral peduncle', '大脑脚', (cx + 170, y + 70), 240), ('Interpeduncular fossa', '脚间窝', (cx, y + 150), 320),
             ('Pons', '脑桥', (cx + 150, y + 380), 440), ('Middle cerebellar peduncle (cut)', '小脑中脚（切断）', (cx + 306, y + 400), 520),
             ('Cerebellopontine angle', '脑桥小脑角', (cx + 262, y + 528), 620), ('Olive', '橄榄', (cx + 110, y + 640), 760),
             ('Pyramid', '锥体', (cx + 38, y + 700), 850), ('Pyramidal decussation', '锥体交叉', (cx + 8, y + 822), 940), ('Spinal cord', '脊髓', (cx + 60, y + 940), 1030)]
        for en, zh, to, yy in R:
            label(f, 1400, yy + 60, en, zh, INK, 'start', 15, to=to)
        for en, zh, y0, y1, col in [('Midbrain', '中脑', y + 6, y + 222, MOTOR), ('Pons', '脑桥', y + 232, y + 516, SENS), ('Medulla oblongata', '延髓', y + 526, y + 850, PARA)]:
            f.raw(f'<path d="M1690,{y0} h14 V{y1} h-14" fill="none" stroke="{col}" stroke-width="2.4"/>')
            f.bi(1716, (y0 + y1) / 2 - 6, en, zh, 17, col, 'start', '700')
        note(f, 40, 1150, ['CN I and CN II attach to the forebrain and are not shown. The right half of the figure is the left side of the body.'],
             ['CN I 和 CN II 连于前脑，图中未画。图的右半是身体的左侧。'])
        f.save('脑干腹侧面与脑神经出脑部位')

    @fig('02')
    def dorsal_columns():
        f = Fig('02', 1900, 1390, 'Brainstem from behind: columns of cranial nerve nuclei', '脑干背侧面：脑神经核柱')
        cx, y = 950, 150
        out = [(cx - 135, y), (cx + 135, y), (cx + 160, y + 200), (cx + 215, y + 330), (cx + 260, y + 470), (cx + 215, y + 600), (cx + 130, y + 760), (cx + 92, y + 960),
               (cx - 92, y + 960), (cx - 130, y + 760), (cx - 215, y + 600), (cx - 260, y + 470), (cx - 215, y + 330), (cx - 160, y + 200)]
        f.path(blob(out, .35), BRAIN_E, 1.8, BRAIN)
        for s in (-1, 1):
            ell(f, cx + s * 58, y + 62, 50, 44, BRAIN_E, '#f7ebdd'); ell(f, cx + s * 54, y + 152, 44, 36, BRAIN_E, '#f7ebdd')
        f.path(blob([(cx, y + 230), (cx + 90, y + 340), (cx + 190, y + 470), (cx + 100, y + 610), (cx, y + 730), (cx - 100, y + 610), (cx - 190, y + 470), (cx - 90, y + 340)], .25), BRAIN_E, 1.6, '#fbf3e8')
        f.raw(f'<path d="M{cx},{y + 20} L{cx},{y + 955}" stroke="{BRAIN_E}" stroke-width="1.4" stroke-dasharray="2 5" fill="none"/>')
        for s in (-1, 1):
            f.raw(f'<path d="M{cx + s * 62},{y + 300} Q{cx + s * 128},{y + 470} {cx + s * 64},{y + 660}" stroke="{BRAIN_E}" stroke-width="1.3" stroke-dasharray="6 5" fill="none"/>')
            ell(f, cx + s * 30, y + 432, 24, 20, BRAIN_E, 'none', 1.3, dash='4 3')
        # motor nuclei, left half
        M = [(-22, 60, 118, MOTOR), (-22, 138, 172, MOTOR), (-30, 418, 448, MOTOR), (-22, 600, 740, MOTOR),
             (-56, 46, 92, PARA), (-58, 500, 560, PARA), (-56, 600, 730, PARA),
             (-94, 330, 372, BRANCH), (-94, 462, 504, BRANCH), (-94, 590, 760, BRANCH)]
        for dx, a, b, col in M: capsule(f, cx + dx, y + a, y + b, col, 24)
        S = [(54, 560, 740, VISC), (100, 60, 318, SENS), (100, 326, 372, SENS), (100, 380, 940, SENS), (150, 430, 560, SPEC), (204, 452, 520, SPEC)]
        for dx, a, b, col in S: capsule(f, cx + dx, y + a, y + b, col, 26 if dx != 204 else 30)
        left = [('Edinger-Westphal nucleus (CN III)', '动眼神经副核（CN III）', (-56, 60), PARA), ('Oculomotor nucleus (CN III)', '动眼神经核（CN III）', (-22, 100), MOTOR),
                ('Trochlear nucleus (CN IV)', '滑车神经核（CN IV）', (-22, 156), MOTOR), ('Trigeminal motor nucleus (CN V)', '三叉神经运动核（CN V）', (-94, 350), BRANCH),
                ('Abducens nucleus (CN VI)', '展神经核（CN VI）', (-30, 432), MOTOR), ('Facial nucleus (CN VII)', '面神经核（CN VII）', (-94, 484), BRANCH),
                ('Superior and inferior salivatory nuclei (CN VII, IX)', '上、下泌涎核（CN VII、IX）', (-58, 532), PARA),
                ('Dorsal motor nucleus of the vagus (CN X)', '迷走神经背核（CN X）', (-56, 640), PARA), ('Hypoglossal nucleus (CN XII)', '舌下神经核（CN XII）', (-22, 700), MOTOR),
                ('Nucleus ambiguus (CN IX, X)', '疑核（CN IX、X）', (-94, 740), BRANCH)]
        ly = [190, 262, 334, 470, 550, 630, 710, 800, 880, 960]
        for (en, zh, (dx, dy), col), yy in zip(left, ly):
            label(f, 560, yy, en, zh, shade(col, .8), 'end', 15, to=(cx + dx - 12, y + dy))
        right = [('Superior colliculus', '上丘', (96, 50), INK, 180), ('Inferior colliculus', '下丘', (92, 150), INK, 250),
                 ('Mesencephalic nucleus (CN V)', '三叉神经中脑核（CN V）', (112, 250), SENS, 330), ('Principal sensory nucleus (CN V)', '三叉神经脑桥核（CN V）', (112, 350), SENS, 410),
                 ('Facial colliculus', '面神经丘', (52, 428), INK, 490), ('Cochlear nuclei (CN VIII)', '蜗神经核（CN VIII）', (218, 486), SPEC, 570),
                 ('Vestibular nuclei (CN VIII)', '前庭神经核（CN VIII）', (162, 540), SPEC, 650), ('Sulcus limitans', '界沟', (86, 606), INK, 730),
                 ('Solitary nucleus (CN VII, IX, X)', '孤束核（CN VII、IX、X）', (66, 700), VISC, 810), ('Spinal trigeminal nucleus (CN V)', '三叉神经脊束核（CN V）', (112, 860), SENS, 900)]
        for en, zh, (dx, dy), col, yy in right:
            label(f, 1360, yy, en, zh, shade(col, .8) if col != INK else INK, 'start', 15, to=(cx + dx, y + dy))
        f.bi(cx - 150, y + 1004, 'Motor nuclei', '运动核', 17, MOTOR, 'middle', '700'); f.bi(cx + 150, y + 1004, 'Sensory nuclei', '感觉核', 17, SENS, 'middle', '700')
        f.raw(f'<path d="M{cx - 20},{y + 998} h-50 M{cx + 20},{y + 998} h50" stroke="{GREY}" stroke-width="1.5"/>')
        x0 = 150
        for col, en, zh in [(MOTOR, 'Somatic motor', '躯体运动'), (PARA, 'Parasympathetic', '副交感'), (BRANCH, 'Branchial motor', '鳃弓运动'),
                            (VISC, 'Visceral sensory and taste', '内脏感觉与味觉'), (SENS, 'General sensory', '一般躯体感觉'), (SPEC, 'Special sensory', '特殊感觉（听觉与平衡）')]:
            f.raw(f'<rect x="{x0}" y="1284" width="34" height="18" rx="9" fill="{tint(col, .35)}" stroke="{shade(col)}" stroke-width="1.6"/>')
            f.bi(x0 + 44, 1296, en, zh, 14, shade(col, .8), 'start', '600'); x0 += 270
        note(f, 40, 1222, ['The cerebellum is removed. Each nucleus is paired; motor nuclei are drawn on the left half and sensory nuclei on the right half only to keep the picture clear.'],
             ['小脑已移除。每个核左右成对；为了看得清楚，运动核只画在左半，感觉核只画在右半。'])
        f.save('脑干背侧面与脑神经核柱')

    @fig('03')
    def sections():
        f = Fig('03', 1900, 1330, 'Cross-sections of the midbrain, pons and medulla', '中脑、脑桥和延髓的横切面')
        x0 = 60
        for col, en, zh in [(CST, 'Corticospinal tract', '皮质脊髓束'), (ML, 'Medial lemniscus', '内侧丘系'), (STT, 'Spinothalamic tract', '脊髓丘脑束'), (MLF, 'Medial longitudinal fasciculus', '内侧纵束')]:
            f.raw(f'<rect x="{x0}" y="104" width="30" height="20" rx="4" fill="{tint(col, .3)}" stroke="{shade(col)}" stroke-width="1.6"/>')
            label(f, x0 + 40, 116, en, zh, shade(col, .8), 'start', 15); x0 += 330
        f.bi(1400, 116, 'Back (dorsal) is up; front (ventral) is down', '上方为背侧，下方为腹侧', 14, ZH, 'start', '400')

        def tract(x, y, rx, ry, col, rot=0):
            f.raw(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{tint(col, .3)}" stroke="{shade(col)}" stroke-width="1.5" transform="rotate({rot} {x} {y})"/>')

        def nuc(x, y, n, col=INK, r=13):
            f.circle(x, y, r, tint(col, .15) if col != INK else '#5a5f58', '#fff', 1.6); f.text(x, y + 5, str(n), 13, '#fff', 'middle', '700')

        def key(x, y, items):
            for k, (en, zh) in enumerate(items):
                col_x, row = x, y + k * 47
                f.circle(col_x, row - 5, 12, '#5a5f58', '#fff', 1.6); f.text(col_x, row, str(k + 1), 13, '#fff', 'middle', '700')
                label(f, col_x + 20, row, en, zh, INK, 'start', 14)

        # ---- midbrain, level of the superior colliculus
        cx, cy = 330, 480
        f.bi(cx, 200, 'Midbrain (superior colliculus level)', '中脑（上丘平面）', 18, INK, 'middle', '700')
        f.path(blob([(cx - 60, cy - 190), (cx + 60, cy - 190), (cx + 170, cy - 110), (cx + 235, cy + 20), (cx + 215, cy + 150), (cx + 110, cy + 200), (cx + 40, cy + 130), (cx - 40, cy + 130),
                     (cx - 110, cy + 200), (cx - 215, cy + 150), (cx - 235, cy + 20), (cx - 170, cy - 110)], .4), BRAIN_E, 1.8, BRAIN)
        f.raw(f'<path d="M{cx - 150},{cy - 96} Q{cx},{cy - 60} {cx + 150},{cy - 96}" stroke="{BRAIN_E}" stroke-width="1.2" stroke-dasharray="5 4" fill="none"/>')
        ell(f, cx, cy - 86, 44, 36, BRAIN_E, '#ead8c4', 1.2); ell(f, cx, cy - 92, 9, 11, BRAIN_E, '#fff', 1.4)
        for s in (-1, 1):
            f.path(curve([(cx + s * 50, cy + 122), (cx + s * 120, cy + 86), (cx + s * 200, cy + 30)]), '#5d5148', 15, op=.75, rough=False)  # substantia nigra
            ell(f, cx + s * 62, cy + 30, 34, 34, '#b96a5c', '#f1c7bd', 1.5)  # red nucleus
            tract(cx + s * 150, cy + 132, 44, 24, CST, s * -32)
            tract(cx + s * 140, cy - 6, 15, 42, ML, s * 28)
            tract(cx + s * 178, cy - 52, 13, 26, STT, s * 30)
            tract(cx + s * 16, cy - 34, 9, 14, MLF)
            ell(f, cx + s * 17, cy - 60, 11, 9, shade(MOTOR), tint(MOTOR, .3), 1.4)
            cord(f, [(cx + s * 18, cy - 50), (cx + s * 40, cy + 40), (cx + s * 22, cy + 130), (cx + s * 26, cy + 196)], NERVE, 2.6)
        nuc(cx - 96, cy - 150, 1); nuc(cx + 48, cy - 108, 2); nuc(cx - 30, cy - 66, 3, INK, 11); nuc(cx - 62, cy + 30, 4); nuc(cx - 196, cy + 60, 5); nuc(cx - 150, cy + 168, 6); nuc(cx + 52, cy + 196, 7)
        key(120, 760, [('Superior colliculus (tectum)', '上丘（顶盖）'), ('Cerebral aqueduct and the grey matter around it', '中脑导水管及其周围灰质'), ('Oculomotor nucleus', '动眼神经核'),
                      ('Red nucleus', '红核'), ('Substantia nigra', '黑质'), ('Crus cerebri', '大脑脚底'), ('Oculomotor nerve (CN III)', '动眼神经（CN III）')])

        # ---- pons, level of the facial colliculus
        cx, cy = 950, 480
        f.bi(cx, 200, 'Lower pons (facial colliculus level)', '脑桥下部（面神经丘平面）', 18, INK, 'middle', '700')
        f.path(blob([(cx - 120, cy - 150), (cx, cy - 128), (cx + 120, cy - 150), (cx + 200, cy - 90), (cx + 265, cy - 20), (cx + 240, cy + 110), (cx + 130, cy + 200), (cx - 130, cy + 200),
                     (cx - 240, cy + 110), (cx - 265, cy - 20), (cx - 200, cy - 90)], .4), BRAIN_E, 1.8, BRAIN)
        f.raw(f'<path d="M{cx - 235},{cy - 12} Q{cx},{cy + 22} {cx + 235},{cy - 12}" stroke="{BRAIN_E}" stroke-width="1.2" stroke-dasharray="5 4" fill="none"/>')
        for k in range(4):
            f.raw(f'<path d="M{cx - 215},{cy + 40 + k * 36} Q{cx},{cy + 66 + k * 36} {cx + 215},{cy + 40 + k * 36}" stroke="{BRAIN_E}" stroke-width="1" opacity=".5" fill="none"/>')
        for s in (-1, 1):
            for dx, dy in [(52, 92), (96, 120), (60, 150)]: tract(cx + s * dx, cy + dy, 22, 15, CST)
            tract(cx + s * 62, cy - 4, 46, 12, ML, s * 6)
            tract(cx + s * 168, cy - 34, 13, 24, STT, s * 20)
            tract(cx + s * 14, cy - 92, 9, 14, MLF)
            ell(f, cx + s * 34, cy - 112, 15, 13, shade(MOTOR), tint(MOTOR, .3), 1.4)  # abducens nucleus
            ell(f, cx + s * 112, cy - 40, 17, 15, shade(BRANCH), tint(BRANCH, .3), 1.4)  # facial nucleus
            ell(f, cx + s * 196, cy - 74, 14, 22, shade(SENS), tint(SENS, .3), 1.4)  # spinal trigeminal nucleus
            cord(f, [(cx + s * 112, cy - 46), (cx + s * 40, cy - 86), (cx + s * 18, cy - 118), (cx + s * 36, cy - 132), (cx + s * 62, cy - 112), (cx + s * 150, cy - 10), (cx + s * 236, cy + 60), (cx + s * 262, cy + 80)], NERVE, 2.4)
            cord(f, [(cx + s * 34, cy - 104), (cx + s * 30, cy + 40), (cx + s * 34, cy + 198)], NERVE, 2.2, dash='5 4')
        nuc(cx, cy - 152, 1, INK, 11); nuc(cx - 34, cy - 112, 2, INK, 11); nuc(cx - 112, cy - 40, 3, INK, 11); nuc(cx - 196, cy - 74, 4, INK, 11); nuc(cx + 150, cy + 150, 5); nuc(cx + 266, cy + 84, 6, INK, 11); nuc(cx + 34, cy + 214, 7, INK, 11)
        key(720, 760, [('Fourth ventricle', '第四脑室'), ('Abducens nucleus, with facial fibres looping over it', '展神经核，面神经纤维绕过它'), ('Facial nucleus', '面神经核'),
                       ('Spinal trigeminal nucleus', '三叉神经脊束核'), ('Basilar pons with pontine nuclei', '脑桥基底部，内有脑桥核'), ('Facial nerve (CN VII)', '面神经（CN VII）'),
                       ('Abducens nerve (CN VI)', '展神经（CN VI）')])

        # ---- medulla, level of the olive
        cx, cy = 1570, 480
        f.bi(cx, 200, 'Upper medulla (olive level)', '延髓上部（橄榄平面）', 18, INK, 'middle', '700')
        f.path(blob([(cx - 150, cy - 140), (cx, cy - 104), (cx + 150, cy - 140), (cx + 222, cy - 60), (cx + 215, cy + 60), (cx + 150, cy + 150), (cx + 60, cy + 200), (cx, cy + 180), (cx - 60, cy + 200),
                     (cx - 150, cy + 150), (cx - 215, cy + 60), (cx - 222, cy - 60)], .4), BRAIN_E, 1.8, BRAIN)
        for s in (-1, 1):
            tract(cx + s * 44, cy + 152, 36, 34, CST)
            tract(cx + s * 16, cy + 30, 11, 64, ML)
            tract(cx + s * 186, cy + 50, 13, 24, STT, s * 14)
            tract(cx + s * 14, cy - 58, 9, 15, MLF)
            f.path(blob([(cx + s * 70, cy + 60), (cx + s * 110, cy + 40), (cx + s * 150, cy + 70), (cx + s * 140, cy + 118), (cx + s * 100, cy + 128), (cx + s * 110, cy + 90)], .5), '#8a7462', 2.2, '#ecd9c4')  # olivary nucleus
            ell(f, cx + s * 30, cy - 92, 15, 12, shade(MOTOR), tint(MOTOR, .3), 1.4)  # XII nucleus
            ell(f, cx + s * 66, cy - 100, 14, 11, shade(PARA), tint(PARA, .3), 1.4)  # dorsal motor X
            ell(f, cx + s * 100, cy - 84, 13, 12, shade(VISC), tint(VISC, .3), 1.4)  # solitary
            ell(f, cx + s * 150, cy - 104, 26, 16, shade(SPEC), tint(SPEC, .3), 1.4)  # vestibular
            ell(f, cx + s * 180, cy - 30, 16, 26, shade(SENS), tint(SENS, .3), 1.4)  # spinal V
            ell(f, cx + s * 116, cy - 6, 11, 11, shade(BRANCH), tint(BRANCH, .3), 1.4)  # ambiguus
            ell(f, cx + s * 206, cy - 86, 16, 30, BRAIN_E, '#f7ebdd', 1.4)  # inferior cerebellar peduncle
            cord(f, [(cx + s * 32, cy - 84), (cx + s * 50, cy + 30), (cx + s * 78, cy + 150), (cx + s * 92, cy + 196)], NERVE, 2.4)
        pts = [(-30, -92, 1), (-66, -100, 2), (-100, -84, 3), (-150, -104, 4), (-180, -30, 5), (-116, -6, 6), (-206, -86, 7), (110, 86, 8), (96, 204, 9)]
        for dx, dy, n in pts: nuc(cx + dx, cy + dy, n, INK, 11)
        key(1360, 760, [('Hypoglossal nucleus', '舌下神经核'), ('Dorsal motor nucleus of the vagus', '迷走神经背核'), ('Solitary nucleus', '孤束核'), ('Vestibular nuclei', '前庭神经核'),
                        ('Spinal trigeminal nucleus and tract', '三叉神经脊束核和脊束'), ('Nucleus ambiguus', '疑核'), ('Inferior cerebellar peduncle', '小脑下脚'),
                        ('Inferior olivary nucleus', '下橄榄核'), ('Hypoglossal nerve (CN XII)', '舌下神经（CN XII）')])
        note(f, 60, 1210, ['Motor structures lie near the midline and in front; sensory structures lie to the side. Numbers mark one side only; every structure is paired.'],
             ['运动结构靠近中线和腹侧，感觉结构靠外侧。数字只标一侧；每个结构都左右成对。'])
        f.save('中脑脑桥延髓横切面')

    @fig('04')
    def skull_floor():
        f = Fig('04', 1900, 1300, 'Floor of the skull from above: openings for the cranial nerves', '颅底内面观：脑神经出入颅的孔')
        cx, top = 820, 130
        A, M, P = '#f6ecd8', '#f1e2c8', '#ead7b8'
        outer = [(cx, top), (cx + 200, top + 40), (cx + 330, top + 190), (cx + 385, top + 420), (cx + 380, top + 640), (cx + 300, top + 860), (cx + 150, top + 985), (cx, top + 1010),
                 (cx - 150, top + 985), (cx - 300, top + 860), (cx - 380, top + 640), (cx - 385, top + 420), (cx - 330, top + 190), (cx - 200, top + 40)]
        f.path(blob(outer, .4), BONE_E, 5, P)
        # middle fossa (butterfly) and anterior fossa drawn over the posterior tint
        f.path(blob([(cx, top + 14), (cx + 195, top + 52), (cx + 320, top + 196), (cx + 366, top + 330), (cx + 200, top + 318), (cx + 70, top + 350), (cx, top + 338),
                     (cx - 70, top + 350), (cx - 200, top + 318), (cx - 366, top + 330), (cx - 320, top + 196), (cx - 195, top + 52)], .35), BONE_E, 1.4, A)
        for s in (-1, 1):
            f.path(blob([(cx + s * 70, top + 352), (cx + s * 200, top + 320), (cx + s * 368, top + 332), (cx + s * 378, top + 520), (cx + s * 360, top + 640), (cx + s * 210, top + 570), (cx + s * 78, top + 500), (cx + s * 56, top + 420)], .35), BONE_E, 1.4, M)
            f.path(curve([(cx + s * 62, top + 500), (cx + s * 210, top + 566), (cx + s * 362, top + 640)]), BONE_E, 6, op=.8, rough=False)  # petrous ridge
            f.path(curve([(cx + s * 60, top + 352), (cx + s * 200, top + 318), (cx + s * 366, top + 330)]), BONE_E, 5, op=.8, rough=False)  # lesser wing
        f.path(blob([(cx - 56, top + 392), (cx + 56, top + 392), (cx + 62, top + 470), (cx, top + 492), (cx - 62, top + 470)], .4), BONE_E, 1.6, '#f8f0e0')  # sella
        f.raw(f'<rect x="{cx - 26}" y="{top + 120}" width="52" height="150" rx="12" fill="#fbf6ea" stroke="{BONE_E}" stroke-width="1.4"/>')
        f.raw(f'<path d="M{cx},{top + 100} L{cx},{top + 280}" stroke="{BONE_E}" stroke-width="4"/>')
        for k in range(6):
            for s in (-1, 1): f.circle(cx + s * 13, top + 138 + k * 23, 3, '#5d554a', 'none', 0)
        hole = lambda x, y, rx, ry, rot=0: f.raw(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#4a443c" stroke="#2f2a25" stroke-width="1.2" transform="rotate({rot} {x} {y})"/>')
        H = {}
        for s in (-1, 1):
            hole(cx + s * 52, top + 372, 13, 9, s * 30)            # optic canal
            hole(cx + s * 118, top + 366, 34, 8, s * -24)          # superior orbital fissure
            hole(cx + s * 104, top + 428, 9, 8)                    # foramen rotundum
            hole(cx + s * 150, top + 498, 15, 10, s * 40)          # foramen ovale
            hole(cx + s * 196, top + 606, 13, 9, s * 30)           # internal acoustic meatus
            hole(cx + s * 152, top + 668, 22, 12, s * 38)          # jugular foramen
            hole(cx + s * 78, top + 690, 8, 7)                     # hypoglossal canal
        f.raw(f'<ellipse cx="{cx}" cy="{top + 760}" rx="76" ry="96" fill="#fcfaf4" stroke="{BONE_E}" stroke-width="4"/>')
        ell(f, cx, top + 742, 34, 30, BRAIN_E, BRAIN, 1.4); f.bi(cx, top + 800, 'medulla', '延髓', 12, ZH, 'middle', '400')
        R = [('Cribriform plate: CN I', '筛板：CN I', (cx + 13, top + 184), 250), ('Optic canal: CN II', '视神经管：CN II', (cx + 52, top + 372), 345),
             ('Superior orbital fissure: CN III, IV, V1, VI', '眶上裂：CN III、IV、V1、VI', (cx + 132, top + 360), 440), ('Foramen rotundum: CN V2', '圆孔：CN V2', (cx + 104, top + 428), 535),
             ('Foramen ovale: CN V3', '卵圆孔：CN V3', (cx + 150, top + 498), 630), ('Internal acoustic meatus: CN VII, VIII', '内耳道：CN VII、VIII', (cx + 196, top + 606), 725),
             ('Jugular foramen: CN IX, X, XI', '颈静脉孔：CN IX、X、XI', (cx + 156, top + 668), 820), ('Hypoglossal canal: CN XII', '舌下神经管：CN XII', (cx + 78, top + 690), 915),
             ('Foramen magnum: medulla; spinal root of CN XI enters', '枕骨大孔：延髓；CN XI 脊髓根由此入颅', (cx + 60, top + 800), 1010)]
        for en, zh, to, yy in R:
            label(f, 1330, yy, en, zh, INK, 'start', 16, to=to)
        Lf = [('Anterior cranial fossa (frontal and ethmoid bones)', '颅前窝（额骨和筛骨）', (cx - 190, top + 200), 300, '#8a6d3b'),
              ('Lesser wing of the sphenoid bone', '蝶骨小翼', (cx - 230, top + 318), 420, INK),
              ('Middle cranial fossa (sphenoid and temporal bones)', '颅中窝（蝶骨和颞骨）', (cx - 260, top + 450), 540, '#8a6d3b'),
              ('Sella turcica (pituitary fossa)', '蝶鞍（垂体窝）', (cx - 40, top + 440), 660, INK),
              ('Petrous part of the temporal bone', '颞骨岩部', (cx - 250, top + 586), 780, INK),
              ('Posterior cranial fossa (temporal and occipital bones)', '颅后窝（颞骨和枕骨）', (cx - 200, top + 800), 900, '#8a6d3b')]
        for en, zh, to, yy, col in Lf:
            label(f, 400, yy, en, zh, col, 'end', 15, to=to)
        f.bi(cx, top - 26, 'Front', '前', 14, ZH, 'middle', '400')
        note(f, 40, 1190, ['The stylomastoid foramen, where the facial nerve leaves the skull, opens on the underside and cannot be seen from above (figure 9).'],
             ['面神经出颅的茎乳孔开口在颅底外面，从上方看不到（见图 9）。'])
        f.save('颅底内面的孔与脑神经')
