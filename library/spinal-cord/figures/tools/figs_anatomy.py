"""Figures 01–05: the cord in the vertebral canal, the transverse section, laminae and nuclei, the tract map, blood supply."""
import math
from cordfig import *  # noqa: F401,F403


def region_bands(col, bands):
    """Tint the cord by segment group. bands = [(key, y_from, y_to)]."""
    for key, a, b in bands:
        ys = [a + i * (b - a) / 20 for i in range(21)]
        pts = [(col.mid - col.half(y), y) for y in ys] + [(col.mid + col.half(y), y) for y in reversed(ys)]
        col.f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % p for p in pts) + f'Z" fill="{REGION_COL[key]}" fill-opacity=".45" stroke="{REGION_COL[key]}" stroke-width="1.2"/>')


def fig01():
    f = Fig('01', 1500, 1240, 'The spinal cord is shorter than the vertebral column, so its segments lie above their vertebrae',
            '脊髓比脊柱短，所以脊髓节段的位置高于同序数椎骨')
    c = Column(f, 330, 170)
    f.bi(420, 118, 'Side view, straightened; front of the body on the left', '侧面观（拉直示意）；身体前方在左', 14, INK, 'middle', '700')
    c.dura('S2'); c.draw()
    y_top, y_end = c.cord('L1')
    bands = [('C', y_top, c.bot['C7']), ('T', c.bot['C7'], c.bot['T9']), ('L', c.bot['T9'], c.bot['T12']), ('S', c.bot['T12'], y_end)]
    region_bands(c, bands)
    c.cauda()
    # filum terminale
    line(f, [(c.mid, y_end), (c.mid, c.bot['S2'] - 8), (c.mid - 6, c.top['Co'] + 6)], '#7a6a3a', 1.4, dash='5 3', curve=False)
    # example roots: from the segment down the canal to the exit level
    for name, y_seg, lvl, off in (('C8', c.bot['C7'] - 8, 'C7', 3), ('T10', c.mid_y('T8'), 'T10', 3), ('L3', c.mid_y('T11'), 'L3', 3), ('S1', c.top['L1'] + 12, 'S1', 9)):
        ye = c.bot[lvl] - 2
        line(f, [(c.mid - c.half(y_seg), y_seg), (c.cx0 + off, min(y_seg + 14, ye)), (c.cx0 + off, ye)], '#8a6a10', 1.6, dash='4 3', curve=False)
        f.circle(c.cx0 + off, ye, 4, NERVE, '#fff', 1.2)
        label(f, 312, ye - 6, f'{name} nerve leaves here', f'{name} 神经由此出椎管', '#8a6a10', 'end', 13, to=(c.cx0 + off, ye))
    X = 570
    label(f, X, 150, 'Foramen magnum: the cord begins', '枕骨大孔：脊髓起始处', INK, 'start', 14, to=(c.mid, y_top + 4))
    label(f, X, 232, 'Cervical segments C1–C8', '颈段脊髓 C1–C8', REGION_COL['C'], 'start', 14, to=(c.mid, c.mid_y('C3')))
    label(f, X, 300, 'Cervical enlargement (upper limb)', '颈膨大（支配上肢）', INK, 'start', 14, to=(c.mid + 9, c.mid_y('C6')))
    label(f, X, 470, 'Thoracic segments T1–T12', '胸段脊髓 T1–T12', REGION_COL['T'], 'start', 14, to=(c.mid, c.mid_y('T5')))
    label(f, X, 678, 'Lumbar segments L1–L5', '腰段脊髓 L1–L5', REGION_COL['L'], 'start', 14, to=(c.mid, c.mid_y('T11')))
    label(f, X, 728, 'Lumbosacral enlargement (lower limb)', '腰骶膨大（支配下肢）', INK, 'start', 14, to=(c.mid + 9, c.bot['T11']))
    label(f, X, 778, 'Sacral and coccygeal segments', '骶段与尾段脊髓', REGION_COL['S'], 'start', 14, to=(c.mid, c.mid_y('L1') - 6))
    label(f, X, 828, 'Conus medullaris: the cord ends near the L1–L2 disc', '脊髓圆锥：脊髓止于 L1–L2 椎间盘附近', INK, 'start', 14, to=(c.mid, y_end - 5))
    label(f, X, 900, 'Cauda equina in the lumbar cistern (L2–S2)', '马尾，位于终池内（L2–S2）', '#8a6a10', 'start', 14, to=(c.mid + 4, c.mid_y('L4')))
    label(f, X, 1010, 'Dural sac ends at S2', '硬脊膜囊止于 S2', TEAL, 'start', 14, to=(c.mid, c.bot['S2'] - 6))
    label(f, X, 1070, 'Filum terminale, anchored to the coccyx', '终丝，固定于尾骨', '#7a6a3a', 'start', 14, to=(c.mid - 3, c.mid_y('S4')))
    label(f, X, 1130, 'Sacral hiatus', '骶管裂孔', INK, 'start', 14, to=(c.cx1 + 8, c.mid_y('S5')))
    # right panel
    px, py = 1010, 150
    f.box(px - 18, py - 30, 480, 500, GOLD, '#fffdf7')
    f.bi(px, py, 'Reading the figure', '读图要点', 16, INK, 'start', '700')
    y = py + 52
    for en, zh in [
        ('31 segments and 31 pairs of spinal nerves: 8 cervical, 12 thoracic, 5 lumbar, 5 sacral, 1 coccygeal.', '31 个节段、31 对脊神经：颈 8、胸 12、腰 5、骶 5、尾 1。'),
        ('C1–C7 nerves leave above the vertebra of the same number; C8 leaves below C7; every nerve from T1 down leaves below its own vertebra.', 'C1–C7 神经从同序数椎骨上方穿出；C8 从 C7 下方穿出；T1 以下各神经都从同序数椎骨下方穿出。'),
        ('The lower the segment, the longer its roots run inside the canal before they leave. Below the cord they form the cauda equina.', '节段越低，神经根在椎管内下行越长才穿出。脊髓以下的神经根合成马尾。'),
        ('Segment positions are approximate: thoracic and upper lumbar segments lie about three vertebrae above the vertebra of the same number.', '节段位置为近似：胸段和上腰段脊髓大约比同序数椎骨高三个椎骨。'),
        ('Below L2 the canal holds roots and cerebrospinal fluid but no cord; this is where a lumbar puncture needle enters.', 'L2 以下椎管内只有神经根和脑脊液，没有脊髓；腰椎穿刺在这里进针。')]:
        y = para(f, px, y, en, zh, 440, 13) + 8
    f.save('脊髓在椎管内的位置')


def fig02():
    f = Fig('02', 1560, 960, 'Transverse section: grey matter inside, white matter outside, three meninges around', '横断面：灰质在内，白质在外，外包三层脊膜')
    cx, cy, R = 770, 500, 170
    f.bi(cx, 118, 'Thoracic level, seen from above; posterior (dorsal) is at the top', '胸段平面，上面观；后方（背侧）在上', 14, INK, 'middle', '700')
    f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="300" ry="240" fill="#f4ead2" stroke="#b7ab95" stroke-width="1.2" stroke-dasharray="5 4"/>')   # epidural space
    for a in range(10, 360, 20):
        if 150 < a < 210 or a < 30 or a > 330: continue
        f.circle(cx + 283 * math.cos(math.radians(a)), cy + 224 * math.sin(math.radians(a)), 5, '#f0d98a', '#c9b56a', 1)
    f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="266" ry="208" fill="#dfeaf2" stroke="{TEAL}" stroke-width="5"/>')    # dura
    f.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="258" ry="200" fill="none" stroke="#7fa6b8" stroke-width="1.6"/>')    # arachnoid
    s = Section(f, cx, cy, R)
    for sg in (-1, 1):
        f.path('M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' % (*s.P(sg * 0.99, -0.07), cx + sg * 256, cy, *s.P(sg * 0.99, 0.07)), '#7a5aa6', 1.2, '#cdb8e6', rough=False)
    for sg in (-1, 1):
        dr = [s.P(sg * 0.37, -0.74), s.P(sg * 0.90, -0.74), s.P(sg * 1.45, -0.44), s.P(sg * 1.90, -0.06)]
        vr = [s.P(sg * 0.50, 0.68), s.P(sg * 0.95, 0.66), s.P(sg * 1.45, 0.36), s.P(sg * 1.90, 0.06)]
        line(f, dr, ASC, 7, op=0.85); line(f, vr, DESC, 7, op=0.85)
        gx, gy = s.P(sg * 1.50, -0.40)
        f.raw(f'<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="27" ry="16" fill="#a9bfdf" stroke="{ASC}" stroke-width="1.8" transform="rotate({sg * 36} {gx:.1f} {gy:.1f})"/>')
        line(f, [s.P(sg * 1.88, 0.0), s.P(sg * 2.30, 0.0)], NERVE, 13, curve=False)
    s.draw()
    L, Rr = 40, 1200
    label(f, L, 200, 'Dorsal root (sensory fibres in)', '后根（感觉纤维传入）', ASC, 'start', 14, to=s.P(-0.95, -0.73))
    label(f, L, 280, 'Posterior horn', '后角', GRAY_E, 'start', 14, to=s.P(-0.30, -0.50))
    label(f, L, 360, 'Dorsal root ganglion', '背根神经节（后根神经节）', ASC, 'start', 14, to=s.P(-1.50, -0.40))
    label(f, L, 440, 'Lateral horn (T1–L2 only)', '侧角（只见于 T1–L2）', GRAY_E, 'start', 14, to=s.P(-0.40, -0.05))
    label(f, L, 520, 'Spinal nerve', '脊神经', '#8a6a10', 'start', 14, to=s.P(-2.20, 0.0))
    label(f, L, 610, 'Anterior horn', '前角', GRAY_E, 'start', 14, to=s.P(-0.40, 0.42))
    label(f, L, 700, 'Ventral root (motor fibres out)', '前根（运动纤维传出）', DESC, 'start', 14, to=s.P(-1.00, 0.65))
    label(f, L, 800, 'Anterior median fissure', '前正中裂', INK, 'start', 14, to=s.P(-0.01, 0.72))
    label(f, Rr, 180, 'Posterior median sulcus', '后正中沟', INK, 'start', 14, to=s.P(0.0, -0.87))
    label(f, Rr, 250, 'Posterior funiculus', '后索', WHITE_E, 'start', 14, to=s.P(0.14, -0.55))
    label(f, Rr, 320, 'Lateral funiculus', '外侧索', WHITE_E, 'start', 14, to=s.P(0.72, -0.14))
    label(f, Rr, 390, 'Denticulate ligament', '齿状韧带', '#7a5aa6', 'start', 14, to=s.P(1.25, -0.02))
    label(f, Rr, 575, 'Central canal', '中央管', INK, 'start', 14, to=s.P(0.03, 0.02))
    label(f, Rr, 645, 'Pia mater (on the cord surface)', '软脊膜（紧贴脊髓表面）', INK, 'start', 14, to=s.P(0.90, 0.36))
    label(f, Rr, 715, 'Subarachnoid space (cerebrospinal fluid)', '蛛网膜下隙（含脑脊液）', '#4b7f98', 'start', 14, to=s.P(1.10, 0.72))
    label(f, Rr, 785, 'Anterior funiculus', '前索', WHITE_E, 'start', 14, to=s.P(0.20, 0.74))
    label(f, Rr, 855, 'Epidural space (fat and veins)', '硬膜外隙（脂肪和静脉丛）', '#9a8a4a', 'start', 14, to=(cx + 150, cy + 196))
    label(f, 560, 850, 'Arachnoid mater (inner line) and dura mater (thick line)', '蛛网膜（内侧细线）与硬脊膜（粗线）', TEAL, 'start', 14, to=(cx - 60, cy + 203))
    f.save('脊髓横断面与脊膜')


def fig03():
    f = Fig('03', 1500, 900, 'Grey matter: Rexed laminae on the left, named nuclei on the right', '灰质：左侧为 Rexed 板层，右侧为有名称的核团')
    cx, cy, R = 750, 480, 330
    f.bi(cx, 118, 'Posterior at the top. Laminae I–VI: posterior horn; VII: intermediate zone; VIII–IX: anterior horn; X: around the canal',
         '后方在上。I–VI 层：后角；VII 层：中间带；VIII–IX 层：前角；X 层：中央管周围', 14, INK, 'middle', '700')
    s = Section(f, cx, cy, R); s.draw(w=2)
    # left: lamina numbers with dividing lines across the posterior horn
    cuts = [(-0.655, 0.07), (-0.585, 0.09), (-0.50, 0.10), (-0.40, 0.11), (-0.28, 0.13), (-0.165, 0.16)]
    axis = lambda t: (-(0.33 - (0.70 + t) * 0.28), t)   # centre line of the posterior horn at height t (t from -0.70 to -0.10)
    for t, hw in cuts:
        ax, ay = axis(t)
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*s.P(ax - hw, ay + 0.02), *s.P(ax + hw, ay - 0.02)), GRAY_E, 1.1, dash='4 3', rough=False)
    nums = [('I', -0.685), ('II', -0.622), ('III', -0.545), ('IV', -0.452), ('V', -0.342), ('VI', -0.225)]
    for n, t in nums:
        ax, ay = axis(t); f.text(*s.P(ax, ay + 0.02), n, 15, INK, 'middle', '700')
    f.text(*s.P(-0.25, 0.02), 'VII', 17, INK, 'middle', '700')
    f.text(*s.P(-0.19, 0.36), 'VIII', 16, INK, 'middle', '700')
    f.text(*s.P(-0.07, 0.045), 'X', 15, INK, 'middle', '700')
    for x, y in ((-0.36, 0.28), (-0.42, 0.47), (-0.30, 0.54)):
        f.raw('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#e9a596" stroke="%s" stroke-width="1.4"/>' % (*s.P(x, y), 0.065 * R, 0.05 * R, DESC))
    f.text(*s.P(-0.36, 0.295), 'IX', 13, '#7a1f15', 'middle', '700')
    # right: nuclei
    def nuc(x, y, rx, ry, col):
        f.raw('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" fill-opacity=".55" stroke="%s" stroke-width="1.6"/>' % (*s.P(x, y), rx * R, ry * R, col, col))
    nuc(0.335, -0.675, 0.05, 0.022, PURP); nuc(0.32, -0.60, 0.065, 0.035, ASC); nuc(0.27, -0.44, 0.075, 0.08, TEAL)
    nuc(0.13, -0.12, 0.055, 0.05, GREEN); nuc(0.385, -0.05, 0.04, 0.045, '#c96f3b')
    nuc(0.20, 0.42, 0.06, 0.07, DESC); nuc(0.42, 0.42, 0.065, 0.08, DESC)
    Lx, Rx = 50, 1110
    label(f, Lx, 210, 'Laminae I–II: pain and temperature input', 'I–II 层：痛觉和温度觉传入', INK, 'start', 14, to=s.P(-0.36, -0.65))
    label(f, Lx, 300, 'Laminae III–IV: touch and pressure input', 'III–IV 层：触觉和压觉传入', INK, 'start', 14, to=s.P(-0.36, -0.50))
    label(f, Lx, 390, 'Laminae V–VI: proprioceptive and reflex input', 'V–VI 层：本体感觉和反射传入', INK, 'start', 14, to=s.P(-0.34, -0.28))
    label(f, Lx, 500, 'Lamina VII: interneurons and autonomic cells', 'VII 层：中间神经元和自主神经细胞', INK, 'start', 14, to=s.P(-0.34, 0.03))
    label(f, Lx, 610, 'Lamina VIII: interneurons that shape motor output', 'VIII 层：调节运动输出的中间神经元', INK, 'start', 14, to=s.P(-0.25, 0.37))
    label(f, Lx, 720, 'Lamina IX: motor neuron pools', 'IX 层：运动神经元群', DESC, 'start', 14, to=s.P(-0.47, 0.49))
    label(f, Rx, 190, 'Marginal zone (lamina I)', '边缘区（I 层）', PURP, 'start', 14, to=s.P(0.385, -0.675))
    label(f, Rx, 262, 'Substantia gelatinosa (lamina II)', '胶状质（II 层）', ASC, 'start', 14, to=s.P(0.385, -0.60))
    label(f, Rx, 334, 'Nucleus proprius (laminae III–IV)', '后角固有核（III–IV 层）', TEAL, 'start', 14, to=s.P(0.345, -0.44))
    label(f, Rx, 420, "Clarke's nucleus (C8–L3)", '克拉克核（背核，C8–L3）', GREEN, 'start', 14, to=s.P(0.185, -0.12))
    label(f, Rx, 500, 'Intermediolateral nucleus (T1–L2)', '中间外侧核（T1–L2）', '#c96f3b', 'start', 14, to=s.P(0.425, -0.05))
    label(f, Rx, 610, 'Medial motor neurons: trunk and proximal muscles', '内侧运动神经元：躯干肌和近端肌', DESC, 'start', 14, to=s.P(0.26, 0.42))
    label(f, Rx, 700, 'Lateral motor neurons: distal limb muscles', '外侧运动神经元：肢体远端肌', DESC, 'start', 14, to=s.P(0.485, 0.42))
    f.save('灰质板层与核团')


def fig04():
    f = Fig('04', 1500, 1040, 'Tract map: ascending tracts on the left half, descending tracts on the right half', '传导束分布图：左半画上行束，右半画下行束')
    cx, cy, R = 750, 520, 320
    f.bi(cx, 118, 'Posterior at the top. Every tract exists on both sides; each half shows one group only',
         '后方在上。每条传导束左右两侧都有；图中每侧只画一类', 14, INK, 'middle', '700')
    s = Section(f, cx, cy, R); s.draw(w=2)
    # ascending (left)
    s.poly([(-0.025, -0.83), (-0.13, -0.81), (-0.105, -0.50), (-0.075, -0.22), (-0.025, -0.16)], ASC, 0.50)      # gracilis
    s.poly([(-0.155, -0.80), (-0.27, -0.745), (-0.22, -0.50), (-0.15, -0.25), (-0.10, -0.20), (-0.13, -0.50)], '#5b8ac0', 0.45)  # cuneatus
    s.blob(-0.395, -0.755, 0.045, 0.035, PURP, 0.6)                 # Lissauer
    s.blob(-0.855, -0.24, 0.055, 0.19, GREEN, 0.55, rot=-14)        # posterior spinocerebellar
    s.blob(-0.875, 0.17, 0.055, 0.17, '#7da66f', 0.55, rot=12)      # anterior spinocerebellar
    s.blob(-0.66, 0.40, 0.13, 0.12, TEAL, 0.55, rot=-35)            # lateral spinothalamic
    s.blob(-0.40, 0.70, 0.12, 0.06, '#5c9aa6', 0.55, rot=-18)       # anterior spinothalamic
    # descending (right)
    s.blob(0.64, -0.30, 0.17, 0.20, DESC, 0.50, rot=18)             # lateral corticospinal
    s.blob(0.74, 0.02, 0.07, 0.085, '#c96f3b', 0.6)                 # rubrospinal
    s.blob(0.70, 0.27, 0.07, 0.09, '#9c3f6e', 0.55)                 # medullary reticulospinal
    s.blob(0.075, 0.55, 0.045, 0.17, '#8c2f39', 0.6)                # anterior corticospinal
    s.blob(0.185, 0.745, 0.05, 0.045, '#7a5aa6', 0.6)               # tectospinal
    s.blob(0.26, 0.63, 0.055, 0.055, '#9c3f6e', 0.55)               # pontine reticulospinal
    s.blob(0.45, 0.69, 0.11, 0.06, '#b07a12', 0.6, rot=18)          # vestibulospinal
    # somatotopy letters
    for txt, x, y in (('S', -0.05, -0.68), ('L', -0.095, -0.55), ('T', -0.17, -0.64), ('C', -0.225, -0.70)):
        f.text(*s.P(x, y + 0.02), txt, 14, '#16365f', 'middle', '700')
    for txt, x, y in (('C', 0.53, -0.25), ('T', 0.61, -0.29), ('L', 0.69, -0.33), ('S', 0.765, -0.365)):
        f.text(*s.P(x, y + 0.02), txt, 14, '#6e1a12', 'middle', '700')
    for txt, x, y in (('C', -0.585, 0.34), ('T', -0.635, 0.385), ('L', -0.69, 0.43), ('S', -0.745, 0.475)):
        f.text(*s.P(x, y + 0.02), txt, 13, '#123f46', 'middle', '700')
    Lx, Rx = 40, 1130
    f.bi(Lx, 180, 'Ascending (sensory)', '上行束（感觉）', 17, ASC, 'start', '700')
    label(f, Lx, 250, "Lissauer's tract", '背外侧束（Lissauer 束）', PURP, 'start', 14, to=s.P(-0.44, -0.755))
    label(f, Lx, 320, 'Fasciculus cuneatus', '楔束', '#5b8ac0', 'start', 14, to=s.P(-0.20, -0.52))
    label(f, Lx, 390, 'Fasciculus gracilis', '薄束', ASC, 'start', 14, to=s.P(-0.055, -0.28))
    label(f, Lx, 480, 'Posterior spinocerebellar tract', '脊髓小脑后束', GREEN, 'start', 14, to=s.P(-0.90, -0.24))
    label(f, Lx, 600, 'Anterior spinocerebellar tract', '脊髓小脑前束', '#5d8a4f', 'start', 14, to=s.P(-0.92, 0.17))
    label(f, Lx, 700, 'Lateral spinothalamic tract', '脊髓丘脑侧束', TEAL, 'start', 14, to=s.P(-0.78, 0.44))
    label(f, Lx, 800, 'Anterior spinothalamic tract', '脊髓丘脑前束', '#3f7b87', 'start', 14, to=s.P(-0.50, 0.735))
    f.bi(Rx, 180, 'Descending (motor)', '下行束（运动）', 17, DESC, 'start', '700')
    label(f, Rx, 250, 'Lateral corticospinal tract', '皮质脊髓侧束', DESC, 'start', 14, to=s.P(0.78, -0.22))
    label(f, Rx, 340, 'Rubrospinal tract', '红核脊髓束', '#c96f3b', 'start', 14, to=s.P(0.80, 0.02))
    label(f, Rx, 430, 'Medullary reticulospinal tract', '延髓网状脊髓束', '#9c3f6e', 'start', 14, to=s.P(0.765, 0.27))
    label(f, Rx, 540, 'Pontine reticulospinal tract', '脑桥网状脊髓束', '#9c3f6e', 'start', 14, to=s.P(0.31, 0.62))
    label(f, Rx, 640, 'Vestibulospinal tract', '前庭脊髓束', '#b07a12', 'start', 14, to=s.P(0.55, 0.72))
    label(f, 690, 890, 'Anterior corticospinal tract', '皮质脊髓前束', '#8c2f39', 'start', 14, to=s.P(0.085, 0.68))
    label(f, 960, 890, 'Tectospinal tract', '顶盖脊髓束', '#7a5aa6', 'start', 14, to=s.P(0.215, 0.775))
    para(f, 40, 890, 'C, T, L, S = fibres for cervical, thoracic, lumbar and sacral levels. In the posterior funiculus the sacral fibres are medial; in the spinothalamic and lateral corticospinal tracts they are lateral.',
         'C、T、L、S = 颈、胸、腰、骶各平面的纤维。后索中骶部纤维在最内侧；脊髓丘脑束和皮质脊髓侧束中骶部纤维在最外侧。', 540, 13)
    f.save('传导束分布图')


def fig05():
    f = Fig('05', 1500, 900, 'Blood supply: one anterior spinal artery for the front two thirds, two posterior spinal arteries for the back third',
            '血液供应：一条脊髓前动脉供应前三分之二，两条脊髓后动脉供应后三分之一')
    cx, cy, R = 480, 490, 200
    f.bi(cx, 130, 'A. Territories on a transverse section (posterior at the top)', 'A. 横断面上的供血范围（后方在上）', 15, INK, 'middle', '700')
    s = Section(f, cx, cy, R)
    cid = f.id('clip')
    f.raw(f'<defs><clipPath id="{cid}"><path d="{s.outline_d()}"/></clipPath></defs>')
    f.path(s.outline_d(), WHITE_E, 2, WHITE_F)
    yb = s.P(0, -0.30)[1]
    f.raw(f'<g clip-path="url(#{cid})"><rect x="{cx - R - 5}" y="{yb:.1f}" width="{2 * R + 10}" height="{R * 1.3:.1f}" fill="{RED}" fill-opacity=".22"/>'
          f'<rect x="{cx - R - 5}" y="{cy - R:.1f}" width="{2 * R + 10}" height="{yb - (cy - R):.1f}" fill="{BLUE}" fill-opacity=".22"/></g>')
    f.path(s.grey_d(), GRAY_E, 1.8, GRAY_F, op=0.8)
    f.path('M%.1f,%.1f L%.1f,%.1f' % (*s.P(0, RY), *s.P(0, 0.30)), WHITE_E, 2.2, rough=False)
    f.circle(*s.P(0, 0.01), 5, '#fff', GRAY_E, 1.2)
    a = s.P(0, RY + 0.07); f.circle(*a, 11, RED, '#fff', 2)
    line(f, [a, s.P(0.0, 0.50), s.P(0.03, 0.30)], RED, 3, curve=False)                    # sulcal branch
    line(f, [s.P(0.03, 0.30), s.P(0.25, 0.36)], RED, 2.4, curve=False); line(f, [s.P(0.03, 0.30), s.P(-0.25, 0.36)], RED, 2.4, curve=False)
    for sg in (-1, 1):
        p = s.P(sg * 0.42, -0.86); f.circle(*p, 9, BLUE, '#fff', 2)
        line(f, [p, s.P(sg * 0.30, -0.60)], BLUE, 2.4, curve=False)
    # vasocorona
    f.raw(f'<path d="{s.outline_d()}" fill="none" stroke="#9c3f6e" stroke-width="1.6" stroke-dasharray="3 5" transform="translate({cx:.1f} {cy:.1f}) scale(1.045) translate({-cx:.1f} {-cy:.1f})"/>')
    label(f, 40, 230, 'Posterior spinal arteries (paired)', '脊髓后动脉（成对）', BLUE, 'start', 14, to=s.P(-0.42, -0.86))
    label(f, 40, 400, 'Posterior third of the cord', '脊髓后三分之一', BLUE, 'start', 14, to=s.P(-0.60, -0.52))
    label(f, 40, 600, 'Anterior two thirds of the cord', '脊髓前三分之二', RED, 'start', 14, to=s.P(-0.72, 0.30))
    label(f, 40, 760, 'Anterior spinal artery with a sulcal branch', '脊髓前动脉及其沟动脉', RED, 'start', 14, to=a)
    label(f, 600, 230, 'Arterial vasocorona (pial ring)', '动脉冠（软膜上的吻合环）', '#9c3f6e', 'start', 14, to=s.P(0.80, -0.56))
    # B: longitudinal
    bx = 1050
    f.bi(bx + 60, 130, "B. Feeding arteries along the cord (front view; the person's left is on the right)", 'B. 沿脊髓全长的供血动脉（前面观；人体左侧在图右侧）', 15, INK, 'middle', '700')
    top, bot = 200, 790
    f.raw(f'<path d="M{bx - 20},{top} L{bx - 20},{bot - 60} Q{bx},{bot} {bx + 20},{bot - 60} L{bx + 20},{top} Z" fill="#f1d98c" stroke="{NERVE}" stroke-width="1.8"/>')
    line(f, [(bx - 70, top - 25), (bx - 30, top + 5), (bx, top + 40)], RED, 4); line(f, [(bx + 70, top - 25), (bx + 30, top + 5), (bx, top + 40)], RED, 4)
    line(f, [(bx, top + 40), (bx, bot - 40)], RED, 4, curve=False)
    for y, sg in ((300, 1), (390, -1), (470, -1)):
        line(f, [(bx + sg * 120, y + 20), (bx + sg * 50, y), (bx, y - 22)], RED, 2.4)
    line(f, [(bx + 150, 640), (bx + 70, 610), (bx + 12, 560), (bx, 548), (bx - 4, 566)], RED, 5)   # Adamkiewicz with its hairpin
    for y, en, zh in ((235, 'Cervical cord', '颈段'), (430, 'Thoracic cord', '胸段'), (700, 'Lumbosacral cord', '腰骶段')):
        f.bi(bx - 34, y, en, zh, 12, '#8a6a10', 'end', '600')
    label(f, 1200, 190, 'Vertebral arteries', '椎动脉', RED, 'start', 14, to=(bx + 62, top - 18))
    label(f, 1200, 290, 'Anterior spinal artery', '脊髓前动脉', RED, 'start', 14, to=(bx + 2, 262))
    label(f, 1200, 380, 'Radicular (segmental) feeders', '根动脉（节段性供血动脉）', RED, 'start', 14, to=(bx + 100, 312))
    label(f, 1215, 540, 'Artery of Adamkiewicz', 'Adamkiewicz 动脉（大前根动脉）', RED, 'start', 14, to=(bx + 110, 626))
    para(f, 1215, 610, 'Usually arises on the left between T8 and L1, joins the anterior spinal artery with a hairpin turn and supplies the cord from T8 to the conus.',
         '多起自左侧 T8–L1 之间，以发夹样弯曲汇入脊髓前动脉，供应 T8 至脊髓圆锥的脊髓。', 260, 13)
    f.save('脊髓的血液供应')


def register(fig):
    fig('01')(fig01); fig('02')(fig02); fig('03')(fig03); fig('04')(fig04); fig('05')(fig05)
