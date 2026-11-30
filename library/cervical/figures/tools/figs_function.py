"""Figures 12-15: movement of the upper and lower cervical spine, lines of pull, dermatomes with the intervertebral foramen, acupoints."""
from cervfig import *  # noqa: F401,F403


def arc(f, c, r, a0, a1, col, w=3, both=True):
    """Curved arrow around figure point c from angle a0 to a1 (degrees, 0 = right, clockwise positive on screen)."""
    p = lambda a: (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))
    n = 14; pts = [p(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    f.arrow(curve(pts), col, w)
    if both: f.arrow(curve(pts[::-1]), col, w)


def register(fig):

    @fig('12')
    def movement():
        f = Fig('12', 1900, 1160, 'Movement of the upper and lower cervical spine (schematic)', '上颈段与下颈段的运动（示意）')
        # A: atlanto-occipital joint
        title(f, 330, 150, 'Atlanto-occipital joint: the nod', '寰枕关节：点头')
        clip_begin(f, 40, 195, 580, 600)
        st = Stage(f, 'lat', -0.030, -1.560, 330, 480, 5600); L = st.L
        st.bone('Occipital bone|right', 1.5, outer=True); st.bone('Temporal bone', 1.5, 0.55, outer=True)
        for n in ('Vertebra C3', 'Axis (C2)', 'Atlas (C1)'): st.bone(n, 1.5, outer=True)
        f.end()
        ao = L(-0.012, 1.5535); f.circle(ao[0], ao[1], 9, TEAL, '#fff', 2)
        arc(f, ao, 250, 200, 232, TEAL, 4)
        label(f, 60, 240, 'Occipital condyle rolls in the cup of the atlas', '枕髁在寰椎的凹面里滚动', TEAL, 'start', 14, to=ao)
        y = card(f, 40, 830, 580, 'About 25 degrees of flexion and extension. Very little rotation. A small side bend comes with rotation to the opposite side.',
                 '屈伸约 25 度。几乎不能旋转。少量侧屈伴有向对侧的旋转。', TEAL, 14, title=('C0–C1', 'C0–C1'))
        # B: atlanto-axial joint
        title(f, 950, 150, 'Atlanto-axial joint: the turn (from above)', '寰枢关节：转头（上面观）')
        st = Stage(f, 'sup', 0, 0.024, 950, 500, 6000); L = st.L
        st.shape('Axis (C2)', BONE_E, '#efe6cf', 1.5, outer=True)
        d = L(0, -0.0095)
        f.g(f'rotate(-28 {d[0]:.1f} {d[1]:.1f})'); st.shape('Atlas (C1)', '#2b6c7c', '#d5e6ea', 1.6, op=0.82); f.end()
        st.shape('Atlas (C1)', BONE_E, 'none', 1.2, dash='6 5')
        f.circle(d[0], d[1], 26, '#f3e9cf', BONE_E, 1.6); f.circle(d[0], d[1], 4, RED, '#fff', 1)
        arc(f, d, 235, 258, 228, PURP, 4, both=False); arc(f, d, 300, 70, 42, PURP, 4, both=False)
        label(f, 1010, 770, 'Dens: the pivot', '齿突：旋转轴', RED, 'start', 14, to=d)
        label(f, 1010, 240, 'Atlas, turned with the head', '寰椎，随头一起旋转', '#2b6c7c', 'start', 14, to=L(-0.030, -0.004))
        label(f, 700, 770, 'Axis, fixed below', '枢椎，在下方不动', INK, 'start', 14, to=L(0.004, -0.046))
        card(f, 660, 830, 580, 'More than half of all neck rotation (estimates: about 55 to 70 percent). No side bending comes with it. The alar ligaments stop it.',
             '提供颈部一半以上的旋转（估计约 55%～70%）。不伴随侧屈。由翼状韧带限制。', PURP, 14, title=('C1–C2', 'C1–C2'))
        # C: lower cervical spine
        title(f, 1570, 150, 'Lower neck: sloping facets couple the movements', '下颈段：倾斜的关节面使运动耦合')
        clip_begin(f, 1280, 195, 580, 600)
        st = Stage(f, 'lat', -0.028, -1.484, 1570, 490, 9800); L = st.L
        for n in ('Vertebra C6', 'Vertebra C5', 'Vertebra C4'): st.bone(n, 1.5, outer=True)
        for i in (4, 5): st.shape(f'Intervertebral disc C{i}-C{i + 1}', '#3f6f8f', '#bcd6e6', 1.0, rough=False)
        f.end()
        a, b = L(-0.0335, 1.4905), L(-0.0215, 1.4785)
        f.raw(f'<path d="M{a[0] - 40:.1f},{a[1] - 40:.1f} L{b[0] + 40:.1f},{b[1] + 40:.1f}" stroke="{RED}" stroke-width="3" stroke-dasharray="9 6"/>')
        f.raw(f'<path d="M{b[0] + 40:.1f},{b[1] + 40:.1f} L{b[0] + 150:.1f},{b[1] + 40:.1f}" stroke="{RED}" stroke-width="1.6"/>')
        f.text(b[0] + 96, b[1] + 28, '≈ 45°', 16, RED, 'middle', '700')
        label(f, 1290, 240, 'Facet joint plane', '关节突关节面', RED, 'start', 14, to=(a[0] - 20, a[1] - 20))
        label(f, 1620, 240, 'Disc', '椎间盘', '#3f6f8f', 'start', 14, to=mid(st, 'Intervertebral disc C4-C5'))
        for n, (z, yv) in {'C4': (-0.009, 1.494), 'C5': (-0.010, 1.479), 'C6': (-0.012, 1.465)}.items():
            p = L(z, yv); f.text(p[0], p[1] + 5, n, 15, '#5a5245', 'middle', '700')
        card(f, 1280, 830, 580, 'From C2–C3 down, rotation and side bending always go to the same side. Each level adds about 10 to 16 degrees of flexion and extension; C4–C5 and C5–C6 move most.',
             '从 C2–C3 向下，旋转和侧屈总是向同一侧发生。每个节段提供约 10～16 度的屈伸；C4–C5 和 C5–C6 活动最多。', RED, 14, title=('C2–C3 to C7–T1', 'C2–C3 到 C7–T1'))
        note(f, 60, 1030, ['Blue in the middle panel: the atlas after a turn to the left; dashed outline: its starting position. Ranges are approximate and differ between studies.'],
             ['中间一幅的蓝色：向左转头后的寰椎；虚线轮廓：起始位置。角度为近似值，各研究的数字不同。'], size=14)
        f.save('上颈段与下颈段的运动')

    @fig('13')
    def pull():
        f = Fig('13', 1900, 1330, 'Lines of pull: sternocleidomastoid and the deep neck flexors', '拉力方向：胸锁乳突肌与颈深屈肌')
        clip_begin(f, 420, 110, 900, 1080)
        st = Stage(f, 'lat', 0.0, -1.490, 880, 640, 4400); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
        spine_lat(st, op=0.9)
        st.muscle('longus-colli', op=0.9); st.muscle('longus-capitis', op=0.9)
        st.muscle('sternocleidomastoid', op=0.45)
        f.end()
        top, bot = centroid(edge(st, 'Sternocleidomastoid muscle', 'top', 0.05, 4)), centroid(edge(st, 'Sternocleidomastoid muscle', 'bottom', 0.07, 5))
        arrow(f, [lerp(top, bot, 0.06), lerp(top, bot, 0.5)], COLOR['sternocleidomastoid'], 5)
        lc_t, lc_b = L(-0.002, 1.563), L(-0.003, 1.505)
        arrow(f, [lc_t, lc_b], shade(COLOR['longus-capitis'], 0.8), 5)
        co_t, co_b = L(-0.006, 1.525), L(-0.016, 1.43)
        arrow(f, [co_t, lerp(co_t, co_b, 0.55)], shade(COLOR['longus-colli'], 0.8), 5)
        ao, low = L(-0.012, 1.5535), L(-0.010, 1.486)
        for p in (ao, low): f.circle(p[0], p[1], 10, TEAL, '#fff', 2.5)
        column(f, 410, 230, 110, [
            ('Mastoid process: behind the upper joint', '乳突：在上方关节的后方', top),
            ('Atlanto-occipital joint (centre of the nod)', '寰枕关节（点头的中心）', ao),
            ('Sternocleidomastoid', '胸锁乳突肌', lerp(top, bot, 0.55)),
            ('Centre of movement in the mid-neck', '颈中段的运动中心', low),
            ('Sternum and clavicle', '胸骨和锁骨', bot),
        ], 'end', 14)
        column(f, 1330, 230, 110, [
            ('Longus capitis: in front of the upper joints', '头长肌：在上方关节的前方', L(-0.001, 1.535)),
            ('Longus colli: on the front of the vertebrae', '颈长肌：贴在椎体前面', L(-0.010, 1.47)),
        ], 'start', 14)
        y = card(f, 1330, 480, 530, 'It passes in front of the lower neck but reaches the skull behind the atlanto-occipital joint. Both sides together flex the lower neck and extend the head.',
                 '它从下颈段前方经过，却止于寰枕关节后方的颅骨。两侧同时收缩时屈下颈段、伸头。', COLOR['sternocleidomastoid'], 14, title=('Sternocleidomastoid', '胸锁乳突肌'))
        y = card(f, 1330, y, 530, 'Longus capitis and longus colli lie close to the centre of movement. They nod the head and steady the curve of the neck without sliding the head forward.',
                 '头长肌和颈长肌靠近运动中心。它们点头并稳定颈曲，而不会让头前移。', shade(COLOR['longus-colli'], 0.8), 14, title=('Deep neck flexors', '颈深屈肌'))
        y = card(f, 1330, y, 530, 'The craniocervical flexion test asks for a slow nod against a pressure cuff. Visible sternocleidomastoid or scalene activity means the superficial muscles are substituting.',
                 '颅颈屈曲试验要求对着压力气囊缓慢点头。胸锁乳突肌或斜角肌明显收缩，说明浅层肌在代偿。', TEAL, 14, title=('What the test looks for', '测试要看什么'))
        f.save('颈屈肌的拉力方向')

    @fig('14')
    def roots():
        f = Fig('14', 1900, 1330, 'Testing a cervical root: skin, movement, reflex, and the foramen it leaves by', '检查颈神经根：皮肤、动作、反射，以及它穿出的椎间孔')
        title(f, 500, 150, 'Right arm, anterior view (schematic)', '右上肢，前面观（示意）')
        arm = [(215, 235), (188, 310), (200, 430), (214, 560), (204, 650), (240, 850), (222, 895), (168, 975), (184, 1000), (246, 955),
               (250, 1055), (270, 1060), (276, 972), (283, 1082), (303, 1084), (305, 972), (314, 1066), (333, 1063), (331, 968),
               (347, 1030), (364, 1025), (354, 945), (362, 895), (338, 850), (376, 650), (382, 560), (386, 430), (396, 310), (378, 238)]
        d = blob(arm, 0.35)
        cid = f.id('arm')
        f.raw(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
        f.raw(f'<path d="{d}" fill="{SKIN_F}" stroke="none"/>')
        Z = {'C5': ('#d9822b', [(150, 225), (292, 225), (292, 560), (150, 560)]),
             'C6': ('#c69014', [(150, 560), (292, 560), (292, 850), (262, 905), (255, 965), (150, 1010)]),
             'C7': ('#3f8f6f', [(278, 900), (308, 900), (308, 1095), (278, 1095)]),
             'C8': ('#3f6fb0', [(326, 880), (400, 880), (400, 1080), (326, 1080)]),
             'T1': ('#7a5aa6', [(292, 575), (420, 575), (420, 850), (292, 850)])}
        f.raw(f'<g clip-path="url(#{cid})">')
        for k, (col, pts) in Z.items():
            f.raw('<path d="M' + ' L'.join('%d,%d' % p for p in pts) + f' Z" fill="{col}" fill-opacity=".42" stroke="none"/>')
        f.end()
        f.raw(f'<path d="{d}" fill="none" stroke="{SKIN}" stroke-width="1.8"/>')
        f.raw(f'<path d="M222,572 Q300,596 376,570" fill="none" stroke="{SKIN}" stroke-width="1.2" stroke-dasharray="5 4"/>')
        f.raw(f'<path d="M246,858 Q290,870 334,856" fill="none" stroke="{SKIN}" stroke-width="1.2" stroke-dasharray="5 4"/>')
        for k, p in {'C5': (232, 400), 'C6': (238, 720), 'C7': (293, 930), 'C8': (345, 915), 'T1': (338, 720)}.items():
            f.circle(p[0], p[1], 19, Z[k][0], '#fff', 2); f.text(p[0], p[1] + 5, k, 13, '#fff', 'middle', '700')
        f.bi(110, 300, 'Lateral', '外侧', 14, ZH, 'middle', '600'); f.bi(470, 300, 'Medial', '内侧', 14, ZH, 'middle', '600')
        f.bi(110, 572, 'Elbow', '肘', 14, ZH, 'middle', '600'); f.bi(110, 990, 'Thumb', '拇指', 14, ZH, 'middle', '600')
        rows = [('C5', 'Lateral arm', '上臂外侧', 'Shoulder abduction (deltoid)', '肩外展（三角肌）', 'Biceps reflex (C5–C6)', '肱二头肌反射（C5–C6）'),
                ('C6', 'Lateral forearm and thumb', '前臂外侧和拇指', 'Elbow flexion and wrist extension', '屈肘和伸腕', 'Brachioradialis reflex (C5–C6)', '肱桡肌反射（C5–C6）'),
                ('C7', 'Middle finger', '中指', 'Elbow extension (triceps)', '伸肘（肱三头肌）', 'Triceps reflex (C7–C8)', '肱三头肌反射（C7–C8）'),
                ('C8', 'Ulnar side of the hand and little finger', '手的尺侧和小指', 'Finger flexion', '屈指', 'No reflex', '无反射'),
                ('T1', 'Medial forearm', '前臂内侧', 'Finger abduction', '手指外展', 'No reflex', '无反射')]
        y = 215
        for k, sk, skz, mv, mvz, rf, rfz in rows:
            col = Z[k][0]
            f.box(540, y, 460, 150, col); f.circle(572, y + 30, 19, col, '#fff', 2); f.text(572, y + 35, k, 13, '#fff', 'middle', '700')
            f.bi(602, y + 30, 'Skin: ' + sk, '皮肤：' + skz, 14, INK, 'start', '700')
            f.bi(602, y + 76, 'Movement: ' + mv, '动作：' + mvz, 14, INK, 'start', '600')
            f.bi(602, y + 122, rf, rfz, 14, shade(col, 0.75), 'start', '600')
            TEXTS.setdefault('14', []).extend([('Skin: ' + sk, '皮肤：' + skz), ('Movement: ' + mv, '动作：' + mvz), (rf, rfz)])
            y += 166
        note(f, 60, 1150, ['Borders differ between published maps; the coloured areas are the ones the maps agree on.'], ['各家皮节图的边界不同；着色的是各图一致的区域。'], size=14)
        # ---- the foramen from above
        title(f, 1460, 150, 'C5 from above: the two walls of the foramen', 'C5 上面观：椎间孔的前后两壁')
        st = Stage(f, 'sup', 0, 0.022, 1460, 560, 9000); L = st.L
        st.bone('Vertebra C5', 1.5)
        c = L(0, -0.0245); f.raw(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="58" ry="40" fill="#efe8f5" stroke="#9a8ab0" stroke-width="1.5"/>')
        for sgn in (1, -1):
            va = L(-0.0195 * sgn, -0.0125); f.circle(va[0], va[1], 12, ARTERY, '#fff', 2)
            nerve(f, [(c[0] + 34 * sgn, c[1] - 6), L(-0.0125 * sgn, -0.0205), L(-0.0175 * sgn, -0.0175), L(-0.022 * sgn, -0.0160), L(-0.029 * sgn, -0.0120), L(-0.038 * sgn, -0.006)], 6)
        unc, fac = L(-0.0115, -0.0135), L(-0.0200, -0.0265)
        for p, col in ((unc, '#2b6c7c'), (fac, PURP)):
            f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="24" ry="17" fill="{col}" fill-opacity=".28" stroke="{col}" stroke-width="2"/>')
        uncl, facl = L(0.0115, -0.0150), L(0.0185, -0.0250)
        for p in (uncl, facl):
            f.raw(f'<path d="{blob([(p[0] - 22, p[1] - 12), (p[0] + 14, p[1] - 18), (p[0] + 24, p[1] + 6), (p[0] + 2, p[1] + 18), (p[0] - 20, p[1] + 10)])}" fill="{RED}" fill-opacity=".55" stroke="{RED}" stroke-width="1.8"/>')
        dh = L(0.0070, -0.0178)
        f.raw(f'<path d="{blob([(dh[0] - 30, dh[1] - 16), (dh[0] + 22, dh[1] - 18), (dh[0] + 30, dh[1] + 8), (dh[0], dh[1] + 20), (dh[0] - 26, dh[1] + 6)])}" fill="#3f6f8f" fill-opacity=".55" stroke="#3f6f8f" stroke-width="1.8"/>')
        f.bi(L(-0.030, 0)[0], 300, 'Normal side', '正常一侧', 15, '#2b6c7c', 'middle', '700'); f.bi(L(0.030, 0)[0], 300, 'Narrowed side', '变窄的一侧', 15, RED, 'middle', '700')
        column(f, 1700, 640, 84, [
            ('Uncinate process: front wall', '钩突：前壁', unc),
            ('Spinal nerve in the foramen', '椎间孔内的脊神经', L(-0.0175, -0.0175)),
            ('Facet joint: back wall', '关节突关节：后壁', fac),
            ('Vertebral artery', '椎动脉', L(-0.0195, -0.0125)),
        ], 'start', 14)
        column(f, 1240, 640, 84, [
            ('Bone spur on the uncinate process', '钩突的骨赘', uncl),
            ('Disc pushed back and to the side', '向后外侧突出的椎间盘', dh),
            ('Bone spur on the facet joint', '关节突关节的骨赘', facl),
            ('Spinal cord', '脊髓', (c[0] + 10, c[1] + 20)),
        ], 'end', 14)
        card(f, 1060, 1070, 800, 'The nerve leaves through a short bony canal. The vertebral body, the disc and the uncinate process are in front of it; the facet joint is behind it. A disc or a bone spur from either wall narrows the canal and compresses the root.',
             '神经经一条很短的骨性管道穿出。它的前方是椎体、椎间盘和钩突，后方是关节突关节。椎间盘或任一壁上的骨赘都能使管道变窄、压迫神经根。', RED, 14)
        f.save('皮节肌节与椎间孔')

    @fig('15')
    def acupoints():
        f = Fig('15', 1900, 1330, 'Acupoints of the neck and their bony landmarks', '颈部穴位与骨性标志')
        title(f, 500, 150, 'Posterior view', '后面观')
        clip_begin(f, 250, 195, 520, 900)
        st = Stage(f, 'post', 0.0, -1.515, 510, 640, 4700); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
        spine_front(st, op=0.95)
        for side in ('r', 'l'):
            st.muscle('trapezius', op=0.40, side=side, parts=['Ascending part of trapezius muscle'], col='#8a8f6a')
            st.muscle('sternocleidomastoid', op=0.3, side=side)
        f.end()
        eop = L(0, 1.587); f.circle(eop[0], eop[1], 5, INK, '#fff', 1.5)
        gv16, gv15, gv14 = L(0, 1.5535), L(0, 1.527), L(0, 1.434)
        f.raw(f'<path d="M{L(-0.062, 1.5535)[0]:.1f},{gv16[1]:.1f} L{L(0.062, 1.5535)[0]:.1f},{gv16[1]:.1f} M{L(-0.05, 1.527)[0]:.1f},{gv15[1]:.1f} L{L(0.05, 1.527)[0]:.1f},{gv15[1]:.1f}" stroke="{RED}" stroke-width="1.2" stroke-dasharray="6 5" fill="none"/>')
        mt = {s: tip(st, 'Temporal bone', 'bottom', side=s, cond=lambda x, y: abs(x) > 0.048) for s in ('r', 'l')}
        point(f, *gv16, 'GV16', dx=10, dy=-10, anchor='start'); point(f, *gv15, 'GV15', dx=10, dy=18, anchor='start'); point(f, *gv14, 'GV14', dx=12, dy=5, anchor='start')
        for sgn, s in ((-1, 'r'), (1, 'l')):
            a = 'start' if sgn < 0 else 'end'
            p = L(0.031 * sgn, 1.527); point(f, *p, 'BL10', dy=22)
            p = L(0.043 * sgn, 1.5535); point(f, *p, 'GB20', dy=-12)
            p = (mt[s][0] + (-0.004 * 4700 if s == 'r' else 0.004 * 4700), mt[s][1] + 0.004 * 4700); point(f, *p, 'GB12', dy=22)
        c7 = L(0, 1.445)
        column(f, 240, 250, 105, [
            ('External occipital protuberance', '枕外隆凸', eop),
            ('Mastoid process', '乳突', mt['l']),
            ('Sternocleidomastoid', '胸锁乳突肌', L(0.050, 1.50)),
            ('Upper trapezius (lateral border)', '斜方肌上部（外缘）', L(0.036, 1.51)),
            ('Spinous process of the axis (C2)', '枢椎棘突（C2）', L(0.002, 1.513)),
            ('Spinous process of C7', '第 7 颈椎棘突', c7),
        ], 'end', 14)
        # ---- lateral view
        title(f, 1130, 150, 'Right lateral view', '右侧面观')
        clip_begin(f, 800, 195, 660, 900)
        st = Stage(f, 'lat', -0.005, -1.515, 1120, 640, 4300); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
        spine_lat(st, op=0.95)
        st.muscle('trapezius', op=0.40, parts=['Ascending part of trapezius muscle'], col='#8a8f6a')
        st.muscle('sternocleidomastoid', op=0.55)
        f.end()
        yl = 1.499
        fr, bk = border(st, 'Sternocleidomastoid muscle', yl, 'front'), border(st, 'Sternocleidomastoid muscle', yl, 'back')
        a, b = L(bk - 0.03, yl), L(0.045, yl)
        f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{RED}" stroke-width="1.2" stroke-dasharray="6 5" fill="none"/>')
        st9, li18, si16 = L(fr + 0.002, yl), L((fr + bk) / 2, yl), L(bk - 0.002, yl)
        f.circle(si16[0], si16[1], 6, '#9a9a9a', '#fff', 2); f.text(si16[0] - 10, si16[1] + 20, 'SI16', 12, '#777', 'end', '700')
        point(f, *st9, 'ST9', dx=12, dy=-8, anchor='start'); point(f, *li18, 'LI18', dy=-12)
        mtl = tip(st, 'Temporal bone', 'bottom', cond=lambda x, y: x < -0.012)
        gb12 = (mtl[0] - 0.006 * 4300, mtl[1] + 0.004 * 4300); point(f, *gb12, 'GB12', dx=6, dy=22, anchor='start')
        tb = border(st, 'Ascending part of trapezius muscle', 1.5535, 'front'); sb = border(st, 'Sternocleidomastoid muscle', 1.5535, 'back')
        gb20 = L((tb + sb) / 2, 1.5535); point(f, *gb20, 'GB20', dx=-12, dy=-8, anchor='end')
        gv14l = L(tip(Stage(f, 'lat', 0, 0, 0, 0, 1), 'Vertebra C7', 'left')[0] + 0.001, 1.436); point(f, *gv14l, 'GV14', dx=-12, dy=5, anchor='end')
        column(f, 1480, 250, 105, [
            ('Mastoid process', '乳突', mtl),
            ('Sternocleidomastoid', '胸锁乳突肌', L((fr + bk) / 2 - 0.006, 1.52)),
            ('Upper border of the thyroid cartilage', '甲状软骨上缘', L(0.024, 1.499)),
            ('Anterior border of the sternocleidomastoid: carotid pulse', '胸锁乳突肌前缘：颈总动脉搏动处', st9),
            ('Upper trapezius', '斜方肌上部', L(-0.062, 1.50)),
            ('Spinous process of C7', '第 7 颈椎棘突', L(-0.072, 1.447)),
        ], 'start', 14)
        y = card(f, 1480, 900, 390, 'Three points share the level of the upper border of the thyroid cartilage: ST9 at the anterior border of the sternocleidomastoid, LI18 in the middle of its belly, SI16 (grey, for reference) at its posterior border.',
                 '三个穴位都平甲状软骨上缘：人迎在胸锁乳突肌前缘，扶突在肌腹中间，天窗（灰色，仅作参照）在后缘。', RED, 14, title=('One level, three points', '一条水平线，三个穴位'))
        card(f, 60, 1130, 1400, 'GV16 and GB20 lie on one level; GV15 and BL10 lie 0.5 cun lower. Bone measurements (cun): from the middle of the posterior hairline to GV14 is 3 cun; between the two mastoid processes is 9 cun. GV15 lies 0.5 cun above the posterior hairline and GV16 1 cun above it.',
             '风府与风池在同一水平；哑门与天柱低 0.5 寸。骨度分寸：后发际正中到大椎为 3 寸；两乳突之间为 9 寸。哑门在后发际正中直上 0.5 寸，风府在直上 1 寸。', INK, 14)
        f.save('颈部穴位')
