"""Figures 10-13: movements of the scapula, the upward rotation force couple and scapulohumeral rhythm, winging, and acupoints."""
from girdlefig import *  # noqa: F401,F403
from figs_bones import ridge

MOVE = '#1f6f8b'
WARN = '#b8383a'


def base(f, st, clip, ribs=8):
    clip_begin(f, *clip)
    torso(st, ribs=ribs, skull=False, humerus=False, girdle=False, rib_op=0.4, op=0.7)
    f.end()


def scapula(f, st, dx=0, dy=0, rot=0, ghost=True, clavicle=False):
    """Scapula in the resting position (dashed) and moved by dx, dy pixels and rot degrees (SVG sense) about its centre."""
    c = st.L(-0.105, 1.345)
    if ghost: st.shape('Scapula', '#8d8674', 'none', 1.3, dash='6 5', outer=True, rough=False)
    f.raw(f'<g transform="translate({dx},{dy}) rotate({rot} {c[0]:.1f} {c[1]:.1f})">')
    st.bone('Scapula', outer=True); ridge(f, st, 0.8)
    f.end()
    return c


def moved(st, p, dx, dy, rot):
    """Figure position of model point p (x, y) after the same move as scapula()."""
    c = st.L(-0.105, 1.345); q = st.L(*p); a = math.radians(rot)
    x, y = q[0] - c[0], q[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a) + dx, c[1] + x * math.sin(a) + y * math.cos(a) + dy)


def register(fig):

    @fig('10')
    def six_movements():
        f = Fig('10', 1900, 1300, 'Six movements of the scapula and the muscles that pull (right side, posterior view)', '肩胛骨的六种运动与肌肉拉力方向（右侧，后面观）')
        rows = [('Elevation, about 40°', '上提，约 40°', (0, -34, 0), 'Descending part of trapezius, levator scapulae and the rhomboids.', '斜方肌降部、肩胛提肌和菱形肌。'),
                ('Protraction, about 20°', '前伸，约 20°', (34, 0, 0), 'Serratus anterior and pectoralis minor; pectoralis major through the humerus.', '前锯肌和胸小肌；胸大肌通过肱骨。'),
                ('Upward rotation, about 60°', '上回旋，约 60°', (6, -6, -28), 'Descending and ascending parts of trapezius with the lower part of serratus anterior.', '斜方肌降部、升部和前锯肌下部。'),
                ('Depression, about 10°', '下降，约 10°', (0, 26, 0), 'Gravity; ascending part of trapezius and pectoralis minor; latissimus dorsi and pectoralis major through the humerus.', '重力；斜方肌升部和胸小肌；背阔肌和胸大肌通过肱骨。'),
                ('Retraction, about 15°', '后缩，约 15°', (-30, 0, 0), 'Transverse part of trapezius, the rhomboids and latissimus dorsi.', '斜方肌横部、菱形肌和背阔肌。'),
                ('Downward rotation, about 30°', '下回旋，约 30°', (-4, 4, 16), 'Gravity; levator scapulae, the rhomboids and pectoralis minor.', '重力；肩胛提肌、菱形肌和胸小肌。')]
        for k, (en, zh, (dx, dy, rot), men, mzh) in enumerate(rows):
            x0, y0 = 40 + (k % 3) * 620, 110 + (k // 3) * 580
            title(f, x0 + 290, y0 + 26, en, zh, MOVE, 17)
            st = Stage(f, 'post', 0.085, -1.345, x0 + 290, y0 + 230, 1350)
            base(f, st, (x0 + 60, y0 + 70, 460, 320))
            c = scapula(f, st, dx, dy, rot)
            if rot:
                r = 150; b = 80 if rot < 0 else 40; a0, a1 = (math.radians(b), math.radians(b + rot * 1.6))
                pts = [(c[0] + r * math.cos(a0 + (a1 - a0) * t), c[1] + r * math.sin(a0 + (a1 - a0) * t)) for t in (0, 0.33, 0.66, 1)]
                arrow(f, pts, MOVE, 4)
                g0, g1 = st.L(-0.16, 1.385), moved(st, (-0.16, 1.385), dx, dy, rot)
                f.bi(g1[0] + 44, g1[1] - 14 if rot < 0 else g1[1] + 34, 'Glenoid cavity turns ' + ('up' if rot < 0 else 'down'), '关节盂转向' + ('上' if rot < 0 else '下'), 12, MOVE, 'start', '600')
            else:
                s0 = (c[0] + 150, c[1] + 40) if not dx else (c[0] - 20, c[1] + 150)
                arrow(f, [s0, (s0[0] + dx * 2.6, s0[1] + dy * 2.6)], MOVE, 4)
            card(f, x0, y0 + 405, 580, men, mzh, INK, 13)
        note(f, 40, 1215, ['Dashed outline: resting position. Solid: position after the movement. The amount of movement is enlarged so that it can be seen.'], ['虚线：静止位置。实线：运动后的位置。为了看清，位移画得比实际大。'])
        f.save('肩胛骨的六种运动与拉力方向')

    @fig('11')
    def force_couple_rhythm():
        f = Fig('11', 1900, 1240, 'Upward rotation force couple and scapulohumeral rhythm (right side, posterior view)', '上回旋力偶与肩肱节律（右侧，后面观）')
        title(f, 520, 130, 'Three pulls turn the scapula upward', '三个拉力使肩胛骨上回旋', INK, 18)
        st = Stage(f, 'post', 0.085, -1.345, 520, 560, 2500)
        clip_begin(f, 250, 170, 640, 760)
        torso(st, ribs=8, skull=False, rib_op=0.45, op=0.85)
        ridge(f, st, 0.85)
        f.end()
        T, S = COLOR['trapezius'], COLOR['serratus-anterior']
        ac, rs, ia = st.L(-0.155, 1.415), st.L(-0.066, 1.374), st.L(-0.094, 1.26)
        a1 = [ac, (ac[0] - 95, ac[1] - 105)]; a2 = [rs, (rs[0] - 70, rs[1] + 120)]; a3 = [ia, (ia[0] + 150, ia[1] - 30)]
        for a, col in ((a1, T), (a2, T), (a3, S)): arrow(f, a, col, 6)
        c = st.L(-0.105, 1.345); r = 215
        arrow(f, [(c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a))) for a in (75, 55, 35, 15)], MOVE, 3.5, dash='9 6')
        num(f, a1[1], 1, T, -6, -22); num(f, a2[1], 2, T, -8, 24); num(f, a3[1], 3, S, 26, -4)
        steps_card(f, 40, 950, 850, 'The force couple', '力偶', MOVE, [
            ('Descending part of trapezius pulls the acromion and the lateral end of the clavicle up and in.', '斜方肌降部把肩峰和锁骨外侧端向内上拉。'),
            ('Ascending part of trapezius pulls the root of the spine of the scapula down and in.', '斜方肌升部把肩胛冈根部向内下拉。'),
            ('Lower part of serratus anterior pulls the inferior angle forward and out around the chest.', '前锯肌下部把下角沿胸壁向前外拉。')])
        # rhythm
        x0, w = 960, 900
        title(f, x0 + w / 2, 130, 'Scapulohumeral rhythm: about 2 to 1', '肩肱节律：约 2 比 1', INK, 18)
        G, SC = '#7a8fa6', MOVE
        f.raw(f'<rect x="{x0}" y="190" width="{w * 2 / 3:.0f}" height="64" rx="8" fill="{tint(G)}" stroke="{G}" stroke-width="2"/>')
        f.raw(f'<rect x="{x0 + w * 2 / 3:.0f}" y="190" width="{w / 3:.0f}" height="64" rx="8" fill="{tint(SC)}" stroke="{SC}" stroke-width="2"/>')
        f.bi(x0 + w / 3, 218, 'Glenohumeral joint: about 120°', '盂肱关节：约 120°', 15, INK, 'middle', '700')
        f.bi(x0 + w * 5 / 6, 218, 'Scapula: about 60°', '肩胛骨：约 60°', 15, INK, 'middle', '700')
        f.bi(x0 + w / 2, 290, 'Full elevation of the arm, 180°', '手臂完全上举，180°', 14, ZH, 'middle', '600')
        y = 350
        for n, (en, zh, ten, tzh) in enumerate([
                ('Setting phase, 0° to about 30°', '定位期，0° 至约 30°', 'Mostly glenohumeral movement. The scapula moves little while it finds a stable position.', '主要是盂肱关节在动。肩胛骨动得少，在找稳定的位置。'),
                ('Middle range, about 30° to 90°', '中段，约 30° 至 90°', 'The scapula rotates upward about 1° for every 2° at the glenohumeral joint. The clavicle rises at the sternoclavicular joint.', '盂肱关节每动 2°，肩胛骨约上回旋 1°。锁骨在胸锁关节上提。'),
                ('Upper range, about 90° to 180°', '上段，约 90° 至 180°', 'Upward rotation continues to about 60° and the scapula tilts backward. The coracoclavicular ligament tightens and spins the clavicle backward.', '上回旋继续到约 60°，肩胛骨后倾。喙锁韧带拉紧，带动锁骨向后旋转。')], 1):
            y = card(f, x0, y, w, ten, tzh, SC, 14, (en, zh), num=n) + 8
        card(f, x0, y + 10, w, 'The ratio is an average over the whole movement. It is not constant and differs between people.', '这个比例是整个动作的平均值，并不恒定，也因人而异。', INK, 13)
        f.save('上回旋力偶与肩肱节律')

    @fig('12')
    def winging():
        f = Fig('12', 1900, 1160, 'Three patterns of scapular winging (right side, posterior view)', '翼状肩胛的三种类型（右侧，后面观）')
        rows = [('Serratus anterior palsy', '前锯肌瘫痪', 'Long thoracic nerve', '胸长神经', (-20, -16, 7), 'medial',
                 'Medial winging: the scapula shifts toward the spine and upward, and the medial border stands off the ribs.', '内侧型：肩胛骨向脊柱和上方移位，内侧缘翘离肋面。',
                 'Brought out by forward flexion of the arm and by pushing against a wall.', '手臂前屈、推墙时明显。'),
                ('Trapezius palsy', '斜方肌瘫痪', 'Accessory nerve', '副神经', (24, 20, 9), 'superior',
                 'Lateral winging: the shoulder droops, the scapula slides away from the spine and the superior angle moves laterally.', '外侧型：肩下垂，肩胛骨滑离脊柱，上角外移。',
                 'Brought out by abduction of the arm; it may disappear in forward flexion.', '手臂外展时明显；前屈时可消失。'),
                ('Rhomboid palsy', '菱形肌瘫痪', 'Dorsal scapular nerve', '肩胛背神经', (10, 4, -8), 'inferior',
                 'Subtle lateral winging: the inferior angle moves laterally.', '轻微的外侧型：下角外移。',
                 'Brought out by lowering the arm from full flexion.', '从完全前屈位放下手臂时明显。')]
        for k, (en, zh, nen, nzh, (dx, dy, rot), mark_, pen, pzh, ben, bzh) in enumerate(rows):
            x0 = 40 + k * 620
            title(f, x0 + 290, 130, en, zh, WARN, 18)
            f.bi(x0 + 290, 186, nen, nzh, 14, NERVE, 'middle', '700')
            st = Stage(f, 'post', 0.085, -1.345, x0 + 290, 470, 1900)
            base(f, st, (x0 + 20, 230, 540, 480))
            scapula(f, st, dx, dy, rot)
            seg = {'medial': [(-0.068, 1.385), (-0.061, 1.335), (-0.066, 1.29)], 'superior': [(-0.072, 1.395), (-0.082, 1.409), (-0.095, 1.40)], 'inferior': [(-0.075, 1.285), (-0.093, 1.257), (-0.105, 1.275)]}[mark_]
            strip(f, [moved(st, p, dx, dy, rot) for p in seg], WARN, 9, 0.55)
            c = st.L(-0.105, 1.345)
            if mark_ == 'inferior':
                p = moved(st, (-0.093, 1.257), dx, dy, rot); arrow(f, [(p[0] - 10, p[1] + 34), (p[0] + 70, p[1] + 34)], WARN, 3.5)
            else:
                arrow(f, [(c[0] + 190, c[1] + 10), (c[0] + 190 + dx * 3, c[1] + 10 + dy * 3)], WARN, 3.5)
            y = card(f, x0, 740, 580, pen, pzh, WARN, 13, ('Position of the scapula', '肩胛骨的位置'))
            card(f, x0, y + 6, 580, ben, bzh, INK, 13)
        note(f, 40, 1080, ['Dashed outline: normal resting position. Red band: the part of the scapula that stands out. The displacement is enlarged.'], ['虚线：正常静止位置。红色带：翘起或移位最明显的部位。位移画得比实际大。'])
        f.save('翼状肩胛的三种类型')

    @fig('13')
    def acupoints():
        f = Fig('13', 1900, 1180, 'Acupoints of the shoulder girdle (right side, posterior and anterior views)', '肩带的穴位（右侧，后面观和前面观）')
        title(f, 640, 130, 'Posterior view', '后面观')
        clip_begin(f, 300, 170, 690, 740)
        st = Stage(f, 'post', 0.085, -1.385, 640, 560, 3200)
        torso(st, ribs=7, skull=False, rib_op=0.45)
        ridge(f, st, 0.85)
        f.end()
        c7, acr = st.L(0, 1.445), st.L(-0.172, 1.412)
        pts = {'GB21': st.L(-0.086, 1.4285), 'SI13': st.L(-0.072, 1.386), 'SI14': st.L(-0.061, 1.424), 'BL43': st.L(-0.061, 1.355), 'LI16': st.L(-0.135, 1.409)}
        pts['TE15'] = lerp(pts['GB21'], pts['SI13'], 0.5)
        dash_line(f, c7, acr)
        dash_line(f, st.L(-0.061, 1.445), st.L(-0.061, 1.33))
        for yv in (1.424, 1.355): dash_line(f, st.L(0, yv), st.L(-0.061, yv))
        names = {'GB21': ('Jianjing', '肩井'), 'TE15': ('Tianliao', '天髎'), 'SI13': ('Quyuan', '曲垣'), 'SI14': ('Jianwaishu', '肩外俞'), 'BL43': ('Gaohuang', '膏肓'), 'LI16': ('Jugu', '巨骨'), 'LU2': ('Yunmen', '云门'), 'LU1': ('Zhongfu', '中府')}
        for code, p in pts.items(): point(f, p[0], p[1], code, dy=0, dx=0) if False else f.circle(p[0], p[1], 7, '#c0392b', '#fff', 2)
        lab = lambda code: ((code + ' ' + names[code][0], '#a3271a'), names[code][1], pts[code])
        spread(f, 40, [('Spinous process of C7', 'C7 棘突', c7), lab('SI14'), ('3 cun line (medial border)', '3 寸线（内侧缘）', st.L(-0.061, 1.39)), lab('BL43')], 86, 230, 880)
        spread(f, 1010, [lab('GB21'), lab('LI16'), ('Lateral point of the acromion', '肩峰最外侧点', acr), lab('TE15'), lab('SI13')], 86, 230, 880)
        title(f, 1500, 130, 'Anterior view', '前面观')
        clip_begin(f, 1250, 170, 480, 740)
        st = Stage(f, 'ant', -0.095, -1.385, 1500, 560, 3200)
        torso(st, ribs=5, spine=False, skull=False, rib_op=0.5)
        st.muscle('pectoralis-minor', op=0.35)
        f.end()
        pts.update({'LU2': st.L(-0.106, 1.391), 'LU1': st.L(-0.106, 1.3735)})
        for code in ('LU2', 'LU1'): f.circle(*pts[code], 7, '#c0392b', '#fff', 2)
        spread(f, 1745, [('Coracoid process', '喙突', st.L(-0.118, 1.398)), lab('LU2'), lab('LU1')], 86, 330, 880)
        card(f, 40, 950, 900, 'GB21 lies at the midpoint of the line from the spinous process of C7 to the lateral point of the acromion. TE15 lies midway between GB21 and SI13. SI14 and BL43 lie 3 cun from the midline, below the spinous processes of T1 and T4.',
             'GB21 在 C7 棘突与肩峰最外侧点连线的中点。TE15 在 GB21 与 SI13 连线的中点。SI14 和 BL43 距正中线 3 寸，分别在 T1 和 T4 棘突下。', '#a3271a', 13, ('How the points are found', '定位方法'))
        card(f, 980, 950, 880, 'LU2 lies in the hollow below the clavicle at the medial border of the coracoid process, 6 cun from the anterior midline. LU1 lies 1 cun below LU2, level with the first intercostal space.',
             'LU2 在锁骨下窝的凹陷中、喙突内侧缘，距前正中线 6 寸。LU1 在 LU2 下 1 寸，平第 1 肋间隙。', '#a3271a', 13, ('Front of the shoulder', '肩前'))
        f.save('肩带穴位')
