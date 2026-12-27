"""Figures 05-09: arteries, veins, lymph nodes and the cords of the brachial plexus."""
from nvfig import *  # noqa: F401,F403


def register(fig):

    @fig('05')
    def axillary_artery():
        f = new('05')
        clip_begin(f, 285, 120, 570, 1130)
        st = Stage(f, 'ant', -0.128, -1.35, 565, 640, 3400)
        limb(st, scapula=True, thorax=True, forearm=False, op=0.9)
        st.muscle('pectoralis-minor', op=0.45)
        vessels(st, ['Lateral thoracic artery', 'Subscapular artery', 'Circumflex scapular artery', 'Thoracodorsal artery', 'Anterior circumflex humeral artery',
                     'Posterior circumflex humeral artery', 'Thoraco-acromial artery', 'Pectoral branches of thoraco-acromial artery'], ARTERY, 2.6)
        P = st.P
        cord(f, [P([-0.088, 1.408, 0]), P([-0.078, 1.396, 0]), P([-0.066, 1.386, 0])], ARTERY, 2.6)  # superior thoracic artery: not in the model
        vessels(st, ['Right subclavian artery', 'Brachial artery'], ARTERY, 4.5, op=0.6); st.cord('Axillary artery', ARTERY, 7)
        br = st.curve3('Brachial artery')[0]
        cord(f, [st.curve3('Axillary artery')[0][-1]] + br[:3], ARTERY, 7)  # the model names the artery 'brachial' from the coracoid; the axillary artery runs on to teres major
        f.end()
        for k, p in [(1, on(st, 'Axillary artery', 0.3)), (2, on(st, 'Axillary artery', 1.0)), (3, br[2])]: num(f, p, k, ARTERY, dx=-22, dy=-18)
        spread(f, 50, [('Coracoid process', '喙突', P(PT['Coracoid process'])), (('Anterior circumflex humeral artery', ARTERY), '旋肱前动脉', on(st, 'Anterior circumflex humeral artery', 0.5)),
                       (('Posterior circumflex humeral artery', ARTERY), '旋肱后动脉', on(st, 'Posterior circumflex humeral artery', 0.7)),
                       ('Surgical neck of the humerus', '肱骨外科颈', P([-0.172, 1.35, 0])), (('Brachial artery', ARTERY), '肱动脉', on(st, 'Brachial artery', 0.45))], 90, 300, 1150)
        spread(f, 870, [('Lateral border of the first rib', '第 1 肋外侧缘', P([-0.078, 1.418, 0])), (('Superior thoracic artery', ARTERY), '胸上动脉', P([-0.07, 1.389, 0])),
                        (('Thoracoacromial artery', ARTERY), '胸肩峰动脉', on(st, 'Pectoral branches of thoraco-acromial artery', 0.3)),
                        (('Pectoralis minor', COLOR['pectoralis-minor']), '胸小肌', P([-0.1, 1.32, 0])), (('Lateral thoracic artery', ARTERY), '胸外侧动脉', on(st, 'Lateral thoracic artery', 0.55)),
                        (('Subscapular artery', ARTERY), '肩胛下动脉', on(st, 'Subscapular artery', 0.9)), (('Circumflex scapular artery', ARTERY), '旋肩胛动脉', on(st, 'Circumflex scapular artery', 0.6)),
                        (('Thoracodorsal artery', ARTERY), '胸背动脉', on(st, 'Thoracodorsal artery', 0.7))], 84, 200, 1150)
        y = steps_card(f, 1160, 140, 700, 'Three parts, and one, two, three branches', '三段，分别发出一、二、三支', ARTERY, [
            ('First part, medial to pectoralis minor: superior thoracic artery.', '第 1 段，在胸小肌内侧：胸上动脉。'),
            ('Second part, behind pectoralis minor: thoracoacromial artery and lateral thoracic artery.', '第 2 段，在胸小肌后方：胸肩峰动脉和胸外侧动脉。'),
            ('Third part, lateral to pectoralis minor: subscapular artery, anterior and posterior circumflex humeral arteries.', '第 3 段，在胸小肌外侧：肩胛下动脉、旋肱前动脉和旋肱后动脉。')])
        card(f, 1160, y + 6, 700, 'The subscapular artery divides into the circumflex scapular artery, which passes through the triangular space, and the thoracodorsal artery, which runs with the thoracodorsal nerve to latissimus dorsi. The two circumflex humeral arteries meet around the surgical neck of the humerus.',
             '肩胛下动脉分为旋肩胛动脉（穿三边孔）和胸背动脉（伴胸背神经到背阔肌）。旋肱前、后动脉在肱骨外科颈周围相互吻合。', INK, 14)
        done(f)

    @fig('06')
    def arm_arteries():
        f = new('06')
        clip_begin(f, 285, 120, 570, 1130)
        st = Stage(f, 'ant', -0.215, -1.115, 565, 680, 1950)
        limb(st, hand=True, scapula=True, op=0.9)
        P = st.P
        vessels(st, ['Deep brachial artery', 'Radial collateral artery', 'Middle collateral artery', 'Superior ulnar collateral artery', 'Inferior ulnar collateral artery',
                     '(Ulnar recurrent artery)', 'Recurrent interosseous artery', 'Common interosseous artery', 'Posterior interosseous artery'], '#d9776f', 2.6)
        cord(f, [on(st, 'Radial artery', 0.12), P([-0.243, 1.062, 0]), P([-0.2395, 1.051, 0])], '#d9776f', 2.6)   # radial recurrent artery (hand-drawn)
        cord(f, [on(st, 'Ulnar artery', 0.12), P([-0.212, 1.07, 0]), on(st, 'Inferior ulnar collateral artery', 0.75)], '#d9776f', 2.6)  # anterior ulnar recurrent (hand-drawn)
        vessels(st, ['Axillary artery'], ARTERY, 4.5, op=0.6); vessels(st, ['Brachial artery', 'Radial artery', 'Ulnar artery'], ARTERY, 4.5)
        f.end()
        spread(f, 40, [(('Profunda brachii artery', ARTERY), '肱深动脉', on(st, 'Deep brachial artery', 0.6)), (('Radial collateral artery', ARTERY), '桡侧副动脉', on(st, 'Radial collateral artery', 0.45)),
                       (('Middle collateral artery', ARTERY), '中副动脉', on(st, 'Middle collateral artery', 0.7)), (('Radial recurrent artery', ARTERY), '桡侧返动脉', P([-0.243, 1.062, 0])),
                       ('Neck of the radius', '桡骨颈', P(PT['Neck of radius'])), (('Radial artery', ARTERY), '桡动脉', on(st, 'Radial artery', 0.55))], 84, 380, 1150, size=13)
        spread(f, 870, [(('Brachial artery', ARTERY), '肱动脉', on(st, 'Brachial artery', 0.3)), (('Superior ulnar collateral artery', ARTERY), '尺侧上副动脉', on(st, 'Superior ulnar collateral artery', 0.4)),
                        (('Inferior ulnar collateral artery', ARTERY), '尺侧下副动脉', on(st, 'Inferior ulnar collateral artery', 0.3)), ('Medial epicondyle', '内上髁', P(PT['Medial epicondyle of humerus'])),
                        (('Ulnar recurrent arteries', ARTERY), '尺侧返动脉', on(st, '(Ulnar recurrent artery)', 0.5)), (('Common interosseous artery', ARTERY), '骨间总动脉', on(st, 'Common interosseous artery', 0.9)),
                        (('Ulnar artery', ARTERY), '尺动脉', on(st, 'Ulnar artery', 0.6))], 84, 380, 1150, size=13)
        y = steps_card(f, 1160, 140, 700, 'Collateral circulation around the elbow', '肘关节周围的侧支循环', ARTERY, [
            ('Lateral: radial collateral artery joins the radial recurrent artery.', '外侧：桡侧副动脉与桡侧返动脉吻合。'),
            ('Behind the elbow: middle collateral artery joins the recurrent interosseous artery.', '肘后：中副动脉与骨间返动脉吻合。'),
            ('Medial, in front: inferior ulnar collateral artery joins the anterior ulnar recurrent artery.', '内侧前方：尺侧下副动脉与尺侧返动脉前支吻合。'),
            ('Medial, behind: superior ulnar collateral artery joins the posterior ulnar recurrent artery.', '内侧后方：尺侧上副动脉与尺侧返动脉后支吻合。')])
        card(f, 1160, y + 6, 700, 'The profunda brachii artery runs with the radial nerve in the radial groove; the superior ulnar collateral artery runs with the ulnar nerve. The brachial artery divides at the neck of the radius. The radial recurrent and anterior ulnar recurrent arteries are drawn by hand.',
             '肱深动脉伴桡神经走在桡神经沟内；尺侧上副动脉伴尺神经走行。肱动脉在桡骨颈平面分叉。桡侧返动脉和尺侧返动脉前支为手绘。', INK, 14)
        done(f)

    @fig('07')
    def veins():
        f = new('07')
        clip_begin(f, 285, 120, 570, 1130)
        st = Stage(f, 'ant', -0.15, -1.09, 560, 690, 1380)
        limb(st, hand=True, scapula=True, thorax=True, op=0.85)
        P = st.P
        vessels(st, ['Brachial veins', 'Radial veins', 'Ulnar veins'], '#7f95c9', 2.6, dash='8 5')
        vessels(st, ['Dorsal venous network of hand'], VEIN, 2.4, op=0.7)
        vessels(st, ['Median antebrachial vein', 'Median cubital vein'], VEIN, 3.0)
        vessels(st, ['Cephalic vein', 'Basilic vein'], VEIN, 4.0); vessels(st, ['Axillary vein', 'Right subclavian vein'], VEIN, 5.5)
        f.end()
        spread(f, 50, [(('Cephalic vein', VEIN), '头静脉', on(st, 'Cephalic vein', 0.75)), ('Groove between the deltoid and pectoralis major', '三角肌与胸大肌之间的沟', on(st, 'Cephalic vein', 0.93)),
                       (('Median cubital vein', VEIN), '肘正中静脉', on(st, 'Median cubital vein', 0.5)), (('Median vein of the forearm', VEIN), '前臂正中静脉', on(st, 'Median antebrachial vein', 0.5)),
                       ('Anatomical snuffbox', '鼻烟窝', on(st, 'Cephalic vein', 0.04)), (('Dorsal venous network', VEIN), '手背静脉网', on(st, 'Dorsal venous network of hand', 0.5))], 86, 200, 1180)
        spread(f, 860, [(('Subclavian vein', VEIN), '锁骨下静脉', on(st, 'Right subclavian vein', 0.5)), (('Axillary vein', VEIN), '腋静脉', on(st, 'Axillary vein', 0.5)),
                        (('Brachial veins (deep, paired)', '#5f79b5'), '肱静脉（深，成对）', on(st, 'Brachial veins', 0.55)), (('Basilic vein', VEIN), '贵要静脉', on(st, 'Basilic vein', 0.6)),
                        (('Ulnar veins (deep, paired)', '#5f79b5'), '尺静脉（深，成对）', on(st, 'Ulnar veins', 0.5))], 86, 200, 1180)
        y = card(f, 1160, 140, 700, 'Solid blue lines are superficial veins, which run under the skin. Dashed lines are deep veins, which run in pairs beside the arteries and take their names.',
                 '蓝色实线是浅静脉，走在皮下。虚线是深静脉，成对伴行于动脉两侧，并与动脉同名。', VEIN, 14, title=('Two sets of veins', '两套静脉'))
        y = steps_card(f, 1160, y + 6, 700, 'Where each superficial vein ends', '各浅静脉的终点', VEIN, [
            ('Cephalic vein: lateral side; pierces the clavipectoral fascia and joins the axillary vein.', '头静脉：走外侧；穿锁胸筋膜，注入腋静脉。'),
            ('Basilic vein: medial side; joins the brachial veins at the lower border of teres major to form the axillary vein.', '贵要静脉：走内侧；在大圆肌下缘与肱静脉汇合成腋静脉。'),
            ('Median cubital vein: links the cephalic to the basilic vein in front of the elbow.', '肘正中静脉：在肘前把头静脉连到贵要静脉。'),
            ('Axillary vein: becomes the subclavian vein at the lateral border of the first rib.', '腋静脉：在第 1 肋外侧缘改称锁骨下静脉。')])
        done(f)

    @fig('08')
    def lymph():
        f = new('08')
        clip_begin(f, 270, 120, 500, 1130)
        st = Stage(f, 'ant', -0.15, -1.09, 540, 690, 1380)
        limb(st, hand=True, scapula=True, thorax=True, op=0.8)
        P = st.P
        vessels(st, ['Cephalic vein', 'Basilic vein', 'Axillary vein'], VEIN, 2.2, op=0.45)
        for name, dx in (('Basilic vein', 5), ('Cephalic vein', -5)):
            pl = [(p[0] + dx, p[1]) for p in st.curve3(name)[0]]
            cord(f, pl, LYMPH, 2.6, dash='7 5')
        f.end()
        cub = P([-0.196, 1.125, 0])
        f.raw(f'<ellipse cx="{cub[0]:.1f}" cy="{cub[1]:.1f}" rx="9" ry="7" fill="{LYMPH}" stroke="#fff" stroke-width="1.5"/>')
        ax = P([-0.14, 1.34, 0])
        f.raw(f'<rect x="{ax[0] - 62:.1f}" y="{ax[1] - 62:.1f}" width="124" height="124" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6 4"/>')
        spread(f, 50, [(('Lymph vessels along the cephalic vein', LYMPH), '沿头静脉的淋巴管', on(st, 'Cephalic vein', 0.7)), (('Lymph vessels along the basilic vein', LYMPH), '沿贵要静脉的淋巴管', on(st, 'Basilic vein', 0.35))], 300, 420, 1100)
        spread(f, 780, [('Axilla (enlarged on the right)', '腋窝（右侧放大）', (ax[0] + 62, ax[1])), (('Cubital nodes', LYMPH), '肘淋巴结', cub), ('Medial epicondyle', '内上髁', P(PT['Medial epicondyle of humerus']))], 90, 300, 1100)
        # enlarged axilla
        title(f, 1500, 130, 'Axillary lymph nodes: five groups', '腋淋巴结：五群')
        clip_begin(f, 1320, 170, 380, 560)
        s2 = Stage(f, 'ant', -0.125, -1.345, 1510, 450, 3300)
        limb(s2, scapula=True, thorax=True, forearm=False, op=0.8)
        s2.muscle('pectoralis-minor', op=0.4)
        vessels(s2, ['Axillary vein', 'Right subclavian vein'], VEIN, 5, op=0.7); vessels(s2, ['Axillary artery'], ARTERY, 4, op=0.5)
        f.end()
        Q = s2.P
        groups = {'pectoral': Q([-0.108, 1.305, 0]), 'subscapular': Q([-0.14, 1.29, 0]), 'humeral': Q([-0.15, 1.322, 0]), 'central': Q([-0.128, 1.332, 0]), 'apical': Q([-0.098, 1.392, 0])}
        def nodes(p):
            for dx, dy in [(-9, -5), (8, -7), (0, 8)]: f.raw(f'<ellipse cx="{p[0] + dx:.1f}" cy="{p[1] + dy:.1f}" rx="10" ry="7.5" fill="{LYMPH}" stroke="#fff" stroke-width="1.5"/>')
        for a, b in [('pectoral', 'central'), ('subscapular', 'central'), ('humeral', 'central'), ('central', 'apical')]:
            arrow(f, [lerp(groups[a], groups[b], 0.22), lerp(groups[a], groups[b], 0.78)], shade(LYMPH, 0.6), 2.4)
        for p in groups.values(): nodes(p)
        spread(f, 1130, [(('Humeral (lateral) nodes', LYMPH), '外侧（肱）淋巴结', groups['humeral']), (('Subscapular (posterior) nodes', LYMPH), '肩胛下（后）淋巴结', groups['subscapular'])], 110, 420, 700, size=13)
        spread(f, 1710, [(('Apical nodes', LYMPH), '尖淋巴结', groups['apical']), (('Central nodes', LYMPH), '中央淋巴结', groups['central']),
                         (('Pectoral (anterior) nodes', LYMPH), '胸肌（前）淋巴结', groups['pectoral']), (('Pectoralis minor', COLOR['pectoralis-minor']), '胸小肌', Q([-0.1, 1.345, 0]))], 90, 260, 700, size=13)
        steps_card(f, 1130, 770, 730, 'Order of drainage', '引流顺序', LYMPH, [
            ('Hand and forearm: vessels along the basilic vein pass the cubital nodes and reach the humeral nodes.', '手和前臂：沿贵要静脉的淋巴管经肘淋巴结到外侧淋巴结。'),
            ('Vessels along the cephalic vein reach the apical nodes.', '沿头静脉的淋巴管到尖淋巴结。'),
            ('Pectoral, subscapular and humeral nodes drain to the central nodes.', '胸肌、肩胛下和外侧淋巴结注入中央淋巴结。'),
            ('Central nodes drain to the apical nodes, then the subclavian lymph trunk carries lymph to the veins.', '中央淋巴结注入尖淋巴结，再经锁骨下干回到静脉。')])
        done(f)

    @fig('09')
    def cords():
        f = new('09')
        title(f, 565, 130, 'Nerves beside the arteries', '动脉旁的神经')
        clip_begin(f, 285, 170, 570, 1080)
        st = Stage(f, 'ant', -0.145, -1.27, 565, 700, 2400)
        limb(st, scapula=True, thorax=True, op=0.85)
        st.muscle('pectoralis-minor', fill=False, dash='6 5', op=0.6, w=1.2); st.muscle('coracobrachialis', op=0.35)
        P = st.P
        vessels(st, ['Right subclavian artery', 'Axillary artery', 'Brachial artery'], ARTERY, 5)
        for n in ['Roots of brachial plexus', 'Superior trunk of brachial plexus', 'Middle trunk of brachial plexus', 'Inferior trunk of brachial plexus']: st.cord(n, NERVE, 2.6, op=0.8)
        cord(f, [P([-0.062, 1.44, 0]), P([-0.09, 1.418, 0]), P([-0.111, 1.397, 0])], NERVE, 3)      # cords, simplified by hand
        cord(f, [P([-0.111, 1.397, 0]), P([-0.150, 1.35, 0]), P([-0.175, 1.31, 0])], NERVE, 3)      # musculocutaneous nerve to coracobrachialis
        vessels(st, ['Musculocutaneous nerve', 'Median nerve'], NERVE, 3.2); vessels(st, ['Ulnar nerve'], N2, 3.2)
        vessels(st, ['Radial nerve', 'Axillary nerve'], '#6b4a08', 3.0, dash='8 5')
        f.end()
        spread(f, 40, [(('Axillary nerve (behind)', '#6b4a08'), '腋神经（在后方）', on(st, 'Axillary nerve', 0.9)), (('Musculocutaneous nerve', NERVE), '肌皮神经', on(st, 'Musculocutaneous nerve', 0.3)),
                       (('Radial nerve (behind the humerus)', '#6b4a08'), '桡神经（在肱骨后方）', on(st, 'Radial nerve', 0.6)), (('Coracobrachialis', COLOR['coracobrachialis']), '喙肱肌', P([-0.172, 1.3, 0]))], 100, 300, 1150, size=13)
        spread(f, 870, [(('Roots and trunks of the brachial plexus', NERVE), '臂丛的根和干', P([-0.045, 1.455, 0])), (('Axillary artery', ARTERY), '腋动脉', on(st, 'Axillary artery', 0.4)),
                        (('Pectoralis minor (outline)', COLOR['pectoralis-minor']), '胸小肌（轮廓）', P([-0.1, 1.31, 0])),
                        (('Median nerve', NERVE), '正中神经', on(st, 'Median nerve', 0.22)), (('Brachial artery', ARTERY), '肱动脉', on(st, 'Brachial artery', 0.5)),
                        (('Ulnar nerve', N2), '尺神经', on(st, 'Ulnar nerve', 0.45))], 90, 240, 1150, size=13)
        # schematic of the three cords (proximal on the right, as in the anterior view of the right side)
        title(f, 1510, 130, 'Three cords around the axillary artery (schematic)', '三束围绕腋动脉（示意）')
        ay = 420
        cord(f, [(1850, ay + 28), (1640, ay + 28)], '#6b4a08', 5, dash='10 6'); cord(f, [(1640, ay + 28), (1560, ay + 80), (1500, ay + 170)], '#6b4a08', 4, dash='10 6'); cord(f, [(1640, ay + 28), (1420, ay + 120), (1200, ay + 190)], '#6b4a08', 4, dash='10 6')
        f.raw(f'<path d="M1850,{ay} L1170,{ay}" stroke="{ARTERY}" stroke-width="30" stroke-linecap="round" opacity=".85"/>')
        cord(f, [(1850, ay - 80), (1640, ay - 80)], NERVE, 5); cord(f, [(1640, ay - 80), (1400, ay - 150), (1200, ay - 170)], NERVE, 4); cord(f, [(1640, ay - 80), (1520, ay - 50), (1430, ay)], NERVE, 4)
        cord(f, [(1850, ay + 90), (1640, ay + 90)], N2, 5); cord(f, [(1640, ay + 90), (1520, ay + 55), (1430, ay)], N2, 4); cord(f, [(1640, ay + 90), (1400, ay + 110), (1200, ay + 100)], N2, 4)
        cord(f, [(1430, ay), (1170, ay)], NERVE, 5)
        f.text(1800, ay + 6, 'Axillary artery', 13, '#fff', 'middle', '700')
        label(f, 1700, ay - 110, 'Lateral cord', '外侧束', NERVE, 'start', 14); label(f, 1700, ay + 130, 'Medial cord', '内侧束', N2, 'start', 14)
        label(f, 1640, ay + 200, 'Posterior cord (behind the artery)', '后束（在动脉后方）', '#6b4a08', 'start', 13, to=(1760, ay + 30))
        label(f, 1140, ay - 200, 'Musculocutaneous nerve', '肌皮神经', NERVE, 'start', 13)
        label(f, 1140, ay - 50, 'Median nerve (two roots meet in front)', '正中神经（两根在动脉前会合）', NERVE, 'start', 13)
        label(f, 1140, ay + 72, 'Ulnar nerve', '尺神经', N2, 'start', 13)
        label(f, 1140, ay + 222, 'Radial nerve', '桡神经', '#6b4a08', 'start', 13)
        label(f, 1440, ay + 222, 'Axillary nerve', '腋神经', '#6b4a08', 'start', 13)
        steps_card(f, 1130, 720, 730, 'How the nerves change sides in the arm', '神经在上臂如何换位', NERVE, [
            ('Median nerve: starts lateral to the brachial artery, crosses in front of it half-way down, ends on its medial side.', '正中神经：起初在肱动脉外侧，在上臂中段从前方跨过，到肘部位于其内侧。'),
            ('Ulnar nerve: starts medial to the artery and leaves it at mid-arm through the medial intermuscular septum.', '尺神经：起初在动脉内侧，在上臂中段穿内侧肌间隔离开动脉。'),
            ('Radial nerve: goes behind the humerus with the profunda brachii artery.', '桡神经：伴肱深动脉转到肱骨后方。'),
            ('Musculocutaneous nerve: pierces coracobrachialis and leaves the bundle.', '肌皮神经：穿喙肱肌，离开血管神经束。')])
        done(f)
