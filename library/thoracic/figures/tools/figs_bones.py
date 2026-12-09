"""Figures 01-04: surface levels, a typical thoracic vertebra, costal facets by level, the rib joints and their ligaments."""
from thoracicfig import *  # noqa: F401,F403

RED_D = '#8c2f39'


def register(fig):

    @fig('01')
    def back():
        f = Fig('01', 1800, 1180, 'Thoracic spine and ribs from behind, with the surface guides to T3 and T7', '胸椎与肋骨后面观，以及第 3、第 7 胸椎的体表标志')
        K = 2050
        s = Stage(f, 'post', 0.0, -1.262, 760, 640, K)
        s.cage(vertebrae=LEVELS[1:16]); scapulae(s, 0.6)
        L, R = 40, 1250
        m3 = scap_medial(1.376); m3l = mirror(m3)
        a7 = LM['scapula-inferior-angle']; a7l = mirror(a7)
        dash_line(f, s.P(m3), s.P(m3l)); dash_line(f, s.P(a7), s.P(a7l))
        label(f, L, 205, 'C7 spinous process', '第 7 颈椎棘突', INK, 'start', 14, to=s.at('c7-sp'))
        label(f, L, 275, 'T1 spinous process', '第 1 胸椎棘突', INK, 'start', 14, to=s.at('t1-sp'))
        label(f, L, 395, 'T3 spinous process', '第 3 胸椎棘突', RED_D, 'start', 14, to=s.at('t3-sp'))
        label(f, L, 630, 'T7 spinous process', '第 7 胸椎棘突', RED_D, 'start', 14, to=s.at('t7-sp'))
        label(f, L, 930, 'T12 spinous process', '第 12 胸椎棘突', INK, 'start', 14, to=s.at('t12-sp'))
        label(f, L, 1020, 'Twelfth rib', '第 12 肋', GREY, 'start', 14, to=s.P(mirror(LM['rib12-angle'])))
        label(f, L, 500, 'Transverse process of T5', '第 5 胸椎横突', GREY, 'start', 14, to=s.P(mirror(LM['t5-tp'])))
        label(f, L, 760, 'Angle of the rib', '肋角', GREY, 'start', 14, to=s.P(mirror(LM['rib8-angle'])))
        label(f, R, 205, 'First rib', '第 1 肋', GREY, 'start', 14, to=s.P([-0.058, 1.425, -0.02]))
        label(f, R, 330, 'Spine of the scapula (medial end)', '肩胛冈（内侧端）', RED_D, 'start', 14, to=s.P(m3))
        label(f, R, 450, 'Medial border of the scapula', '肩胛骨内侧缘', GREY, 'start', 14, to=s.P(scap_medial(1.32)))
        label(f, R, 600, 'Inferior angle of the scapula', '肩胛骨下角', RED_D, 'start', 14, to=s.P(a7))
        t = LM['t9-tp']; label(f, R, 740, 'Costotransverse joint', '肋横突关节', GREY, 'start', 14, to=s.P([t[0] - 0.004, t[1], t[2]]))
        label(f, R, 860, 'Floating ribs (11 and 12)', '浮肋（第 11、12 肋）', GREY, 'start', 14, to=s.at('rib11-angle'))
        for n in range(2, 13):
            q = s.at(f'rib{n}-angle'); f.text(q[0] + 16, q[1] + 22, str(n), 13, '#7a6a55', 'middle', '700')
        note(f, R, 950, ['Standing, arms hanging: the scapular spine line crosses T3.', 'The line of the inferior angles crosses T7.', 'A spinous tip lies lower than the body of its own vertebra.'],
             ['直立、两臂下垂：肩胛冈内侧端连线通过第 3 胸椎棘突。', '肩胛骨下角连线通过第 7 胸椎棘突。', '棘突尖低于本椎骨的椎体。'])
        f.save('胸椎与肋骨后面观及体表标志')

    @fig('02')
    def typical():
        f = Fig('02', 1800, 1060, 'A typical thoracic vertebra (T6): superior and right lateral views', '典型胸椎（第 6 胸椎）：上面观与右侧面观')
        K = 6600
        a = Stage(f, 'sup', 0.0, 0.068, 520, 560, K)
        a.shape('skeleton-vertebra-t6', BONE_E, BONE, 1.8)
        grid(a, -0.05, 0.05, -0.11, -0.02)
        title(f, 520, 130, 'Superior view', '上面观')
        A = lambda x, z: a.P([x, 1.0, z])

        def facet(st, p, rx, ry, rot=0):
            st.f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{rx}" ry="{ry}" transform="rotate({rot} {p[0]:.1f} {p[1]:.1f})" fill="{CART}" stroke="{CART_E}" stroke-width="1.6"/>')
        for sg in (1, -1):
            facet(a, A(sg * 0.0165, -0.060), 7, 15, -sg * 20)      # superior costal facet on the side of the body
            facet(a, A(sg * 0.0125, -0.0755), 12, 8, sg * 15)      # superior articular facet
            facet(a, A(sg * 0.0335, -0.0868), 8, 6, sg * 25)       # transverse costal facet
        f.bi(520, 215, 'Anterior', '前', 14, GREY, 'middle', '700'); f.bi(520, 915, 'Posterior', '后', 14, GREY, 'middle', '700')
        L, R = 40, 790
        label(f, L, 330, 'Vertebral body (heart-shaped)', '椎体（心形）', INK, 'start', 14, to=A(0.008, -0.045))
        label(f, L, 470, 'Superior costal facet', '上肋凹', CART_E, 'start', 14, to=A(0.0165, -0.060))
        label(f, L, 560, 'Pedicle', '椎弓根', GREY, 'start', 14, to=A(0.0135, -0.067))
        label(f, L, 650, 'Transverse process', '横突', INK, 'start', 14, to=A(0.026, -0.084))
        label(f, L, 740, 'Transverse costal facet', '横突肋凹', CART_E, 'start', 14, to=A(0.0335, -0.0868))
        label(f, L, 860, 'Spinous process', '棘突', INK, 'start', 14, to=A(0.0, -0.097))
        label(f, R, 330, 'Vertebral foramen (round, narrow)', '椎孔（圆而窄）', GREY, 'start', 14, to=A(-0.002, -0.071))
        label(f, R, 440, 'Superior articular facet', '上关节面', CART_E, 'start', 14, to=A(-0.0125, -0.0755))
        label(f, R, 850, 'Lamina', '椎弓板', GREY, 'start', 14, to=A(-0.008, -0.084))
        b = Stage(f, 'lat', -0.064, -1.316, 1480, 560, K)
        b.shape('skeleton-vertebra-t6', BONE_E, BONE, 1.8)
        grid(b, -0.11, -0.02, 1.27, 1.36)
        title(f, 1480, 130, 'Right lateral view', '右侧面观')
        Bp = lambda z, y: b.P([0, y, z])
        facet(b, Bp(-0.0585, 1.3305), 9, 6); facet(b, Bp(-0.0585, 1.3115), 9, 6)
        facet(b, Bp(-0.0875, 1.3335), 7, 6); facet(b, Bp(-0.0735, 1.340), 6, 12, -15)
        f.bi(1750, 430, 'Anterior', '前', 14, GREY, 'middle', '700')
        label(f, 1560, 250, 'Superior costal facet (rib 6)', '上肋凹（接第 6 肋）', CART_E, 'start', 14, to=Bp(-0.0585, 1.3305))
        label(f, 1400, 800, 'Inferior costal facet (rib 7)', '下肋凹（接第 7 肋）', CART_E, 'start', 14, to=Bp(-0.0585, 1.3115))
        label(f, 1640, 700, 'Vertebral body', '椎体', INK, 'start', 14, to=Bp(-0.042, 1.320))
        label(f, 1180, 215, 'Superior articular process', '上关节突', CART_E, 'start', 14, to=Bp(-0.0735, 1.342))
        label(f, 1075, 300, 'Transverse costal facet', '横突肋凹', CART_E, 'start', 14, to=Bp(-0.0875, 1.3335))
        label(f, 1075, 790, 'Spinous process (slopes downward)', '棘突（向下倾斜）', INK, 'start', 14, to=Bp(-0.094, 1.297))
        label(f, 1075, 880, 'Inferior articular process', '下关节突', GREY, 'start', 14, to=Bp(-0.0855, 1.308))
        note(f, 40, 960, ['Blue areas mark the joint surfaces; their positions on the model outline are schematic.'], ['蓝色区域表示关节面；它们在模型轮廓上的位置为示意。'])
        f.save('典型胸椎')

    @fig('03')
    def levels():
        f = Fig('03', 1800, 1180, 'Thoracic column from the right: the kyphosis and the costal facets level by level', '胸椎右侧面观：后凸与各节段的肋凹')
        K = 2350
        s = Stage(f, 'lat', -0.045, -1.285, 620, 640, K)
        s.spine(LEVELS[1:15])
        grid(s, -0.11, 0.02, 1.08, 1.46)
        Lp = lambda z, y: s.P([0, y, z])

        def axis(n):
            a, b = LM[f't{n - 1}-body' if n > 1 else 'c7-body'], LM[f't{n + 1}-body' if n < 12 else 'l1-body']
            dz, dy = a[2] - b[2], a[1] - b[1]; m = math.hypot(dz, dy); return dz / m, dy / m

        def dot(z, y, r=5.5, whole=False):
            q = Lp(z, y); f.raw(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r + (2.5 if whole else 0)}" fill="{CART}" stroke="{CART_E}" stroke-width="1.6"/>'); return q
        pts = {}
        for n in range(1, 13):
            b = LM[f't{n}-body']; az, ay = axis(n); h = 0.0095
            back = (b[2] - 0.013 * ay, b[1] + 0.013 * az)                    # posterior part of the side of the body
            up = (back[0] + h * az, back[1] + h * ay); dn = (back[0] - h * az, back[1] - h * ay)
            if n == 1: pts[n] = [dot(*up, whole=True), dot(*dn)]
            elif n <= 9: pts[n] = [dot(*up), dot(*dn)]
            elif n == 10: pts[n] = [dot(back[0] + 0.3 * h * az, back[1] + 0.3 * h * ay, whole=True)]
            else: pts[n] = [dot(back[0] - 0.006 * ay, back[1] + 0.006 * az, whole=True)]
            if n <= 10:
                t = LM[f't{n}-tp']; q = Lp(t[2] + 0.004, t[1]); f.raw(f'<rect x="{q[0] - 5:.1f}" y="{q[1] - 5:.1f}" width="10" height="10" rx="2" fill="{CART}" stroke="{CART_E}" stroke-width="1.6"/>'); pts[('tp', n)] = q
            c = Lp(b[2] + 0.004, b[1]); f.text(c[0] + 6, c[1] + 5, f'T{n}', 13, '#7a6a55', 'middle', '700')
        # kyphosis: lines along the upper endplate of T4 and the lower endplate of T12
        for n, sign in ((4, 1), (12, -1)):
            b = LM[f't{n}-body']; az, ay = axis(n); c = (b[2] + sign * 0.0125 * az, b[1] + sign * 0.0125 * ay)
            p1, p2 = Lp(c[0] - 0.02 * ay, c[1] + 0.02 * az), Lp(c[0] + 0.085 * ay, c[1] - 0.085 * az)
            dash_line(f, p1, p2); pts[('end', n)] = p2
        L, R = 40, 960
        label(f, R, 190, 'T1: a whole facet for rib 1 above, a demifacet for rib 2 below', '第 1 胸椎：上方是接第 1 肋的完整关节面，下方是接第 2 肋的半关节面', CART_E, 'start', 14, to=pts[1][0])
        label(f, R, 330, 'Upper endplate of T4', '第 4 胸椎上终板', RED_D, 'start', 14, to=pts[('end', 4)])
        label(f, R, 470, 'T2–T9: a demifacet above and a demifacet below', '第 2–9 胸椎：上、下各一个半关节面', CART_E, 'start', 14, to=pts[6][0])
        label(f, R, 610, 'A rib head sits across two vertebrae and the disc', '一个肋头跨在两块椎骨和椎间盘上', GREY, 'start', 14, to=((pts[7][1][0] + pts[8][0][0]) / 2, (pts[7][1][1] + pts[8][0][1]) / 2))
        label(f, R, 760, 'T10: one whole facet for rib 10', '第 10 胸椎：一个接第 10 肋的完整关节面', CART_E, 'start', 14, to=pts[10][0])
        label(f, R, 880, 'T11 and T12: one whole facet on the pedicle', '第 11、12 胸椎：椎弓根上一个完整关节面', CART_E, 'start', 14, to=pts[12][0])
        label(f, R, 1010, 'Lower endplate of T12', '第 12 胸椎下终板', RED_D, 'start', 14, to=pts[('end', 12)])
        label(f, L, 330, 'Transverse costal facet (T1–T10)', '横突肋凹（第 1–10 胸椎）', CART_E, 'start', 14, to=pts[('tp', 3)])
        label(f, L, 560, 'Spinous processes slope downward', '棘突向下倾斜', INK, 'start', 14, to=s.at('t6-sp', dy=0.012, dz=0.012))
        label(f, L, 930, 'No transverse costal facet on T11 and T12', '第 11、12 胸椎没有横突肋凹', GREY, 'start', 14, to=s.at('t11-tp', dz=0.004))
        label(f, L, 200, 'C7', '第 7 颈椎', GREY, 'start', 14, to=s.at('c7-sp'))
        label(f, L, 1040, 'L1', '第 1 腰椎', GREY, 'start', 14, to=s.at('l1-sp'))
        panel(f, 1420, 380, 340, 150, 'Thoracic kyphosis', '胸椎后凸', RED_D)
        note(f, 1436, 455, ['Angle between the two red lines;', '20–40° is commonly called normal.'], ['两条红色虚线的夹角；', '一般把 20–40° 称为正常。'])
        panel(f, 1420, 570, 340, 215, 'Key', '图例', GREY)
        note(f, 1436, 645, ['Circle: facet for the head of a rib', '(large circle = whole facet).', 'Square: facet for the tubercle.'], ['圆点：接肋头的关节面', '（大圆 = 完整关节面）。', '方块：接肋结节的关节面。'])
        f.bi(900, 640, 'Anterior', '前', 14, GREY, 'middle', '700')
        f.save('胸椎侧面观后凸与各节段肋凹')

    @fig('04')
    def joints():
        f = Fig('04', 1800, 1100, 'Costovertebral and costotransverse joints with their ligaments', '肋头关节、肋横突关节及其韧带')
        K = 5200
        s = Stage(f, 'sup', -0.02, 0.066, 520, 590, K)
        clip_begin(f, 30, 150, 1000, 820)
        s.bones(('rib7', 'rib7-left')); s.shape('skeleton-vertebra-t7', BONE_E, BONE, 1.6)
        f.end()
        grid(s, -0.09, 0.05, -0.11, -0.02)
        title(f, 520, 128, 'A: seventh ribs and T7 from above', 'A：第 7 肋与第 7 胸椎（上面观）')
        A = lambda x, z: s.P([x, 1.0, z])
        f.bi(520, 215, 'Anterior', '前', 14, GREY, 'middle', '700')
        # ligaments on the right side (image right)
        for tip in ((-0.010, -0.047), (-0.0125, -0.054), (-0.0135, -0.060)): ligament(f, [A(-0.0185, -0.0605), A(*tip)], w=5)
        for k in range(3):
            t = k / 2; ligament(f, [A(-0.0235 - 0.007 * t, -0.0715 - 0.0045 * t), A(-0.0225 - 0.008 * t, -0.0775 - 0.004 * t)], w=5)
        ligament(f, [A(-0.0375, -0.0875), A(-0.043, -0.0815)], w=6)
        ring(f, A(0.0170, -0.0625), 15); ring(f, A(0.0355, -0.0835), 15)
        L = 40
        label(f, L, 330, 'Vertebral body of T7', '第 7 胸椎椎体', GREY, 'start', 14, to=A(0.006, -0.042))
        label(f, L, 470, 'Costovertebral joint (head of the rib)', '肋头关节（肋椎关节）', RED_D, 'start', 14, to=A(0.0185, -0.0615))
        label(f, L, 820, 'Costotransverse joint', '肋横突关节', RED_D, 'start', 14, to=A(0.037, -0.0845))
        label(f, L, 900, 'Transverse process', '横突', GREY, 'start', 14, to=A(0.027, -0.0875))
        label(f, 620, 300, 'Radiate ligament (three bands)', '肋头辐状韧带（三束）', '#3f5a66', 'start', 14, to=A(-0.0118, -0.051))
        label(f, 700, 420, 'Neck of the rib', '肋颈', GREY, 'start', 14, to=A(-0.026, -0.0685))
        label(f, 700, 760, 'Tubercle of the rib', '肋结节', GREY, 'start', 14, to=A(-0.046, -0.0835))
        label(f, 430, 900, 'Costotransverse ligament', '肋横突韧带', '#3f5a66', 'start', 14, to=A(-0.0265, -0.0765))
        label(f, 700, 860, 'Lateral costotransverse ligament', '肋横突外侧韧带', '#3f5a66', 'start', 14, to=A(-0.0405, -0.0845))
        LIG = '#3f5a66'

        def rr(x, y, w, h, fill=BONE, col=BONE_E, rx=14): f.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{col}" stroke-width="1.8"/>')

        def bar(pts, w=30):
            d = curve(pts)
            f.raw(f'<path d="{d}" fill="none" stroke="{BONE_E}" stroke-width="{w + 3.6}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{BONE}" stroke-width="{w}" stroke-linecap="round"/>')
        # B: costovertebral joint from the right side (schematic)
        panel(f, 1090, 150, 680, 400, 'B: head of rib 7 on T6, the disc and T7 (right side, schematic)', 'B：第 7 肋肋头与第 6、7 胸椎及椎间盘（右侧面，示意）')
        rr(1400, 225, 190, 120); rr(1400, 385, 190, 120); rr(1404, 345, 182, 40, CART, CART_E, 6)
        f.text(1560, 292, 'T6', 14, '#7a6a55', 'middle', '700'); f.text(1560, 452, 'T7', 14, '#7a6a55', 'middle', '700')
        bar([(1180, 392), (1300, 374), (1395, 366)], 34)
        f.raw(f'<ellipse cx="1404" cy="365" rx="30" ry="40" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.8"/>')
        for tip in ((1492, 300), (1500, 365), (1492, 430)): ligament(f, [(1428, 365), tip], w=6)
        f.raw('<path d="M1380,365 L1426,365" stroke="#3f5a66" stroke-width="4" stroke-dasharray="5 4"/>')
        label(f, 1110, 250, 'Radiate ligament', '肋头辐状韧带', LIG, 'start', 14, to=(1476, 312))
        label(f, 1110, 470, 'Intra-articular ligament (crest of the head to the disc)', '肋头关节内韧带（肋头嵴到椎间盘）', LIG, 'start', 14, to=(1392, 367))
        label(f, 1640, 372, 'Disc', '椎间盘', CART_E, 'start', 14, to=(1575, 365))
        label(f, 1110, 330, 'Neck of rib 7', '第 7 肋肋颈', GREY, 'start', 14, to=(1240, 380))
        # C: costotransverse region from behind (schematic)
        panel(f, 1090, 580, 680, 400, 'C: ribs 6 and 7 on the transverse processes (from behind, right side, schematic)', 'C：第 6、7 肋与横突（后面观，右侧，示意）')
        for y0 in (690, 870):
            bar([(1215, y0 - 6), (1400, y0), (1560, y0 + 26), (1740, y0 + 78)], 30)
        for y0, t in ((690, 'T6'), (870, 'T7')):
            rr(1130, y0 - 22, 300, 46, BONE, BONE_E, 22); f.text(1160, y0 + 5, t, 14, '#7a6a55', 'middle', '700')
        ligament(f, [(1300, 852), (1318, 716)], w=10)
        ligament(f, [(1418, 872), (1470, 880)], w=8)
        ring(f, (1432, 692), 14)
        label(f, 1500, 790, 'Superior costotransverse ligament', '肋横突上韧带', LIG, 'start', 14, to=(1312, 780))
        label(f, 1500, 950, 'Lateral costotransverse ligament', '肋横突外侧韧带', LIG, 'start', 14, to=(1446, 878))
        label(f, 1110, 780, 'Transverse process', '横突', GREY, 'start', 14, to=(1230, 698))
        label(f, 1110, 950, 'Neck of rib 7 (behind the process)', '第 7 肋肋颈（在横突后方被遮住的部分）', GREY, 'start', 14, to=(1250, 868))
        note(f, 40, 1000, ['A is drawn on the model bones; ligaments in A, and all of B and C, are schematic.'], ['A 画在模型骨骼上；A 中的韧带以及 B、C 两图均为示意。'])
        f.save('肋头关节与肋横突关节的韧带')
