"""Figures 10-14: nutation and counternutation, form and force closure, pelvic tilt, provocation tests, acupoints."""
from pelvfig import *  # noqa: F401,F403

TAUT, SLACK = '#b03a2e', '#9aa3a6'


def lig(f, a, b, taut):
    if taut: f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{TAUT}" stroke-width="7" stroke-linecap="round"/>')
    else:
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy)
        c1 = (a[0] + dx / 4 - dy / n * 12, a[1] + dy / 4 + dx / n * 12); c2 = (a[0] + 3 * dx / 4 + dy / n * 12, a[1] + 3 * dy / 4 - dx / n * 12)
        f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{c1[0]:.1f},{c1[1]:.1f} {mx:.1f},{my:.1f} Q{c2[0]:.1f},{c2[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{SLACK}" stroke-width="5" stroke-dasharray="3 6" stroke-linecap="round"/>')


def register(fig):

    @fig('10')
    def nutation():
        f = Fig('10', 1700, 1080, 'Nutation and counternutation of the sacrum, right lateral view', '骶骨的点头与反点头：右侧面观')
        K = 3300
        for k, (cx, nut) in enumerate(((440, True), (1230, False))):
            l = Stage(f, 'lat', -0.03, -0.90, cx, 600, K)
            L = lambda z, y: l.P([0, y, z])
            l.bones(('l5', 'sacrum', 'coccyx'))
            l.bones(('hip-bone',), op=0.45, fill=SHADE)
            # ligaments: long posterior SI (PSIS → S3–S4), sacrotuberous, sacrospinous
            lig(f, L(-0.087, 0.955), L(-0.092, 0.895), not nut)
            lig(f, L(-0.086, 0.888), L(-0.034, 0.806), nut)
            lig(f, L(-0.082, 0.874), L(-0.053, 0.866), nut)
            ax = L(-0.060, 0.925); f.circle(ax[0], ax[1], 7, '#324c44', '#fff', 2)
            pr, co = L(-0.004, 0.960), L(-0.074, 0.836)
            s = 1 if nut else -1
            arc_arrow(f, ax[0], ax[1], math.dist(ax, pr) + 26, -32 - (0 if nut else -26), -32 + s * 26 - (0 if nut else -26), '#1f5f8b', 4)
            arc_arrow(f, ax[0], ax[1], math.dist(ax, co) + 22, 98 - (0 if nut else -22), 98 + s * 22 - (0 if nut else -22), '#1f5f8b', 4)
            f.bi(cx, 140, 'Nutation' if nut else 'Counternutation', '点头' if nut else '反点头', 20, INK, 'middle', '700')
            f.bi(cx, 186, 'Promontory forward and down, coccyx backward' if nut else 'Promontory backward and up, coccyx forward',
                 '骶骨岬向前下，尾骨向后' if nut else '骶骨岬向后上，尾骨向前', 15, '#1f5f8b', 'middle', '600')
            x0 = cx - 400
            label(f, x0, 330, 'Long posterior sacroiliac ligament:', '骶髂后长韧带：', SLACK if nut else TAUT, 'start', 14, to=L(-0.090, 0.925))
            f.bi(x0, 372, 'slack' if nut else 'taut', '松弛' if nut else '紧张', 14, SLACK if nut else TAUT, 'start', '700')
            label(f, x0, 830, 'Sacrospinous ligament:', '骶棘韧带：', TAUT if nut else SLACK, 'start', 14, to=L(-0.068, 0.870))
            f.bi(x0, 872, 'taut' if nut else 'slack', '紧张' if nut else '松弛', 14, TAUT if nut else SLACK, 'start', '700')
            label(f, x0, 930, 'Sacrotuberous ligament:', '骶结节韧带：', TAUT if nut else SLACK, 'start', 14, to=L(-0.062, 0.850))
            f.bi(x0, 972, 'taut' if nut else 'slack', '紧张' if nut else '松弛', 14, TAUT if nut else SLACK, 'start', '700')
            label(f, cx + 150, 330, 'Sacral promontory', '骶骨岬', GREY, 'start', 14, to=pr)
            label(f, cx + 150, 900, 'Ischial tuberosity', '坐骨结节', GREY, 'start', 14, to=L(-0.034, 0.803))
            label(f, cx + 150, 420, 'Axis (schematic)', '运动轴（示意）', '#324c44', 'start', 14, to=ax)
        f.path('M835,120 L835,1000', '#cfc7b4', 1.2, dash='4 6', rough=False)
        f.bi(1040, 1020, 'Anterior is on the right in both panels. The whole movement is about 2 degrees.', '两图均为前方在右。整个运动只有约 2 度。', 13, ZH, 'middle', '400')
        f.save('骶骨的点头与反点头')

    @fig('11')
    def closure():
        f = Fig('11', 1700, 1100, 'Form closure and force closure of the sacroiliac joint', '骶髂关节的形闭合与力闭合')
        a = Stage(f, 'ant', 0.0, -0.905, 420, 560, 2350)
        clip_begin(f, 30, 120, 800, 860); pelvis(a, femora=True); f.end()
        A = lambda x, y: a.P([x, y, 0])
        for sg in (1, -1):
            p0, p1 = A(sg * 0.056, 0.958), A(sg * 0.046, 0.915)
            f.path('M%.1f,%.1f L%.1f,%.1f' % (*p0, *p1), '#8c2f39', 4, rough=False)
            q = A(sg * 0.118, 0.935); r = A(sg * 0.066, 0.935); arrow(f, q[0], q[1], r[0], r[1], '#b03a2e', 4)
            q = A(sg * 0.082, 0.780); r = A(sg * 0.080, 0.850); arrow(f, q[0], q[1], r[0], r[1], '#1f5f8b', 4)
        q, r = A(0, 1.035), A(0, 0.968); arrow(f, q[0], q[1], r[0], r[1], '#1f5f8b', 5)
        f.bi(420, 140, 'Form closure: a wedge between the ilia', '形闭合：楔在两块髂骨之间', 18, INK, 'middle', '700')
        label(f, 470, 215, 'Body weight on the base of the sacrum', '体重压在骶骨底', '#1f5f8b', 'start', 14)
        label(f, 40, 250, 'Wedge-shaped sacrum; ridged joint surfaces', '楔形骶骨；关节面有嵴和沟', '#8c2f39', 'start', 14, to=A(-0.052, 0.940))
        label(f, 40, 330, 'Compression across the joint (force closure)', '横向压紧关节（力闭合）', '#b03a2e', 'start', 14, to=A(-0.100, 0.935))
        label(f, 40, 930, 'Ground reaction through the femoral heads', '经股骨头传来的地面反力', '#1f5f8b', 'start', 14, to=A(-0.082, 0.800))

        p = Stage(f, 'post', 0.0, -0.905, 1240, 620, 2350)
        clip_begin(f, 850, 120, 820, 880)
        p.bones(('l3', 'l4')); pelvis(p, femora=True)
        P3 = lambda x, y: p.P([x, y, -0.08])
        p.muscle('gluteus-maximus', op=0.5)                                                          # right gluteus maximus (image right)
        lat = [P3(0.175, 1.090), P3(0.120, 1.040), P3(0.050, 0.990), P3(0.0, 0.965), P3(0.0, 1.010), P3(0.060, 1.050), P3(0.150, 1.110)]
        f.path(blob(lat, 0.35), '#2b6c7c', 1.6, tint('#2b6c7c'), op=0.7)                               # left latissimus dorsi (image left)
        tlf = [P3(0.0, 1.03), P3(0.036, 0.975), P3(0.0, 0.905), P3(-0.036, 0.975)]
        f.path('M' + ' L'.join('%.1f,%.1f' % q for q in tlf) + 'Z', '#7d8f2e', 1.6, '#dfe5bf', rough=False, op=0.75)   # thoracolumbar fascia
        es = [P3(0.012, 1.075), P3(0.034, 1.070), P3(0.038, 0.990), P3(0.036, 0.940), P3(0.014, 0.930)]
        f.path('M' + ' L'.join('%.1f,%.1f' % q for q in es) + 'Z', '#6a4fa3', 1.4, tint('#6a4fa3'), rough=False, op=0.55)   # left erector spinae and multifidus
        band2(f, [P3(0.040, 0.930), P3(0.022, 0.872)], [P3(0.058, 0.812), P3(0.046, 0.806)], LIG, op=0.8)              # left sacrotuberous ligament
        bf = [P3(0.046, 0.808), P3(0.062, 0.806), P3(0.092, 0.700), P3(0.076, 0.700)]
        f.path('M' + ' L'.join('%.1f,%.1f' % q for q in bf) + 'Z', COLOR['biceps-femoris-long-head'], 1.4, tint(COLOR['biceps-femoris-long-head']), rough=False, op=0.75)
        q, r = P3(0.105, 1.045), P3(0.030, 0.990); arrow(f, r[0], r[1], q[0], q[1], '#2b6c7c', 4)
        q, r = P3(-0.030, 0.945), P3(-0.100, 0.860); arrow(f, q[0], q[1], r[0], r[1], COLOR['gluteus-maximus'], 4)
        f.end()
        f.bi(1250, 140, 'Force closure: muscles and fascia press the joint together', '力闭合：肌肉与筋膜把关节压紧', 18, INK, 'middle', '700')
        label(f, 1400, 215, 'Erector spinae and multifidus', '竖脊肌与多裂肌', INK, 'start', 13, to=P3(0.026, 1.060))
        label(f, 1400, 290, 'Thoracolumbar fascia', '胸腰筋膜', INK, 'start', 13, to=P3(-0.012, 1.000))
        cols(f, 870, 880, 62, [('Latissimus dorsi (left)', '背阔肌（左）', P3(0.110, 1.060)),
                              ('Sacrotuberous ligament', '骶结节韧带', P3(0.046, 0.860)),
                              ('Biceps femoris, long head', '股二头肌长头', P3(0.074, 0.740))], col=INK, size=13)
        cols(f, 1400, 950, 72, [('Gluteus maximus (right)', '臀大肌（右）', P3(-0.095, 0.880))], col=INK, size=13)
        note(f, 1400, 1030, ['Arrows: the posterior oblique sling.'], ['箭头：后斜链。'], col='#2b6c7c')
        f.path('M830,120 L830,1010', '#cfc7b4', 1.2, dash='4 6', rough=False)
        f.save('形闭合与力闭合')

    @fig('12')
    def pelvic_tilt():
        f = Fig('12', 1700, 1040, 'Anterior and posterior pelvic tilt, right lateral view', '骨盆前倾与后倾：右侧面观')
        K = 2500
        specs = [(300, 0, 'Neutral', '中立位', 'ASIS and pubic symphysis in one vertical plane', '髂前上棘与耻骨联合在同一垂直面'),
                 (850, 13, 'Anterior tilt', '前倾', 'ASIS forward and down; lumbar lordosis increases', '髂前上棘向前下；腰椎前凸加大'),
                 (1400, -13, 'Posterior tilt', '后倾', 'ASIS backward and up; lumbar lordosis flattens', '髂前上棘向后上；腰椎前凸变平')]
        for cx, ang, en, zh, en2, zh2 in specs:
            l = Stage(f, 'lat', 0.0, -0.895, cx, 560, K)
            L = lambda z, y: l.P([0, y, z])
            hip = L(0.004, 0.866)
            clip_begin(f, cx - 270, 240, 540, 620)
            l.bones(('femur',), op=0.55)
            f.g(f'rotate({ang} {hip[0]:.1f} {hip[1]:.1f})')
            l.bones(('l5', 'sacrum', 'coccyx'), fill=SHADE); l.bones(('hip-bone',))
            asis, pub, psis, isch = L(0.055, 0.945), L(0.054, 0.850), L(-0.087, 0.955), L(-0.034, 0.803)
            f.circle(asis[0], asis[1], 7, '#b03a2e', '#fff', 2); f.circle(pub[0], pub[1], 7, '#1f5f8b', '#fff', 2)
            if ang > 0:
                arrow(f, asis[0], asis[1] + 12, asis[0] + 6, asis[1] + 100, '#a8423a', 4)          # hip flexors pull the front down
                arrow(f, psis[0], psis[1] - 10, psis[0] + 6, psis[1] - 100, '#6a4fa3', 4)          # erector spinae pull the back up
            if ang < 0:
                arrow(f, pub[0], pub[1] - 12, pub[0] - 4, pub[1] - 100, '#2b6c7c', 4)              # abdominal muscles lift the pubis
                arrow(f, isch[0], isch[1] + 10, isch[0] + 4, isch[1] + 52, '#c96f3b', 4)           # gluteus maximus and hamstrings pull the ischium down
            f.end(); f.end()
            f.path(f'M{pub[0]:.1f},260 L{pub[0]:.1f},840', '#8c8778', 1.4, dash='5 6', rough=False)
            f.circle(hip[0], hip[1], 5, '#324c44', '#fff', 1.5)
            f.bi(cx, 140, en, zh, 20, INK, 'middle', '700'); f.bi(cx, 196, en2, zh2, 14, ZH, 'middle', '600')
        rows = [('#a8423a', 'Hip flexors pull the front of the pelvis down', '屈髋肌把骨盆前部向下拉', 600),
                ('#6a4fa3', 'Erector spinae pull the back of the pelvis up', '竖脊肌把骨盆后部向上拉', 600),
                ('#2b6c7c', 'Abdominal muscles lift the pubis', '腹肌把耻骨向上提', 1150),
                ('#c96f3b', 'Gluteus maximus and hamstrings pull the ischium down', '臀大肌和腘绳肌把坐骨向下拉', 1150)]
        for k, (col, en, zh, x) in enumerate(rows):
            y = 890 + (k % 2) * 52
            arrow(f, x, y - 5, x + 40, y - 5, col, 4); f.bi(x + 52, y, en, zh, 14, col, 'start', '600')
        f.circle(60, 885, 7, '#b03a2e', '#fff', 2); f.bi(76, 890, 'ASIS', '髂前上棘', 14, '#b03a2e', 'start', '600')
        f.circle(60, 937, 7, '#1f5f8b', '#fff', 2); f.bi(76, 942, 'Pubic symphysis', '耻骨联合', 14, '#1f5f8b', 'start', '600')
        f.bi(300, 890, 'Anterior is on the right.', '前方在右。', 13, ZH, 'start', '400')
        f.save('骨盆前倾与后倾')

    @fig('13')
    def provocation_tests():
        f = Fig('13', 1700, 1010, 'Five pain provocation tests for the sacroiliac joint', '骶髂关节的五项疼痛激发试验')
        W = 328
        tests = [('1 Distraction', '1 分离试验', 'Supine. Press both ASIS backward and outward.', '仰卧。把两侧髂前上棘向后外方推。', '0.60 / 0.81'),
                 ('2 Compression', '2 挤压试验', 'Side-lying. Press the upper iliac crest toward the lower one.', '侧卧。把上方髂嵴压向下方髂嵴。', '0.69 / 0.69'),
                 ('3 Thigh thrust', '3 大腿推压试验', 'Supine, hip flexed 90°. Push backward along the femur.', '仰卧，屈髋 90°。沿股骨向后推。', '0.88 / 0.69'),
                 ('4 Sacral thrust', '4 骶骨推压试验', 'Prone. Push the sacrum forward.', '俯卧。把骶骨向前推。', '0.63 / 0.75'),
                 ('5 Gaenslen test', '5 Gaenslen 试验', 'Supine. One hip fully flexed, the other extended.', '仰卧。一侧髋完全屈曲，另一侧后伸。', '0.50–0.53 / 0.71–0.77')]
        F = '#b03a2e'
        for k, (en, zh, how_en, how_zh, ss) in enumerate(tests):
            x0 = 30 + k * W; cx = x0 + W / 2
            f.box(x0 + 6, 120, W - 12, 640, '#cfc7b4', '#fffdf7')
            f.bi(cx, 160, en, zh, 17, INK, 'middle', '700')
            if k < 2:
                a = Stage(f, 'ant', 0.0, -0.91, cx, 400, 1000)
                pelvis(a, l5=False)
                A = lambda x, y: a.P([x, y, 0])
                for sg in (1, -1):
                    if k == 0: q, r = A(sg * 0.105, 0.950), A(sg * 0.150, 0.975)
                    else: q, r = A(sg * 0.165, 0.985), A(sg * 0.118, 0.985)
                    arrow(f, q[0], q[1], r[0], r[1], F, 4.5)
            else:
                l = Stage(f, 'lat', -0.01, -0.91, cx - (20 if k != 3 else -10), 400, 1100)
                L = lambda z, y: l.P([0, y, z])
                l.bones(('sacrum', 'coccyx'), fill=SHADE); l.bones(('hip-bone',))
                hip = L(0.004, 0.866)
                def thigh(ang, col=BONE_E):   # femur as a bar from the hip joint; 0 = pointing down, 90 = pointing forward
                    e = (hip[0] + 118 * math.sin(math.radians(ang)), hip[1] + 118 * math.cos(math.radians(ang)))
                    f.raw(f'<path d="M{hip[0]:.1f},{hip[1]:.1f} L{e[0]:.1f},{e[1]:.1f}" stroke="{col}" stroke-width="20" stroke-linecap="round" opacity=".9"/>'
                          f'<path d="M{hip[0]:.1f},{hip[1]:.1f} L{e[0]:.1f},{e[1]:.1f}" stroke="{BONE}" stroke-width="16" stroke-linecap="round"/>')
                    return e
                if k == 2:
                    e = thigh(90); arrow(f, e[0] + 70, e[1], e[0] + 14, e[1], F, 4.5)
                if k == 3:
                    thigh(0); q, r = L(-0.150, 0.915), L(-0.098, 0.915); arrow(f, q[0], q[1], r[0], r[1], F, 4.5)
                if k == 4:
                    thigh(-25); thigh(140)
                    arc_arrow(f, hip[0], hip[1], 100, 208, 232, F, 4.5); arc_arrow(f, hip[0], hip[1], 100, -58, -84, F, 4.5)
                f.circle(hip[0], hip[1], 5, '#324c44', '#fff', 1.5)
            for j, ln in enumerate(wrap(how_en, 34)): f.text(cx, 600 + j * 20, ln, 13.5, INK, 'middle', '600')
            for j, ln in enumerate(wrap(how_zh, 19)): f.text(cx, 664 + j * 19, ln, 13, ZH, 'middle', '400', 'zh-CN')
            f.bi(cx, 718, 'Sensitivity / specificity: ' + ss, '敏感度 / 特异度：' + ss, 12.5, '#1f5f8b', 'middle', '700')
        f.box(36, 790, 1628, 120, '#1f5f8b', '#f3f7fa')
        f.bi(60, 826, 'Positive test: it reproduces the patient\'s familiar pain. Three or more positive of the five: sensitivity 0.91, specificity 0.78.',
             '阳性：诱发出患者熟悉的疼痛。五项中三项或以上阳性：敏感度 0.91，特异度 0.78。', 14.5, INK, 'start', '600')
        f.bi(60, 880, 'Two positive of tests 1–4: sensitivity 0.88, specificity 0.78. All tests negative: the joint is an unlikely source.',
             '第 1–4 项中两项阳性：敏感度 0.88，特异度 0.78。全部阴性：疼痛不太可能来自骶髂关节。', 14.5, INK, 'start', '600')
        f.bi(60, 938, 'Red arrows: the examiner\'s force. Pelvis drawn upright for all tests; values from one diagnostic-accuracy study.',
             '红色箭头：检查者施力方向。各试验的骨盆均按直立位画出；数值来自同一项诊断准确性研究。', 12.5, ZH, 'start', '400')
        f.save('骶髂关节的五项激发试验')

    @fig('14')
    def acupoints():
        f = Fig('14', 1700, 1160, 'Acupoints over the sacrum on the local anatomy', '骶部穴位与局部解剖')
        CUN = 0.021   # schematic B-cun for this model (same value as the lumbar chapter)
        K = 4700
        p = Stage(f, 'post', 0.0, -0.915, 560, 600, K)
        clip_begin(f, 30, 120, 1060, 835)
        pelvis(p, op=0.85); foramina(p, f)
        P3 = lambda x, y: p.P([x, y, -0.09])
        for xc, col, dash in ((0, '#7a3e9d', None), (1.5, '#1f5f8b', None), (3.0, '#1f5f8b', '8 5')):
            for sg in ((1, -1) if xc else (1,)):
                q, r = P3(sg * xc * CUN, 1.005), P3(sg * xc * CUN, 0.868)
                f.path('M%.1f,%.1f L%.1f,%.1f' % (*q, *r), col, 2.0, dash=dash, rough=False, op=0.8)
        f.end()
        Y = {1: 0.934, 2: 0.908, 3: 0.889, 4: 0.877}
        FX = {1: 0.022, 2: 0.0185, 3: 0.016, 4: 0.013}
        pts = {'BL27': (1.5 * CUN, Y[1]), 'BL28': (1.5 * CUN, Y[2]), 'BL31': (FX[1], Y[1]), 'BL32': (FX[2], Y[2]), 'BL33': (FX[3], Y[3]),
               'BL34': (FX[4], Y[4]), 'BL53': (3 * CUN, Y[2]), 'GV2': (0, 0.874)}
        side = {'BL27': 1, 'BL28': 1, 'BL53': 1, 'BL31': -1, 'BL32': -1, 'BL33': -1, 'BL34': -1, 'GV2': 1}   # 1 = body left (image left)
        for code, (x, y) in pts.items():
            q = P3(side[code] * x, y); f.circle(q[0], q[1], 7, '#c0392b', '#fff', 2)
            dx, anc = (-12, 'end') if (side[code] == 1 and code != 'GV2') else (12, 'start')
            if code == 'GV2': dx, anc = 0, 'middle'
            f.raw(f'<text x="{q[0] + dx:.1f}" y="{q[1] + (5 if dx else 24):.1f}" font-size="13" fill="#a3271a" text-anchor="{anc}" font-weight="700" stroke="#fcfaf4" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{code}</text>')
        q = P3(3 * CUN, Y[4]); f.circle(q[0], q[1], 5, '#9aa3a6', '#fff', 1.6); f.text(q[0] - 10, q[1] + 5, 'BL54', 12, '#6b706a', 'end', '700')
        label(f, 60, 250, 'Posterior superior iliac spine', '髂后上棘', GREY, 'start', 13, to=P3(0.046, 0.955))
        label(f, 760, 250, 'Median sacral crest', '骶正中嵴', GREY, 'start', 13, to=P3(0.0, 0.945))
        label(f, 760, 890, 'Sacral hiatus', '骶管裂孔', GREY, 'start', 13, to=P3(-0.003, 0.872))
        label(f, 60, 890, 'Coccyx', '尾骨', GREY, 'start', 13, to=P3(0.004, 0.858))
        rows = [('BL27', 'Xiaochangshu', '小肠俞', 'level with the 1st sacral foramen, 1.5 cun from the median sacral crest', '横平第 1 骶后孔，骶正中嵴旁开 1.5 寸'),
                ('BL28', 'Pangguangshu', '膀胱俞', 'level with the 2nd sacral foramen, 1.5 cun from the median sacral crest', '横平第 2 骶后孔，骶正中嵴旁开 1.5 寸'),
                ('BL31', 'Shangliao', '上髎', 'in the 1st posterior sacral foramen', '正对第 1 骶后孔'),
                ('BL32', 'Ciliao', '次髎', 'in the 2nd posterior sacral foramen', '正对第 2 骶后孔'),
                ('BL33', 'Zhongliao', '中髎', 'in the 3rd posterior sacral foramen', '正对第 3 骶后孔'),
                ('BL34', 'Xialiao', '下髎', 'in the 4th posterior sacral foramen', '正对第 4 骶后孔'),
                ('BL53', 'Baohuang', '胞肓', 'level with the 2nd sacral foramen, 3 cun from the median sacral crest', '横平第 2 骶后孔，骶正中嵴旁开 3 寸'),
                ('GV2', 'Yaoshu', '腰俞', 'at the sacral hiatus, on the posterior midline', '正对骶管裂孔，后正中线上')]
        for i, (code, en, zh, loc_en, loc_zh) in enumerate(rows):
            y = 170 + i * 92
            label(f, 1130, y, f'{code} {en}', f'{code} {zh}', '#a3271a', 'start', 14)
            f.bi(1130, y + 40, loc_en, loc_zh, 12, ZH, 'start', '400')
        ky = 990
        for i, (en, zh, col, dash) in enumerate([('Posterior midline: Governor Vessel', '后正中线：督脉', '#7a3e9d', None),
                                                  ('1.5 cun: inner Bladder line (BL27, BL28)', '旁开 1.5 寸：膀胱经第一侧线（小肠俞、膀胱俞）', '#1f5f8b', None),
                                                  ('3 cun: outer Bladder line (BL53; BL54 belongs to the hip chapter)', '旁开 3 寸：膀胱经第二侧线（胞肓；秩边见髋关节一章）', '#1f5f8b', '8 5')]):
            x = 40 + i * 0; y = ky + i * 44
            f.path(f'M{x},{y - 5} L{x + 50},{y - 5}', col, 2.4, dash=dash, rough=False); f.bi(x + 60, y, en, zh, 13, col, 'start', '600')
        note(f, 1130, 930, ['Learning reference only, not clinically calibrated.', 'It does not show needle depth, direction or path.',
                            'BL31–BL34 are drawn on the right, BL27, BL28, BL53 on the left.'],
             ['仅作学习参照，未经临床校准。', '不表示进针深度、方向或路径。', '八髎画在右侧，小肠俞、膀胱俞、胞肓画在左侧。'])
        f.save('骶部穴位与局部解剖')
