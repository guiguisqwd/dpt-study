"""Figures 08-11: eight cervical nerves, cervical plexus with the accessory and phrenic nerves, occipital nerves,
interscalene triangle and vertebral artery. The model has centre lines for the brachial plexus, the subclavian vessels and the
vertebral artery; the cervical plexus branches, the phrenic nerve and the occipital nerves are drawn by hand from the text sources."""
from cervfig import *  # noqa: F401,F403

DEEP = '#9a6a00'


def register(fig):

    @fig('08')
    def eight_nerves():
        f = Fig('08', 1900, 1330, 'Eight cervical nerves, seven cervical vertebrae', '八对颈神经，七块颈椎')
        title(f, 520, 150, 'Where each nerve leaves (schematic, anterior to the right)', '每对神经从哪里穿出（示意，前方在右）')
        y0, step, bh = 215, 92, 60
        names = [('Occiput', '枕骨'), ('C1 (atlas)', 'C1（寰椎）'), ('C2 (axis)', 'C2（枢椎）'), ('C3', 'C3'), ('C4', 'C4'), ('C5', 'C5'), ('C6', 'C6'), ('C7', 'C7'), ('T1', 'T1'), ('T2', 'T2')]
        f.raw(f'<rect x="372" y="{y0 - 10}" width="56" height="{step * 10 + 30}" rx="24" fill="#efe8f5" stroke="#b9a9c9" stroke-width="1.4"/>')
        for i, (en, zh) in enumerate(names):
            y = y0 + i * step
            fill = '#efe6cf' if i == 0 else (BONE if i < 8 else '#eef3ee')
            f.raw(f'<rect x="470" y="{y}" width="230" height="{bh}" rx="12" fill="{fill}" stroke="{BONE_E}" stroke-width="1.6"/>')
            f.bi(585, y + 26, en, zh, 15, INK, 'middle', '700')
            f.raw(f'<path d="M430,{y + 14} L470,{y + 20} M430,{y + 46} L470,{y + 40}" stroke="{BONE_E}" stroke-width="1.2" fill="none"/>')
        nerves = ['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'T1', 'T2']
        for i, n in enumerate(nerves):
            gy = y0 + i * step + bh + (step - bh) / 2
            col = NERVE if i < 8 else TEAL
            if n == 'T2': gy = y0 + 10 * step - 8
            cord(f, [(410, gy - 20), (450, gy - 4), (520, gy), (760, gy)], col, 5)
            f.raw(f'<rect x="768" y="{gy - 15:.0f}" width="92" height="30" rx="15" fill="{col}"/>')
            f.text(814, gy + 5, n + ' nerve', 14, '#fff', 'middle', '700')
        TEXTS.setdefault('08', []).extend([('Spinal cord', '脊髓')])
        f.bi(400, y0 + step * 10 + 50, 'Spinal cord', '脊髓', 14, '#6a5a80', 'middle', '600')
        # rule cards
        gy = lambda i: y0 + i * step + bh + (step - bh) / 2
        for a, b, col in [(gy(0) - 14, gy(6) + 14, NERVE), (gy(7) - 14, gy(7) + 14, RED), (gy(8) - 14, y0 + 10 * step + 6, TEAL)]:
            f.path(f'M880,{a:.0f} L900,{a:.0f} L900,{b:.0f} L880,{b:.0f}', col, 2.4, rough=False)
        card(f, 920, gy(2), 300, 'Nerves C1 to C7 leave above the vertebra of the same number.', 'C1 到 C7 神经从同序数椎骨的上方穿出。', NERVE, 14)
        card(f, 920, gy(7) - 50, 300, 'The C8 nerve has no vertebra of its own. It leaves below C7.', 'C8 神经没有对应的椎骨，从 C7 下方穿出。', RED, 14)
        card(f, 920, gy(8) + 30, 300, 'From T1 downward every nerve leaves below its own vertebra.', '从 T1 往下，每对神经都从同序数椎骨的下方穿出。', TEAL, 14)
        f.bi(60, 520, 'Disc level C5–C6', 'C5–C6 椎间盘平面', 15, RED, 'start', '700')
        f.bi(60, 580, 'holds the C6 nerve', '是 C6 神经', 15, RED, 'start', '700')
        f.leader(215, 560, 366, gy(5), RED)
        TEXTS['08'].extend([('Disc level C5–C6', 'C5–C6 椎间盘平面'), ('holds the C6 nerve', '是 C6 神经')])
        # ---- one spinal nerve, seen from above
        title(f, 1540, 150, 'One cervical nerve, seen from above', '一对颈神经，上面观')
        st = Stage(f, 'sup', 0, 0.028, 1500, 590, 7600); L = st.L
        st.bone('Vertebra C5', 1.5)
        c = L(0, -0.0245); f.raw(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="50" ry="34" fill="#efe8f5" stroke="#9a8ab0" stroke-width="1.5"/>')
        f.raw(f'<path d="M{c[0] - 20:.1f},{c[1] - 12:.1f} L{c[0]:.1f},{c[1]:.1f} L{c[0] + 20:.1f},{c[1] - 12:.1f} M{c[0] - 22:.1f},{c[1] + 14:.1f} L{c[0]:.1f},{c[1]:.1f} L{c[0] + 22:.1f},{c[1] + 14:.1f}" stroke="#9a8ab0" stroke-width="5" fill="none" stroke-linecap="round"/>')
        va = L(-0.0195, -0.0125); f.circle(va[0], va[1], 11, ARTERY, '#fff', 2)
        nerve(f, [(c[0] + 26, c[1] - 14), L(-0.012, -0.0185), L(-0.0175, -0.0165)], 3.4); nerve(f, [(c[0] + 28, c[1] + 16), L(-0.011, -0.0235), L(-0.0175, -0.0185)], 3.4)
        g = L(-0.0145, -0.0215); f.raw(f'<ellipse cx="{g[0]:.1f}" cy="{g[1]:.1f}" rx="13" ry="9" fill="{NERVE}" stroke="{shade(NERVE)}" stroke-width="1.5" transform="rotate(-25 {g[0]:.1f} {g[1]:.1f})"/>')
        nerve(f, [L(-0.0175, -0.0175), L(-0.022, -0.0160), L(-0.028, -0.0125), L(-0.036, -0.007), L(-0.042, -0.002)], 6)
        nerve(f, [L(-0.022, -0.0160), L(-0.028, -0.022), L(-0.031, -0.031), L(-0.030, -0.042), L(-0.026, -0.052)], 4)
        label(f, 1180, 250, 'Anterior root (motor)', '前根（运动）', DEEP, 'start', 14, to=L(-0.010, -0.0185))
        label(f, 1180, 330, 'Vertebral artery in the transverse foramen', '横突孔内的椎动脉', ARTERY, 'start', 14, to=va)
        label(f, 1610, 250, 'Anterior ramus (joins a plexus)', '前支（组成颈丛或臂丛）', DEEP, 'start', 14, to=L(-0.039, -0.0045))
        label(f, 1180, 930, 'Posterior root and its ganglion (sensory)', '后根及其神经节（感觉）', DEEP, 'start', 14, to=g)
        label(f, 1180, 1010, 'Spinal cord', '脊髓', '#6a5a80', 'start', 14, to=(c[0] - 30, c[1] + 6))
        label(f, 1610, 930, 'Posterior ramus (to the back)', '后支（到颈后部）', DEEP, 'start', 14, to=L(-0.030, -0.040))
        label(f, 1610, 1010, 'Spinal nerve in the foramen', '椎间孔内的脊神经', DEEP, 'start', 14, to=L(-0.0185, -0.0172))
        f.save('八对颈神经与七块颈椎')

    @fig('09')
    def cervical_plexus():
        f = Fig('09', 1900, 1330, 'Cervical plexus, phrenic nerve and accessory nerve (right lateral view)', '颈丛、膈神经与副神经（右侧面观）')
        clip_begin(f, 330, 110, 880, 1100)
        st = Stage(f, 'lat', -0.005, -1.495, 770, 650, 4300); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
        spine_lat(st, op=0.75)
        st.muscle('trapezius', op=0.55, parts=['Ascending part of trapezius muscle'])
        st.muscle('scalenus-medius', op=0.55); st.muscle('scalenus-anterior', op=0.75)
        nerve(f, [L(-0.014, 1.506), L(-0.008, 1.49), L(-0.003, 1.47), L(0.000, 1.44), L(0.003, 1.412), L(0.010, 1.385)], 3.6, col=DEEP)          # phrenic on anterior scalene
        st.muscle('sternocleidomastoid', op=0.5)
        pb = lambda y: border(st, 'Sternocleidomastoid muscle', y, 'back')
        NP = (pb(1.487), 1.487); P = L(*NP)
        nerve(f, [P, L(pb(1.515) - 0.004, 1.515), L(pb(1.545) - 0.006, 1.548), L(-0.052, 1.585), L(-0.056, 1.612)], 3.6)                       # lesser occipital
        nerve(f, [P, L(NP[0] + 0.008, 1.508), L(NP[0] + 0.012, 1.530), L(-0.012, 1.552), L(-0.012, 1.572)], 3.6)                              # great auricular
        nerve(f, [L(NP[0] + 0.011, 1.526), L(0.004, 1.538), L(0.016, 1.542)], 3)
        nerve(f, [P, L(NP[0] + 0.020, 1.489), L(0.030, 1.492), L(0.050, 1.500)], 3.6)                                                         # transverse cervical
        nerve(f, [L(0.030, 1.492), L(0.045, 1.478)], 3)
        for end in [(0.040, 1.398), (0.005, 1.388), (-0.045, 1.398)]:                                                                          # supraclavicular
            nerve(f, [P, L(NP[0] + 0.004, 1.462), L(NP[0] + 0.006 + (end[0] - NP[0]) * 0.35, 1.432), L(*end)], 3.2)
        acc0 = (pb(1.503), 1.503)
        nerve(f, [L(-0.002, 1.552), L(-0.010, 1.535), L(acc0[0] + 0.008, 1.512)], 3.4, dash='7 5', col='#7a5aa6')                               # accessory inside SCM
        nerve(f, [L(acc0[0] + 0.008, 1.512), L(*acc0), L(-0.045, 1.478), L(-0.062, 1.452), L(-0.070, 1.436)], 4, col='#7a5aa6')
        f.circle(P[0], P[1], 9, '#fff', shade(NERVE), 3)
        f.end()
        column(f, 320, 230, 100, [
            ('Lesser occipital nerve (C2)', '枕小神经（C2）', L(-0.050, 1.578)),
            ('Accessory nerve (CN XI)', '副神经（CN XI）', L(-0.045, 1.478)),
            ('Nerve point of the neck', '颈部神经点', P),
            ('Trapezius', '斜方肌', L(-0.075, 1.50)),
            ('Supraclavicular nerves (C3–C4)', '锁骨上神经（C3–C4）', L(-0.030, 1.412)),
            ('Clavicle', '锁骨', L(-0.020, 1.408)),
        ], 'end', 14)
        column(f, 1225, 230, 100, [
            ('Great auricular nerve (C2–C3)', '耳大神经（C2–C3）', L(-0.012, 1.560)),
            ('Sternocleidomastoid (shown transparent)', '胸锁乳突肌（画成半透明）', L(0.012, 1.47)),
            ('Transverse cervical nerve (C2–C3)', '颈横神经（C2–C3）', L(0.045, 1.498)),
            ('Phrenic nerve (C3–C5) on the anterior scalene', '膈神经（C3–C5），在前斜角肌前面', L(-0.001, 1.455)),
            ('Anterior scalene', '前斜角肌', L(0.002, 1.43)),
        ], 'start', 14)
        y = card(f, 1500, 760, 360, 'Cervical plexus = anterior rami of C1–C4, deep to the sternocleidomastoid.', '颈丛 = C1–C4 前支，位于胸锁乳突肌深面。', DEEP, 13, title=('What it gives', '三类分支'))
        y = card(f, 1500, y, 360, 'Skin: four nerves that appear together at the nerve point.', '皮肤：四条皮神经，都在神经点浅出。', NERVE, 13, num=1, title=('Cutaneous', '皮支'))
        y = card(f, 1500, y, 360, 'Muscles: ansa cervicalis (C1–C3) to the infrahyoid muscles, and direct branches.', '肌肉：颈袢（C1–C3）到舌骨下肌，以及直接肌支。', NERVE, 13, num=2, title=('Muscular', '肌支'))
        y = card(f, 1500, y, 360, 'Diaphragm: phrenic nerve, C3–C5.', '膈：膈神经，C3–C5。', NERVE, 13, num=3, title=('Phrenic', '膈神经'))
        f.save('颈丛膈神经与副神经')

    @fig('10')
    def occipital_nerves():
        f = Fig('10', 1900, 1300, 'Suboccipital nerve and greater occipital nerve (posterior view)', '枕下神经与枕大神经（后面观）')
        clip_begin(f, 420, 110, 1060, 1090)
        st = Stage(f, 'post', 0.0, -1.560, 950, 640, 6400); L = st.L
        for n in ('Parietal bone.r', 'Parietal bone.l', 'Temporal bone.r', 'Temporal bone.l', 'Occipital bone', 'Vertebra C5', 'Vertebra C4', 'Vertebra C3', 'Axis (C2)', 'Atlas (C1)'): st.shape(n, BONE_E, BONE, 1.4, outer=True)
        # skin territories on the left of the figure
        for (x, y, rx, ry, col) in [(0.030, 1.618, 0.028, 0.048, NERVE), (0.066, 1.590, 0.011, 0.030, TEAL)]:
            p = L(x, y); f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{rx * st.k:.0f}" ry="{ry * st.k:.0f}" fill="{col}" fill-opacity=".22" stroke="{col}" stroke-width="1.6" stroke-dasharray="6 4"/>')
        st.muscle('sternocleidomastoid', op=0.4, side='r')
        st.muscle('obliquus-capitis-inferior', op=0.85, side='r'); st.muscle('rectus-capitis-posterior-major', op=0.5, side='r'); st.muscle('obliquus-capitis-superior', op=0.5, side='r')
        nerve(f, [L(-0.024, 1.5445), L(-0.027, 1.548), L(-0.031, 1.5515)], 3.2)                                 # suboccipital nerve
        nerve(f, [L(-0.022, 1.5165), L(-0.017, 1.519), L(-0.0135, 1.525), L(-0.013, 1.534), L(-0.015, 1.547), L(-0.018, 1.557)], 4.5)
        st.muscle('semispinalis-capitis', op=0.42, side='r')
        pierce = L(-0.018, 1.557)
        nerve(f, [pierce, L(-0.022, 1.575), L(-0.027, 1.600), L(-0.030, 1.640), L(-0.028, 1.680)], 4.5)
        nerve(f, [L(-0.027, 1.600), L(-0.040, 1.630), L(-0.046, 1.665)], 3); nerve(f, [L(-0.024, 1.585), L(-0.012, 1.615), L(-0.008, 1.655)], 3)
        cord(f, [L(-0.052, 1.556), L(-0.040, 1.566), L(-0.032, 1.585), L(-0.034, 1.615), L(-0.038, 1.650)], ARTERY, 3)
        nerve(f, [L(-0.058, 1.520), L(-0.062, 1.550), L(-0.066, 1.580), L(-0.068, 1.612)], 3.4, col=TEAL)        # lesser occipital (anterior ramus)
        f.circle(pierce[0], pierce[1], 8, '#fff', shade(NERVE), 3)
        eop = L(0, 1.587)
        f.raw(f'<path d="M{eop[0]:.1f},{eop[1]:.1f} L{eop[0]:.1f},{pierce[1]:.1f} L{pierce[0]:.1f},{pierce[1]:.1f}" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5 4"/>')
        f.circle(eop[0], eop[1], 5, RED, '#fff', 1.5)
        f.end()
        f.text(eop[0] - 8, (eop[1] + pierce[1]) / 2 + 4, '≈ 3 cm', 13, RED, 'end', '700')
        f.text((eop[0] + pierce[0]) / 2, pierce[1] + 18, '1.5–2 cm', 13, RED, 'middle', '700')
        column(f, 410, 230, 104, [
            ('Skin supplied by the greater occipital nerve', '枕大神经分布的皮肤', L(0.030, 1.63)),
            ('Skin supplied by the lesser occipital nerve', '枕小神经分布的皮肤', L(0.066, 1.595)),
            ('External occipital protuberance', '枕外隆凸', eop),
            ('Posterior arch of the atlas (C1)', '寰椎后弓（C1）', L(0.020, 1.541)),
            ('Spinous process of the axis (C2)', '枢椎棘突（C2）', L(0.002, 1.513)),
        ], 'end', 14)
        column(f, 1490, 230, 104, [
            ('Greater occipital nerve on the scalp', '头皮上的枕大神经', L(-0.030, 1.64)),
            ('Occipital artery', '枕动脉', L(-0.034, 1.615)),
            ('Lesser occipital nerve (anterior ramus of C2)', '枕小神经（C2 前支）', L(-0.066, 1.580)),
            ('Point where the nerve pierces semispinalis capitis', '枕大神经穿出头半棘肌处', pierce),
            ('Semispinalis capitis (shown transparent)', '头半棘肌（画成半透明）', L(-0.030, 1.535)),
            ('Suboccipital nerve (posterior ramus of C1)', '枕下神经（C1 后支）', L(-0.029, 1.550)),
            ('Greater occipital nerve (posterior ramus of C2)', '枕大神经（C2 后支）', L(-0.0135, 1.527)),
            ('Obliquus capitis inferior', '头下斜肌', L(-0.028, 1.530)),
        ], 'start', 14)
        f.save('枕下神经与枕大神经')

    @fig('11')
    def interscalene():
        f = Fig('11', 1900, 1330, 'Interscalene triangle and the vertebral artery', '斜角肌间隙与椎动脉')
        title(f, 520, 150, 'Right interscalene triangle, anterior view', '右侧斜角肌间隙，前面观')
        clip_begin(f, 40, 262, 960, 740)
        st = Stage(f, 'ant', -0.045, -1.447, 560, 640, 8000); L = st.L
        for n in ('Second rib.r', 'First rib.r', 'Vertebra T2', 'Vertebra T1', 'Vertebra C7', 'Vertebra C6', 'Vertebra C5', 'Vertebra C4', 'Vertebra C3', 'Manubrium of sternum'): st.shape(n, BONE_E, BONE, 1.4, outer=True)
        st.muscle('scalenus-medius', op=0.8, side='r')
        st.cord('Vertebral artery', ARTERY, 4, side='r', op=0.75)
        st.cord('Right subclavian artery', ARTERY, 9)
        for n in ('Roots of brachial plexus', 'Superior trunk of brachial plexus', 'Middle trunk of brachial plexus', 'Inferior trunk of brachial plexus'): st.cord(n, NERVE, 5, side='r')
        st.muscle('scalenus-anterior', op=0.86, side='r')
        st.cord('Right subclavian vein', VEIN, 10)
        lat = lambda y: border(st, 'Scalenus anterior muscle', y, 'back'); med = lambda y: border(st, 'Scalenus anterior muscle', y, 'front')
        ph = [L(lat(1.484) + 0.001, 1.484), L((lat(1.455) + med(1.455)) / 2, 1.455), L(med(1.426) - 0.001, 1.426), L(med(1.426) + 0.004, 1.405), L(-0.026, 1.392)]
        nerve(f, ph, 3.6, col=DEEP)
        st.shape('Clavicle.r', BONE_E, 'none', 1.5, dash='7 5', outer=True)
        f.end()
        label(f, 60, 212, 'Middle scalene (behind)', '中斜角肌（后界）', COLOR['scalenus-medius'], 'start', 14, to=L(-0.050, 1.472))
        label(f, 330, 212, 'Roots and trunks of the brachial plexus', '臂丛的根和干', DEEP, 'start', 14, to=L(-0.058, 1.449))
        label(f, 720, 212, 'Anterior scalene (in front)', '前斜角肌（前界）', COLOR['scalenus-anterior'], 'start', 14, to=L((lat(1.468) + med(1.468)) / 2, 1.468))
        label(f, 60, 1060, 'Subclavian artery (through the triangle)', '锁骨下动脉（穿过间隙）', ARTERY, 'start', 14, to=L(-0.062, 1.417))
        label(f, 400, 1060, 'Subclavian vein (in front of the anterior scalene)', '锁骨下静脉（在前斜角肌前方）', VEIN, 'start', 14, to=L(-0.045, 1.404))
        label(f, 800, 1060, 'Vertebral artery', '椎动脉', ARTERY, 'start', 14, to=L(-0.024, 1.440))
        label(f, 60, 1125, 'First rib (below)', '第 1 肋（下界）', INK, 'start', 14, to=L(-0.064, 1.400))
        label(f, 260, 1125, 'Clavicle (outline)', '锁骨（轮廓）', INK, 'start', 14, to=L(-0.085, 1.412))
        label(f, 480, 1125, 'Phrenic nerve on the anterior scalene', '前斜角肌前面的膈神经', DEEP, 'start', 14, to=ph[2])
        # ---- vertebral artery, lateral view
        title(f, 1450, 150, 'Vertebral artery, right lateral view', '椎动脉，右侧面观')
        clip_begin(f, 1100, 262, 520, 740)
        st = Stage(f, 'lat', -0.022, -1.497, 1360, 640, 4500); L = st.L
        st.bone('Occipital bone|right', 1.4, outer=True); st.bone('Temporal bone', 1.4, 0.6, outer=True)
        spine_lat(st, skull=False, throat=False, chest=False, low=['Vertebra T1', 'Vertebra C7', 'Vertebra C6', 'Vertebra C5', 'Vertebra C4', 'Vertebra C3', 'Axis (C2)', 'Atlas (C1)'])
        st.bone('First rib', 1.4, outer=True)
        st.cord('Vertebral artery', ARTERY, 7, side='r')
        f.end()
        column(f, 1640, 330, 150, [
            ('V4: inside the skull', 'V4：颅内段', L(-0.006, 1.572)),
            ('V3: loop around the atlas', 'V3：绕寰椎的弯曲', L(-0.026, 1.548)),
            ('V2: foramina of C6 to C2', 'V2：C6 到 C2 横突孔', L(-0.013, 1.492)),
            ('V1: below the C6 foramen', 'V1：C6 横突孔以下', L(-0.004, 1.440)),
        ], 'start', 14)
        note(f, 60, 1215, ['One muscle separates the two groups: the vein and the phrenic nerve pass in front of the anterior scalene, the artery and the plexus pass behind it.'],
             ['一块肌把两组结构隔开：静脉和膈神经在前斜角肌前方，动脉和臂丛在它后方。'], size=14)
        f.save('斜角肌间隙与椎动脉')
