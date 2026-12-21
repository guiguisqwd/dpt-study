"""Figures 01-06: skull openings, meningeal layers, dural partitions and sinuses, ventricles, neck arteries, circle of Willis."""
from brainshapes import *  # noqa: F401,F403


def register(fig):

    @fig('01')
    def skull_openings():
        f = Fig('01', 1900, 1260, 'Skull, right lateral view: the pterion and the openings that carry vessels', '颅骨右侧面观：翼点与通行血管的孔道')
        clip_begin(f, 0, 110, 1900, 960)
        st = Stage(f, 'lat', -0.004, -1.612, 900, 600, 4400); L = st.L
        head_lat(st, op=None, skin=False)
        f.end()
        fs = L(0.0052, 1.5869); pt = L(0.036, 1.6185)
        # middle meningeal artery on the inner surface (dashed: deep to the bone)
        tube(f, [fs, L(0.014, 1.600), L(0.026, 1.611), pt, L(0.034, 1.640), L(0.022, 1.668)], ARTERY, 3.5, dash='9 6')
        tube(f, [L(0.012, 1.598), L(-0.006, 1.612), L(-0.030, 1.626), L(-0.052, 1.640)], ARTERY, 3.5, dash='9 6')
        f.raw(f'<circle cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="24" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>')
        holes = {'fs': fs, 'cc': L(-0.002, 1.5775), 'jf': L(-0.019, 1.570), 'fm': L(-0.029, 1.5475), 'iop': L(-0.090, 1.600), 'sella': L(0.013, 1.6105)}
        for k in ('fs', 'cc', 'jf', 'fm'):
            p = holes[k]; f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="8" ry="6" fill="#5b5448" opacity=".85"/>')
        column(f, 40, 150, 70, [
            ('Parietal bone', '顶骨', L(-0.040, 1.672)), ('Middle meningeal artery: posterior branch', '脑膜中动脉后支', L(-0.030, 1.626)),
            ('Temporal bone', '颞骨', L(-0.020, 1.602)), ('Occipital bone', '枕骨', L(-0.085, 1.612)),
            ('Internal occipital protuberance (inside)', '枕内隆凸（颅内面）', holes['iop'])], 'start')
        column(f, 40, 760, 70, [
            ('Jugular foramen', '颈静脉孔', holes['jf']), ('Foramen magnum', '枕骨大孔', holes['fm']),
            ('Atlas (C1)', '寰椎（C1）', L(-0.040, 1.5405)), ('Axis (C2)', '枢椎（C2）', L(-0.046, 1.522))], 'start')
        column(f, 1450, 170, 78, [
            ('Frontal bone', '额骨', L(0.066, 1.668)), ('Middle meningeal artery: anterior branch', '脑膜中动脉前支', L(0.034, 1.640)),
            ('Pterion', '翼点', (pt[0] + 24, pt[1])), ('Sphenoid bone (greater wing)', '蝶骨（大翼）', L(0.044, 1.604)),
            ('Sella turcica (midline, inside)', '蝶鞍（中线，颅内）', holes['sella']), ('Foramen spinosum', '棘孔', fs), ('Carotid canal', '颈动脉管', holes['cc'])], 'start')
        for p in (holes['iop'], holes['sella']): f.raw(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="6" fill="none" stroke="{INK}" stroke-width="2"/>')
        note(f, 40, 1130, ['Bones are projected from the 3D model. The openings lie on the base of the skull and are shown where they project onto this side view;',
                           'the artery (dashed) runs on the inner surface of the bone and is drawn by hand.'],
             ['骨骼由 3D 模型投影得到。孔道位于颅底，这里标的是它们在侧面观上的投影位置；', '动脉（虚线）走在颅骨内面，为手工绘制。'])
        f.save('颅骨侧面观翼点与血管孔道')

    @fig('02')
    def layers():
        f = Fig('02', 1760, 1180, 'From scalp to cortex: three meninges and three spaces (coronal section at the midline)', '从头皮到皮质：三层脑膜与三个间隙（中线处冠状切面）')
        x0, x1, cx = 420, 1340, 880
        def band(y, h, fill, edge=BONE_E, w=1.4): f.raw(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" fill="{fill}" stroke="{edge}" stroke-width="{w}"/>')
        band(170, 56, '#f1dcc6', SKIN)                      # scalp
        band(226, 100, BONE)                                # skull
        for k in range(22): f.raw(f'<ellipse cx="{x0 + 24 + k * 41}" cy="276" rx="13" ry="9" fill="#e8dcc0" stroke="#b9ab8c" stroke-width="1"/>')
        band(326, 16, '#b9a6d6', DURA)                      # periosteal dura
        band(342, 16, '#d5c8ea', DURA)                      # meningeal dura
        # superior sagittal sinus between the layers, falx below
        f.raw(f'<path d="M{cx - 70},334 L{cx + 70},334 L{cx},440 Z" fill="#9fb4de" stroke="{SINUS}" stroke-width="2"/>')
        f.raw(f'<rect x="{cx - 22}" y="420" width="44" height="380" fill="{CSF}" opacity=".75"/>')
        f.raw(f'<path d="M{cx - 12},360 L{cx - 12},760 Q{cx},790 {cx + 12},760 L{cx + 12},360" fill="#d5c8ea" stroke="{DURA}" stroke-width="1.6"/>')
        f.raw(f'<path d="M{cx - 70},334 L{cx},440 L{cx + 70},334" fill="#9fb4de" stroke="{SINUS}" stroke-width="2"/>')
        # arachnoid line and subarachnoid space
        def side(sg):
            a = cx + sg * 22
            e = x1 if sg > 0 else x0
            f.raw(f'<path d="M{e},372 L{a + sg * 30},372 Q{a},376 {a},420 L{a},770" fill="none" stroke="#3f8fa6" stroke-width="2.4"/>')
            # cortex with gyri
            g = [(e, 470)]
            n = 4
            for k in range(n):
                xa = e - sg * (k * 100 + 20); xb = e - sg * (k * 100 + 70); xc = e - sg * (k * 100 + 100)
                g += [(xa, 440), (xb, 440), (xc - sg * 0, 500)] if k < n - 1 else [(xa, 440), (a + sg * 60, 440), (a + sg * 34, 520), (a + sg * 34, 770)]
            d = 'M%d,%d ' % g[0] + curve(g)[len('M%.1f,%.1f' % g[0]):] + f' L{a + sg * 34},800 L{e},800 Z'
            f.raw(f'<path d="M{e},372 L{a + sg * 30},372 Q{a},376 {a},420 L{a},800 L{e},800 Z" fill="{CSF}" opacity=".75"/>')
            f.path(d, BRAIN_E, 1.6, BRAIN)
            f.raw(f'<path d="{curve(g)}" fill="none" stroke="#c4662f" stroke-width="2.2" stroke-dasharray="2 4"/>')   # pia
            for k in range(7):
                xx = e - sg * (40 + k * 52)
                f.raw(f'<path d="M{xx},374 L{xx + 6},{438 if k % 2 == 0 else 452}" stroke="#3f8fa6" stroke-width="1" opacity=".8"/>')
        side(-1); side(1)
        f.raw(f'<rect x="{x0}" y="372" width="{x1 - x0}" height="430" fill="none" stroke="{BONE_E}" stroke-width="1.2"/>')
        # vessels in the subarachnoid space
        f.circle(560, 410, 11, ARTERY, '#fff', 2); f.circle(1180, 412, 11, VEIN, '#fff', 2)
        # bridging vein to the sinus
        tube(f, [(1010, 430), (960, 404), (930, 372), (905, 350)], VEIN, 5)
        # arachnoid granulation
        f.raw(f'<path d="M{cx - 40},372 Q{cx - 52},340 {cx - 30},338 Q{cx - 12},340 {cx - 26},372" fill="{CSF}" stroke="#3f8fa6" stroke-width="2"/>')
        # middle meningeal artery between bone and dura (far left)
        f.circle(470, 326, 9, ARTERY, '#fff', 2)
        column(f, 40, 196, 62, [
            ('Scalp', '头皮', (x0, 198)), ('Skull', '颅骨', (x0, 276)), ('Middle meningeal artery', '脑膜中动脉', (461, 326)),
            ('Dura mater: periosteal layer', '硬脑膜：骨膜层', (x0, 334)), ('Dura mater: meningeal layer', '硬脑膜：脑膜层', (x0, 350)),
            ('Arachnoid mater', '蛛网膜', (x0 + 40, 372)), ('Artery in the subarachnoid space', '蛛网膜下隙内的动脉', (549, 410)),
            ('Pia mater (on the brain surface)', '软脑膜（贴在脑表面）', (x0 + 60, 441)), ('Cerebral cortex', '大脑皮质', (x0 + 60, 620))], 'start', 14)
        column(f, 1390, 196, 78, [
            ('Superior sagittal sinus', '上矢状窦', (cx + 30, 370)), ('Arachnoid granulation', '蛛网膜颗粒', (cx - 34, 350)),
            ('Vein crossing to the sinus', '跨到静脉窦的静脉', (960, 404)), ('Arachnoid trabeculae', '蛛网膜小梁', (x1 - 40, 410)),
            ('Subarachnoid space (cerebrospinal fluid)', '蛛网膜下隙（脑脊液）', (x1 - 70, 425)), ('Falx cerebri', '大脑镰', (cx + 12, 640))], 'start', 14)
        y = 850
        w = 420
        card(f, 40, y, w, 'Between the skull and the dura mater. A potential space: opened by arterial blood from the middle meningeal artery.', '颅骨与硬脑膜之间。潜在间隙：被脑膜中动脉的动脉血撑开。', RED, 14, title=('Epidural space', '硬膜外隙'))
        card(f, 40 + w + 20, y, w, 'Between the dura mater and the arachnoid mater. A potential space: opened by blood from a torn crossing vein.', '硬脑膜与蛛网膜之间。潜在间隙：被撕裂静脉的出血撑开。', VEIN, 14, title=('Subdural space', '硬膜下隙'))
        card(f, 40 + 2 * (w + 20), y, w, 'Between the arachnoid mater and the pia mater. A real space with cerebrospinal fluid and the surface vessels.', '蛛网膜与软脑膜之间。真实间隙，内有脑脊液和脑表面血管。', '#2b6c7c', 14, title=('Subarachnoid space', '蛛网膜下隙'))
        card(f, 40 + 3 * (w + 20), y, 360, 'Thicknesses are not to scale; the dura and arachnoid normally touch.', '各层厚度不按比例；硬脑膜与蛛网膜平时相贴。', INK, 14, title=('Schematic', '示意'))
        f.save('头皮到皮质三层脑膜与三个间隙')

    @fig('03')
    def partitions():
        f = Fig('03', 1900, 1240, 'Dural partitions and venous sinuses (midline cut, seen from the right side)', '硬脑膜隔与静脉窦（正中切面，从右侧看）')
        clip_begin(f, 0, 110, 1900, 950)
        st = Stage(f, 'lat', -0.004, -1.612, 900, 600, 4400); L = st.L
        head_lat(st, op=0.5, skin=False); cavity(st)
        brain_lat(st, op=0.28, sulci=False)
        # falx cerebri and tentorium cerebelli
        fx = pts(st, TOP) + pts(st, STRAIGHT)[::-1][1:] + pts(st, FALX_EDGE)[::-1]
        f.path('M' + ' L'.join('%.1f,%.1f' % p for p in fx) + 'Z', DURA, 1.6, '#cdbfe6', op=0.55)
        tn = pts(st, TENT)
        f.path(curve(tn), DURA, 5, rough=False)
        # sinuses
        tube(f, pts(st, TOP), SINUS, 9)
        tube(f, pts(st, FALX_EDGE), SINUS, 5)
        gv = pts(st, [(-0.020, 1.622), (-0.032, 1.626), (-0.042, 1.626)]); tube(f, gv, '#6f8fd0', 5)
        tube(f, pts(st, STRAIGHT), SINUS, 7)
        tube(f, pts(st, TRANSVERSE), SINUS, 8); tube(f, pts(st, SIGMOID), SINUS, 8)
        st.cord('Internal jugular vein', SINUS, 8)
        f.end()
        cs = L(*CAVERNOUS); f.raw(f'<ellipse cx="{cs[0]:.1f}" cy="{cs[1]:.1f}" rx="21" ry="12" fill="#9fb4de" stroke="{SINUS}" stroke-width="2"/>')
        tube(f, [cs, L(-0.006, 1.600), L(-0.024, 1.596), L(-0.040, 1.594)], SINUS, 3.5)       # superior petrosal
        tube(f, [cs, L(0.000, 1.590), L(-0.012, 1.578), L(-0.019, 1.570)], SINUS, 3.5)        # inferior petrosal
        iop = L(*IOP); f.circle(iop[0], iop[1], 13, SINUS, '#fff', 2.5)
        column(f, 40, 150, 76, [
            ('Superior sagittal sinus', '上矢状窦', L(-0.066, 1.685)), ('Falx cerebri', '大脑镰', L(-0.040, 1.668)),
            ('Straight sinus', '直窦', L(-0.066, 1.614)), ('Confluence of sinuses', '窦汇', iop),
            ('Tentorium cerebelli', '小脑幕', L(-0.052, 1.610)), ('Transverse sinus', '横窦', L(-0.070, 1.597)),
            ('Sigmoid sinus', '乙状窦', L(-0.031, 1.584)), ('Jugular foramen', '颈静脉孔', L(-0.019, 1.570)),
            ('Internal jugular vein', '颈内静脉', L(-0.0165, 1.540))], 'start')
        column(f, 1450, 170, 80, [
            ('Inferior sagittal sinus (edge of the falx)', '下矢状窦（大脑镰游离缘）', L(0.030, 1.652)),
            ('Great cerebral vein', '大脑大静脉', L(-0.030, 1.625)),
            ('Tentorial notch (midbrain passes here)', '小脑幕切迹（中脑由此通过）', L(-0.004, 1.602)),
            ('Cavernous sinus (beside the sella turcica)', '海绵窦（蝶鞍旁）', cs),
            ('Superior petrosal sinus', '岩上窦', L(-0.014, 1.598)),
            ('Inferior petrosal sinus', '岩下窦', L(-0.006, 1.584))], 'start')
        note(f, 40, 1110, ['The skull is projected from the 3D model; the dura, the sinuses and the faint brain are drawn by hand.',
                           'The transverse and sigmoid sinuses lie to the side of the midline and are shown projected onto it.'],
             ['颅骨由 3D 模型投影得到；硬脑膜、静脉窦和浅色的脑为手工绘制。', '横窦和乙状窦位于中线外侧，这里按投影位置画出。'])
        f.save('硬脑膜隔与静脉窦')

    @fig('04')
    def ventricles():
        f = Fig('04', 1900, 1240, 'Ventricles and the path of cerebrospinal fluid (right side view)', '脑室与脑脊液的流动路径（右侧面观）')
        clip_begin(f, 0, 110, 1900, 1010)
        st = Stage(f, 'lat', -0.004, -1.615, 700, 650, 4400); L = st.L
        head_lat(st, op=0.45, skin=False, face=False); f.end(); cavity(st, fill=CSF, op=0.9)
        brain_lat(st, op=1.0, sulci=False, fill='#f7e6de')
        tube(f, pts(st, TOP), SINUS, 9)
        # lateral ventricle (C shape), third and fourth ventricles
        lv = [(0.050, 1.640), (0.036, 1.654), (0.010, 1.660), (-0.020, 1.656), (-0.044, 1.644), (-0.064, 1.630), (-0.070, 1.622), (-0.056, 1.626), (-0.040, 1.632),
              (-0.032, 1.622), (-0.020, 1.608), (0.000, 1.600), (0.022, 1.598), (0.030, 1.604), (0.016, 1.608), (-0.004, 1.612), (-0.018, 1.624), (-0.022, 1.638),
              (-0.008, 1.646), (0.014, 1.646), (0.032, 1.640), (0.040, 1.630)]
        f.path(blob(pts(st, lv), 0.45), CSF_E, 1.8, '#8fcfe0')
        v3 = [(0.012, 1.628), (0.000, 1.634), (-0.010, 1.628), (-0.008, 1.618), (0.004, 1.612), (0.014, 1.618)]
        f.path(blob(pts(st, v3), 0.5), CSF_E, 1.8, '#6fbdd2')
        aq = pts(st, [(-0.006, 1.616), (-0.012, 1.606), (-0.016, 1.598)]); tube(f, aq, '#3f8fa6', 5)
        v4 = [(-0.016, 1.598), (-0.012, 1.586), (-0.013, 1.574), (-0.018, 1.566), (-0.026, 1.578), (-0.024, 1.590)]
        f.path(blob(pts(st, v4), 0.5), CSF_E, 1.8, '#6fbdd2')
        # choroid plexus
        for arr in ([(-0.030, 1.650), (-0.010, 1.653), (0.010, 1.652)], [(0.000, 1.630), (-0.006, 1.626)], [(-0.019, 1.574), (-0.021, 1.582)]):
            f.raw(f'<path d="{curve(pts(st, arr))}" fill="none" stroke="#c0392b" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 7"/>')
        # arachnoid granulations
        for a, b in ((0.020, 1.700), (-0.010, 1.703), (-0.040, 1.698)):
            p = L(a, b); f.raw(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="7" fill="{CSF}" stroke="{CSF_E}" stroke-width="2"/>')
        # flow arrows and numbers
        A = '#1f6f86'
        arrow(f, pts(st, [(0.030, 1.648), (0.022, 1.640), (0.014, 1.632)]), A, 3)
        arrow(f, pts(st, [(0.000, 1.622), (-0.006, 1.616)]), A, 3)
        arrow(f, pts(st, [(-0.022, 1.570), (-0.034, 1.556), (-0.052, 1.552)]), A, 3)
        arrow(f, pts(st, [(-0.088, 1.580), (-0.095, 1.620), (-0.088, 1.656), (-0.066, 1.686)]), A, 3)
        arrow(f, pts(st, [(0.020, 1.584), (0.060, 1.600), (0.090, 1.630), (0.086, 1.662), (0.066, 1.688)]), A, 3)
        arrow(f, pts(st, [(-0.012, 1.552), (-0.012, 1.530)]), A, 3)
        n = {1: L(0.044, 1.662), 2: L(0.024, 1.624), 3: L(0.000, 1.610), 4: L(-0.034, 1.584), 5: L(-0.100, 1.640), 6: L(-0.012, 1.718)}
        for k, p in n.items(): num(f, p, k, '#1f6f86')
        column(f, 40, 150, 74, [('Lateral ventricle: body', '侧脑室：体部', L(-0.020, 1.656)), ('Lateral ventricle: posterior horn', '侧脑室：后角', L(-0.066, 1.626))], 'start', 14)
        column(f, 40, 900, 74, [('Fourth ventricle', '第四脑室', L(-0.020, 1.582)),
                                ('Median aperture', '正中孔', L(-0.020, 1.567))], 'start', 14)
        column(f, 1175, 150, 78, [('Arachnoid granulations', '蛛网膜颗粒', L(0.020, 1.700)), ('Lateral ventricle: inferior horn', '侧脑室：下角', L(0.022, 1.600)),
                                 ('Lateral ventricle: anterior horn', '侧脑室：前角', L(0.046, 1.640)), ('Choroid plexus (red dots)', '脉络丛（红点）', L(0.006, 1.652)),
                                 ('Interventricular foramen', '室间孔', L(0.014, 1.632)), ('Third ventricle', '第三脑室', L(0.008, 1.622)),
                                 ('Cerebral aqueduct', '中脑水管', L(-0.012, 1.606)), ('Subarachnoid space', '蛛网膜下隙', L(0.091, 1.640))], 'start', 14)
        x, y, w = 1490, 150, 380
        steps = [('Made by the choroid plexus, mostly in the lateral ventricles.', '由脉络丛产生，主要在侧脑室。', ('Lateral ventricles', '侧脑室')),
                 ('Through the interventricular foramen on each side into the third ventricle.', '经两侧室间孔进入第三脑室。', ('Third ventricle', '第三脑室')),
                 ('Down the cerebral aqueduct, the narrowest point.', '经中脑水管向下，这里最窄。', ('Cerebral aqueduct', '中脑水管')),
                 ('Out through the median aperture and two lateral apertures.', '经正中孔和两个外侧孔流出。', ('Fourth ventricle', '第四脑室')),
                 ('Around the brain and down around the spinal cord.', '流到脑的周围，并向下到脊髓周围。', ('Subarachnoid space', '蛛网膜下隙')),
                 ('Into venous blood of the superior sagittal sinus.', '进入上矢状窦的静脉血。', ('Arachnoid granulations', '蛛网膜颗粒'))]
        for k, (en, zh, t) in enumerate(steps, 1): y = card(f, x, y, w, en, zh, '#1f6f86', 14, title=t, num=k)
        note(f, 40, 1150, ['The lateral ventricle lies to the side of the midline; the third ventricle, aqueduct and fourth ventricle lie on it. All are drawn by hand inside the projected skull.'],
             ['侧脑室位于中线外侧；第三脑室、中脑水管和第四脑室在中线上。它们都是在投影出的颅骨内手工绘制的。'])
        f.save('脑室与脑脊液流动路径')

    @fig('05')
    def neck_arteries():
        f = Fig('05', 1900, 1300, 'Carotid and vertebral arteries in the neck (right side view)', '颈部的颈动脉与椎动脉（右侧面观）')
        clip_begin(f, 300, 130, 880, 1050)
        st = Stage(f, 'lat', -0.006, -1.535, 730, 650, 5400); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
        spine_lat(st, op=0.9)
        st.muscle('sternocleidomastoid', op=0.28, col='#8a7a5a')
        for m, c in (('rectus-capitis-posterior-major', '#7a5aa6'), ('obliquus-capitis-superior', '#3f8f5f'), ('obliquus-capitis-inferior', '#b8862b')): st.muscle(m, op=0.6, col=c)
        st.cord('Right common carotid artery', ARTERY, 7); st.cord('External carotid artery', '#d38a80', 4)
        st.cord('Internal carotid artery', ARTERY, 6); st.cord('Vertebral artery', '#c2571f', 6)
        f.end()
        va = OUTLINES['curves']['Vertebral artery.r'][0]
        def vp(i): return st.P(va[i])
        bif = st.P(OUTLINES['curves']['Internal carotid artery.r'][0][0])
        f.raw(f'<ellipse cx="{bif[0]:.1f}" cy="{bif[1] - 16:.1f}" rx="13" ry="20" fill="none" stroke="{GOLD}" stroke-width="3"/>')
        segs = {1: vp(2), 2: vp(7), 3: L(-0.030, 1.552), 4: L(-0.004, 1.566)}
        for k, p in segs.items(): num(f, (p[0] - 30, p[1]), k, '#c2571f')
        column(f, 40, 170, 86, [
            ('Foramen magnum', '枕骨大孔', L(-0.029, 1.5475)), ('Obliquus capitis superior', '头上斜肌', L(-0.050, 1.556)),
            ('Rectus capitis posterior major', '头后大直肌', L(-0.060, 1.540)), ('Groove for the vertebral artery on the atlas (C1)', '寰椎（C1）椎动脉沟', L(-0.036, 1.5445)),
            ('Obliquus capitis inferior', '头下斜肌', L(-0.050, 1.528)), ('Axis (C2)', '枢椎（C2）', L(-0.060, 1.518)),
            ('Transverse foramen (vertebral artery inside)', '横突孔（内有椎动脉）', vp(7)), ('C6 vertebra', 'C6 椎骨', L(-0.050, 1.452))], 'start', 14)
        column(f, 1200, 170, 86, [
            ('Carotid canal', '颈动脉管', L(-0.002, 1.5775)), ('Internal carotid artery', '颈内动脉', L(0.002, 1.540)),
            ('External carotid artery', '颈外动脉', L(0.003, 1.520)), ('Carotid sinus at the division, about the C4 vertebra', '分叉处的颈动脉窦，约平 C4 椎骨', bif),
            ('Sternocleidomastoid (pale)', '胸锁乳突肌（浅色）', L(0.012, 1.470)), ('Common carotid artery', '颈总动脉', L(0.009, 1.450)),
            ('Vertebral artery', '椎动脉', vp(4))], 'start', 14)
        x, y, w = 1560, 170, 310
        for k, (t, en, zh) in enumerate([(('First part', '第一段'), 'From the subclavian artery to the transverse foramen, usually of C6.', '从锁骨下动脉到横突孔，通常是 C6。'),
                                         (('Second part', '第二段'), 'Up through the transverse foramina to the axis.', '在横突孔内上行到枢椎。'),
                                         (('Third part', '第三段'), 'Loops around the atlas in the suboccipital triangle; stretched by rotation.', '在枕下三角内绕过寰椎；旋转时被拉伸。'),
                                         (('Fourth part', '第四段'), 'Through the foramen magnum; joins its partner to form the basilar artery.', '经枕骨大孔入颅，与对侧合成基底动脉。')], 1):
            y = card(f, x, y, w, en, zh, '#c2571f', 13, title=t, num=k)
        note(f, 40, 1210, ['Bones, muscles and arteries are projected from the 3D model. The suboccipital triangle lies between the three coloured muscles.'],
             ['骨、肌肉和动脉由 3D 模型投影得到。三块着色的肌肉之间就是枕下三角。'])
        f.save('颈部的颈动脉与椎动脉')

    @fig('06')
    def willis():
        f = Fig('06', 1760, 1240, 'Circle of Willis and the arteries at the base of the brain (seen from below, schematic)', 'Willis 环与脑底的动脉（下面观，示意）')
        cx = 800
        R = ARTERY
        # ghosts: optic chiasm, pons, medulla
        f.raw(f'<path d="M{cx - 150},330 L{cx - 40},420 L{cx - 70},500 M{cx + 150},330 L{cx + 40},420 L{cx + 70},500 M{cx - 40},420 L{cx + 40},420" fill="none" stroke="#d9cfa8" stroke-width="26" stroke-linecap="round" opacity=".8"/>')
        f.raw(f'<ellipse cx="{cx}" cy="730" rx="150" ry="110" fill="#f3e6de" stroke="{BRAIN_E}" stroke-width="1.4"/>')
        f.raw(f'<path d="M{cx - 70},830 L{cx - 52},1060 L{cx + 52},1060 L{cx + 70},830 Z" fill="#f3e6de" stroke="{BRAIN_E}" stroke-width="1.4"/>')
        def T(p, w=9, col=R): tube(f, p, col, w)
        # vertebral → basilar
        T([(cx - 120, 1120), (cx - 80, 1000), (cx - 30, 900), (cx, 850)], 10); T([(cx + 120, 1120), (cx + 80, 1000), (cx + 30, 900), (cx, 850)], 10)
        T([(cx, 850), (cx, 620)], 12)
        for sg in (-1, 1):
            T([(cx + sg * 72, 980), (cx + sg * 160, 1010), (cx + sg * 250, 980)], 6)                     # PICA
            T([(cx, 800), (cx + sg * 110, 790), (cx + sg * 250, 830)], 6)                                # AICA
            T([(cx, 660), (cx + sg * 120, 680), (cx + sg * 270, 700)], 6)                                # SCA
            T([(cx, 620), (cx + sg * 90, 590), (cx + sg * 200, 610), (cx + sg * 330, 640)], 9)           # PCA
            T([(cx + sg * 110, 588), (cx + sg * 130, 520), (cx + sg * 135, 470)], 5)                     # PComm
            T([(cx + sg * 135, 450), (cx + sg * 250, 430), (cx + sg * 400, 440)], 11)                    # MCA
            T([(cx + sg * 135, 450), (cx + sg * 70, 380), (cx + sg * 40, 300), (cx + sg * 36, 180)], 9)  # ACA
            f.circle(cx + sg * 135, 455, 20, R, '#fff', 3)                                              # ICA cut end
            for k in range(4):                                                                           # lenticulostriate
                xx = cx + sg * (190 + k * 30); f.raw(f'<path d="M{xx},434 L{xx + sg * 6},386" stroke="{R}" stroke-width="2.5" stroke-linecap="round"/>')
            for k in range(3): f.raw(f'<path d="M{cx},{700 + k * 34} L{cx + sg * 60},{706 + k * 34}" stroke="{R}" stroke-width="2.5" stroke-linecap="round"/>')
        T([(cx - 46, 322), (cx + 46, 322)], 6)                                                           # AComm
        column(f, 40, 170, 84, [
            ('Anterior cerebral artery', '大脑前动脉', (cx - 38, 230)), ('Optic chiasm (pale)', '视交叉（浅色）', (cx - 110, 365)),
            ('Lenticulostriate arteries', '豆纹动脉', (cx - 232, 392)), ('Middle cerebral artery', '大脑中动脉', (cx - 330, 436)),
            ('Posterior communicating artery', '后交通动脉', (cx - 131, 520)), ('Posterior cerebral artery', '大脑后动脉', (cx - 270, 626)),
            ('Superior cerebellar artery', '小脑上动脉', (cx - 230, 695)), ('Anterior inferior cerebellar artery', '小脑下前动脉', (cx - 220, 818)),
            ('Posterior inferior cerebellar artery', '小脑下后动脉', (cx - 230, 990)), ('Vertebral artery', '椎动脉', (cx - 108, 1090))], 'start', 14)
        column(f, 1290, 170, 96, [
            ('Anterior communicating artery', '前交通动脉', (cx + 20, 322)), ('Internal carotid artery (cut)', '颈内动脉（断面）', (cx + 152, 455)),
            ('Pontine branches', '脑桥支', (cx + 58, 740)), ('Basilar artery', '基底动脉', (cx + 6, 760)), ('Pons (pale)', '脑桥（浅色）', (cx + 130, 760)),
            ('Medulla (pale)', '延髓（浅色）', (cx + 56, 960))], 'start', 14)
        card(f, 1290, 800, 430, 'The ring: anterior communicating artery, two anterior cerebral arteries, two internal carotid arteries, two posterior communicating arteries, two posterior cerebral arteries.',
             '动脉环：前交通动脉、左右大脑前动脉、左右颈内动脉、左右后交通动脉、左右大脑后动脉。', R, 14, title=('Circle of Willis', 'Willis 环'))
        f.save('Willis环与脑底动脉')
