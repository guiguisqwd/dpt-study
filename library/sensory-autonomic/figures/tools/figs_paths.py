"""Figures 05-08 and 11: visual pathway, pupillary light reflex, auditory pathway, autonomic outflow, visual field defects."""
from sensfig import *  # noqa: F401,F403

LF, RF = '#3f78b5', '#d0752a'  # left visual field blue, right visual field orange


def pathway(f, ox, oy, k=1.0, w=6):
    """Visual pathway seen from above (front of the head at the top). Returns key points."""
    def P(x, y): return (ox + x * k, oy + y * k)
    f.raw(f'<ellipse cx="{ox}" cy="{oy + 430 * k}" rx="{430 * k}" ry="{470 * k}" fill="{BRAIN}" stroke="{BRAIN_E}" stroke-width="1.6" opacity=".55"/>')
    f.raw(f'<path d="M{ox},{oy + 180 * k} L{ox},{oy + 900 * k}" stroke="{BRAIN_E}" stroke-width="1.2" stroke-dasharray="6 6" opacity=".7"/>')
    eyeL, eyeR, ch = P(-200, 0), P(200, 0), P(0, 210)
    lgnL, lgnR = P(-230, 420), P(230, 420)
    v1L, v1R = P(-70, 800), P(70, 800)
    for (ex, ey), s in ((eyeL, -1), (eyeR, 1)):
        r = 62 * k
        f.raw(f'<circle cx="{ex}" cy="{ey}" r="{r}" fill="#fbfaf6" stroke="{BONE_E}" stroke-width="1.6"/>')
        f.raw(f'<path d="{line(ring(ex, ey, r - 5 * k, 95, 175, 16))}" fill="none" stroke="{RF}" stroke-width="{7 * k + 2}"/><path d="{line(ring(ex, ey, r - 5 * k, 5, 85, 16))}" fill="none" stroke="{LF}" stroke-width="{7 * k + 2}"/>')
        f.raw(f'<ellipse cx="{ex}" cy="{ey - r + 6 * k}" rx="{20 * k}" ry="{9 * k}" fill="{FLUID}" stroke="#3d6b82" stroke-width="1.2"/>')
    d = 9 * k
    # left eye: temporal retina (left half, sees right field, orange) stays left; nasal retina (blue) crosses
    cord(f, [(eyeL[0] - 22 * k, eyeL[1] + 56 * k), (ch[0] - 60 * k, ch[1] - 40 * k), (ch[0] - 46 * k, ch[1] + 30 * k), (lgnL[0] + 10 * k, lgnL[1] - 20 * k)], RF, w)
    cord(f, [(eyeL[0] + 22 * k, eyeL[1] + 56 * k), (ch[0] - 30 * k, ch[1] - 30 * k), (ch[0] + 40 * k, ch[1] + 34 * k), (lgnR[0] - 26 * k, lgnR[1] - 16 * k)], LF, w)
    cord(f, [(eyeR[0] - 22 * k, eyeR[1] + 56 * k), (ch[0] + 30 * k, ch[1] - 30 * k), (ch[0] - 40 * k, ch[1] + 34 * k), (lgnL[0] + 26 * k, lgnL[1] - 16 * k)], RF, w)
    cord(f, [(eyeR[0] + 22 * k, eyeR[1] + 56 * k), (ch[0] + 60 * k, ch[1] - 40 * k), (ch[0] + 46 * k, ch[1] + 30 * k), (lgnR[0] - 10 * k, lgnR[1] - 20 * k)], LF, w)
    for (lx, ly), s, col in ((lgnL, -1, RF), (lgnR, 1, LF)):
        cord(f, [(lx, ly + 10 * k), (lx + s * 20 * k, ly + 200 * k), (ox + s * 120 * k, oy + 700 * k), (ox + s * 60 * k, oy + 800 * k)], col, w)          # upper bundle
        cord(f, [(lx, ly + 10 * k), (lx + s * 150 * k, ly - 60 * k), (lx + s * 170 * k, ly + 140 * k), (ox + s * 220 * k, oy + 700 * k), (ox + s * 90 * k, oy + 830 * k)], col, w, dash='2 0')  # Meyer loop
        f.raw(f'<ellipse cx="{lx}" cy="{ly}" rx="{30 * k}" ry="{20 * k}" fill="{tint(col, 0.3)}" stroke="{shade(col)}" stroke-width="1.8"/>')
        f.raw(f'<path d="{curve([(ox + s * 20 * k, oy + 770 * k), (ox + s * 60 * k, oy + 850 * k), (ox + s * 150 * k, oy + 860 * k)])}" fill="none" stroke="{col}" stroke-width="{16 * k}" stroke-linecap="round" opacity=".8"/>')
    return dict(eyeL=eyeL, eyeR=eyeR, ch=ch, lgnL=lgnL, lgnR=lgnR, v1L=v1L, v1R=v1R, P=P)


def field(f, x, y, r, loss=(), stroke=INK):
    """One eye's visual field as a circle; loss lists quadrants 'UL','UR','LL','LR' (as the patient sees), 'C' = central scotoma, 'ALL'."""
    f.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{stroke}" stroke-width="1.6"/>')
    quad = {'UR': (270, 360), 'LR': (0, 90), 'LL': (90, 180), 'UL': (180, 270)}
    for q in loss:
        if q == 'ALL': f.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3a3a3a"/>')
        elif q == 'C': f.raw(f'<circle cx="{x}" cy="{y}" r="{r * 0.42}" fill="#3a3a3a"/>')
        else:
            a0, a1 = quad[q]; pts = [(x, y)] + ring(x, y, r, a0, a1, 12)
            f.raw(f'<path d="{line(pts)}Z" fill="#3a3a3a"/>')
    f.raw(f'<path d="M{x - r},{y} L{x + r},{y} M{x},{y - r} L{x},{y + r}" stroke="#9a958a" stroke-width="0.8"/>')


def register(fig):

    @fig('05')
    def visual():
        f = Fig('05', 1750, 1320, 'Visual pathway seen from above: retina to visual cortex', '视觉通路上面观：从视网膜到视皮质')
        # visual field at the top
        f.raw(f'<path d="{line([(875, 150)] + ring(875, 150, 0, 0, 0, 1))}" fill="none"/>')
        f.raw(f'<rect x="575" y="140" width="300" height="34" rx="6" fill="{tint(LF, 0.35)}" stroke="{shade(LF)}" stroke-width="1.4"/><rect x="875" y="140" width="300" height="34" rx="6" fill="{tint(RF, 0.35)}" stroke="{shade(RF)}" stroke-width="1.4"/>')
        f.bi(725, 108, 'Left visual field', '左侧视野', 14, shade(LF), 'middle', '700'); f.bi(1025, 108, 'Right visual field', '右侧视野', 14, shade(RF), 'middle', '700')
        K = pathway(f, 875, 300, 1.0); P = K['P']
        for (x, y), n in [((K['eyeL'][0] - 80, K['eyeL'][1] + 30), 1), (P(-140, 110), 2), ((K['ch'][0], K['ch'][1] + 52), 3), (P(-150, 320), 4), ((K['lgnL'][0] - 52, K['lgnL'][1]), 5), (P(-330, 560), 6), (P(-150, 880), 7)]:
            f.step(x, y, n)
        column(f, 40, 300, 100, [
            ('1 Retina: nasal half and temporal half', '1 视网膜：鼻侧半和颞侧半', None),
            ('2 Optic nerve (CN II)', '2 视神经（CN II）', None),
            ('3 Optic chiasm: nasal fibres cross', '3 视交叉：鼻侧纤维交叉', None),
            ('4 Optic tract', '4 视束', None),
            ('5 Lateral geniculate nucleus', '5 外侧膝状体', None),
            ('6 Optic radiation', '6 视辐射', None),
            ('7 Primary visual cortex', '7 初级视皮质', None),
        ], 'start', 15)
        column(f, 1340, 330, 110, [
            ('Left eye', '左眼', None),
        ], 'start', 15) if False else None
        f.bi(K['eyeL'][0], K['eyeL'][1] - 100, 'Left eye', '左眼', 14, INK, 'middle', '700'); f.bi(K['eyeR'][0], K['eyeR'][1] - 100, 'Right eye', '右眼', 14, INK, 'middle', '700')
        column(f, 1360, 560, 110, [
            ('Meyer loop: upper quadrant of the opposite field', '迈耶袢：对侧上象限视野', P(395, 520)),
            ('Upper bundle: lower quadrant of the opposite field', '上束：对侧下象限视野', P(190, 800)),
            ('Calcarine sulcus of the occipital lobe', '枕叶距状沟', P(110, 1158 - 300)),
        ], 'start', 14)
        label(f, 1360, 330, 'Right half of the brain carries the left visual field', '右侧大脑携带左侧视野', shade(LF), 'start', 14)
        label(f, 1360, 410, 'Left half of the brain carries the right visual field', '左侧大脑携带右侧视野', shade(RF), 'start', 14)
        f.bi(875, 1240, 'Back of the head', '头后方', 13, ZH, 'middle', '600'); f.bi(875, 215, 'Front of the head', '头前方', 13, ZH, 'middle', '600')
        f.save('视觉通路')

    @fig('11')
    def fields():
        f = Fig('11', 1750, 1200, 'Visual field defects by lesion site', '按病变部位区分的视野缺损')
        K = pathway(f, 520, 250, 0.92, 5); P = K['P']
        lesions = [('A', P(-175, 105), 60), ('B', P(0, 210), 0), ('C', P(118, 318), 40), ('D', P(395, 470), 70), ('E', P(110, 790), 20)]
        for code, (x, y), rot in lesions:
            f.raw(f'<rect x="{x - 34}" y="{y - 5}" width="68" height="10" rx="3" fill="#1f1f1f" transform="rotate({rot} {x} {y})"/>')
            tag(f, x + 40, y - 26, code, '#1f1f1f', 14)
        f.bi(K['eyeL'][0], K['eyeL'][1] - 80, 'Left eye', '左眼', 14, INK, 'middle', '700'); f.bi(K['eyeR'][0], K['eyeR'][1] - 80, 'Right eye', '右眼', 14, INK, 'middle', '700')
        x0 = 1040
        f.bi(x0 + 60, 170, 'Left eye', '左眼', 13, ZH, 'middle', '600'); f.bi(x0 + 170, 170, 'Right eye', '右眼', 13, ZH, 'middle', '600')
        rows = [
            ('A', ('ALL',), (), 'A Left optic nerve: loss in the left eye only', 'A 左侧视神经：只有左眼缺损'),
            ('B', ('UL', 'LL'), ('UR', 'LR'), 'B Optic chiasm: bitemporal hemianopia', 'B 视交叉：双颞侧偏盲'),
            ('C', ('UL', 'LL'), ('UL', 'LL'), 'C Right optic tract: left homonymous hemianopia', 'C 右侧视束：左侧同向偏盲'),
            ('D', ('UL',), ('UL',), 'D Right Meyer loop: left upper quadrant loss', 'D 右侧迈耶袢：左上象限缺损'),
            ('E', ('UL', 'LL'), ('UL', 'LL'), 'E Right visual cortex: left homonymous hemianopia', 'E 右侧视皮质：左侧同向偏盲'),
        ]
        for i, (code, le, re_, en, zh) in enumerate(rows):
            y = 280 + i * 165
            tag(f, x0 - 20, y, code, '#1f1f1f', 15)
            field(f, x0 + 60, y, 46, le); field(f, x0 + 170, y, 46, re_)
            label(f, x0 + 245, y - 8, en, zh, INK, 'start', 14)
        note(f, 1040, 1085, ['Fields are drawn as the patient sees them; black marks the part that is lost.', 'The optic nerve lesion is drawn as complete; a partial lesion often gives a central scotoma.'],
             ['视野按病人所见画出，黑色表示缺损的部分。', '视神经病变按完全损伤画出；部分损伤常表现为中心暗点。'])
        f.save('视野缺损与病变部位')

    @fig('06')
    def light_reflex():
        f = Fig('06', 1500, 1120, 'Pupillary light reflex: light in the left eye constricts both pupils', '瞳孔对光反射：光照左眼，两侧瞳孔都缩小')
        eL, eR = (480, 300), (1020, 300)
        shape(f, [(560, 640), (940, 640), (980, 900), (750, 960), (520, 900)], BRAIN_E, BRAIN, 1.8)
        f.bi(750, 930, 'Midbrain', '中脑', 14, ZH, 'middle', '700')
        for (x, y) in (eL, eR):
            f.raw(f'<circle cx="{x}" cy="{y}" r="74" fill="#fbfaf6" stroke="{BONE_E}" stroke-width="1.8"/><path d="M{x - 30},{y - 66} q30,-22 60,0" fill="{FLUID}" stroke="#3d6b82" stroke-width="1.6"/>')
            f.raw(f'<path d="M{x - 34},{y - 56} L{x - 9},{y - 56} M{x + 9},{y - 56} L{x + 34},{y - 56}" stroke="#6b4a2f" stroke-width="9" stroke-linecap="round"/>')
        # light
        for dx in (-26, 0, 26): arrow(f, [(eL[0] + dx * 2.2, 140), (eL[0] + dx * 0.4, 222)], '#d9a400', 3)
        f.bi(eL[0], 118, 'Light', '光', 15, '#a87f00', 'middle', '700')
        ptL, ptR, ewL, ewR = (660, 700), (840, 700), (680, 830), (820, 830)
        # afferent (gold): left optic nerve, chiasm, both tracts to both pretectal nuclei
        cord(f, [(eL[0] + 10, eL[1] + 72), (640, 470), (750, 530)], NERVE, 6)
        cord(f, [(750, 530), (700, 610), ptL], NERVE, 5); cord(f, [(750, 530), (800, 610), ptR], NERVE, 5)
        cord(f, [(eR[0] - 10, eR[1] + 72), (860, 470), (750, 530)], NERVE, 6, op=0.3)
        # pretectal → both EW
        for a, b in ((ptL, ewL), (ptL, ewR), (ptR, ewR), (ptR, ewL)): arrow(f, [a, b], shade(NERVE), 2.4, head=10, smooth=False)
        # efferent (blue): EW → CN III → ciliary ganglion → short ciliary nerves → sphincter
        for ew, e, s in ((ewL, eL, -1), (ewR, eR, 1)):
            cg = (e[0] + s * 110, e[1] + 150)
            cord(f, [ew, (ew[0] + s * 200, 800), (cg[0] + s * 60, 600), cg], PARA, 5)
            cord(f, [cg, (e[0] + s * 96, e[1] + 40), (e[0] + s * 40, e[1] - 50)], PARA, 4, dash='8 6')
            f.raw(f'<ellipse cx="{cg[0]}" cy="{cg[1]}" rx="20" ry="13" fill="{PARA}" stroke="{shade(PARA)}" stroke-width="1.6"/>')
        for p in (ptL, ptR): f.raw(f'<circle cx="{p[0]}" cy="{p[1]}" r="17" fill="{tint(NERVE, 0.2)}" stroke="{shade(NERVE)}" stroke-width="1.8"/>')
        for p in (ewL, ewR): f.raw(f'<circle cx="{p[0]}" cy="{p[1]}" r="17" fill="{tint(PARA, 0.3)}" stroke="{shade(PARA)}" stroke-width="1.8"/>')
        f.bi(eL[0] - 120, eL[1] - 20, 'Left eye', '左眼', 14, INK, 'end', '700'); f.bi(eR[0] + 120, eR[1] - 20, 'Right eye', '右眼', 14, INK, 'start', '700')
        column(f, 40, 470, 96, [
            ('1 Optic nerve (CN II): afferent limb', '1 视神经（CN II）：传入支', (590, 430), shade(NERVE)),
            ('2 Optic chiasm and both optic tracts', '2 视交叉和两侧视束', (720, 580), shade(NERVE)),
            ('3 Pretectal nucleus', '3 顶盖前核', (ptL[0] - 14, ptL[1])),
            ('4 Edinger–Westphal nucleus, both sides', '4 动眼神经副核，两侧', (ewL[0] - 14, ewL[1]), shade(PARA)),
        ], 'start', 14)
        column(f, 1210, 520, 96, [
            ('7 Sphincter pupillae: both pupils constrict', '7 瞳孔括约肌：两侧瞳孔缩小', None, shade(PARA)),
            ('6 Ciliary ganglion and short ciliary nerves', '6 睫状神经节和睫状短神经', (1148, 456), shade(PARA)),
            ('5 Oculomotor nerve (CN III): efferent limb', '5 动眼神经（CN III）：传出支', (1040, 760), shade(PARA)),
        ], 'start', 14)
        f.raw(f'<path d="M60,1010 l60,0" stroke="{NERVE}" stroke-width="6"/><path d="M430,1010 l60,0" stroke="{PARA}" stroke-width="5"/><path d="M870,1010 l60,0" stroke="{PARA}" stroke-width="4" stroke-dasharray="8 6"/>')
        f.bi(130, 1014, 'Afferent fibres', '传入纤维', 13, shade(NERVE), 'start', '600'); f.bi(500, 1014, 'Preganglionic parasympathetic fibres', '副交感节前纤维', 13, shade(PARA), 'start', '600'); f.bi(940, 1014, 'Postganglionic fibres', '节后纤维', 13, shade(PARA), 'start', '600')
        f.save('瞳孔对光反射')

    @fig('07')
    def auditory():
        f = Fig('07', 1600, 1260, 'Auditory pathway from the right cochlea, seen from the front', '右耳蜗的听觉通路，前面观')
        cx = 800
        # cortex, thalamus, brainstem outline
        for s in (-1, 1):
            f.raw(f'<path d="{curve([(cx + s * 180, 250), (cx + s * 330, 200), (cx + s * 450, 260), (cx + s * 470, 360)])}" fill="none" stroke="{BRAIN_E}" stroke-width="26" stroke-linecap="round" opacity=".45"/>')
            f.raw(f'<ellipse cx="{cx + s * 150}" cy="420" rx="120" ry="62" fill="{BRAIN}" stroke="{BRAIN_E}" stroke-width="1.6"/>')
        shape(f, [(cx - 150, 500), (cx + 150, 500), (cx + 175, 800), (cx + 120, 1060), (cx - 120, 1060), (cx - 175, 800)], BRAIN_E, BRAIN, 1.8)
        for y, en, zh in [(560, 'Midbrain', '中脑'), (790, 'Pons', '脑桥'), (1010, 'Medulla', '延髓')]: f.bi(cx, y, en, zh, 13, ZH, 'middle', '600')
        for y in (660, 930): f.raw(f'<path d="M{cx - 170},{y} L{cx + 170},{y}" stroke="{BRAIN_E}" stroke-width="1" stroke-dasharray="5 6"/>')
        R, L = 1, -1  # patient's right is on the viewer's left in a front view
        def X(side, d): return cx - side * d
        coch = (X(R, 520), 980)
        a1 = {s: (X(s, 430), 300) for s in (R, L)}; mgb = {s: (X(s, 215), 440) for s in (R, L)}; ic = {s: (X(s, 70), 610) for s in (R, L)}
        soc = {s: (X(s, 70), 880) for s in (R, L)}; cn = (X(R, 190), 940)
        sp = [(coch[0] + (6 + 4.2 * t) * math.cos(t * 0.9), coch[1] + (6 + 4.2 * t) * math.sin(t * 0.9) * 0.85) for t in range(0, 19)]
        f.raw(f'<path d="{curve(sp)}" fill="none" stroke="#5f8fa8" stroke-width="13" stroke-linecap="round"/><path d="{curve(sp)}" fill="none" stroke="{FLUID}" stroke-width="8" stroke-linecap="round"/>')
        cord(f, [coch, (X(R, 380), 950), cn], NERVE, 7)
        cord(f, [cn, (X(R, 120), 905), soc[R]], NERVE, 4)                               # to same-side olive
        cord(f, [cn, (cx, 912), soc[L]], NERVE, 5)                                     # trapezoid body, crossing
        cord(f, [cn, (X(R, 150), 800), (X(R, 110), 700), ic[R]], NERVE, 4)                # uncrossed, in lateral lemniscus
        for s in (R, L):
            cord(f, [soc[s], (X(s, 105), 760), ic[s]], NERVE, 6)                         # lateral lemniscus
            cord(f, [ic[s], (X(s, 150), 520), mgb[s]], NERVE, 6)
            cord(f, [mgb[s], (X(s, 330), 380), a1[s]], NERVE, 6)
            for p, r_ in ((soc[s], 15), (ic[s], 18), (mgb[s], 20)): f.raw(f'<circle cx="{p[0]}" cy="{p[1]}" r="{r_}" fill="{tint(NERVE, 0.25)}" stroke="{shade(NERVE)}" stroke-width="1.8"/>')
            f.raw(f'<ellipse cx="{a1[s][0]}" cy="{a1[s][1]}" rx="34" ry="20" fill="{NERVE}" stroke="{shade(NERVE)}" stroke-width="1.8"/>')
        f.raw(f'<ellipse cx="{cn[0]}" cy="{cn[1]}" rx="24" ry="17" fill="{tint(NERVE, 0.25)}" stroke="{shade(NERVE)}" stroke-width="1.8"/>')
        f.bi(X(R, 600), 200, 'Right side', '右侧', 15, INK, 'middle', '700'); f.bi(X(L, 600), 200, 'Left side', '左侧', 15, INK, 'middle', '700')
        column(f, 40, 420, 96, [
            ('7 Primary auditory cortex, superior temporal gyrus', '7 初级听皮质，颞上回', a1[R]),
            ('6 Medial geniculate body', '6 内侧膝状体', mgb[R]),
            ('5 Inferior colliculus', '5 下丘', ic[R]),
            ('4 Lateral lemniscus', '4 外侧丘系', (X(R, 104), 760)),
            ('2 Cochlear nuclei, dorsal and ventral', '2 蜗神经核（背侧核和腹侧核）', cn),
        ], 'start', 14)
        label(f, 40, 1060, '1 Cochlea, spiral ganglion and cochlear nerve (CN VIII)', '1 耳蜗、螺旋神经节和蜗神经（CN VIII）', shade(NERVE), 'start', 14, to=(X(R, 400), 958))
        column(f, 1130, 640, 110, [
            ('Both sides carry signals from the right ear above this level', '这一平面以上，两侧都携带右耳的信号', (X(L, 106), 760)),
            ('3 Superior olivary nucleus', '3 上橄榄核', soc[L]),
            ('Trapezoid body: crossing fibres', '斜方体：交叉纤维', (cx + 20, 908)),
        ], 'start', 14)
        f.save('听觉通路')

    @fig('08')
    def autonomic():
        f = Fig('08', 1800, 1400, 'Autonomic outflow: sympathetic (T1–L2) and parasympathetic (cranial nerves and S2–S4)', '自主神经的传出：交感（T1–L2）和副交感（脑神经和 S2–S4）')
        cx = 900
        # brainstem and cord
        shape(f, [(cx - 46, 190), (cx + 46, 190), (cx + 40, 330), (cx - 40, 330)], BRAIN_E, BRAIN, 1.8, smooth=False)
        f.raw(f'<rect x="{cx - 22}" y="330" width="44" height="900" rx="10" fill="#f6efe2" stroke="{BRAIN_E}" stroke-width="1.8"/>')
        f.raw(f'<rect x="{cx - 22}" y="470" width="44" height="400" fill="{tint(SYM, 0.55)}" stroke="{SYM}" stroke-width="1.6"/><rect x="{cx - 22}" y="1100" width="44" height="80" fill="{tint(PARA, 0.5)}" stroke="{PARA}" stroke-width="1.6"/>')
        f.raw(f'<rect x="{cx - 40}" y="215" width="80" height="100" rx="8" fill="{tint(PARA, 0.5)}" stroke="{PARA}" stroke-width="1.6"/>')
        f.bi(cx, 160, 'Brainstem', '脑干', 14, INK, 'middle', '700')
        for y, t in [(482, 'T1'), (862, 'L2'), (1112, 'S2'), (1172, 'S4')]: f.text(cx, y + 5, t, 13, INK, 'middle', '700')
        f.bi(cx, 1262, 'Spinal cord segments', '脊髓节段', 13, ZH, 'middle', '600')
        # ---- sympathetic (left)
        tx = 720
        f.raw(f'<path d="M{tx},300 L{tx},1230" stroke="{shade(SYM)}" stroke-width="5" stroke-linecap="round" opacity=".8"/>')
        gang = [300, 372, 430] + list(range(490, 1231, 62))
        for y in gang: f.raw(f'<ellipse cx="{tx}" cy="{y}" rx="{13 if y > 300 else 16}" ry="{9 if y > 300 else 22}" fill="{tint(SYM, 0.35)}" stroke="{shade(SYM)}" stroke-width="1.5"/>')
        for y in range(490, 870, 62): f.raw(f'<path d="M{cx - 22},{y} L{tx + 13},{y}" stroke="{SYM}" stroke-width="3"/>')
        organsL = [(250, 'Eye: dilator pupillae, superior tarsal muscle', '眼：瞳孔开大肌、上睑板肌'), (350, 'Glands and vessels of the head', '头部的腺体和血管'), (480, 'Heart and lungs', '心和肺'),
                   (640, 'Stomach, liver, small intestine', '胃、肝、小肠'), (760, 'Adrenal medulla (no ganglion)', '肾上腺髓质（不经神经节）'), (880, 'Kidney, colon', '肾、结肠'),
                   (1010, 'Bladder, genital organs', '膀胱、生殖器官'), (1150, 'Skin and vessels of trunk and limbs', '躯干和四肢的皮肤与血管')]
        ox = 60
        for y, en, zh in organsL:
            f.box(ox, y - 28, 380, 58, shade(SYM), '#fffaf6', sw=1.3); f.bi(ox + 14, y - 4, en, zh, 13, INK, 'start', '600'); TEXTS.setdefault('08', []).append((en, zh))
        pv = [(560, 640, 'Celiac ganglion', '腹腔神经节'), (560, 880, 'Superior mesenteric ganglion', '肠系膜上神经节'), (560, 1010, 'Inferior mesenteric ganglion', '肠系膜下神经节')]
        # head and thorax: postganglionic from cervical ganglia
        for y0, yo in ((300, 250), (300, 350), (430, 480)): cord(f, [(tx - 14, y0), (560, (y0 + yo) / 2), (ox + 380, yo)], SYM, 3, dash='8 6')
        # splanchnic nerves (preganglionic) to prevertebral ganglia, then postganglionic
        for (gx, gy, en, zh), ys in zip(pv, (614, 738, 862)):
            cord(f, [(tx - 12, ys), (640, (ys + gy) / 2), (gx + 16, gy)], SYM, 3.5)
            cord(f, [(gx - 16, gy), (500, gy), (ox + 380, gy)], SYM, 3, dash='8 6')
            f.raw(f'<ellipse cx="{gx}" cy="{gy}" rx="18" ry="12" fill="{SYM}" stroke="{shade(SYM)}" stroke-width="1.5"/>')
        cord(f, [(tx - 12, 676), (600, 740), (ox + 380, 760)], SYM, 3.5)                      # adrenal: preganglionic all the way
        cord(f, [(tx - 12, 1176), (600, 1170), (ox + 380, 1150)], SYM, 3, dash='8 6')        # grey rami to body wall
        label(f, 470, 180, 'Superior cervical ganglion', '颈上神经节', shade(SYM), 'start', 14, to=(tx - 4, 290))
        label(f, 690, 1258, 'Sympathetic trunk', '交感干', shade(SYM), 'end', 14, to=(tx - 2, 1212))
        label(f, 460, 560, 'Greater splanchnic nerve', '内脏大神经', shade(SYM), 'start', 13, to=(655, 624))
        for gx, gy, en, zh in pv: f.bi(gx + 4, gy + 36, en, zh, 12, shade(SYM), 'middle', '600'); TEXTS.setdefault('08', []).append((en, zh))
        f.bi(250, 180, 'Sympathetic', '交感', 18, shade(SYM), 'middle', '700')
        # ---- parasympathetic (right)
        ox2 = 1360
        organsR = [(250, 'Eye: sphincter pupillae, ciliary muscle', '眼：瞳孔括约肌、睫状肌'), (350, 'Lacrimal, nasal and salivary glands', '泪腺、鼻腺和唾液腺'), (480, 'Heart and lungs', '心和肺'),
                   (640, 'Stomach, liver, small intestine', '胃、肝、小肠'), (800, 'Colon as far as the transverse colon', '结肠，至横结肠'), (1010, 'Descending and sigmoid colon, rectum', '降结肠、乙状结肠、直肠'), (1150, 'Bladder, erectile tissue', '膀胱、勃起组织')]
        for y, en, zh in organsR:
            f.box(ox2, y - 28, 380, 58, shade(PARA), '#f7faff', sw=1.3); f.bi(ox2 + 14, y - 4, en, zh, 13, INK, 'start', '600'); TEXTS.setdefault('08', []).append((en, zh))
        # CN III
        for y0, yo, gx, name in ((232, 250, 1250, 'CN III'), (262, 350, 1250, 'CN VII, IX')):
            cord(f, [(cx + 40, y0), (1100, yo - 6), (gx - 12, yo)], PARA, 3.5); cord(f, [(gx + 12, yo), (ox2, yo)], PARA, 3, dash='8 6')
            f.raw(f'<ellipse cx="{gx}" cy="{yo}" rx="14" ry="10" fill="{PARA}" stroke="{shade(PARA)}" stroke-width="1.5"/>')
            f.text(1090, yo - 24, name, 13, shade(PARA), 'middle', '700')
        # vagus
        cord(f, [(cx + 40, 298), (1080, 360), (1150, 480), (1160, 640), (1160, 800)], PARA, 5)
        for yo in (480, 640, 800):
            cord(f, [(1156, yo - 6), (1250, yo), (ox2 - 22, yo)], PARA, 3.5); f.raw(f'<circle cx="{ox2 - 14}" cy="{yo}" r="8" fill="{PARA}" stroke="{shade(PARA)}" stroke-width="1.5"/>')
        label(f, 1180, 560, 'Vagus nerve (CN X)', '迷走神经（CN X）', shade(PARA), 'start', 13)
        # pelvic splanchnic
        for yo in (1010, 1150):
            cord(f, [(cx + 22, 1140), (1100, (1140 + yo) / 2), (ox2 - 22, yo)], PARA, 3.5); f.raw(f'<circle cx="{ox2 - 14}" cy="{yo}" r="8" fill="{PARA}" stroke="{shade(PARA)}" stroke-width="1.5"/>')
        label(f, 1010, 1240, 'Pelvic splanchnic nerves (S2–S4)', '盆内脏神经（S2–S4）', shade(PARA), 'start', 13, to=(1090, 1118))
        label(f, 1010, 180, 'Ciliary, pterygopalatine, submandibular and otic ganglia', '睫状、翼腭、下颌下和耳神经节', shade(PARA), 'start', 13, to=(1250, 242))
        f.bi(1560, 180, 'Parasympathetic', '副交感', 18, shade(PARA), 'middle', '700')
        f.raw(f'<path d="M60,1310 l60,0" stroke="{INK}" stroke-width="4"/><path d="M400,1310 l60,0" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>')
        f.bi(130, 1314, 'Preganglionic fibre', '节前纤维', 13, INK, 'start', '600'); f.bi(470, 1314, 'Postganglionic fibre', '节后纤维', 13, INK, 'start', '600')
        f.save('自主神经的传出')
