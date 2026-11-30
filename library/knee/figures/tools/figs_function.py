"""Figures 12-16: roll and glide, Q angle, gait, ligament tests, acupoints."""
from kneefig import *
from figs_muscles import thigh, patellar_lig

CRU_A, CRU_P = '#b5483a', '#3f6fae'
MOVE, GLIDE = '#2f6f9f', '#b0492f'


def flexed(f, cx, cy, k, deg, patella=True, lig=None, clip=None):
    """Right knee from the lateral side with the tibia and fibula flexed by `deg` about the femoral condyles."""
    s = Stage(f, 'lat', -0.035, -0.445, cx, cy, k)
    if clip: clip_begin(f, *clip)
    f.g(f'rotate({deg} {cx:.1f} {cy:.1f})')
    s.bone('Tibia', outer=True); s.bone('Fibula', outer=True)
    f.end()
    s.bone('Femur', outer=True)
    if patella: s.bone('Patella', outer=True)
    if clip: f.end()
    return s


def rot(p, c, deg):
    a = math.radians(deg); x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def register(fig):
    @fig('12')
    def _():
        f = Fig('12', 1700, 1200, 'Glide and the screw-home rotation as the knee extends', '伸膝时的滑动与锁扣旋转')
        for i, (cx, en, zh, sub_en, sub_zh) in enumerate(((290, 'Foot free: the tibia moves', '足离地：胫骨在动', 'Tibia glides forward', '胫骨向前滑'),
                                                           (850, 'Foot planted: the femur moves', '足着地：股骨在动', 'Femur glides backward', '股骨向后滑'))):
            panel_title(f, cx, 118, en, zh)
            cy = 520
            s = flexed(f, cx, cy, 2300, 35 if i == 0 else 0, clip=(cx - 250, 160, 500, 720)) if i == 0 else None
            if i == 1:
                s = Stage(f, 'lat', -0.035, -0.445, cx, cy, 2300)
                clip_begin(f, cx - 250, 160, 500, 720)
                s.bone('Tibia', outer=True); s.bone('Fibula', outer=True)
                f.g(f'rotate(-35 {cx:.1f} {cy:.1f})'); s.bone('Femur', outer=True); s.bone('Patella', outer=True); f.end(); f.end()
            if i == 0:
                # swing of the tibia toward extension and glide of the plateau
                a0 = rot((cx + 40, cy + 330), (cx, cy), 35)
                arrow(f, [a0, rot((cx + 40, cy + 330), (cx, cy), 18), rot((cx + 40, cy + 330), (cx, cy), 4)], MOVE, 4)
                f.bi(cx + 40, cy + 250, 'Leg swings forward', '小腿向前摆', 13, MOVE, 'start', '600')
                g0 = rot((cx - 30, cy + 52), (cx, cy), 35); g1 = rot((cx + 60, cy + 52), (cx, cy), 35)
                arrow(f, [g0, g1], GLIDE, 4.5)
                label(f, cx - 240, cy + 30, sub_en, sub_zh, GLIDE, 'start', 14, to=g0, dot=False)
            else:
                a0 = rot((cx + 10, cy - 300), (cx, cy), -35)
                arrow(f, [a0, rot((cx + 10, cy - 300), (cx, cy), -18), rot((cx + 10, cy - 300), (cx, cy), -4)], MOVE, 4)
                f.bi(cx + 10, cy - 270, 'Thigh rises over the leg', '大腿在小腿上方立起', 13, MOVE, 'start', '600')
                arrow(f, [(cx + 50, cy + 14), (cx - 45, cy + 14)], GLIDE, 4.5)
                f.bi(cx + 115, cy + 110, sub_en, sub_zh, 14, GLIDE, 'start', '600')
            f.bi(cx - 240, 902, 'Back', '后', 13, GREY, 'start', '400'); f.bi(cx + 240, 902, 'Front', '前', 13, GREY, 'end', '400')
        # screw-home from above
        panel_title(f, 1400, 118, 'Last 20°: screw-home, seen from above', '最后 20°：锁扣旋转（上面观）')
        t = Stage(f, 'sup', 0.078, 0.028, 1400, 470, 3900)
        t.bone('Fibula', outer=True); t.bone('Tibia', outer=True)
        for n in ('Medial meniscus', 'Lateral meniscus'): t.shape(n, MENISC, MENISC_F, 1.4)
        c = (1400, 475)
        arc = [rot((c[0], c[1] - 235), c, d) for d in (-28, -8, 12, 30)]
        arrow(f, arc, MOVE, 4.5)
        f.bi(1180, 680, 'Medial', '内侧', 13, GREY, 'start', '400'); f.bi(1620, 680, 'Lateral', '外侧', 13, GREY, 'end', '400')
        f.bi(1180, 215, 'Front is up', '上方为前', 13, GREY, 'start', '400')
        f.bi(1400, 282, 'Tibia turns outward (foot free)', '胫骨外旋（足离地）', 13, MOVE, 'middle', '600')
        y = card(f, 1150, 740, 500, 'The joint surface of the medial femoral condyle is longer than the lateral one, so the medial side keeps moving after the lateral side has stopped.',
                 '股骨内侧髁的关节面比外侧髁长，外侧到头时内侧还在继续移动。', col='#324c44', size=13, title=('Why it rotates', '为什么会旋转'))
        y = card(f, 1150, y, 500, 'Foot free: the tibia turns outward. Foot planted: the femur turns inward. The ligaments tighten and the knee locks.',
                 '足离地：胫骨外旋。足着地：股骨内旋。韧带拉紧，膝关节锁定。', col=MOVE, size=13, title=('Locking', '锁定'))
        card(f, 1150, y, 500, 'Popliteus reverses the rotation to let flexion begin.', '腘肌把旋转倒回去，屈膝才能开始。', col=COLOR['popliteus'], size=13, title=('Unlocking', '解锁'))
        note(f, 60, 960, ['Blue arrows: movement of the bone. Red arrows: glide at the joint surface. In flexion every arrow reverses.'],
             ['蓝色箭头：骨的运动。红色箭头：关节面上的滑动。屈膝时所有箭头方向相反。'], size=13)
        f.save('滚动滑动与锁扣机制')

    @fig('13')
    def _():
        f = Fig('13', 1700, 1180, 'Q angle and the forces on the patella', 'Q 角与髌骨受力')
        panel_title(f, 300, 118, 'Q angle', 'Q 角'); panel_title(f, 1010, 118, 'What pulls the patella', '髌骨受到的拉力')
        s = Stage(f, 'ant', -0.09, -0.66, 300, 600, 1380)
        clip_begin(f, 60, 150, 480, 900); thigh(s, patella=True); f.end()
        asis, pat, tub = s.P(pt('Anterior superior iliac spine')), s.P([-0.0845, 0.445, 0]), s.P(pt('Tibial tuberosity'))
        ext = (pat[0] + (pat[0] - asis[0]) * 0.22, pat[1] + (pat[1] - asis[1]) * 0.22)
        tub2 = (pat[0] + (tub[0] - pat[0]) * 2.3, pat[1] + (tub[1] - pat[1]) * 2.3)
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*asis, *pat), RED, 2.6, rough=False); f.path('M%.1f,%.1f L%.1f,%.1f' % (*pat, *ext), RED, 2, dash='6 5', rough=False)
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*pat, *tub2), BLUE, 2.6, rough=False)
        for q in (asis, pat, tub): f.circle(q[0], q[1], 5, INK, '#fff', 1.5)
        lab(s, 60, 230, 'Anterior superior iliac spine', '髂前上棘', None, to=asis, size=13)
        lab(s, 60, 860, 'Centre of the patella', '髌骨中心', None, to=pat, size=13)
        lab(s, 60, 960, 'Tibial tuberosity', '胫骨粗隆', None, to=tub, size=13)
        label(f, 420, 1000, 'Q angle', 'Q 角', RED, 'start', 16, to=((ext[0] + tub2[0]) / 2, (ext[1] + tub2[1]) / 2 - 20), dot=False)
        f.bi(440, 480, 'About 12° in men', '男性约 12°', 14, INK, 'start', '600'); f.bi(440, 530, 'About 17° in women', '女性约 17°', 14, INK, 'start', '600')
        f.bi(440, 600, 'Larger angle,', '角度越大，', 13, GREY, 'start', '400'); f.bi(440, 640, 'more outward pull', '向外的拉力越大', 13, GREY, 'start', '400')
        k = Stage(f, 'ant', -0.082, -0.455, 1010, 560, 4600)
        clip_begin(f, 740, 170, 560, 800); bones(k, patella=False)
        gro = [k.P(q) for q in [[-0.098, 0.475, 0], [-0.092, 0.455, 0], [-0.083, 0.447, 0], [-0.073, 0.455, 0], [-0.066, 0.472, 0]]]
        f.path(curve(gro), BONE_E, 1.6, dash='5 4', rough=False)
        k.muscle('vastus-lateralis', op=0.45); k.muscle('vastus-medialis', op=0.45)
        patellar_lig(k, 22); k.bone('Patella', 1.6, op=0.92, outer=True); f.end()
        c = k.P([-0.0845, 0.447, 0])
        arrow(f, [(c[0] - 20, c[1] - 30), (c[0] - 150, c[1] - 190)], COLOR['vastus-lateralis'], 6)
        arrow(f, [(c[0] - 40, c[1]), (c[0] - 190, c[1] + 10)], LIG, 5)
        arrow(f, [(c[0] + 25, c[1] - 20), (c[0] + 150, c[1] - 85)], COLOR['vastus-medialis'], 6)
        arrow(f, [(c[0] + 40, c[1] + 5), (c[0] + 165, c[1] + 15)], '#7d5fb0', 4)
        arrow(f, [(c[0], c[1] + 60), (c[0] - 12, c[1] + 190)], INK, 5)
        R = lambda y, en, zh, to, col=INK: label(f, 1320, y, en, zh, col, 'start', 14, to=to)
        R(280, 'Oblique fibres of vastus medialis: inward', '股内侧肌斜行纤维：向内', (c[0] + 150, c[1] - 85), COLOR['vastus-medialis'])
        R(420, 'Medial patellofemoral ligament: inward', '髌股内侧韧带：向内', (c[0] + 165, c[1] + 15), '#7d5fb0')
        R(560, 'Patellar ligament: downward', '髌韧带：向下', (c[0] - 8, c[1] + 150))
        R(700, 'Groove of the femur (dashed): the lateral lip is higher', '股骨滑车沟（虚线）：外侧缘较高', gro[1])
        L = lambda y, en, zh, to, col=INK: label(f, 570, y, en, zh, col, 'start', 14, to=to)
        L(250, 'Vastus lateralis: upward and outward', '股外侧肌：向上外', (c[0] - 150, c[1] - 190), COLOR['vastus-lateralis'])
        L(620, 'Iliotibial tract and', '髂胫束和', (c[0] - 190, c[1] + 10), LIG)
        f.bi(570, 660, 'lateral retinaculum: outward', '髌外侧支持带：向外', 14, LIG, 'start', '600')
        f.bi(760, 1010, 'Lateral', '外侧', 13, GREY, 'start', '400'); f.bi(1280, 1010, 'Medial', '内侧', 13, GREY, 'end', '400')
        f.save('Q角与髌骨受力')

    @fig('14')
    def _():
        f = Fig('14', 1600, 980, 'The knee through one gait cycle', '一个步态周期中的膝关节')
        x0, x1, y0, y1 = 150, 1500, 520, 170      # 0-100 %, 0-70 degrees
        X = lambda p: x0 + (x1 - x0) * p / 100; Y = lambda d: y0 - (y0 - y1) * d / 70
        f.raw(f'<rect x="{X(0)}" y="{y1 - 20}" width="{X(60) - X(0)}" height="{y0 - y1 + 20}" fill="#eef3ea"/><rect x="{X(60)}" y="{y1 - 20}" width="{X(100) - X(60)}" height="{y0 - y1 + 20}" fill="#eaf0f6"/>')
        for d in (0, 15, 30, 45, 60):
            f.path(f'M{x0},{Y(d):.1f} L{x1},{Y(d):.1f}', '#c9c4b8', 1, rough=False); f.text(x0 - 12, Y(d) + 5, f'{d}°', 13, GREY, 'end')
        for p in range(0, 101, 10): f.text(X(p), y0 + 24, f'{p}%', 12, GREY, 'middle')
        f.bi(X(30), y1 - 30, 'Stance, about 60%', '站立期，约 60%', 15, '#3b5d3a', 'middle', '700'); f.bi(X(80), y1 - 30, 'Swing, about 40%', '摆动期，约 40%', 15, '#35557d', 'middle', '700')
        f.bi(40, y1 + 30, 'Knee flexion', '屈膝角度', 13, INK, 'start', '600')
        pts = [(0, 5), (6, 11), (13, 15), (22, 10), (32, 5), (42, 3), (50, 6), (58, 28), (65, 48), (72, 60), (80, 50), (88, 26), (95, 6), (100, 5)]
        f.path(curve([(X(p), Y(d)) for p, d in pts]), RED, 4, rough=False)
        for p, d, en, zh, dy in ((0, 5, 'Contact: about 5°', '着地：约 5°', -95), (13, 15, 'Absorbs the landing: about 15°', '缓冲落地：约 15°', -45), (42, 3, 'Straightens', '伸直', -50), (72, 60, 'Clears the foot: about 60°', '让足离地：约 60°', -30)):
            f.circle(X(p), Y(d), 5, RED, '#fff', 1.5); f.bi(X(p) + (10 if p < 70 else -14), Y(d) + dy, en, zh, 13, INK, 'start' if p < 70 else 'end', '600')
        TEXTS.setdefault(f.n, []).extend([('Knee flexion', '屈膝角度'), ('Stance', '站立期'), ('Swing', '摆动期')])
        rows = [('Quadriceps', '股四头肌', COLOR['vastus-lateralis'], [(0, 14, 'brakes', '刹车'), (14, 30, 'extends', '伸膝'), (92, 100, '', '')]),
                ('Rectus femoris', '股直肌', COLOR['rectus-femoris'], [(55, 66, 'limits the bend', '限制屈膝')]),
                ('Hamstrings', '腘绳肌', COLOR['biceps-femoris'], [(84, 100, 'slow the leg', '给小腿减速')]),
                ('Calf muscles', '小腿后群', COLOR['gastrocnemius'], [(30, 55, 'hold the knee straight', '维持伸膝')])]
        y = 610
        for en, zh, col, spans in rows:
            f.bi(40, y + 6, en, zh, 14, col, 'start', '700')
            f.path(f'M{x0},{y + 12} L{x1},{y + 12}', '#d8d3c6', 1, rough=False)
            for a, b, sen, szh in spans:
                f.raw(f'<rect x="{X(a):.1f}" y="{y - 6}" width="{X(b) - X(a):.1f}" height="34" rx="6" fill="{tint(col, 0.35)}" stroke="{col}" stroke-width="1.4"/>')
                if sen: f.bi(X(a) + 8, y + 9, sen, szh, 12, '#fff' if False else INK, 'start', '600', zcol=INK, gap=14, zsize=11)
            TEXTS[f.n].append((en, zh)); y += 78
        note(f, 150, 925 - 20, ['The curve is drawn through the values given in the text; muscle bars show the main periods of activity only.'], ['曲线按正文给出的数值绘制；肌肉横条只表示主要的活动时段。'], size=12)
        f.save('步态周期中的膝关节')

    @fig('15')
    def _():
        f = Fig('15', 1700, 1150, 'Ligament tests: where the force goes', '韧带检查：力往哪里加')
        PUSH = '#b0492f'
        specs = [(230, 'Lachman test', 'Lachman 试验', 25), (640, 'Posterior drawer', '后抽屉试验', 90)]
        for cx, en, zh, deg in specs:
            panel_title(f, cx, 118, en, zh)
            cy = 430
            clip_begin(f, cx - 195, 160, 390, 560); f.g(f'rotate({-100 if deg == 25 else -135} {cx} {cy})')
            s = flexed(f, cx, cy, 2100, deg)
            top = rot((cx + 30, cy + 75), (cx, cy), deg)
            if deg == 25:
                a, b = s.P([0, 0.433, -0.022]), s.P([0, 0.453, -0.040])
                f.raw(f'<path d="M{rot(a, (cx, cy), deg)[0]:.1f},{rot(a, (cx, cy), deg)[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{CRU_A}" stroke-width="8" stroke-linecap="round" opacity=".85"/>')
                d = (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
                arrow(f, [(top[0] - 10 * d[0], top[1] - 10 * d[1]), (top[0] + 95 * d[0], top[1] + 95 * d[1])], PUSH, 6)
                arrow(f, [(cx + 95, cy - 150), (cx + 10, cy - 150)], MOVE, 5); f.end(); f.end()
                f.bi(cx, 760, 'Knee at 20–30°. Steady the femur,', '屈膝 20–30°。固定股骨，', 13, INK, 'middle', '600'); f.bi(cx, 800, 'pull the tibia forward.', '把胫骨向前拉。', 13, INK, 'middle', '600')
                f.bi(cx, 850, 'Anterior cruciate ligament', '前交叉韧带', 14, CRU_A, 'middle', '700')
            else:
                a, b = s.P([0, 0.424, -0.050]), s.P([0, 0.448, -0.028])
                ar = rot(a, (cx, cy), deg)
                f.raw(f'<path d="M{ar[0]:.1f},{ar[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{CRU_P}" stroke-width="8" stroke-linecap="round" opacity=".85"/>')
                d = (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
                top = rot((cx + 55, cy + 85), (cx, cy), deg)
                arrow(f, [(top[0] + 110 * d[0], top[1] + 110 * d[1] - 0), (top[0] + 15 * d[0], top[1] + 15 * d[1])], PUSH, 6); f.end(); f.end()
                f.bi(cx, 760, 'Knee at 90°.', '屈膝 90°。', 13, INK, 'middle', '600'); f.bi(cx, 800, 'Push the tibia backward.', '把胫骨向后推。', 13, INK, 'middle', '600')
                f.bi(cx, 850, 'Posterior cruciate ligament', '后交叉韧带', 14, CRU_P, 'middle', '700')
        for cx, en, zh, name, col, sgn in ((1070, 'Valgus stress', '外翻应力试验', 'Superficial part of tibial collateral ligament', '#2f7f5f', 1), (1480, 'Varus stress', '内翻应力试验', 'Fibular collateral ligament', '#7a5aa6', -1)):
            panel_title(f, cx, 118, en, zh)
            s = Stage(f, 'ant', -0.08, -0.43, cx, 430, 2100)
            clip_begin(f, cx - 190, 160, 380, 560); bones(s, patella=True)
            s.shape(name, col, tint(col, 0.3), 2.2, op=0.95, outer=True); f.end()
            if sgn == 1:
                arrow(f, [(cx - 185, 420), (cx - 105, 420)], PUSH, 6); arrow(f, [(cx + 60, 700), (cx - 30, 700)], MOVE, 5)
                f.bi(cx, 760, 'Push the knee inward, foot outward,', '把膝向内推、足向外，', 13, INK, 'middle', '600'); f.bi(cx, 800, 'at 0° and at 30°.', '在 0° 和屈膝 30° 各做一次。', 13, INK, 'middle', '600')
                f.bi(cx, 850, 'Tibial collateral ligament', '胫侧副韧带', 14, col, 'middle', '700')
            else:
                arrow(f, [(cx + 185, 420), (cx + 105, 420)], PUSH, 6); arrow(f, [(cx - 110, 700), (cx - 20, 700)], MOVE, 5)
                f.bi(cx, 760, 'Push the knee outward, foot inward,', '把膝向外推、足向内，', 13, INK, 'middle', '600'); f.bi(cx, 800, 'at 0° and at 30°.', '在 0° 和屈膝 30° 各做一次。', 13, INK, 'middle', '600')
                f.bi(cx, 850, 'Fibular collateral ligament', '腓侧副韧带', 14, col, 'middle', '700')
        TEXTS.setdefault(f.n, []).extend([('Anterior cruciate ligament', '前交叉韧带'), ('Posterior cruciate ligament', '后交叉韧带'), ('Tibial collateral ligament', '胫侧副韧带'), ('Fibular collateral ligament', '腓侧副韧带')])
        f.raw(f'<path d="M60,950 L120,950" stroke="{PUSH}" stroke-width="6"/><path d="M60,1000 L120,1000" stroke="{MOVE}" stroke-width="5"/>')
        f.bi(135, 954, 'Force applied to the leg', '加在小腿上的力', 13, PUSH, 'start', '600'); f.bi(135, 1004, 'Hand that steadies or counter-moves', '起固定或对抗作用的手', 13, MOVE, 'start', '600')
        note(f, 520, 946, ['Each test is positive when the tested knee moves or opens more than the other knee.', 'Cruciate tests: person lying on the back, seen from the lateral side. Collateral tests: seen from the front.'],
             ['每项检查都以“比对侧移动或张开更多”为阳性。', '交叉韧带检查：仰卧，外侧面观。侧副韧带检查：前面观。'], size=13)
        f.save('韧带与半月板检查的受力方向')

    @fig('16')
    def _():
        f = Fig('16', 1700, 1180, 'Ten acupoints around the right knee', '右膝周围的十个穴位')
        panel_title(f, 480, 118, 'Anterior view', '前面观'); panel_title(f, 1230, 118, 'Posterior view', '后面观')
        a = Stage(f, 'ant', -0.08, -0.43, 480, 590, 3300)
        clip_begin(f, 250, 150, 460, 900); bones(a, patella=False)
        for m in ('vastus-lateralis', 'vastus-medialis', 'rectus-femoris'): a.muscle(m, op=0.3, w=1.1)
        a.shape('Tibialis anterior muscle', '#7d8a99', tint('#7d8a99'), 1.1, op=0.3, outer=True)
        a.bone('Patella', outer=True, op=0.95); f.end()
        cun = 0.0205
        A = {'ST34': [-0.107, 0.4655 + 2 * cun, 0], 'SP10': [-0.060, 0.4655 + 2 * cun, 0], 'ST35': [-0.101, 0.417, 0], 'ST36': [-0.104, 0.350, 0], 'SP9': [-0.045, 0.385, 0], 'GB34': [-0.119, 0.386, 0]}
        for code, p3 in A.items():
            q = a.P(p3); point(f, q[0], q[1], code, dx=(-12 if code in ('ST34', 'ST35', 'ST36', 'GB34') else 12), dy=5, anchor='end' if code in ('ST34', 'ST35', 'ST36', 'GB34') else 'start')
        L = lambda en, zh, code: label(f, 30, a.P(A[code])[1] - 4, en, zh, INK, 'start', 13)
        L('Liangqiu: 2 cun above the patella', '梁丘：髌底上 2 寸', 'ST34')
        L('Dubi: beside the patellar ligament', '犊鼻：髌韧带外侧凹陷', 'ST35')
        L('Yanglingquan: below the fibular head', '阳陵泉：腓骨头前下方', 'GB34')
        L('Zusanli: 3 cun below ST35', '足三里：犊鼻下 3 寸', 'ST36')
        R = lambda en, zh, code: label(f, 700, a.P(A[code])[1] - 4, en, zh, INK, 'start', 13)
        R('Xuehai: on vastus medialis', '血海：股内侧肌隆起处', 'SP10')
        R('Yinlingquan: below the medial condyle', '阴陵泉：胫骨内侧髁下缘', 'SP9')
        b0, b1 = a.P([-0.083, 0.4655, 0]), a.P([-0.084, 0.4245, 0])
        f.path('M%.1f,%.1f L%.1f,%.1f' % (b0[0] + 95, b0[1], b1[0] + 95, b1[1]), GREY, 1.4, rough=False)
        f.bi(b0[0] + 104, (b0[1] + b1[1]) / 2 - 4, '2 cun', '2 寸', 12, GREY, 'start', '600')
        p = Stage(f, 'post', 0.08, -0.43, 1230, 590, 3300)
        clip_begin(f, 1000, 150, 460, 900); bones(p, patella=False)
        for m in ('semimembranosus', 'semitendinosus', 'biceps-femoris', 'gastrocnemius-lateral', 'gastrocnemius-medial'): p.muscle(m, op=0.32, w=1.1)
        p.cord('Tibial nerve', NERVE, 3, op=0.6); p.cord('Common fibular nerve', NERVE, 3, op=0.6); p.cord('Sciatic nerve', NERVE, 3.5, splines=[0], op=0.6)
        cr = [p.P([-0.036, 0.447, 0]), p.P([-0.078, 0.444, 0]), p.P([-0.120, 0.447, 0])]
        f.path(curve(cr), GREY, 1.6, dash='6 5', rough=False); f.end()
        B = {'LR8': [-0.036, 0.447, 0], 'KI10': [-0.056, 0.445, 0], 'BL40': [-0.078, 0.444, 0], 'BL39': [-0.106, 0.446, 0]}
        for code, p3 in B.items():
            q = p.P(p3); point(f, q[0], q[1], code, dy=-14)
        L2 = lambda y, en, zh, code: label(f, 860, y, en, zh, INK, 'start', 13, to=(p.P(B[code])[0] - 4, p.P(B[code])[1] + 12), dot=False)
        L2(650, 'Ququan: medial end of the crease', '曲泉：腘横纹内侧端', 'LR8')
        L2(820, 'Yingu: lateral border of', '阴谷：半腱肌腱', 'KI10')
        f.bi(860, 860, 'the semitendinosus tendon', '外侧缘', 13, INK, 'start', '600')
        R2 = lambda y, en, zh, code: label(f, 1470, y, en, zh, INK, 'start', 13, to=(p.P(B[code])[0] + 6, p.P(B[code])[1] + 12), dot=False)
        R2(760, 'Weiyang: medial border', '委阳：股二头肌腱', 'BL39'); f.bi(1470, 800, 'of biceps femoris', '内侧缘', 13, INK, 'start', '600')
        R2(900, 'Weizhong: midpoint', '委中：腘横纹', 'BL40'); f.bi(1470, 940, 'of the crease', '中点', 13, INK, 'start', '600')
        label(f, 1470, 300, 'Popliteal crease (dashed)', '腘横纹（虚线）', GREY, 'start', 13, to=cr[2], dot=False)
        note(f, 860, 1065, ['Gold lines: sciatic, tibial and common fibular nerves. Red dots mark surface locations only.'], ['金色线：坐骨神经、胫神经和腓总神经。红点只表示体表位置。'], size=12)
        f.save('膝周穴位')
