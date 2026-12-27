"""Figures 10-13: the three posterior gaps, the cubital fossa and forearm strands, the wrist tunnels and the palmar arches."""
from nvfig import *  # noqa: F401,F403

BACK = '#6b4a08'


def register(fig):

    @fig('10')
    def gaps():
        f = new('10')
        clip_begin(f, 285, 120, 570, 1130)
        st = Stage(f, 'post', 0.152, -1.315, 565, 640, 3300)
        limb(st, scapula=True, forearm=False, op=0.9)
        st.muscle('teres-major', op=0.6); st.muscle('teres-minor', op=0.6); st.muscle('triceps-long', op=0.55, col=COLOR['triceps-brachii']); st.muscle('triceps-lateral', op=0.4, col='#7fa89a')
        vessels(st, ['Posterior circumflex humeral artery', 'Circumflex scapular artery', 'Deep brachial artery'], ARTERY, 3.2)
        vessels(st, ['Axillary nerve', 'Radial nerve'], NERVE, 3.6)
        f.end()
        P = st.P
        sp = {1: P([-0.163, 1.355, 0]), 2: P([-0.143, 1.349, 0]), 3: P([-0.178, 1.285, 0])}
        for k, p in sp.items():
            f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="26" ry="20" fill="#fff" fill-opacity=".55" stroke="{INK}" stroke-width="1.6" stroke-dasharray="5 4"/>')
            num(f, p, k, GOLD)
        spread(f, 40, [(('Teres minor', COLOR['teres-minor']), '小圆肌', mid(st, 'Teres minor muscle')), (('Circumflex scapular artery', ARTERY), '旋肩胛动脉', on(st, 'Circumflex scapular artery', 0.6)),
                       (('Teres major', COLOR['teres-major']), '大圆肌', mid(st, 'Teres major muscle')), (('Long head of triceps brachii', COLOR['triceps-brachii']), '肱三头肌长头', P([-0.158, 1.27, 0]))], 100, 300, 1150, size=13)
        spread(f, 870, [(('Axillary nerve', NERVE), '腋神经', on(st, 'Axillary nerve', 0.95)), (('Posterior circumflex humeral artery', ARTERY), '旋肱后动脉', on(st, 'Posterior circumflex humeral artery', 0.9)),
                        ('Surgical neck of the humerus', '肱骨外科颈', P([-0.178, 1.352, 0])), (('Radial nerve', NERVE), '桡神经', on(st, 'Radial nerve', 0.55)),
                        (('Profunda brachii artery', ARTERY), '肱深动脉', on(st, 'Deep brachial artery', 0.7)), (('Lateral head of triceps brachii', '#5f8f7f'), '肱三头肌外侧头', P([-0.212, 1.27, 0]))], 90, 300, 1150, size=13)
        steps_card(f, 1160, 140, 700, 'Three gaps, three bundles', '三个间隙，三组内容', GOLD, [
            ('Quadrangular space: teres minor above, teres major below, long head of triceps brachii medially, surgical neck of the humerus laterally. Axillary nerve; posterior circumflex humeral artery and vein.',
             '四边孔：上为小圆肌，下为大圆肌，内侧为肱三头肌长头，外侧为肱骨外科颈。通过腋神经和旋肱后动、静脉。'),
            ('Triangular space: teres minor above, teres major below, long head of triceps brachii laterally. Circumflex scapular artery and vein; no nerve.',
             '三边孔：上为小圆肌，下为大圆肌，外侧为肱三头肌长头。通过旋肩胛动、静脉，没有神经。'),
            ('Triangular interval: teres major above, long head of triceps brachii medially, humerus and lateral head of triceps brachii laterally. Radial nerve; profunda brachii artery.',
             '肱三头肌间隙：上为大圆肌，内侧为肱三头肌长头，外侧为肱骨和肱三头肌外侧头。通过桡神经和肱深动脉。')])
        done(f)

    @fig('11')
    def fossa():
        f = new('11')
        clip_begin(f, 285, 120, 570, 1130)
        st = Stage(f, 'ant', -0.238, -0.995, 565, 690, 3300)
        limb(st, hand=True, op=0.9)
        st.muscle('brachioradialis', op=0.35); st.muscle('pronator-teres', op=0.4)
        P = st.P
        f.raw('<path d="M%.1f,%.1f L%.1f,%.1f" stroke="#9a8f78" stroke-width="12" stroke-linecap="round" opacity=".75"/>' % (*P([-0.223, 1.16, 0]), *P(PT['Radial tuberosity'])))  # biceps tendon (hand-drawn)
        vessels(st, ['Brachial artery', 'Radial artery', 'Ulnar artery'], ARTERY, 4.2)
        st.cord('Median nerve', NERVE, 3.6); st.cord('Anterior interosseous nerve of forearm', NERVE, 2.6, dash='8 5')
        st.cord('Ulnar nerve', N2, 3.6)
        st.cord('Radial nerve', BACK, 3.4); st.cord('Superficial branch of radial nerve', BACK, 2.8, splines=[0]); st.cord('Deep branch of radial nerve', BACK, 2.6, dash='8 5')
        f.end()
        spread(f, 40, [(('Radial nerve', BACK), '桡神经', on(st, 'Radial nerve', 0.92)), ('Biceps tendon', '肱二头肌腱', P([-0.232, 1.11, 0])), (('Brachioradialis', COLOR['brachioradialis']), '肱桡肌', P([-0.268, 1.04, 0])),
                       (('Superficial branch of the radial nerve', BACK), '桡神经浅支', on(st, 'Superficial branch of radial nerve', 0.5)), (('Radial artery', ARTERY), '桡动脉', on(st, 'Radial artery', 0.7)),
                       ('Anatomical snuffbox', '鼻烟窝', on(st, 'Radial artery', 0.97))], 90, 250, 1150, size=13)
        spread(f, 870, [(('Brachial artery', ARTERY), '肱动脉', on(st, 'Brachial artery', 0.9)), (('Median nerve', NERVE), '正中神经', on(st, 'Median nerve', 0.42)), (('Pronator teres', COLOR['pronator-teres']), '旋前圆肌', P([-0.215, 1.06, 0])),
                        (('Anterior interosseous nerve', NERVE), '骨间前神经', on(st, 'Anterior interosseous nerve of forearm', 0.6)), (('Ulnar artery', ARTERY), '尺动脉', on(st, 'Ulnar artery', 0.55)),
                        (('Ulnar nerve', N2), '尺神经', on(st, 'Ulnar nerve', 0.8)), ('Pisiform', '豌豆骨', P([-0.244, 0.846, 0]))], 90, 250, 1150, size=13)
        y = steps_card(f, 1160, 140, 700, 'Cubital fossa, from lateral to medial', '肘窝内容，从外侧到内侧', GOLD, [
            ('Radial nerve, under the edge of brachioradialis.', '桡神经，在肱桡肌边缘深面。'), ('Biceps tendon.', '肱二头肌腱。'),
            ('Brachial artery, which divides at the neck of the radius.', '肱动脉，在桡骨颈平面分叉。'), ('Median nerve.', '正中神经。')])
        steps_card(f, 1160, y + 6, 700, 'Four strands in the forearm', '前臂的四股', ARTERY, [
            ('Radial artery: under brachioradialis, then lateral to the flexor carpi radialis tendon.', '桡动脉：在肱桡肌深面，到腕部位于桡侧腕屈肌腱外侧。'),
            ('Median nerve: between flexor digitorum superficialis and flexor digitorum profundus, into the carpal tunnel.', '正中神经：在指浅屈肌和指深屈肌之间，进入腕管。'),
            ('Ulnar nerve and ulnar artery: under flexor carpi ulnaris, into the ulnar canal.', '尺神经和尺动脉：在尺侧腕屈肌深面，进入腕尺管。'),
            ('Anterior interosseous nerve and artery: between flexor pollicis longus and flexor digitorum profundus.', '骨间前神经和动脉：在拇长屈肌和指深屈肌之间。')])
        done(f)

    @fig('12')
    def tunnels():
        f = new('12', 2200)
        def blob(cx, cy, rx, ry, en=None, zh=None, dy=0):
            f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.8"/>')
        ox, oy = 330, 250
        f.raw(f'<path d="M{ox + 40},{oy + 150} C{ox + 250},{oy + 60} {ox + 750},{oy + 60} {ox + 960},{oy + 130}" fill="none" stroke="{SKIN}" stroke-width="5" stroke-linecap="round"/>')
        # carpal arch
        blob(ox + 500, oy + 520, 330, 75)                      # floor: carpal bones
        blob(ox + 190, oy + 400, 75, 120); blob(ox + 250, oy + 300, 50, 38)   # scaphoid and trapezium with their tubercles
        blob(ox + 810, oy + 420, 70, 110); blob(ox + 770, oy + 300, 30, 48)   # hamate and its hook
        blob(ox + 890, oy + 270, 46, 40)                       # pisiform
        # flexor retinaculum
        f.raw(f'<path d="M{ox + 262},{oy + 272} C{ox + 420},{oy + 240} {ox + 620},{oy + 240} {ox + 770},{oy + 262}" fill="none" stroke="{LIG}" stroke-width="20" stroke-linecap="round"/>')
        f.raw(f'<path d="M{ox + 770},{oy + 262} L{ox + 862},{oy + 262}" fill="none" stroke="{LIG}" stroke-width="12" stroke-linecap="round" opacity=".8"/>')
        # palmar carpal ligament (roof of the ulnar canal) and palmaris brevis
        f.raw(f'<path d="M{ox + 700},{oy + 238} C{ox + 760},{oy + 200} {ox + 830},{oy + 196} {ox + 880},{oy + 232}" fill="none" stroke="{LIG}" stroke-width="5" stroke-dasharray="9 5"/>')
        pb = COLOR['palmaris-brevis']
        f.raw(f'<path d="M{ox + 700},{oy + 205} C{ox + 780},{oy + 165} {ox + 860},{oy + 165} {ox + 935},{oy + 200}" fill="none" stroke="{pb}" stroke-width="12" stroke-linecap="round" opacity=".8"/>')
        # contents of the carpal tunnel
        ten = '#d8cfbd'
        def tendon(cx, cy, r=24): f.circle(cx, cy, r, ten, '#8d8676', 1.6)
        fds = [(ox + 430 + 80 * k, oy + 318) for k in range(4)]; fdp = [(ox + 430 + 80 * k, oy + 392) for k in range(4)]
        for p in fds + fdp: tendon(*p)
        fpl = (ox + 335, oy + 380); tendon(*fpl)
        med = (ox + 350, oy + 305)
        f.raw(f'<ellipse cx="{med[0]}" cy="{med[1]}" rx="30" ry="17" fill="{NERVE}" stroke="#fff" stroke-width="2"/>')
        fcr = (ox + 222, oy + 255); tendon(*fcr, 15)
        ua, un = (ox + 795, oy + 228), (ox + 845, oy + 232)
        f.circle(*ua, 15, ARTERY, '#fff', 2); f.raw(f'<ellipse cx="{un[0]}" cy="{un[1]}" rx="18" ry="13" fill="{N2}" stroke="#fff" stroke-width="2"/>')
        pc = (ox + 420, oy + 215); f.circle(*pc, 7, NERVE, '#fff', 1.5)
        f.bi(ox + 60, oy + 70, 'Lateral (thumb side)', '外侧（拇指侧）', 14, INK, 'start'); f.bi(ox + 950, oy + 70, 'Medial (little-finger side)', '内侧（小指侧）', 14, INK, 'end')
        f.bi(ox + 500, oy + 40, 'Palmar', '掌侧', 14, INK, 'middle'); f.bi(ox + 500, oy + 650, 'Dorsal', '背侧', 14, INK, 'middle')
        label(f, ox + 500, oy + 470, 'Carpal bones', '腕骨', INK, 'middle', 14, to=None)
        label(f, ox + 590, oy + 345, 'Flexor digitorum superficialis (4)', '指浅屈肌腱（4 条）', INK, 'middle', 12)
        label(f, ox + 590, oy + 432, 'Flexor digitorum profundus (4)', '指深屈肌腱（4 条）', INK, 'middle', 12)
        spread(f, 40, [(('Palmar cutaneous branch of the median nerve', NERVE), '正中神经掌皮支', pc), ('Flexor carpi radialis tendon', '桡侧腕屈肌腱', fcr), (('Median nerve', NERVE), '正中神经', med),
                       ('Tubercles of the scaphoid and trapezium', '舟骨结节和大多角骨结节', (ox + 215, oy + 310)), ('Flexor pollicis longus tendon', '拇长屈肌腱', fpl)], 84, oy + 130, oy + 640, size=13)
        spread(f, ox + 1010, [(('Palmaris brevis', pb), '掌短肌', (ox + 900, oy + 184)), (('Palmar carpal ligament', LIG), '腕掌侧韧带', (ox + 868, oy + 222)), (('Ulnar nerve', N2), '尺神经', un),
                              ('Pisiform', '豌豆骨', (ox + 925, oy + 275)), ('Hook of the hamate', '钩骨钩', (ox + 790, oy + 320))], 84, oy + 130, oy + 640, size=13)
        label(f, ox + 640, oy + 150, 'Ulnar artery', '尺动脉', ARTERY, 'middle', 13, to=ua)
        label(f, ox + 480, oy + 190, 'Flexor retinaculum', '屈肌支持带', LIG, 'middle', 13)
        y = steps_card(f, 1600, 140, 560, 'Carpal tunnel: nine tendons and one nerve', '腕管：九条肌腱和一条神经', NERVE, [
            ('Roof: flexor retinaculum, from the pisiform and hook of the hamate to the tubercles of the scaphoid and trapezium.', '顶：屈肌支持带，从豌豆骨和钩骨钩到舟骨结节和大多角骨结节。'),
            ('Contents: four tendons of flexor digitorum superficialis, four of flexor digitorum profundus, flexor pollicis longus, and the median nerve.', '内容：指浅屈肌腱 4 条、指深屈肌腱 4 条、拇长屈肌腱和正中神经。'),
            ('Outside it: the palmar cutaneous branch of the median nerve, and the flexor carpi radialis tendon in its own compartment.', '管外：正中神经掌皮支；桡侧腕屈肌腱走在自己的小管内。')])
        steps_card(f, 1600, y + 6, 560, 'Ulnar canal (Guyon canal)', '腕尺管（Guyon 管）', N2, [
            ('Walls: pisiform medially, hook of the hamate laterally; floor: flexor retinaculum; roof: palmar carpal ligament, with palmaris brevis over it.', '壁：内侧为豌豆骨，外侧为钩骨钩；底：屈肌支持带；顶：腕掌侧韧带，表面有掌短肌。'),
            ('Contents: ulnar artery laterally and ulnar nerve medially.', '内容：尺动脉在外侧，尺神经在内侧。'),
            ('The ulnar nerve divides in the canal into a superficial and a deep branch.', '尺神经在管内分为浅支和深支。')])
        done(f)

    @fig('13')
    def arches():
        f = new('13')
        clip_begin(f, 270, 120, 590, 1130)
        st = Stage(f, 'ant', -0.266, -0.80, 595, 690, 4300)
        limb(st, humerus=False, hand=True, op=0.85)
        P = st.P
        DEEP = '#7f2325'
        vessels(st, ['Palmar metacarpal arteries'], DEEP, 2.0, op=0.8); st.cord('Deep palmar arch', DEEP, 4.2, dash='10 5')
        st.cord('Deep branch of ulnar nerve', N2, 2.6, dash='7 5')
        vessels(st, ['Common palmar digital arteries', 'Proper palmar digital arteries'], ARTERY, 2.2)
        vessels(st, ['Radial artery', 'Ulnar artery'], ARTERY, 4.2); st.cord('Superficial palmar arch', ARTERY, 4.2)
        st.cord('Median nerve', NERVE, 3.4); vessels(st, ['Common palmar digital branches of median nerve', 'Proper palmar digital branches of median nerve'], NERVE, 2.0)
        st.cord('Ulnar nerve', N2, 3.4); vessels(st, ['Superficial branch of ulnar nerve', 'Common palmar digital branches of ulnar nerve', 'Proper palmar digital branches of ulnar nerve'], N2, 2.0)
        f.end()
        spread(f, 40, [(('Radial artery', ARTERY), '桡动脉', on(st, 'Radial artery', 0.85)), (('Median nerve', NERVE), '正中神经', on(st, 'Median nerve', 0.97)),
                       (('Deep palmar arch', DEEP), '掌深弓', on(st, 'Deep palmar arch', 0.75)), (('Palmar digital nerves of the median nerve', NERVE), '正中神经的指掌侧神经', on(st, 'Common palmar digital branches of median nerve', 0.6)),
                       (('Proper palmar digital arteries', ARTERY), '指掌侧固有动脉', on(st, 'Proper palmar digital arteries', 0.5))], 96, 300, 1150, size=13)
        spread(f, 880, [(('Ulnar nerve', N2), '尺神经', on(st, 'Ulnar nerve', 0.93)), (('Ulnar artery', ARTERY), '尺动脉', on(st, 'Ulnar artery', 0.9)), ('Pisiform', '豌豆骨', P([-0.244, 0.846, 0])),
                        (('Deep branch of the ulnar nerve', N2), '尺神经深支', on(st, 'Deep branch of ulnar nerve', 0.5)), (('Superficial palmar arch', ARTERY), '掌浅弓', on(st, 'Superficial palmar arch', 0.35)),
                        (('Common palmar digital arteries', ARTERY), '指掌侧总动脉', on(st, 'Common palmar digital arteries', 0.5))], 96, 300, 1150, size=13)
        y = steps_card(f, 1160, 140, 700, 'Two arches, each fed mainly by one artery', '两个掌弓，各以一条动脉为主', ARTERY, [
            ('Superficial palmar arch (solid): continuation of the ulnar artery, completed by the superficial palmar branch of the radial artery; in front of the long flexor tendons.', '掌浅弓（实线）：尺动脉的延续，由桡动脉掌浅支补全；在长屈肌腱前方。'),
            ('Deep palmar arch (dashed): continuation of the radial artery, completed by the deep palmar branch of the ulnar artery; on the bases of the metacarpals, proximal to the superficial arch.', '掌深弓（虚线）：桡动脉的延续，由尺动脉掌深支补全；在掌骨底前面，位于掌浅弓近侧。'),
            ('Three common palmar digital arteries leave the superficial arch; each divides into two proper palmar digital arteries.', '掌浅弓发出 3 条指掌侧总动脉，各分为 2 条指掌侧固有动脉。')])
        card(f, 1160, y + 6, 700, 'The digital branches of the median nerve supply the palmar side of the lateral three and a half digits; the ulnar nerve supplies the medial one and a half. The deep branch of the ulnar nerve runs with the deep palmar arch.',
             '正中神经的指支支配外侧三个半指的掌侧；尺神经支配内侧一个半指。尺神经深支与掌深弓伴行。', INK, 14)
        done(f)
