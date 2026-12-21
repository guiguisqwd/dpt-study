"""Figures 08-10: courses of the nerves that move the eye, of the facial nerve, and of the four lower cranial nerves."""
import os
from bsfig import (Fig, Stage, label, blob, curve, cord, tag, note, skull_lat, NERVE, INK, ZH, RED, BLUE, GREY, BONE, BONE_E, SKIN, SKIN_F, tint, shade)
from figs_brainstem import BRAIN, BRAIN_E, ell

GRID = bool(os.environ.get('BS_GRID'))
ART = '#b8383a'


def side_brainstem(f, x, y):
    """Brainstem from the right side (front is to the right); x, y = top of the midbrain at its back edge."""
    f.path(blob([(x + 30, y), (x + 150, y - 6), (x + 190, y + 150), (x + 120, y + 170), (x + 20, y + 170), (x + 2, y + 90)], .35), BRAIN_E, 1.8, BRAIN)
    f.path(blob([(x + 40, y + 420), (x + 150, y + 400), (x + 168, y + 520), (x + 150, y + 640), (x + 70, y + 640), (x + 44, y + 520)], .35), BRAIN_E, 1.8, BRAIN)
    f.path(blob([(x + 20, y + 170), (x + 150, y + 160), (x + 250, y + 200), (x + 290, y + 300), (x + 250, y + 396), (x + 150, y + 420), (x + 40, y + 420), (x + 10, y + 300)], .4), BRAIN_E, 1.8, '#f0dcc8')
    ell(f, x + 14, y + 40, 22, 30, BRAIN_E, '#f7ebdd'); ell(f, x + 6, y + 104, 20, 26, BRAIN_E, '#f7ebdd')


def register(fig):
    @fig('08')
    def eye_nerves():
        f = Fig('08', 1900, 1130, 'Course of the oculomotor, trochlear and abducens nerves', '动眼神经、滑车神经和展神经的走行')
        x, y = 150, 230
        side_brainstem(f, x, y)
        f.bi(x + 96, y + 70, 'Midbrain', '中脑', 15, INK, 'middle', '600'); f.bi(x + 150, y + 290, 'Pons', '脑桥', 15, INK, 'middle', '600'); f.bi(x + 104, y + 530, 'Medulla', '延髓', 15, INK, 'middle', '600')
        # cavernous sinus, petrous apex, superior orbital fissure, orbit
        f.raw(f'<rect x="900" y="330" width="290" height="250" rx="26" fill="#e4ecf5" stroke="#6f8bb3" stroke-width="2" stroke-dasharray="8 5"/>')
        f.path(blob([(640, 640), (760, 560), (840, 640), (800, 700), (660, 700)], .4), BONE_E, 1.8, BONE)
        f.raw(f'<rect x="1290" y="240" width="26" height="130" rx="6" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.8"/><rect x="1290" y="560" width="26" height="130" rx="6" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.8"/>')
        f.circle(1640, 460, 96, '#fdfbf6', BONE_E, 2.2)
        f.raw(f'<path d="M1716,402 Q1756,460 1716,518" fill="none" stroke="{BONE_E}" stroke-width="2"/>')
        for ax, ay in [(520, 318), (520, 398)]: f.circle(ax, ay, 15, tint(ART, .2), shade(ART), 2)
        # CN III
        cord(f, [(x + 160, y + 150), (430, 360), (520, 358), (700, 380), (900, 410), (1190, 430), (1300, 440)], NERVE, 6)
        cord(f, [(1300, 440), (1400, 400), (1500, 372), (1560, 372)], NERVE, 4); cord(f, [(1300, 440), (1400, 480), (1500, 540), (1570, 548)], NERVE, 4.5)
        f.circle(1470, 500, 9, '#3f8f5f', '#fff', 2)
        # CN IV
        cord(f, [(x + 4, y + 140), (x - 30, y + 170), (x + 60, y + 196), (400, 430), (700, 420), (900, 380), (1190, 370), (1300, 400), (1420, 330), (1540, 300)], NERVE, 2.8)
        # CN VI
        cord(f, [(x + 160, y + 420), (480, 600), (660, 610), (760, 552), (900, 520), (1190, 500), (1300, 490), (1440, 470), (1548, 462)], NERVE, 3.6, dash='10 6')
        tag(f, 620, 372, 'III', shade(NERVE, .8), 15); tag(f, 620, 424, 'IV', shade(NERVE, .8), 15); tag(f, 560, 606, 'VI', shade(NERVE, .8), 15)
        label(f, 60, 150, 'CN IV leaves the back of the midbrain, below the inferior colliculus, and curves round it', 'CN IV 从中脑背面、下丘下方出脑，再绕到前面', INK, 'start', 15, to=(x - 26, y + 168))
        label(f, 370, 250, 'CN III leaves the front of the midbrain', 'CN III 从中脑腹侧出脑', INK, 'start', 15, to=(x + 190, y + 168))
        label(f, 590, 190, 'Posterior cerebral artery (above) and superior cerebellar artery (below)', '大脑后动脉（上）和小脑上动脉（下）', shade(ART, .85), 'start', 15, to=(528, 306))
        label(f, 380, 780, 'CN VI leaves at the junction of pons and medulla', 'CN VI 从脑桥和延髓交界处出脑', INK, 'start', 15, to=(x + 190, y + 444))
        label(f, 640, 860, 'Tip of the petrous part of the temporal bone', '颞骨岩部尖', INK, 'start', 15, to=(740, 690))
        label(f, 920, 650, 'Cavernous sinus: all three nerves', '海绵窦：三条神经都经过', '#4c6a94', 'start', 15)
        label(f, 940, 780, 'Superior orbital fissure', '眶上裂', INK, 'start', 15, to=(1303, 600))
        label(f, 1400, 210, 'CN IV to superior oblique', 'CN IV 至上斜肌', INK, 'start', 15, to=(1540, 300))
        label(f, 1300, 130, 'CN III, superior division: superior rectus and levator palpebrae superioris', 'CN III 上支：上直肌和上睑提肌', INK, 'start', 15, to=(1556, 370))
        label(f, 1210, 660, 'CN III, inferior division: medial rectus, inferior rectus and inferior oblique', 'CN III 下支：内直肌、下直肌和下斜肌', INK, 'start', 15, to=(1566, 550))
        label(f, 1210, 740, 'Ciliary ganglion (parasympathetic fibres to the pupil)', '睫状神经节（至瞳孔的副交感纤维）', '#2f6f4a', 'start', 15, to=(1470, 506))
        label(f, 1210, 820, 'CN VI to lateral rectus', 'CN VI 至外直肌', INK, 'start', 15, to=(1546, 464))
        f.bi(1640, 466, 'Eyeball', '眼球', 14, ZH, 'middle', '400')
        note(f, 60, 960, ['Seen from the right side; the front is to the right. Distances are not to scale. CN III is the thick line, CN IV the thin line and CN VI the dashed line.'],
             ['右侧面观，右边为前方。距离未按比例。粗线为 CN III，细线为 CN IV，虚线为 CN VI。'])
        f.save('动眼滑车展神经走行')

    @fig('09')
    def facial():
        f = Fig('09', 1900, 1260, 'Course of the facial nerve in seven steps', '面神经走行的七个步骤')
        # ---- left: schematic from the pons through the temporal bone
        f.path(blob([(70, 300), (250, 280), (300, 420), (270, 600), (90, 620), (50, 460)], .4), BRAIN_E, 1.8, BRAIN)
        f.bi(120, 330, 'Pons', '脑桥', 15, INK, 'start', '600')
        ell(f, 150, 520, 20, 17, '#55407a', '#c9bbe0', 1.6); ell(f, 190, 400, 15, 13, '#8a3a26', '#e3b3a6', 1.6)
        f.path(blob([(470, 250), (1000, 250), (1010, 700), (900, 880), (800, 900), (620, 760), (470, 700)], .25), BONE_E, 2, '#f3e8cf')
        f.bi(735, 286, 'Petrous part of the temporal bone', '颞骨岩部', 15, '#8a6d3b', 'middle', '600')
        f.raw(f'<path d="M470,420 L600,420 M470,490 L600,490" stroke="{BONE_E}" stroke-width="2.4"/>')  # internal acoustic meatus
        f.raw(f'<ellipse cx="850" cy="868" rx="26" ry="10" fill="#fcfaf4" stroke="{BONE_E}" stroke-width="2"/>')
        f.path(blob([(905, 878), (930, 880), (945, 990), (930, 995)], .3), BONE_E, 1.6, BONE)  # styloid process
        main = [(170, 520), (150, 440), (176, 388), (212, 400), (240, 470), (330, 458), (470, 455), (600, 455), (690, 440), (760, 400), (800, 440), (840, 520), (850, 640), (850, 760), (850, 870), (860, 960), (900, 1040)]
        cord(f, main, NERVE, 5.5)
        f.circle(762, 402, 13, '#e2b84a', shade(NERVE), 2)  # geniculate ganglion
        cord(f, [(770, 396), (840, 350), (940, 330)], NERVE, 3)   # greater petrosal
        cord(f, [(846, 600), (790, 610)], NERVE, 2.4)             # nerve to stapedius
        cord(f, [(850, 740), (780, 700), (700, 760), (640, 860), (600, 960)], NERVE, 3)  # chorda tympani
        cord(f, [(330, 474), (470, 480), (600, 478)], '#e0b85a', 3)  # CN VIII beside it
        for n, (sx, sy) in enumerate([(206, 368), (380, 432), (540, 400), (730, 440), (884, 690), (790, 908)], 1): f.step(sx, sy, n)
        label(f, 60, 700, 'Facial nucleus', '面神经核', '#55407a', 'start', 15, to=(146, 540))
        label(f, 60, 200, 'Abducens nucleus under the facial colliculus', '展神经核，位于面神经丘深面', '#8a3a26', 'start', 15, to=(190, 388))
        label(f, 330, 560, 'CN VIII beside the facial nerve', 'CN VIII 与面神经伴行', INK, 'start', 15, to=(420, 482))
        label(f, 480, 340, 'Internal acoustic meatus', '内耳道', INK, 'start', 15, to=(540, 420))
        label(f, 610, 180, 'Geniculate ganglion', '膝神经节', INK, 'start', 15, to=(762, 390))
        label(f, 980, 170, 'Greater petrosal nerve: tears', '岩大神经：泪液', INK, 'start', 15, to=(940, 330))
        label(f, 560, 600, 'Nerve to stapedius', '镫骨肌神经', INK, 'start', 15, to=(790, 610))
        label(f, 330, 800, 'Chorda tympani: taste and saliva', '鼓索：味觉和唾液', INK, 'start', 15, to=(650, 846))
        label(f, 560, 1000, 'Stylomastoid foramen', '茎乳孔', INK, 'start', 15, to=(826, 870))
        label(f, 980, 960, 'Styloid process', '茎突', INK, 'start', 15, to=(938, 960))
        # ---- right: branches on the face (model)
        st = Stage(f, 'lat', 0.02, -1.565, 1400, 600, 2400); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.6, rough=False); skull_lat(st, op=.55)
        st.shape('Parotid gland', '#b79a6b', '#f1dfbd', 1.4, op=.8, outer=True)
        st.cord('Facial nerve (VII)', NERVE, 3)
        if GRID: st.grid(-0.06, 0.12, 1.46, 1.68, 0.02)
        f.step(*L(-0.022, 1.566), 6); f.step(*L(0.022, 1.536), 7)
        label(f, 1150, 930, 'Parotid gland', '腮腺', INK, 'start', 15, to=L(0.012, 1.556))
        tips = [('Temporal branch', '颞支', L(0.050, 1.622)), ('Zygomatic branch', '颧支', L(0.066, 1.606)), ('Buccal branch', '颊支', L(0.082, 1.588)),
                ('Marginal mandibular branch', '下颌缘支', L(0.084, 1.547)), ('Cervical branch', '颈支', L(0.012, 1.503))]
        yy = 0
        for en, zh, to in tips:
            yy = max(yy + 54, to[1] - 20)
            label(f, 1670, yy, en, zh, shade(NERVE, .75), 'start', 14, to=to)
        note(f, 60, 1130, ['Left: a diagram of steps 1 to 6, not to scale. Right: step 7 on a head projected from the Z-Anatomy 3D model, with the nerve drawn from the model\'s facial nerve curve.'],
             ['左：第 1–6 步的示意图，未按比例。右：第 7 步，画在由 Z-Anatomy 3D 模型投影出的头部上，神经取自模型的面神经曲线。'])
        f.save('面神经走行')

    @fig('10')
    def lower_four():
        f = Fig('10', 1900, 1300, 'Course of the four lower cranial nerves', '四条后组脑神经的走行')
        st = Stage(f, 'lat', 0.0, -1.535, 560, 640, 3100); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.6, rough=False); skull_lat(st, op=.5, hyoid=True)
        st.shape('Sternocleidomastoid muscle', '#3f8f5f', tint('#3f8f5f'), 1.4, op=.45, outer=True)
        st.shape('Tongue', '#b9837a', '#f3d9d2', 1.4, op=.8, outer=True); st.bone('Thyroid cartilage', 1.4, .8, fill='#e9eef0', outer=True)
        if GRID: st.grid(-0.10, 0.12, 1.38, 1.70, 0.02)
        JF, HC = L(-0.008, 1.566), L(0.000, 1.562)
        f.circle(*JF, 9, '#4a443c', '#2f2a25', 1.2); f.circle(*HC, 6, '#4a443c', '#2f2a25', 1.2)
        # CN X: straight down in the carotid sheath
        cord(f, [JF, L(-0.002, 1.530), L(0.004, 1.480), L(0.008, 1.430), L(0.012, 1.385)], NERVE, 5.5)
        cord(f, [L(-0.003, 1.538), L(0.010, 1.528), L(0.018, 1.520)], NERVE, 2.6)      # pharyngeal branch
        cord(f, [L(0.000, 1.518), L(0.010, 1.496), L(0.020, 1.482)], NERVE, 2.6)      # superior laryngeal nerve
        cord(f, [L(0.016, 1.385), L(0.020, 1.430), L(0.018, 1.462)], NERVE, 2.6, dash='7 5')  # recurrent laryngeal nerve
        # CN IX: forward to the pharynx and the back of the tongue
        cord(f, [JF, L(0.000, 1.546), L(0.012, 1.534), L(0.026, 1.530)], NERVE, 3.6)
        # CN XI: down and back to sternocleidomastoid, then across the posterior triangle to trapezius
        cord(f, [JF, L(-0.014, 1.540), L(-0.016, 1.512), L(-0.034, 1.470), L(-0.062, 1.425)], NERVE, 3.6)
        # CN XII: from the model
        st.cord('Hypoglossal nerve (XII)', NERVE, 3.4, splines=[0])
        for code, p in [('IX', L(0.018, 1.540)), ('X', L(0.004, 1.456)), ('XI', L(-0.040, 1.462)), ('XII', L(0.040, 1.504))]:
            tag(f, *p, code, shade(NERVE, .8), 15)
        X = 1010
        label(f, X, 200, 'Jugular foramen: CN IX, X and XI leave here', '颈静脉孔：CN IX、X、XI 由此出颅', INK, 'start', 15, to=JF)
        label(f, X, 280, 'Hypoglossal canal: CN XII leaves here', '舌下神经管：CN XII 由此出颅', INK, 'start', 15, to=HC)
        label(f, X, 360, 'CN IX to the pharynx, the tonsil and the back third of the tongue', 'CN IX 至咽、腭扁桃体和舌后三分之一', shade(NERVE, .7), 'start', 15, to=L(0.026, 1.530))
        label(f, X, 440, 'Pharyngeal branch of CN X: pharynx and soft palate', 'CN X 咽支：咽和软腭', shade(NERVE, .7), 'start', 15, to=L(0.018, 1.520))
        label(f, X, 520, 'CN XII runs forward into the tongue', 'CN XII 向前进入舌', shade(NERVE, .7), 'start', 15, to=L(0.052, 1.510))
        label(f, X, 600, 'Superior laryngeal nerve (CN X)', '喉上神经（CN X）', shade(NERVE, .7), 'start', 15, to=L(0.020, 1.482))
        label(f, X, 680, 'Recurrent laryngeal nerve (CN X) climbs back to the larynx', '喉返神经（CN X）折返上行至喉', shade(NERVE, .7), 'start', 15, to=L(0.019, 1.440))
        label(f, X, 760, 'CN X continues to the chest and abdomen', 'CN X 继续下行到胸腔和腹腔', shade(NERVE, .7), 'start', 15, to=L(0.012, 1.392))
        label(f, X, 840, 'CN XI supplies sternocleidomastoid, then crosses to trapezius', 'CN XI 支配胸锁乳突肌，再行向斜方肌', shade(NERVE, .7), 'start', 15, to=L(-0.050, 1.444))
        label(f, X, 920, 'Sternocleidomastoid', '胸锁乳突肌', '#2f6f4a', 'start', 15, to=L(0.030, 1.420))
        note(f, 60, 1170, ['Right side. Bones, tongue and muscle are projected from the Z-Anatomy 3D model; CN XII follows the model\'s nerve curve, and CN IX, X and XI are drawn by hand, so their positions are approximate.'],
             ['右侧面观。骨、舌和肌肉由 Z-Anatomy 3D 模型投影得到；CN XII 取自模型的神经曲线，CN IX、X、XI 为手绘，位置为近似。'])
        f.save('舌咽迷走副舌下神经走行')
