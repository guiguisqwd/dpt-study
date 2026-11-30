"""Figures 11-14: course of the median, ulnar and radial nerves (numbered steps on the anatomy, AN-12) and the two skin maps."""
from handfig import *  # noqa: F401,F403
from figs_forearm import limb
from figs_hand import retinaculum, MC, PP

MP = {k: f'Middle phalanx of {n} finger of hand' for k, n in ((2, 'second'), (3, 'third'), (4, 'fourth'), (5, 'fifth'))}
DP = {k: f'Distal phalanx of {n} finger of hand' for k, n in ((1, 'first'), (2, 'second'), (3, 'third'), (4, 'fourth'), (5, 'fifth'))}
MEDIAN_C, ULNAR_C, RADIAL_C = '#d99a1c', '#4f7fb5', '#3f8f5f'
ROOT_C = {'C6': '#c2573a', 'C7': '#7a5aa6', 'C8': '#2f7f8f'}


def steps_on(f, marks):
    """Numbered step markers beside the nerve: marks = [(point, dx, dy)]."""
    for n, (p, dx, dy) in enumerate(marks, 1):
        q = (p[0] + dx, p[1] + dy)
        f.leader(q[0], q[1], p[0], p[1], shade(NERVE))
        f.circle(p[0], p[1], 3.5, shade(NERVE), '#fff', 1.2)
        f.step(q[0], q[1], n, NERVE)


def step_cards(f, y, cards, cols=4, x0=40, w=445, gap=13, size=13):
    """Cards under the drawing, numbered like the markers; returns the y below the last row."""
    row_y = y
    for r in range(0, len(cards), cols):
        bottoms = []
        for c, (ten, tzh, en, zh) in enumerate(cards[r:r + cols]):
            TEXTS.setdefault(f.n, []).append((ten, tzh))
            bottoms.append(card(f, x0 + c * (w + gap), row_y, w, en, zh, INK, size, title=(ten, tzh), num=r + c + 1))
        row_y = max(bottoms) + 4
    return row_y


def register(fig):

    @fig('11')
    def median():
        f = Fig('11', 1900, 1180, 'Course of the median nerve (C5–T1)', '正中神经的走行（C5–T1）')
        f.bi(950, 118, 'Right forearm and hand, palmar view; elbow on the left, thumb at the bottom', '右前臂和手，掌侧面观；肘在左，拇指在下', 16, INK, 'middle', '600')
        clip_begin(f, 40, 190, 1820, 520)
        st = limb(f, 'pal', 430); L = st.L
        for k, op in (('pt', 0.5), ('pq', 0.5), ('fpl', 0.4), ('apb', 0.6), ('op', 0.5)): st.muscle(k, op=op, col={'pt': '#9a8f7c', 'pq': '#9a8f7c'}.get(k))
        retinaculum(st, f)
        st.cord('Median nerve', NERVE, 5)
        st.cord('Anterior interosseous nerve of forearm', NERVE, 3.2)
        st.cord('Palmar branch of median nerve', NERVE, 2.4, dash='7 5')
        st.cord('Common palmar digital branches of median nerve', NERVE, 3)
        st.cord('Proper palmar digital branches of median nerve', NERVE, 2.2)
        rec = [L(0.006, 0.017), L(0.014, 0.024), L(0.022, 0.022), L(0.026, 0.014)]
        cord(f, rec, NERVE, 2.8)
        f.end()
        M = 'Median nerve'
        steps_on(f, [(cpoint(st, M, -0.318), 0, -44), (cpoint(st, M, -0.262), 0, 60), (cpoint(st, M, -0.165), 0, -46),
                     (cpoint(st, 'Anterior interosseous nerve of forearm', -0.11), 0, 56), (cpoint(st, 'Palmar branch of median nerve', -0.045), 0, -50),
                     (cpoint(st, M, 0.0), 30, -84), (rec[2], -40, 60), (cpoint(st, 'Common palmar digital branches of median nerve', 0.045, 0), 30, -150)])
        label(f, 300, 178, 'Pronator teres (two heads)', '旋前圆肌（两个头）', INK, 'start', 14, to=st.P(C('Superficial head of pronator teres')) if 'Superficial head of pronator teres' in CEN else L(-0.012, -0.225))
        label(f, 760, 178, 'Pronator quadratus', '旋前方肌', INK, 'start', 14, to=L(0.004, -0.045))
        label(f, 1060, 178, 'Flexor retinaculum', '屈肌支持带', INK, 'start', 14, to=L(-0.008, 0.002))
        label(f, 480, 728, 'Flexor pollicis longus', '拇长屈肌', COLOR['flexor-pollicis-longus'], 'start', 14, to=L(0.016, -0.10))
        label(f, 1010, 728, 'Thenar muscles', '鱼际肌', COLOR['abductor-pollicis-brevis'], 'start', 14, to=L(0.030, 0.012))
        label(f, 1430, 728, 'Dashed: palmar cutaneous branch (outside the tunnel)', '虚线：掌皮支（在腕管外）', shade(NERVE), 'start', 14)
        step_cards(f, 800, [
            ('Arm', '上臂', 'Beside the brachial artery; no branches in the arm.', '沿肱动脉下行，在上臂不发分支。'),
            ('Elbow', '肘部', 'Crosses the cubital fossa and passes between the two heads of pronator teres.', '经过肘窝，从旋前圆肌两个头之间穿过。'),
            ('Forearm', '前臂', 'Runs between flexor digitorum superficialis and profundus; supplies the superficial flexors.', '在指浅屈肌和指深屈肌之间下行，支配浅层屈肌。'),
            ('Anterior interosseous nerve', '骨间前神经', 'Flexor pollicis longus, radial half of flexor digitorum profundus, pronator quadratus. No skin.', '拇长屈肌、指深屈肌桡侧半、旋前方肌。没有皮支。'),
            ('Palmar cutaneous branch', '掌皮支', 'Leaves above the wrist and crosses in front of the retinaculum to the radial palm.', '在腕上方发出，从支持带前面到手掌桡侧。'),
            ('Carpal tunnel', '腕管', 'Under the flexor retinaculum with nine flexor tendons.', '与 9 条屈肌腱一起从屈肌支持带下面穿过。'),
            ('Recurrent branch', '返支', 'Curls back into the thenar eminence: abductor pollicis brevis, opponens pollicis, superficial head of flexor pollicis brevis.', '折返进入大鱼际：拇短展肌、拇对掌肌、拇短屈肌浅头。'),
            ('Digital branches', '指神经', 'First and second lumbricals; skin of the radial three and a half digits.', '第 1、2 蚓状肌；桡侧三个半手指的皮肤。')])
        f.save('正中神经走行')

    @fig('12')
    def ulnar():
        f = Fig('12', 1900, 1190, 'Course of the ulnar nerve (C8–T1)', '尺神经的走行（C8–T1）')
        f.bi(950, 118, 'Right forearm and hand, palmar view; elbow on the left, thumb at the bottom', '右前臂和手，掌侧面观；肘在左，拇指在下', 16, INK, 'middle', '600')
        clip_begin(f, 40, 190, 1820, 520)
        st = limb(f, 'pal', 430); L = st.L
        for k, op in (('fcu', 0.45), ('adp', 0.5), ('adm', 0.5)): st.muscle(k, op=op)
        retinaculum(st, f)
        st.cord('Ulnar artery', ARTERY, 2.4, op=0.8)
        st.cord('Ulnar nerve', NERVE, 5)
        st.cord('Palmar branch of ulnar nerve', NERVE, 2.2, dash='7 5')
        st.cord('Dorsal branch of ulnar nerve', NERVE, 2.2, dash='2 5')
        st.cord('Superficial branch of ulnar nerve', NERVE, 3.6)
        st.cord('Deep branch of ulnar nerve', NERVE, 3.6)
        st.cord('Common palmar digital branches of ulnar nerve', NERVE, 2.6)
        st.cord('Proper palmar digital branches of ulnar nerve', NERVE, 2.2)
        f.end()
        U = 'Ulnar nerve'
        steps_on(f, [(cpoint(st, U, -0.318), 0, -46), (cpoint(st, U, -0.275), 0, -50), (cpoint(st, U, -0.17), 0, -46),
                     (cpoint(st, 'Palmar branch of ulnar nerve', -0.085), -10, -56), (cpoint(st, 'Superficial branch of ulnar nerve', -0.012), -6, -64),
                     (cpoint(st, 'Proper palmar digital branches of ulnar nerve', 0.075, 1), 20, -70), (cpoint(st, 'Deep branch of ulnar nerve', 0.014), 60, 120)])
        label(f, 150, 728, 'Medial epicondyle (the nerve passes behind it)', '肱骨内上髁（神经从它后面经过）', INK, 'start', 14, to=L(-0.040, -0.283))
        label(f, 620, 728, 'Flexor carpi ulnaris', '尺侧腕屈肌', COLOR['flexor-carpi-ulnaris'], 'start', 14, to=L(-0.026, -0.13))
        label(f, 900, 728, 'Ulnar artery', '尺动脉', ARTERY, 'start', 14, to=cpoint(st, 'Ulnar artery', -0.07))
        label(f, 1090, 728, 'Pisiform', '豌豆骨', INK, 'start', 14, to=st.P(C('Pisiform bone')))
        label(f, 1250, 728, 'Adductor pollicis', '拇收肌', COLOR['adductor-pollicis'], 'start', 14, to=L(0.012, 0.040))
        label(f, 1010, 178, 'Hook of the hamate', '钩骨钩', INK, 'start', 14, to=L(-0.012, 0.008))
        label(f, 1480, 728, 'Dashed: palmar and dorsal skin branches', '虚线：掌皮支和手背支', shade(NERVE), 'start', 14)
        step_cards(f, 800, [
            ('Arm', '上臂', 'Medial side of the arm; pierces the medial intermuscular septum to the back.', '沿上臂内侧下行，穿过内侧肌间隔到后面。'),
            ('Elbow', '肘部', 'Behind the medial epicondyle in the cubital tunnel, then between the two heads of flexor carpi ulnaris.', '在肘管内经内上髁后方，再穿过尺侧腕屈肌两个头之间。'),
            ('Forearm', '前臂', 'Under flexor carpi ulnaris; supplies it and the ulnar half of flexor digitorum profundus.', '在尺侧腕屈肌深面下行，支配它和指深屈肌尺侧半。'),
            ('Two skin branches', '两条皮支', 'Palmar and dorsal cutaneous branches leave above the wrist.', '掌皮支和手背支在腕上方发出。'),
            ('Ulnar canal', '腕尺管', 'In front of the retinaculum, between the pisiform and the hook of the hamate, ulnar to the artery.', '在支持带前面，豌豆骨与钩骨钩之间，位于动脉尺侧。'),
            ('Superficial branch', '浅支', 'Palmaris brevis; palmar skin of the ulnar one and a half digits.', '掌短肌；尺侧一个半手指掌面的皮肤。'),
            ('Deep branch', '深支', 'Hypothenar muscles, third and fourth lumbricals, all interossei, adductor pollicis, deep head of flexor pollicis brevis.', '小鱼际肌、第 3、4 蚓状肌、全部骨间肌、拇收肌、拇短屈肌深头')])
        f.save('尺神经走行')

    @fig('13')
    def radial():
        f = Fig('13', 1900, 1130, 'Course of the radial nerve (C5–T1)', '桡神经的走行（C5–T1）')
        f.bi(950, 118, 'Right forearm and hand, dorsal view; elbow on the left, thumb at the top', '右前臂和手，背侧面观；肘在左，拇指在上', 16, INK, 'middle', '600')
        clip_begin(f, 40, 190, 1820, 520)
        st = limb(f, 'dor', 470); L = st.L
        st.muscle('supinator', op=0.55, col='#9a8f7c'); st.muscle('ecrl', op=0.4)
        st.cord('Radial nerve', NERVE, 5)
        st.cord('Deep branch of radial nerve', NERVE, 3.4)
        st.cord('Superficial branch of radial nerve', NERVE, 3.2, dash='9 5')
        st.cord('Dorsal digital branches of radial nerve', NERVE, 2.2)
        f.end()
        steps_on(f, [(cpoint(st, 'Radial nerve', -0.318), 0, -50), (cpoint(st, 'Radial nerve', -0.275), 0, -56), (cpoint(st, 'Radial nerve', -0.25), 14, 70),
                     (cpoint(st, 'Deep branch of radial nerve', -0.14), 0, 60), (cpoint(st, 'Superficial branch of radial nerve', -0.05), 0, -56)])
        label(f, 330, 178, 'Supinator', '旋后肌', INK, 'start', 14, to=L(0.012, -0.215))
        label(f, 560, 178, 'Extensor carpi radialis longus', '桡侧腕长伸肌', COLOR['extensor-carpi-radialis-longus'], 'start', 14, to=L(0.030, -0.17))
        label(f, 1010, 178, 'Anatomical snuffbox', '解剖学鼻烟窝', INK, 'start', 14, to=L(0.024, -0.012))
        label(f, 1330, 178, 'Dashed: superficial branch (skin only)', '虚线：浅支（只管皮肤）', shade(NERVE), 'start', 14)
        label(f, 150, 728, 'Lateral epicondyle', '肱骨外上髁', INK, 'start', 14, to=L(0.030, -0.283))
        label(f, 620, 728, 'Posterior interosseous nerve', '骨间后神经', shade(NERVE), 'start', 14, to=cpoint(st, 'Deep branch of radial nerve', -0.19))
        step_cards(f, 800, [
            ('Arm', '上臂', 'Behind the humerus in the radial groove, then in front of the lateral epicondyle.', '在桡神经沟内绕过肱骨后面，再到外上髁前方。'),
            ('Before it divides', '分支之前', 'Branches to brachioradialis and extensor carpi radialis longus.', '发支到肱桡肌和桡侧腕长伸肌。'),
            ('Division', '分叉', 'At the head of the radius: a superficial and a deep branch.', '在桡骨头水平分成浅支和深支。'),
            ('Deep branch and posterior interosseous nerve', '深支与骨间后神经', 'Extensor carpi radialis brevis and supinator; after piercing supinator, the other seven extensors. No skin.', '桡侧腕短伸肌和旋后肌；穿过旋后肌后支配其余 7 块伸肌。没有皮支。'),
            ('Superficial branch', '浅支', 'Under brachioradialis, over the snuffbox, to the skin of the radial back of the hand.', '在肱桡肌深面下行，跨过鼻烟窝，到手背桡侧皮肤。')], cols=3, w=600)
        f.save('桡神经走行')

    @fig('14')
    def skin():
        f = Fig('14', 1900, 1130, 'Skin of the hand: peripheral nerves and dermatomes', '手部皮肤：周围神经分布与皮节')
        K = 2700

        def chain(st, i):
            if i == 1: return [st.L(0.020, -0.004), along(st, MC[1], 1.0), along(st, PP[1], 1.0), along(st, DP[1], 1.05)]
            return [along(st, MC[i], 0.75), along(st, PP[i], 1.0), along(st, MP[i], 1.0), along(st, DP[i], 1.05)]

        def poly(pts): return 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)

        def hand(cx, view, paint):
            st = Stage.at(f, view, 0.0, 0.07, cx, 500, K); L = st.L
            W = {1: 56, 2: 47, 3: 49, 4: 45, 5: 40}
            palm = [L(-0.036, -0.062), L(-0.040, -0.01), L(-0.047, 0.03), L(-0.045, 0.072), L(-0.02, 0.088), L(0.005, 0.092), L(0.030, 0.086), L(0.036, 0.05), L(0.040, 0.01), L(0.030, -0.02), L(0.030, -0.062)]
            shapes = [f'<path d="{poly(chain(st, i))}" fill="none" stroke-width="{W[i]}" stroke-linecap="round" stroke-linejoin="round"/>' for i in (1, 2, 3, 4, 5)]
            shapes.append(f'<path d="{poly(palm)}Z" stroke-width="10" stroke-linejoin="round"/>')
            body = ''.join(shapes)
            f.raw(f'<g stroke="{SKIN}" fill="{SKIN}" transform="translate(0,0)">' + body.replace('stroke-width="10"', 'stroke-width="14"') + '</g>')
            mid_ = f.id('mask%d' % cx)
            f.raw(f'<mask id="{mid_}" maskUnits="userSpaceOnUse" x="0" y="0" width="1900" height="1130"><g stroke="#fff" fill="#fff">'
                  + re.sub(r'stroke-width="(\d+)"', lambda m: 'stroke-width="%d"' % (int(m.group(1)) - 4), body) + '</g></mask>')
            f.raw(f'<g mask="url(#{mid_})"><rect x="{cx - 320}" y="150" width="640" height="900" fill="{SKIN_F}"/>')
            paint(st, W)
            f.raw('</g>')
            for n in CARPALS + METACARPALS + PHALANGES: st.bone(n, w=0.9, op=0.28)
            return st

        def ring_split(st):
            a, b = along(st, MC[4], -0.2), along(st, DP[4], 1.6)
            d = (b[0] - a[0], b[1] - a[1])
            a0 = (a[0] - d[0] * 0.6, a[1] - d[1] * 0.6)
            sgn = -1 if st.view == 'pal' else 1   # ulnar side: left in the palmar view, right in the dorsal view
            return [a0, b, (b[0] + sgn * 420, b[1]), (a0[0] + sgn * 420, a0[1])]

        def fill(pts, col, op=0.78): f.raw(f'<path d="{poly(pts)}Z" fill="{col}" fill-opacity="{op}"/>')
        def stroke(pts, col, w, op=0.78): f.raw(f'<path d="{poly(pts)}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

        def palmar(st, W):
            L = st.L
            f.raw(f'<rect x="{st.fx - 320}" y="150" width="640" height="{L(0, -0.022)[1] - 150:.1f}" fill="{MEDIAN_C}" fill-opacity=".78"/>')
            fill([L(-0.06, -0.022), L(0.027, -0.022), L(0.05, 0.02), L(0.034, 0.05), L(0.03, 0.078), L(-0.06, 0.078)], '#fff', 0.45)
            fill(ring_split(st), SKIN_F, 1); fill(ring_split(st), ULNAR_C)
            fill([L(-0.08, -0.022), L(0.08, -0.022), L(0.08, -0.09), L(-0.08, -0.09)], SKIN_F, 1)

        def dorsal(st, W):
            L = st.L
            f.raw(f'<rect x="{st.fx - 320}" y="150" width="640" height="{L(0, -0.022)[1] - 150:.1f}" fill="{RADIAL_C}" fill-opacity=".78"/>')
            for i in (2, 3, 4):
                seg = [along(st, MP[i], 0.45), along(st, DP[i], 1.05)]
                stroke(seg, SKIN_F, W[i], 1); stroke(seg, MEDIAN_C, W[i])
            seg = [along(st, DP[1], 0.3), along(st, DP[1], 1.05)]
            stroke(seg, SKIN_F, W[1], 1); stroke(seg, MEDIAN_C, W[1])
            fill(ring_split(st), SKIN_F, 1); fill(ring_split(st), ULNAR_C)
            fill([L(-0.08, -0.022), L(0.08, -0.022), L(0.08, -0.09), L(-0.08, -0.09)], SKIN_F, 1)

        def roots(st, W):
            for i, c in ((1, 'C6'), (2, 'C7'), (3, 'C7'), (5, 'C8')):
                ch = chain(st, i)
                stroke(([along(st, PP[i], 0.0)] if i > 1 else []) + ch[1:], ROOT_C[c], W[i])

        f.bi(330, 120, 'Peripheral nerves, palmar side', '周围神经，掌面', 17, INK, 'middle', '700')
        s1 = hand(330, 'pal', palmar)
        f.bi(950, 120, 'Peripheral nerves, back of the hand', '周围神经，手背', 17, INK, 'middle', '700')
        s2 = hand(950, 'dor', dorsal)
        f.bi(1570, 120, 'Dermatomes, palmar side', '皮节，掌面', 17, INK, 'middle', '700')
        s3 = hand(1570, 'pal', roots)
        for st, i, c in ((s3, 1, 'C6'), (s3, 2, 'C7'), (s3, 3, 'C7'), (s3, 5, 'C8')):
            p = along(st, PP[i], 0.6)
            f.text(p[0], p[1] + 6, c, 17, '#fff', 'middle', '700')
        def sw(x, y, en, zh, col, op=0.78):
            f.raw(f'<rect x="{x}" y="{y - 14}" width="26" height="26" rx="5" fill="{col}" fill-opacity="{op}" stroke="{shade(col)}" stroke-width="1.2"/>')
            label(f, x + 38, y, en, zh, shade(col), 'start', 14)
        sw(60, 925, 'Median nerve: radial three and a half digits', '正中神经：桡侧三个半手指', MEDIAN_C)
        sw(60, 980, 'Paler area: palmar cutaneous branch of the median nerve', '浅色区：正中神经掌皮支', MEDIAN_C, 0.4)
        sw(60, 1035, 'Ulnar nerve: ulnar one and a half digits', '尺神经：尺侧一个半手指', ULNAR_C)
        sw(690, 925, 'Radial nerve (superficial branch)', '桡神经（浅支）', RADIAL_C)
        sw(690, 980, 'Median nerve: nail beds and fingertips', '正中神经：甲床和指尖', MEDIAN_C)
        sw(690, 1035, 'Ulnar nerve (dorsal branch)', '尺神经（手背支）', ULNAR_C)
        sw(1330, 925, 'C6: thumb', 'C6：拇指', ROOT_C['C6'])
        sw(1330, 980, 'C7: index and middle fingers', 'C7：示指和中指', ROOT_C['C7'])
        sw(1330, 1035, 'C8: little finger', 'C8：小指', ROOT_C['C8'])
        f.save('手部皮肤神经分布与皮节')
