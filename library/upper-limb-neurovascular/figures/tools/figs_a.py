"""Figures 01-04: the route as a whole, the axilla, and the five muscles of the chapter."""
from nvfig import *  # noqa: F401,F403


def register(fig):

    @fig('01')
    def overview():
        f = new('01')
        clip_begin(f, 40, 120, 1060, 1130)
        st = Stage(f, 'ant', -0.15, -1.09, 560, 690, 1380)
        limb(st, hand=True, scapula=True, thorax=True, op=0.9)
        st.muscle('teres-major', op=0.35); st.muscle('pectoralis-minor', fill=False, dash='6 5', op=0.6, w=1.2)
        vessels(st, TRUNK, ARTERY, 4.5); vessels(st, ARCHES, ARTERY, 3.0)
        f.end()
        cuts = [(1, st.P([-0.08, 1.412, 0])), (2, st.P([-0.135, 1.365, 0])), (3, st.P([-0.225, 1.09, 0]))]
        for k, p in cuts:
            f.raw(f'<path d="M{p[0] - 26:.1f},{p[1] - 10:.1f} L{p[0] + 26:.1f},{p[1] + 10:.1f}" stroke="{INK}" stroke-width="3"/>')
            num(f, p, k, ARTERY, dx=40, dy=-18)
        spread(f, 60, [(('Subclavian artery', ARTERY), '锁骨下动脉', on(st, 'Right subclavian artery', 0.3)), (('Axillary artery', ARTERY), '腋动脉', on(st, 'Axillary artery', 0.6)),
                       (('Brachial artery', ARTERY), '肱动脉', on(st, 'Brachial artery', 0.5)), (('Radial artery', ARTERY), '桡动脉', on(st, 'Radial artery', 0.5)),
                       (('Deep palmar arch', ARTERY), '掌深弓', on(st, 'Deep palmar arch', 0.6)), (('Superficial palmar arch', ARTERY), '掌浅弓', on(st, 'Superficial palmar arch', 0.45))], 86, 190, 1200)
        spread(f, 850, [('Lateral border of the first rib', '第 1 肋外侧缘', st.P([-0.078, 1.416, 0])), (('Pectoralis minor (outline)', COLOR['pectoralis-minor']), '胸小肌（轮廓）', st.P([-0.112, 1.33, 0])),
                        (('Teres major', COLOR['teres-major']), '大圆肌', st.P([-0.128, 1.318, 0])),
                        ('Neck of the radius', '桡骨颈', st.P(PT['Neck of radius'])), (('Ulnar artery', ARTERY), '尺动脉', on(st, 'Ulnar artery', 0.5))], 86, 190, 1200)
        y = steps_card(f, 1130, 140, 730, 'One trunk, three changes of name', '一条主干，三次改名', ARTERY, [
            ('Lateral border of the first rib: subclavian artery becomes axillary artery.', '第 1 肋外侧缘：锁骨下动脉改称腋动脉。'),
            ('Lower border of teres major: axillary artery becomes brachial artery.', '大圆肌下缘：腋动脉改称肱动脉。'),
            ('Neck of the radius: brachial artery divides into the radial and ulnar arteries.', '桡骨颈：肱动脉分为桡动脉和尺动脉。')])
        steps_card(f, 1130, y + 6, 730, 'Five passages', '五个通道', GOLD, [
            ('Axilla: artery, vein, cords of the brachial plexus and lymph nodes.', '腋窝：动脉、静脉、臂丛各束和淋巴结。'),
            ('Medial side of the arm: brachial artery with the median nerve.', '上臂内侧：肱动脉和正中神经。'),
            ('Cubital fossa: radial nerve, biceps tendon, brachial artery, median nerve.', '肘窝：桡神经、肱二头肌腱、肱动脉、正中神经。'),
            ('Forearm planes: four strands, each between two muscle layers.', '前臂肌间平面：四股，各走在两层肌肉之间。'),
            ('Wrist: carpal tunnel (median nerve) and ulnar canal (ulnar nerve and artery).', '腕部：腕管（正中神经）和腕尺管（尺神经和尺动脉）。')])
        done(f)

    @fig('02')
    def axilla():
        f = new('02', 2060)
        title(f, 560, 130, 'Anterior view', '前面观')
        clip_begin(f, 290, 170, 545, 1070)
        st = Stage(f, 'ant', -0.118, -1.32, 560, 700, 3000)
        limb(st, scapula=True, thorax=True, forearm=False, op=0.9)
        st.muscle('serratus-anterior', op=0.25); st.muscle('subscapularis', op=0.3); st.muscle('latissimus-dorsi', op=0.3); st.muscle('teres-major', op=0.4)
        st.muscle('coracobrachialis', op=0.45)
        st.muscle('pectoralis-minor', op=0.5); st.muscle('subclavius', op=0.6)
        st.muscle('pectoralis-major', fill=False, dash='7 5', op=0.5, w=1.2)
        vessels(st, ['Right subclavian vein', 'Axillary vein'], VEIN, 6.0, op=0.85)
        vessels(st, ['Right subclavian artery', 'Axillary artery', 'Brachial artery'], ARTERY, 5.0)
        vessels(st, ['Median nerve', 'Ulnar nerve', 'Radial nerve', 'Musculocutaneous nerve'], NERVE, 3.0)
        f.end()
        spread(f, 50, [(('Pectoralis major (outline)', COLOR['pectoralis-major']), '胸大肌（轮廓）', st.P([-0.06, 1.36, 0])), (('Subclavius', COLOR['subclavius']), '锁骨下肌', mid(st, 'Subclavius muscle')),
                       (('Pectoralis minor', COLOR['pectoralis-minor']), '胸小肌', st.P([-0.1, 1.325, 0])), (('Serratus anterior', COLOR['serratus-anterior']), '前锯肌', st.P([-0.098, 1.25, 0])),
                       (('Axillary vein', VEIN), '腋静脉', on(st, 'Axillary vein', 0.45))], 84, 240, 1180)
        spread(f, 850, [('Coracoid process', '喙突', st.P(PT['Coracoid process'])), (('Axillary artery', ARTERY), '腋动脉', on(st, 'Axillary artery', 0.75)),
                        (('Coracobrachialis', COLOR['coracobrachialis']), '喙肱肌', st.P([-0.168, 1.33, 0])), (('Teres major', COLOR['teres-major']), '大圆肌', st.P([-0.15, 1.293, 0])),
                        (('Latissimus dorsi', COLOR['latissimus-dorsi']), '背阔肌', st.P([-0.135, 1.24, 0])), (('Nerves of the brachial plexus', NERVE), '臂丛的神经', on(st, 'Median nerve', 0.08))], 84, 240, 1180)
        # schematic cross-section: anterior up, lateral to the right of the drawing (right axilla seen from below)
        title(f, 1600, 130, 'Cross-section (schematic)', '横断面（示意）')
        ox, oy = 1170, 250
        def wall(x, y, w, h, col, en, zh, anchor='middle', tx=None, ty=None):
            f.box(x, y, w, h, col, tint(col))
            label(f, tx if tx is not None else x + w / 2, ty if ty is not None else y + h / 2 - 4, en, zh, shade(col, 0.55), anchor, 14)
        wall(ox + 110, oy, 560, 62, COLOR['pectoralis-major'], 'Anterior wall: pectoralis major', '前壁：胸大肌')
        wall(ox + 190, oy + 70, 400, 50, COLOR['pectoralis-minor'], 'pectoralis minor, clavipectoral fascia', '胸小肌、锁胸筋膜')
        wall(ox + 110, oy + 520, 560, 62, COLOR['subscapularis'], 'Posterior wall: subscapularis', '后壁：肩胛下肌')
        wall(ox + 190, oy + 462, 400, 50, COLOR['latissimus-dorsi'], 'teres major, latissimus dorsi', '大圆肌、背阔肌')
        wall(ox - 40, oy + 130, 140, 322, COLOR['serratus-anterior'], 'Medial wall', '内侧壁', 'middle', ox + 30, oy + 240)
        f.bi(ox + 30, oy + 300, 'serratus anterior', '前锯肌', 12, shade(COLOR['serratus-anterior'], 0.55), 'middle')
        f.bi(ox + 30, oy + 345, 'and upper ribs', '和上位肋', 12, shade(COLOR['serratus-anterior'], 0.55), 'middle')
        f.circle(ox + 750, oy + 290, 78, BONE, BONE_E, 2)
        label(f, ox + 750, oy + 276, 'Humerus', '肱骨', INK, 'middle', 14)
        f.bi(ox + 750, oy + 316, 'intertubercular sulcus', '结节间沟', 11, INK, 'middle')
        wall(ox + 610, oy + 150, 110, 60, COLOR['coracobrachialis'], 'Lateral wall', '外侧壁', 'middle')
        label(f, ox + 690, oy + 400, 'Coracobrachialis, short head of biceps brachii', '喙肱肌、肱二头肌短头', shade(COLOR['coracobrachialis'], 0.55), 'middle', 13, to=(ox + 665, oy + 212))
        f.raw(f'<ellipse cx="{ox + 385}" cy="{oy + 290}" rx="235" ry="140" fill="#f6ecc9" stroke="#c9b97a" stroke-width="1.5" stroke-dasharray="6 5"/>')
        f.circle(ox + 430, oy + 290, 26, ARTERY, '#fff', 2); f.text(ox + 430, oy + 296, 'A', 16, '#fff', 'middle', '700')
        f.circle(ox + 330, oy + 300, 32, VEIN, '#fff', 2); f.text(ox + 330, oy + 306, 'V', 16, '#fff', 'middle', '700')
        for dx, dy, t in [(52, -20, 'L'), (-30, -44, 'M'), (10, 50, 'P')]:
            f.circle(ox + 430 + dx, oy + 290 + dy, 15, NERVE, '#fff', 2); f.text(ox + 430 + dx, oy + 295 + dy, t, 13, '#fff', 'middle', '700')
        for dx, dy in [(-150, -40), (-110, 60), (-40, 95), (90, 80), (-60, -90)]:
            f.raw(f'<ellipse cx="{ox + 385 + dx}" cy="{oy + 290 + dy}" rx="13" ry="9" fill="{LYMPH}" opacity=".8"/>')
        f.raw(f'<path d="M{ox + 250},{oy + 660} L{ox + 250},{oy + 610} M{ox + 250},{oy + 660} L{ox + 310},{oy + 660}" stroke="{INK}" stroke-width="2" fill="none"/>')
        f.bi(ox + 250, oy + 596, 'anterior', '前', 12, INK, 'middle'); f.bi(ox + 318, oy + 658, 'lateral', '外侧', 12, INK, 'start')
        y = oy + 720
        for col, t, en, zh in [(ARTERY, 'A', 'Axillary artery', '腋动脉'), (VEIN, 'V', 'Axillary vein, medial to the artery', '腋静脉，在动脉内侧'),
                               (NERVE, 'L M P', 'Lateral, medial and posterior cords', '臂丛外侧束、内侧束和后束'), (LYMPH, '', 'Axillary lymph nodes in the fat', '脂肪中的腋淋巴结')]:
            f.circle(ox + 30, y - 6, 13, col, '#fff', 2)
            label(f, ox + 56, y - 8, en, zh, INK, 'start', 14); y += 62
        card(f, ox + 420, oy + 700, 440, 'Apex: clavicle in front, first rib medially, superior border of the scapula behind. Base: skin and fascia of the armpit.',
             '尖：前为锁骨，内侧为第 1 肋，后为肩胛骨上缘。底：腋窝的皮肤和筋膜。', INK, 13)
        done(f)

    @fig('03')
    def pectoral():
        f = new('03')
        clip_begin(f, 285, 120, 570, 1130)
        st = Stage(f, 'ant', -0.11, -1.32, 565, 660, 2600)
        limb(st, scapula=True, thorax=True, forearm=False, op=0.9)
        st.muscle('pectoralis-major', op=0.45, w=1.3)
        st.muscle('pectoralis-minor', op=0.8); st.muscle('subclavius', op=0.85)
        f.end()
        P = st.P
        mark(f, [P([-0.035, 1.414, 0]), P([-0.085, 1.418, 0])], 'PM'); mark(f, [P([-0.012, 1.39, 0]), P([-0.02, 1.32, 0]), P([-0.045, 1.245, 0])], 'PM')
        mark(f, [P([-0.19, 1.36, 0]), P([-0.196, 1.325, 0])], 'PM', 'i')
        mark(f, [P([-0.075, 1.345, 0]), P([-0.085, 1.31, 0]), P([-0.098, 1.275, 0])], 'Pm'); mark(f, [P(PT['Coracoid process'])], 'Pm', 'i')
        mark(f, [P([-0.04, 1.408, 0])], 'Sc', at=P([-0.04, 1.396, 0])); mark(f, [P([-0.09, 1.418, 0]), P([-0.115, 1.416, 0])], 'Sc', 'i', at=P([-0.112, 1.404, 0]))
        spread(f, 60, [('Clavicle', '锁骨', P([-0.13, 1.41, 0])), (('Clavicular head of pectoralis major', COLOR['pectoralis-major']), '胸大肌锁骨头', P([-0.075, 1.4, 0])),
                       (('Sternocostal head of pectoralis major', COLOR['pectoralis-major']), '胸大肌胸肋头', P([-0.05, 1.33, 0])), ('Sternum', '胸骨', P([-0.004, 1.3, 0])),
                       (('Abdominal part of pectoralis major', COLOR['pectoralis-major']), '胸大肌腹部', P([-0.07, 1.225, 0]))], 90, 200, 1200)
        spread(f, 850, [(('Subclavius', COLOR['subclavius']), '锁骨下肌', P([-0.07, 1.413, 0])), ('Coracoid process', '喙突', P([-0.14, 1.393, 0])),
                        ('Intertubercular sulcus', '结节间沟', P([-0.186, 1.37, 0])), (('Pectoralis minor', COLOR['pectoralis-minor']), '胸小肌', P([-0.108, 1.33, 0])),
                        ('Third to fifth ribs', '第 3–5 肋', P([-0.1, 1.27, 0]))], 90, 200, 1200)
        y = legend_oi(f, 1130, 150, [
            ('pectoralis-major', 'medial half of the clavicle; sternum and costal cartilages 1–6; sheath of rectus abdominis', '锁骨内侧半；胸骨和第 1–6 肋软骨；腹直肌鞘', 'lateral lip of the intertubercular sulcus of the humerus', '肱骨结节间沟外侧唇'),
            ('pectoralis-minor', 'third to fifth ribs, near their costal cartilages', '第 3–5 肋，靠近肋软骨处', 'medial border and superior surface of the coracoid process', '喙突内侧缘和上面'),
            ('subclavius', 'first rib at its junction with the costal cartilage', '第 1 肋的肋骨与肋软骨交界处', 'groove on the inferior surface of the middle third of the clavicle', '锁骨中 1/3 下面的沟')], wrap_at=62)
        card(f, 1130, (y or 760) + 20, 730, 'Pectoralis major forms the anterior wall of the axilla and the anterior axillary fold. Pectoralis minor crosses in front of the axillary artery and divides it into three parts. Subclavius lies between the clavicle and the first rib, in front of the subclavian vessels.',
             '胸大肌构成腋窝前壁和腋前襞。胸小肌从腋动脉前方越过，把它分成三段。锁骨下肌在锁骨和第 1 肋之间、锁骨下血管前方。', INK, 14)
        key_oi(f, 1130, 1180)
        done(f)

    @fig('04')
    def lat_and_pb():
        f = new('04', 2060)
        title(f, 520, 130, 'Latissimus dorsi, posterior view', '背阔肌，后面观')
        clip_begin(f, 230, 170, 500, 1070)
        st = Stage(f, 'post', 0.095, -1.16, 470, 700, 1750)
        for n in ['Hip bone', 'Sacrum'] + ['Vertebra ' + v for v in ['L5', 'L4', 'L3', 'L2', 'L1', 'T12', 'T11', 'T10', 'T9', 'T8', 'T7', 'T6', 'T5', 'T4', 'T3', 'T2', 'T1', 'C7']]: st.bone(n, 1.1, 0.9, outer=True)
        for n in ['Twelfth', 'Eleventh', 'Tenth', 'Ninth', 'Eighth', 'Seventh', 'Sixth', 'Fifth', 'Fourth', 'Third', 'Second', 'First']: st.bone(n + ' rib', 1.0, 0.8, outer=True)
        limb(st, scapula=True, forearm=False, op=0.95)
        st.muscle('latissimus-dorsi', op=0.6)
        f.end()
        P = st.P
        mark(f, [P([-0.004, 1.27, 0]), P([-0.004, 1.17, 0]), P([-0.01, 1.03, 0]), P([-0.06, 0.985, 0])], 'LD')
        mark(f, [P([-0.168, 1.365, 0]), P([-0.172, 1.34, 0])], 'LD', 'i')
        spread(f, 50, [('Spinous processes of T7 to T12', 'T7–T12 棘突', P([0.0, 1.23, 0])), ('Thoracolumbar fascia', '胸腰筋膜', P([-0.03, 1.07, 0])), ('Iliac crest', '髂嵴', P([-0.08, 0.99, 0]))], 90, 500, 1180, size=13)
        spread(f, 745, [('Humerus', '肱骨', P([-0.19, 1.3, 0])), ('Inferior angle of the scapula', '肩胛骨下角', P(PT['Inferior angle of scapula'])), (('Latissimus dorsi', COLOR['latissimus-dorsi']), '背阔肌', P([-0.09, 1.16, 0])),
                        ('Ninth to twelfth ribs', '第 9–12 肋', P([-0.12, 1.1, 0]))], 90, 260, 1180, size=13)
        # palmaris brevis on the palm (hand-drawn: the model has no palmaris brevis)
        title(f, 1290, 130, 'Palmaris brevis, palm', '掌短肌，手掌')
        clip_begin(f, 1130, 170, 330, 640)
        s2 = Stage(f, 'ant', -0.262, -0.80, 1290, 500, 3000)
        limb(s2, humerus=False, hand=True, op=0.9)
        s2.shape('Palmar aponeurosis', '#9a8f78', '#e9e1cf', 1.2, op=0.45, outer=True)
        s2.shape('Flexor retinaculum of wrist', LIG, tint(LIG), 1.4, op=0.9, outer=True)
        Q = s2.P
        col = COLOR['palmaris-brevis']
        o_pts = [Q([-0.254, 0.856, 0]), Q([-0.257, 0.838, 0]), Q([-0.259, 0.822, 0])]; i_pts = [Q([-0.2335, 0.85, 0]), Q([-0.2335, 0.834, 0]), Q([-0.234, 0.818, 0])]
        d = 'M' + ' L'.join('%.1f,%.1f' % p for p in o_pts + i_pts[::-1]) + 'Z'
        f.path(d, col, 1.6, tint(col), op=0.85)
        for a, b in zip(o_pts, i_pts): f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{col}" stroke-width="1.2" opacity=".7"/>')
        s2.cord('Ulnar artery', ARTERY, 2.4, op=0.6); s2.cord('Ulnar nerve', NERVE, 2.4, op=0.7)
        f.end()
        mark(f, o_pts, 'PB'); mark(f, i_pts, 'PB', 'i', at=(i_pts[1][0] + 26, i_pts[1][1]))
        spread(f, 960, [(('Flexor retinaculum', LIG), '屈肌支持带', Q([-0.268, 0.862, 0])), ('Palmar aponeurosis', '掌腱膜', Q([-0.268, 0.81, 0]))], 90, 300, 760, size=13)
        spread(f, 1470, [(('Palmaris brevis', col), '掌短肌', Q([-0.245, 0.836, 0])), ('Pisiform', '豌豆骨', Q([-0.244, 0.847, 0])), ('Skin of the medial border of the palm', '手掌内侧缘皮肤', Q([-0.232, 0.826, 0]))], 90, 260, 760, size=13)
        y = legend_oi(f, 1700, 170, [
            ('latissimus-dorsi', 'spinous processes of T7–T12, thoracolumbar fascia, posterior third of the iliac crest, ribs 9–12, inferior angle of the scapula', 'T7–T12 棘突、胸腰筋膜、髂嵴后 1/3、第 9–12 肋、肩胛骨下角', 'floor of the intertubercular sulcus of the humerus', '肱骨结节间沟底'),
            ('palmaris-brevis', 'flexor retinaculum and medial margin of the palmar aponeurosis', '屈肌支持带和掌腱膜内侧缘', 'dermis of the skin on the medial border of the palm', '手掌内侧缘皮肤的真皮')], wrap_at=40)
        card(f, 960, 860, 1060, 'Latissimus dorsi wraps round teres major to form the posterior axillary fold. Palmaris brevis lies under the skin over the ulnar canal, superficial to the ulnar artery and ulnar nerve; it is drawn by hand because the model has no palmaris brevis.',
             '背阔肌绕过大圆肌构成腋后襞。掌短肌在腕尺管表面的皮下，位于尺动脉和尺神经浅面；模型里没有掌短肌，此处为手绘。', INK, 14)
        key_oi(f, 960, 1040)
        done(f)
