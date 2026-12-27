"""Figures 14-17: cutaneous nerves and dermatomes, pulse points, the thoracic outlet and the acupoints."""
from nvfig import *  # noqa: F401,F403

PROFILE = [(230, 78), (560, 62), (900, 42)]


def _w(y):
    for (y0, w0), (y1, w1) in zip(PROFILE, PROFILE[1:]):
        if y <= y1: return w0 + (w1 - w0) * (y - y0) / (y1 - y0)
    return PROFILE[-1][1]


def _strip(f, ox, y0, y1, side, col, op=0.55):
    """Lateral (side=-1) or medial (side=+1) half of the schematic limb between two heights."""
    pts = [(ox, y0), (ox + side * _w(y0), y0), (ox + side * _w(y1), y1), (ox, y1)]
    f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % p for p in pts) + f'Z" fill="{col}" fill-opacity="{op}" stroke="#fff" stroke-width="2"/>')
    return (ox + side * _w((y0 + y1) / 2) * 0.55, (y0 + y1) / 2)


def _hand(f, ox, lat, med, thumb=None, mid_col=None):
    """Palm and fingers; lateral three and a half digits in `lat`, medial one and a half in `med` (mid_col = index and middle)."""
    def rect(x, y, w, h, col, rot=None):
        tr = f' transform="rotate({rot[0]} {rot[1]} {rot[2]})"' if rot else ''
        f.raw(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="10" fill="{col}" fill-opacity=".55" stroke="#fff" stroke-width="2"{tr}/>')
    rect(ox - 56, 905, 70, 100, mid_col or lat); rect(ox + 14, 905, 42, 100, med)
    rect(ox - 86, 925, 28, 95, thumb or lat, (28, ox - 60, 925))
    for k, (x, h) in enumerate([(ox - 55, 105), (ox - 27, 120)]): rect(x, 1010, 25, h, mid_col or lat)
    rect(ox + 1, 1010, 12, 110, mid_col or lat); rect(ox + 13, 1010, 13, 110, med); rect(ox + 29, 1010, 25, 85, med)


def _outline(f, ox):
    L = [(ox - _w(y), y) for y, _ in PROFILE]; R = [(ox + _w(y), y) for y, _ in PROFILE]
    f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % p for p in L + R[::-1]) + f'Z" fill="{SKIN_F}" stroke="{SKIN}" stroke-width="2"/>')


def register(fig):

    @fig('14')
    def cutaneous():
        f = new('14')
        C = {'sc': '#9aa7b5', 'ax': '#c2573a', 'rad': '#8f5f0a', 'icb': '#7a5aa6', 'mca': '#3d5fa8', 'lcf': '#c69014', 'mcf': '#2f7f8f', 'med': '#d18b2c', 'uln': '#3f8f5f'}
        ox = 520
        title(f, ox, 130, 'Cutaneous nerves', '皮神经')
        _outline(f, ox)
        f.raw(f'<ellipse cx="{ox - 20}" cy="222" rx="96" ry="42" fill="{C["sc"]}" fill-opacity=".55" stroke="#fff" stroke-width="2"/>')
        a = _strip(f, ox, 250, 390, -1, C['ax']); b = _strip(f, ox, 390, 560, -1, C['rad'])
        c = _strip(f, ox, 250, 380, 1, C['icb']); d = _strip(f, ox, 380, 560, 1, C['mca'])
        e = _strip(f, ox, 560, 900, -1, C['lcf']); g = _strip(f, ox, 560, 900, 1, C['mcf'])
        _hand(f, ox, C['med'], C['uln'])
        spread(f, 40, [((('Supraclavicular nerves (C3–C4)'), C['sc']), '锁骨上神经（C3–C4）', (ox - 60, 215)), (('Upper lateral cutaneous nerve of the arm', C['ax']), '臂外侧上皮神经（腋神经）', a),
                       (('Lower lateral cutaneous nerve of the arm', C['rad']), '臂外侧下皮神经（桡神经）', b), (('Lateral cutaneous nerve of the forearm', C['lcf']), '前臂外侧皮神经（肌皮神经）', e),
                       (('Median nerve', C['med']), '正中神经：外侧三个半指', (ox - 30, 960))], 110, 200, 1150, size=13)
        spread(f, 640, [(('Intercostobrachial nerve (T2)', C['icb']), '肋间臂神经（T2）', c), (('Medial cutaneous nerve of the arm', C['mca']), '臂内侧皮神经', d),
                        (('Medial cutaneous nerve of the forearm', C['mcf']), '前臂内侧皮神经', g), (('Ulnar nerve', C['uln']), '尺神经：内侧一个半指', (ox + 36, 960))], 110, 300, 1150, size=13)
        ox = 1180
        title(f, ox, 130, 'Dermatomes', '皮节')
        D = {'C4': '#9aa7b5', 'C5': '#c2573a', 'C6': '#c69014', 'C7': '#3f8f5f', 'C8': '#3d5fa8', 'T1': '#2f7f8f', 'T2': '#7a5aa6'}
        _outline(f, ox)
        f.raw(f'<ellipse cx="{ox - 20}" cy="222" rx="96" ry="42" fill="{D["C4"]}" fill-opacity=".55" stroke="#fff" stroke-width="2"/>')
        pos = {'C4': (ox - 20, 228)}
        pos['C5'] = _strip(f, ox, 250, 560, -1, D['C5']); pos['T2'] = _strip(f, ox, 250, 560, 1, D['T2'])
        pos['C6'] = _strip(f, ox, 560, 900, -1, D['C6']); pos['T1'] = _strip(f, ox, 560, 900, 1, D['T1'])
        _hand(f, ox, D['C6'], D['C8'], thumb=D['C6'], mid_col=D['C7'])
        pos['C7'] = (ox - 28, 1060); pos['C8'] = (ox + 38, 1040)
        for k, p in pos.items():
            f.circle(p[0], p[1], 17, '#fff', D[k], 2); f.text(p[0], p[1] + 5, k, 13, shade(D[k], 0.6), 'middle', '700')
        f.bi(ox - 150, 300, 'lateral', '外侧', 12, INK, 'end'); f.bi(ox + 150, 300, 'medial', '内侧', 12, INK, 'start')
        y = card(f, 1420, 160, 440, 'A cutaneous nerve map shows which named nerve supplies the skin. A dermatome map shows which spinal segment supplies it, whichever nerve carries the fibres.',
                 '皮神经图表示皮肤由哪条神经支配；皮节图表示由哪个脊髓节段支配，不论纤维走哪条神经。', INK, 14, title=('Two different maps', '两张不同的图'))
        y = card(f, 1420, y + 6, 440, 'Back of the limb, not shown: the posterior cutaneous nerves of the arm and forearm and the superficial branch of the radial nerve (lateral back of the hand), all from the radial nerve; the dorsal branch of the ulnar nerve (medial back of the hand).',
                 '上肢后面（未画出）：臂后皮神经、前臂后皮神经和桡神经浅支（手背外侧部），都来自桡神经；尺神经手背支（手背内侧部）。', INK, 13)
        card(f, 1420, y + 6, 440, 'Borders are drawn as straight lines; real territories overlap and vary between people.', '分界画成直线；实际分布相互重叠，且因人而异。', INK, 13)
        done(f)

    @fig('15')
    def pulses():
        f = new('15')
        clip_begin(f, 285, 120, 570, 1130)
        st = Stage(f, 'ant', -0.15, -1.09, 560, 690, 1380)
        limb(st, hand=True, scapula=True, thorax=True, op=0.85)
        vessels(st, TRUNK, ARTERY, 4.0); vessels(st, ARCHES, ARTERY, 2.6)
        f.end()
        pts = [on(st, 'Axillary artery', 0.95), on(st, 'Brachial artery', 0.4), on(st, 'Brachial artery', 0.95), on(st, 'Radial artery', 0.88), on(st, 'Radial artery', 1.0), on(st, 'Ulnar artery', 0.95)]
        side = [-1, 1, 1, -1, -1, 1]
        for k, (p, sd) in enumerate(zip(pts, side), 1):
            f.raw(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="13" fill="none" stroke="{ARTERY}" stroke-width="2.5"/><circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="20" fill="none" stroke="{ARTERY}" stroke-width="1.2" opacity=".6"/>')
            num(f, p, k, ARTERY, dx=sd * 42, dy=(14 if k == 5 else (-14 if k == 4 else 0)))
        spread(f, 50, [(('Axillary artery', ARTERY), '腋动脉', on(st, 'Axillary artery', 0.5)), (('Radial artery', ARTERY), '桡动脉', on(st, 'Radial artery', 0.5)), ('Anatomical snuffbox', '鼻烟窝', (pts[4][0] - 22, pts[4][1] + 6))], 90, 250, 1180)
        spread(f, 860, [(('Brachial artery', ARTERY), '肱动脉', on(st, 'Brachial artery', 0.65)), ('Biceps tendon (medial edge)', '肱二头肌腱（内侧缘）', st.P([-0.226, 1.105, 0])), (('Ulnar artery', ARTERY), '尺动脉', on(st, 'Ulnar artery', 0.6))], 90, 250, 1180)
        steps_card(f, 1160, 140, 700, 'Six places to feel a pulse', '六个脉搏点', ARTERY, [
            ('Axillary artery: centre of the armpit, with the arm by the side.', '腋动脉：腋窝中央，上臂垂于体侧时摸。'),
            ('Brachial artery in the arm: in the groove medial to biceps brachii, pressed against the humerus.', '上臂的肱动脉：肱二头肌内侧沟内，压向肱骨。'),
            ('Brachial artery at the elbow: just medial to the biceps tendon; the stethoscope goes here for blood pressure.', '肘部的肱动脉：紧靠肱二头肌腱内侧；量血压时听诊器放在这里。'),
            ('Radial artery at the wrist: just lateral to the flexor carpi radialis tendon.', '腕部的桡动脉：紧靠桡侧腕屈肌腱外侧。'),
            ('Radial artery in the anatomical snuffbox: on the floor of the hollow between the thumb tendons.', '鼻烟窝内的桡动脉：在拇指肌腱之间凹陷的底部。'),
            ('Ulnar artery at the wrist: at the proximal wrist crease, lateral to the ulnar nerve.', '腕部的尺动脉：腕近侧横纹处，尺神经的外侧。')])
        done(f)

    @fig('16')
    def outlet():
        f = new('16')
        clip_begin(f, 285, 120, 570, 1130)
        st = Stage(f, 'ant', -0.085, -1.41, 565, 620, 3300)
        for n in ['Vertebra T2', 'Vertebra T1', 'Vertebra C7']: st.bone(n, 1.1, 0.8, outer=True)
        limb(st, scapula=True, thorax=True, forearm=False, op=0.9)
        st.muscle('scalenus-medius', op=0.45, col='#8a6d3b'); st.muscle('scalenus-anterior', op=0.55, col='#a8894f')
        st.muscle('pectoralis-minor', op=0.5); st.muscle('subclavius', op=0.7)
        vessels(st, ['Right subclavian vein', 'Axillary vein'], VEIN, 6, op=0.85); vessels(st, ['Right subclavian artery', 'Axillary artery'], ARTERY, 5.5)
        for n in ['Roots of brachial plexus', 'Superior trunk of brachial plexus', 'Middle trunk of brachial plexus', 'Inferior trunk of brachial plexus', 'Posterior cord of brachial plexus']: st.cord(n, NERVE, 3)
        P = st.P
        cord(f, [P([-0.058, 1.445, 0]), P([-0.085, 1.42, 0]), P([-0.111, 1.397, 0]), P([-0.135, 1.372, 0])], NERVE, 3.4)  # trunks to cords, simplified by hand
        f.end()
        sp = {1: P([-0.045, 1.44, 0]), 2: P([-0.08, 1.418, 0]), 3: P([-0.128, 1.378, 0])}
        for k, p in sp.items():
            f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="44" ry="34" fill="#fff" fill-opacity=".3" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')
            num(f, (p[0], p[1] - 50), k, GOLD)
        spread(f, 40, [('Coracoid process', '喙突', P(PT['Coracoid process'])), ('Clavicle', '锁骨', P([-0.12, 1.41, 0])), (('Pectoralis minor', COLOR['pectoralis-minor']), '胸小肌', P([-0.112, 1.345, 0])),
                       (('Axillary vein', VEIN), '腋静脉', on(st, 'Axillary vein', 0.5))], 100, 380, 1150, size=13)
        spread(f, 870, [(('Middle scalene', '#8a6d3b'), '中斜角肌', mid(st, 'Scalenus medius muscle')), (('Anterior scalene', '#a8894f'), '前斜角肌', mid(st, 'Scalenus anterior muscle')),
                        (('Brachial plexus', NERVE), '臂丛', P([-0.04, 1.458, 0])), (('Subclavian artery', ARTERY), '锁骨下动脉', on(st, 'Right subclavian artery', 0.4)),
                        (('Subclavian vein', VEIN), '锁骨下静脉', on(st, 'Right subclavian vein', 0.6)), (('Subclavius', COLOR['subclavius']), '锁骨下肌', mid(st, 'Subclavius muscle')), ('First rib', '第 1 肋', P([-0.03, 1.412, 0]))], 88, 200, 1150, size=13)
        steps_card(f, 1160, 140, 700, 'Three narrow places', '三个狭窄处', GOLD, [
            ('Interscalene triangle: anterior scalene in front, middle scalene behind, first rib below. Brachial plexus and subclavian artery.',
             '斜角肌间隙：前为前斜角肌，后为中斜角肌，下为第 1 肋。通过臂丛和锁骨下动脉。'),
            ('Costoclavicular space: clavicle and subclavius above, first rib below. Subclavian vein, subclavian artery and brachial plexus.',
             '肋锁间隙：上为锁骨和锁骨下肌，下为第 1 肋。通过锁骨下静脉、锁骨下动脉和臂丛。'),
            ('Space under pectoralis minor: below the coracoid process, behind the pectoralis minor tendon. Axillary artery, axillary vein and the cords of the brachial plexus.',
             '胸小肌下间隙：喙突下方、胸小肌腱后方。通过腋动脉、腋静脉和臂丛各束。')])
        done(f)

    @fig('17')
    def acupoints():
        f = new('17')
        clip_begin(f, 285, 120, 570, 1130)
        st = Stage(f, 'ant', -0.15, -1.09, 560, 690, 1380)
        limb(st, hand=True, scapula=True, thorax=True, op=0.85)
        st.cord('Cephalic vein', VEIN, 2.2, op=0.5)
        vessels(st, TRUNK, ARTERY, 3.2, op=0.8); vessels(st, ['Median nerve'], NERVE, 2.6, op=0.85); vessels(st, ['Ulnar nerve'], N2, 2.6, op=0.85)
        st.cord('Superficial branch of radial nerve', '#6b4a08', 2.2, splines=[0], op=0.8)
        f.end()
        P = st.P
        cun = (1.10 - 0.86) / 12
        pts = {'HT1': on(st, 'Axillary artery', 0.95), 'HT2': P([-0.186, 1.10 + 3 * (1.335 - 1.10) / 9, 0]), 'PC3': on(st, 'Brachial artery', 0.96),
               'PC4': P([-0.243, 0.86 + 5 * cun, 0]), 'LU7': P([-0.291, 0.86 + 1.5 * cun, 0]), 'LU8': P([-0.2835, 0.86 + cun, 0]), 'LU9': P([-0.281, 0.86, 0]), 'HT7': P([-0.251, 0.86, 0])}
        left = {'LU7': -1, 'LU8': -1, 'LU9': -1, 'HT1': -1}
        for code, p in pts.items():
            sd = left.get(code, 1)
            point(f, p[0], p[1], code, r=6, dx=sd * 12, dy={'LU7': -8, 'LU8': 5, 'LU9': 24}.get(code, 5), anchor='end' if sd < 0 else 'start')
        spread(f, 50, [(('Axillary artery', ARTERY), '腋动脉', on(st, 'Axillary artery', 0.5)), (('Cephalic vein', VEIN), '头静脉', on(st, 'Cephalic vein', 0.3)),
                       (('Superficial branch of the radial nerve', '#6b4a08'), '桡神经浅支', on(st, 'Superficial branch of radial nerve', 0.35)), (('Radial artery', ARTERY), '桡动脉', on(st, 'Radial artery', 0.6))], 100, 250, 1100, size=13)
        spread(f, 860, [(('Brachial artery', ARTERY), '肱动脉', on(st, 'Brachial artery', 0.25)), (('Median nerve', NERVE), '正中神经', on(st, 'Median nerve', 0.72)),
                        (('Ulnar nerve', N2), '尺神经', on(st, 'Ulnar nerve', 0.75)), (('Ulnar artery', ARTERY), '尺动脉', on(st, 'Ulnar artery', 0.75))], 100, 400, 1100, size=13)
        rows = [('HT1 Jiquan 极泉', 'centre of the armpit, over the axillary artery', '腋窝中央，腋动脉搏动处'), ('HT2 Qingling 青灵', '3 cun above the cubital crease, groove medial to biceps brachii: brachial artery', '肘横纹上 3 寸，肱二头肌内侧沟：肱动脉'),
                ('PC3 Quze 曲泽', 'cubital crease, medial to the biceps tendon: brachial artery and median nerve', '肘横纹上，肱二头肌腱尺侧：肱动脉和正中神经'),
                ('PC4 Ximen 郄门', '5 cun above the wrist crease, between palmaris longus and flexor carpi radialis: median nerve', '腕横纹上 5 寸，掌长肌腱与桡侧腕屈肌腱之间：正中神经'),
                ('LU7 Lieque 列缺', '1.5 cun above the wrist crease, radial edge of the radius: cephalic vein, superficial radial nerve', '腕横纹上 1.5 寸，桡骨桡侧缘：头静脉、桡神经浅支'),
                ('LU8 Jingqu 经渠', '1 cun above the wrist crease, between the radial styloid process and the radial artery', '腕横纹上 1 寸，桡骨茎突与桡动脉之间'),
                ('LU9 Taiyuan 太渊', 'radial end of the wrist crease, over the radial artery', '腕横纹桡侧端，桡动脉搏动处'),
                ('HT7 Shenmen 神门', 'ulnar end of the wrist crease, radial to flexor carpi ulnaris: ulnar nerve and artery', '腕横纹尺侧端，尺侧腕屈肌腱桡侧：尺神经和尺动脉')]
        y = 150
        for head, en, zh in rows:
            f.circle(1176, y + 6, 7, '#c0392b', '#fff', 2)
            f.text(1196, y + 11, head, 15, '#a3271a', 'start', '700')
            for ln in wrap(en, 92): y += 20; f.text(1196, y + 11, ln, 13, INK, 'start', '600')
            y += 19; f.text(1196, y + 11, zh, 12, ZH, 'start', '400', 'zh-CN')
            TEXTS.setdefault(f.n, []).append((en, zh))
            y += 34
        card(f, 1160, y + 10, 700, 'Point positions are placed by proportional measurement on the model skeleton. Learning reference only; the figure does not indicate needle depth, direction or path.',
             '穴位位置按骨度分寸在模型骨架上标出。仅作学习参照，本图不表示进针深度、方向或路径。', INK, 13)
        done(f)
