"""Figures 01-04: bony pelvis, sacrum and coccyx, pelvic inlet and outlet, sacroiliac joint surfaces."""
from pelvfig import *  # noqa: F401,F403


def register(fig):

    @fig('01')
    def bony_pelvis():
        f = Fig('01', 1700, 1500, 'Bony pelvis: anterior and posterior views', '骨盆：前面观与后面观')
        K = 2500
        a = Stage(f, 'ant', 0.0, -0.905, 850, 430, K)
        clip_begin(f, 0, 100, 1700, 640); pelvis(a, femora=True); f.end()
        f.bi(850, 128, 'Anterior view', '前面观', 18, INK, 'middle', '700')
        sij = [a.P([-0.054, 0.955, -0.03]), a.P([-0.049, 0.918, -0.03])]
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*sij[0], *sij[1]), '#8c2f39', 3, rough=False)
        cols(f, 60, 190, 62, [
            ('Iliac crest', '髂嵴', pt(a, 'iliac-crest-top')),
            ('Iliac fossa', '髂窝', pt(a, 'iliac-fossa')),
            ('Anterior superior iliac spine (ASIS)', '髂前上棘', pt(a, 'asis')),
            ('Sacroiliac joint', '骶髂关节', a.P([-0.052, 0.936, -0.03])),
            ('Anterior inferior iliac spine (AIIS)', '髂前下棘', pt(a, 'aiis')),
            ('Head of femur in the acetabulum', '股骨头位于髋臼内', pt(a, 'femoral-head')),
            ('Obturator foramen', '闭孔', pt(a, 'obturator-foramen')),
            ('Ischial tuberosity', '坐骨结节', a.P([-0.045, 0.806, -0.03]))])
        cols(f, 1250, 190, 62, [
            ('L5 vertebra', '第 5 腰椎', a.P([0.03, 0.99, 0])),
            ('Ala of the sacrum', '骶骨翼', pt(a, 'sacral-ala', -1)),
            ('Sacral promontory', '骶骨岬', a.P([0.004, 0.957, 0])),
            ('Arcuate line (pelvic brim)', '弓状线（骨盆缘）', a.P([0.056, 0.905, 0])),
            ('Superior pubic ramus', '耻骨上支', pt(a, 'superior-pubic-ramus', -1)),
            ('Pubic tubercle', '耻骨结节', pt(a, 'pubic-tubercle', -1)),
            ('Pubic symphysis', '耻骨联合', pt(a, 'pubic-symphysis')),
            ('Ischiopubic ramus', '坐骨耻骨支', pt(a, 'ischiopubic-ramus', -1))])

        p = Stage(f, 'post', 0.0, -0.905, 850, 1090, K)
        clip_begin(f, 0, 760, 1700, 680); pelvis(p, femora=True); f.end()
        foramina(p, f)
        f.bi(850, 790, 'Posterior view', '后面观', 18, INK, 'middle', '700')
        cols(f, 60, 850, 66, [
            ('Iliac crest', '髂嵴', pt(p, 'iliac-crest-top', -1)),
            ('Posterior superior iliac spine (PSIS)', '髂后上棘', pt(p, 'psis', -1)),
            ('Posterior inferior iliac spine (PIIS)', '髂后下棘', pt(p, 'piis', -1)),
            ('Greater sciatic notch', '坐骨大切迹', pt(p, 'greater-sciatic-notch', -1)),
            ('Ischial spine', '坐骨棘', pt(p, 'ischial-spine', -1)),
            ('Lesser sciatic notch', '坐骨小切迹', pt(p, 'lesser-sciatic-notch', -1)),
            ('Ischial tuberosity', '坐骨结节', pt(p, 'ischial-tuberosity', -1))])
        cols(f, 1250, 850, 66, [
            ('Spinous process of L5', '第 5 腰椎棘突', pt(p, 'l5-sp')),
            ('Posterior sacral foramina (S1–S4)', '骶后孔（S1–S4）', pt(p, 's1-foramen')),
            ('Median sacral crest', '骶正中嵴', p.P([0.0, 0.915, -0.09])),
            ('Lateral sacral crest', '骶外侧嵴', pt(p, 'lateral-sacral-crest')),
            ('Sacral hiatus', '骶管裂孔', pt(p, 'sacral-hiatus')),
            ('Coccyx', '尾骨', p.P([-0.008, 0.848, -0.07])),
            ('Greater trochanter of the femur', '股骨大转子', pt(p, 'greater-trochanter'))])
        f.save('骨盆前面观与后面观')

    @fig('02')
    def sacrum_coccyx():
        f = Fig('02', 1700, 1020, 'Sacrum and coccyx: pelvic surface and dorsal surface', '骶骨与尾骨：盆面与背面')
        K = 4300
        a = Stage(f, 'ant', 0.0, -0.905, 560, 530, K)
        a.bones(('sacrum', 'coccyx')); foramina(a, f, kind='ant')
        for n in range(1, 4):   # transverse ridges between the fused bodies
            y = (LM[f's{n}-ant'][1] + LM[f's{n + 1}-ant'][1]) / 2 + 0.011
            p0, p1 = a.P([-0.014, y, 0]), a.P([0.014, y, 0])
            f.path('M%.1f,%.1f L%.1f,%.1f' % (*p0, *p1), BONE_E, 1.4, dash='5 4', rough=False)
        f.bi(560, 128, 'Pelvic (anterior) surface', '盆面（前面）', 18, INK, 'middle', '700')
        cols(f, 40, 200, 86, [
            ('Base and sacral promontory', '骶骨底与骶骨岬', a.P([0.0, 0.958, 0])),
            ('Ala of the sacrum', '骶骨翼', a.P([-0.040, 0.955, 0])),
            ('Surface for the ilium (lateral part)', '与髂骨相接的外侧部', a.P([-0.056, 0.935, 0])),
            ('Anterior sacral foramina', '骶前孔', pt(a, 's2-ant')),
            ('Transverse ridges', '横线', a.P([-0.008, 0.913, 0])),
            ('Apex of the sacrum', '骶骨尖', a.P([-0.006, 0.868, 0])),
            ('Sacrococcygeal joint', '骶尾关节', a.P([0.0, 0.862, 0])),
            ('Coccyx (four fused segments)', '尾骨（4 节融合）', a.P([-0.004, 0.845, 0]))], size=14)

        p = Stage(f, 'post', 0.0, -0.905, 1130, 530, K)
        p.bones(('sacrum', 'coccyx')); foramina(p, f)
        mc = [p.P([0, y, 0]) for y in (0.952, 0.935, 0.915, 0.895)]
        f.path('M' + ' L'.join('%.1f,%.1f' % q for q in mc), BONE_E, 5, rough=False, op=0.55)
        for sg in (1, -1):
            lc = [p.P([sg * x, y, 0]) for x, y in ((0.040, 0.942), (0.037, 0.920), (0.031, 0.898), (0.024, 0.880))]
            f.path('M' + ' L'.join('%.1f,%.1f' % q for q in lc), BONE_E, 3, dash='2 5', rough=False, op=0.8)
            ic = [p.P([sg * x, y, 0]) for x, y in ((0.012, 0.945), (0.010, 0.922), (0.009, 0.900), (0.008, 0.882))]
            f.path('M' + ' L'.join('%.1f,%.1f' % q for q in ic), BONE_E, 2, dash='6 4', rough=False, op=0.8)
        hi = [p.P(q) for q in ([-0.007, 0.880, 0], [0, 0.888, 0], [0.007, 0.880, 0], [0.006, 0.868, 0], [-0.006, 0.868, 0])]
        f.path('M' + ' L'.join('%.1f,%.1f' % q for q in hi) + 'Z', '#5c4f38', 1.2, '#8a7a5c', rough=False, op=0.8)
        f.bi(1130, 128, 'Dorsal (posterior) surface', '背面（后面）', 18, INK, 'middle', '700')
        cols(f, 1400, 200, 86, [
            ('Superior articular process (for L5)', '上关节突（接第 5 腰椎）', p.P([-0.022, 0.972, 0])),
            ('Sacral tuberosity (ligaments)', '骶粗隆（韧带附着）', p.P([-0.050, 0.955, 0])),
            ('Median sacral crest', '骶正中嵴', p.P([0.0, 0.935, 0])),
            ('Intermediate sacral crest', '骶中间嵴', p.P([-0.010, 0.922, 0])),
            ('Posterior sacral foramina', '骶后孔', pt(p, 's2-foramen')),
            ('Lateral sacral crest', '骶外侧嵴', p.P([-0.034, 0.909, 0])),
            ('Sacral hiatus', '骶管裂孔', p.P([0.0, 0.876, 0])),
            ('Sacral cornu', '骶角', p.P([-0.008, 0.869, 0])),
            ('Coccygeal cornu', '尾骨角', p.P([-0.012, 0.858, 0]))], size=14)
        for k, n in enumerate(('S1', 'S2', 'S3', 'S4')):
            q = pt(p, f's{k + 1}-foramen', -1); f.text(q[0] - 16, q[1] + 5, n, 13, '#5c4f38', 'end', '700')
        f.save('骶骨与尾骨')

    @fig('03')
    def inlet_outlet():
        f = Fig('03', 1700, 1000, 'Pelvic inlet and outlet: from above and in the right half of the pelvis', '骨盆上口与下口：上面观与右半骨盆内侧面观')
        s = Stage(f, 'sup', 0.0, 0.015, 400, 500, 2300)
        s.bones(('hip-bone', 'hip-bone-left'), fill=SHADE); s.bones(('sacrum',))
        ring = [[0, 0.958, -0.006], [-0.028, 0.955, -0.019], [-0.049, 0.94, -0.022], [-0.056, 0.915, -0.004], [-0.052, 0.89, 0.010],
                [-0.040, 0.868, 0.019], [-0.024, 0.858, 0.025], [-0.010, 0.855, 0.030], [0, 0.853, 0.031]]
        full = [s.P(q) for q in ring] + [s.P(mirror(q)) for q in reversed(ring[:-1])]
        f.path(blob(full, 0.4), '#8c2f39', 3.2, '#fcfaf4', rough=False)
        f.bi(400, 128, 'From above (anterior at the top)', '上面观（前方在上）', 18, INK, 'middle', '700')
        f.bi(400, 440, 'Pelvic inlet', '骨盆上口', 16, '#8c2f39', 'middle', '700')
        label(f, 40, 215, 'Pubic crest and symphysis', '耻骨嵴与耻骨联合', GREY, 'start', 14, to=s.P([0, 0.853, 0.045]))
        label(f, 470, 215, 'Pectineal line', '耻骨梳', GREY, 'start', 14, to=s.P(ring[5]))
        label(f, 40, 730, 'Iliac fossa (greater pelvis)', '髂窝（大骨盆）', GREY, 'start', 14, to=s.P([0.095, 0.96, 0.0]))
        label(f, 300, 800, 'Ala of the sacrum', '骶骨翼', GREY, 'start', 14, to=s.P([0.03, 0.955, -0.03]))
        label(f, 480, 730, 'Sacral promontory', '骶骨岬', GREY, 'start', 14, to=s.P([-0.004, 0.958, -0.009]))
        label(f, 560, 800, 'Arcuate line of the ilium', '髂骨弓状线', GREY, 'start', 14, to=s.P(ring[3]))
        note(f, 40, 900, ['Red line: linea terminalis, the rim of the pelvic inlet.'], ['红线：界线，即骨盆上口的边缘。'], col='#8c2f39')

        m = Stage(f, 'med', 0.025, -0.905, 1275, 520, 2900)
        hemi(m)
        prom, sym_top, sym_bot, tip = m.P([0, 0.958, -0.004]), m.P([0, 0.855, 0.040]), m.P([0, 0.832, 0.048]), pt(m, 'coccyx-tip')
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*prom, *sym_top), '#8c2f39', 3, rough=False)
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*tip, *sym_bot), '#1f5f8b', 3, dash='9 6', rough=False)
        f.bi(1250, 128, 'Right half, seen from the midline (anterior on the left)', '右半骨盆内侧面观（前方在左）', 18, INK, 'middle', '700')
        q = m.P([0, 0.962, 0.042]); f.bi(q[0], q[1], 'Greater pelvis', '大骨盆', 14, INK, 'middle', '700')
        q = m.P([0, 0.892, -0.012]); f.bi(q[0], q[1], 'Lesser pelvis', '小骨盆', 14, INK, 'middle', '700')
        cols(f, 770, 330, 120, [('Pelvic inlet (plane of the brim)', '骨盆上口平面', ((prom[0] + sym_top[0]) / 2, (prom[1] + sym_top[1]) / 2)),
                               ('Pubic symphysis (cut)', '耻骨联合（断面）', m.P([0, 0.843, 0.047])),
                               ('Pelvic outlet', '骨盆下口', (sym_bot[0] + 60, sym_bot[1]))], size=14)
        cols(f, 1510, 215, 92, [('L5 vertebra (cut)', '第 5 腰椎（断面）', m.P([0, 0.985, -0.02])),
                               ('Sacral promontory', '骶骨岬', prom),
                               ('Sacrum (cut)', '骶骨（断面）', m.P([0, 0.925, -0.06])),
                               ('Ischial spine', '坐骨棘', pt(m, 'ischial-spine')),
                               ('Tip of the coccyx', '尾骨尖', tip),
                               ('Ischial tuberosity', '坐骨结节', m.P([-0.05, 0.806, -0.035]))], size=14)
        note(f, 770, 870, ['In standing, the ASIS and the pubic tubercles lie in one vertical plane,',
                           'and the inlet slopes about half a right angle to the horizontal.'],
             ['站立时髂前上棘与耻骨结节位于同一冠状面，', '骨盆上口与水平面约成半个直角。'])
        f.save('骨盆上口与下口')
