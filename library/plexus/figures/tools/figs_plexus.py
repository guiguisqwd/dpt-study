"""Figures 04-07: the brachial plexus (on the skeleton and as a diagram), the lumbar plexus and the sacral plexus."""
from plexfig import *  # noqa: F401,F403

N2 = '#8f5f0a'      # second nerve colour: darker gold
MUS = '#b0765c'     # relation muscles (not key muscles)
POST = '#7a5aa6'    # posterior divisions and posterior cord in the diagram


def register(fig):

    @fig('04')
    def brachial_on_bone():
        f = Fig('04', 1900, 1400, 'Brachial plexus between the neck and the axilla (right side, anterior view)', '颈部与腋窝之间的臂丛（右侧前面观）')
        panel(f, 330, 120, 960, 1180)
        st = Stage(f, 'ant', -0.1, -1.395, 790, 700, 4200)
        upper(st, girdle=False, forearm=False, hand=False)
        bones(st, ['Scapula'])
        for n in ['Scalenus medius muscle', 'Scalenus anterior muscle']: st.shape(n, MUS, tint(MUS), 1.3, op=0.5, outer=True)
        st.shape('Pectoralis minor muscle', MUS, tint(MUS), 1.3, op=0.45, outer=True)
        art = [st.P(p) for p in OUTLINES['curves']['Axillary artery'][0]]
        cord(f, [st.P([-0.045, 1.42, 0]), st.P([-0.062, 1.418, 0])] + art, ARTERY, 6, op=0.8)
        st.cord('Roots of brachial plexus', NERVE, 4.5, splines=[0, 1, 2, 3, 4])
        for n in ['Superior', 'Middle', 'Inferior']: st.cord(f'{n} trunk of brachial plexus', NERVE, 5.5)
        for n in ['superior', 'middle', 'inferior']:
            st.cord(f'Anterior division of {n} trunk of brachial plexus', NERVE, 3)
            st.cord(f'Posterior division of {n} trunk of brachial plexus', N2, 3)
        a0, a1 = [-0.106, 1.396], [-0.135, 1.365]
        off = lambda p, k: st.P([p[0] - 0.73 * k, p[1] + 0.68 * k, 0])
        lat = [off(a0, 0.006), off(a1, 0.007)]; med = [off(a0, -0.006), off(a1, -0.007)]; pos = [st.P(a0 + [0]), st.P(a1 + [0])]
        cord(f, lat, NERVE, 5.5); cord(f, med, NERVE, 5.5); cord(f, pos, N2, 5, dash='10 5')
        mc = part(st, 'Musculocutaneous nerve'); cord(f, [lat[1], st.P([-0.158, 1.34, 0])] + mc, NERVE, 4)
        mdn = part(st, 'Median nerve', hi=1.33); join = st.P([-0.15, 1.345, 0])
        cord(f, [lat[1], join], NERVE, 3.2); cord(f, [med[1], join], NERVE, 3.2); cord(f, [join] + mdn, NERVE, 4.5)
        cord(f, [med[1]] + part(st, 'Ulnar nerve', hi=1.345), NERVE, 4)
        cord(f, [pos[1]] + part(st, 'Radial nerve', hi=1.36), N2, 4)
        cord(f, [pos[1], st.P([-0.15, 1.36, 0]), st.P([-0.163, 1.351, 0]), st.P([-0.178, 1.352, 0])], N2, 3.2)
        st.shape('Clavicle', BONE_E, BONE, 1.5, op=0.55, outer=True)
        f.end()
        for k, (name, p) in enumerate(zip(['C5', 'C6', 'C7', 'C8', 'T1'], [[-0.013, 1.490], [-0.017, 1.473], [-0.015, 1.458], [-0.014, 1.448], [-0.014, 1.435]])):
            q = st.P(p + [0]); f.text(q[0] + 30, q[1] - 6, name, 14, shade(NERVE), 'start', '700')
        left = [('Middle third of the clavicle', '锁骨中 1/3', mid(st, 'Clavicle')),
                ('Coracoid process', '喙突', ext(st, 'Pectoralis minor muscle', 'top')),
                (('Pectoralis minor', MUS), '胸小肌', st.P([-0.105, 1.335, 0])),
                (('Axillary nerve', N2), '腋神经', st.P([-0.172, 1.352, 0])),
                (('Musculocutaneous nerve', NERVE), '肌皮神经', st.P([-0.185, 1.29, 0])),
                (('Radial nerve', N2), '桡神经', aty(st, 'Radial nerve', 1.325)),
                (('Median nerve', NERVE), '正中神经', aty(st, 'Median nerve', 1.30)),
                (('Ulnar nerve', NERVE), '尺神经', aty(st, 'Ulnar nerve', 1.285))]
        right = [(('Scalenus medius', MUS), '中斜角肌', ext(st, 'Scalenus medius muscle', 'left', 1.47, 1.49)),
                 (('Scalenus anterior', MUS), '前斜角肌', mid(st, 'Scalenus anterior muscle')),
                 (('Trunks: superior, middle, inferior', NERVE), '干：上干、中干、下干', st.P([-0.07, 1.436, 0])),
                 ('First rib', '第一肋', st.P([-0.06, 1.405, 0])),
                 (('Axillary artery', ARTERY), '腋动脉', st.P([-0.092, 1.405, 0])),
                 (('Divisions behind the clavicle', N2), '股：在锁骨后方', st.P([-0.097, 1.408, 0])),
                 (('Cords around the axillary artery', NERVE), '束：围绕腋动脉', lat[1])]
        spread(f, 310, left, 84, 250, 1280, anchor='end', size=15)
        spread(f, 1320, right, 84, 220, 900, size=15)
        bullet_card(f, 1320, 960, 550, 'How to read the picture', '怎样看这张图', INK, [
            ('Roots and trunks lie in the neck between the two scalene muscles and cross the first rib.', '根和干在颈部位于两块斜角肌之间，并跨过第一肋。'),
            ('The divisions pass behind the middle third of the clavicle.', '股从锁骨中 1/3 的后方通过。'),
            ('The three cords lie under pectoralis minor around the axillary artery; the posterior cord (dashed) is behind it.', '三个束在胸小肌深面围绕腋动脉；后束（虚线）在动脉后方。')])
        f.save('臂丛在颈部与腋窝的位置')

    @fig('05')
    def brachial_diagram():
        f = Fig('05', 1900, 1200, 'Brachial plexus: roots, trunks, divisions, cords, nerves', '臂丛：根、干、股、束、神经')
        cols = [(110, 430, 'Roots', '根', 'Between scalenus anterior and scalenus medius', '前斜角肌与中斜角肌之间'),
                (430, 700, 'Trunks', '干', 'Posterior triangle of the neck, on the first rib', '颈后三角，第一肋上面'),
                (700, 960, 'Divisions', '股', 'Behind the clavicle', '锁骨后方'),
                (960, 1250, 'Cords', '束', 'In the axilla, around the axillary artery', '腋窝内，围绕腋动脉'),
                (1250, 1520, 'Terminal nerves', '终末神经', 'From the lower border of pectoralis minor', '自胸小肌下缘起')]
        for k, (x0, x1, en, zh, sen, szh) in enumerate(cols):
            f.raw(f'<rect x="{x0}" y="120" width="{x1 - x0}" height="900" fill="{"#f4eedd" if k % 2 == 0 else "#faf6ea"}"/>')
            label(f, (x0 + x1) / 2, 158, en, zh, INK, 'middle', 19)
            for i, ln in enumerate(wrap(sen, 30)): f.text((x0 + x1) / 2, 1052 + i * 17, ln, 13, INK, 'middle', '600')
            f.text((x0 + x1) / 2, 1052 + len(wrap(sen, 30)) * 17 + 2, szh, 12, ZH, 'middle', '400', 'zh-CN')
            TEXTS['05'].append((sen, szh))
        ry = {'C5': 290, 'C6': 400, 'C7': 560, 'C8': 720, 'T1': 830}
        ty = {'u': 345, 'm': 560, 'l': 775}
        cy = {'lat': 360, 'post': 560, 'med': 760}
        ny = {'mc': 250, 'ax': 440, 'rad': 560, 'medn': 660, 'uln': 870}
        S = lambda a, b, col, w, op=1: f.raw(f'<path d="M{a[0]},{a[1]} C{(a[0] + b[0]) / 2},{a[1]} {(a[0] + b[0]) / 2},{b[1]} {b[0]},{b[1]}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>')
        # collateral branches first (thin)
        thin = '#a07a1c'
        f.raw(f'<path d="M250,{ry["C5"]} L290,215" stroke="{thin}" stroke-width="3" fill="none"/>')
        f.bi(300, 205, 'Dorsal scapular nerve (C5)', '肩胛背神经（C5）', 13, INK, 'start', '600'); TEXTS['05'].append(('Dorsal scapular nerve (C5)', '肩胛背神经（C5）'))
        for k in ('C5', 'C6', 'C7'): f.raw(f'<path d="M{330 if k != "C7" else 330},{ry[k]} C345,{ry[k] + 40} 350,{ry[k] + 60} 350,{ry[k] + 90}" stroke="{thin}" stroke-width="3" fill="none"/>')
        f.raw(f'<path d="M350,380 L350,960" stroke="{thin}" stroke-width="3" fill="none"/>')
        f.bi(270, 985, 'Long thoracic nerve (C5–C7)', '胸长神经（C5–C7）', 13, INK, 'middle', '600'); TEXTS['05'].append(('Long thoracic nerve (C5–C7)', '胸长神经（C5–C7）'))
        f.raw(f'<path d="M560,{ty["u"]} L610,250" stroke="{thin}" stroke-width="3" fill="none"/>')
        f.bi(565, 215, 'Suprascapular nerve (C5–C6)', '肩胛上神经（C5–C6）', 13, INK, 'middle', '600'); TEXTS['05'].append(('Suprascapular nerve (C5–C6)', '肩胛上神经（C5–C6）'))
        f.raw(f'<path d="M1080,{cy["lat"]} L1120,280" stroke="{thin}" stroke-width="3" fill="none"/>')
        f.bi(1105, 225, 'Lateral pectoral nerve', '胸外侧神经', 13, INK, 'middle', '600'); TEXTS['05'].append(('Lateral pectoral nerve', '胸外侧神经'))
        for dx in (0, 40, 80): f.raw(f'<path d="M{1040 + dx},{cy["post"]} L{1060 + dx},{cy["post"] - 50}" stroke="{shade(POST, 0.9)}" stroke-width="3" fill="none"/>')
        f.bi(1105, 462, 'Subscapular and thoracodorsal nerves', '肩胛下神经和胸背神经', 12, POST, 'middle', '600'); TEXTS['05'].append(('Subscapular and thoracodorsal nerves', '肩胛下神经和胸背神经'))
        for dx in (-50, -10, 30): f.raw(f'<path d="M{1040 + dx},{cy["med"]} L{1060 + dx},{cy["med"] + 60}" stroke="{thin}" stroke-width="3" fill="none"/>')
        f.bi(1105, 860, 'Medial pectoral nerve', '胸内侧神经', 12, INK, 'middle', '600'); TEXTS['05'].append(('Medial pectoral nerve', '胸内侧神经'))
        f.bi(1105, 900, 'Medial cutaneous nerves of the arm and forearm', '臂内侧皮神经和前臂内侧皮神经', 12, INK, 'middle', '600')
        # posterior divisions and cord (behind)
        for k in 'uml': S((700, ty[k]), (960, cy['post']), POST, 6, 0.9)
        f.raw(f'<path d="M960,{cy["post"]} L1250,{cy["post"]}" stroke="{POST}" stroke-width="10" stroke-linecap="round"/>')
        S((1250, cy['post']), (1500, ny['ax']), POST, 7); S((1250, cy['post']), (1500, ny['rad']), POST, 8)
        # roots and trunks
        for k, y in ry.items():
            f.raw(f'<path d="M130,{y} L330,{y}" stroke="{NERVE}" stroke-width="9" stroke-linecap="round"/>')
            tag(f, 150, y, k, shade(NERVE), 17)
        S((330, ry['C5']), (470, ty['u']), NERVE, 9); S((330, ry['C6']), (470, ty['u']), NERVE, 9)
        S((330, ry['C7']), (470, ty['m']), NERVE, 9)
        S((330, ry['C8']), (470, ty['l']), NERVE, 9); S((330, ry['T1']), (470, ty['l']), NERVE, 9)
        for k in 'uml': f.raw(f'<path d="M470,{ty[k]} L700,{ty[k]}" stroke="{NERVE}" stroke-width="11" stroke-linecap="round"/>')
        # anterior divisions and cords
        S((700, ty['u']), (960, cy['lat']), NERVE, 6); S((700, ty['m']), (960, cy['lat']), NERVE, 6); S((700, ty['l']), (960, cy['med']), NERVE, 6)
        for k in ('lat', 'med'): f.raw(f'<path d="M960,{cy[k]} L1250,{cy[k]}" stroke="{NERVE}" stroke-width="10" stroke-linecap="round"/>')
        S((1250, cy['lat']), (1500, ny['mc']), NERVE, 7); S((1250, cy['lat']), (1500, ny['medn']), NERVE, 6)
        S((1250, cy['med']), (1500, ny['medn']), NERVE, 6); S((1250, cy['med']), (1500, ny['uln']), NERVE, 7)
        for en, zh, y in [('Superior trunk', '上干', ty['u']), ('Middle trunk', '中干', ty['m']), ('Inferior trunk', '下干', ty['l'])]:
            label(f, 585, y + 30, en, zh, INK, 'middle', 14)
        for en, zh, y, c in [('Lateral cord', '外侧束', cy['lat'], INK), ('Posterior cord', '后束', cy['post'], POST), ('Medial cord', '内侧束', cy['med'], INK)]:
            label(f, 1185, y + 28, en, zh, c, 'middle', 14)
        for en, zh, k, c in [('Musculocutaneous nerve (C5–C7)', '肌皮神经（C5–C7）', 'mc', INK), ('Axillary nerve (C5–C6)', '腋神经（C5–C6）', 'ax', POST), ('Radial nerve (C5–T1)', '桡神经（C5–T1）', 'rad', POST),
                             ('Median nerve (C6–T1)', '正中神经（C6–T1）', 'medn', INK), ('Ulnar nerve (C8–T1)', '尺神经（C8–T1）', 'uln', INK)]:
            f.raw(f'<path d="M1500,{ny[k]} L1540,{ny[k]}" stroke="{POST if c == POST else NERVE}" stroke-width="7" stroke-linecap="round"/>')
            label(f, 1556, ny[k] - 4, en, zh, c, 'start', 16)
        legend(f, 1556, 960, [(NERVE, 'Anterior divisions: flexor side of the limb', '前股：到肢体屈侧', 'line'), (POST, 'Posterior divisions: extensor side of the limb', '后股：到肢体伸侧', 'line')])
        f.save('臂丛的组成示意')

    @fig('06')
    def lumbar():
        f = Fig('06', 1900, 1400, 'Lumbar plexus and psoas major (right side, anterior view)', '腰丛与腰大肌（右侧前面观）')
        panel(f, 440, 120, 800, 1180)
        st = Stage(f, 'ant', -0.062, -0.975, 880, 690, 3000)
        lower(st, leg=False, foot=False)
        st.shape('Iliacus muscle', MUS, tint(MUS, 0.8), 1.2, op=0.4, outer=True)
        st.shape('Psoas major', MUS, tint(MUS), 1.4, op=0.5, outer=True)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.4, op=0.85, outer=True)
        st.cord('Iliohypogastric nerve', NERVE, 3, splines=[0]); st.cord('Ilio-inguinal nerve', NERVE, 3)
        st.cord('Genitofemoral nerve', N2, 3, splines=[0]); st.cord('Femoral branch of genitofemoral nerve', N2, 2.4, splines=[0], dash='8 5')
        st.cord('Lateral femoral cutaneous nerve', NERVE, 3.2, splines=[0])
        st.cord('Femoral nerve', NERVE, 5); st.cord('Obturator nerve', N2, 4.2)
        lst = [st.P(p) for p in [[-0.046, 1.003, 0], [-0.048, 0.983, 0], [-0.043, 0.955, 0], [-0.034, 0.932, 0]]]
        cord(f, [st.P([-0.004, 1.02, 0]), lst[0]], N2, 3); cord(f, [st.P([-0.004, 0.992, 0]), lst[1]], N2, 3); cord(f, lst, N2, 4.5, dash='10 5')
        f.end()
        for k, y in zip(['L1', 'L2', 'L3', 'L4', 'L5'], [1.118, 1.085, 1.05, 1.016, 0.985]):
            q = st.P([0.006, y, 0]); f.text(q[0], q[1] + 5, k, 14, INK, 'middle', '700')
        left = [(('Iliohypogastric nerve (L1)', NERVE), '髂腹下神经（L1）', aty(st, 'Iliohypogastric nerve', 1.045, 0)),
                (('Ilio-inguinal nerve (L1)', NERVE), '髂腹股沟神经（L1）', aty(st, 'Ilio-inguinal nerve', 1.0)),
                (('Lateral cutaneous nerve of the thigh (L2–L3)', NERVE), '股外侧皮神经（L2–L3）', aty(st, 'Lateral femoral cutaneous nerve', 0.93, 0)),
                ('Anterior superior iliac spine', '髂前上棘', ext(st, 'Inguinal ligament', 'left')),
                (('Inguinal ligament', LIG), '腹股沟韧带', mid(st, 'Inguinal ligament')),
                (('Femoral nerve (L2–L4)', NERVE), '股神经（L2–L4）', aty(st, 'Femoral nerve', 0.82, 0))]
        right = [('Transverse process of a lumbar vertebra', '腰椎横突', ext(st, 'Vertebra L2', 'right')),
                 (('Psoas major', MUS), '腰大肌', st.P([-0.045, 1.04, 0])),
                 (('Genitofemoral nerve (L1–L2)', N2), '生殖股神经（L1–L2）', aty(st, 'Genitofemoral nerve', 1.03, 0)),
                 (('Lumbosacral trunk (L4–L5)', N2), '腰骶干（L4–L5）', lst[2]),
                 (('Iliacus', MUS), '髂肌', st.P([-0.1, 0.96, 0])),
                 (('Obturator nerve (L2–L4)', N2), '闭孔神经（L2–L4）', aty(st, 'Obturator nerve', 0.88, 1))]
        spread(f, 420, left, 86, 240, 1280, anchor='end', size=15)
        spread(f, 1265, right, 86, 220, 820, size=15)
        bullet_card(f, 1265, 900, 600, 'Where each nerve leaves psoas major', '各神经从腰大肌的哪里穿出', INK, [
            ('Lateral border: iliohypogastric, ilio-inguinal, lateral cutaneous nerve of the thigh, femoral.', '外侧缘：髂腹下神经、髂腹股沟神经、股外侧皮神经、股神经。'),
            ('Front of the muscle: genitofemoral.', '肌的前面：生殖股神经。'),
            ('Medial border: obturator nerve and lumbosacral trunk.', '内侧缘：闭孔神经和腰骶干。')])
        f.save('腰丛与腰大肌')

    @fig('07')
    def sacral():
        f = Fig('07', 1900, 1400, 'Sacral plexus and piriformis (right buttock, posterior view)', '骶丛与梨状肌（右侧臀部后面观）')
        panel(f, 440, 120, 800, 1180)
        st = Stage(f, 'post', 0.072, -0.86, 840, 700, 3200)
        lower(st, leg=False, foot=False)
        st.shape('Sacrotuberous ligament', LIG, tint(LIG, 0.8), 1.2, op=0.55, outer=True)
        st.shape('Sacrospinous ligament', LIG, tint(LIG), 1.2, op=0.8, outer=True)
        st.cord('Pudendal nerve', N2, 3.2, splines=[0])
        cord(f, part(st, 'Sciatic nerve', hi=0.93), NERVE, 8)
        cord(f, part(st, 'Posterior femoral cutaneous nerve', hi=0.9), N2, 3, dash='9 5')
        st.shape('Piriformis muscle', MUS, tint(MUS), 1.5, op=0.72, outer=True)
        st.cord('Superior gluteal nerve', NERVE, 3.2, splines=[0, 2])
        ig = [st.P(p) for p in [[-0.055, 0.872, 0], [-0.07, 0.858, 0], [-0.092, 0.85, 0]]]
        cord(f, ig, NERVE, 3.2); cord(f, [ig[1], st.P([-0.086, 0.866, 0])], NERVE, 2.4); cord(f, [ig[1], st.P([-0.08, 0.838, 0])], NERVE, 2.4)
        f.end()
        isp = ext(st, 'Sacrospinous ligament', 'right')
        left = [(('Sacrospinous ligament', LIG), '骶棘韧带', mid(st, 'Sacrospinous ligament')),
                (('Pudendal nerve (S2–S4)', N2), '阴部神经（S2–S4）', aty(st, 'Pudendal nerve', 0.87, 0)),
                (('Sacrotuberous ligament', LIG), '骶结节韧带', mid(st, 'Sacrotuberous ligament')),
                (('Posterior cutaneous nerve of the thigh (S1–S3)', N2), '股后皮神经（S1–S3）', aty(st, 'Posterior femoral cutaneous nerve', 0.76, 0))]
        right = [('Greater sciatic notch', '坐骨大切迹', (isp[0] + 4, isp[1] - 150)),
                 (('Superior gluteal nerve (L4–S1)', NERVE), '臀上神经（L4–S1）', st.P([-0.1, 0.915, 0])),
                 (('Inferior gluteal nerve (L5–S2)', NERVE), '臀下神经（L5–S2）', ig[2]),
                 (('Piriformis', MUS), '梨状肌', mid(st, 'Piriformis muscle')),
                 ('Ischial spine', '坐骨棘', isp),
                 (('Sciatic nerve (L4–S3)', NERVE), '坐骨神经（L4–S3）', aty(st, 'Sciatic nerve', 0.8, 0))]
        spread(f, 420, left, 86, 300, 1280, anchor='end', size=15)
        spread(f, 1265, right, 86, 240, 830, size=15)
        bullet_card(f, 1265, 900, 600, 'Above or below piriformis', '梨状肌上方还是下方', INK, [
            ('Above the muscle: only the superior gluteal nerve.', '梨状肌上方：只有臀上神经。'),
            ('Below the muscle: sciatic, inferior gluteal, pudendal and posterior cutaneous nerve of the thigh.', '梨状肌下方：坐骨神经、臀下神经、阴部神经和股后皮神经。'),
            ('The pudendal nerve then turns around the ischial spine and the sacrospinous ligament to enter the perineum.', '阴部神经随后绕过坐骨棘和骶棘韧带进入会阴。')])
        f.save('骶丛与梨状肌')
