"""Figures 09–11: spinal reflex circuits, cord lesion patterns, Governor Vessel acupoints over the vertebral canal."""
from cordfig import *  # noqa: F401,F403

EXC, INH = GREEN, '#555555'


def muscle_box(f, x, y, w, h, en, zh, col, fill):
    f.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{col}" stroke-width="1.8"/>')
    f.bi(x + w / 2, y + h / 2 - 3, en, zh, 13, INK, 'middle', '700'); rec(f, en, zh)


def fig09():
    f = Fig('09', 1560, 1180, 'Spinal reflexes: the stretch reflex has one synapse; withdrawal and crossed extension use interneurons',
            '脊髓反射：牵张反射只有一个突触；屈肌退缩反射和对侧伸肌反射要经过中间神经元')
    # A: stretch reflex with reciprocal inhibition
    f.bi(400, 122, 'A. Stretch reflex (knee jerk) with reciprocal inhibition', 'A. 牵张反射（膝跳反射）与交互抑制', 15, INK, 'middle', '700')
    s = Section(f, 250, 420, 170, lateral_horn=False); s.draw()
    muscle_box(f, 560, 250, 200, 62, 'Quadriceps (stretched)', '股四头肌（被牵拉）', RED, '#f3c9c0')
    muscle_box(f, 560, 590, 200, 62, 'Hamstrings (antagonist)', '腘绳肌（拮抗肌）', BLUE, '#d5e0f0')
    # Ia afferent
    f.raw(f'<ellipse cx="500" cy="262" rx="20" ry="12" fill="#a9bfdf" stroke="{ASC}" stroke-width="1.8"/>')
    mn_q, mn_h, inter = s.P(0.36, 0.34), s.P(0.30, 0.52), s.P(0.20, 0.12)
    line(f, [(600, 268), (500, 262), s.P(0.95, -0.80), s.P(0.36, -0.72), s.P(0.26, -0.30), mn_q], ASC, 3.2)
    line(f, [s.P(0.26, -0.30), inter], ASC, 2.4, curve=False)
    synapse(f, *mn_q, RED, 8); synapse(f, *mn_h, BLUE, 8); synapse(f, *inter, INH, 6)
    line(f, [inter, s.P(0.22, 0.34), mn_h], INH, 2.4, dash='5 4')
    line(f, [mn_q, s.P(0.60, 0.70), s.P(1.30, 0.50), (560, 300)], RED, 3.2)
    line(f, [mn_h, s.P(0.50, 0.80), s.P(1.20, 0.86), (560, 610)], BLUE, 3.2, dash='7 5')
    f.step(476, 232, 1); f.step(s.P(0.62, -0.92)[0], s.P(0.62, -0.92)[1], 2); f.step(mn_q[0] + 30, mn_q[1] - 6, 3); f.step(470, 420, 4); f.step(inter[0] - 26, inter[1], 5); f.step(470, 600, 6)
    step_cards(f, 40, 700, [
        ('A tap on the patellar tendon stretches the quadriceps and its muscle spindles.', '叩击髌腱，牵拉股四头肌及其肌梭。'),
        ('The Ia afferent (cell body in the dorsal root ganglion) enters through the dorsal root.', 'Ia 传入纤维（胞体在背根神经节）经后根进入脊髓。'),
        ('It synapses directly on the alpha motor neuron of the same muscle: one synapse.', '它直接与同一块肌肉的 α 运动神经元形成突触：只有一个突触。'),
        ('The motor neuron fires and the quadriceps contracts.', '运动神经元兴奋，股四头肌收缩。'),
        ('A branch of the Ia fibre excites an inhibitory interneuron.', 'Ia 纤维的一个分支兴奋抑制性中间神经元。'),
        ('The interneuron inhibits the motor neuron of the hamstrings, so the antagonist relaxes.', '中间神经元抑制腘绳肌的运动神经元，拮抗肌放松。'),
    ], 720, size=12)
    # B: withdrawal and crossed extension
    f.bi(1180, 122, 'B. Flexor withdrawal and crossed extension', 'B. 屈肌退缩反射与对侧伸肌反射', 15, INK, 'middle', '700')
    t = Section(f, 1180, 420, 170, lateral_horn=False); t.draw()
    f.bi(880, 196, 'Stimulated leg', '受刺激一侧下肢', 13, INK, 'middle', '700'); f.bi(1480, 196, 'Opposite leg', '对侧下肢', 13, INK, 'middle', '700')
    muscle_box(f, 800, 560, 170, 56, 'Flexors: contract', '屈肌：收缩', EXC, '#dcebd8')
    muscle_box(f, 800, 640, 170, 56, 'Extensors: relax', '伸肌：放松', INH, '#ececec')
    muscle_box(f, 1390, 560, 160, 56, 'Extensors: contract', '伸肌：收缩', EXC, '#dcebd8')
    muscle_box(f, 1390, 640, 160, 56, 'Flexors: relax', '屈肌：放松', INH, '#ececec')
    f.raw(f'<path d="M838,262 l14,-26 l14,26 z" fill="{POINT}" stroke="#fff" stroke-width="1.5"/>')
    label(f, 800, 300, 'Painful stimulus', '伤害性刺激', '#a3271a', 'start', 13)
    i1, i2 = t.P(-0.26, -0.22), t.P(-0.12, 0.02)
    line(f, [(852, 250), (930, 236), t.P(-0.95, -0.80), t.P(-0.36, -0.72), i1], ASC, 3.2)
    synapse(f, *i1, EXC, 6)
    mf, me = t.P(-0.40, 0.36), t.P(-0.28, 0.52)          # same side: flexor and extensor motor neurons
    cf, ce = t.P(0.28, 0.52), t.P(0.40, 0.36)            # opposite side: flexor and extensor motor neurons
    line(f, [i1, mf], EXC, 2.6, curve=False); line(f, [i1, t.P(-0.20, 0.20), me], INH, 2.4, dash='5 4')
    line(f, [i1, i2, t.P(0.0, 0.20), t.P(0.22, 0.24), ce], EXC, 2.6)
    line(f, [t.P(0.12, 0.22), cf], INH, 2.4, dash='5 4', curve=False)
    for p, c in ((mf, EXC), (me, INH), (ce, EXC), (cf, INH)): synapse(f, *p, c, 7)
    line(f, [mf, t.P(-0.62, 0.70), t.P(-1.25, 0.72), (970, 586)], EXC, 3.0)
    line(f, [me, t.P(-0.50, 0.82), t.P(-1.10, 0.98), (970, 666)], INH, 2.6, dash='7 5')
    line(f, [ce, t.P(0.62, 0.70), t.P(1.10, 0.74), (1390, 586)], EXC, 3.0)
    line(f, [cf, t.P(0.50, 0.82), t.P(1.00, 1.00), (1390, 666)], INH, 2.6, dash='7 5')
    y = para(f, 800, 760, 'Pain afferents excite interneurons. On the stimulated side the flexors contract and the extensors relax, so the limb withdraws.',
             '痛觉传入纤维兴奋中间神经元。受刺激一侧屈肌收缩、伸肌放松，肢体缩回。', 720, 12)
    y = para(f, 800, y + 4, 'Interneurons whose axons cross the midline excite the extensors of the opposite leg and inhibit its flexors, so that leg takes the weight.',
             '轴突越过中线的中间神经元兴奋对侧下肢的伸肌、抑制其屈肌，使对侧下肢承重。', 720, 12)
    f.raw(f'<path d="M800,{y + 22} h40" stroke="{EXC}" stroke-width="3"/>'); label(f, 850, y + 20, 'Solid: excitation', '实线：兴奋', EXC, 'start', 12)
    f.raw(f'<path d="M1010,{y + 22} h40" stroke="{INH}" stroke-width="2.6" stroke-dasharray="5 4"/>'); label(f, 1060, y + 20, 'Dashed: inhibition', '虚线：抑制', INH, 'start', 12)
    f.save('牵张反射与屈肌退缩反射')


def fig10():
    f = Fig('10', 1700, 740, 'Cord syndromes: what is lost follows from which part of the section is damaged', '脊髓损伤综合征：丧失的功能取决于横断面上受损的部位')
    f.bi(850, 118, 'Posterior at the top; red = damaged area. Tracts: DC = posterior funiculus, CST = lateral corticospinal tract, STT = spinothalamic tract',
         '后方在上；红色 = 受损区域。DC = 后索，CST = 皮质脊髓侧束，STT = 脊髓丘脑束', 14, INK, 'middle', '700')
    R, cy = 118, 330
    items = [
        ('Brown-Séquard syndrome', '脊髓半切综合征', 'half',
         [('Same side: weakness (CST) and loss of position and vibration sense (DC)', '同侧：无力（CST），位置觉和振动觉丧失（DC）'),
          ('Opposite side: loss of pain and temperature (STT)', '对侧：痛觉和温度觉丧失（STT）')]),
        ('Central cord syndrome', '脊髓中央综合征', 'central',
         [('Arms weaker than legs', '上肢无力重于下肢'),
          ('Pain and temperature loss in a cape over the shoulders', '肩背部披肩样分布的痛温觉丧失'),
          ('Sacral sensation usually spared', '骶部感觉通常保留')]),
        ('Anterior cord syndrome', '脊髓前索综合征', 'anterior',
         [('Both sides: paralysis (CST) and loss of pain and temperature (STT)', '双侧：瘫痪（CST），痛觉和温度觉丧失（STT）'),
          ('Spared: position and vibration sense (DC)', '保留：位置觉和振动觉（DC）')]),
        ('Posterior cord syndrome', '脊髓后索综合征', 'posterior',
         [('Lost: fine touch, position and vibration sense (DC); sensory ataxia', '丧失：精细触觉、位置觉和振动觉（DC）；感觉性共济失调'),
          ('Spared: strength, pain and temperature', '保留：肌力、痛觉和温度觉')]),
        ('Complete transection', '完全性横断', 'all',
         [('Below the level: no movement and no sensation on both sides', '损伤平面以下：双侧运动和感觉全部丧失'),
          ('No function in S4–S5', 'S4–S5 无任何功能')]),
    ]
    for i, (en, zh, kind, lines) in enumerate(items):
        cx = 180 + i * 335
        s = Section(f, cx, cy, R, lateral_horn=False)
        cid = f.id(f'c{i}')
        f.raw(f'<defs><clipPath id="{cid}"><path d="{s.outline_d()}"/></clipPath></defs>')
        s.draw(w=1.5)
        # tract markers
        for sg in (-1, 1):
            s.blob(sg * 0.64, -0.30, 0.15, 0.18, DESC, 0.28, rot=sg * 18); s.blob(sg * 0.66, 0.40, 0.12, 0.11, TEAL, 0.30)
            s.poly([(sg * 0.03, -0.82), (sg * 0.26, -0.75), (sg * 0.14, -0.24), (sg * 0.03, -0.16)], ASC, 0.28)
        dmg = {'half': f'<rect x="{cx}" y="{cy - R}" width="{R + 4}" height="{2 * R}"/>',
               'central': f'<ellipse cx="{cx}" cy="{cy}" rx="{R * 0.50:.0f}" ry="{R * 0.44:.0f}"/>',
               'anterior': f'<path d="M{cx - R - 4},{cy - R * 0.36:.0f} L{cx - R * 0.42:.0f},{cy - R * 0.36:.0f} L{cx - R * 0.10:.0f},{cy - R * 0.02:.0f} L{cx + R * 0.10:.0f},{cy - R * 0.02:.0f} L{cx + R * 0.42:.0f},{cy - R * 0.36:.0f} L{cx + R + 4},{cy - R * 0.36:.0f} L{cx + R + 4},{cy + R} L{cx - R - 4},{cy + R} Z"/>',
               'posterior': f'<path d="M{cx - R * 0.30:.0f},{cy - R} L{cx + R * 0.30:.0f},{cy - R} L{cx + R * 0.10:.0f},{cy - R * 0.12:.0f} L{cx - R * 0.10:.0f},{cy - R * 0.12:.0f} Z"/>',
               'all': f'<rect x="{cx - R - 4}" y="{cy - R}" width="{2 * R + 8}" height="{2 * R}"/>'}[kind]
        f.raw(f'<g clip-path="url(#{cid})" fill="{POINT}" fill-opacity=".42" stroke="{POINT}" stroke-width="1.5" stroke-dasharray="6 4">{dmg}</g>')
        for txt, x, y in (('DC', 0.0, -0.93), ('CST', 0.0, 0.0), ('STT', 0.0, 0.0)):
            pass
        f.bi(cx, 180, en, zh, 15, INK, 'middle', '700'); rec(f, en, zh)
        y = 500
        for le, lz in lines:
            y = para(f, cx - 148, y, le, lz, 300, 12) + 2
    # key on the first section
    s0 = Section(f, 180, cy, R)
    f.text(*s0.P(-0.62, -0.26), 'CST', 11, '#6e1a12', 'middle', '700'); f.text(*s0.P(-0.66, 0.44), 'STT', 11, '#123f46', 'middle', '700'); f.text(*s0.P(-0.135, -0.50), 'DC', 11, '#16365f', 'middle', '700')
    f.save('脊髓损伤综合征')


def fig11():
    f = Fig('11', 1500, 1330, 'Governor Vessel acupoints on the posterior midline and what lies in the vertebral canal beneath them',
            '后正中线上的督脉穴位及其深面椎管内的结构')
    c = Column(f, 430, 275)
    f.bi(560, 118, 'Side view, straightened; back of the body on the right', '侧面观（拉直示意）；身体后方在右', 14, INK, 'middle', '700')
    # occiput above C1
    f.path(f'M{c.x - 30:.0f},{c.top["C1"] - 60:.0f} Q{c.x + 150:.0f},{c.top["C1"] - 120:.0f} {c.cx1 + 96:.0f},{c.top["C1"] - 56:.0f} L{c.cx1 + 60:.0f},{c.top["C1"] - 20:.0f} L{c.cx1:.0f},{c.top["C1"] - 22:.0f} L{c.cx1:.0f},{c.top["C1"] - 6:.0f}', BONE_E, 1.4, 'none')
    f.bi(c.x + 110, c.top['C1'] - 66, 'Occipital bone', '枕骨', 12, '#6a5f48', 'middle', '700'); rec(f, 'Occipital bone', '枕骨')
    c.dura('S2'); c.draw()
    y_top, y_end = c.cord('L1'); c.cauda()
    skin = c.cx1 + 112
    f.path(f'M{skin},{c.top["C1"] - 70:.0f} L{skin},{c.bot["Co"]:.0f}', '#b7ab95', 2.2, dash=None)
    f.bi(skin + 14, c.mid_y('T6'), 'Skin of the back', '背部皮肤', 12, '#8a7a5a', 'start', '600'); rec(f, 'Skin of the back', '背部皮肤')
    pts = [('GV16', 'Fengfu', '风府', c.top['C1'] - 34, 'below the external occipital protuberance', '枕外隆凸直下'),
           ('GV15', 'Yamen', '哑门', c.top['C2'] - 2, 'above the C2 spinous process', '第 2 颈椎棘突上际'),
           ('GV14', 'Dazhui', '大椎', c.below('C7') + 4, 'below the C7 spinous process', '第 7 颈椎棘突下'),
           ('GV4', 'Mingmen', '命门', c.below('L2') + 3, 'below the L2 spinous process', '第 2 腰椎棘突下'),
           ('GV3', 'Yaoyangguan', '腰阳关', c.below('L4') + 3, 'below the L4 spinous process', '第 4 腰椎棘突下'),
           ('GV2', 'Yaoshu', '腰俞', c.mid_y('S5'), 'at the sacral hiatus', '正对骶管裂孔')]
    ly = [235, 300, 480, 885, 985, 1175]
    for (code, py, zh, y, en_loc, zh_loc), yy in zip(pts, ly):
        f.circle(skin, y, 7, POINT, '#fff', 2)
        f.leader(skin + 8, y, 840, yy + 2, '#a3271a')
        f.bi(848, yy, f'{code} {py}: {en_loc}', f'{code} {zh}：{zh_loc}', 14, '#a3271a', 'start', '700'); rec(f, f'{code} {py}: {en_loc}', f'{code} {zh}：{zh_loc}')
    L = 40
    label(f, L, 235, 'Medulla continues as the cord at the foramen magnum', '延髓在枕骨大孔处延续为脊髓', INK, 'start', 13, to=(c.mid, y_top + 6))
    label(f, L, 385, 'Cervical cord fills much of the canal', '颈段脊髓占据椎管的大部分', '#8a6a10', 'start', 13, to=(c.mid - 6, c.mid_y('C5')))
    label(f, L, 690, 'Thoracic cord', '胸段脊髓', '#8a6a10', 'start', 13, to=(c.mid - 4, c.mid_y('T8')))
    label(f, L, 845, 'Conus medullaris ends near the L1–L2 disc', '脊髓圆锥止于 L1–L2 椎间盘附近', INK, 'start', 13, to=(c.mid, y_end - 6))
    label(f, L, 945, 'Lumbar cistern: cauda equina in cerebrospinal fluid', '终池：马尾浸在脑脊液中', TEAL, 'start', 13, to=(c.mid - 8, c.mid_y('L4')))
    label(f, L, 1075, 'Dural sac ends at S2', '硬脊膜囊止于 S2', TEAL, 'start', 13, to=(c.mid, c.bot['S2'] - 6))
    label(f, L, 1165, 'Sacral canal below S2: epidural space and filum terminale', 'S2 以下的骶管：硬膜外隙和终丝', INK, 'start', 13, to=(c.mid, c.mid_y('S4')))
    f.box(840, 585, 620, 190, POINT, '#fdf5f3')
    para(f, 858, 615, 'Learning reference only, not clinically calibrated. The figure does not show needle depth, direction or path.', '仅作学习参照，没有经过临床校准。本图不表示进针深度、方向或路径。', 580, 13, '#a3271a')
    para(f, 858, 695, 'From GV16 down to GV14 the spinal cord lies in the canal deep to the point; GV4 is about where the cord ends; at GV3 and below there are only nerve roots.', '从风府到大椎，穴位深面的椎管内有脊髓；命门大约在脊髓终止处；腰阳关及以下只有神经根。', 580, 13)
    f.save('督脉穴位与椎管内结构')


def register(fig):
    fig('09')(fig09); fig('10')(fig10); fig('11')(fig11)
