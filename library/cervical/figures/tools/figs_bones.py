"""Figures 01-03: cervical vertebrae, landmarks, craniovertebral joints and ligaments."""
from cervfig import *  # noqa: F401,F403


def register(fig):

    @fig('01')
    def lateral():
        f = Fig('01', 1900, 1330, 'Cervical spine, right lateral view', '颈椎右侧面观')
        clip_begin(f, 480, 110, 960, 1150)
        st = Stage(f, 'lat', -0.012, -1.505, 950, 690, 4900); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
        spine_lat(st)
        f.end()
        for i, n in enumerate(['Vertebra C3', 'Vertebra C4', 'Vertebra C5', 'Vertebra C6', 'Vertebra C7']):
            r = st.rings(n + '|mid') if i in (0, 4) else None
            y = {0: 1.510, 1: 1.494, 2: 1.479, 3: 1.465, 4: 1.449}[i]; z = {0: -0.009, 1: -0.009, 2: -0.010, 3: -0.012, 4: -0.016}[i]
            p = L(z, y); f.text(p[0], p[1] + 4, f'C{i + 3}', 12, '#5a5245', 'middle', '700')
        p = L(-0.008, 1.527); f.text(p[0], p[1] + 4, 'C2', 12, '#5a5245', 'middle', '700')
        p = L(-0.047, 1.434); f.text(p[0], p[1] + 4, 'T1', 12, '#5a5245', 'middle', '700')
        eop = tip(st, 'Nuchal ligament', 'top')
        mast = tip(st, 'Temporal bone', 'bottom', cond=lambda x, y: x < -0.012)
        column(f, 470, 250, 92, [
            ('External occipital protuberance', '枕外隆凸', eop),
            ('Posterior arch of the atlas (C1)', '寰椎后弓（C1）', L(-0.040, 1.543)),
            ('Spinous process of the axis (C2)', '枢椎棘突（C2）', tip(st, 'Axis (C2)', 'left')),
            ('Articular processes (facet joints)', '关节突（关节突关节）', L(-0.027, 1.489)),
            ('Short spinous processes of C3–C6', 'C3–C6 的短棘突', tip(st, 'Vertebra C5', 'left')),
            ('Spinous process of C7 (vertebra prominens)', '第 7 颈椎棘突（隆椎）', tip(st, 'Vertebra C7', 'left')),
            ('First thoracic vertebra', '第 1 胸椎', tip(st, 'Vertebra T1', 'left')),
        ], 'end', 15)
        column(f, 1450, 250, 92, [
            ('Mastoid process', '乳突', mast),
            ('Anterior arch of the atlas (C1)', '寰椎前弓（C1）', L(0.000, 1.543)),
            ('Body of the axis (C2)', '枢椎椎体（C2）', L(-0.004, 1.521)),
            ('Hyoid bone, level of C3', '舌骨，平 C3', L(0.030, 1.502)),
            ('Intervertebral disc', '椎间盘', mid(st, 'Intervertebral disc C4-C5')),
            ('Intervertebral foramen (spinal nerve)', '椎间孔（脊神经）', L(-0.019, 1.4795)),
            ('Thyroid cartilage, level of C4–C5', '甲状软骨，平 C4–C5', L(0.024, 1.482)),
            ('Cricoid cartilage, level of C6', '环状软骨，平 C6', L(0.014, 1.466)),
            ('First rib', '第 1 肋', L(0.020, 1.402)),
            ('Clavicle', '锁骨', L(0.040, 1.412)),
        ], 'start', 15)
        # brackets for the two regions
        a, b, c = L(-0.125, 1.565)[1], L(-0.125, 1.512)[1], L(-0.125, 1.440)[1]
        for y0, y1, en, zh, col in [(a, b - 6, 'Upper cervical spine: occiput, C1, C2', '上颈段：枕骨、C1、C2', TEAL), (b + 6, c, 'Lower cervical spine: C3 to C7', '下颈段：C3 到 C7', PURP)]:
            f.path(f'M92,{y0:.0f} L78,{y0:.0f} L78,{y1:.0f} L92,{y1:.0f}', col, 2.2, rough=False)
        TEXTS.setdefault('01', []).extend([('Upper cervical spine: occiput, C1, C2', '上颈段：枕骨、C1、C2'), ('Lower cervical spine: C3 to C7', '下颈段：C3 到 C7')])
        f.bi(100, 1120, 'Upper cervical spine: occiput, C1, C2', '上颈段：枕骨、C1、C2', 15, TEAL, 'start', '700')
        f.bi(100, 1180, 'Lower cervical spine: C3 to C7', '下颈段：C3 到 C7', 15, PURP, 'start', '700')
        f.raw(f'<rect x="72" y="1104" width="18" height="18" rx="3" fill="{TEAL}"/><rect x="72" y="1164" width="18" height="18" rx="3" fill="{PURP}"/>')
        f.save('颈椎侧面观骨与骨性标志')

    @fig('02')
    def three_vertebrae():
        f = Fig('02', 1900, 1250, 'Typical cervical vertebra, atlas and axis (seen from above, anterior at the top)', '典型颈椎、寰椎和枢椎（上面观，前方在上）')
        K = 8000
        TOP, BOT = (232, 302), (915, 985, 1055)
        # --- typical (C5)
        title(f, 300, 150, 'Typical vertebra (C5)', '典型颈椎（C5）')
        st = Stage(f, 'sup', 0, 0.028, 300, 600, K); L = st.L
        st.bone('Vertebra C5', 1.6)
        for sx in (-1, 1):
            p = L(sx * 0.0125, -0.0085); f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="11" ry="36" fill="#d9c9a4" stroke="{BONE_E}" stroke-width="1" opacity=".8"/>')
            p = L(sx * 0.0215, -0.0262); f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="27" ry="18" fill="#bcd6e6" stroke="#3f6f8f" stroke-width="1.2" opacity=".85"/>')
        label(f, 40, TOP[0], 'Body', '椎体', INK, 'start', 14, to=L(0, -0.009))
        label(f, 40, TOP[1], 'Uncinate process', '钩突', INK, 'start', 14, to=L(0.0125, -0.006))
        label(f, 40, BOT[0], 'Transverse foramen', '横突孔', INK, 'start', 14, to=L(0.0195, -0.0125))
        label(f, 40, BOT[1], 'Superior articular facet', '上关节面', '#2f5f7f', 'start', 14, to=L(0.0215, -0.0262))
        label(f, 40, BOT[2], 'Bifid spinous process', '分叉的棘突', INK, 'start', 14, to=L(0.002, -0.054))
        label(f, 330, TOP[0], 'Anterior tubercle', '前结节', INK, 'start', 14, to=L(-0.0265, -0.0075))
        label(f, 330, TOP[1], 'Groove for the spinal nerve', '脊神经沟', NERVE, 'start', 14, to=L(-0.0285, -0.012))
        label(f, 330, BOT[0], 'Posterior tubercle', '后结节', INK, 'start', 14, to=L(-0.030, -0.0165))
        label(f, 330, BOT[1], 'Vertebral foramen (spinal cord)', '椎孔（脊髓）', INK, 'start', 14, to=L(0, -0.024))
        label(f, 330, BOT[2], 'Lamina', '椎弓板', INK, 'start', 14, to=L(-0.012, -0.037))
        # --- atlas
        title(f, 950, 150, 'Atlas (C1)', '寰椎（C1）')
        st = Stage(f, 'sup', 0, 0.022, 950, 600, K); L = st.L
        st.bone('Atlas (C1)', 1.6)
        for sx in (-1, 1):
            p = L(sx * 0.0185, -0.012); f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="34" ry="74" transform="rotate({sx * 24:.0f} {p[0]:.1f} {p[1]:.1f})" fill="#bcd6e6" stroke="#3f6f8f" stroke-width="1.2" opacity=".85"/>')
        d = L(0, -0.0095); f.raw(f'<circle cx="{d[0]:.1f}" cy="{d[1]:.1f}" r="37" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.4" stroke-dasharray="5 4"/>')
        a, b = L(0.0125, -0.0165), L(-0.0125, -0.0165)
        f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{d[0]:.1f},{a[1] + 20:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="#7a5aa6" stroke-width="7" stroke-linecap="round"/>')
        for sx in (-1, 1):
            p = L(sx * 0.024, -0.026); f.raw(f'<path d="M{p[0] - 22:.1f},{p[1] + 9:.1f} Q{p[0]:.1f},{p[1] - 11:.1f} {p[0] + 22:.1f},{p[1] + 9:.1f}" fill="none" stroke="{ARTERY}" stroke-width="5" stroke-linecap="round" opacity=".7" transform="rotate({-sx * 35:.0f} {p[0]:.1f} {p[1]:.1f})"/>')
        label(f, 640, TOP[0], 'Anterior arch and anterior tubercle', '前弓和前结节', INK, 'start', 14, to=L(0.0, 0.0005))
        label(f, 640, TOP[1], 'Lateral mass, superior facet', '侧块，上关节面', '#2f5f7f', 'start', 14, to=L(0.019, -0.008))
        label(f, 990, TOP[1], 'Dens of the axis (dashed)', '枢椎齿突（虚线）', INK, 'start', 14, to=(d[0] + 16, d[1] - 16))
        label(f, 640, BOT[0], 'Transverse ligament of the atlas', '寰椎横韧带', '#7a5aa6', 'start', 14, to=(d[0] - 34, a[1] + 8))
        label(f, 640, BOT[1], 'Transverse process and foramen', '横突和横突孔', INK, 'start', 14, to=L(0.031, -0.013))
        label(f, 990, BOT[0], 'Groove for the vertebral artery', '椎动脉沟', ARTERY, 'start', 14, to=L(-0.024, -0.026))
        label(f, 990, BOT[1], 'Posterior arch and posterior tubercle', '后弓和后结节', INK, 'start', 14, to=L(0, -0.044))
        # --- axis
        title(f, 1600, 150, 'Axis (C2)', '枢椎（C2）')
        st = Stage(f, 'sup', 0, 0.027, 1600, 600, K); L = st.L
        st.bone('Axis (C2)', 1.6)
        d = L(0, -0.0085); f.raw(f'<circle cx="{d[0]:.1f}" cy="{d[1]:.1f}" r="39" fill="#f3e9cf" stroke="{BONE_E}" stroke-width="1.6"/>')
        for sx in (-1, 1):
            p = L(sx * 0.017, -0.013); f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="47" ry="52" fill="#bcd6e6" stroke="#3f6f8f" stroke-width="1.2" opacity=".85"/>')
        label(f, 1390, TOP[0], 'Dens', '齿突', INK, 'start', 14, to=d)
        label(f, 1390, TOP[1], 'Superior articular facet', '上关节面', '#2f5f7f', 'start', 14, to=L(0.017, -0.013))
        label(f, 1660, TOP[1], 'Transverse process', '横突', INK, 'start', 14, to=L(-0.026, -0.019))
        label(f, 1390, BOT[0], 'Vertebral foramen', '椎孔', INK, 'start', 14, to=L(0, -0.028))
        label(f, 1390, BOT[1], 'Large bifid spinous process', '粗大分叉的棘突', INK, 'start', 14, to=L(0.003, -0.049))
        label(f, 1660, BOT[0], 'Lamina', '椎弓板', INK, 'start', 14, to=L(-0.012, -0.036))
        note(f, 40, 1140, ['Blue: joint surfaces. Purple: transverse ligament. The atlas has no body; the dens of the axis fills that place.'],
             ['蓝色：关节面。紫色：寰椎横韧带。寰椎没有椎体，枢椎的齿突占据这个位置。'], size=14)
        f.save('典型颈椎寰椎与枢椎')

    @fig('03')
    def ligaments():
        f = Fig('03', 1900, 1400, 'Craniovertebral joints and ligaments (schematic)', '颅椎关节与韧带（示意）')
        LIG = {'all': '#8a6d3b', 'pll': '#2b6c7c', 'tr': '#7a5aa6', 'alar': '#b94334', 'ap': '#c69014', 'mem': '#4f8a4a', 'flav': '#c9a227', 'nuch': '#6b706a'}
        title(f, 560, 140, 'Midline section, anterior to the right', '正中切面，前方在右')
        bone = lambda d: f.path(d, BONE_E, 1.8, BONE)
        # brainstem and cord
        f.path('M492,180 C512,300 520,400 520,480 L520,1040 L610,1040 L610,480 C612,400 628,300 668,190 Z', '#b9a9c9', 1.2, '#efe8f5', rough=False)
        # occipital bone: clivus (front) and squama (back)
        bone('M1010,190 L1070,230 L800,492 L752,470 Z')
        bone('M150,300 C180,400 300,480 432,508 L446,474 C330,440 250,380 222,286 Z')
        # atlas arches
        f.raw(f'<ellipse cx="812" cy="565" rx="27" ry="42" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.8"/>')
        bone('M330,592 C350,560 440,556 462,584 C470,606 440,622 400,620 C360,622 322,612 330,592 Z')
        # axis: dens + body, lamina + spinous
        bone('M708,548 C706,500 772,498 774,548 L778,650 L806,656 L806,836 L690,836 L690,656 L706,650 Z')
        bone('M250,770 C300,730 420,716 470,726 L474,772 C420,780 330,800 262,806 Z')
        # C3
        f.raw(f'<rect x="690" y="866" width="116" height="130" rx="8" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.8"/>')
        f.raw('<rect x="692" y="838" width="112" height="26" rx="8" fill="#bcd6e6" stroke="#3f6f8f" stroke-width="1.2"/>')
        bone('M262,950 C320,912 420,896 470,902 L474,946 C420,954 330,972 272,982 Z')
        line = lambda d, c, w=6, dash=None: f.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
        line('M812,1010 L812,660 C812,640 826,620 836,600', LIG['all'])                    # anterior longitudinal ligament
        line('M826,524 C824,500 814,490 800,496', LIG['mem'])                               # anterior atlanto-occipital membrane
        line('M741,512 L768,480', LIG['ap'], 5)                                             # apical ligament
        f.raw(f'<ellipse cx="694" cy="575" rx="10" ry="30" fill="{LIG["tr"]}" stroke="#4d3870" stroke-width="1.2"/>')  # transverse ligament
        line('M694,546 C700,510 730,486 752,474', LIG['tr'], 4, '7 5'); line('M694,604 L690,668', LIG['tr'], 4, '7 5')
        line('M676,1010 L676,660 C672,560 720,470 1000,216', LIG['pll'])                    # PLL → tectorial membrane
        line('M446,490 C440,520 420,548 404,562', LIG['mem'])                               # posterior atlanto-occipital membrane
        line('M430,622 L452,724', LIG['flav']); line('M462,774 L462,902', LIG['flav'])
        line('M186,330 C230,520 250,700 256,788 L266,966', LIG['nuch'], 5)
        column(f, 1090, 236, 68, [
            ('Tectorial membrane (to the clivus)', '覆膜（到枕骨斜坡）', (900, 306)),
            ('Apical ligament of the dens', '齿突尖韧带', (756, 494)),
            ('Anterior atlanto-occipital membrane', '寰枕前膜', (822, 508)),
            ('Anterior arch of the atlas', '寰椎前弓', (826, 560)),
            ('Dens (median atlanto-axial joint in front)', '齿突（前方是寰枢正中关节）', (750, 590)),
            ('Transverse ligament of the atlas (cut), with its upper and lower bands', '寰椎横韧带（断面）及其上、下纵束', (696, 584)),
            ('Anterior longitudinal ligament', '前纵韧带', (812, 740)),
            ('Body of the axis', '枢椎椎体', (760, 790)),
            ('Disc between C2 and C3 (the first disc)', 'C2 与 C3 之间的椎间盘（第一个椎间盘）', (790, 851)),
        ], 'start', 14)
        for (x, y, en, zh, to, col) in [
            (40, 250, 'Occipital bone', '枕骨', (240, 380), INK),
            (40, 470, 'Posterior atlanto-occipital membrane', '寰枕后膜', (430, 530), LIG['mem']),
            (40, 560, 'Posterior arch of the atlas', '寰椎后弓', (360, 596), INK),
            (40, 650, 'Ligamentum flavum', '黄韧带', (440, 672), '#8a6f12'),
            (40, 740, 'Nuchal ligament', '项韧带', (252, 730), LIG['nuch']),
            (40, 860, 'Spinous process of the axis', '枢椎棘突', (300, 790), INK),
        ]: label(f, x, y, en, zh, col, 'start', 14, to=to)
        label(f, 40, 1100, 'Spinal cord', '脊髓', '#6a5a80', 'start', 14, to=(560, 1000))
        label(f, 300, 1100, 'Posterior longitudinal ligament', '后纵韧带', LIG['pll'], 'start', 14, to=(676, 980))
        # ---------------- posterior view (drawn at 0.8)
        title(f, 1420, 880, 'From behind, posterior arches and cord removed', '后面观，已去掉后弓和脊髓')
        cx, k, ox, oy = 1560, 0.8, 1420, 940
        TR = lambda x, y: (ox + (x - cx) * k, oy + (y - 650) * k)
        f.g(f'translate({ox - cx * k:.1f},{oy - 650 * k:.1f}) scale({k})')
        bone(f'M{cx - 300},700 C{cx - 300},660 {cx - 150},650 {cx - 110},668 C{cx - 60},650 {cx + 60},650 {cx + 110},668 C{cx + 150},650 {cx + 300},660 {cx + 300},700 L{cx + 290},730 C{cx + 240},730 {cx + 230},790 {cx + 170},790 C{cx + 120},790 {cx + 110},740 {cx + 90},728 C{cx + 40},700 {cx - 40},700 {cx - 90},728 C{cx - 110},740 {cx - 120},790 {cx - 170},790 C{cx - 230},790 {cx - 240},730 {cx - 290},730 Z')
        for sx in (-1, 1):
            bone(f'M{cx + sx * 96},806 L{cx + sx * 236},800 C{cx + sx * 262},800 {cx + sx * 330},830 {cx + sx * 330},850 C{cx + sx * 330},870 {cx + sx * 262},890 {cx + sx * 240},898 L{cx + sx * 110},912 Z')
        bone(f'M{cx - 38},800 C{cx - 40},730 {cx + 40},730 {cx + 38},800 L{cx + 42},920 L{cx + 250},940 L{cx + 230},1010 L{cx + 130},1040 L{cx + 130},1100 L{cx - 130},1100 L{cx - 130},1040 L{cx - 230},1010 L{cx - 250},940 L{cx - 42},920 Z')
        for sx in (-1, 1):
            line(f'M{cx + sx * 26},770 L{cx + sx * 112},742', LIG['alar'], 8)
        line(f'M{cx},742 L{cx},702', LIG['ap'], 5)
        f.raw(f'<path d="M{cx - 100},850 L{cx + 100},850" stroke="{LIG["tr"]}" stroke-width="22" stroke-linecap="round" opacity=".85"/>')
        f.raw(f'<path d="M{cx},850 L{cx},705 M{cx},850 L{cx},960" stroke="{LIG["tr"]}" stroke-width="12" stroke-linecap="round" opacity=".5"/>')
        f.end()
        label(f, 900, 960, 'Occipital condyle', '枕髁', INK, 'start', 14, to=TR(cx - 170, 770))
        label(f, 900, 1040, 'Alar ligament', '翼状韧带', LIG['alar'], 'start', 14, to=TR(cx - 70, 756))
        label(f, 900, 1120, 'Lateral mass of the atlas', '寰椎侧块', INK, 'start', 14, to=TR(cx - 250, 850))
        label(f, 900, 1200, 'Lateral atlanto-axial joint', '寰枢外侧关节', '#2f5f7f', 'start', 14, to=TR(cx - 170, 922))
        label(f, 900, 1280, 'Body of the axis', '枢椎椎体', INK, 'start', 14, to=TR(cx - 60, 1060))
        label(f, 1700, 960, 'Atlanto-occipital joint', '寰枕关节', '#2f5f7f', 'start', 13, to=TR(cx + 170, 797))
        label(f, 1700, 1040, 'Apical ligament', '齿突尖韧带', '#8a6f12', 'start', 13, to=TR(cx, 720))
        label(f, 1700, 1120, 'Transverse ligament', '寰椎横韧带', LIG['tr'], 'start', 13, to=TR(cx + 80, 850))
        label(f, 1700, 1200, 'Dens (in front of the ligament)', '齿突（在韧带前方）', INK, 'start', 13, to=TR(cx + 20, 790))
        f.save('颅椎关节与韧带')
