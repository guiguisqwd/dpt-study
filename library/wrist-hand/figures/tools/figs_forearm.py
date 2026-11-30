"""Figures 04-07: forearm muscles that cross the wrist, with origins and insertions.
The limb lies on its side (elbow left, fingers right). O/I label texts are the short figure labels; content.json diagram
labels repeat them (figure-labels.json)."""
from handfig import *  # noqa: F401,F403


def limb(f, view, y, scale=3500, x0=110, u0=-0.305, rot=True, a=0.0, skip=()):
    st = Stage.at(f, view, a, u0, x0, y, scale, rot)
    skeleton(st, skip=skip)
    return st


def marks(f, st, keys, ins=None, **kw):
    for k in keys:
        o, i = ends(st, k, **kw.get(k, {}))
        if ins and k in ins:
            area(f, o, ORIGIN_C)
            for p in ins[k]: area(f, [p], INSERT_C)
            tag(f, *free_spot(f, centroid(o)), LETTER[MID[k]], ORIGIN_C)
            tag(f, *free_spot(f, (ins[k][0][0] + 30, ins[k][0][1] - 22)), LETTER[MID[k]], INSERT_C)
        else:
            oi(f, o, i, LETTER[MID[k]], LETTER[MID[k]], line=False)


def pt(st, name): return st.P(C(name))


def register(fig):

    @fig('04')
    def superficial_flexors():
        f = Fig('04', 1900, 1010, 'Flexor carpi radialis, palmaris longus and flexor carpi ulnaris', '桡侧腕屈肌、掌长肌与尺侧腕屈肌')
        f.bi(950, 118, 'Right forearm and hand, palmar view; elbow on the left, thumb at the bottom', '右前臂和手，掌侧面观；肘在左，拇指在下', 16, INK, 'middle', '600')
        clip_begin(f, 60, 190, 1780, 440)
        st = limb(f, 'pal', 400); L = st.L
        for k in ('fcu', 'pl', 'fcr'): st.muscle(k, op=0.8)
        f.end()
        marks(f, st, ('fcr', 'pl', 'fcu'))
        label(f, 90, 178, 'Medial epicondyle of the humerus', '肱骨内上髁', INK, 'start', 14, to=L(-0.040, -0.283))
        label(f, 1010, 178, 'Pisiform', '豌豆骨', INK, 'start', 14, to=pt(st, 'Pisiform bone'))
        label(f, 1330, 178, 'Palmar aponeurosis', '掌腱膜', COLOR['palmaris-longus'], 'start', 14, to=L(-0.012, 0.045))
        label(f, 480, 640, 'Radius', '桡骨', INK, 'start', 14, to=L(0.017, -0.16))
        label(f, 830, 640, 'Flexor retinaculum (palmaris longus crosses in front of it)', '屈肌支持带（掌长肌腱从它前面经过）', INK, 'start', 14, to=L(0.004, 0.004))
        label(f, 1420, 640, 'Base of the second metacarpal', '第 2 掌骨底', INK, 'start', 14, to=L(0.013, 0.021))
        key_oi(f, 60, 725)
        legend_oi(f, 40, 790, [('flexor-carpi-radialis', 'medial epicondyle of the humerus (common flexor tendon)', '肱骨内上髁（屈肌总腱）', 'bases of the second and third metacarpals', '第 2、3 掌骨底')])
        legend_oi(f, 650, 790, [('palmaris-longus', 'medial epicondyle of the humerus (common flexor tendon)', '肱骨内上髁（屈肌总腱）', 'flexor retinaculum and palmar aponeurosis', '屈肌支持带和掌腱膜')])
        legend_oi(f, 1260, 790, [('flexor-carpi-ulnaris', 'medial epicondyle; olecranon and posterior border of the ulna', '肱骨内上髁；鹰嘴和尺骨后缘', 'pisiform, hook of the hamate and base of the fifth metacarpal', '豌豆骨、钩骨钩和第 5 掌骨底')])
        f.save('浅层前臂屈肌起点与止点')

    @fig('05')
    def digital_flexors():
        f = Fig('05', 1900, 1420, 'Flexor digitorum superficialis, flexor digitorum profundus and flexor pollicis longus', '指浅屈肌、指深屈肌与拇长屈肌')
        f.bi(950, 118, 'Right forearm and hand, palmar view; elbow on the left, thumb at the bottom', '右前臂和手，掌侧面观；肘在左，拇指在下', 16, INK, 'middle', '600')
        f.bi(80, 180, 'Intermediate layer', '中间层', 17, COLOR['flexor-digitorum-superficialis'], 'start', '700')
        clip_begin(f, 60, 200, 1780, 420)
        st = limb(f, 'pal', 400); L = st.L
        st.muscle('fds', op=0.8)
        f.end()
        marks(f, st, ('fds',), ins={'fds': fpts(st, 'Middle', 0.12)})
        label(f, 300, 178, 'Humero-ulnar head', '肱尺头', COLOR['flexor-digitorum-superficialis'], 'start', 14, to=L(-0.030, -0.24))
        label(f, 620, 178, 'Radial head', '桡头', COLOR['flexor-digitorum-superficialis'], 'start', 14, to=L(0.008, -0.17))
        label(f, 900, 178, 'Four tendons pass through the carpal tunnel', '四条肌腱穿过腕管', INK, 'start', 14, to=L(-0.002, 0.0))
        label(f, 1380, 178, 'Middle phalanges', '中节指骨', INK, 'start', 14, to=L(-0.002, 0.118))
        f.bi(80, 690, 'Deep layer', '深层', 17, COLOR['flexor-digitorum-profundus'], 'start', '700')
        clip_begin(f, 60, 700, 1780, 420)
        st = limb(f, 'pal', 900); L = st.L
        st.muscle('fdp', op=0.8); st.muscle('fpl', op=0.8)
        f.end()
        marks(f, st, ('fdp', 'fpl'), ins={'fdp': fpts(st, 'Distal', 0.15)})
        label(f, 420, 680, 'Ulna', '尺骨', INK, 'start', 14, to=L(-0.022, -0.23))
        label(f, 1080, 680, 'Lumbricals arise from these tendons in the palm', '蚓状肌在手掌内起自这些肌腱', INK, 'start', 14, to=L(-0.004, 0.035))
        label(f, 1560, 680, 'Distal phalanges', '远节指骨', INK, 'start', 14, to=L(-0.004, 0.142))
        label(f, 420, 1120, 'Radius', '桡骨', INK, 'start', 14, to=L(0.020, -0.20))
        label(f, 900, 1120, 'Flexor pollicis longus tendon in the carpal tunnel', '腕管内的拇长屈肌腱', COLOR['flexor-pollicis-longus'], 'start', 14, to=L(0.012, 0.0))
        label(f, 1460, 1120, 'Distal phalanx of the thumb', '拇指远节指骨', INK, 'start', 14, to=L(0.049, 0.070))
        key_oi(f, 60, 1195)
        legend_oi(f, 40, 1255, [('flexor-digitorum-superficialis', 'medial epicondyle, coronoid process and anterior border of the radius', '肱骨内上髁、尺骨冠突和桡骨前缘', 'bases of the middle phalanges of the four fingers', '四指中节指骨底')])
        legend_oi(f, 680, 1255, [('flexor-digitorum-profundus', 'anterior surface of the ulna and interosseous membrane', '尺骨前面和骨间膜', 'bases of the distal phalanges of the four fingers', '四指远节指骨底')])
        legend_oi(f, 1290, 1255, [('flexor-pollicis-longus', 'anterior surface of the radius and interosseous membrane', '桡骨前面和骨间膜', 'base of the distal phalanx of the thumb', '拇指远节指骨底')])
        f.save('屈指长肌起点与止点')

    @fig('06')
    def superficial_extensors():
        f = Fig('06', 1900, 1130, 'Superficial extensors of the forearm (dorsal view)', '前臂浅层伸肌（背侧面观）')
        f.bi(950, 118, 'Right forearm and hand, dorsal view; elbow on the left, thumb at the top', '右前臂和手，背侧面观；肘在左，拇指在上', 16, INK, 'middle', '600')
        clip_begin(f, 60, 190, 1780, 440)
        st = limb(f, 'dor', 420, u0=-0.335, scale=3450); L = st.L
        for k in ('ecrb', 'ecrl', 'ecu', 'edm', 'ed'): st.muscle(k, op=0.8)
        f.end()
        marks(f, st, ('ecrl', 'ecrb', 'ed', 'edm', 'ecu'), ins={'ed': fpts(st, 'Proximal', 0.5)})
        label(f, 90, 178, 'Lateral supracondylar ridge', '外侧髁上嵴', INK, 'start', 14, to=centroid(ends(st, 'ecrl')[0]))
        label(f, 520, 178, 'Radius', '桡骨', INK, 'start', 14, to=L(0.022, -0.10))
        label(f, 900, 178, 'Dorsal tubercle of the radius', '桡骨背结节', INK, 'start', 14, to=L(0.008, -0.022))
        label(f, 1300, 178, 'Bases of the second and third metacarpals', '第 2、3 掌骨底', INK, 'start', 14, to=L(0.008, 0.012))
        label(f, 90, 650, 'Lateral epicondyle (common extensor tendon)', '外上髁（伸肌总腱）', INK, 'start', 14, to=centroid(ends(st, 'ed')[0]))
        label(f, 640, 650, 'Ulna', '尺骨', INK, 'start', 14, to=L(-0.020, -0.12))
        label(f, 900, 650, 'Head of the ulna', '尺骨头', INK, 'start', 14, to=L(-0.016, -0.025))
        label(f, 1220, 650, 'Base of the fifth metacarpal', '第 5 掌骨底', INK, 'start', 14, to=L(-0.030, 0.010))
        key_oi(f, 60, 735)
        legend_oi(f, 40, 800, [('extensor-carpi-radialis-longus', 'lateral supracondylar ridge of the humerus', '肱骨外侧髁上嵴', 'base of the second metacarpal', '第 2 掌骨底'),
                               ('extensor-digiti-minimi', 'lateral epicondyle (common extensor tendon)', '外上髁（伸肌总腱）', 'extensor expansion of the little finger', '小指指背腱膜')])
        legend_oi(f, 660, 800, [('extensor-carpi-radialis-brevis', 'lateral epicondyle (common extensor tendon)', '外上髁（伸肌总腱）', 'base of the third metacarpal', '第 3 掌骨底'),
                                ('extensor-carpi-ulnaris', 'lateral epicondyle and posterior border of the ulna', '外上髁和尺骨后缘', 'base of the fifth metacarpal', '第 5 掌骨底')])
        legend_oi(f, 1280, 800, [('extensor-digitorum', 'lateral epicondyle (common extensor tendon)', '外上髁（伸肌总腱）', 'extensor expansions of the four fingers', '四指的指背腱膜')])
        f.save('浅层前臂伸肌起点与止点')

    @fig('07')
    def deep_extensors():
        f = Fig('07', 1900, 1330, 'Deep extensors of the forearm and the anatomical snuffbox', '前臂深层伸肌与解剖学鼻烟窝')
        f.bi(950, 118, 'Right forearm and hand, dorsal view; elbow on the left, thumb at the top', '右前臂和手，背侧面观；肘在左，拇指在上', 16, INK, 'middle', '600')
        clip_begin(f, 60, 190, 1780, 440)
        st = limb(f, 'dor', 440); L = st.L
        for k in ('ei', 'epl', 'apl', 'epb'): st.muscle(k, op=0.8)
        f.end()
        marks(f, st, ('apl', 'epb', 'epl', 'ei'))
        label(f, 420, 178, 'Radius', '桡骨', INK, 'start', 14, to=L(0.022, -0.16))
        label(f, 760, 178, 'These three muscles emerge between the wrist and finger extensors', '这三块肌从腕伸肌与指伸肌之间浅出', INK, 'start', 14, to=L(0.024, -0.060))
        label(f, 1420, 178, 'Base of the first metacarpal', '第 1 掌骨底', INK, 'start', 14, to=L(0.030, 0.006))
        label(f, 420, 650, 'Ulna', '尺骨', INK, 'start', 14, to=L(-0.020, -0.16))
        label(f, 760, 650, 'Interosseous membrane', '骨间膜', INK, 'start', 14, to=L(0.002, -0.13))
        label(f, 1180, 650, 'Dorsal tubercle: pulley of extensor pollicis longus', '桡骨背结节：拇长伸肌腱的滑轮', INK, 'start', 14, to=L(0.008, -0.022))
        # snuffbox inset
        f.box(60, 730, 700, 540, INK, '#fffdf8')
        f.bi(80, 762, 'Anatomical snuffbox (dorsal view, thumb side)', '解剖学鼻烟窝（背侧面观，拇指一侧）', 15, INK, 'start', '700')
        clip_begin(f, 300, 800, 458, 400)
        s2 = Stage.at(f, 'dor', 0.026, 0.004, 520, 1010, 6000)
        skeleton(s2)
        for k in ('epl', 'apl', 'epb'): s2.muscle(k, op=0.8)
        s2.cord('Radial artery', ARTERY, 3.2); s2.cord('Superficial branch of radial nerve', NERVE, 3.0)
        f.end()
        label(f, 80, 840, 'EPL tendon: ulnar border', '拇长伸肌腱：尺侧界', COLOR['extensor-pollicis-longus'], 'start', 13, to=cross(s2, 'Extensor pollicis longus', 0.012))
        label(f, 80, 905, 'EPB and APL tendons:', '拇短伸肌腱和拇长展肌腱：', COLOR['extensor-pollicis-brevis'], 'start', 13, to=cross(s2, 'Extensor pollicis brevis', 0.006))
        label(f, 80, 945, 'radial border', '桡侧界', COLOR['extensor-pollicis-brevis'], 'start', 13)
        label(f, 80, 1010, 'Scaphoid and trapezium: floor', '手舟骨和大多角骨：底', INK, 'start', 13, to=s2.P(C('Scaphoid bone')))
        label(f, 80, 1075, 'Radial styloid process', '桡骨茎突', INK, 'start', 13, to=s2.L(0.024, -0.022))
        label(f, 80, 1140, 'Radial artery', '桡动脉', ARTERY, 'start', 13, to=cpoint(s2, 'Radial artery', -0.012))
        label(f, 80, 1225, 'Gold line: superficial branch of the radial nerve', '金色线：桡神经浅支', shade(NERVE), 'start', 13)
        key_oi(f, 820, 760)
        legend_oi(f, 800, 830, [('abductor-pollicis-longus', 'posterior radius, ulna and interosseous membrane', '桡骨、尺骨后面和骨间膜', 'base of the first metacarpal', '第 1 掌骨底'),
                                ('extensor-pollicis-brevis', 'posterior radius and interosseous membrane', '桡骨后面和骨间膜', 'base of the proximal phalanx of the thumb', '拇指近节指骨底')])
        legend_oi(f, 1360, 830, [('extensor-pollicis-longus', 'posterior ulna and interosseous membrane', '尺骨后面和骨间膜', 'base of the distal phalanx of the thumb', '拇指远节指骨底'),
                                 ('extensor-indicis', 'posterior ulna and interosseous membrane', '尺骨后面和骨间膜', 'extensor expansion of the index finger', '示指指背腱膜')])
        f.save('深层前臂伸肌与鼻烟窝')
