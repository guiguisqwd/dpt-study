"""Figures 14-17: key sensory points, root or nerve in foot drop, the narrow places, and acupoints that lie over nerves."""
from plexfig import *  # noqa: F401,F403

N2 = '#8f5f0a'
MUS = '#b0765c'
LV = {'C5': '#c2573a', 'C6': '#4f7fb5', 'C7': '#3f8f5f', 'C8': '#7a5aa6', 'T1': '#a0527a',
      'L2': '#c2573a', 'L3': '#4f7fb5', 'L4': '#3f8f5f', 'L5': '#7a5aa6', 'S1': '#a0527a', 'S2': '#5f7780'}


def sens(f, p, lv, back=False, dx=0, dy=0):
    if back: f.raw(f'<circle cx="{p[0] + dx:.1f}" cy="{p[1] + dy:.1f}" r="19" fill="none" stroke="{LV[lv]}" stroke-width="2" stroke-dasharray="4 3"/>')
    if dx or dy: f.leader(p[0], p[1], p[0] + dx, p[1] + dy, LV[lv]); f.circle(p[0], p[1], 3.5, LV[lv], '#fff', 1)
    tag(f, p[0] + dx, p[1] + dy, lv, LV[lv], 14)


def rows(f, x, y, items, dy=58, size=14):
    for lv, en, zh in items:
        tag(f, x + 14, y - 5, lv, LV[lv], 14)
        f.bi(x + 40, y, en, zh, size, INK, 'start', '600'); TEXTS.setdefault(f.n, []).append((en, zh))
        y += dy
    return y


def numbered(f, x, y, items, col=NERVE, dy=56, size=13, start=1):
    for k, (en, zh) in enumerate(items, start):
        f.step(x + 14, y - 5, k, col)
        f.bi(x + 40, y, en, zh, size, INK, 'start', '600'); TEXTS.setdefault(f.n, []).append((en, zh))
        y += dy
    return y


def register(fig):

    @fig('14')
    def sensory_points():
        f = Fig('14', 1900, 1480, 'Key sensory points: one spot of skin for each level (right side, anterior view)', '关键感觉点：每个节段对应的一小块皮肤（右侧前面观）')
        panel(f, 40, 170, 520, 1210, 'Upper limb', '上肢')
        st = Stage(f, 'ant', -0.215, -1.07, 300, 790, 1480)
        upper(st, neck=False, ribs=False)
        f.end()
        sens(f, st.P([-0.248, 1.105, 0]), 'C5', dx=-46)
        sens(f, ext(st, 'Humerus', 'right', 1.08, 1.14), 'T1', dx=46, dy=-14)
        sens(f, mid(st, 'Proximal phalanx of first finger of hand'), 'C6', back=True, dx=-50)
        sens(f, mid(st, 'Proximal phalanx of third finger of hand'), 'C7', back=True, dx=-90, dy=70)
        sens(f, mid(st, 'Proximal phalanx of fifth finger of hand'), 'C8', back=True, dx=60)
        panel(f, 590, 170, 520, 1210, 'Lower limb', '下肢')
        sp = Stage(f, 'ant', -0.085, -0.58, 850, 790, 1020)
        lower(sp)
        f.end()
        sens(f, sp.P([-0.068, 0.68, 0]), 'L2')
        sens(f, ext(sp, 'Femur', 'right', 0.44, 0.5), 'L3', dx=46)
        sens(f, ext(sp, 'Tibia', 'bottom'), 'L4', dx=50)
        sens(f, ext(sp, 'Third metatarsal bone', 'bottom'), 'L5', dx=40, dy=40)
        sens(f, ext(sp, 'Calcaneus', 'left'), 'S1', dx=-50)
        sens(f, sp.P([-0.085, 0.46, 0]), 'S2', back=True, dx=-70)
        y = rows(f, 1150, 210, [('C5', 'Lateral side of the elbow crease', '肘横纹外侧'), ('C6', 'Back of the proximal phalanx of the thumb', '拇指近节背面'),
                                ('C7', 'Back of the proximal phalanx of the middle finger', '中指近节背面'), ('C8', 'Back of the proximal phalanx of the little finger', '小指近节背面'),
                                ('T1', 'Medial side of the elbow crease', '肘横纹内侧')])
        y = rows(f, 1150, y + 40, [('L2', 'Front and medial thigh, midway down', '大腿前内侧中部'), ('L3', 'Medial femoral condyle', '股骨内侧髁'), ('L4', 'Medial malleolus', '内踝'),
                                   ('L5', 'Top of the foot at the third metatarsophalangeal joint', '足背第 3 跖趾关节处'), ('S1', 'Outer side of the heel', '足跟外侧'),
                                   ('S2', 'Midpoint of the popliteal fossa', '腘窝中点')])
        f.raw(f'<circle cx="1164" cy="{y + 35}" r="17" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>')
        label(f, 1190, y + 34, 'Dashed ring: the point is on the back of the limb', '虚线圈：该点在肢体的背面', size=13)
        card(f, 1150, y + 90, 700, 'A dermatome is a strip, but its neighbours overlap it. Each point here lies where one level has the least overlap, so loss of feeling at the point stands for that root.',
             '皮节是带状的，但相邻皮节互相重叠。这里每个点都选在该节段重叠最少的位置，所以这个点感觉丧失就代表对应的神经根。')
        f.save('关键感觉点')

    @fig('15')
    def foot_drop():
        f = Fig('15', 1900, 1060, 'Foot drop: L5 root or common fibular nerve?', '足下垂：L5 神经根还是腓总神经？')
        ROOT_C, OK_C, BAD = '#a0527a', '#3f8f5f', '#c0392b'

        def box(x, y, w, h, en, zh, col, fill='#fffdf7', size=14):
            f.box(x, y, w, h, col, fill, sw=2); label(f, x + w / 2, y + h / 2 - 4, en, zh, col if col != INK else INK, 'middle', size)

        def link(a, b, col=NERVE, w=6):
            f.raw(f'<path d="M{a[0]},{a[1]} C{(a[0] + b[0]) / 2},{a[1]} {(a[0] + b[0]) / 2},{b[1]} {b[0]},{b[1]}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')

        def lesion(x, y, letter):
            f.circle(x, y, 22, BAD, '#fff', 3); f.text(x, y + 7, letter, 20, '#fff', 'middle', '700')

        ys = [240, 430, 660]
        link((330, 460), (500, ys[0] + 35)); link((330, 460), (500, ys[1] + 35)); link((330, 460), (500, ys[2] + 35))
        box(110, 420, 220, 80, 'L5 root', 'L5 神经根', ROOT_C, size=18)
        box(500, ys[0], 330, 70, 'Superior gluteal nerve', '臀上神经', shade(NERVE))
        box(500, ys[1], 330, 70, 'Tibial nerve', '胫神经', shade(NERVE))
        box(500, ys[2], 330, 70, 'Common fibular nerve', '腓总神经', shade(NERVE))
        link((830, ys[0] + 35), (1010, ys[0] + 35)); link((830, ys[1] + 35), (1010, ys[1] + 35))
        link((830, ys[2] + 35), (1010, 610)); link((830, ys[2] + 35), (1010, 760))
        box(1010, ys[0], 400, 70, 'Gluteus medius: hip abduction', '臀中肌：髋外展', INK)
        box(1010, ys[1], 400, 70, 'Tibialis posterior: inversion of the foot', '胫骨后肌：足内翻', INK)
        box(1010, 575, 400, 70, 'Tibialis anterior and toe extensors: dorsiflexion', '胫骨前肌和伸趾肌：踝背屈、伸趾', INK)
        box(1010, 725, 400, 70, 'Fibularis longus and brevis: eversion', '腓骨长、短肌：足外翻', INK)
        lesion(390, 460, 'A'); lesion(900, ys[2] + 35, 'B')
        label(f, 220, 570, 'Lesion A: at the intervertebral foramen', '病变 A：在椎间孔处', BAD, 'middle', 13)
        label(f, 900, 880, 'Lesion B: at the neck of the fibula', '病变 B：在腓骨颈处', BAD, 'middle', 13)
        f.leader(900, 860, 900, ys[2] + 60, BAD)
        y = bullet_card(f, 1470, 150, 400, 'Lesion A: L5 root', '病变 A：L5 神经根', ROOT_C, [
            ('Weak: dorsiflexion, toe extension and eversion.', '无力：踝背屈、伸趾和足外翻。'),
            ('Also weak: hip abduction and inversion.', '同时无力：髋外展和足内翻。'),
            ('Numb: a strip down the shin to the top of the foot. Back pain is common.', '麻木：沿小腿前面到足背的带状区。常伴腰痛。')])
        y = bullet_card(f, 1470, y + 6, 400, 'Lesion B: common fibular nerve', '病变 B：腓总神经', shade(NERVE), [
            ('Weak: dorsiflexion, toe extension and eversion.', '无力：踝背屈、伸趾和足外翻。'),
            ('Strong: hip abduction and inversion.', '有力：髋外展和足内翻。'),
            ('Numb: outer side of the leg and top of the foot.', '麻木：小腿外侧和足背。')])
        f.box(110, 930, 1300, 70, OK_C, '#f3f8f1', sw=2)
        label(f, 760, 960, 'Test hip abduction and inversion: weak means the root, strong means the nerve.', '检查髋外展和足内翻：无力提示神经根，有力提示周围神经。', OK_C, 'middle', 16)
        label(f, 665, 180, 'Three nerves carry L5 fibres', '三条神经都含 L5 的纤维', INK, 'middle', 15)
        f.save('足下垂是神经根还是腓总神经')

    @fig('16')
    def narrow_places():
        f = Fig('16', 1900, 1480, 'Narrow places where nerves are compressed (right side, anterior view)', '神经容易受压的窄处（右侧前面观）')
        panel(f, 40, 170, 520, 1210, 'Upper limb', '上肢')
        st = Stage(f, 'ant', -0.17, -1.1, 300, 790, 1440)
        upper(st)
        st.cord('Roots of brachial plexus', NERVE, 2.4, splines=[0, 1, 2, 3, 4])
        for n in ['Superior', 'Middle', 'Inferior']: st.cord(f'{n} trunk of brachial plexus', NERVE, 2.6)
        for n in ['Anterior division of superior trunk of brachial plexus', 'Anterior division of inferior trunk of brachial plexus', 'Posterior cord of brachial plexus']: st.cord(n, NERVE, 2.4)
        for n in ['Median nerve', 'Ulnar nerve', 'Radial nerve', 'Deep branch of radial nerve']: st.cord(n, NERVE, 2.6)
        cord(f, [st.P([-0.122, 1.379, 0]), st.P([-0.15, 1.36, 0]), st.P([-0.175, 1.352, 0])], NERVE, 2.4)
        f.end()
        up = [(st.P([-0.045, 1.452, 0]), 26, -10), (st.P([-0.088, 1.418, 0]), 10, -28), (st.P([-0.125, 1.378, 0]), 26, 16), (st.P([-0.165, 1.354, 0]), -30, 0),
              (aty(st, 'Radial nerve', 1.23), -28, 0), (aty(st, 'Deep branch of radial nerve', 1.05), -30, 0), (aty(st, 'Median nerve', 1.065), 30, 10),
              (aty(st, 'Median nerve', 0.86), -30, 10), (aty(st, 'Ulnar nerve', 1.105), 30, 0), (aty(st, 'Ulnar nerve', 0.885), 30, 0)]
        for k, (p, dx, dy) in enumerate(up, 1):
            f.circle(p[0], p[1], 4, '#c0392b', '#fff', 1.5); num(f, p, k, '#b9452f', dx=dx, dy=dy)
        panel(f, 590, 170, 520, 1210, 'Lower limb', '下肢')
        sp = Stage(f, 'ant', -0.085, -0.58, 850, 790, 1020)
        lower(sp)
        sp.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.8, outer=True)
        sp.cord('Lateral femoral cutaneous nerve', NERVE, 2.6, splines=[0])
        cord(f, part(sp, 'Sciatic nerve', hi=0.93), NERVE, 3, dash='8 5')
        sp.cord('Tibial nerve', NERVE, 2.6, dash='8 5'); sp.cord('Common fibular nerve', NERVE, 2.6, dash='8 5')
        f.end()
        lo = [(aty(sp, 'Lateral femoral cutaneous nerve', 0.955, 0), -30, 0), (aty(sp, 'Sciatic nerve', 0.88, 0), 32, 0), (aty(sp, 'Common fibular nerve', 0.39), -30, 0), (aty(sp, 'Tibial nerve', 0.075), 30, 0)]
        for k, (p, dx, dy) in enumerate(lo, 11):
            f.circle(p[0], p[1], 4, '#c0392b', '#fff', 1.5); num(f, p, k, '#b9452f', dx=dx, dy=dy)
        y = numbered(f, 1150, 200, [
            ('Interscalene triangle: roots and trunks of the brachial plexus', '斜角肌间隙：臂丛的根和干'),
            ('Costoclavicular space: brachial plexus and subclavian vessels', '肋锁间隙：臂丛和锁骨下血管'),
            ('Space under pectoralis minor: cords of the brachial plexus', '胸小肌下间隙：臂丛各束'),
            ('Quadrangular space: axillary nerve', '四边孔：腋神经'),
            ('Radial groove: radial nerve', '桡神经沟：桡神经'),
            ('Supinator (radial tunnel): deep branch of the radial nerve', '旋后肌（桡管）：桡神经深支'),
            ('Pronator teres: median nerve', '旋前圆肌：正中神经'),
            ('Carpal tunnel: median nerve', '腕管：正中神经'),
            ('Cubital tunnel: ulnar nerve', '肘管：尺神经'),
            ('Ulnar canal at the wrist: ulnar nerve', '腕部尺管：尺神经'),
            ('Lateral end of the inguinal ligament: lateral cutaneous nerve of the thigh', '腹股沟韧带外侧端：股外侧皮神经'),
            ('Deep gluteal space: sciatic nerve', '臀深间隙：坐骨神经'),
            ('Neck of the fibula: common fibular nerve', '腓骨颈：腓总神经'),
            ('Tarsal tunnel: tibial nerve', '踝管：胫神经')], '#b9452f', dy=62)
        legend(f, 1150, y + 30, [(NERVE, 'Nerve in front of the bones', '在骨前方的神经', 'line'), (NERVE, 'Nerve behind the bones (seen through)', '在骨后方的神经（透视）', 'dash')])
        note(f, 1150, y + 140, ['Places 4, 5 and 9 are on the back of the arm and are marked through it.'], ['第 4、5、9 处在上臂和肘的后面，这里是透过肢体标出的。'])
        f.save('神经容易受压的窄处')

    @fig('17')
    def acupoints():
        f = Fig('17', 1900, 1480, 'Eight acupoints that lie over a plexus or a large nerve (right side)', '位于神经丛或大神经表面的 8 个穴位（右侧）')
        panel(f, 40, 170, 440, 1210, 'Upper limb, anterior view', '上肢前面观')
        st = Stage(f, 'ant', -0.175, -1.1, 270, 790, 1440)
        upper(st)
        st.cord('Roots of brachial plexus', NERVE, 2.4, splines=[0, 1, 2, 3, 4])
        for n in ['Superior', 'Middle', 'Inferior']: st.cord(f'{n} trunk of brachial plexus', NERVE, 2.6)
        for n in ['Anterior division of superior trunk of brachial plexus', 'Anterior division of inferior trunk of brachial plexus', 'Median nerve', 'Ulnar nerve']: st.cord(n, NERVE, 2.6)
        st.cord('Axillary artery', ARTERY, 2.4, op=0.7); st.cord('Brachial artery', ARTERY, 2.2, op=0.5)
        f.end()
        P = {'ST12': (st.P([-0.085, 1.433, 0]), 0, -14, 'middle'), 'HT1': (st.P([-0.14, 1.352, 0]), 14, 20, 'start'), 'PC6': (aty(st, 'Median nerve', 0.9), -14, 5, 'end'), 'SI8': (aty(st, 'Ulnar nerve', 1.102), 14, 5, 'start')}
        for code, (p, dx, dy, an) in P.items(): point(f, p[0], p[1], code, dx=dx, dy=dy, anchor=an)
        panel(f, 500, 170, 400, 1210, 'Lower limb, anterior view', '下肢前面观')
        sa = Stage(f, 'ant', -0.085, -0.58, 700, 790, 1020)
        lower(sa)
        sa.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.8, outer=True)
        sa.cord('Femoral artery', ARTERY, 2.2, op=0.6); sa.cord('External iliac artery', ARTERY, 2.2, op=0.6)
        sa.cord('Femoral nerve', NERVE, 2.8, splines=[0]); sa.cord('Common fibular nerve', NERVE, 2.6, dash='8 5'); sa.cord('Superficial fibular nerve', NERVE, 2.2); sa.cord('Deep fibular nerve', NERVE, 2.2)
        f.end()
        for code, (p, dx, dy, an) in {'SP12': (sa.P([-0.068, 0.893, 0]), -14, 5, 'end'), 'GB34': (sa.P([-0.114, 0.376, 0]), -14, 5, 'end')}.items(): point(f, p[0], p[1], code, dx=dx, dy=dy, anchor=an)
        panel(f, 920, 170, 400, 1210, 'Lower limb, posterior view', '下肢后面观')
        sb = Stage(f, 'post', 0.085, -0.58, 1100, 790, 1020)
        lower(sb)
        sb.shape('Piriformis muscle', MUS, tint(MUS), 1.2, op=0.5, outer=True)
        cord(f, part(sb, 'Sciatic nerve', hi=0.93), NERVE, 3.4); sb.cord('Tibial nerve', NERVE, 2.8); sb.cord('Common fibular nerve', NERVE, 2.6)
        f.end()
        gt, hi = ext(sb, 'Femur', 'right', 0.84, 0.88), sb.P([0, 0.875, 0])
        gb30 = lerp(gt, hi, 1 / 3)
        dash_line(f, gt, hi)
        point(f, gb30[0], gb30[1], 'GB30', dx=0, dy=-14)
        bl = aty(sb, 'Tibial nerve', 0.455); point(f, bl[0], bl[1], 'BL40', dx=-14, dy=5, anchor='end')
        y = 215
        for code, en, zh, sub_en, sub_zh in [
                ('ST12', 'ST12 Quepen', '缺盆', 'Over the trunks of the brachial plexus, above the clavicle', '在锁骨上方、臂丛各干的表面'),
                ('HT1', 'HT1 Jiquan', '极泉', 'At the axillary artery, among the cords and their branches', '在腋动脉处，位于臂丛各束及其分支之间'),
                ('PC6', 'PC6 Neiguan', '内关', 'Over the median nerve in the lower forearm', '在前臂下段正中神经的表面'),
                ('SI8', 'SI8 Xiaohai', '小海', 'Over the ulnar nerve behind the medial epicondyle (on the back of the elbow)', '在内上髁后方尺神经的表面（肘的后面）'),
                ('SP12', 'SP12 Chongmen', '冲门', 'Just lateral to the artery in the groin, close to the femoral nerve', '在腹股沟动脉搏动处的外侧，靠近股神经'),
                ('GB30', 'GB30 Huantiao', '环跳', 'On the line from the greater trochanter to the sacral hiatus (dashed), over the sciatic nerve', '在大转子至骶管裂孔的连线（虚线）上，坐骨神经的表面'),
                ('BL40', 'BL40 Weizhong', '委中', 'Over the tibial nerve in the middle of the popliteal fossa', '在腘窝正中胫神经的表面'),
                ('GB34', 'GB34 Yanglingquan', '阳陵泉', 'In front of and below the head of the fibula, beside the common fibular nerve', '在腓骨头前下方，紧邻腓总神经')]:
            f.circle(1362, y - 5, 7, '#c0392b', '#fff', 2)
            label(f, 1380, y, en, zh, '#a3271a', size=15)
            f.bi(1380, y + 44, sub_en, sub_zh, 12, INK, 'start', '400'); TEXTS['17'].append((sub_en, sub_zh))
            y += 112
        card(f, 1345, y - 10, 520, 'Learning reference only; not a guide to needle depth, direction or path.', '仅作学习参照，不表示进针深度、方向或路径。')
        f.save('位于神经表面的穴位')
