"""Figures 10-14: lines of pull, forearm rotation, stability, clinical sites and acupoints."""
import math
from elbowfig import *  # noqa: F401,F403

TENDON, BURSA = '#b94334', '#365e91'


def register(fig):

    @fig('10')
    def lines_of_pull():
        f = Fig('10', 1900, 1280, 'Lines of pull for elbow flexion and extension (right arm, lateral view)', '屈肘与伸肘的拉力方向（右臂外侧面观）')
        clip_begin(f, 40, 130, 1000, 1060)
        st = Stage(f, 'lat', -0.022, -1.2, 540, 670, 2050)
        limb(st, scapula=True)
        for m in ('triceps-medial', 'triceps-long', 'triceps-lateral', 'brachialis', 'biceps-brachii', 'brachioradialis', 'anconeus'): st.muscle(m, op=0.72)
        f.end()
        ax = st.P(FIX['capitulum'])
        pulls = [('biceps-brachii', st.P(PT['Radial tuberosity']), mid(st, 'Long head of biceps brachii')), ('brachialis', st.P(lmp('ulnar-tuberosity')), mid(st, 'Brachialis muscle')),
                 ('brachioradialis', st.P([-0.27, 0.99, 0.0]), st.P(lmp('lateral-supracondylar-ridge'))), ('triceps-brachii', st.P([-0.214, 1.105, -0.058]), mid(st, 'Long head of triceps brachii'))]
        for m, a, b in pulls: arrow(f, [a, lerp(a, b, 0.62)], shade(COLOR[m], 0.75), 4.5)
        f.circle(ax[0], ax[1], 8, INK, '#fff', 2.5)
        spread(f, 50, [((name_of('triceps-brachii')['en'] + ': extends the elbow', COLOR['triceps-brachii']), '肱三头肌：伸肘', mid(st, 'Long head of triceps brachii')),
                       ('Olecranon', '鹰嘴', st.P([-0.214, 1.105, -0.058])), ((name_of('anconeus')['en'] + ': steadies the joint', COLOR['anconeus']), '肘肌：稳定关节', mid(st, 'Anconeus muscle'))], 84, 300, 1150)
        spread(f, 700, [((name_of('biceps-brachii')['en'] + ': pulls on the radius', COLOR['biceps-brachii']), '肱二头肌：拉桡骨', mid(st, 'Long head of biceps brachii')),
                        ((name_of('brachialis')['en'] + ': pulls on the ulna', COLOR['brachialis']), '肱肌：拉尺骨', lerp(st.P(lmp('ulnar-tuberosity')), mid(st, 'Brachialis muscle'), 0.5)),
                        ('Axis of flexion and extension', '屈伸轴', ax),
                        ((name_of('brachioradialis')['en'] + ': from the ridge to the wrist', COLOR['brachioradialis']), '肱桡肌：从髁上嵴到腕部', st.P([-0.262, 1.03, 0.0]))], 84, 300, 1150)
        f.bi(540, 1205, 'Arrows show the direction in which each muscle pulls its insertion. The elbow is drawn straight.', '箭头表示各肌牵拉止点的方向。图中肘伸直。', 13, INK, 'middle', '600')
        title(f, 1470, 150, 'Which flexor leads depends on the forearm', '哪块屈肌为主，取决于前臂的位置')
        y = 200
        y = card(f, 1090, y, 770, 'Biceps brachii leads, with brachialis. Example: a dumbbell curl.', '肱二头肌为主，肱肌协同。例：哑铃弯举。', COLOR['biceps-brachii'], 14, ('Supinated (palm up)', '旋后（掌心向上）'))
        y = card(f, 1090, y, 770, 'Brachioradialis leads, with brachialis. Example: hammering.', '肱桡肌为主，肱肌协同。例：挥锤。', COLOR['brachioradialis'], 14, ('Mid-position (thumb up)', '中立位（拇指向上）'))
        y = card(f, 1090, y, 770, 'Brachialis leads; the biceps tendon is wound around the radius and loses leverage. Example: a pull-up with an overhand grip.',
                 '肱肌为主；肱二头肌腱绕在桡骨上，力臂变小。例：正手引体向上。', COLOR['brachialis'], 14, ('Pronated (palm down)', '旋前（掌心向下）'))
        y = card(f, 1090, y + 20, 770, 'The medial head works in every extension; the lateral and long heads join in against resistance. Anconeus fires with every extension.',
                 '内侧头在每次伸肘时都工作；外侧头和长头在抗阻时加入。肘肌在每次伸肘时都收缩。', COLOR['triceps-brachii'], 14, ('Extension: triceps brachii', '伸肘：肱三头肌'))
        card(f, 1090, y, 770, 'The flexors lengthen under tension to control the movement.', '屈肌在张力下被拉长，控制动作。', INK, 14, ('Lowering a load', '放下重物'))
        f.save('屈肘与伸肘的拉力方向')

    @fig('11')
    def rotation():
        f = Fig('11', 1900, 1280, 'Pronation and supination of the forearm (right forearm, anterior view)', '前臂的旋前与旋后（右前臂前面观）')
        # supinated: the model
        title(f, 340, 140, 'Supination: palm faces forward', '旋后：掌心向前', COLOR['supinator'])
        clip_begin(f, 40, 180, 600, 900)
        st = Stage(f, 'ant', -0.243, -0.985, 340, 630, 2800)
        limb(st, hand=True)
        st.muscle('supinator', op=0.8); st.muscle('biceps-brachii', op=0.7)
        f.end()
        arrow(f, [st.P([-0.232, 0.935, 0]), st.P([-0.262, 0.955, 0]), st.P([-0.292, 0.935, 0])], shade(COLOR['supinator'], 0.8), 5)
        spread(f, 50, [((name_of('supinator')['en'], COLOR['supinator']), name_of('supinator')['zh'], st.P([-0.256, 1.05, 0])), ('Radius', '桡骨', st.P([-0.268, 0.99, 0]))], 80, 300, 1050)
        spread(f, 490, [((name_of('biceps-brachii')['en'], COLOR['biceps-brachii']), name_of('biceps-brachii')['zh'], st.P([-0.226, 1.11, 0])), ('Ulna', '尺骨', st.P([-0.232, 0.99, 0])),
                        ('Radius and ulna lie side by side', '桡骨与尺骨并排', st.P([-0.25, 0.93, 0]))], 80, 300, 1050)
        # pronated: ulna from the model, radius drawn crossing it
        title(f, 960, 140, 'Pronation: palm faces backward', '旋前：掌心向后', COLOR['pronator-teres'])
        clip_begin(f, 660, 180, 600, 900)
        st = Stage(f, 'ant', -0.243, -0.985, 960, 630, 2800); P = st.P
        st.bone('Ulna', outer=True); st.bone('Humerus', outer=True)
        left = [(-0.247, 1.092), (-0.251, 1.06), (-0.240, 0.99), (-0.222, 0.91), (-0.226, 0.864)]
        right = [(-0.190, 0.862), (-0.194, 0.905), (-0.216, 0.985), (-0.231, 1.058), (-0.226, 1.092)]
        f.path(blob([P([x, y, 0]) for x, y in left + right], 0.35), BONE_E, 1.6, BONE)
        band(f, 'pronator-teres', [P([-0.190, 1.114, 0]), P([-0.186, 1.104, 0])], [P([-0.240, 1.005, 0]), P([-0.236, 0.985, 0])], op=0.8)
        band(f, 'pronator-quadratus', [P([-0.243, 0.925, 0]), P([-0.246, 0.89, 0])], [P([-0.209, 0.925, 0]), P([-0.203, 0.89, 0])], op=0.8)
        f.end()
        arrow(f, [P([-0.262, 0.955, 0]), P([-0.232, 0.975, 0]), P([-0.202, 0.955, 0])], shade(COLOR['pronator-teres'], 0.8), 5)
        spread(f, 670, [('Radial head spins in place', '桡骨头在原位旋转', P([-0.238, 1.086, 0])), ('Ulna stays almost still', '尺骨几乎不动', P([-0.238, 1.03, 0]))], 80, 300, 600, size=13)
        spread(f, 1075, [((name_of('pronator-teres')['en'], COLOR['pronator-teres']), name_of('pronator-teres')['zh'], P([-0.21, 1.06, 0])), ('Radius crosses over the ulna', '桡骨交叉到尺骨前面', P([-0.222, 0.985, 0])),
                         ((name_of('pronator-quadratus')['en'], COLOR['pronator-quadratus']), name_of('pronator-quadratus')['zh'], P([-0.22, 0.905, 0]))], 80, 300, 1050)
        f.bi(960, 1110, 'Radius drawn schematically; hand not drawn.', '桡骨为示意画法；手未画出。', 13, ZH, 'middle', '400')
        y = 200
        y = card(f, 1340, y, 520, 'Biceps brachii and supinator. Supinator works alone in slow, unresisted turning and when the elbow is straight; biceps adds power when the elbow is flexed.',
                 '肱二头肌和旋后肌。缓慢、无阻力的旋后以及伸肘时由旋后肌单独完成；屈肘时肱二头肌加力。', COLOR['supinator'], 14, ('Supination', '旋后'))
        y = card(f, 1340, y, 520, 'Pronator teres and pronator quadratus.', '旋前圆肌和旋前方肌。', COLOR['pronator-teres'], 14, ('Pronation', '旋前'))
        y = card(f, 1340, y, 520, 'Brachioradialis pulls the forearm back from either extreme.', '肱桡肌把前臂从两端拉回中立位。', COLOR['brachioradialis'], 14, ('Return to mid-position', '回到中立位'))
        card(f, 1340, y + 20, 520, 'Supination is the stronger movement, by about 20 to 30 percent.', '旋后比旋前有力，约强 20% 至 30%。', INK, 14, ('Strength', '力量'))
        f.save('旋前与旋后')

    @fig('12')
    def stability():
        f = Fig('12', 1900, 1250, 'Carrying angle and what resists valgus and varus stress (right elbow, anterior view)', '提携角以及抵抗外翻和内翻应力的结构（右肘前面观）')
        # schematic carrying angle
        title(f, 330, 140, 'Carrying angle', '提携角')
        top, el = (380, 230), (380, 560)
        ang = math.radians(13)
        hand = (el[0] - math.sin(ang) * 340, el[1] + math.cos(ang) * 340)
        bar(f, top, el, 54); bar(f, el, hand, 46)
        f.path('M%d,%d L%d,%d' % (el[0], el[1], el[0], el[1] + 350), INK, 1.6, dash='8 6', rough=False)
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*el, *hand), INK, 1.6, dash='8 6', rough=False)
        r = 230
        f.path('M%.1f,%.1f A%d,%d 0 0 1 %.1f,%.1f' % (el[0], el[1] + r, r, r, el[0] - math.sin(ang) * r, el[1] + math.cos(ang) * r), RED, 3, rough=False)
        label(f, 430, 800, '10 to 15 degrees of valgus', '外翻 10° 至 15°', RED, 'start', 15, to=(el[0] - 25, el[1] + r - 2))
        label(f, 60, 330, 'Humerus', '肱骨', INK, 'start', 14, to=(355, 340)); label(f, 60, 720, 'Forearm', '前臂', INK, 'start', 14, to=(lerp(el, hand, 0.5)[0] - 22, lerp(el, hand, 0.5)[1]))
        f.bi(120, 950, 'Lateral', '外侧', 14, ZH, 'middle', '600'); f.bi(560, 950, 'Medial', '内侧', 14, ZH, 'middle', '600')
        card(f, 40, 1010, 600, 'Elbow straight, palm forward: the forearm angles away from the body. The angle is a few degrees larger in women than in men.',
             '肘伸直、掌心向前时，前臂向外偏离身体。女性比男性大几度。', INK, 14)
        C_UCL, C_LCL = '#2f7f8f', '#c2573a'
        for k, (fx, en, zh) in enumerate([(960, 'Valgus stress: forearm pushed outward', '外翻应力：前臂被推向外侧'), (1560, 'Varus stress: forearm pushed inward', '内翻应力：前臂被推向内侧')]):
            title(f, fx, 140, en, zh)
            clip_begin(f, fx - 290, 180, 580, 640)
            st = Stage(f, 'ant', -0.218, -1.078, fx, 500, 4300); P = st.P
            limb(st)
            me, sub, le = P([-0.186, 1.107, 0]), P([-0.204, 1.081, 0]), P([-0.248, 1.111, 0])
            strip(f, [me, sub], C_UCL, 15, 0.85 if k == 0 else 0.3)
            strip(f, [le, P([-0.243, 1.086, 0])], C_LCL, 15, 0.85 if k == 1 else 0.3)
            f.end()
            if k == 0:
                arrow(f, [P([-0.196, 1.025, 0]), P([-0.232, 1.025, 0])], INK, 6)
                arrow(f, [P([-0.262, 1.07, 0]), P([-0.246, 1.085, 0])], INK, 3.5)
                label(f, fx + 95, 225, 'Anterior bundle is stretched', '前束被拉紧', C_UCL, 'start', 14, to=lerp(me, sub, 0.5))
                label(f, fx - 280, 860, 'Head of the radius is pressed against the capitulum', '桡骨头被压向肱骨小头', INK, 'start', 14, to=P([-0.24, 1.092, 0]))
                label(f, fx + 150, 860, 'Force', '外力', INK, 'start', 14, to=P([-0.2, 1.025, 0]))
            else:
                arrow(f, [P([-0.262, 1.025, 0]), P([-0.226, 1.025, 0])], INK, 6)
                label(f, fx - 125, 300, 'Lateral ligaments are stretched', '外侧韧带被拉紧', C_LCL, 'end', 14, to=lerp(le, P([-0.243, 1.086, 0]), 0.5))
                label(f, fx - 30, 860, 'Trochlea locks in the trochlear notch', '滑车卡在滑车切迹内', INK, 'start', 14, to=P([-0.21, 1.094, 0]))
                label(f, fx - 280, 860, 'Force', '外力', INK, 'start', 14, to=P([-0.258, 1.025, 0]))
        card(f, 680, 960, 570, 'Main restraint: anterior bundle of the ulnar collateral ligament. Back-up: the head of the radius against the capitulum; the flexor and pronator muscles.',
             '主要限制结构：尺侧副韧带前束。后备：桡骨头顶住肱骨小头；屈肌和旋前肌。', C_UCL, 14, ('Valgus', '外翻'))
        card(f, 1280, 960, 570, 'Main restraint: the bony fit of the humeroulnar joint. Back-up: the lateral collateral ligament complex; anconeus.',
             '主要限制结构：肱尺关节的骨性咬合。后备：外侧副韧带复合体；肘肌。', C_LCL, 14, ('Varus', '内翻'))
        f.save('外翻内翻稳定结构与提携角')

    @fig('13')
    def trouble_sites():
        f = Fig('13', 1900, 1250, 'Where tendons and nerves get into trouble around the elbow (right elbow)', '肘部肌腱和神经容易出问题的部位（右肘）')

        def halo(p, col, rx=26, ry=22): f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{rx}" ry="{ry}" fill="{col}" fill-opacity=".28" stroke="{col}" stroke-width="2"/>')
        title(f, 330, 140, 'Anterior view', '前面观')
        clip_begin(f, 40, 180, 590, 940)
        st = Stage(f, 'ant', -0.222, -1.068, 330, 650, 3900)
        limb(st)
        st.muscle('supinator', op=0.4); st.muscle('pronator-teres', op=0.4); st.muscle('biceps-brachii', op=0.35)
        st.cord('Radial nerve', NERVE, 3); st.cord('Deep branch of radial nerve', NERVE, 3); st.cord('Median nerve', NERVE, 3)
        f.end()
        sites = [(1, st.P(lmp('lateral-epicondyle')), TENDON, (-34, -8)), (2, st.P(lmp('medial-epicondyle')), TENDON, (34, -8)), (3, on(st, 'Deep branch of radial nerve', 0.14), NERVE, (-36, 6)),
                 (4, on(st, 'Median nerve', 0.6), NERVE, (36, 6)), (5, st.P(PT['Radial tuberosity']), TENDON, (-10, 40))]
        for n, p, col, (dx, dy) in sites: halo(p, col); num(f, p, n, col, dx, dy)
        title(f, 930, 140, 'Posterior view', '后面观')
        clip_begin(f, 640, 180, 590, 940)
        st = Stage(f, 'post', 0.216, -1.068, 930, 650, 3900)
        limb(st)
        st.cord('Ulnar nerve', NERVE, 3)
        f.end()
        ct, ob = st.P([-0.2, 1.1, -0.04]), st.P([-0.214, 1.099, -0.058])
        halo(ct, NERVE); num(f, ct, 6, NERVE, -36, -6); halo(ob, BURSA, 34, 38); num(f, ob, 7, BURSA, 44, 20)
        spread(f, 650, [('Medial epicondyle', '内上髁', st.P(lmp('medial-epicondyle'))), (('Ulnar nerve', NERVE), '尺神经', on(st, 'Ulnar nerve', 0.72))], 80, 300, 1050, size=13)
        spread(f, 1080, [('Lateral epicondyle', '外上髁', st.P(lmp('lateral-epicondyle'))), ('Olecranon', '鹰嘴', st.P([-0.218, 1.085, -0.05]))], 80, 300, 1050, size=13)
        rows = [(1, TENDON, 'Lateral epicondyle: common extensor origin (tennis elbow)', '外上髁：伸肌总腱起点（网球肘）'),
                (2, TENDON, "Medial epicondyle: common flexor origin (golfer's elbow)", '内上髁：屈肌总腱起点（高尔夫球肘）'),
                (3, NERVE, 'Radial tunnel: deep branch of the radial nerve at supinator', '桡管：桡神经深支在旋后肌处'),
                (4, NERVE, 'Pronator teres: median nerve between its two heads', '旋前圆肌：正中神经在其两头之间'),
                (5, TENDON, 'Radial tuberosity: distal biceps tendon (rupture, hook test)', '桡骨粗隆：肱二头肌远端腱（断裂，钩试验）'),
                (6, NERVE, 'Cubital tunnel: ulnar nerve behind the medial epicondyle', '肘管：尺神经在内上髁后方'),
                (7, BURSA, 'Olecranon bursa: swelling over the point of the elbow', '鹰嘴滑囊：肘尖上的肿胀')]
        y = 230
        for n, col, en, zh in rows:
            f.step(1280, y, n, col); label(f, 1308, y - 4, en, zh, INK, 'start', 14); y += 82
        y += 6
        for col, en, zh in [(TENDON, 'Tendon', '肌腱'), (NERVE, 'Nerve', '神经'), (BURSA, 'Bursa', '滑囊')]:
            f.circle(1280 + [TENDON, NERVE, BURSA].index(col) * 180, y, 10, col, '#fff', 2); f.bi(1300 + [TENDON, NERVE, BURSA].index(col) * 180, y + 2, en, zh, 13, col, 'start', '600')
        card(f, 1260, y + 60, 600, 'Tendon pain is tender on the epicondyle itself. Nerve pain is tender a few centimetres away, over the nerve, and comes with numbness or weakness.',
             '肌腱痛的压痛点在上髁本身。神经痛的压痛点在几厘米之外、神经的走行上，并伴麻木或无力。', INK, 14, ('How to tell them apart', '怎样区分'))
        f.save('肌腱病与神经卡压部位')

    @fig('14')
    def acupoints():
        f = Fig('14', 1900, 1330, 'Acupoints around the elbow (right arm)', '肘部的穴位（右臂）')
        yc = 1.108
        # anterior
        title(f, 340, 140, 'Anterior view', '前面观')
        clip_begin(f, 40, 180, 600, 700)
        st = Stage(f, 'ant', -0.221, -1.085, 340, 520, 4300); P = st.P
        limb(st)
        st.muscle('biceps-brachii', op=0.45)
        le, me = P(lmp('lateral-epicondyle')), P(lmp('medial-epicondyle'))
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*P([-0.252, yc + 0.003, 0]), *P([-0.184, yc + 0.002, 0])), RED, 2, dash='8 6', rough=False)
        f.end()
        for code, p3, dy in [('LI11', [-0.242, yc + 0.002, 0], -14), ('LU5', [-0.233, yc, 0], 24), ('PC3', [-0.211, yc, 0], 24), ('HT3', [-0.191, yc + 0.002, 0], -14), ('LI10', [-0.250, 1.068, 0], -14)]:
            point(f, *P(p3), code, dy=dy)
        spread(f, 50, [('Lateral epicondyle', '外上髁', le), (('Cubital crease', RED), '肘横纹', P([-0.2505, yc + 0.003, 0])), ('Radius', '桡骨', P([-0.262, 1.03, 0]))], 80, 300, 860, size=13)
        spread(f, 500, [(('Biceps tendon', COLOR['biceps-brachii']), '肱二头肌腱', P([-0.2215, 1.125, 0])), ('Medial epicondyle', '内上髁', me)], 80, 300, 860, size=13)
        # lateral
        title(f, 950, 140, 'Lateral view', '外侧面观')
        clip_begin(f, 650, 180, 600, 700)
        st = Stage(f, 'lat', -0.034, -1.085, 950, 520, 4300); L = st.L
        limb(st)
        f.end()
        for code, p, dy, dx in [('LI12', L(-0.038, 1.128), -14, 0), ('LI11', L(-0.028, 1.110), -14, 30), ('LI10', L(-0.020, 1.068), -14, 34)]:
            point(f, *p, code, dx=dx, dy=dy if not dx else 5, anchor='start' if dx else 'middle')
        spread(f, 660, [('Lateral supracondylar ridge', '外侧髁上嵴', L(-0.050, 1.136)), ('Lateral epicondyle', '外上髁', L(-0.044, 1.113)), ('Olecranon', '鹰嘴', L(-0.058, 1.103))], 80, 300, 860, size=13)
        spread(f, 1110, [('Head of the radius', '桡骨头', L(-0.026, 1.086)), ('Radius', '桡骨', L(-0.012, 1.04))], 80, 500, 860, size=13)
        # posterior
        title(f, 1560, 140, 'Posterior view', '后面观')
        clip_begin(f, 1260, 180, 600, 700)
        st = Stage(f, 'post', 0.215, -1.085, 1560, 520, 4300); P = st.P
        limb(st)
        st.cord('Ulnar nerve', NERVE, 3)
        f.end()
        point(f, *P([-0.214, 1.131, 0]), 'TE10'); point(f, *P([-0.192, 1.104, 0]), 'SI8', dy=26)
        spread(f, 1270, [('Medial epicondyle', '内上髁', P(lmp('medial-epicondyle'))), (('Ulnar nerve', NERVE), '尺神经', on(st, 'Ulnar nerve', 0.5))], 80, 300, 860, size=13)
        spread(f, 1710, [('Tip of the olecranon', '鹰嘴尖', P([-0.214, 1.107, 0])), ('Lateral epicondyle', '外上髁', P(lmp('lateral-epicondyle')))], 80, 300, 860, size=13)
        rows = [('LU5', 'Chize 尺泽', 'on the cubital crease, lateral to the biceps tendon', '肘横纹上，肱二头肌腱桡侧'),
                ('PC3', 'Quze 曲泽', 'on the cubital crease, medial to the biceps tendon', '肘横纹上，肱二头肌腱尺侧'),
                ('HT3', 'Shaohai 少海', 'level with the crease, in front of the medial epicondyle', '横平肘横纹，内上髁前缘'),
                ('LI11', 'Quchi 曲池', 'midway between LU5 and the lateral epicondyle', '尺泽与外上髁连线的中点'),
                ('LI10', 'Shousanli 手三里', '2 cun below the crease, on the line from LI5 to LI11', '肘横纹下 2 寸，阳溪与曲池连线上'),
                ('LI12', 'Zhouliao 肘髎', 'upper border of the lateral epicondyle, in front of the ridge', '外上髁上缘，髁上嵴前缘'),
                ('SI8', 'Xiaohai 小海', 'between the olecranon and the medial epicondyle', '鹰嘴与内上髁之间的凹陷'),
                ('TE10', 'Tianjing 天井', '1 cun above the tip of the olecranon', '鹰嘴尖上 1 寸')]
        for k, (code, nm, en, zh) in enumerate(rows):
            x, y = 60 + (k // 4) * 920, 960 + (k % 4) * 62
            f.circle(x, y - 5, 7, '#c0392b', '#fff', 2); f.text(x + 16, y, code + '  ' + nm, 14, '#a3271a', 'start', '700')
            label(f, x + 230, y - 6, en, zh, INK, 'start', 13)
        f.bi(950, 1225, 'Drawn with the elbow straight; the points are located with the elbow flexed. Learning reference only: this does not indicate needle depth, direction or path.',
             '图中肘伸直；取穴时屈肘。仅作学习参照，不表示进针深度、方向或路径。', 13, INK, 'middle', '600')
        f.save('肘部穴位')
