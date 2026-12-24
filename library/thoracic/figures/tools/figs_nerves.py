"""Figures 07-09: one thoracic spinal nerve in cross-section, the sympathetic trunk with the splanchnic nerves, and the skin
branches of the posterior rami. Nerves are gold (AN-11) and drawn on the model bones (AN-12); soft tissue is schematic."""
from thoracicfig import *  # noqa: F401,F403

MUS_F, MUS_E = '#ead9d3', '#b58a80'


def register(fig):

    @fig('07')
    def section():
        f = Fig('07', 1800, 1180, 'One thoracic spinal nerve at T7: roots, rami and their branches', '第 7 胸椎平面的一条胸神经：根、前后支及其分支')
        K = 5400
        s = Stage(f, 'sup', 0.0, 0.074, 530, 610, K)
        A = lambda x, z: s.P([x, 1.0, z])
        clip_begin(f, 250, 150, 730, 900)
        # skin of the back and schematic muscle masses
        f.path(curve([A(0.105, -0.098), A(0.06, -0.126), A(0.02, -0.131), A(0.0, -0.127), A(-0.02, -0.131), A(-0.06, -0.126), A(-0.105, -0.098)]), '#b7ab95', 3, rough=False)
        for sg in (1, -1):
            f.path(blob([A(sg * 0.006, -0.090), A(sg * 0.02, -0.094), A(sg * 0.024, -0.104), A(sg * 0.014, -0.113), A(sg * 0.005, -0.108)]), MUS_E, 1.4, MUS_F, op=0.9)
            f.path(blob([A(sg * 0.028, -0.098), A(sg * 0.05, -0.094), A(sg * 0.07, -0.098), A(sg * 0.068, -0.110), A(sg * 0.045, -0.117), A(sg * 0.027, -0.112)]), MUS_E, 1.4, MUS_F, op=0.9)
        s.bones(('rib7', 'rib7-left')); s.shape('skeleton-vertebra-t7', BONE_E, BONE, 1.6)
        grid(s, -0.11, 0.11, -0.13, -0.02)
        # spinal cord
        c = A(0, -0.0705)
        f.raw(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="30" ry="25" fill="#f3ead2" stroke="#8a6a10" stroke-width="1.8"/>')
        f.raw(f'<path d="M{c[0] - 14:.1f},{c[1] - 12:.1f} L{c[0] - 5:.1f},{c[1]:.1f} L{c[0] - 14:.1f},{c[1] + 13:.1f} M{c[0] + 14:.1f},{c[1] - 12:.1f} L{c[0] + 5:.1f},{c[1]:.1f} L{c[0] + 14:.1f},{c[1] + 13:.1f} M{c[0] - 5:.1f},{c[1]:.1f} L{c[0] + 5:.1f},{c[1]:.1f}" stroke="#9a8a66" stroke-width="5" fill="none" stroke-linecap="round"/>')
        # right side (image right): roots → spinal nerve → rami
        sn = A(-0.0175, -0.0690)
        nerve(f, [(c[0] + 16, c[1] - 12), A(-0.010, -0.0655), sn], 3)                       # anterior root
        nerve(f, [(c[0] + 16, c[1] + 13), A(-0.010, -0.0735), sn], 3)                       # posterior root
        g = A(-0.0115, -0.0728); f.raw(f'<ellipse cx="{g[0]:.1f}" cy="{g[1]:.1f}" rx="11" ry="7" fill="{NERVE}" stroke="#8a6a10" stroke-width="1.5" transform="rotate(-25 {g[0]:.1f} {g[1]:.1f})"/>')
        ant = [sn, A(-0.030, -0.0665), A(-0.050, -0.0745), A(-0.070, -0.0760), A(-0.090, -0.062), A(-0.104, -0.040)]
        nerve(f, ant, 5, smooth=True)
        post = [sn, A(-0.0205, -0.078), A(-0.0215, -0.0905)]
        nerve(f, post, 4, smooth=True)
        medb = [A(-0.0215, -0.0905), A(-0.016, -0.099), A(-0.010, -0.104)]
        latb = [A(-0.0215, -0.0905), A(-0.032, -0.100), A(-0.046, -0.106)]
        nerve(f, medb, 3, smooth=True); nerve(f, latb, 3, smooth=True)
        nerve(f, [A(-0.046, -0.106), A(-0.056, -0.113), A(-0.060, -0.124)], 2.4, dash='7 5', smooth=True)
        # sympathetic ganglion and rami communicantes
        sg_ = A(-0.0225, -0.0535)
        nerve(f, [sg_, A(-0.0265, -0.0600), A(-0.0270, -0.0668)], 2.4); nerve(f, [(sg_[0] - 12, sg_[1] + 4), A(-0.0215, -0.0610), A(-0.0222, -0.0680)], 2.4)
        f.raw(f'<ellipse cx="{sg_[0]:.1f}" cy="{sg_[1]:.1f}" rx="15" ry="11" fill="{NERVE}" stroke="#8a6a10" stroke-width="1.6"/>')
        f.end()
        for n, p in enumerate([A(-0.0125, -0.0625), (sn[0] + 4, sn[1] - 24), A(-0.0165, -0.083), A(-0.0085, -0.0965), A(-0.039, -0.0985), A(-0.071, -0.111)], 1):
            f.step(p[0], p[1], n)
        f.bi(530, 190, 'Anterior', '前', 14, GREY, 'middle', '700'); f.bi(530, 1010, 'Posterior (skin of the back)', '后（背部皮肤）', 14, GREY, 'middle', '700')
        L, R = 40, 1010
        label(f, L, 330, 'Vertebral body of T7', '第 7 胸椎椎体', GREY, 'start', 14, to=A(0.008, -0.045))
        label(f, L, 450, 'Head of rib 7', '第 7 肋肋头', GREY, 'start', 14, to=A(0.019, -0.0625))
        label(f, L, 560, 'Spinal cord', '脊髓', '#8a6a10', 'start', 14, to=A(0.003, -0.0705))
        label(f, L, 680, 'Transverse process', '横突', GREY, 'start', 14, to=A(0.030, -0.087))
        label(f, L, 790, 'Erector spinae', '竖脊肌', MUS_E, 'start', 14, to=A(0.05, -0.105))
        label(f, L, 900, 'Transversospinal muscles', '横突棘肌', MUS_E, 'start', 14, to=A(0.014, -0.103))
        label(f, R, 215, 'Sympathetic ganglion', '交感干神经节', '#8a6a10', 'start', 14, to=sg_)
        label(f, R, 300, 'Rami communicantes', '交通支', '#8a6a10', 'start', 14, to=A(-0.0268, -0.0625))
        label(f, R, 385, 'Anterior root', '前根', '#8a6a10', 'start', 14, to=A(-0.008, -0.0655))
        label(f, R, 470, 'Anterior ramus (intercostal nerve)', '前支（肋间神经）', '#8a6a10', 'start', 14, to=A(-0.060, -0.0765))
        label(f, R, 590, 'Posterior root and spinal ganglion', '后根与脊神经节', '#8a6a10', 'start', 14, to=g)
        label(f, R, 690, 'Posterior ramus', '后支', '#8a6a10', 'start', 14, to=A(-0.0212, -0.085))
        label(f, R, 790, 'Lateral branch', '外侧支', '#8a6a10', 'start', 14, to=A(-0.034, -0.1015))
        label(f, R, 890, 'Medial branch', '内侧支', '#8a6a10', 'start', 14, to=A(-0.013, -0.102))
        label(f, R, 990, 'Cutaneous branch', '皮支', '#8a6a10', 'start', 14, to=A(-0.057, -0.115))
        step_cards(f, 1330, 170, [
            ('Roots join: the anterior and posterior roots meet at the intervertebral foramen.', '两根汇合：前根和后根在椎间孔处合成脊神经。'),
            ('The nerve divides into a large anterior ramus and a smaller posterior ramus.', '脊神经分为较粗的前支和较细的后支。'),
            ('The posterior ramus turns backward to the deep back muscles.', '后支转向后方，到达背部深层肌。'),
            ('Medial branch: semispinalis thoracis, multifidus and the rotatores.', '内侧支：胸半棘肌、多裂肌和回旋肌。'),
            ('Lateral branch: longissimus, iliocostalis and the levatores costarum.', '外侧支：最长肌、髂肋肌和肋提肌。'),
            ('Skin: the medial branch in the upper six nerves, the lateral branch in the lower six.', '皮肤：上六对由内侧支到达，下六对由外侧支到达。')], w=430)
        note(f, 1330, 900, ['Bones are from the model, seen from above.', 'Cord, nerves and muscles are schematic.', 'The rami communicantes pass below the rib head;', 'they are drawn across it.'],
             ['骨骼取自模型，上面观。', '脊髓、神经和肌为示意。', '交通支从肋头下方经过，', '图上画在肋头表面。'])
        f.save('胸神经的根、前后支及分支')

    @fig('08')
    def sympathetic():
        f = Fig('08', 1800, 1240, 'Thoracic sympathetic trunk and the three splanchnic nerves', '胸交感干与三条内脏神经')
        K = 2300
        b = Stage(f, 'ant', 0.0, -1.285, 520, 600, K)
        title(f, 520, 128, 'A: back wall of the chest from the front', 'A：从前方看胸后壁')
        clip_begin(f, 30, 160, 990, 900)
        for n in range(1, 13):
            for side in ('', '-left'):
                rings = OUTLINES['post-back'].get(BONES[f'rib{n}{side}'])
                if rings:
                    d = ' '.join('M' + ' L'.join('%.1f,%.1f' % b.P2(-p[0], p[1]) for p in r) + 'Z' for r in rings)
                    f.path(d, BONE_E, 1.4, BONE, extra='fill-rule="evenodd"')
        b.spine(LEVELS[1:16])
        grid(b, -0.12, 0.12, 1.02, 1.48)
        # diaphragm level (schematic)
        dia = [b.P([-0.115, 1.115, 0]), b.P([-0.05, 1.150, 0]), b.P([0, 1.128, 0]), b.P([0.05, 1.150, 0]), b.P([0.115, 1.115, 0])]
        f.path(curve(dia), '#a0522d', 2.2, dash='10 7', rough=False)
        gp = {}
        for n in range(1, 13):
            h = LM[f'rib{n}-head']; gp[n] = b.P([h[0] - 0.006, h[1] - 0.002, 0])
        nerve(f, [b.P([LM['rib1-head'][0] - 0.004, 1.47, 0])] + [gp[n] for n in range(1, 13)] + [b.P([-0.024, 1.09, 0])], 4, smooth=True)
        # splanchnic nerves
        great = b.P([-0.007, 1.150, 0]); less = b.P([-0.015, 1.118, 0]); least = b.P([-0.024, 1.098, 0])
        for n in range(5, 10): nerve(f, [gp[n], b.P([-0.011, LM[f'rib{n}-head'][1] - 0.035, 0]), b.P([-0.007, max(LM[f'rib{n}-head'][1] - 0.055, 1.165), 0])], 2.2, smooth=True)
        nerve(f, [b.P([-0.007, 1.26, 0]), b.P([-0.007, 1.20, 0]), great, b.P([-0.003, 1.085, 0])], 4, smooth=True)
        for n in (10, 11): nerve(f, [gp[n], b.P([-0.020, LM[f'rib{n}-head'][1] - 0.02, 0]), less], 2.2, smooth=True)
        nerve(f, [less, b.P([-0.011, 1.075, 0])], 3.2)
        nerve(f, [gp[12], least, b.P([-0.026, 1.070, 0])], 2.6, smooth=True)
        for n in range(1, 13):
            f.raw(f'<ellipse cx="{gp[n][0]:.1f}" cy="{gp[n][1]:.1f}" rx="8" ry="11" fill="{NERVE}" stroke="#8a6a10" stroke-width="1.5"/>')
        f.end()
        for n in (1, 5, 9, 12):
            q = b.at(f't{n}-body-ant'); f.text(q[0] + 14, q[1] + 5, f'T{n}', 13, '#7a6a55', 'middle', '700')
        L, R = 40, 830
        label(f, L, 260, 'First thoracic ganglion', '第 1 胸神经节', '#8a6a10', 'start', 14, to=gp[1])
        label(f, L, 330, 'Sympathetic trunk', '交感干', '#8a6a10', 'start', 14, to=((gp[3][0] + gp[4][0]) / 2, (gp[3][1] + gp[4][1]) / 2))
        label(f, L, 560, 'Thoracic ganglion', '胸神经节', '#8a6a10', 'start', 14, to=gp[7])
        label(f, L, 960, 'Diaphragm (level schematic)', '膈（高度为示意）', '#a0522d', 'start', 14, to=dia[1])
        label(f, R, 560, 'Greater splanchnic nerve (T5–T9)', '内脏大神经（T5–T9）', '#8a6a10', 'start', 14, to=b.P([-0.007, 1.215, 0]))
        label(f, R, 880, 'Lesser splanchnic nerve (T10–T11)', '内脏小神经（T10–T11）', '#8a6a10', 'start', 14, to=less)
        label(f, R, 980, 'Least splanchnic nerve (T12)', '内脏最下神经（T12）', '#8a6a10', 'start', 14, to=least)
        label(f, R, 330, 'Head of a rib', '肋头', GREY, 'start', 14, to=b.P(mirror(LM['rib4-head'])))
        # B: route of one sympathetic fibre
        panel(f, 1130, 150, 640, 560, 'B: route of a sympathetic fibre at one level (schematic)', 'B：一个节段内交感纤维的路径（示意）')
        cx, cy = 1290, 400
        f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="95" ry="72" fill="#f3ead2" stroke="#8a6a10" stroke-width="1.8"/>')
        f.raw(f'<path d="M{cx - 48},{cy + 44} L{cx - 26},{cy + 4} L{cx - 52},{cy - 2} L{cx - 24},{cy - 8} L{cx - 40},{cy - 46} M{cx + 48},{cy + 44} L{cx + 26},{cy + 4} L{cx + 52},{cy - 2} L{cx + 24},{cy - 8} L{cx + 40},{cy - 46} M{cx - 25},{cy} L{cx + 25},{cy}" stroke="#9a8a66" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        f.bi(cx, cy - 100, 'Anterior', '前', 12, GREY, 'middle', '700')
        sn = (1500, 400); gg = (1590, 290)
        nerve(f, [(cx + 52, cy - 2), (cx + 70, cy - 50), (1440, 350), sn], 3, col='#b94334', smooth=True)        # preganglionic in the anterior root
        nerve(f, [(cx + 44, cy + 46), (1420, 450), sn], 3, smooth=True)                                          # posterior root
        nerve(f, [sn, (1700, 400)], 6); nerve(f, [sn, (1560, 470), (1640, 560)], 4, smooth=True)
        nerve(f, [(1528, 396), (1570, 330), gg], 2.6, col='#b94334'); nerve(f, [(gg[0] + 6, gg[1] + 8), (1610, 340), (1612, 396)], 2.6, col='#365e91')
        nerve(f, [(gg[0], 215), gg, (gg[0], 365)], 4)
        f.raw(f'<ellipse cx="{gg[0]}" cy="{gg[1]}" rx="16" ry="21" fill="{NERVE}" stroke="#8a6a10" stroke-width="1.6"/>')
        nerve(f, [(gg[0] - 6, gg[1] + 10), (1545, 330), (1490, 300)], 2.6, col='#b94334', dash='7 5')
        for n, p in enumerate([(cx + 66, cy - 26), (1420, 330), (1540, 345), (gg[0] + 30, gg[1]), (1630, 352)], 1): f.step(p[0], p[1], n)
        label(f, 1150, 560, 'Lateral horn (T1–L2)', '侧角（T1–L2）', '#b94334', 'start', 14, to=(cx + 52, cy - 2))
        label(f, 1150, 640, 'Spinal cord', '脊髓', '#8a6a10', 'start', 14, to=(cx - 30, cy + 60))
        label(f, 1380, 640, 'Posterior ramus', '后支', '#8a6a10', 'start', 14, to=(1622, 540))
        label(f, 1600, 640, 'Anterior ramus', '前支', '#8a6a10', 'start', 14, to=(1690, 404))
        label(f, 1380, 250, 'Splanchnic nerve', '内脏神经', '#b94334', 'start', 14, to=(1500, 304))
        step_cards(f, 1130, 740, [
            ('Preganglionic cell body in the lateral horn.', '节前神经元的胞体在侧角。'),
            ('Its axon leaves through the anterior root.', '轴突经前根离开脊髓。'),
            ('White ramus communicans (red) to the sympathetic trunk.', '经白交通支（红色）进入交感干。'),
            ('Ganglion of the trunk; some fibres pass on as a splanchnic nerve.', '交感干神经节；一部分纤维继续走行，成为内脏神经。'),
            ('Grey ramus communicans (blue) returns to the spinal nerve at every level.', '灰交通支（蓝色）返回脊神经，每个节段都有。')], w=640)
        note(f, 40, 1100, ['The position of the trunk beside the rib heads and the courses of the splanchnic nerves are schematic.',
                           'Greater: coeliac ganglia. Lesser: aorticorenal or superior mesenteric ganglion. Least: renal plexus.'],
             ['交感干在肋头旁的位置和内脏神经的走行为示意。', '内脏大神经到腹腔神经节；内脏小神经到主动脉肾神经节或肠系膜上神经节；内脏最下神经到肾丛。'])
        f.save('胸交感干与内脏神经')

    @fig('09')
    def skin():
        f = Fig('09', 1800, 1180, 'Skin branches of the thoracic posterior rami', '胸神经后支的皮支')
        K = 2050
        s = Stage(f, 'post', 0.0, -1.262, 700, 640, K)
        s.cage(vertebrae=LEVELS[1:16], op=0.75); scapulae(s, 0.3)
        ang = {n: LM[f'rib{n}-angle'] for n in range(1, 13)}
        up, low = [], []
        for n in range(1, 7):      # upper six: medial branch reaches the skin beside the spinous process
            y = LM[f't{n}-tp'][1]
            a = [-0.016, y - 0.004, 0]; e = [-0.010, y - 0.022, 0]; t = [-0.045 - 0.004 * n, y - 0.034, 0]
            nerve(f, [s.P(a), s.P(e)], 3); nerve(f, [s.P(e), s.P(t)], 2.2, dash='7 5')
            f.circle(*s.P(e), 5, NERVE, '#8a6a10', 1.5); up.append(s.P(e))
        for k, n in enumerate(range(7, 13)):   # lower six: lateral branch descends and reaches the skin near the line of the rib angles
            y = LM[f't{n}-tp'][1]
            drop = 0.035 + 0.011 * k
            a = [-0.018, y - 0.004, 0]; e = [-0.058 - 0.002 * k, y - drop, 0]; t = [e[0] - 0.012, e[1] - 0.04, 0]
            nerve(f, [s.P(a), s.P([(a[0] + e[0]) / 2 + 0.006, (a[1] + e[1]) / 2 + 0.008, 0]), s.P(e)], 3, smooth=True); nerve(f, [s.P(e), s.P(t)], 2.2, dash='7 5')
            f.circle(*s.P(e), 5, NERVE, '#8a6a10', 1.5); low.append(s.P(e))
        for n in (1, 6, 7, 12):
            q = s.at(f't{n}-sp'); f.text(q[0] - 22, q[1] + 2, f'T{n}', 13, '#7a6a55', 'middle', '700')
        R = 1160
        label(f, R, 250, 'Medial branches of T1–T6', '第 1–6 胸神经后支的内侧支', '#8a6a10', 'start', 15, to=up[2])
        label(f, R, 300, 'reach the skin beside the spinous processes', '在棘突旁到达皮肤', GREY, 'start', 14)
        label(f, R, 640, 'Lateral branches of T7–T12', '第 7–12 胸神经后支的外侧支', '#8a6a10', 'start', 15, to=low[2])
        label(f, R, 690, 'reach the skin near the line of the rib angles', '在肋角连线附近到达皮肤', GREY, 'start', 14)
        label(f, R, 960, 'Lateral branch of T12', '第 12 胸神经后支的外侧支', '#8a6a10', 'start', 14, to=low[5])
        label(f, R, 1010, 'crosses the iliac crest to the buttock', '越过髂嵴到臀部皮肤', GREY, 'start', 14)
        panel(f, 40, 420, 300, 250, 'Key', '图例', GREY)
        nerve(f, [(60, 520), (110, 520)], 3); f.bi(122, 520, 'Branch in the muscles', '肌内的一段', 13, INK, 'start', '600')
        f.circle(85, 575, 5, NERVE, '#8a6a10', 1.5); f.bi(122, 575, 'Reaches the skin', '到达皮肤处', 13, INK, 'start', '600')
        nerve(f, [(60, 630), (110, 630)], 2.2, dash='7 5'); f.bi(122, 630, 'Under the skin', '皮下的一段', 13, INK, 'start', '600')
        note(f, 40, 730, ['Only the right side is drawn.', 'A lower branch may descend four rib-breadths.', 'The exact points are schematic.'],
             ['只画右侧。', '下位分支可下降约四根肋的宽度。', '图上的出皮点为示意。'])
        f.save('胸神经后支的皮支')
