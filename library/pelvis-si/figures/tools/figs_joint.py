"""Figures 04-07: sacroiliac joint surfaces, ligaments (posterior and medial views), muscles that cross the joint."""
from pelvfig import *  # noqa: F401,F403

EAR = [[-0.058, 0.955], [-0.046, 0.953], [-0.037, 0.944], [-0.034, 0.930], [-0.040, 0.916], [-0.052, 0.906], [-0.066, 0.899],
       [-0.068, 0.908], [-0.056, 0.916], [-0.048, 0.925], [-0.047, 0.934], [-0.051, 0.941], [-0.059, 0.945]]   # (z, y): ear-shaped joint surface, convex forward
TUB = [[-0.058, 0.936], [-0.066, 0.944], [-0.078, 0.946], [-0.086, 0.938], [-0.084, 0.925], [-0.072, 0.918], [-0.062, 0.924]]   # tuberosity in its concavity


def ear(st, f, col='#8c2f39', fill='#e7b7b0', dz=0.0):
    pts = [st.P([-0.05, y, z + dz]) for z, y in EAR]
    f.path(blob(pts, 0.45), col, 2, fill, rough=False, op=0.9)
    return pts


def register(fig):

    @fig('04')
    def si_joint():
        f = Fig('04', 1700, 1080, 'Sacroiliac joint: the two auricular surfaces and a horizontal section', '骶髂关节：两个耳状面与水平断面')
        K = 3900
        m = Stage(f, 'med', 0.035, -0.915, 330, 520, K)
        clip_begin(f, 30, 160, 610, 720); m.bones(('hip-bone',)); f.end()
        ear(m, f)
        tub = [m.P([-0.05, y, z]) for z, y in TUB]
        f.path(blob(tub, 0.45), LIG, 1.6, '#c9d6db', dash='5 4', rough=False, op=0.85)
        f.bi(330, 128, 'Right ilium, medial side', '右髂骨内侧面', 18, INK, 'middle', '700')
        label(f, 40, 890, 'Auricular surface of the ilium', '髂骨耳状面', '#8c2f39', 'start', 14, to=m.P([-0.05, 0.912, -0.047]))
        label(f, 330, 890, 'Iliac tuberosity (interosseous ligament)', '髂粗隆（骨间韧带附着）', LIG, 'start', 14, to=m.P([-0.05, 0.932, -0.074]))
        label(f, 330, 960, 'Greater sciatic notch', '坐骨大切迹', GREY, 'start', 14, to=m.P([-0.05, 0.903, -0.036]))

        l = Stage(f, 'lat', -0.055, -0.915, 880, 520, K)
        l.bones(('l5', 'sacrum', 'coccyx'))
        ear(l, f)
        tub = [l.P([-0.05, y, z]) for z, y in TUB]
        f.path(blob(tub, 0.45), LIG, 1.6, '#c9d6db', dash='5 4', rough=False, op=0.85)
        f.bi(880, 128, 'Sacrum, right side (anterior on the right)', '骶骨右侧面（前方在右）', 18, INK, 'middle', '700')
        label(f, 640, 890, 'Auricular surface of the sacrum (S1–S3)', '骶骨耳状面（S1–S3）', '#8c2f39', 'start', 14, to=l.P([-0.05, 0.912, -0.047]))
        label(f, 640, 960, 'Sacral tuberosity', '骶粗隆', LIG, 'start', 14, to=l.P([-0.05, 0.932, -0.074]))
        label(f, 930, 960, 'Sacral promontory', '骶骨岬', GREY, 'start', 14, to=l.P([0, 0.958, -0.006]))
        label(f, 1150, 250, 'L5 vertebra', '第 5 腰椎', GREY, 'start', 14, to=l.P([0, 0.985, -0.005]))
        label(f, 660, 800, 'Coccyx', '尾骨', GREY, 'start', 14, to=l.P([0, 0.845, -0.075]))

        # Horizontal section (schematic): sacrum wedged between the ilia, seen from above, anterior at the top
        cx, cy = 1440, 430
        f.bi(cx, 128, 'Horizontal section at S1–S2 (schematic)', 'S1–S2 平面水平断面（示意）', 18, INK, 'middle', '700')
        sac = [(cx - 95, cy - 70), (cx + 95, cy - 70), (cx + 70, cy + 40), (cx + 30, cy + 90), (cx - 30, cy + 90), (cx - 70, cy + 40)]
        f.path('M' + ' L'.join('%.1f,%.1f' % q for q in sac) + 'Z', BONE_E, 1.8, BONE)
        for sg in (1, -1):
            il = [(cx + sg * 108, cy - 95), (cx + sg * 205, cy - 60), (cx + sg * 180, cy + 110), (cx + sg * 120, cy + 150), (cx + sg * 60, cy + 130),
                  (cx + sg * 95, cy + 60)]
            f.path('M' + ' L'.join('%.1f,%.1f' % q for q in il) + 'Z', BONE_E, 1.8, SHADE)
            f.path('M%.1f,%.1f L%.1f,%.1f' % (cx + sg * 101, cy - 66, cx + sg * 86, cy + 2), '#8c2f39', 5, rough=False)        # synovial part
            for k in range(5):                                                                                              # interosseous ligament
                y = cy + 16 + k * 16
                f.raw(f'<path d="M{cx + sg * (78 - k * 9):.1f},{y:.1f} L{cx + sg * (100 - k * 7):.1f},{y + 10:.1f}" stroke="{LIG}" stroke-width="4" stroke-linecap="round"/>')
            f.raw(f'<path d="M{cx + sg * 70:.1f},{cy - 78:.1f} L{cx + sg * 135:.1f},{cy - 96:.1f}" stroke="{LIG}" stroke-width="5" stroke-linecap="round"/>')   # anterior ligament
            f.raw(f'<path d="M{cx + sg * 20:.1f},{cy + 98:.1f} Q{cx + sg * 60:.1f},{cy + 160:.1f} {cx + sg * 112:.1f},{cy + 156:.1f}" stroke="{LIG}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        f.bi(cx, cy - 8, 'Sacrum', '骶骨', 15, INK, 'middle', '700')
        f.bi(cx - 165, cy + 40, 'Ilium', '髂骨', 14, INK, 'middle', '700'); f.bi(cx + 165, cy + 40, 'Ilium', '髂骨', 14, INK, 'middle', '700')
        f.text(cx, cy - 120, 'anterior', 13, ZH, 'middle', '400'); f.text(cx, cy - 104, '前', 12, ZH, 'middle', '400', 'zh-CN')
        rows = [('1', 'Anterior sacroiliac ligament', '骶髂前韧带', LIG, (cx - 118, cy - 112)),
                ('2', 'Synovial part: the two auricular surfaces', '滑膜部：两个耳状面', '#8c2f39', (cx - 118, cy - 30)),
                ('3', 'Interosseous sacroiliac ligament', '骶髂骨间韧带', LIG, (cx - 112, cy + 62)),
                ('4', 'Posterior sacroiliac ligament', '骶髂后韧带', LIG, (cx - 78, cy + 172))]
        for k, (n, en, zh, col, at) in enumerate(rows):
            tag(f, at[0], at[1], n, col, 11)
            tag(f, 1242, 664 + k * 64, n, col, 11); f.bi(1264, 669 + k * 64, en, zh, 14, col, 'start', '600')
        note(f, 1230, 940, ['Front part: a synovial joint. Behind it: a syndesmosis.'], ['前部是滑膜关节，后部是韧带联合。'])
        f.save('骶髂关节的关节面与水平断面')

    @fig('05')
    def ligaments_posterior():
        f = Fig('05', 1700, 1120, 'Ligaments of the pelvis, posterior view: superficial on the left, deep on the right', '骨盆韧带后面观：左侧为浅层，右侧为深层')
        K = 3100
        p = Stage(f, 'post', 0.0, -0.905, 850, 600, K)
        clip_begin(f, 0, 110, 1700, 960); pelvis(p, femora=True); f.end()
        foramina(p, f)
        P3 = lambda x, y: p.P([x, y, -0.08])
        # LEFT side of the body (image left): superficial ligaments
        band2(f, [P3(0.050, 0.990), P3(0.045, 0.998)], [P3(0.078, 0.992), P3(0.082, 1.004)], LIG)                                   # iliolumbar
        band2(f, [P3(0.043, 0.953), P3(0.049, 0.950)], [P3(0.026, 0.893), P3(0.034, 0.890)], '#b0572f')                             # long posterior SI
        stl_o = [P3(0.048, 0.940), P3(0.040, 0.915), P3(0.032, 0.892), P3(0.022, 0.872), P3(0.012, 0.852)]
        stl_i = [P3(0.060, 0.815), P3(0.056, 0.812), P3(0.052, 0.809), P3(0.048, 0.806), P3(0.044, 0.805)]
        band2(f, stl_o, stl_i, LIG, op=0.75)                                                                                         # sacrotuberous
        # RIGHT side of the body (image right): deep ligaments
        band2(f, [P3(-0.026, 0.948), P3(-0.026, 0.938), P3(-0.025, 0.928)], [P3(-0.047, 0.962), P3(-0.049, 0.950), P3(-0.048, 0.940)], '#3f6a7a', op=0.9)   # short posterior / interosseous
        ssl_o = [P3(-0.030, 0.890), P3(-0.024, 0.876), P3(-0.016, 0.862), P3(-0.010, 0.850)]
        ssl_i = [P3(-0.047, 0.870), P3(-0.047, 0.867), P3(-0.047, 0.864), P3(-0.047, 0.862)]
        band2(f, ssl_o, ssl_i, '#7a5ea8', op=0.85)                                                                                   # sacrospinous
        stl2_o = [P3(-0.046, 0.936), P3(-0.012, 0.850)]; stl2_i = [P3(-0.058, 0.813), P3(-0.045, 0.805)]
        f.path('M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' % (*stl2_o[0], *stl2_i[0], *stl2_i[1], *stl2_o[1]), LIG, 1.6, 'none', dash='7 5', rough=False)
        f.bi(430, 150, 'Left: superficial layer', '左侧：浅层', 17, INK, 'middle', '700')
        f.bi(1270, 150, 'Right: deep layer', '右侧：深层', 17, INK, 'middle', '700')
        cols(f, 40, 250, 120, [
            ('Iliolumbar ligament', '髂腰韧带', P3(0.066, 0.998)),
            ('Posterior superior iliac spine', '髂后上棘', P3(0.046, 0.955)),
            ('Long posterior sacroiliac ligament', '骶髂后长韧带', P3(0.037, 0.922)),
            ('Sacrotuberous ligament', '骶结节韧带', P3(0.045, 0.860)),
            ('Ischial tuberosity', '坐骨结节', P3(0.052, 0.806))], col=INK)
        cols(f, 1290, 250, 120, [
            ('Short posterior sacroiliac ligament', '骶髂后短韧带', P3(-0.040, 0.950)),
            ('Interosseous ligament lies deeper', '骶髂骨间韧带在更深处', P3(-0.047, 0.944)),
            ('Greater sciatic foramen (GSF)', '坐骨大孔', P3(-0.058, 0.902)),
            ('Sacrospinous ligament', '骶棘韧带', P3(-0.036, 0.872)),
            ('Ischial spine', '坐骨棘', P3(-0.047, 0.866)),
            ('Lesser sciatic foramen (LSF)', '坐骨小孔', P3(-0.044, 0.842)),
            ('Sacrotuberous ligament (outline)', '骶结节韧带（轮廓）', P3(-0.052, 0.825))], col=INK)
        f.save('骨盆韧带后面观')

    @fig('06')
    def ligaments_medial():
        f = Fig('06', 1700, 1060, 'Right half of the pelvis from the midline: ligaments and the two sciatic foramina', '右半骨盆内侧面观：韧带与坐骨大、小孔')
        K = 3700
        m = Stage(f, 'med', 0.025, -0.905, 800, 560, K)
        hemi(m)
        M = lambda z, y: m.P([-0.04, y, z])
        # sacrotuberous (behind), then sacrospinous
        band2(f, [M(-0.088, 0.930), M(-0.090, 0.905), M(-0.088, 0.880), M(-0.080, 0.858)], [M(-0.048, 0.812), M(-0.044, 0.808), M(-0.040, 0.805), M(-0.036, 0.803)], LIG, op=0.7)
        band2(f, [M(-0.082, 0.886), M(-0.080, 0.872), M(-0.076, 0.858)], [M(-0.054, 0.868), M(-0.053, 0.865), M(-0.053, 0.862)], '#7a5ea8', op=0.9)
        # anterior sacroiliac ligament across the front of the joint
        band2(f, [M(-0.020, 0.952), M(-0.030, 0.935), M(-0.040, 0.918)], [M(-0.006, 0.942), M(-0.014, 0.925), M(-0.024, 0.910)], '#3f6a7a', op=0.9)
        # piriformis leaving through the greater sciatic foramen (schematic stub)
        pir = [M(-0.070, 0.915), M(-0.058, 0.905), M(-0.046, 0.895), M(-0.040, 0.888), M(-0.046, 0.880), M(-0.060, 0.886), M(-0.074, 0.895)]
        f.path(blob(pir, 0.5), COLOR['piriformis'], 1.6, tint(COLOR['piriformis']), op=0.8)
        f.bi(800, 128, 'Anterior on the left, posterior on the right', '前方在左，后方在右', 17, INK, 'middle', '700')
        cols(f, 40, 240, 105, [
            ('Iliac fossa', '髂窝', M(0.030, 0.965)),
            ('Anterior sacroiliac ligament', '骶髂前韧带', M(-0.020, 0.932)),
            ('Arcuate line', '弓状线', M(0.000, 0.905)),
            ('Obturator foramen', '闭孔', M(0.022, 0.838)),
            ('Pubic symphysis (cut surface)', '耻骨联合（断面）', M(0.047, 0.843)),
            ('Ischial tuberosity', '坐骨结节', M(-0.030, 0.806))], col=INK)
        cols(f, 1260, 220, 96, [
            ('L5 vertebra (cut)', '第 5 腰椎（断面）', M(-0.030, 0.985)),
            ('Sacrum (cut)', '骶骨（断面）', M(-0.070, 0.930)),
            ('Piriformis in the greater sciatic foramen', '梨状肌穿过坐骨大孔', M(-0.060, 0.900)),
            ('Greater sciatic foramen (GSF)', '坐骨大孔', M(-0.040, 0.878)),
            ('Sacrospinous ligament to the ischial spine', '骶棘韧带，止于坐骨棘', M(-0.068, 0.868)),
            ('Lesser sciatic foramen (LSF)', '坐骨小孔', M(-0.054, 0.846)),
            ('Sacrotuberous ligament', '骶结节韧带', M(-0.066, 0.840)),
            ('Coccyx', '尾骨', M(-0.074, 0.845))], col=INK)
        f.save('右半骨盆内侧面的韧带与坐骨孔')

    @fig('07')
    def muscles():
        f = Fig('07', 1700, 1180, 'Five muscles that cross or brace the sacroiliac joint, posterior view', '跨过或加固骶髂关节的五块肌肉：后面观')
        K = 2750
        p = Stage(f, 'post', 0.0, -0.88, 560, 640, K)
        clip_begin(f, 0, 110, 1120, 1010)
        p.bones(('l3', 'l4')); pelvis(p, femora=True)
        P3 = lambda x, y: p.P([x, y, -0.08])
        # body left (image left): deep muscles
        p.muscle('piriformis-left', op=0.85); p.muscle('coccygeus-left', op=0.85)
        mf = [P3(0.004, 0.885), P3(0.018, 0.893), P3(0.034, 0.925), P3(0.042, 0.955), P3(0.036, 0.985), P3(0.022, 1.02), P3(0.006, 1.03), P3(0.004, 0.96)]
        f.path(blob(mf, 0.4), COLOR['multifidus'], 1.6, tint(COLOR['multifidus']), op=0.8)
        # body right (image right): superficial muscles
        p.muscle('biceps-femoris-long-head', op=0.8); p.muscle('gluteus-maximus', op=0.62)
        f.end()
        oi(f, [P3(-0.050, 0.962), P3(-0.036, 0.918), P3(-0.016, 0.862)], [P3(-0.128, 0.790), P3(-0.120, 0.752)])
        oi(f, [P3(0.024, 0.916), P3(0.020, 0.893)], [P3(0.128, 0.868)])
        oi(f, [P3(0.047, 0.866)], [P3(0.013, 0.856), P3(0.009, 0.842)])
        oi(f, [P3(0.022, 0.898), P3(0.038, 0.948)], [P3(0.004, 0.972), P3(0.004, 1.006)])
        area(f, [P3(-0.052, 0.808)], ORIGIN_C); q = P3(-0.052, 0.808); tag(f, q[0] + 24, q[1] + 4, 'O', ORIGIN_C)
        for mid, at in (('gluteus-maximus', P3(-0.095, 0.880)), ('biceps-femoris-long-head', P3(-0.085, 0.730)), ('piriformis', P3(0.085, 0.893)),
                        ('coccygeus', P3(0.030, 0.846)), ('multifidus', P3(0.020, 0.995))):
            tag(f, at[0], at[1], LETTER[mid], COLOR[mid], 15)
        f.bi(280, 150, 'Left: deep muscles', '左侧：深层肌', 16, INK, 'middle', '700')
        f.bi(840, 150, 'Right: superficial muscles', '右侧：浅层肌', 16, INK, 'middle', '700')
        yy = legend_oi(f, 1150, 190, [
            ('gluteus-maximus', 'posterior ilium, sacrum, coccyx, sacrotuberous ligament', '髂骨后部、骶骨、尾骨、骶结节韧带', 'iliotibial tract and gluteal tuberosity', '髂胫束与臀肌粗隆'),
            ('piriformis', 'pelvic surface of the sacrum, S2–S4', '骶骨盆面，S2–S4', 'apex of the greater trochanter', '股骨大转子尖'),
            ('coccygeus', 'ischial spine', '坐骨棘', 'side of the coccyx and the S5 segment', '尾骨侧缘与第 5 骶椎'),
            ('multifidus', 'back of the sacrum, PSIS, posterior sacroiliac ligament', '骶骨背面、髂后上棘、骶髂后韧带', 'spinous processes 2–5 levels above', '上方 2–5 个节段的棘突'),
            ('biceps-femoris-long-head', 'ischial tuberosity, with the sacrotuberous ligament', '坐骨结节，与骶结节韧带相续', 'head of the fibula (below this figure)', '腓骨头（本图下方未画出）')])
        key_oi(f, 60, 1100)
        note(f, 1150, yy + 4, ['Gluteus maximus also arises from the thoracolumbar fascia', '(not drawn).'],
             ['臀大肌还起自胸腰筋膜', '（图中未画）。'])
        f.save('跨过骶髂关节的肌肉')
