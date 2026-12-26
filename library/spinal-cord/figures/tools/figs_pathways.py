"""Figures 06–08: the three long pathways drawn on a stack of schematic levels (cortex → thalamus → brainstem → cord),
with numbered steps on the drawing and step cards on the right (CH-01 02)."""
from cordfig import *  # noqa: F401,F403

CX = 470
LEVELS = {'cortex': 250, 'thalamus': 400, 'midbrain': 520, 'pons': 625, 'medulla': 740, 'cervical': 880, 'lumbar': 1060}
N1, N2, N3 = BLUE, TEAL, PURP        # first-, second-, third-order sensory neurons
UMN, LMN = RED, '#8c2f39'


def stack(f, side_note=True):
    """Draw the levels; returns the two cord sections."""
    cx = CX
    f.path(f'M{cx},100 L{cx},1150', GREY, 1.2, dash='6 6', rough=False)   # midline
    # cerebral hemispheres (coronal outline)
    for sg in (-1, 1):
        f.path(f'M{cx + sg * 8},170 Q{cx + sg * 150},120 {cx + sg * 290},200 Q{cx + sg * 340},280 {cx + sg * 250},320 L{cx + sg * 8},320 Z', '#9a8a6a', 1.6, '#f6ecd6')
    # thalamus (two ovals) and internal capsule lateral to it
    for sg in (-1, 1):
        f.raw(f'<ellipse cx="{cx + sg * 62}" cy="{LEVELS["thalamus"]}" rx="52" ry="30" fill="#eadfbd" stroke="#9a8a6a" stroke-width="1.5"/>')
    for key, hw, hh in (('midbrain', 120, 34), ('pons', 150, 38), ('medulla', 110, 36)):
        y = LEVELS[key]
        f.raw(f'<rect x="{cx - hw}" y="{y - hh}" width="{2 * hw}" height="{2 * hh}" rx="{hh}" fill="#f6ecd6" stroke="#9a8a6a" stroke-width="1.5"/>')
    secs = {}
    for key in ('cervical', 'lumbar'):
        secs[key] = Section(f, cx, LEVELS[key], 88, lateral_horn=False); secs[key].draw(w=1.5)
    for key, en, zh in (('cortex', 'Cerebral cortex', '大脑皮质'), ('thalamus', 'Thalamus', '丘脑'), ('midbrain', 'Midbrain', '中脑'), ('pons', 'Pons', '脑桥'),
                        ('medulla', 'Medulla oblongata', '延髓'), ('cervical', 'Cervical cord', '颈段脊髓'), ('lumbar', 'Lumbar cord', '腰段脊髓')):
        label(f, 40, LEVELS[key] - 6, en, zh, '#6a5f48', 'start', 14)
    if side_note:
        f.bi(cx - 230, 112, 'LEFT side of the body', '身体左侧', 13, INK, 'middle', '700')
        f.bi(cx + 230, 112, 'RIGHT side of the body', '身体右侧', 13, INK, 'middle', '700')
    return secs


def num(f, x, y, n, col=GOLD): f.step(x, y, n, col)


def fig06():
    f = Fig('06', 1500, 1260, 'Dorsal column–medial lemniscus pathway: fine touch, vibration and position sense cross in the medulla',
            '后索–内侧丘系通路：精细触觉、振动觉和位置觉在延髓交叉')
    secs = stack(f); cx = CX; lum, cer = secs['lumbar'], secs['cervical']
    # 1st-order neuron: receptor (left foot) → dorsal root ganglion → posterior funiculus (fasciculus gracilis) → nucleus gracilis
    rx, ry = cx - 290, 1108
    f.raw(f'<rect x="{rx - 34}" y="{ry - 16}" width="68" height="32" rx="8" fill="#f7efe2" stroke="#b7ab95" stroke-width="1.5"/>')
    p_in = lum.P(-0.08, -0.55)
    line(f, [(rx + 34, ry), (cx - 200, 1070), (cx - 130, 1010), lum.P(-0.36, -0.74), p_in], N1, 3.2)
    f.raw(f'<ellipse cx="{cx - 200}" cy="1068" rx="17" ry="11" fill="#a9bfdf" stroke="{N1}" stroke-width="1.8"/>')
    line(f, [p_in, (cx - 9, 990), (cx - 9, cer.P(0, -0.5)[1]), (cx - 10, 800), (cx - 20, 752)], N1, 3.2)
    synapse(f, cx - 20, 750, N1)
    # 2nd-order: crosses in the medulla → medial lemniscus → VPL
    line(f, [(cx - 20, 750), (cx + 6, 738), (cx + 26, 716), (cx + 30, 640), (cx + 42, 520), (cx + 66, 410)], N2, 3.2)
    synapse(f, cx + 66, 408, N2)
    # 3rd-order: VPL → internal capsule → postcentral gyrus
    line(f, [(cx + 66, 408), (cx + 120, 350), (cx + 150, 290), (cx + 150, 215)], N3, 3.2)
    synapse(f, cx + 150, 213, N3)
    num(f, rx, ry - 36, 1); num(f, cx - 200, 1040, 2); num(f, cx - 34, 945, 3); num(f, cx - 50, 752, 4); num(f, cx + 34, 772, 5); num(f, cx + 62, 590, 6); num(f, cx + 100, 432, 7); num(f, cx + 182, 250, 8)
    label(f, rx - 34, ry + 40, 'Receptors in skin, muscle and joint', '皮肤、肌肉和关节的感受器', INK, 'start', 13)
    step_cards(f, 900, 130, [
        ('Receptors for fine touch, vibration and joint position (here in the left leg).', '精细触觉、振动觉和关节位置觉的感受器（图中为左下肢）。'),
        ('First-order neuron: cell body in the dorsal root ganglion.', '第一级神经元：胞体在背根神经节。'),
        ('Its axon enters the posterior funiculus and ascends on the same side without a synapse: fasciculus gracilis for T7 and below, fasciculus cuneatus for T6 and above.', '轴突进入后索，不换元，在同侧上行：T7 及以下走薄束，T6 及以上走楔束。'),
        ('Synapse in the nucleus gracilis (or nucleus cuneatus) of the medulla.', '在延髓的薄束核（或楔束核）换元。'),
        ('Second-order axons cross the midline in the medulla (sensory decussation).', '第二级神经元的轴突在延髓越过中线（感觉交叉）。'),
        ('They ascend as the medial lemniscus through the pons and midbrain.', '交叉后形成内侧丘系，经脑桥和中脑上行。'),
        ('Synapse in the ventral posterolateral (VPL) nucleus of the thalamus.', '在丘脑腹后外侧核（VPL）换元。'),
        ('Third-order axons pass through the posterior limb of the internal capsule to the postcentral gyrus.', '第三级神经元的轴突经内囊后肢到达中央后回。'),
    ], 560)
    y = 860
    f.box(900, y, 560, 150, BLUE, '#f4f8fc')
    para(f, 918, y + 28, 'Lesion rule: a cord lesion gives loss on the SAME side below the lesion; a lesion above the medulla gives loss on the OPPOSITE side.',
         '损伤规律：脊髓内损伤，损伤平面以下同侧感觉丧失；延髓以上损伤，对侧感觉丧失。', 520, 13)
    f.save('后索内侧丘系通路')


def fig07():
    f = Fig('07', 1500, 1260, 'Spinothalamic (anterolateral) pathway: pain and temperature cross in the cord near the level of entry',
            '脊髓丘脑束（前外侧系统）通路：痛觉和温度觉在进入平面附近的脊髓内交叉')
    secs = stack(f); cx = CX; lum, cer = secs['lumbar'], secs['cervical']
    rx, ry = cx - 290, 1108
    f.raw(f'<rect x="{rx - 34}" y="{ry - 16}" width="68" height="32" rx="8" fill="#f7efe2" stroke="#b7ab95" stroke-width="1.5"/>')
    tip = lum.P(-0.34, -0.66)
    line(f, [(rx + 34, ry), (cx - 200, 1070), (cx - 130, 1010), lum.P(-0.42, -0.80), tip], N1, 3.2)
    f.raw(f'<ellipse cx="{cx - 200}" cy="1068" rx="17" ry="11" fill="#a9bfdf" stroke="{N1}" stroke-width="1.8"/>')
    synapse(f, *lum.P(-0.30, -0.52), N1)
    # 2nd-order: crosses in the anterior white commissure → opposite anterolateral funiculus → VPL
    up = lum.P(0.64, 0.30)
    line(f, [lum.P(-0.30, -0.52), lum.P(-0.17, -0.12), lum.P(0.0, 0.17), lum.P(0.32, 0.30), up], N2, 3.2)
    cu = cer.P(0.64, 0.30)
    line(f, [up, (up[0], 1020), cu], N2, 3.2, curve=False)
    line(f, [cu, (cx + 74, 800), (cx + 80, 740), (cx + 104, 625), (cx + 88, 520), (cx + 70, 410)], N2, 3.2)
    synapse(f, cx + 70, 408, N2)
    line(f, [(cx + 70, 408), (cx + 120, 350), (cx + 150, 290), (cx + 150, 215)], N3, 3.2)
    synapse(f, cx + 150, 213, N3)
    num(f, rx, ry - 36, 1); num(f, cx - 200, 1040, 2); num(f, lum.P(-0.62, -0.52)[0], lum.P(-0.62, -0.52)[1], 3); num(f, cx + 6, 1110, 4); num(f, cx + 88, 985, 5); num(f, cx + 132, 640, 6); num(f, cx + 104, 432, 7); num(f, cx + 182, 250, 8)
    label(f, rx - 34, ry + 40, 'Free nerve endings (pain, temperature)', '游离神经末梢（痛觉、温度觉）', INK, 'start', 13)
    step_cards(f, 900, 130, [
        ('Free nerve endings for pain and temperature (here in the left leg); fast A-delta fibres and slow C fibres.', '痛觉和温度觉的游离神经末梢（图中为左下肢）；快的 Aδ 纤维和慢的 C 纤维。'),
        ('First-order neuron: cell body in the dorsal root ganglion.', '第一级神经元：胞体在背根神经节。'),
        ("The axon enters at the tip of the posterior horn, may run one or two levels in Lissauer's tract, and synapses in the posterior horn.", '轴突从后角尖部进入，可在背外侧束（Lissauer 束）内上下走 1–2 个节段，然后在后角换元。'),
        ('Second-order axons cross to the opposite side in the anterior white commissure, in front of the central canal.', '第二级神经元的轴突在中央管前方的白质前连合交叉到对侧。'),
        ('They ascend in the anterolateral funiculus as the spinothalamic tract.', '在前外侧索内作为脊髓丘脑束上行。'),
        ('The tract passes through the brainstem as the spinal lemniscus.', '经脑干时称为脊髓丘系。'),
        ('Synapse in the ventral posterolateral (VPL) nucleus of the thalamus.', '在丘脑腹后外侧核（VPL）换元。'),
        ('Third-order axons pass through the posterior limb of the internal capsule to the postcentral gyrus.', '第三级神经元的轴突经内囊后肢到达中央后回。'),
    ], 560)
    y = 880
    f.box(900, y, 560, 170, TEAL, '#f2f8f8')
    para(f, 918, y + 28, 'Lesion rule: a lesion of one half of the cord gives loss of pain and temperature on the OPPOSITE side, beginning a few segments below the lesion, because the fibres have already crossed.',
         '损伤规律：一侧脊髓损伤，对侧痛觉和温度觉丧失，并从损伤平面以下几个节段开始，因为纤维已经交叉。', 520, 13)
    f.save('脊髓丘脑束通路')


def fig08():
    f = Fig('08', 1500, 1260, 'Corticospinal pathway: most fibres cross at the pyramidal decussation and descend in the lateral funiculus',
            '皮质脊髓束通路：大部分纤维在锥体交叉处交叉，沿外侧索下行')
    secs = stack(f); cx = CX; lum, cer = secs['lumbar'], secs['cervical']
    # upper motor neuron from the LEFT motor cortex
    start = (cx - 150, 213)
    synapse(f, *start, UMN, 7)
    lat_c, lat_l = cer.P(0.62, -0.28), lum.P(0.62, -0.28)
    line(f, [start, (cx - 150, 290), (cx - 128, 400), (cx - 80, 520), (cx - 50, 625), (cx - 24, 716)], UMN, 3.4)
    line(f, [(cx - 24, 716), (cx - 20, 752), (cx + 20, 790), lat_c], UMN, 3.4)       # crossing fibres
    line(f, [lat_c, (lat_c[0], 990), lat_l], UMN, 3.4, curve=False)
    horn = lum.P(0.36, 0.40)
    line(f, [lat_l, lum.P(0.48, 0.10), horn], UMN, 3.0)
    synapse(f, *horn, LMN, 7)
    # uncrossed fibres: anterior corticospinal tract, crossing at the segment (shown at the cervical level)
    ant = cer.P(-0.07, 0.55)
    line(f, [(cx - 24, 716), (cx - 14, 790), ant], UMN, 2.2, dash='6 4')
    line(f, [ant, cer.P(0.0, 0.22), cer.P(0.26, 0.42)], UMN, 2.2, dash='6 4')
    synapse(f, *cer.P(0.26, 0.42), LMN, 5)
    # lower motor neuron out through the ventral root to a muscle of the RIGHT leg
    mx, my = cx + 330, 1085
    line(f, [horn, lum.P(0.52, 0.72), (cx + 150, 1120), (mx - 40, my)], LMN, 3.4)
    f.raw(f'<path d="M{mx - 42},{my} Q{mx},{my - 30} {mx + 42},{my} Q{mx},{my + 30} {mx - 42},{my}Z" fill="#e9a596" stroke="{RED}" stroke-width="1.8"/>')
    num(f, cx - 182, 250, 1); num(f, cx - 160, 400, 2); num(f, cx - 112, 520, 3); num(f, cx - 54, 730, 4); num(f, cx + 44, 782, 5)
    num(f, lat_c[0] + 30, 975, 6); num(f, cx - 40, 842, 7); f.leader(cx + 150, 1062, horn[0] + 8, horn[1] - 4, '#555'); num(f, cx + 150, 1062, 8); num(f, cx + 190, 1140, 9)
    label(f, mx - 44, my + 46, 'Skeletal muscle', '骨骼肌', INK, 'start', 13)
    step_cards(f, 900, 130, [
        ('Upper motor neurons in the primary motor cortex, premotor cortex and supplementary motor area (here on the left).', '上运动神经元位于初级运动皮质、运动前区和辅助运动区（图中为左侧）。'),
        ('The axons descend through the internal capsule, between the thalamus and the basal ganglia.', '轴突经内囊下行，内囊位于丘脑和基底节之间。'),
        ('They continue through the crus cerebri of the midbrain and the pons.', '继续经中脑的大脑脚底和脑桥下行。'),
        ('In the medulla they form the pyramid.', '在延髓形成锥体。'),
        ('Pyramidal decussation in the caudal medulla: about 90% of the fibres cross (sources give 75–90%).', '延髓尾端的锥体交叉：约 90% 的纤维交叉（各资料为 75–90%）。'),
        ('Crossed fibres descend in the lateral funiculus as the lateral corticospinal tract, to all cord levels.', '交叉后的纤维在外侧索内作为皮质脊髓侧束下行，到达脊髓各平面。'),
        ('Uncrossed fibres (dashed) descend as the anterior corticospinal tract and cross at the segment where they end, mainly in the cervical and upper thoracic cord.', '未交叉的纤维（虚线）作为皮质脊髓前束下行，到终止的节段才交叉，主要止于颈段和上胸段。'),
        ('Synapse on a lower motor neuron in the anterior horn, directly or through an interneuron.', '直接或经中间神经元，与前角的下运动神经元形成突触。'),
        ('The lower motor neuron leaves through the ventral root to the muscle.', '下运动神经元的轴突经前根到达肌肉。'),
    ], 560)
    y = 990
    f.box(900, y, 560, 150, RED, '#fdf5f3')
    para(f, 918, y + 28, 'Lesion rule: above the decussation, weakness is on the OPPOSITE side; in the cord, weakness is on the SAME side below the lesion.',
         '损伤规律：交叉以上损伤，对侧无力；脊髓内损伤，损伤平面以下同侧无力。', 520, 13)
    f.save('皮质脊髓束通路')


def register(fig):
    fig('06')(fig06); fig('07')(fig07); fig('08')(fig08)
