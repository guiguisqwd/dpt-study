"""Figures 11-13: kyphosis and vertebral fractures, scoliosis with the Cobb angle and the forward bend test, and eight acupoints
of the thoracic back on the local anatomy (AN-20..AN-23: learning reference only, no needle depth or direction)."""
from thoracicfig import *  # noqa: F401,F403

RED_D = '#8c2f39'


def register(fig):

    def body(f, x, y, w, ha, hp, fill=BONE, top_dip=0, bot_dip=0, lab=None):
        """Vertebral body from the right side: anterior height ha (right edge), posterior height hp (left edge)."""
        d = (f'M{x},{y} Q{x + w / 2},{y + top_dip} {x + w},{y + (hp - ha) / 2} L{x + w},{y + (hp - ha) / 2 + ha} Q{x + w / 2},{y + hp - bot_dip} {x},{y + hp} Z')
        f.path(d, BONE_E, 1.8, fill, rough=False)
        if lab: f.text(x + w / 2, y + hp / 2 + 5, lab, 13, '#7a6a55', 'middle', '700')

    @fig('11')
    def kyphosis():
        f = Fig('11', 1800, 1180, 'Kyphosis and vertebral fractures: where they occur and what the vertebra looks like', '后凸与椎体骨折：好发部位与椎体形态')
        K = 1950
        s = Stage(f, 'lat', -0.045, -1.26, 330, 620, K)
        s.spine(LEVELS[1:17])
        title(f, 330, 128, 'A: thoracic column from the right', 'A：胸椎右侧面观')
        Lp = lambda z, y: s.P([0, y, z])

        def bracket(n0, n1, x, col):
            y0 = Lp(0, LM[f'{n0}-body'][1] + 0.013)[1]; y1 = Lp(0, LM[f'{n1}-body'][1] - 0.013)[1]
            f.path(f'M{x - 12},{y0} L{x},{y0} L{x},{y1} L{x - 12},{y1}', col, 2.4, rough=False); return (x, (y0 + y1) / 2)
        b1 = bracket('t5', 't9', 500, BLUE); b2 = bracket('t11', 'l2', 500, RED_D); b3 = bracket('t12', 'l2', 455, GOLD)
        label(f, 560, 500, 'Mid-thoracic region', '胸椎中段', BLUE, 'start', 14, to=b1)
        label(f, 560, 550, 'osteoporotic wedge fractures', '骨质疏松性楔形骨折多见', GREY, 'start', 13)
        label(f, 560, 830, 'T11–L2', '第 11 胸椎至第 2 腰椎', RED_D, 'start', 14, to=b2)
        label(f, 560, 880, '60–70% of traumatic fractures', '外伤性骨折的 60–70%', GREY, 'start', 13)
        label(f, 560, 960, 'T12–L2', '第 12 胸椎至第 2 腰椎', '#8a6a10', 'start', 14, to=b3)
        label(f, 560, 1010, 'osteoporotic fractures most often', '骨质疏松性骨折最常见', GREY, 'start', 13)
        for n in (1, 4, 8, 12):
            q = s.at(f't{n}-body'); f.text(q[0] + 4, q[1] + 5, f'T{n}', 12, '#7a6a55', 'middle', '700')
        f.bi(110, 640, 'Posterior', '后', 13, GREY, 'middle', '700')
        # B: Scheuermann
        panel(f, 900, 150, 860, 400, "B: Scheuermann's kyphosis on the lateral radiograph (schematic)", 'B：Scheuermann 后凸的侧位片表现（示意）')
        f.bi(930, 240, 'Normal', '正常', 14, GREY, 'start', '700'); f.bi(1250, 240, 'Wedged', '楔形变', 14, RED_D, 'start', '700')
        for k in range(3): body(f, 950, 285 + k * 82, 120, 66, 66)
        f.g('rotate(-8 1330 400)')
        for k in range(3): body(f, 1270, 285 + k * 80, 120, 50, 68, '#f6e3da')
        f.end()
        label(f, 1500, 440, 'Anterior wedging of 5° or more', '椎体前缘楔形变 5° 或以上', RED_D, 'start', 14, to=(1400, 392))
        label(f, 1500, 500, 'in three or more neighbouring bodies', '相邻三个或更多椎体', GREY, 'start', 13)
        f.bi(1130, 400, 'Anterior →', '前 →', 13, GREY, 'middle', '700')
        # C: osteoporotic fracture shapes
        panel(f, 900, 590, 860, 420, 'C: shapes of an osteoporotic vertebral fracture (schematic)', 'C：骨质疏松性椎体骨折的形态（示意）')
        xs = [950, 1160, 1370, 1580]
        body(f, xs[0], 700, 140, 90, 90); body(f, xs[1], 700, 140, 56, 90, '#f6e3da'); body(f, xs[2], 700, 140, 90, 90, '#f6e3da', 24, 24); body(f, xs[3], 718, 140, 56, 56, '#f6e3da')
        f.path(f'M{xs[3]},700 L{xs[3] + 140},700 L{xs[3] + 140},790 L{xs[3]},790 Z', GREY, 1.2, dash='5 5', rough=False)
        label(f, xs[0], 850, 'Normal body', '正常椎体', GREY, 'start', 14)
        label(f, xs[1], 850, 'Wedge: over half', '楔形：一半以上', RED_D, 'start', 14)
        label(f, xs[2], 850, 'Biconcave: about 17%', '双凹形：约 17%', RED_D, 'start', 14)
        label(f, xs[3], 850, 'Crush: about 13%', '压缩形：约 13%', RED_D, 'start', 14)
        note(f, 950, 930, ['A fracture is a loss of more than 20% of the height of the body. Anterior is to the right.'], ['椎体高度丢失超过 20% 即为骨折。图中右侧为前。'])
        note(f, 900, 1060, ['A is drawn on the model bones; B and C are schematic.'], ['A 画在模型骨骼上；B、C 为示意。'])
        f.save('后凸与椎体骨折')

    @fig('12')
    def scoliosis():
        f = Fig('12', 1800, 1120, "Scoliosis: the Cobb angle and Adam's forward bend test", '脊柱侧凸：Cobb 角与 Adam 前屈试验')
        panel(f, 40, 150, 820, 860, 'A: a right thoracic curve from behind, with the Cobb angle (schematic)', 'A：后面观的胸段右凸与 Cobb 角（示意）')
        # vertebrae along a curve convex to the right (seen from behind, right is on the right)
        n = 15; cx0, y0, dy = 360, 250, 48
        pts = []
        for k in range(n):
            t = k / (n - 1); off = 85 * math.sin(math.pi * t) ** 1.3
            pts.append((cx0 + off, y0 + k * dy))
        tilt = []
        for k in range(n):
            a, b = pts[max(k - 1, 0)], pts[min(k + 1, n - 1)]
            tilt.append(math.degrees(math.atan2(b[0] - a[0], b[1] - a[1])))
        for k, (x, y) in enumerate(pts):
            ang = -tilt[k]
            f.raw(f'<rect x="{x - 36:.1f}" y="{y - 19:.1f}" width="72" height="38" rx="8" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.8" transform="rotate({ang:.1f} {x:.1f} {y:.1f})"/>')
        apex = pts[7]
        ends = []
        for k, sign in ((1, -1), (13, 1)):
            x, y = pts[k]; ang = math.radians(-tilt[k])
            dx, dy_ = math.cos(ang), math.sin(ang)
            yy = y + sign * 19
            x1, y1 = x - 60 * dx, yy - 60 * dy_; x2, y2 = x + 250 * dx, yy + 250 * dy_
            f.path(f'M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}', RED_D, 1.8, dash='8 6', rough=False)
            ends.append(((x + 200 * dx, yy + 200 * dy_), (-dy_ * -sign, dx * -sign)))   # point on the line, perpendicular toward the other line
        (pu, nu), (pl, nl) = ends
        det = nu[0] * (-nl[1]) - (-nl[0]) * nu[1]
        t_ = ((pl[0] - pu[0]) * (-nl[1]) - (-nl[0]) * (pl[1] - pu[1])) / det
        ix, iy = pu[0] + t_ * nu[0], pu[1] + t_ * nu[1]
        f.path(f'M{pu[0]:.1f},{pu[1]:.1f} L{ix:.1f},{iy:.1f} L{pl[0]:.1f},{pl[1]:.1f}', RED_D, 1.6, rough=False)
        a1 = (ix - nu[0] * 46, iy - nu[1] * 46); a2 = (ix - nl[0] * 46, iy - nl[1] * 46)
        f.raw(f'<path d="M{a1[0]:.1f},{a1[1]:.1f} Q{ix - 52:.1f},{iy:.1f} {a2[0]:.1f},{a2[1]:.1f}" fill="none" stroke="{RED_D}" stroke-width="2.4"/>')
        label(f, 70, 400, 'Upper end vertebra', '上端椎', RED_D, 'start', 14, to=(pts[1][0] - 30, pts[1][1]))
        label(f, 70, 880, 'Lower end vertebra', '下端椎', RED_D, 'start', 14, to=(pts[13][0] - 30, pts[13][1]))
        label(f, 690, 700, 'Cobb angle', 'Cobb 角', RED_D, 'start', 15, to=(ix - 30, iy))
        label(f, 690, 750, 'above 10°: scoliosis', '大于 10°：脊柱侧凸', GREY, 'start', 13)
        label(f, 70, 590, 'Apex of the curve', '侧凸的顶椎', GREY, 'start', 14, to=(apex[0] - 30, apex[1]))
        label(f, 70, 700, 'Convex to the right:', '凸向右侧：', GREY, 'start', 14)
        label(f, 70, 745, 'dextroscoliosis', '右侧凸', GREY, 'start', 14)
        f.bi(110, 260, 'Left', '左', 13, GREY, 'middle', '700'); f.bi(800, 260, 'Right', '右', 13, GREY, 'middle', '700')
        # B: forward bend test from behind
        panel(f, 900, 150, 860, 860, "B: Adam's forward bend test, seen from behind (schematic)", 'B：Adam 前屈试验，从后方看（示意）')
        gx, gy = 1330, 540
        back = [(gx - 190, gy + 40), (gx - 120, gy - 8), (gx - 40, gy - 22), (gx, gy - 14), (gx + 50, gy - 60), (gx + 130, gy - 56), (gx + 195, gy + 40)]
        d = curve(back) + f' L{gx + 150},{gy + 110} L{gx - 150},{gy + 110} Z'
        f.path(d, '#b7ab95', 2.2, '#f7efe2', rough=False)
        for sx in (-70, 70):
            f.raw(f'<rect x="{gx + sx - 38}" y="{gy + 110}" width="76" height="300" rx="26" fill="#f7efe2" stroke="#b7ab95" stroke-width="2.2"/>')
        f.raw(f'<ellipse cx="{gx}" cy="{gy + 96}" rx="46" ry="40" fill="#f7efe2" stroke="#b7ab95" stroke-width="2.2"/>')
        f.path(f'M{gx - 260},{gy - 22} L{gx + 260},{gy - 22}', GREY, 1.4, dash='6 6', rough=False)
        f.path(f'M{gx + 90},{gy - 22} L{gx + 90},{gy - 62}', RED_D, 2.2, rough=False)
        label(f, 1560, 330, 'Rib hump on the convex side', '凸侧的肋骨隆起（剃刀背）', RED_D, 'start', 14, to=(gx + 90, gy - 62))
        label(f, 930, 330, 'Lower side: concave side', '较低的一侧：凹侧', GREY, 'start', 14, to=(gx - 110, gy - 10))
        label(f, 930, 430, 'Horizontal reference', '水平参考线', GREY, 'start', 14, to=(gx - 240, gy - 22))
        label(f, 1560, 600, 'Head, hanging forward', '头（自然下垂）', GREY, 'start', 14, to=(gx + 20, gy + 96))
        note(f, 930, 890, ['Feet together, knees straight, back horizontal; check leg length first.', 'Positive when one side of the back is higher than the other.'],
             ['双足并拢、膝伸直、背部水平；先检查下肢长度。', '背部一侧高于另一侧为阳性。'])
        f.save('脊柱侧凸Cobb角与前屈试验')

    @fig('13')
    def points():
        f = Fig('13', 1800, 1180, 'Eight acupoints of the thoracic back on the bones', '背部八个穴位与骨性标志')
        K = 2050
        s = Stage(f, 'post', 0.0, -1.262, 700, 640, K)
        s.cage(vertebrae=LEVELS[1:16]); scapulae(s, 0.6)
        X15, X3 = -0.0303, -0.0606
        top, bot = 1.455, 1.10
        for x, col, dash in ((0, GREY, '4 6'), (X15, BLUE, '9 6'), (X3, GREEN, '9 6'), (-X15, BLUE, '9 6'), (-X3, GREEN, '9 6')):
            dash_line(f, s.P([x, top, 0]), s.P([x, bot, 0]), col, 1.5, dash)
        a7 = LM['scapula-inferior-angle']; m3 = scap_medial(1.376)
        dash_line(f, s.P(m3), s.P(mirror(m3)), RED_D, 1.2); dash_line(f, s.P(a7), s.P(mirror(a7)), RED_D, 1.2)
        P = {}
        for code, lvl, x in (('BL11', 1, X15), ('BL13', 3, X15), ('BL15', 5, X15), ('BL17', 7, X15), ('BL18', 9, X15), ('BL20', 11, X15), ('BL43', 4, X3), ('GV9', 7, 0)):
            y = LM[f't{lvl}-sp'][1] - 0.006
            P[code] = s.P([x, y, 0])
            if x: q = s.P([-x, y, 0]); f.circle(q[0], q[1], 5, '#c0392b', '#fff', 1.5)
        R = 1180
        rows = [('BL11', 'Dazhu', '大杼', 'below T1', '第 1 胸椎棘突下', 230), ('BL13', 'Feishu', '肺俞', 'below T3', '第 3 胸椎棘突下', 330), ('BL43', 'Gaohuang', '膏肓', 'below T4, 3 cun', '第 4 胸椎棘突下，旁开 3 寸', 430),
                ('BL15', 'Xinshu', '心俞', 'below T5', '第 5 胸椎棘突下', 530), ('BL17', 'Geshu', '膈俞', 'below T7', '第 7 胸椎棘突下', 640), ('BL18', 'Ganshu', '肝俞', 'below T9', '第 9 胸椎棘突下', 770),
                ('BL20', 'Pishu', '脾俞', 'below T11', '第 11 胸椎棘突下', 890)]
        for code, en, zh, where, wzh, y in rows:
            label(f, R, y, f'{code} {en} ({where})', f'{zh}（{wzh}）', '#a3271a', 'start', 14, to=P[code])
        for code in P: point(f, P[code][0], P[code][1], '' if code != 'GV9' else '')
        L = 40
        label(f, L, 640, 'GV9 Zhiyang (below T7, on the midline)', '至阳（第 7 胸椎棘突下，后正中线上）', '#a3271a', 'start', 14, to=P['GV9'])
        label(f, L, 250, 'Line of the scapular spines: T3', '两侧肩胛冈内侧端连线：第 3 胸椎棘突', RED_D, 'start', 14, to=s.P(mirror(m3)))
        label(f, L, 520, 'Line of the inferior angles: T7', '两侧肩胛骨下角连线：第 7 胸椎棘突', RED_D, 'start', 14, to=s.P(mirror(a7)))
        label(f, L, 800, '1.5 cun line', '旁开 1.5 寸线', BLUE, 'start', 14, to=s.P([-X15, 1.19, 0]))
        label(f, L, 890, '3 cun line: medial border of the scapula', '旁开 3 寸线：肩胛骨内侧缘', GREEN, 'start', 14, to=s.P([-X3, 1.30, 0]))
        label(f, L, 980, 'Posterior median line', '后正中线', GREY, 'start', 14, to=s.P([0, 1.125, 0]))
        note(f, R, 1000, ['Points are labelled on the right side; the left side mirrors them.', 'Learning reference only: no needle depth, direction or path.', 'The lung and pleura lie directly inside the ribs here.'],
             ['穴位标在右侧；左侧对称。', '仅作学习参照：不表示进针深度、方向或路径。', '此处肋骨内面紧贴胸膜和肺。'])
        f.save('背部穴位与骨性标志')
