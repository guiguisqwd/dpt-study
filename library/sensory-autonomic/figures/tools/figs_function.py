"""Figures 09, 10, 12, 13: vestibulo-ocular reflex arc, eye-muscle actions, autonomic dysreflexia, acupoints around the eye and ear."""
import importlib.util
from sensfig import *  # noqa: F401,F403

_spec = importlib.util.spec_from_file_location('tmjfig_for_sens', ROOT / 'library' / 'tmj' / 'figures' / 'tools' / 'tmjfig.py')
tmjfig = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(tmjfig)

OFF = '#b9b2a3'  # resting muscle or silent pathway


def register(fig):

    @fig('09')
    def vor():
        f = Fig('09', 1700, 1180, 'Vestibulo-ocular reflex: the head turns right, both eyes turn left', '前庭眼反射：头向右转，两眼向左转')
        ox = 50
        def X(x): return x + ox
        f.raw(f'<ellipse cx="{X(800)}" cy="650" rx="430" ry="455" fill="{SKIN_F}" stroke="{SKIN}" stroke-width="1.6"/>')
        f.raw(f'<path d="M{X(770)},197 L{X(800)},160 L{X(830)},197" fill="{SKIN_F}" stroke="{SKIN}" stroke-width="1.6"/>')
        f.bi(X(800), 130, 'Front of the head, seen from above', '头前方（上面观）', 13, ZH, 'middle', '600')
        shape(f, [(X(680), 560), (X(800), 530), (X(920), 560), (X(940), 760), (X(900), 960), (X(800), 990), (X(700), 960), (X(660), 760)], BRAIN_E, BRAIN, 1.5)
        f.bi(X(800), 940, 'Brainstem', '脑干', 13, ZH, 'middle', '600')
        eyes = {'L': (X(600), 340), 'R': (X(1000), 340)}
        LRc, MRc = COLOR['lateral-rectus'], COLOR['medial-rectus']
        ends = {}
        for side, (cx, cy) in eyes.items():
            lat = -1 if side == 'L' else 1
            for kind, sg in (('LR', lat), ('MR', -lat)):
                on = (side, kind) in (('L', 'LR'), ('R', 'MR'))
                col = (LRc if kind == 'LR' else MRc) if on else OFF
                pts = [(cx + sg * 22, cy + 128), (cx + sg * 62, cy + 70), (cx + sg * 66, cy + 5)]
                band(f, pts, col, 20 if on else 14, 0.9 if on else 0.5)
                ends[side + kind] = pts[0]
            f.raw(f'<circle cx="{cx}" cy="{cy}" r="62" fill="#fffdf8" stroke="{INK}" stroke-width="1.5"/>')
            c = pol(cx, cy, 58, -118)
            f.raw(f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="22" ry="9" transform="rotate(-28 {c[0]:.1f} {c[1]:.1f})" fill="{FLUID}" stroke="#3d6b82" stroke-width="1.4"/>')
            arrow(f, [(cx + 44, cy - 92), (cx - 44, cy - 92)], '#2f6b3a', 3)
        f.bi(X(800), 244, 'Eyes turn left', '两眼向左转', 14, '#2f6b3a', 'middle', '700')
        arrow(f, ring(X(800), 650, 500, -62, -30, 12), shade(GOLD), 4, head=16)
        f.bi(X(1250), 300, 'Head turns right', '头向右转', 14, shade(GOLD), 'start', '700')
        # canals
        canal = {'L': (X(470), 800), 'R': (X(1130), 800)}
        for side, (cx, cy) in canal.items():
            on = side == 'R'
            f.raw(f'<circle cx="{cx}" cy="{cy}" r="42" fill="none" stroke="{"#5f8fa8" if on else OFF}" stroke-width="13"/><circle cx="{cx}" cy="{cy}" r="42" fill="none" stroke="{FLUID}" stroke-width="8"/>')
            f.text(cx, cy + 9, '+' if on else '−', 26, shade(SYM) if on else '#6b6b6b', 'middle', '700')
        # nuclei
        N = {'3L': (X(760), 600), '3R': (X(840), 600), '6L': (X(750), 740), '6R': (X(850), 740), 'VL': (X(705), 860), 'VR': (X(895), 860)}
        cord(f, [(canal['L'][0] + 44, 810), (X(600), 850), N['VL']], OFF, 3, op=0.7)
        cord(f, [(canal['R'][0] - 44, 810), (X(1000), 850), N['VR']], NERVE, 6)                       # 1 vestibular nerve
        cord(f, [N['VR'], (X(830), 800), N['6L']], NERVE, 5)                                          # 2 crossing to the left abducens nucleus
        cord(f, [N['VR'], (X(880), 800), N['6R']], '#6b6b6b', 2.5, dash='6 6')                        # inhibition, same side
        cord(f, [N['6L'], (X(640), 660), (X(575), 540), ends['LLR']], LRc, 5)                         # 3 abducens nerve
        cord(f, [N['6L'], (X(790), 670), N['3R']], NERVE, 4)                                          # MLF
        cord(f, [N['3R'], (X(900), 540), ends['RMR']], MRc, 5)                                        # oculomotor nerve
        for k, p in N.items():
            on = k in ('VR', '6L', '3R')
            f.raw(f'<circle cx="{p[0]}" cy="{p[1]}" r="{17 if k[0] == "V" else 14}" fill="{tint(NERVE, 0.25) if on else "#e4dfd3"}" stroke="{shade(NERVE) if on else "#8d8069"}" stroke-width="1.6"/>')
        f.text(N['6R'][0] + 22, N['6R'][1] + 6, '−', 22, '#6b6b6b', 'start', '700')
        f.step(X(1010), 880, 1); f.step(X(812), 818, 2); f.step(X(600), 610, 3); f.step(X(935), 520, 3)
        column(f, 40, 300, 96, [
            ('Left lateral rectus contracts', '左眼外直肌收缩', (eyes['L'][0] - 66, 350), shade(LRc)),
            ('Abducens nerve (CN VI)', '展神经（CN VI）', (X(606), 600), shade(LRc)),
            ('Left abducens nucleus', '左侧展神经核', (N['6L'][0] - 12, N['6L'][1])),
            ('Left lateral semicircular canal: inhibited', '左侧外半规管：抑制', (canal['L'][0] - 46, 800)),
        ], 'start', 14)
        column(f, 1345, 420, 88, [
            ('Right medial rectus contracts', '右眼内直肌收缩', (eyes['R'][0] - 60, 360), shade(MRc)),
            ('Oculomotor nerve (CN III)', '动眼神经（CN III）', (X(912), 520), shade(MRc)),
            ('Right oculomotor nucleus', '右侧动眼神经核', (N['3R'][0] + 12, N['3R'][1])),
            ('Medial longitudinal fasciculus', '内侧纵束', (X(797), 668)),
            ('Right vestibular nuclei', '右侧前庭核', (N['VR'][0] + 14, N['VR'][1])),
            ('Right vestibular nerve: fires faster', '右侧前庭神经：放电增快', (X(1040), 846), shade(NERVE)),
            ('Right lateral semicircular canal: excited', '右侧外半规管：兴奋', (canal['R'][0] + 46, 800)),
        ], 'start', 14)
        f.raw(f'<path d="M60,1090 l60,0" stroke="{NERVE}" stroke-width="6"/><path d="M560,1090 l60,0" stroke="#6b6b6b" stroke-width="3" stroke-dasharray="6 6"/>')
        label(f, 130, 1094, 'Excited pathway, three neurons', '兴奋的通路，三级神经元', shade(NERVE), 'start', 13)
        label(f, 630, 1094, 'Inhibition of the abducens nucleus of the same side', '对同侧展神经核的抑制', '#555', 'start', 13)
        f.save('前庭眼反射的三级神经元')

    @fig('10')
    def actions():
        f = Fig('10', 1700, 1060, 'Actions of the muscles of the right eye, seen from the front', '右眼各肌的动作，前面观')
        cx, cy = 430, 470
        f.bi(cx, 150, 'Pull on the cornea when the eye looks straight ahead', '平视时各肌把角膜拉向哪里', 16, INK, 'middle', '700')
        f.raw(f'<path d="M{cx - 150},{cy} Q{cx},{cy - 120} {cx + 150},{cy} Q{cx},{cy + 110} {cx - 150},{cy}Z" fill="#fffdf8" stroke="{INK}" stroke-width="1.6"/>')
        f.raw(f'<circle cx="{cx}" cy="{cy}" r="52" fill="#b7c9d6" stroke="#3d6b82" stroke-width="1.6"/><circle cx="{cx}" cy="{cy}" r="20" fill="{INK}"/>')
        f.bi(cx + 330, cy - 6, 'Nose (medial)', '鼻侧（内侧）', 13, ZH, 'middle', '600'); f.bi(cx - 330, cy - 6, 'Lateral', '外侧', 13, ZH, 'middle', '600')
        dirs = {'superior-rectus': (-90 + 24, 230), 'inferior-rectus': (90 - 24, 230), 'inferior-oblique': (-90 - 40, 230), 'superior-oblique': (90 + 40, 230),
                'medial-rectus': (0, 230), 'lateral-rectus': (180, 230)}
        for mid, (a, r) in dirs.items():
            col = COLOR[mid]
            arrow(f, [pol(cx, cy, 62, a), pol(cx, cy, r, a)], col, 5, head=17)
            t = pol(cx, cy, r + 28, a); tag(f, t[0], t[1], LETTER[mid], col, 14)
        rows = [('superior-rectus', 'elevation, adduction, medial rotation', '上转、内收、内旋'), ('inferior-rectus', 'depression, adduction, lateral rotation', '下转、内收、外旋'),
                ('medial-rectus', 'adduction', '内收'), ('lateral-rectus', 'abduction', '外展'),
                ('superior-oblique', 'medial rotation, depression, abduction', '内旋、下转、外展'), ('inferior-oblique', 'lateral rotation, elevation, abduction', '外旋、上转、外展')]
        for k, (mid, en, zh) in enumerate(rows):
            x, y = 60 + (k % 2) * 420, 800 + (k // 2) * 62
            tag(f, x + 12, y - 5, LETTER[mid], COLOR[mid], 13)
            label(f, x + 32, y, NAMES[mid]['en'] + ': ' + en, NAMES[mid]['zh'] + '：' + zh, shade(COLOR[mid]), 'start', 13)
        # H test
        hx, hy, dx, dy = 1270, 470, 210, 190
        f.bi(hx, 150, 'H test: the gaze position that isolates each muscle', 'H 形检查：单独检查每块肌肉的注视位置', 16, INK, 'middle', '700')
        f.raw(f'<path d="M{hx - dx},{hy - dy} L{hx - dx},{hy + dy} M{hx + dx},{hy - dy} L{hx + dx},{hy + dy} M{hx - dx},{hy} L{hx + dx},{hy}" fill="none" stroke="#6b6b6b" stroke-width="3" stroke-linecap="round"/>')
        f.raw(f'<circle cx="{hx}" cy="{hy}" r="9" fill="{INK}"/>')
        spots = [('superior-rectus', -dx, -dy), ('inferior-rectus', -dx, dy), ('lateral-rectus', -dx, 0), ('inferior-oblique', dx, -dy), ('superior-oblique', dx, dy), ('medial-rectus', dx, 0)]
        for mid, ax, ay in spots:
            x, y = hx + ax, hy + ay
            tag(f, x, y, LETTER[mid], COLOR[mid], 17)
            f.bi(x + (-28 if ax < 0 else 28), y - 2 + (0 if ay == 0 else (-30 if ay < 0 else 34)) * 0, NAMES[mid]['en'], NAMES[mid]['zh'], 13, shade(COLOR[mid]), 'end' if ax < 0 else 'start', '700')
        f.bi(hx - dx, hy + dy + 70, 'Eye abducted (looking out)', '眼球外展（向外看）', 13, ZH, 'middle', '600')
        f.bi(hx + dx, hy + dy + 70, 'Eye adducted (looking toward the nose)', '眼球内收（向鼻侧看）', 13, ZH, 'middle', '600')
        f.bi(hx, hy - 34, 'Straight ahead', '平视', 12, ZH, 'middle', '600')
        note(f, 900, 820, ['With the eye abducted, the superior and inferior rectus act as a pure elevator and depressor.',
                           'With the eye adducted, the inferior and superior oblique act as a pure elevator and depressor.'],
             ['眼球外展时，上直肌和下直肌分别是单纯的上转肌和下转肌。', '眼球内收时，下斜肌和上斜肌分别是单纯的上转肌和下转肌。'], INK, 13)
        for en, zh in [('Pull on the cornea when the eye looks straight ahead', '平视时各肌把角膜拉向哪里'), ('H test: the gaze position that isolates each muscle', 'H 形检查：单独检查每块肌肉的注视位置'),
                       ('Eye abducted (looking out)', '眼球外展（向外看）'), ('Eye adducted (looking toward the nose)', '眼球内收（向鼻侧看）')]:
            TEXTS.setdefault('10', []).append((en, zh))
        f.save('眼外肌的动作')

    @fig('12')
    def dysreflexia():
        f = Fig('12', 1700, 1240, 'Autonomic dysreflexia after a spinal cord injury at or above T6', 'T6 或以上脊髓损伤后的自主神经反射异常')
        cx = 850
        # brainstem and cord
        shape(f, [(cx - 70, 170), (cx + 70, 170), (cx + 56, 300), (cx - 56, 300)], BRAIN_E, BRAIN, 1.5, smooth=False)
        f.bi(cx, 232, 'Brainstem', '脑干', 13, INK, 'middle', '700')
        f.raw(f'<rect x="{cx - 22}" y="300" width="44" height="800" rx="12" fill="#f7efe2" stroke="{BRAIN_E}" stroke-width="1.5"/>')
        f.raw(f'<rect x="{cx - 22}" y="560" width="44" height="420" fill="{tint(SYM, 0.5)}" stroke="{SYM}" stroke-width="1.5"/>')
        f.raw(f'<path d="M{cx - 60},528 L{cx + 60},552 M{cx - 60},552 L{cx + 60},528" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
        label(f, cx + 90, 536, 'Spinal cord injury at or above T6', 'T6 或以上的脊髓损伤', INK, 'start', 15)
        f.bi(cx, 1140, 'Spinal cord', '脊髓', 13, ZH, 'middle', '600')
        W = 440
        # 1 stimulus
        y1 = card(f, 60, 930, W, 'Most often a full bladder, next a loaded bowel. The signal enters the cord below the injury.', '最常见是膀胱充盈，其次是粪便嵌塞。信号进入损伤平面以下的脊髓。',
                  shade(NERVE), 13, ('Noxious stimulus below the injury', '损伤平面以下的伤害性刺激'), num=1)
        arrow(f, [(60 + W + 8, 990), (cx - 30, 960)], NERVE, 5, head=16, smooth=False)
        # 2 discharge
        card(f, 60, 660, W, 'The cord below the injury fires without control from the brain.', '损伤平面以下的脊髓失去脑的控制而放电。',
             shade(SYM), 13, ('Mass sympathetic discharge', '交感神经大量放电'), num=2)
        f.leader(60 + W + 4, 720, cx - 24, 760, '#555')
        # 3 vasoconstriction
        card(f, 1200, 800, W, 'Blood pressure climbs. The skin below the injury is cool and pale.', '血压上升。损伤平面以下皮肤发凉、苍白。',
             shade(SYM), 13, ('Vessels below the injury constrict', '损伤平面以下的血管收缩'), num=3)
        arrow(f, [(cx + 26, 800), (1192, 850)], SYM, 5, head=16, smooth=False)
        # 4 baroreceptors
        card(f, 1200, 330, W, 'They report the high pressure to the brainstem.', '它们把血压升高报告给脑干。',
             shade(PARA), 13, ('Baroreceptors detect the rise', '压力感受器感知血压升高'), num=4)
        arrow(f, [(1420, 792), (1420, 470)], '#555', 4, head=15, smooth=False)
        arrow(f, [(1192, 370), (cx + 74, 250)], PARA, 4, head=15, smooth=False)
        # 5 vagus
        card(f, 60, 170, W, 'The pulse becomes slow, but the pressure stays high.', '心率减慢，但血压仍然很高。',
             shade(PARA), 13, ('Vagus nerve slows the heart', '迷走神经使心率减慢'), num=5)
        arrow(f, [(cx - 74, 236), (60 + W + 8, 226)], PARA, 4, head=15, smooth=False)
        # 6 blocked inhibition
        arrow(f, [(cx, 306), (cx, 508)], PARA, 4, dash='9 7', head=15, smooth=False)
        label(f, cx - 90, 420, 'Inhibiting signal cannot pass the injury', '抑制信号无法通过损伤平面', shade(PARA), 'end', 14, to=(cx - 4, 430))
        f.step(cx - 250, 372, 6, PARA) if False else None
        # above the injury
        card(f, 60, 470, W, 'Flushing, sweating and a pounding headache.', '面部潮红、出汗、搏动性头痛。', INK, 13, ('Above the injury', '损伤平面以上'))
        f.bi(cx, 1190, 'Sit the patient up, call for help, and look for the cause.', '让病人坐起，呼叫帮助，寻找诱因。', 14, shade(SYM), 'middle', '700')
        for en, zh in [('Noxious stimulus below the injury', '损伤平面以下的伤害性刺激'), ('Mass sympathetic discharge', '交感神经大量放电'), ('Vessels below the injury constrict', '损伤平面以下的血管收缩'),
                       ('Baroreceptors detect the rise', '压力感受器感知血压升高'), ('Vagus nerve slows the heart', '迷走神经使心率减慢'), ('Above the injury', '损伤平面以上')]:
            TEXTS.setdefault('12', []).append((en, zh))
        f.save('自主神经反射异常的机制')

    @fig('13')
    def acupoints():
        f = Fig('13', 1900, 1300, 'Acupoints around the eye and the ear', '眼周和耳周的穴位')
        f.bi(560, 130, 'Anterior view', '前面观', 16, INK, 'middle', '700'); f.bi(1400, 130, 'Right lateral view', '右侧面观', 16, INK, 'middle', '700')
        tmjfig.clip_begin(f, 190, 180, 740, 860)
        st = tmjfig.Stage(f, 'ant', 0.0, -1.60, 560, 600, 3800); A = st.L
        st.shape('skin', tmjfig.SKIN, tmjfig.SKIN_F, 1.5, rough=False); tmjfig.skull_ant(st, op=0.85)
        f.end()
        E = {'BL1': A(-0.0135, 1.5950), 'BL2': A(-0.0200, 1.6105), 'ST1': A(-0.0335, 1.5770), 'GB1': A(-0.0590, 1.5935)}
        point(f, *E['BL1'], 'BL1', dx=12, dy=5, anchor='start'); point(f, *E['BL2'], 'BL2', dx=10, dy=-8, anchor='start')
        point(f, *E['ST1'], 'ST1', dy=24); point(f, *E['GB1'], 'GB1', dx=-12, dy=5, anchor='end')
        column(f, 30, 330, 110, [
            ('Frontal notch', '额切迹', (E['BL2'][0] - 6, E['BL2'][1] - 4)),
            ('Lateral orbital margin', '眶外侧缘', A(-0.0525, 1.5935)),
            ('Infraorbital margin', '眶下缘', A(-0.040, 1.5765)),
        ], 'start', 14)
        tmjfig.clip_begin(f, 990, 180, 880, 800)
        s2 = tmjfig.Stage(f, 'lat', 0.025, -1.580, 1430, 580, 5600); L = s2.L
        tmjfig.skin_lat(s2); tmjfig.skull_lat(s2, op=0.6); tmjfig.ear_lat(s2, op=0.9, region=False)
        f.end()
        R = {'TE21': L(0.0015, 1.5845), 'SI19': L(0.0015, 1.5775), 'GB2': L(0.0015, 1.5705), 'TE17': L(-0.010, 1.556)}
        for code in ('TE21', 'SI19', 'GB2'): point(f, *R[code], code, dx=13, dy=5, anchor='start')
        point(f, *R['TE17'], 'TE17', dx=-13, dy=5, anchor='end')
        label(f, 1010, 1030, 'Mastoid process', '乳突', INK, 'start', 14, to=L(-0.021, 1.557))
        label(f, 1500, 1030, 'Condylar process of the mandible', '下颌骨髁突', INK, 'start', 14, to=L(0.011, 1.576))
        rows = [('BL1 Jingming: above and medial to the inner canthus', 'BL1 睛明：目内眦内上方'), ('BL2 Cuanzhu: medial end of the eyebrow, at the frontal notch', 'BL2 攒竹：眉头，额切迹处'),
                ('ST1 Chengqi: between the eyeball and the infraorbital margin', 'ST1 承泣：眼球与眶下缘之间'), ('GB1 Tongziliao: lateral to the outer canthus', 'GB1 瞳子髎：目外眦外侧'),
                ('TE21 Ermen: in front of the supratragic notch', 'TE21 耳门：耳屏上切迹前'), ('SI19 Tinggong: in front of the middle of the tragus', 'SI19 听宫：耳屏正中前'),
                ('GB2 Tinghui: in front of the intertragic notch', 'GB2 听会：耳屏间切迹前'), ('TE17 Yifeng: behind the ear lobe, in front of the mastoid process', 'TE17 翳风：耳垂后方，乳突前方')]
        for k, (en, zh) in enumerate(rows):
            label(f, 40 + (k % 4) * 465, 1110 + (k // 4) * 62, en, zh, '#a3271a', 'start', 13)
        note(f, 40, 1230, ['Positions are marked from the written standard locations on a schematic head; palpate the landmarks on a real person.'],
             ['位置按标准定位文字标在示意头部上；实际取穴要触摸骨性标志。'])
        f.save('眼周与耳周穴位')
