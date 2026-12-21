"""Figures 07-12: nerves of the dura, arterial territories, deep arteries and border zones, bleeding by space, herniation routes, acupoints."""
import math
from brainshapes import *  # noqa: F401,F403

ACA, MCA, PCA = '#8fc08a', '#eda79d', '#93abe0'
ACA_E, MCA_E, PCA_E = '#3f7f3a', '#b8383a', '#3d5fa8'
BLOOD = '#c0392b'


def clip_path(f, d):
    """Open a group clipped to the path d (close it with f.end())."""
    cid = f.id('cp' + str(len(f.p)))
    f.raw(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">')


def poly(f, p, fill, op=1.0, stroke='none', w=0, dash=None):
    d = 'M' + ' L'.join('%.1f,%.1f' % q for q in p) + 'Z'
    f.raw(f'<path d="{d}" fill="{fill}" opacity="{op}" stroke="{stroke}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def ell(cx, cy, rx, ry, t, k=1.0):
    a = math.radians(t)
    return (cx + rx * k * math.cos(a), cy - ry * k * math.sin(a))


def register(fig):

    @fig('07')
    def dura_nerves():
        f = Fig('07', 1900, 1300, 'Nerves of the dura mater (midline cut, seen from the right side)', '硬脑膜的神经（正中切面，从右侧看）')
        clip_begin(f, 0, 110, 1900, 900)
        st = Stage(f, 'lat', -0.004, -1.612, 900, 600, 4400); L = st.L
        head_lat(st, op=0.45, skin=False); cavity(st)
        brain_lat(st, op=0.16, sulci=False)
        O, G2, PU, BL = '#e08a2e', '#4f9a5f', '#7a5aa6', '#3f78b8'
        front = TOP[:5] + [(0.000, 1.652), (0.030, 1.652), (0.060, 1.640), (0.078, 1.622)]
        back = TOP[4:] + [(-0.066, 1.614), (-0.042, 1.626), (-0.026, 1.642), (0.000, 1.652)]
        poly(f, pts(st, front), O, 0.22, O, 1.2); poly(f, pts(st, back), PU, 0.22, PU, 1.2)
        tube(f, pts(st, [(0.090, 1.614), (0.072, 1.605), (0.056, 1.603)]), O, 14, 0.6)                       # anterior fossa floor
        tube(f, pts(st, [(0.050, 1.592), (0.044, 1.585), (0.030, 1.581), (0.020, 1.590)]), G2, 14, 0.6)      # middle fossa floor
        tube(f, pts(st, TENT), PU, 12, 0.7)
        tube(f, pts(st, [(-0.091, 1.596), (-0.078, 1.567), (-0.054, 1.554), (-0.030, 1.550), (-0.014, 1.548)]), BL, 14, 0.6)  # posterior fossa floor
        st.cord('Vagus nerve (X)', NERVE, 3, op=0.55)
        cordn = pts(st, [(-0.011, 1.500), (-0.011, 1.530), (-0.012, 1.548)]); tube(f, cordn, '#d9c7a0', 16, 0.9)
        f.end()
        g = L(0.027, 1.5915)
        nerve(f, [g, L(0.040, 1.595), L(0.058, 1.595), L(0.084, 1.597)], 4)                                  # V1
        nerve(f, [g, L(0.040, 1.586), L(0.062, 1.580)], 4)                                                   # V2
        nerve(f, [g, L(0.025, 1.580), L(0.023, 1.562)], 4)                                                   # V3
        f.raw(f'<ellipse cx="{g[0]:.1f}" cy="{g[1]:.1f}" rx="17" ry="11" fill="{NERVE}" stroke="#fff" stroke-width="2"/>')
        arrow(f, [L(0.066, 1.596), L(0.068, 1.607), L(0.073, 1.618)], NERVE, 3)                              # ethmoidal
        arrow(f, [L(0.036, 1.594), L(0.022, 1.603), L(0.002, 1.607), L(-0.022, 1.6135), L(-0.052, 1.614)], NERVE, 3)   # tentorial
        arrow(f, [L(0.044, 1.585), L(0.043, 1.592), L(0.039, 1.599)], NERVE, 3)                              # V2 meningeal
        arrow(f, [L(0.0235, 1.568), L(0.016, 1.572), L(0.014, 1.584), L(0.017, 1.597)], NERVE, 3)            # V3 meningeal (nervus spinosus)
        arrow(f, [L(-0.012, 1.530), L(-0.022, 1.546), L(-0.042, 1.557)], NERVE, 3)                           # C1-C3
        arrow(f, [L(-0.019, 1.570), L(-0.030, 1.566), L(-0.044, 1.566)], NERVE, 3)                           # vagus meningeal
        for k, p in {1: L(0.083, 1.627), 2: L(0.050, 1.572), 3: L(-0.010, 1.621)}.items(): num(f, p, k, NERVE)
        column(f, 40, 170, 86, [
            ('Falx cerebri: back part', '大脑镰后部', L(-0.050, 1.665)),
            ('Tentorial nerve (recurrent branch of V1)', '小脑幕神经（V1 的返支）', L(-0.030, 1.6135)),
            ('Tentorium cerebelli', '小脑幕', L(-0.062, 1.609)),
            ('Posterior cranial fossa', '颅后窝', L(-0.078, 1.567)),
            ('Meningeal branch of the vagus nerve (CN X)', '迷走神经（CN X）的脑膜支', L(-0.036, 1.566)),
            ('C1 to C3 nerves: meningeal branches', 'C1 到 C3 神经的脑膜支', L(-0.028, 1.550))], 'start', 14)
        column(f, 1450, 170, 84, [
            ('Falx cerebri: front part', '大脑镰前部', L(0.050, 1.672)),
            ('Anterior cranial fossa', '颅前窝', L(0.074, 1.606)),
            ('Ethmoidal nerves (from V1)', '筛神经（来自 V1）', L(0.068, 1.607)),
            ('Ophthalmic nerve (V1)', '眼神经（V1）', L(0.058, 1.595)),
            ('Trigeminal ganglion', '三叉神经节', g),
            ('Maxillary nerve (V2)', '上颌神经（V2）', L(0.056, 1.5815)),
            ('Middle cranial fossa', '颅中窝', L(0.036, 1.582)),
            ('Mandibular nerve (V3)', '下颌神经（V3）', L(0.0235, 1.566)),
            ('Meningeal branch of V3 (through the foramen spinosum)', 'V3 的脑膜支（经棘孔入颅）', L(0.014, 1.580))], 'start', 14)
        y, w = 1040, 440
        card(f, 40, y, w, 'Ethmoidal nerves from V1: floor of the anterior cranial fossa and the front of the falx cerebri.', 'V1 的筛神经：颅前窝底和大脑镰前部。', O, 14, title=('Route 1', '途径 1'), num=1)
        card(f, 40 + (w + 20), y, w, 'Meningeal branches of V2 and V3: middle cranial fossa, along the middle meningeal artery.', 'V2、V3 的脑膜支：颅中窝，伴脑膜中动脉。', G2, 14, title=('Route 2', '途径 2'), num=2)
        card(f, 40 + 2 * (w + 20), y, w, 'Tentorial nerve from V1: tentorium cerebelli, back of the falx, transverse sinus, confluence of sinuses.', 'V1 的小脑幕神经：小脑幕、大脑镰后部、横窦、窦汇。', PU, 14, title=('Route 3', '途径 3'), num=3)
        card(f, 40 + 3 * (w + 20), y, w, 'Not the trigeminal nerve: upper cervical nerves and the vagus nerve.', '不由三叉神经支配：上位颈神经和迷走神经。', BL, 14, title=('Below the tentorium', '小脑幕以下'))
        f.save('硬脑膜的神经')

    @fig('08')
    def territories():
        f = Fig('08', 1900, 1280, 'Territories of the three cerebral arteries', '三条大脑动脉的供血区')
        def base(fx):
            st = Stage(f, 'lat', -0.004, -1.640, fx, 530, 3900)
            f.path(blob(pts(st, STEM), 0.5), BRAIN_E, 1.2, '#e3e0da', op=0.9)
            f.path(blob(pts(st, CEREBELLUM), 0.5), BRAIN_E, 1.2, '#e3e0da', op=0.9)
            return st
        # ---- lateral surface
        title(f, 440, 180, 'Lateral surface', '外侧面')
        st = base(440); L = st.L
        d = blob(pts(st, CEREBRUM), 0.5)
        f.path(d, BRAIN_E, 1.5, MCA)
        clip_path(f, d)
        poly(f, pts(st, [(0.10, 1.60), (0.10, 1.72), (-0.07, 1.72), (-0.075, 1.664), (-0.058, 1.667), (-0.030, 1.682), (0.005, 1.686), (0.038, 1.680), (0.062, 1.665), (0.074, 1.642), (0.077, 1.618), (0.072, 1.60)]), ACA)
        poly(f, pts(st, [(-0.075, 1.664), (-0.11, 1.664), (-0.11, 1.57), (0.045, 1.57), (0.045, 1.5925), (0.012, 1.5975), (-0.030, 1.611), (-0.058, 1.622), (-0.070, 1.642)]), PCA)
        for arr in ([(0.012, 1.692), (0.006, 1.668), (0.012, 1.648), (0.004, 1.632)], [(0.050, 1.610), (0.030, 1.618), (0.004, 1.626), (-0.024, 1.634)]):
            f.raw('<path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>' % (curve(pts(st, arr)), BRAIN_E))
        f.end(); f.path(d, BRAIN_E, 1.6)
        column(f, 60, 250, 0, [('Anterior cerebral artery: strip along the top', '大脑前动脉：顶部的一条带', L(-0.020, 1.690))], 'start', 14)
        p = L(-0.002, 1.650); f.bi(p[0], p[1], 'Middle cerebral artery', '大脑中动脉', 17, '#7a1f1f', 'middle', '700')
        p = L(0.030, 1.628); f.bi(p[0], p[1], 'face and arm', '面部和上肢', 13, '#7a1f1f', 'middle', '600')
        column(f, 60, 930, 0, [('Posterior cerebral artery: occipital pole and lower edge', '大脑后动脉：枕极和下缘', L(-0.074, 1.612))], 'start', 14)
        column(f, 560, 800, 0, [('Central sulcus', '中央沟', L(0.007, 1.670))], 'start', 13)
        column(f, 560, 860, 0, [('Lateral sulcus', '外侧沟', L(0.030, 1.618))], 'start', 13)
        # ---- medial surface
        title(f, 1290, 180, 'Medial surface', '内侧面')
        st = base(1290); L = st.L
        d = blob(pts(st, CEREBRUM), 0.5)
        f.path(d, BRAIN_E, 1.5, ACA)
        clip_path(f, d)
        poly(f, pts(st, [(-0.058, 1.72), (-0.11, 1.72), (-0.11, 1.57), (0.046, 1.57), (0.046, 1.594), (0.030, 1.601), (0.004, 1.612), (-0.018, 1.622), (-0.036, 1.632), (-0.046, 1.652), (-0.056, 1.676)]), PCA)
        poly(f, pts(st, [(0.046, 1.57), (0.10, 1.57), (0.10, 1.607), (0.060, 1.607), (0.046, 1.594)]), MCA)
        f.end(); f.path(d, BRAIN_E, 1.6)
        cc = pts(st, [(0.036, 1.630), (0.036, 1.646), (0.016, 1.656), (-0.010, 1.656), (-0.030, 1.648), (-0.038, 1.636)])
        tube(f, cc, BRAIN_E, 19); tube(f, cc, '#dcefd8', 15.5)
        th = L(-0.004, 1.630); f.raw(f'<ellipse cx="{th[0]:.1f}" cy="{th[1]:.1f}" rx="50" ry="30" fill="{PCA}" stroke="{PCA_E}" stroke-width="1.6"/>')
        f.raw('<path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>' % (curve(pts(st, [(-0.056, 1.676), (-0.046, 1.652), (-0.036, 1.632)])), BRAIN_E))
        p = L(0.026, 1.678); f.bi(p[0], p[1], 'Anterior cerebral artery', '大脑前动脉', 17, '#1f4f1c', 'middle', '700')
        p = L(-0.024, 1.672); f.bi(p[0], p[1], 'leg', '下肢', 13, '#1f4f1c', 'middle', '600')
        p = L(-0.064, 1.640); f.bi(p[0], p[1], 'vision', '视觉', 13, '#1c2f6a', 'middle', '600')
        column(f, 1600, 330, 0, [('Corpus callosum', '胼胝体', L(0.032, 1.650))], 'start', 14)
        column(f, 1600, 420, 0, [('Thalamus', '丘脑', L(0.004, 1.632))], 'start', 14)
        column(f, 960, 250, 0, [('Parieto-occipital sulcus', '顶枕沟', L(-0.050, 1.664))], 'start', 14)
        column(f, 960, 930, 0, [('Posterior cerebral artery: occipital lobe and medial temporal lobe', '大脑后动脉：枕叶和颞叶内侧', L(-0.030, 1.612))], 'start', 14)
        column(f, 1600, 520, 0, [('Middle cerebral artery: temporal pole', '大脑中动脉：颞极', L(0.060, 1.600))], 'start', 14)
        column(f, 1600, 760, 0, [('Brainstem and cerebellum (grey)', '脑干和小脑（灰色）', L(-0.030, 1.580))], 'start', 14)
        y, w = 1010, 590
        card(f, 40, y, w, 'From the internal carotid artery. Lost: movement and sensation of the opposite leg more than the arm.', '来自颈内动脉。受损时：对侧下肢的运动和感觉障碍重于上肢。', ACA_E, 14, title=('Anterior cerebral artery', '大脑前动脉'), fill='#eef6ec')
        card(f, 40 + w + 20, y, w, 'From the internal carotid artery. Lost: movement and sensation of the opposite face and arm more than the leg; language or attention to one side.', '来自颈内动脉。受损时：对侧面部和上肢重于下肢；语言或一侧注意障碍。', MCA_E, 14, title=('Middle cerebral artery', '大脑中动脉'), fill='#fbeeeb')
        card(f, 40 + 2 * (w + 20), y, w, 'From the basilar artery. Lost: vision in the opposite half of the visual field; memory.', '来自基底动脉。受损时：对侧半视野的视觉；记忆。', PCA_E, 14, title=('Posterior cerebral artery', '大脑后动脉'), fill='#edf1fa')
        note(f, 40, 1160, ['Both views face right (anterior to the right). The brainstem and cerebellum are supplied by the vertebral and basilar arteries. Outlines and boundaries are drawn by hand; real boundaries vary between people.'], ['两个视图都朝右（前方在右）。脑干和小脑由椎动脉和基底动脉供血。轮廓和分界为手工绘制；实际分界因人而异。'])
        f.save('三条大脑动脉的供血区')

    @fig('09')
    def deep_arteries():
        f = Fig('09', 1900, 1240, 'Coronal section: deep arteries, internal capsule and border zones (schematic)', '冠状切面：深部动脉、内囊与分水岭区（示意）')
        cx = 800
        def hemi(sg):
            m = lambda x, y: (cx + sg * x, y)
            out = [m(22, 262), m(100, 238), m(230, 264), m(336, 342), m(394, 450), m(400, 540), m(396, 620), m(402, 706), m(350, 800), m(240, 838), m(140, 812), m(100, 744), m(52, 700), m(22, 660)]
            return m, blob(out, 0.5)
        # left of the image: territories; right of the image: structures
        m, d = hemi(-1)
        f.path(d, BRAIN_E, 1.5, MCA)
        clip_path(f, d)
        poly(f, [m(0, 200), m(0, 432), m(84, 432), m(126, 380), m(156, 300), m(176, 200)], ACA)
        poly(f, [m(0, 520), m(104, 520), m(112, 620), m(134, 700), m(250, 792), m(262, 870), m(0, 870)], PCA)
        f.end(); f.path(d, BRAIN_E, 1.6)
        m2, d2 = hemi(1)
        f.path(d2, BRAIN_E, 1.6, '#f6e7df')
        for sg in (-1, 1):
            m = lambda x, y, sg=sg: (cx + sg * x, y)
            f.raw('<path d="M%.1f,%.1f L%.1f,%.1f M%.1f,%.1f L%.1f,%.1f" stroke="%s" stroke-width="2" fill="none"/>' % (*m(402, 578), *m(288, 562), *m(286, 500), *m(286, 640), BRAIN_E))  # lateral sulcus, insula
            f.path(blob([m(24, 430), m(60, 422), m(78, 452), m(56, 486), m(26, 478)], 0.5), CSF_E, 1.5, '#9fd3e2')                        # lateral ventricle
            f.path(blob([m(86, 440), m(120, 446), m(128, 480), m(104, 502), m(82, 478)], 0.5), BRAIN_E, 1.4, '#d8b6a8', op=0.95)          # caudate
            f.path(blob([m(26, 520), m(84, 516), m(104, 560), m(86, 606), m(30, 604)], 0.5), BRAIN_E, 1.4, '#d8b6a8', op=0.95)            # thalamus
            f.path('M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' % (*m(250, 494), *m(250, 630), *m(150, 590)), BRAIN_E, 1.4, '#d8b6a8', op=0.95)   # lentiform
            poly(f, [m(128, 440), m(152, 446), m(146, 520), m(134, 560), m(150, 640), m(124, 646), m(108, 566), m(124, 510)], '#f3d877', 0.95, '#b38f1f', 1.2)  # internal capsule
        f.raw(f'<path d="M{cx - 140},414 Q{cx},386 {cx + 140},414" fill="none" stroke="{BRAIN_E}" stroke-width="22"/><path d="M{cx - 140},414 Q{cx},386 {cx + 140},414" fill="none" stroke="#fbf3ea" stroke-width="18"/>')
        # arteries
        for sg in (-1, 1):
            m = lambda x, y, sg=sg: (cx + sg * x, y)
            tube(f, [m(150, 930), m(150, 760)], ARTERY, 11)
            tube(f, [m(150, 760), m(240, 742), m(310, 690), m(330, 610), m(380, 580), m(420, 560)], ARTERY, 8)
            tube(f, [m(150, 760), m(70, 740), m(10, 690), m(8, 560), m(8, 420), m(10, 300)], ARTERY, 6)
            for k in range(4):
                x = 176 + k * 24
                tube(f, [m(x, 752 - k * 3), m(x - 6, 690), m(x - 22 - k * 4, 600 - k * 8)], ARTERY, 2.4)
        # border zones (left of the image)
        f.raw(f'<ellipse cx="{cx - 166}" cy="262" rx="44" ry="30" fill="#fff" opacity=".55" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>')
        f.raw(f'<ellipse cx="{cx - 250}" cy="420" rx="40" ry="56" fill="#fff" opacity=".55" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/>')
        title(f, cx - 210, 160, 'Territories', '供血区'); title(f, cx + 210, 160, 'Structures', '结构')
        column(f, 40, 230, 92, [
            ('Cortical border zone (anterior and middle cerebral arteries)', '皮质分水岭区（大脑前、中动脉之间）', (cx - 196, 250)),
            ('Anterior cerebral artery territory', '大脑前动脉供血区', (cx - 80, 330)),
            ('Internal border zone (deep and superficial branches)', '内分水岭区（深支与浅支之间）', (cx - 280, 400)),
            ('Middle cerebral artery territory', '大脑中动脉供血区', (cx - 340, 520)),
            ('Lenticulostriate arteries', '豆纹动脉', (cx - 196, 690)),
            ('Posterior cerebral artery territory', '大脑后动脉供血区', (cx - 150, 780)),
            ('Middle cerebral artery', '大脑中动脉', (cx - 270, 726)),
            ('Internal carotid artery', '颈内动脉', (cx - 150, 880))], 'start', 14)
        column(f, 1290, 230, 84, [
            ('Anterior cerebral artery', '大脑前动脉', (cx + 9, 330)),
            ('Corpus callosum', '胼胝体', (cx + 90, 404)),
            ('Lateral ventricle', '侧脑室', (cx + 52, 452)),
            ('Caudate nucleus', '尾状核', (cx + 110, 470)),
            ('Internal capsule', '内囊', (cx + 138, 540)),
            ('Insula, deep in the lateral sulcus', '岛叶，位于外侧沟深处', (cx + 286, 530)),
            ('Lentiform nucleus', '豆状核', (cx + 220, 580)),
            ('Thalamus', '丘脑', (cx + 70, 570))], 'start', 14)
        card(f, 1270, 930, 600, 'A small infarct in the internal capsule can weaken the opposite face, arm and leg together, because all the fibres are packed here.', '内囊里很小的梗死就能使对侧面部、上肢和下肢同时无力，因为纤维都集中在这里。', '#b38f1f', 14, title=('Internal capsule', '内囊'))
        card(f, 40, 990, 760, 'Border zones are the last tissue to receive blood. They are damaged first when blood pressure falls.', '分水岭区是最后得到血液的组织，血压下降时最先受损。', INK, 14, title=('Border zones (dashed)', '分水岭区（虚线）'))
        f.save('深部动脉内囊与分水岭区')

    @fig('10')
    def bleeding():
        f = Fig('10', 1900, 1200, 'Bleeding in three spaces (head seen from above, schematic)', '三个间隙的出血（从上方看头部，示意）')
        RX, RY = 200, 244
        def head(cx, cy, shift=0):
            f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{RX}" ry="{RY}" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.6"/>')
            f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{RX - 20}" ry="{RY - 20}" fill="{CSF}" stroke="{DURA}" stroke-width="3"/>')
            f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="{RX - 30}" ry="{RY - 30}" fill="{BRAIN}" stroke="{BRAIN_E}" stroke-width="1.5"/>')
            for t in (58, 122, 232, 308):                                                              # sutures
                a, b = ell(cx, cy, RX, RY, t), ell(cx, cy, RX - 20, RY - 20, t)
                f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{INK}" stroke-width="3"/>')
            f.raw(f'<path d="M{cx},{cy - RY + 30} Q{cx - shift},{cy} {cx},{cy + RY - 30}" fill="none" stroke="{BRAIN_E}" stroke-width="2.5"/>')
            for sg in (-1, 1):
                x = cx + sg * 38 - shift * 0.8
                f.path(blob([(x, cy - 70), (x + sg * 26, cy - 40), (x + sg * 10, cy), (x + sg * 30, cy + 50), (x + sg * 8, cy + 76), (x - sg * 6, cy)], 0.5), CSF_E, 1.2, '#9fd3e2')
            f.text(cx, cy - RY - 14, 'Front', 13, ZH, 'middle', '600'); f.text(cx + 44, cy - RY - 14, '前', 13, ZH, 'middle', '400', 'zh-CN')
        def crescent(cx, cy, t0, t1, depth, n=24):
            outer = [ell(cx, cy, RX - 20, RY - 20, t0 + (t1 - t0) * k / n) for k in range(n + 1)]
            inner = []
            for k in range(n + 1):
                t = t0 + (t1 - t0) * k / n
                dd = depth * math.sin(math.pi * k / n)
                inner.append(ell(cx, cy, RX - 20, RY - 20, t, 1 - dd / (RX - 20)))
            return outer + inner[::-1]
        cy = 500
        # 1 epidural
        c1 = 260; head(c1, cy, 26)
        lens = crescent(c1, cy, -28, 34, 74); poly(f, lens, BLOOD, 0.92, '#7a1f1f', 1.5)
        # 2 subdural
        c2 = 960; head(c2, cy, 22)
        cres = crescent(c2, cy, -82, 84, 36); poly(f, cres, '#8e3a55', 0.92, '#5a1f33', 1.5)
        # 3 subarachnoid
        c3 = 1640; head(c3, cy)
        f.raw(f'<ellipse cx="{c3}" cy="{cy}" rx="{RX - 21.5}" ry="{RY - 21.5}" fill="none" stroke="{BLOOD}" stroke-width="7" opacity=".8"/>')
        f.raw(f'<path d="M{c3},{cy - RY + 30} L{c3},{cy + RY - 30}" stroke="{BLOOD}" stroke-width="6" opacity=".85"/>')
        star = [(c3, cy + 40), (c3 - 24, cy + 70), (c3 - 80, cy + 60), (c3 - 40, cy + 96), (c3 - 60, cy + 150), (c3, cy + 112), (c3 + 60, cy + 150), (c3 + 40, cy + 96), (c3 + 80, cy + 60), (c3 + 24, cy + 70)]
        poly(f, star, BLOOD, 0.9)
        for sg in (-1, 1):
            for k, (a, b) in enumerate(((60, 150), (10, 190), (-50, 180), (120, 110))):
                p0 = ell(c3, cy, RX - 30, RY - 30, 90 - sg * (90 - a) if False else (a if sg > 0 else 180 - a))
                f.raw(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} L{c3 + sg * (b - 80):.1f},{p0[1] + (cy - p0[1]) * 0.25:.1f}" stroke="{BLOOD}" stroke-width="4.5" stroke-linecap="round" opacity=".85"/>')
        # labels
        label(f, c1, 150, 'Epidural hematoma', '硬膜外血肿', BLOOD, 'middle', 19); label(f, c2, 150, 'Subdural hematoma', '硬膜下血肿', '#8e3a55', 'middle', 19)
        label(f, c3, 150, 'Subarachnoid hemorrhage', '蛛网膜下隙出血', BLOOD, 'middle', 19)
        label(f, 480, 262, 'Suture', '骨缝', INK, 'start', 14, to=ell(c1, cy, RX - 10, RY - 10, 58))
        label(f, 480, 420, 'Lens shape: stops at the sutures', '透镜形：止于骨缝', INK, 'start', 14, to=ell(c1, cy, RX - 60, RY - 60, 6))
        label(f, 480, 620, 'Skull', '颅骨', INK, 'start', 14, to=ell(c1, cy, RX - 9, RY - 9, -40))
        label(f, 480, 730, 'Dura mater', '硬脑膜', INK, 'start', 14, to=ell(c1, cy, RX - 20, RY - 20, -52))
        label(f, 1180, 330, 'Crescent: crosses the sutures', '新月形：越过骨缝', INK, 'start', 14, to=ell(c2, cy, RX - 34, RY - 34, 40))
        label(f, 1180, 560, 'Midline pushed to the other side', '中线被推向对侧', INK, 'start', 13, to=(c2 - 11, cy + 10))
        label(f, 1180, 760, 'Blood in the sulci and at the base', '血液进入脑沟和脑底', INK, 'start', 13, to=(c3 - 40, cy + 96))
        y, w = 850, 580
        card(f, 40, y, w, 'Vessel: a branch of the middle meningeal artery, often under a fracture near the pterion. Course: minutes to hours; a lucid interval may come first.', '血管：脑膜中动脉的分支，常在翼点附近的骨折下方。病程：数分钟到数小时；之前可以有中间清醒期。', BLOOD, 14, title=('Between the skull and the dura mater', '颅骨与硬脑膜之间'))
        card(f, 40 + w + 30, y, w, 'Vessel: veins torn where they cross from the cortex to a dural sinus. Course: acute after major trauma, or chronic over weeks in older people.', '血管：从皮质跨到硬脑膜窦的静脉被撕裂。病程：重伤后急性出现，或在老年人中数周内慢性形成。', '#8e3a55', 14, title=('Between the dura mater and the arachnoid mater', '硬脑膜与蛛网膜之间'))
        card(f, 40 + 2 * (w + 30), y, w, 'Vessel: usually a ruptured aneurysm near the circle of Willis when there is no trauma. Course: sudden, severe headache with a stiff neck.', '血管：无外伤时多为 Willis 环附近的动脉瘤破裂。病程：突发剧烈头痛，伴颈项强直。', BLOOD, 14, title=('Between the arachnoid mater and the pia mater', '蛛网膜与软脑膜之间'))
        f.save('三个间隙的出血')

    @fig('11')
    def herniation():
        f = Fig('11', 1900, 1240, 'Three routes of brain herniation (coronal section, schematic)', '脑疝的三条途径（冠状切面，示意）')
        cx = 760
        # skull and base
        f.raw(f'<path d="M{cx - 70},930 L{cx - 150},900 Q{cx - 440},820 {cx - 440},520 Q{cx - 440},150 {cx},150 Q{cx + 440},150 {cx + 440},520 Q{cx + 440},820 {cx + 150},900 L{cx + 70},930 L{cx + 70},1010 L{cx + 96},1010 L{cx + 96},944 L{cx + 170},922 Q{cx + 466},836 {cx + 466},520 Q{cx + 466},124 {cx},124 Q{cx - 466},124 {cx - 466},520 Q{cx - 466},836 {cx - 170},922 L{cx - 96},944 L{cx - 96},1010 L{cx - 70},1010 Z" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.6"/>')
        f.raw(f'<path d="M{cx - 70},930 L{cx - 150},900 Q{cx - 440},820 {cx - 440},520 Q{cx - 440},150 {cx},150 Q{cx + 440},150 {cx + 440},520 Q{cx + 440},820 {cx + 150},900 L{cx + 70},930 L{cx + 70},1010 L{cx - 70},1010 Z" fill="{CSF}" opacity=".7"/>')
        # cerebellum and brainstem
        for sg in (-1, 1):
            f.path(blob([(cx + sg * 70, 700), (cx + sg * 200, 690), (cx + sg * 330, 740), (cx + sg * 300, 830), (cx + sg * 170, 880), (cx + sg * 80, 890), (cx + sg * 56, 800)], 0.5), BRAIN_E, 1.4, '#f1dccf')
            f.path(blob([(cx + sg * 44, 850), (cx + sg * 80, 856), (cx + sg * 78, 900), (cx + sg * 52, 930), (cx + sg * 36, 900)], 0.5), BRAIN_E, 1.4, '#e7bfae')   # tonsil
        f.path(blob([(cx - 62, 560), (cx + 62, 560), (cx + 56, 660), (cx + 40, 780), (cx + 30, 1000), (cx - 30, 1000), (cx - 40, 780), (cx - 56, 660)], 0.4), BRAIN_E, 1.4, '#ecd0c4')
        # hemispheres (pushed from the right of the image)
        left = [(cx - 14, 190), (cx - 150, 180), (cx - 330, 260), (cx - 420, 440), (cx - 410, 600), (cx - 330, 690), (cx - 180, 650), (cx - 90, 600), (cx - 50, 520), (cx - 40, 420), (cx - 22, 300)]
        right = [(cx + 14, 190), (cx + 150, 180), (cx + 300, 250), (cx + 360, 340), (cx + 330, 600), (cx + 300, 690), (cx + 170, 665), (cx + 96, 650), (cx + 50, 600), (cx - 20, 500), (cx - 44, 440), (cx + 6, 300)]
        f.path(blob(left, 0.5), BRAIN_E, 1.5, BRAIN); f.path(blob(right, 0.5), BRAIN_E, 1.5, BRAIN)
        f.path(blob([(cx - 120, 380), (cx - 60, 400), (cx - 70, 460), (cx - 130, 440)], 0.5), CSF_E, 1.4, '#9fd3e2')
        f.path(blob([(cx + 60, 390), (cx + 96, 380), (cx + 90, 430), (cx + 56, 440)], 0.5), CSF_E, 1.4, '#9fd3e2')
        # dura: falx and tentorium
        f.raw(f'<path d="M{cx},150 L{cx},408" stroke="{DURA}" stroke-width="7" stroke-linecap="round"/>')
        for sg in (-1, 1): f.raw(f'<path d="M{cx + sg * 432},640 Q{cx + sg * 240},690 {cx + sg * 74},612" fill="none" stroke="{DURA}" stroke-width="7" stroke-linecap="round"/>')
        # hematoma on the right of the image
        f.path(blob([(cx + 300, 250), (cx + 376, 300), (cx + 424, 430), (cx + 426, 560), (cx + 330, 600), (cx + 356, 440), (cx + 350, 330)], 0.5), '#7a1f1f', 1.5, BLOOD, op=0.92)
        # oculomotor nerve beside the midbrain
        f.circle(cx + 76, 632, 8, NERVE, '#fff', 2)
        A = '#1f3f7a'
        arrow(f, [(cx + 60, 470), (cx - 4, 452), (cx - 60, 478)], A, 5)
        arrow(f, [(cx + 150, 610), (cx + 100, 628), (cx + 62, 690)], A, 5)
        for sg in (-1, 1): arrow(f, [(cx + sg * 56, 880), (cx + sg * 46, 960)], A, 5)
        for k, p in {1: (cx + 40, 430), 2: (cx + 170, 580), 3: (cx + 110, 960)}.items(): num(f, p, k, A)
        column(f, 40, 200, 92, [
            ('Falx cerebri', '大脑镰', (cx, 260)), ('Lateral ventricle', '侧脑室', (cx - 100, 420)),
            ('Cingulate gyrus pushed under the falx', '扣带回被推到大脑镰下方', (cx - 30, 470)),
            ('Tentorium cerebelli', '小脑幕', (cx - 250, 676)), ('Midbrain in the tentorial notch', '小脑幕切迹内的中脑', (cx - 30, 600)),
            ('Cerebellum', '小脑', (cx - 220, 790)), ('Cerebellar tonsil', '小脑扁桃体', (cx - 60, 890)),
            ('Foramen magnum', '枕骨大孔', (cx - 68, 980))], 'start', 14)
        column(f, 1270, 200, 96, [
            ('Hematoma', '血肿', (cx + 390, 440)),
            ('Medial temporal lobe pushed over the edge of the tentorium', '颞叶内侧被推过小脑幕缘', (cx + 110, 640)),
            ('Oculomotor nerve (CN III)', '动眼神经（CN III）', (cx + 76, 632))], 'start', 14)
        x, y, w = 1270, 500, 590
        y = card(f, x, y, w, 'Presses on branches of the anterior cerebral artery. Sign: weakness of the leg.', '压迫大脑前动脉的分支。体征：下肢无力。', A, 14, title=('Subfalcine', '大脑镰下疝'), num=1)
        y = card(f, x, y, w, 'Presses on the oculomotor nerve, the posterior cerebral artery and the cerebral peduncle. Sign: the pupil on the same side enlarges; weakness.', '压迫动眼神经、大脑后动脉和大脑脚。体征：同侧瞳孔散大；肢体无力。', A, 14, title=('Uncal (transtentorial)', '钩回疝（小脑幕切迹疝）'), num=2)
        y = card(f, x, y, w, 'Presses on the lower brainstem with its respiratory and cardiac centres. Sign: breathing stops.', '压迫含呼吸和心血管中枢的脑干下部。体征：呼吸停止。', A, 14, title=('Tonsillar', '小脑扁桃体疝'), num=3)
        note(f, 40, 1130, ['Drawn by hand. The hematoma stands for any mass that takes up space on one side.'], ['手工绘制。图中的血肿代表任何一侧的占位性病变。'])
        f.save('脑疝的三条途径')

    @fig('12')
    def acupoints():
        f = Fig('12', 1900, 1370, 'Five acupoints over the vessels of the neck', '颈部血管表面的五个穴位')
        title(f, 560, 150, 'Posterior view', '后面观')
        clip_begin(f, 310, 195, 520, 900)
        st = Stage(f, 'post', 0.0, -1.515, 570, 640, 4700); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
        spine_front(st, op=0.95)
        for side in ('r', 'l'):
            st.muscle('trapezius', op=0.30, side=side, parts=['Ascending part of trapezius muscle'], col='#8a8f6a')
            st.muscle('sternocleidomastoid', op=0.3, side=side)
            st.cord('Vertebral artery', '#c2571f', 5, side=side, op=0.9)
        f.end()
        eop = L(0, 1.587); f.circle(eop[0], eop[1], 5, INK, '#fff', 1.5)
        gv16, gv15 = L(0, 1.5535), L(0, 1.527)
        f.raw(f'<path d="M{L(-0.062, 1.5535)[0]:.1f},{gv16[1]:.1f} L{L(0.062, 1.5535)[0]:.1f},{gv16[1]:.1f} M{L(-0.05, 1.527)[0]:.1f},{gv15[1]:.1f} L{L(0.05, 1.527)[0]:.1f},{gv15[1]:.1f}" stroke="{RED}" stroke-width="1.2" stroke-dasharray="6 5" fill="none"/>')
        point(f, *gv16, 'GV16', dx=10, dy=-10, anchor='start'); point(f, *gv15, 'GV15', dx=10, dy=18, anchor='start')
        for sgn in (-1, 1):
            p = L(0.031 * sgn, 1.527); point(f, *p, 'BL10', dy=22)
            p = L(0.043 * sgn, 1.5535); point(f, *p, 'GB20', dy=-12)
        va = st.curve3('Vertebral artery', side='l')
        vmid = min((q for pl in va for q in pl), key=lambda q: abs(q[1] - L(0, 1.490)[1]))
        vtop = min((q for pl in va for q in pl), key=lambda q: abs(q[1] - L(0, 1.545)[1]))
        column(f, 300, 250, 105, [
            ('External occipital protuberance', '枕外隆凸', eop),
            ('Vertebral artery: third part', '椎动脉第三段', vtop),
            ('Sternocleidomastoid', '胸锁乳突肌', L(0.052, 1.50)),
            ('Upper trapezius (lateral border)', '斜方肌上部（外缘）', L(0.036, 1.51)),
            ('Spinous process of the axis (C2)', '枢椎（C2）棘突', L(0.002, 1.513)),
            ('Vertebral artery in the transverse foramina', '横突孔内的椎动脉', vmid)], 'end', 14)
        # ---- lateral view
        title(f, 1190, 150, 'Right lateral view', '右侧面观')
        clip_begin(f, 860, 195, 660, 900)
        st = Stage(f, 'lat', -0.005, -1.515, 1180, 640, 4300); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
        spine_lat(st, op=0.95)
        st.muscle('trapezius', op=0.30, parts=['Ascending part of trapezius muscle'], col='#8a8f6a')
        st.muscle('sternocleidomastoid', op=0.45)
        st.cord('Right common carotid artery', ARTERY, 6); st.cord('Internal carotid artery', ARTERY, 5); st.cord('External carotid artery', '#d38a80', 4)
        st.cord('Vertebral artery', '#c2571f', 5, op=0.9)
        f.end()
        yl = 1.499
        fr, bk = border(st, 'Sternocleidomastoid muscle', yl, 'front'), border(st, 'Sternocleidomastoid muscle', yl, 'back')
        a, b = L(bk - 0.02, yl), L(0.045, yl)
        f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{RED}" stroke-width="1.2" stroke-dasharray="6 5" fill="none"/>')
        st9 = L(fr + 0.002, yl); point(f, *st9, 'ST9', dx=-2, dy=24, anchor='start')
        yg = 1.5535
        gb = L((border(st, 'Sternocleidomastoid muscle', yg, 'back') + border(st, 'Ascending part of trapezius muscle', yg, 'front')) / 2, yg); point(f, *gb, 'GB20', dx=-12, dy=-8, anchor='end')
        bif = st.P(OUTLINES['curves']['Internal carotid artery.r'][0][0])
        f.raw(f'<ellipse cx="{bif[0]:.1f}" cy="{bif[1] - 14:.1f}" rx="11" ry="17" fill="none" stroke="{GOLD}" stroke-width="3"/>')
        cca = [q for pl in st.curve3('Right common carotid artery') for q in pl]
        low = max(cca, key=lambda q: q[1]); ccm = lerp(bif, low, 0.45)
        column(f, 1530, 250, 105, [
            ('Carotid sinus at the division', '分叉处的颈动脉窦', (bif[0] + 11, bif[1] - 14)),
            ('Thyroid cartilage (level of ST9)', '甲状软骨（ST9 所在高度）', L(0.034, 1.478)),
            ('Sternocleidomastoid (anterior border)', '胸锁乳突肌（前缘）', L(fr, 1.488)),
            ('Common carotid artery', '颈总动脉', ccm)], 'start', 14)
        y, w = 1120, 440
        for k, (code, en, zh) in enumerate([
                ('ST9', 'Level with the thyroid cartilage, at the anterior border of the sternocleidomastoid, over the common carotid pulse.', '平甲状软骨，胸锁乳突肌前缘，颈总动脉搏动处。'),
                ('GB20', 'Below the occipital bone, between the sternocleidomastoid and the upper trapezius.', '枕骨之下，胸锁乳突肌与斜方肌上部之间。'),
                ('BL10', 'Level with the spinous process of the axis (C2), at the lateral border of the trapezius.', '平枢椎（C2）棘突，斜方肌外缘。'),
                ('GV16 · GV15', 'On the posterior midline below the external occipital protuberance, over the gap to the atlas and axis.', '后正中线上，枕外隆凸下方，对着寰椎和枢椎之间的间隙。')]):
            card(f, 40 + k * (w + 20), y, w, en, zh, '#a3271a', 13, title=(code, {'ST9': '人迎', 'GB20': '风池', 'BL10': '天柱', 'GV16 · GV15': '风府 · 哑门'}[code]))
        note(f, 40, 1262, ['Points show surface locations only and do not indicate needle depth, direction or path. Points are placed by the standard location text; the model\'s common carotid artery projects behind the muscle border where ST9 is marked.'],
             ['穴位只表示体表位置，不表示进针深度、方向或路径。穴位按标准定位文字标出；模型里的颈总动脉投影在标出 ST9 的肌肉前缘之后。'])
        f.save('颈部血管表面的五个穴位')
