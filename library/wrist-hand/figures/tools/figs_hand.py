"""Figures 08-10: intrinsic muscles of the hand; the extensor expansion and flexor pulleys."""
from handfig import *  # noqa: F401,F403

MC = {2: 'Second metacarpal bone', 3: 'Third metacarpal bone', 4: 'Fourth metacarpal bone', 5: 'Fifth metacarpal bone', 1: 'First metacarpal bone'}
PP = {1: 'Proximal phalanx of first finger of hand', 2: 'Proximal phalanx of second finger of hand', 3: 'Proximal phalanx of third finger of hand',
      4: 'Proximal phalanx of fourth finger of hand', 5: 'Proximal phalanx of fifth finger of hand'}


def retinaculum(st, f):
    """Flexor retinaculum drawn between its four bony pillars (the model mesh sits too far proximally)."""
    a, b = st.L(0.014, -0.006), st.L(0.016, 0.006)
    c, d = st.L(-0.012, 0.008), st.L(-0.021, -0.004)
    f.path('M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' % (*a, *b, *c, *d), '#6b6257', 1.4, '#d9d2c4', op=0.75)


def mark(f, st, key, ow='bottom', iw='top', part_o=None, part_i=None, frac=0.1, n=3):
    mid_ = MID[key]
    o = [p for name in (part_o or MESH[key]) for p in edge(st, name, ow, frac, n)]
    i = [p for name in (part_i or MESH[key][:1]) for p in edge(st, name, iw, frac, n)]
    oi(f, o, i, LETTER[mid_], LETTER[mid_], line=False)
    return o, i


def register(fig):

    @fig('08')
    def thenar_hypothenar():
        f = Fig('08', 1900, 1130, 'Thenar muscles, hypothenar muscles and adductor pollicis (palmar view)', '鱼际肌、小鱼际肌与拇收肌（掌侧面观）')
        f.bi(320, 120, 'Superficial layer', '浅层', 17, INK, 'middle', '700')
        clip_begin(f, 40, 150, 570, 760)
        st = Stage.at(f, 'pal', 0.004, 0.035, 320, 560, 5600); L = st.L
        skeleton(st); retinaculum(st, f)
        for k in ('fpb', 'apb', 'fdm', 'adm'): st.muscle(k, op=0.82)
        f.end()
        mark(f, st, 'apb'); mark(f, st, 'fpb', part_o=MESH['fpb'][:1]); mark(f, st, 'fdm'); mark(f, st, 'adm')
        label(f, 300, 935, 'Flexor retinaculum', '屈肌支持带', INK, 'start', 14, to=L(0.0, 0.0))
        label(f, 60, 935, 'Pisiform', '豌豆骨', INK, 'start', 14, to=st.P(C('Pisiform bone')))
        f.bi(900, 120, 'Deep layer', '深层', 17, INK, 'middle', '700')
        clip_begin(f, 620, 150, 570, 760)
        s2 = Stage.at(f, 'pal', 0.004, 0.035, 900, 560, 5600); L2 = s2.L
        skeleton(s2); retinaculum(s2, f)
        for k in ('adp', 'op', 'odm'): s2.muscle(k, op=0.82)
        f.end()
        mark(f, s2, 'op', iw='front', frac=0.12); mark(f, s2, 'odm', iw='back', frac=0.12)
        mark(f, s2, 'adp', ow='back', iw='front', part_o=MESH['adp'], part_i=MESH['adp'][1:], frac=0.08)
        label(f, 975, 935, 'Transverse head', '横头（起自第 3 掌骨）', COLOR['adductor-pollicis'], 'start', 14, to=centroid(edge(s2, MESH['adp'][1], 'top', 0.4, 4)))
        label(f, 700, 935, 'Oblique head', '斜头（起自头状骨和掌骨底）', COLOR['adductor-pollicis'], 'start', 14, to=centroid(edge(s2, MESH['adp'][0], 'bottom', 0.5, 4)))
        key_oi(f, 60, 1045)
        legend_oi(f, 1215, 150, [
            ('abductor-pollicis-brevis', 'flexor retinaculum, tubercles of the scaphoid and trapezium', '屈肌支持带、手舟骨结节和大多角骨结节', 'radial side of the base of the proximal phalanx of the thumb', '拇指近节指骨底桡侧'),
            ('flexor-pollicis-brevis', 'flexor retinaculum and trapezium; deep head from trapezoid and capitate', '屈肌支持带和大多角骨；深头起自小多角骨和头状骨', 'base of the proximal phalanx of the thumb', '拇指近节指骨底'),
            ('opponens-pollicis', 'tubercle of the trapezium and flexor retinaculum', '大多角骨结节和屈肌支持带', 'radial border of the first metacarpal', '第 1 掌骨桡侧缘'),
            ('adductor-pollicis', 'third metacarpal; capitate and bases of metacarpals 2 and 3', '第 3 掌骨；头状骨和第 2、3 掌骨底', 'ulnar side of the base of the proximal phalanx of the thumb', '拇指近节指骨底尺侧'),
            ('abductor-digiti-minimi', 'pisiform and tendon of flexor carpi ulnaris', '豌豆骨和尺侧腕屈肌腱', 'ulnar side of the base of the proximal phalanx of the little finger', '小指近节指骨底尺侧'),
            ('flexor-digiti-minimi-brevis', 'hook of the hamate and flexor retinaculum', '钩骨钩和屈肌支持带', 'base of the proximal phalanx of the little finger', '小指近节指骨底'),
            ('opponens-digiti-minimi', 'hook of the hamate and flexor retinaculum', '钩骨钩和屈肌支持带', 'ulnar border of the fifth metacarpal', '第 5 掌骨尺侧缘')])
        f.save('鱼际肌小鱼际肌与拇收肌起点与止点')

    @fig('09')
    def lumbricals_interossei():
        f = Fig('09', 1900, 1290, 'Lumbricals, palmar interossei and dorsal interossei', '蚓状肌、骨间掌侧肌与骨间背侧肌')
        K = 5000
        def axis(st):
            a, b = along(st, MC[3], -0.1), along(st, 'Distal phalanx of third finger of hand', 1.1)
            f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="#777" stroke-width="1.4" stroke-dasharray="3 6" fill="none"/>')
        # lumbricals
        f.bi(330, 120, 'Lumbricals (palmar view)', '蚓状肌（掌侧面观）', 17, COLOR['lumbricals'], 'middle', '700')
        clip_begin(f, 40, 150, 590, 730)
        st = Stage.at(f, 'pal', 0.004, 0.065, 330, 500, K); L = st.L
        skeleton(st); st.muscle('fdp', op=0.55); st.muscle('lumbricals', op=0.9, outer=False)
        f.end()
        o = [st.P2(*p) for r in st.rings(MESH['lumbricals'][0]) for p in sorted(r, key=lambda q: q[1])[-2:]]
        i = [st.P2(*p) for r in st.rings(MESH['lumbricals'][0]) for p in sorted(r, key=lambda q: q[1])[:2]]
        for k in range(0, len(o), 2): area(f, o[k:k + 2], ORIGIN_C); area(f, i[k:k + 2], INSERT_C)
        tag(f, o[0][0] + 24, o[0][1] + 6, 'L', ORIGIN_C); tag(f, i[0][0] + 24, i[0][1] - 4, 'L', INSERT_C)
        label(f, 60, 965, 'Flexor digitorum profundus tendons', '指深屈肌腱', COLOR['flexor-digitorum-profundus'], 'start', 14, to=L(-0.004, 0.022))
        label(f, 360, 905, 'First and second: median nerve', '第 1、2 蚓状肌：正中神经', INK, 'start', 14, to=centroid(o[0:2] + i[0:2]))
        label(f, 60, 905, 'Third and fourth: ulnar nerve', '第 3、4 蚓状肌：尺神经', INK, 'start', 14, to=centroid(o[6:8] + i[6:8]))
        # palmar interossei (schematic bands: the model has only one of them)
        f.bi(950, 120, 'Palmar interossei (palmar view)', '骨间掌侧肌（掌侧面观）', 17, COLOR['palmar-interossei'], 'middle', '700')
        clip_begin(f, 660, 150, 590, 730)
        s2 = Stage.at(f, 'pal', 0.004, 0.065, 950, 500, K)
        skeleton(s2); axis(s2)
        f.end()
        col = COLOR['palmar-interossei']
        for mc, side in ((2, -1), (4, 1), (5, 1)):
            o2 = [along(s2, MC[mc], 0.22, side * 0.0045), along(s2, MC[mc], 0.72, side * 0.0045)]
            tip = along(s2, PP[mc], 0.12, side * 0.006)
            f.path(smooth_band(o2, [tip, tip]), col, 1.5, tint(col), op=0.85)
            area(f, o2, ORIGIN_C); area(f, [tip], INSERT_C)
            c = along(s2, PP[mc], 0.75, -side * 0.011); e = along(s2, PP[mc], 0.75, side * 0.007)
            arrow(f, [c, e], INK, 2.6)
        tag(f, *along(s2, MC[2], 0.45, -0.011), 'PI', ORIGIN_C); tag(f, *along(s2, PP[2], 0.12, -0.015), 'PI', INSERT_C)
        label(f, 680, 905, 'Axis of the hand: the middle finger', '手的中轴：中指', INK, 'start', 14, to=along(s2, PP[3], 0.5))
        label(f, 680, 965, 'Arrows: adduction toward the middle finger', '箭头：向中指内收', INK, 'start', 14)
        # dorsal interossei
        f.bi(1570, 120, 'Dorsal interossei (dorsal view)', '骨间背侧肌（背侧面观）', 17, COLOR['dorsal-interossei'], 'middle', '700')
        clip_begin(f, 1280, 150, 590, 730)
        s3 = Stage.at(f, 'dor', 0.004, 0.065, 1570, 500, K)
        skeleton(s3); s3.muscle('dorsal-interossei', op=0.85, outer=False); axis(s3)
        f.end()
        for fin, side in ((2, 1), (3, 1), (3, -1), (4, -1)):
            tip = along(s3, PP[fin], 0.12, side * 0.007)
            area(f, [tip], INSERT_C)
            c = along(s3, PP[fin], 0.75, side * 0.002); e = along(s3, PP[fin], 0.75, side * 0.017)
            arrow(f, [c, e], INK, 2.6)
        rings = s3.rings(MESH['dorsal-interossei'][0])
        for r in rings: area(f, [s3.P2(*p) for p in sorted(r, key=lambda q: q[1])[-3:]], ORIGIN_C)
        first = max(rings, key=lambda r: -sum(p[0] for p in r) / len(r))
        tag(f, *s3.P2(*centroid(sorted(first, key=lambda q: q[1])[-3:])), 'DI', ORIGIN_C)
        tag(f, *along(s3, PP[2], 0.12, 0.016), 'DI', INSERT_C)
        label(f, 1300, 905, 'First dorsal interosseous (largest)', '第 1 骨间背侧肌（最大）', COLOR['dorsal-interossei'], 'start', 14, to=s3.P2(*centroid(first)))
        label(f, 1300, 965, 'Arrows: abduction away from the middle finger', '箭头：离开中指外展', INK, 'start', 14)
        key_oi(f, 60, 1040)
        legend_oi(f, 40, 1105, [('lumbricals', 'tendons of flexor digitorum profundus in the palm', '手掌内的指深屈肌腱', 'radial side of the extensor expansion of each finger', '各指指背腱膜的桡侧')])
        legend_oi(f, 660, 1105, [('palmar-interossei', 'ulnar side of metacarpal 2; radial side of metacarpals 4 and 5', '第 2 掌骨尺侧；第 4、5 掌骨桡侧', 'same side of the proximal phalanx and extensor expansion', '本指同侧的近节指骨底和指背腱膜')])
        legend_oi(f, 1280, 1105, [('dorsal-interossei', 'facing sides of two neighbouring metacarpals (two heads)', '相邻两块掌骨的相对面（两个头）', 'proximal phalanx and extensor expansion of fingers 2, 3 and 4', '第 2、3、4 指的近节指骨底和指背腱膜')])
        f.save('蚓状肌与骨间肌起点与止点')

    @fig('10')
    def expansion_pulleys():
        f = Fig('10', 1900, 1000, 'Extensor expansion and flexor pulleys of a finger (schematic)', '手指的指背腱膜与屈肌腱滑车（示意）')
        f.bi(950, 120, 'Side view of one finger from the radial side; back of the finger at the top', '从桡侧看一个手指的侧面；指背在上', 16, INK, 'middle', '600')
        Y = 470
        def bone(x0, x1, h0, h1):
            d = (f'M{x0},{Y - h0} Q{(x0 + x1) / 2},{Y - min(h0, h1) + 10} {x1},{Y - h1} Q{x1 + 22},{Y} {x1},{Y + h1} '
                 f'Q{(x0 + x1) / 2},{Y + min(h0, h1) - 10} {x0},{Y + h0} Q{x0 - 22},{Y} {x0},{Y - h0} Z')
            f.path(d, BONE_E, 1.6, BONE)
        f.path(f'M120,{Y - 36} L470,{Y - 34} Q520,{Y - 46} 540,{Y} Q520,{Y + 46} 470,{Y + 34} L120,{Y + 36}', BONE_E, 1.6, BONE)
        bone(590, 960, 40, 34); bone(1030, 1290, 34, 28); bone(1350, 1560, 28, 18)
        ED, FDS, FDP, LU, IO = (COLOR[k] for k in ('extensor-digitorum', 'flexor-digitorum-superficialis', 'flexor-digitorum-profundus', 'lumbricals', 'dorsal-interossei'))
        # flexor tendons and pulleys
        strip(f, [(120, Y + 62), (560, Y + 66), (1000, Y + 58), (1340, Y + 44), (1380, Y + 28)], FDP, 9, 0.8)
        strip(f, [(120, Y + 48), (560, Y + 52), (900, Y + 50), (1040, Y + 34)], FDS, 9, 0.8)
        def pulley(x0, x1, name, cruc=False):
            if cruc:
                f.raw(f'<path d="M{x0},{Y + 32} L{x1},{Y + 78} M{x1},{Y + 32} L{x0},{Y + 78}" stroke="#6b6257" stroke-width="2.2" fill="none"/>')
            else:
                f.raw(f'<rect x="{x0}" y="{Y + 30}" width="{x1 - x0}" height="50" rx="10" fill="#8f8577" fill-opacity=".28" stroke="#6b6257" stroke-width="2"/>')
            f.text((x0 + x1) / 2, Y + 104, name, 14, INK, 'middle', '700')
        pulley(520, 600, 'A1'); pulley(650, 830, 'A2'); pulley(860, 900, 'C1', True); pulley(960, 1030, 'A3'); pulley(1060, 1090, 'C2', True)
        pulley(1120, 1220, 'A4'); pulley(1250, 1280, 'C3', True); pulley(1300, 1350, 'A5')
        # extensor apparatus
        strip(f, [(120, Y - 52), (540, Y - 62), (760, Y - 50), (1000, Y - 44), (1045, Y - 36)], ED, 9, 0.8)       # tendon and central slip
        strip(f, [(700, Y - 50), (880, Y - 22), (1000, Y - 8), (1150, Y - 20), (1320, Y - 36), (1372, Y - 30)], ED, 7, 0.65)  # lateral band, terminal tendon
        f.path(f'M520,{Y - 64} Q500,{Y} 528,{Y + 30} L560,{Y + 30} Q540,{Y} 562,{Y - 64} Z', ED, 1.4, tint(ED), op=0.7)  # sagittal band
        strip(f, [(200, Y + 6), (480, Y + 12), (640, Y - 6), (800, Y - 32)], IO, 8, 0.75)
        strip(f, [(330, Y + 62), (520, Y + 44), (700, Y + 6), (860, Y - 22)], LU, 7, 0.8)
        f.circle(548, Y + 22, 7, '#444', '#fff', 2)
        label(f, 150, 250, 'Extensor digitorum tendon', '指伸肌腱', ED, 'start', 14, to=(200, Y - 54))
        label(f, 430, 250, 'Sagittal band (holds the tendon over the knuckle)', '矢状束（把肌腱固定在指节正中）', ED, 'start', 14, to=(540, Y - 40))
        label(f, 860, 250, 'Central slip to the middle phalanx', '中央束，止于中节指骨底', ED, 'start', 14, to=(1020, Y - 42))
        label(f, 1180, 250, 'Lateral band', '侧束', ED, 'start', 14, to=(1150, Y - 20))
        label(f, 1400, 250, 'Terminal tendon to the distal phalanx', '终末腱，止于远节指骨底', ED, 'start', 14, to=(1360, Y - 32))
        label(f, 240, 330, 'Interosseous (behind the ligament)', '骨间肌（在韧带后方）', IO, 'start', 14, to=(420, Y + 10))
        label(f, 150, 660, 'Lumbrical (in front of the ligament)', '蚓状肌（起自指深屈肌腱，在韧带前方）', LU, 'start', 14, to=(430, Y + 52))
        label(f, 150, 730, 'Deep transverse metacarpal ligament (cut end)', '掌骨深横韧带（断面）', INK, 'start', 14, to=(548, Y + 22))
        label(f, 760, 660, 'Flexor digitorum superficialis: to the middle phalanx', '指浅屈肌腱：止于中节指骨底', FDS, 'start', 14, to=(1020, Y + 40))
        label(f, 1260, 660, 'Flexor digitorum profundus: to the distal phalanx', '指深屈肌腱：止于远节指骨底', FDP, 'start', 14, to=(1360, Y + 38))
        label(f, 760, 730, 'A1 to A5: annular pulleys. A2 and A4 prevent bowstringing', 'A1～A5：环形滑车。A2 和 A4 防止肌腱弓弦样弹起', INK, 'start', 14)
        label(f, 1260, 730, 'C1 to C3: cruciate pulleys', 'C1～C3：交叉滑车', INK, 'start', 14)
        for x, dy, en, zh in ((300, -20, 'Metacarpal', '掌骨'), (890, 12, 'Proximal phalanx', '近节指骨'), (1160, 2, 'Middle phalanx', '中节指骨'), (1455, -4, 'Distal phalanx', '远节指骨')):
            f.bi(x, Y + dy, en, zh, 13, '#6b6257', 'middle', '600'); TEXTS.setdefault(f.n, []).append((en, zh))
        y = card(f, 60, 810, 870, 'The interossei and lumbricals pass in front of the axis of the knuckle joint and then join the lateral bands behind the two finger joints. That is why they flex the first joint and extend the other two.', '骨间肌和蚓状肌从掌指关节轴的前方经过，再并入两个指间关节背侧的侧束，所以它们屈第一个关节、伸后两个关节。', INK, 13)
        card(f, 970, 810, 870, 'Mallet finger: the terminal tendon tears. Boutonnière: the central slip tears and the lateral bands slip forward. Trigger finger: the flexor tendon catches at A1.', '锤状指：终末腱撕裂。纽扣畸形：中央束撕裂，侧束滑向掌侧。扳机指：屈肌腱卡在 A1。', INK, 13)
        f.save('指背腱膜与屈肌腱滑车')
