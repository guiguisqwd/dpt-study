"""Figure 10: why the thoracic spine rotates, how movement is shared between segments, and how a rib turns with the spine."""
from thoracicfig import *  # noqa: F401,F403

RED_D = '#8c2f39'


def arrow(f, d, col=RED_D, w=2.6): f.arrow(d, col, w)


def register(fig):

    @fig('10')
    def motion():
        f = Fig('10', 1800, 1180, 'Thoracic movement: joint direction, share by segment, and the ribs', '胸椎的运动：关节面方向、各节段的份额与肋骨')
        # A: facets on a superior view of T6
        panel(f, 40, 150, 560, 900, 'A: the facets let the vertebra turn (T6 from above)', 'A：关节面允许椎骨旋转（第 6 胸椎上面观）')
        K = 5600
        a = Stage(f, 'sup', 0.0, 0.066, 320, 520, K)
        a.shape('skeleton-vertebra-t6', BONE_E, BONE, 1.8)
        A = lambda x, z: a.P([x, 1.0, z])
        fp = []
        for sg in (1, -1):
            p = A(sg * 0.0125, -0.0755); fp.append(p)
            f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="13" ry="8" transform="rotate({sg * 15} {p[0]:.1f} {p[1]:.1f})" fill="{CART}" stroke="{CART_E}" stroke-width="1.6"/>')
        c = A(0, -0.050); r = math.dist(c, fp[0])
        f.raw(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r:.1f}" fill="none" stroke="{RED_D}" stroke-width="1.6" stroke-dasharray="7 6"/>')
        f.circle(c[0], c[1], 4, RED_D, '#fff', 1)
        arrow(f, f'M{c[0] + r * 0.80:.1f},{c[1] - r * 0.78:.1f} A{r + 18:.1f},{r + 18:.1f} 0 0 1 {c[0] + r + 16:.1f},{c[1] + r * 0.30:.1f}')
        arrow(f, f'M{c[0] - r * 0.80:.1f},{c[1] + r * 0.86:.1f} A{r + 18:.1f},{r + 18:.1f} 0 0 1 {c[0] - r - 16:.1f},{c[1] - r * 0.30:.1f}')
        label(f, 60, 800, 'Superior articular facets', '上关节面', CART_E, 'start', 14, to=fp[0])
        label(f, 330, 800, 'Turning centre in the body', '旋转中心在椎体内', RED_D, 'start', 14, to=c)
        note(f, 60, 890, ['The facets are nearly flat and stand close to vertical.', 'They block sliding forward and backward,', 'and let one vertebra turn on the next.', 'The circle and its centre are schematic.'],
             ['关节面近乎平坦，接近垂直。', '它们阻挡前后滑动，', '又允许上、下两块椎骨相对旋转。', '圆和圆心的位置为示意。'])
        # B: share by segment (only the two end values are given in the source)
        panel(f, 640, 150, 560, 900, 'B: movement per segment, T1 and T12', 'B：每个节段的活动度，第 1 与第 12 胸椎')
        x0, x1, yb, k = 760, 1090, 830, 34      # k px per degree
        f.path(f'M{x0 - 50},{yb} L{x1 + 50},{yb}', INK, 1.6, rough=False)
        for d in range(0, 13, 2):
            y = yb - d * k; f.path(f'M{x0 - 50},{y} L{x1 + 50},{y}', '#d8d2c4', 1, rough=False) if d else None
            f.text(x0 - 60, y + 5, f'{d}°', 13, GREY, 'end', '600')
        f.text(x0, yb + 28, 'T1', 15, INK, 'middle', '700'); f.text(x1, yb + 28, 'T12', 15, INK, 'middle', '700')
        for v0, v1, col, dash in ((9, 2, RED_D, None), (4, 12, BLUE, None), (6.5, 6.5, GREEN, None)):
            f.path(f'M{x0},{yb - v0 * k} L{x1},{yb - v1 * k}', col, 2.4, dash='9 6', rough=False)
            f.circle(x0, yb - v0 * k, 7, col, '#fff', 2); f.circle(x1, yb - v1 * k, 7, col, '#fff', 2)
        label(f, 800, 250, 'Flexion and extension: about 4° to about 12°', '屈伸：约 4° 到约 12°', BLUE, 'start', 14)
        label(f, 800, 310, 'Rotation: about 9° to about 2°', '旋转：约 9° 到约 2°', RED_D, 'start', 14)
        label(f, 800, 370, 'Lateral flexion: about 6–7° throughout', '侧屈：各节段约 6–7°', GREEN, 'start', 14)
        for y, col in ((245, BLUE), (305, RED_D), (365, GREEN)): f.circle(780, y, 7, col, '#fff', 2)
        note(f, 660, 890, ['Only the values at T1 and T12 are given in the source;', 'the dashed lines just join them.', 'Rotation belongs to the upper and middle segments,', 'bending to the lower ones.'],
             ['资料只给出第 1 和第 12 胸椎的数值；', '虚线只是把两端连起来。', '旋转主要在上、中段，', '屈伸主要在下段。'])
        # C: the rib turns about its neck
        panel(f, 1240, 150, 520, 900, 'C: a rib turns as the spine bends (right side)', 'C：脊柱屈伸时肋骨随之转动（右侧面）')

        def unit(cy, sign, en, zh):
            vx = 1330
            f.raw(f'<rect x="{vx - 45}" y="{cy - 50}" width="90" height="100" rx="12" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.8"/>')
            px, py = vx + 40, cy - 6            # axis through the neck of the rib
            for ang, op, col in ((22, 0.35, BONE_E), (22 + sign * 13, 1, BONE_E)):
                ex, ey = px + 300 * math.cos(math.radians(ang)), py + 300 * math.sin(math.radians(ang))
                bx, by = px - 50 * math.cos(math.radians(ang)), py - 50 * math.sin(math.radians(ang))
                f.raw(f'<path d="M{bx:.1f},{by:.1f} L{ex:.1f},{ey:.1f}" stroke="{col}" stroke-width="25" stroke-linecap="round" opacity="{op}"/><path d="M{bx:.1f},{by:.1f} L{ex:.1f},{ey:.1f}" stroke="{BONE}" stroke-width="21" stroke-linecap="round" opacity="{op}"/>')
            f.circle(px, py, 5, RED_D, '#fff', 1.5)
            e0 = (px + 300 * math.cos(math.radians(22)), py + 300 * math.sin(math.radians(22)))
            e1 = (px + 300 * math.cos(math.radians(22 + sign * 13)), py + 300 * math.sin(math.radians(22 + sign * 13)))
            arrow(f, f'M{e0[0] + 26:.1f},{e0[1]:.1f} L{e1[0] + 26:.1f},{e1[1]:.1f}')
            b0 = (px - 50 * math.cos(math.radians(22)), py - 50 * math.sin(math.radians(22)))
            b1 = (px - 50 * math.cos(math.radians(22 + sign * 13)), py - 50 * math.sin(math.radians(22 + sign * 13)))
            arrow(f, f'M{b0[0] - 30:.1f},{b0[1]:.1f} L{b1[0] - 30:.1f},{b1[1] - sign * 6:.1f}')
            f.bi(1262, cy - 100, en, zh, 15, INK, 'start', '700')
            return (px, py), e1
        p1, e1 = unit(380, 1, 'Flexion: the rib rotates anteriorly', '前屈：肋骨向前旋转')
        p2, e2 = unit(770, -1, 'Extension: the rib rotates posteriorly', '后伸：肋骨向后旋转')
        label(f, 1262, 505, 'Axis through the neck of the rib', '通过肋颈的轴', RED_D, 'start', 14, to=p1)
        label(f, 1262, 580, 'Front end moves down', '前端下降', GREY, 'start', 14)
        label(f, 1262, 915, 'Front end moves up', '前端上升', GREY, 'start', 14)
        f.bi(1310, 380 + 30, 'Body', '椎体', 12, GREY, 'middle', '600'); f.bi(1310, 770 + 30, 'Body', '椎体', 12, GREY, 'middle', '600')
        note(f, 1262, 990, ['Pale bar: starting position. Angles are exaggerated.'], ['浅色：起始位置。角度有夸大。'])
        f.save('胸椎运动与肋骨转动')
