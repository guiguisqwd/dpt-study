"""Figures 01-03: from spinal nerve to named nerve, and the bony landmarks on the nerve paths."""
from plexfig import *  # noqa: F401,F403

ROOT_C, PLEX_C, PERI_C = '#a0527a', '#4f7fb5', '#3f8f5f'


def register(fig):

    @fig('01')
    def levels():
        f = Fig('01', 1900, 1080, 'From spinal nerve to named nerve: root, plexus, peripheral nerve', '从脊神经到有名字的神经：神经根、神经丛、周围神经')
        # spinal cord in cross-section
        cx, cy = 250, 520
        f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="120" ry="96" fill="#f3ead6" stroke="{BONE_E}" stroke-width="2"/>')
        f.raw(f'<path d="M{cx - 14},{cy - 60} C{cx - 70},{cy - 80} {cx - 80},{cy - 20} {cx - 30},{cy} C{cx - 90},{cy + 20} {cx - 70},{cy + 76} {cx - 14},{cy + 52} L{cx + 14},{cy + 52} C{cx + 70},{cy + 76} {cx + 90},{cy + 20} {cx + 30},{cy} C{cx + 80},{cy - 20} {cx + 70},{cy - 80} {cx + 14},{cy - 60} Z" fill="#d8cdb6" stroke="#9c8f74" stroke-width="1.5"/>')
        label(f, 150, 360, 'Spinal cord', '脊髓', to=(cx - 60, cy - 84), anchor='middle')
        # roots: posterior (sensory, with ganglion) above, anterior (motor) below — drawing convention: posterior at top
        post = [(cx + 55, cy - 52), (cx + 200, cy - 96), (cx + 330, cy - 70), (cx + 430, cy - 22)]
        ant = [(cx + 55, cy + 40), (cx + 200, cy + 78), (cx + 330, cy + 46), (cx + 430, cy - 2)]
        cord(f, post, NERVE, 6); cord(f, ant, NERVE, 6)
        f.raw(f'<ellipse cx="{cx + 318}" cy="{cy - 74}" rx="34" ry="20" fill="#e9c35a" stroke="{shade(NERVE)}" stroke-width="2" transform="rotate(12 {cx + 318} {cy - 74})"/>')
        label(f, cx + 150, cy - 180, 'Posterior root (sensory)', '后根（感觉）', to=(cx + 190, cy - 96), anchor='middle')
        label(f, cx + 400, cy - 250, 'Dorsal root ganglion', '背根神经节', to=(cx + 318, cy - 86), anchor='middle')
        label(f, cx + 150, cy + 170, 'Anterior root (motor)', '前根（运动）', to=(cx + 190, cy + 78), anchor='middle')
        # intervertebral foramen: two bone blocks
        fx = cx + 470
        for yy in (cy - 190, cy + 46):
            f.raw(f'<rect x="{fx - 46}" y="{yy}" width="92" height="124" rx="22" fill="{BONE}" stroke="{BONE_E}" stroke-width="2"/>')
        label(f, fx - 40, cy + 250, 'Intervertebral foramen', '椎间孔', to=(fx - 58, cy + 12), anchor='middle')
        f.bi(fx, cy - 140, 'Pedicle', '椎弓根', 12, ZH, 'middle', '400'); f.bi(fx, cy + 100, 'Pedicle', '椎弓根', 12, ZH, 'middle', '400')
        # spinal nerve and rami
        sn = (fx + 80, cy - 12)
        cord(f, [(cx + 430, cy - 12), sn], NERVE, 9)
        label(f, fx + 62, cy + 72, 'Spinal nerve', '脊神经', to=(fx + 66, cy - 6), anchor='start')
        cord(f, [sn, (fx + 130, cy - 90), (fx + 150, cy - 200), (fx + 120, cy - 300)], NERVE, 4)
        label(f, fx + 170, cy - 300, 'Posterior ramus: muscles and skin of the back', '后支：背部的肌肉和皮肤', to=(fx + 150, cy - 220))
        # three anterior rami entering a plexus
        ys = [cy - 60, cy + 40, cy + 140]
        px0, px1, nx = fx + 260, fx + 640, 1760
        cord(f, [sn, (fx + 170, cy + 10), (px0, ys[1])], NERVE, 7)
        for yy in (ys[0], ys[2]):
            cord(f, [(fx + 170, yy), (px0, yy)], NERVE, 7, op=0.55)
        label(f, fx + 290, cy + 250, 'Anterior ramus', '前支', to=(fx + 200, cy + 30), anchor='middle')
        f.bi(fx + 215, ys[0] - 40, 'Level above', '上一节段', 12, ZH, 'middle', '400'); f.bi(fx + 215, ys[2] + 34, 'Level below', '下一节段', 12, ZH, 'middle', '400')
        outs = [cy - 110, cy + 40, cy + 190]
        cols = ['#c69014', '#8f5f0a', '#d9a93a']
        for i, yi in enumerate(ys):
            for j, yo in enumerate(outs):
                if abs(i - j) <= 1:
                    f.raw(f'<path d="M{px0},{yi} C{px0 + 180},{yi} {px1 - 180},{yo} {px1},{yo}" fill="none" stroke="{NERVE}" stroke-width="{4.5 if i == j else 3}" opacity="{0.95 if i == j else 0.7}"/>')
        for yo, c in zip(outs, cols):
            cord(f, [(px1, yo), (nx, yo)], NERVE, 8)
        f.bi((px0 + px1) / 2, cy + 290, 'Fibres of several levels are mixed', '几个节段的纤维在这里重新组合', 13, INK, 'middle', '600')
        TEXTS.setdefault('01', [])
        # three brackets
        for x0, x1, col, en, zh, sub_en, sub_zh in [
                (cx + 60, fx + 110, ROOT_C, 'Root', '神经根', 'One level; back muscles share it', '一个节段；背部肌肉同属这一节段'),
                (px0 - 20, px1 + 10, PLEX_C, 'Plexus', '神经丛', 'Several levels, several nerves, one limb', '几个节段、几条神经、同一肢体'),
                (px1 + 40, nx + 20, PERI_C, 'Peripheral nerve', '周围神经', 'One named nerve; several levels inside', '一条有名字的神经；内含几个节段')]:
            y = 880
            f.raw(f'<path d="M{x0},{y - 16} L{x0},{y} L{x1},{y} L{x1},{y - 16}" fill="none" stroke="{col}" stroke-width="3"/>')
            label(f, (x0 + x1) / 2, y + 34, en, zh, col, 'middle', 18)
            f.bi((x0 + x1) / 2, y + 84, sub_en, sub_zh, 13, INK, 'middle', '400')
        for yo, (en, zh) in zip(outs, [('Named nerve A', '神经 A'), ('Named nerve B', '神经 B'), ('Named nerve C', '神经 C')]):
            f.bi(nx - 60, yo - 34, en, zh, 13, INK, 'middle', '600')
        f.save('神经根神经丛与周围神经')

    @fig('02')
    def upper_landmarks():
        f = Fig('02', 1500, 1500, 'Bony landmarks on the nerve paths of the upper limb (right side, anterior view)', '上肢神经走行上的骨性标志（右侧前面观）')
        st = Stage(f, 'ant', -0.17, -1.13, 720, 800, 1480)
        upper(st)
        for n in ['Roots of brachial plexus', 'Superior trunk of brachial plexus', 'Middle trunk of brachial plexus', 'Inferior trunk of brachial plexus', 'Median nerve', 'Ulnar nerve', 'Radial nerve', 'Axillary nerve', 'Musculocutaneous nerve']:
            st.cord(n, NERVE, 2.2, op=0.55)
        cl = mid(st, 'Clavicle')
        left = [('Coracoid process', '喙突', ext(st, 'Pectoralis minor muscle', 'top')),
                ('Surgical neck of the humerus', '肱骨外科颈', ext(st, 'Humerus', 'left', 1.345, 1.355)),
                ('Radial groove (on the back of the shaft)', '桡神经沟（在肱骨体后面）', aty(st, 'Radial nerve', 1.24)),
                ('Middle third of the clavicle', '锁骨中 1/3', cl)]
        right = [('Intervertebral foramen', '椎间孔', st.P([-0.022, 1.478, 0])),
                 ('First rib', '第一肋', ext(st, 'First rib', 'left', None, None) if False else st.P([-0.055, 1.418, 0])),
                 ('Medial epicondyle of the humerus', '肱骨内上髁', ext(st, 'Humerus', 'right', 1.08, 1.14)),
                 ('Pisiform', '豌豆骨', mid(st, 'Pisiform bone'))]
        spread(f, 380, left, 90, 260, 1300, anchor='end', size=15)
        spread(f, 1090, right, 90, 260, 1300, size=15)
        legend(f, 1040, 1180, [(NERVE, 'Nerves of the brachial plexus (faint)', '臂丛的神经（淡色）', 'line')])
        f.save('上肢神经走行上的骨性标志')

    @fig('03')
    def lower_landmarks():
        f = Fig('03', 1900, 1500, 'Bony landmarks on the nerve paths of the lower limb (right side)', '下肢神经走行上的骨性标志（右侧）')
        title(f, 560, 120, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.08, -0.58, 560, 800, 1060)
        lower(st)
        for n in ['Femoral nerve', 'Obturator nerve', 'Lateral femoral cutaneous nerve', 'Saphenous nerve', 'Common fibular nerve', 'Deep fibular nerve', 'Superficial fibular nerve']:
            st.cord(n, NERVE, 2.2, op=0.55)
        left = [('Anterior superior iliac spine', '髂前上棘', ext(st, 'Inguinal ligament', 'left')),
                ('Neck of the fibula', '腓骨颈', ext(st, 'Fibula', 'left', 0.375, 0.39))]
        right = [('Transverse process of a lumbar vertebra', '腰椎横突', ext(st, 'Vertebra L3', 'left')),
                 ('Obturator foramen', '闭孔', mid(st, 'Obturator membrane')),
                 ('Medial malleolus', '内踝', ext(st, 'Tibia', 'bottom'))]
        spread(f, 330, left, 90, 200, 1400, anchor='end', size=15)
        spread(f, 700, right, 90, 200, 1400, size=15)
        panel(f, 1000, 200, 620, 820, 'Posterior view of the pelvis', '骨盆后面观')
        sp = Stage(f, 'post', 0.07, -0.90, 1310, 620, 2500)
        lower(sp, leg=False, foot=False)
        sp.shape('Sacrospinous ligament', LIG, tint(LIG), 1.2, op=0.8, outer=True)
        sp.shape('Sacrotuberous ligament', LIG, tint(LIG, 0.8), 1.2, op=0.6, outer=True)
        sp.cord('Sciatic nerve', NERVE, 3, op=0.6, splines=[0])
        f.end()
        isp = ext(sp, 'Sacrospinous ligament', 'right')
        spread(f, 1650, [('Greater sciatic notch', '坐骨大切迹', (isp[0] - 4, isp[1] - 105)), ('Ischial spine', '坐骨棘', isp),
                         (('Sacrospinous ligament', LIG), '骶棘韧带', mid(sp, 'Sacrospinous ligament')), (('Sciatic nerve', NERVE), '坐骨神经', aty(sp, 'Sciatic nerve', 0.82, 0))], 90, 300, 1000, size=15)
        f.save('下肢神经走行上的骨性标志')
