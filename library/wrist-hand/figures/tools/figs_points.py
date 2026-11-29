"""Figure 18: the ten acupoints of the chapter on the bones and tendons of the wrist and hand (AN-21)."""
from handfig import *  # noqa: F401,F403
from figs_hand import MC


def rr(st, name, u, tol=0.004):
    """Radial coordinate (metres) of a structure's outline at the level u, in the palmar or dorsal view."""
    ring = max(st.rings(name), key=len)
    pts = [p for p in ring if abs(-p[1] - u) < tol] or [min(ring, key=lambda p: abs(-p[1] - u))]
    x = sum(p[0] for p in pts) / len(pts)
    return x if st.view == 'pal' else -x


def register(fig):

    @fig('18')
    def points():
        f = Fig('18', 1900, 1080, 'Acupoints of the wrist and hand', '腕和手的穴位')
        K, UC, RED_ = 4000, -0.015, '#a3271a'   # UC: level of the wrist crease
        f.bi(620, 120, 'Palmar view', '掌侧面观', 17, INK, 'middle', '700')
        clip_begin(f, 400, 150, 440, 760)
        st = Stage.at(f, 'pal', 0.004, 0.0, 620, 610, K); L = st.L
        skeleton(st)
        st.muscle('fcu', op=0.7); st.muscle('pl', op=0.45); st.muscle('fcr', op=0.7)
        st.cord('Radial artery', ARTERY, 2.4, op=0.8)
        f.end()
        fcr, pl, fcu = (lambda u: rr(st, MESH['fcr'][0], u)), (lambda u: rr(st, MESH['pl'][0], u)), (lambda u: rr(st, MESH['fcu'][0], u))
        P = {'PC6': L((fcr(-0.057) + pl(-0.057)) / 2, UC - 0.042), 'PC7': L((fcr(-0.03) + pl(-0.03)) / 2, UC),
             'LU9': (cpoint(st, 'Radial artery', UC)[0], L(0, UC)[1]), 'HT7': L(fcu(-0.02) + 0.007, UC), 'PC8': L(0.006, 0.062)}
        for c, p in P.items(): f.circle(p[0], p[1], 7, '#c0392b', '#fff', 2)
        autocol(f, 390, [('HT7 Shenmen', 'HT7 神门', P['HT7'], RED_), ('PC6 Neiguan', 'PC6 内关', P['PC6'], RED_),
                         ('Palmaris longus', '掌长肌腱', L(pl(-0.04), -0.04), COLOR['palmaris-longus']),
                         ('Flexor carpi ulnaris', '尺侧腕屈肌腱', L(fcu(-0.068), -0.068), COLOR['flexor-carpi-ulnaris'])], 56, 'end', 14)
        autocol(f, 850, [('PC8 Laogong', 'PC8 劳宫', P['PC8'], RED_), ('LU9 Taiyuan', 'LU9 太渊', P['LU9'], RED_), ('PC7 Daling', 'PC7 大陵', P['PC7'], RED_),
                         ('Flexor carpi radialis', '桡侧腕屈肌腱', L(fcr(-0.05), -0.05), COLOR['flexor-carpi-radialis']),
                         ('Radial artery', '桡动脉', cpoint(st, 'Radial artery', -0.066), ARTERY)], 56, 'start', 14)
        # dorsal view
        f.bi(1440, 120, 'Dorsal view', '背侧面观', 17, INK, 'middle', '700')
        clip_begin(f, 1220, 150, 440, 760)
        s2 = Stage.at(f, 'dor', 0.004, 0.0, 1440, 610, K); L2 = s2.L
        skeleton(s2)
        for k in ('ed', 'epl', 'epb'): s2.muscle(k, op=0.6)
        f.end()
        ed, epl, epb = (lambda u: rr(s2, MESH['ed'][0], u)), (lambda u: rr(s2, MESH['epl'][0], u)), (lambda u: rr(s2, MESH['epb'][0], u))
        Q = {'LI4': along(s2, MC[2], 0.5, 0.011), 'LI5': L2((epl(-0.012) + epb(-0.012)) / 2, -0.012), 'TE4': L2(ed(-0.02) - 0.011, UC),
             'TE5': L2((rr(s2, 'Radius', UC - 0.042) + rr(s2, 'Ulna', UC - 0.042)) / 2, UC - 0.042), 'SI3': along(s2, MC[5], 0.86, -0.009)}
        for c, p in Q.items(): f.circle(p[0], p[1], 7, '#c0392b', '#fff', 2)
        autocol(f, 1210, [('LI4 Hegu', 'LI4 合谷', Q['LI4'], RED_), ('LI5 Yangxi', 'LI5 阳溪', Q['LI5'], RED_),
                          ('Extensor pollicis longus', '拇长伸肌腱', L2(epl(-0.04), -0.04), COLOR['extensor-pollicis-longus']),
                          ('Extensor pollicis brevis', '拇短伸肌腱', L2(epb(-0.055), -0.055), COLOR['extensor-pollicis-brevis'])], 56, 'end', 14)
        autocol(f, 1670, [('SI3 Houxi', 'SI3 后溪', Q['SI3'], RED_), ('TE4 Yangchi', 'TE4 阳池', Q['TE4'], RED_), ('TE5 Waiguan', 'TE5 外关', Q['TE5'], RED_),
                          ('Extensor digitorum', '指伸肌腱', L2(ed(-0.07), -0.07), COLOR['extensor-digitorum'])], 56, 'start', 14)
        f.bi(950, 990, 'Red dots are surface positions for learning only; they do not show needle depth, direction or path.', '红点只表示体表位置，仅作学习参照，不表示进针深度、方向或路径。', 13, '#a3271a', 'middle', '600')
        f.save('腕和手的穴位')
