"""Figures 05-06: the five muscles of this chapter with origin and insertion areas (AN-13, AN-14). All muscles are schematic
(AN-41): the bundled model has no mesh for them; they are drawn on the model bones from their attachments."""
from thoracicfig import *  # noqa: F401,F403


def lerp(a, b, t): return [a[k] + (b[k] - a[k]) * t for k in range(3)]


def register(fig):

    @fig('05')
    def columns():
        f = Fig('05', 1800, 1150, 'Iliocostalis thoracis and semispinalis thoracis: origin and insertion', '胸髂肋肌与胸半棘肌：起点和止点')
        K = 2050
        s = Stage(f, 'post', 0.0, -1.262, 690, 650, K)
        s.cage(vertebrae=LEVELS[0:16]); scapulae(s, 0.28)
        ang = {n: LM[f'rib{n}-angle'] for n in range(1, 13)}
        # iliocostalis thoracis, right side: a narrow column along the rib angles
        c = COLOR['iliocostalis-thoracis']
        med = [s.P([ang[n][0] + 0.013, ang[n][1] + 0.004, ang[n][2]]) for n in range(12, 0, -1)]
        lat = [s.P([ang[n][0] + 0.001, ang[n][1], ang[n][2]]) for n in range(1, 13)]
        pts = med + lat
        f.path(blob(pts, 0.4), c, 1.6, tint(c), op=0.82)
        strip(f, [s.P([ang[1][0] + 0.008, ang[1][1], 0]), s.at('c7-tp')], c, 6, 0.6)
        o_pts = [s.P([ang[n][0] + 0.006, ang[n][1], 0]) for n in range(12, 6, -1)]
        i_pts = [s.P([ang[n][0] + 0.006, ang[n][1], 0]) for n in range(6, 0, -1)] + [s.at('c7-tp')]
        oi(f, o_pts, i_pts)
        # semispinalis thoracis, left side: fascicles from transverse processes up to spinous processes five to six levels higher
        c2 = COLOR['semispinalis-thoracis']
        tops = {10: 't4', 9: 't3', 8: 't2', 7: 't1', 6: 'c7'}
        for n, top in tops.items():
            a = mirror(LM[f't{n}-tp']); b = LM[f'{top}-sp']
            mid = [0.017, (a[1] + b[1]) / 2 - 0.01, 0]
            f.raw(f'<path d="{curve([s.P(a), s.P(mid), s.P([0.004, b[1], 0])])}" fill="none" stroke="{c2}" stroke-width="9" stroke-opacity=".72" stroke-linecap="round"/>')
        a = mirror(LM['t6-tp']); b = LM['c6-sp']
        f.raw(f'<path d="{curve([s.P(a), s.P([0.02, (a[1] + b[1]) / 2, 0]), s.P([0.005, b[1], 0])])}" fill="none" stroke="{c2}" stroke-width="7" stroke-opacity=".6" stroke-linecap="round"/>')
        o2 = [s.P(mirror(LM[f't{n}-tp'])) for n in range(10, 5, -1)]
        i2 = [s.P([0.003, LM[f'{t}-sp'][1], 0]) for t in ('t4', 't3', 't2', 't1', 'c7', 'c6')]
        oi(f, o2, i2)
        L, R = 40, 1230
        label(f, L, 250, 'Spinous processes of C6–T4', '第 6 颈椎至第 4 胸椎棘突', INSERT_C, 'start', 14, to=i2[2])
        label(f, L, 420, 'Semispinalis thoracis', '胸半棘肌', c2, 'start', 15, to=s.P([0.016, 1.33, 0]))
        label(f, L, 640, 'Transverse processes of T6–T10', '第 6–10 胸椎横突', ORIGIN_C, 'start', 14, to=o2[2])
        label(f, R - 190, 205, 'Transverse process of C7', '第 7 颈椎横突', INSERT_C, 'start', 14, to=s.at('c7-tp'))
        label(f, R - 190, 300, 'Angles of ribs 1–6', '第 1–6 肋肋角', INSERT_C, 'start', 14, to=i_pts[3])
        label(f, R - 190, 470, 'Iliocostalis thoracis', '胸髂肋肌', c, 'start', 15, to=s.P([ang[6][0] + 0.007, 1.30, 0]))
        label(f, R - 190, 760, 'Angles of ribs 7–12', '第 7–12 肋肋角', ORIGIN_C, 'start', 14, to=o_pts[2])
        for n in (1, 6, 7, 12):
            q = s.at(f'rib{n}-angle'); f.text(q[0] + 30, q[1] + 6, str(n), 13, '#7a6a55', 'middle', '700')
        legend_oi(f, 1300, 250, [
            ('iliocostalis-thoracis', 'angles of ribs 7–12', '第 7–12 肋的肋角', 'angles of ribs 1–6; transverse process of C7', '第 1–6 肋的肋角；第 7 颈椎横突'),
            ('semispinalis-thoracis', 'transverse processes of T6–T10', '第 6–10 胸椎横突', 'spinous processes of C6–T4', '第 6 颈椎至第 4 胸椎棘突')])
        key_oi(f, 1230, 620)
        note(f, 1230, 720, ['Both muscles are schematic: the 3D model has no mesh for them.', 'Right side: iliocostalis thoracis. Left side: semispinalis thoracis.', 'Semispinalis fibres climb five to six vertebrae toward the midline.'],
             ['两块肌均为示意：3D 模型没有它们的网格。', '右侧画胸髂肋肌，左侧画胸半棘肌。', '胸半棘肌的肌束向上跨 5–6 个椎骨，斜向中线。'])
        f.save('胸髂肋肌与胸半棘肌起止点')

    @fig('06')
    def ribmuscles():
        f = Fig('06', 1800, 1370, 'Levatores costarum, serratus posterior superior and subcostales: origin and insertion', '肋提肌、上后锯肌与肋下肌：起点和止点')
        K = 1950
        s = Stage(f, 'post', 0.0, -1.275, 520, 600, K)
        title(f, 520, 128, 'A: from behind', 'A：后面观')
        s.cage(vertebrae=LEVELS[0:16]); scapulae(s, 0.22)
        ang = {n: LM[f'rib{n}-angle'] for n in range(1, 13)}
        tp = {0: LM['c7-tp'], **{n: LM[f't{n}-tp'] for n in range(1, 13)}}
        # levatores costarum, right side: twelve small triangles, transverse process tip → the rib below
        c = COLOR['levatores-costarum']; o_pts, i_pts = [], []
        for n in range(0, 12):
            a = tp[n]; t2 = tp[n + 1]; g = ang[n + 1]
            b1 = lerp(t2, g, 0.22 if n < 10 else 0.3); b2 = lerp(t2, g, 0.8)
            if n == 0: b1, b2 = lerp(t2, g, 0.3), lerp(t2, g, 0.95)
            poly(f, [s.P(a), s.P(b1), s.P(b2)], c, tint(c, 0.45), 1.4, op=0.9)
            o_pts.append(s.P(a)); i_pts.append(s.P(lerp(b1, b2, 0.5)))
        oi(f, o_pts, i_pts)
        # serratus posterior superior, left side: a thin sheet, spinous processes C7–T3 → ribs 2–5 lateral to the angles
        c2 = COLOR['serratus-posterior-superior']
        sp = [[0.002, LM[k][1], 0] for k in ('c7-sp', 't1-sp', 't2-sp', 't3-sp')]
        ins = [mirror([ang[n][0] - 0.012, ang[n][1] - 0.002, 0]) for n in (5, 4, 3, 2)]
        sheet = [s.P(p) for p in sp] + [s.P(p) for p in ins]
        poly(f, sheet, c2, tint(c2, 0.5), 1.6, op=0.78)
        for k in range(1, 12):       # fibre lines (no clip path: this figure is embedded more than once on the page, AN-10)
            t = k / 12; a = lerp(sp[0], sp[3], t); e = lerp(ins[3], ins[0], t)
            f.path('M%.1f,%.1f L%.1f,%.1f' % (*s.P(a), *s.P(e)), c2, 1.1, rough=False, op=0.7)
        oi(f, [s.P(p) for p in sp], [s.P(p) for p in reversed(ins)])
        L = 40
        label(f, L, 215, 'Spinous processes of C7–T3', '第 7 颈椎至第 3 胸椎棘突', ORIGIN_C, 'start', 14, to=s.P(sp[1]))
        label(f, L, 330, 'Serratus posterior superior', '上后锯肌', c2, 'start', 15, to=s.P([0.05, 1.40, 0]))
        label(f, L, 470, 'Ribs 2–5, lateral to the angles', '第 2–5 肋、肋角外侧', INSERT_C, 'start', 14, to=s.P(ins[1]))
        label(f, 830, 250, 'Transverse process tips', '横突尖', ORIGIN_C, 'start', 14, to=o_pts[2])
        label(f, 830, 470, 'Levatores costarum', '肋提肌', c, 'start', 15, to=s.P(lerp(tp[5], ang[6], 0.45)))
        label(f, 830, 640, 'Rib below each process', '横突下方的一根肋', INSERT_C, 'start', 14, to=i_pts[8])
        # B: inner surface of the posterior chest wall seen from the front (vertebral bodies, posterior halves of the ribs)
        K2 = 2100
        b = Stage(f, 'ant', 0.0, -1.215, 1415, 540, K2)
        panel(f, 1060, 150, 710, 800, 'B: back wall of the chest from inside (seen from the front)', 'B：从胸腔内面看胸后壁（从前方看）')
        for n in range(5, 13):
            for side in ('', '-left'):
                rings = OUTLINES['post-back'].get(BONES[f'rib{n}{side}'])
                if rings:
                    d = ' '.join('M' + ' L'.join('%.1f,%.1f' % b.P2(-p[0], p[1]) for p in r) + 'Z' for r in rings)
                    f.path(d, BONE_E, 1.5, BONE, extra='fill-rule="evenodd"')
        b.spine(LEVELS[6:15])
        c3 = COLOR['subcostales']; o3, i3 = [], []
        for sg in (1, -1):
            for n, m in ((7, 9), (8, 10), (9, 11), (10, 12), (8, 11)):
                a = [sg * (ang[n][0] - 0.006), ang[n][1] + 0.004, 0]
                e = [sg * (ang[m][0] + (0.022 if m - n == 2 else 0.03)), ang[m][1] + 0.012, 0]
                if m - n == 3: a = [sg * (ang[n][0] + 0.012), ang[n][1] + 0.01, 0]
                strip(f, [b.P(a), b.P(e)], c3, 13, 0.7)
                if sg == 1 and m - n == 2: o3.append(b.P(a)); i3.append(b.P(e))
        oi(f, o3, i3)
        for n in (7, 9, 12):
            q = b.P([ang[n][0] - 0.02, ang[n][1] + 0.004, 0]); f.text(max(q[0], 1082), q[1] + 5, str(n), 13, '#7a6a55', 'middle', '700')
        label(f, 1200, 900, 'Subcostales', '肋下肌', c3, 'start', 15, to=b.P([-(ang[9][0] + 0.01), ang[9][1] - 0.012, 0]))
        label(f, 1560, 900, 'Vertebral bodies', '椎体', GREY, 'start', 14, to=b.at('t11-body-ant'))
        # legends in three columns
        y = 1050
        legend_oi(f, 40, y, [('levatores-costarum', 'tips of the transverse processes of C7–T11', '第 7 颈椎至第 11 胸椎横突尖',
                              'rib below, between its tubercle and angle', '下一肋的肋结节与肋角之间')])
        legend_oi(f, 640, y, [('serratus-posterior-superior', 'nuchal ligament; spinous processes of C7–T3', '项韧带；第 7 颈椎至第 3 胸椎棘突',
                               'ribs 2–5, just lateral to their angles', '第 2–5 肋，肋角稍外侧')])
        legend_oi(f, 1240, y, [('subcostales', 'inner surface of a rib near its angle', '肋骨内面，肋角附近',
                                'inner surface of the second or third rib below', '下方第 2 或第 3 根肋的内面')])
        key_oi(f, 40, 1210)
        note(f, 40, 1290, ['All three muscles are schematic: the 3D model has no mesh for them. A shows levatores costarum on the right and serratus posterior superior on the left.'],
             ['三块肌均为示意：3D 模型没有它们的网格。A 图右侧画肋提肌，左侧画上后锯肌。'])
        f.save('肋提肌上后锯肌与肋下肌起止点')
