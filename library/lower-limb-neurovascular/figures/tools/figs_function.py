"""Figures 12-16: calf muscle pump, collateral routes, pulses, tight places, acupoints over vessels and nerves."""
from nvfig import *  # noqa: F401,F403


def valve(f, x, y, w, open_, col=VEIN):
    """Schematic venous valve at (x, y) in a vertical vein of width w: two cusps pointing up."""
    d = 3 if open_ else w / 2 - 1
    f.raw(f'<path d="M{x - w / 2:.1f},{y + 14:.1f} Q{x - w / 2 + d * 0.4:.1f},{y:.1f} {x - w / 2 + d:.1f},{y - 12:.1f}" stroke="{shade(col)}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
          f'<path d="M{x + w / 2:.1f},{y + 14:.1f} Q{x + w / 2 - d * 0.4:.1f},{y:.1f} {x + w / 2 - d:.1f},{y - 12:.1f}" stroke="{shade(col)}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')


def tube(f, pts, w, col=VEIN):
    d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
    f.raw(f'<path d="{d}" stroke="{shade(col)}" stroke-width="{w + 4}" fill="none" stroke-linecap="butt" stroke-linejoin="round"/><path d="{d}" stroke="{tint(col, 0.55)}" stroke-width="{w}" fill="none" stroke-linecap="butt" stroke-linejoin="round"/>')


def register(fig):

    @fig('12')
    def calf_pump():
        f = Fig('12', 1900, 1180, 'Calf muscle pump: how walking empties the veins of the leg', '小腿肌泵：走路怎样把小腿静脉里的血排空')
        V2 = '#7f9bd6'

        def one(x0, contract, en, zh):
            f.raw(f'<rect x="{x0}" y="150" width="560" height="760" rx="10" fill="#fffdf8" stroke="#d9d2c0" stroke-width="1.2"/>')
            title(f, x0 + 280, 116, en, zh, size=17)
            f.raw(f'<rect x="{x0 + 40}" y="170" width="26" height="720" fill="{SKIN_F}" stroke="{SKIN}" stroke-width="1.5"/>')           # skin
            f.raw(f'<path d="M{x0 + 190},170 L{x0 + 190},890" stroke="{INK}" stroke-width="5"/>')                                           # deep fascia
            bulge = 44 if contract else 0
            mcol = '#c2573a'
            for mx in (x0 + 230, x0 + 430):
                f.raw(f'<path d="M{mx},200 Q{mx + (bulge if mx > x0 + 300 else -0) + 0},540 {mx},880 L{mx + 90},880 Q{mx + 90 - (bulge if mx < x0 + 300 else 0)},540 {mx + 90},200 Z" fill="{tint(mcol, 0.5 if contract else 0.7)}" stroke="{mcol}" stroke-width="1.6"/>')
            vw = 30 if contract else 52
            tube(f, [(x0 + 375, 890), (x0 + 375, 170)], vw, V2)                                                                              # deep vein
            tube(f, [(x0 + 120, 890), (x0 + 120, 170)], 34, VEIN)                                                                            # superficial vein
            for py in (380, 700): tube(f, [(x0 + 137, py + 30), (x0 + 375 - vw / 2, py - 20)], 16, VEIN)                                     # perforators
            for vy in (290, 560, 830):
                valve(f, x0 + 375, vy, vw, contract if vy < 600 else False, V2)
            if not contract:
                valve(f, x0 + 375, 290, vw, False, V2); valve(f, x0 + 375, 830, vw, True, V2)
            for vy in (270, 600): valve(f, x0 + 120, vy, 34, not contract, VEIN)
            if contract:
                for vy in (500, 420, 230): f.arrow(f'M{x0 + 375},{vy} L{x0 + 375},{vy - 60}', '#1f3f7a', 4)
                for mx, dxx in ((x0 + 300, 34), (x0 + 450, -34)): f.arrow(f'M{mx},540 L{mx + dxx},540', mcol, 3.5)
            else:
                for py in (380, 700): f.arrow(f'M{x0 + 180},{py + 18} L{x0 + 300},{py - 6}', '#1f3f7a', 3.5)
                f.arrow(f'M{x0 + 375},{790} L{x0 + 375},{730}', '#1f3f7a', 4)
                f.arrow(f'M{x0 + 120},{500} L{x0 + 120},{440}', '#1f3f7a', 3)
            return x0

        a = one(60, True, 'Muscle contracts (push-off)', '肌肉收缩（蹬地时）')
        b = one(680, False, 'Muscle relaxes (swing)', '肌肉放松（摆动时）')
        label(f, 70, 960, 'Skin', '皮肤', INK, 'start', 14, to=(113, 880))
        label(f, 150, 1010, 'Superficial vein', '浅静脉', VEIN, 'start', 14, to=(180, 870))
        label(f, 270, 960, 'Deep fascia', '深筋膜', INK, 'start', 14, to=(250, 885))
        label(f, 400, 1010, 'Deep vein between the muscles', '肌肉之间的深静脉', shade(V2, 0.75), 'start', 14, to=(435, 880))
        label(f, 760, 960, 'Perforating vein', '穿静脉', VEIN, 'start', 14, to=(880, 720))
        label(f, 960, 1010, 'Valve', '静脉瓣', shade(V2, 0.75), 'start', 14, to=(1055, 835))
        label(f, 1100, 960, 'Calf muscle', '小腿肌', '#c2573a', 'start', 14, to=(1150, 870))
        y = steps_card(f, 1290, 150, 570, 'One step, two phases', '一步，两个阶段', INK, [
            ('Contraction squeezes the deep veins. The valves below close and the valves above open, so blood can only go up.', '肌肉收缩挤压深静脉。下方的瓣膜关闭，上方的瓣膜打开，血只能向上走。'),
            ('The valves of the perforating veins close, so blood is not pushed back out to the superficial veins.', '穿静脉的瓣膜关闭，血不会被挤回浅静脉。'),
            ('Relaxation lets the deep veins widen and their pressure fall. The upper valves close and hold the column of blood.', '肌肉放松，深静脉扩张、压力下降。上方的瓣膜关闭，托住上面的血柱。'),
            ('Blood now flows from the superficial veins through the perforating veins into the deep veins, and from below upward.', '此时血从浅静脉经穿静脉流入深静脉，并从下方向上补充。')], size=13)
        bullet_card(f, 1290, y, 570, 'Pressure in the veins at the ankle', '踝部静脉里的压力', VEIN, [
            ('Standing still: about 60 to 90 mmHg.', '站立不动：约 60 到 90 mmHg。'),
            ('Walking: falls by more than 60 percent, to about 30 to 40 mmHg.', '行走时：下降 60% 以上，降到约 30 到 40 mmHg。'),
            ('If the valves leak or the ankle cannot move, the pressure stays high while walking.', '瓣膜关闭不全或踝关节活动受限时，行走中压力降不下来。')], size=13)
        f.save('小腿肌泵')

    @fig('13')
    def collaterals():
        f = Fig('13', 1900, 1400, 'Collateral routes around the hip and the knee (right side, posterior view)', '髋周和膝周的侧支通路（右侧，后面观）')
        panel(f, 300, 150, 520, 1150, 'Cruciate anastomosis behind the upper femur', '股骨上端后方的十字吻合')
        st = Stage(f, 'post', 0.085, -0.835, 560, 720, 5400)
        bones(st, ['Hip bone', 'Sacrum', 'Femur'], op=0.85)
        st.cord('Femoral artery', ARTERY, 6, op=0.3, dash='8 5'); st.cord('Deep femoral artery', ARTERY, 5, op=0.45)
        st.cord('Inferior gluteal artery', '#8f2f6a', 4.5, splines=[0]); st.cord('Medial circumflex femoral artery', ARTERY, 4.5); st.cord('Lateral circumflex femoral artery', ARTERY, 4.5, splines=[0])
        st.cord('Perforating femoral arteries', ARTERY, 4.5, splines=[0])
        cross = st.P([-0.098, 0.815, 0])
        f.raw(f'<circle cx="{cross[0]:.1f}" cy="{cross[1]:.1f}" r="46" fill="#fff" fill-opacity=".35" stroke="{INK}" stroke-width="2.2" stroke-dasharray="6 5"/>')
        f.end()
        spread(f, 285, [(('Inferior gluteal artery', '#8f2f6a'), '臀下动脉（来自髂内动脉）', aty(st, 'Inferior gluteal artery', 0.86, 0)),
                        (('Medial circumflex femoral artery', ARTERY), '旋股内侧动脉', aty(st, 'Medial circumflex femoral artery', 0.84)),
                        (('Deep artery of the thigh', ARTERY), '股深动脉', aty(st, 'Deep femoral artery', 0.74))], 120, 400, 1280, anchor='end', size=14)
        spread(f, 835, [('Greater trochanter', '大转子', ext(st, 'Femur', 'right', 0.85, 0.88)),
                        (('Lateral circumflex femoral artery', ARTERY), '旋股外侧动脉', aty(st, 'Lateral circumflex femoral artery', 0.83, 0)),
                        ('Level of the lesser trochanter: the four vessels meet', '小转子水平：四条血管在此相接', (cross[0] + 44, cross[1] + 10)),
                        (('First perforating artery', ARTERY), '第 1 穿动脉', aty(st, 'Perforating femoral arteries', 0.785, 0))], 120, 300, 1280, size=14)
        panel(f, 1200, 150, 400, 760, 'Genicular anastomosis around the knee', '膝周的膝关节动脉网')
        sk = Stage(f, 'post', 0.082, -0.46, 1400, 540, 3900)
        bones(sk, ['Femur', 'Tibia', 'Fibula', 'Patella'], op=0.85)
        sk.cord('Femoral artery', ARTERY, 6, op=0.3, dash='8 5'); sk.cord('Popliteal artery', ARTERY, 7)
        for n in ('Superior lateral genicular artery', 'Superior medial genicular artery', 'Inferior lateral genicular artery', 'Inferior medial genicular artery', 'Patellar anastomosis'): sk.cord(n, ARTERY, 3.2, op=0.9)
        sk.cord('Descending branch of lateral circumflex femoral artery', ARTERY, 3, op=0.7, dash='8 5')
        f.end()
        spread(f, 1185, [(('Superior medial genicular artery', ARTERY), '膝上内侧动脉', aty(sk, 'Superior medial genicular artery', 0.50, 0)),
                         (('Popliteal artery', ARTERY), '腘动脉', aty(sk, 'Popliteal artery', 0.47)),
                         (('Inferior medial genicular artery', ARTERY), '膝下内侧动脉', aty(sk, 'Inferior medial genicular artery', 0.425))], 110, 380, 880, anchor='end', size=13)
        spread(f, 1615, [(('Descending branch, lateral circumflex', ARTERY), '旋股外侧动脉降支', aty(sk, 'Descending branch of lateral circumflex femoral artery', 0.53)),
                         (('Superior lateral genicular artery', ARTERY), '膝上外侧动脉', aty(sk, 'Superior lateral genicular artery', 0.50)),
                         (('Inferior lateral genicular artery', ARTERY), '膝下外侧动脉', aty(sk, 'Inferior lateral genicular artery', 0.44))], 110, 380, 880, size=13)
        bullet_card(f, 1000, 960, 860, 'Why these loops matter', '这些环路为什么重要', ARTERY, [
            ('Cruciate anastomosis: blood from the internal iliac artery reaches the deep artery of the thigh when the external iliac or femoral artery is blocked above it.', '十字吻合：髂外动脉或股动脉在其上方阻塞时，髂内动脉的血可以由此进入股深动脉。'),
            ('Genicular anastomosis: branches above and below the knee join around the joint and keep the leg supplied when the popliteal artery is kinked by full flexion or narrowed.', '膝关节动脉网：膝上、膝下的分支在关节周围相接；屈膝到底压折腘动脉或腘动脉狭窄时，小腿仍有血供。'),
            ('Collaterals enlarge slowly. They help in gradual narrowing, but not when an artery is torn or blocked suddenly.', '侧支是慢慢变粗的。动脉逐渐狭窄时有用；动脉突然断裂或阻塞时来不及代偿。')], size=13)
        f.save('髋周与膝周侧支通路')

    @fig('14')
    def pulses():
        f = Fig('14', 1900, 1520, 'Four pulses of the lower limb and the ankle-brachial index', '下肢四处脉搏与踝肱指数')
        panel(f, 250, 150, 360, 1280, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.085, -0.50, 430, 795, 1240)
        skin(st, op=0.5); lower(st, op=0.85)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.9, outer=True)
        st.cord('External iliac artery', ARTERY, 4, op=0.5); st.cord('Femoral artery', ARTERY, 4.6)
        st.cord('Anterior tibial artery', ARTERY, 3.4); st.cord('Dorsalis pedis artery', ARTERY, 3.2)
        f.end()
        p1, p4 = aty(st, 'Femoral artery', 0.882), aty(st, 'Dorsalis pedis artery', 0.058)
        pulse(f, p1); pulse(f, p4); num(f, p1, 1, ARTERY, dx=30); num(f, p4, 4, ARTERY, dx=30)
        spread(f, 235, [(('Inguinal ligament', LIG), '腹股沟韧带', mid(st, 'Inguinal ligament')),
                        (('Femoral artery', ARTERY), '股动脉', aty(st, 'Femoral artery', 0.72)),
                        (('Anterior tibial artery', ARTERY), '胫前动脉', aty(st, 'Anterior tibial artery', 0.24))], 100, 250, 1400, anchor='end', size=14)
        spread(f, 625, [(('Femoral pulse', ARTERY), '股动脉搏动', (p1[0] + 14, p1[1])),
                        (('Dorsalis pedis pulse', ARTERY), '足背动脉搏动', (p4[0] + 14, p4[1]))], 100, 250, 1400, size=14)
        panel(f, 900, 150, 360, 1280, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.085, -0.50, 1090, 795, 1240)
        skin(sp, op=0.5); lower(sp, op=0.85)
        sp.cord('Femoral artery', ARTERY, 4.6, op=0.3, dash='7 5'); sp.cord('Popliteal artery', ARTERY, 4.6)
        sp.cord('Posterior tibial artery', ARTERY, 3.6); sp.cord('Fibular artery', ARTERY, 2.6, splines=[0], op=0.6)
        f.end()
        p2, p3 = aty(sp, 'Popliteal artery', 0.45), aty(sp, 'Posterior tibial artery', 0.082)
        pulse(f, p2); pulse(f, p3); num(f, p2, 2, ARTERY, dx=30); num(f, p3, 3, ARTERY, dx=-30)
        spread(f, 885, [(('Posterior tibial pulse', ARTERY), '胫后动脉搏动', (p3[0] - 14, p3[1])),
                        ('Medial malleolus', '内踝', ext(sp, 'Tibia', 'bottom'))], 110, 1000, 1400, anchor='end', size=14)
        spread(f, 1275, [(('Popliteal pulse', ARTERY), '腘动脉搏动', (p2[0] + 14, p2[1])),
                         (('Posterior tibial artery', ARTERY), '胫后动脉', aty(sp, 'Posterior tibial artery', 0.22))], 110, 500, 1400, size=14)
        y = steps_card(f, 1470, 150, 400, 'Where to press', '按在哪里', ARTERY, [
            ('Femoral: just below the inguinal ligament, halfway between the anterior superior iliac spine and the pubic symphysis.', '股动脉：腹股沟韧带下方，髂前上棘与耻骨联合连线的中点。'),
            ('Popliteal: deep in the popliteal fossa with the knee bent; it is the hardest of the four to feel.', '腘动脉：屈膝后在腘窝深处按压；四处里最难摸到。'),
            ('Posterior tibial: behind the medial malleolus, between it and the calcaneal tendon.', '胫后动脉：内踝后方，内踝与跟腱之间。'),
            ('Dorsalis pedis: on the dorsum of the foot, lateral to the tendon of extensor hallucis longus.', '足背动脉：足背上，踇长伸肌腱的外侧。')], size=12)
        # ankle-brachial index scale
        x0, w = 1470, 400
        bands = [('Above 1.4', '高于 1.4', 'Arteries too stiff to compress; the reading is unreliable', '动脉僵硬压不瘪，读数不可靠', '#8a8f98'),
                 ('1.0 to 1.4', '1.0 到 1.4', 'Normal', '正常', '#4f8a4a'),
                 ('0.9 to 1.0', '0.9 到 1.0', 'Acceptable', '可接受', '#8aa64a'),
                 ('0.8 to 0.9', '0.8 到 0.9', 'Some arterial disease', '有一定程度的动脉病变', '#d1a530'),
                 ('0.5 to 0.8', '0.5 到 0.8', 'Moderate arterial disease', '中度动脉病变', '#d07a2e'),
                 ('Below 0.5', '低于 0.5', 'Severe arterial disease', '重度动脉病变', '#b8383a')]
        h = 92 + len(bands) * 62 + 70
        f.raw(f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fffdf7" stroke="{ARTERY}" stroke-width="1.6"/>')
        f.bi(x0 + 16, y + 28, 'Ankle-brachial index', '踝肱指数', 15, ARTERY, 'start', '700')
        f.bi(x0 + 16, y + 68, 'Ankle systolic pressure divided by arm systolic pressure', '踝部收缩压除以上臂收缩压', 12, INK, 'start', '400')
        ty = y + 104
        for en, zh, den, dzh, col in bands:
            f.raw(f'<rect x="{x0 + 16}" y="{ty}" width="14" height="50" rx="3" fill="{col}"/>')
            f.bi(x0 + 40, ty + 16, en, zh, 13, INK, 'start', '700')
            f.bi(x0 + 150, ty + 16, den if len(den) < 34 else den[:den.index(';')], dzh if len(den) < 34 else '动脉僵硬压不瘪', 12, INK, 'start', '400')
            ty += 62
        f.bi(x0 + 16, ty + 14, 'Measured lying down after rest, with a Doppler probe and a cuff.', '休息后平卧测量，用多普勒探头和袖带。', 12, INK, 'start', '400')
        f.save('下肢脉搏与踝肱指数')

    @fig('15')
    def tight_places():
        f = Fig('15', 1900, 1520, 'Tight places: where nerves and vessels of the lower limb get trapped', '狭窄处：下肢神经血管容易受压的位置')
        N = NERVE
        panel(f, 250, 150, 360, 1280, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.085, -0.50, 430, 795, 1240)
        skin(st, op=0.5); lower(st, op=0.85)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.9, outer=True)
        st.cord('Femoral artery', ARTERY, 3.6, op=0.8); st.cord('Anterior tibial artery', ARTERY, 2.6, op=0.7)
        st.cord('Lateral femoral cutaneous nerve', N, 2.6); st.cord('Femoral nerve', N, 3); st.cord('Saphenous nerve', N, 2.6)
        st.cord('Common fibular nerve', N, 3); st.cord('Deep fibular nerve', N, 2.6); st.cord('Superficial fibular nerve', N, 2.4)
        f.end()
        a1 = aty(st, 'Lateral femoral cutaneous nerve', 0.905)
        fa = aty(st, 'Femoral artery', 0.875); a2 = (fa[0] + 30, fa[1] + 4)
        a3 = aty(st, 'Femoral artery', 0.64)
        a5 = aty(st, 'Common fibular nerve', 0.40)
        a6 = aty(st, 'Deep fibular nerve', 0.27)
        for p, r in ((a1, 20), (a2, 16), (a3, 30), (a5, 20), (a6, 34)):
            f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{r}" ry="{r * (2.2 if r > 25 else 1)}" fill="#e2552d" fill-opacity=".18" stroke="#c2401c" stroke-width="2.2" stroke-dasharray="6 4"/>')
        for k, p, dx in ((1, a1, -34), (2, a2, 34), (3, a3, 46), (5, a5, -36), (6, a6, 50)): num(f, p, k, '#c2401c', dx=dx)
        spread(f, 235, [(('Lateral femoral cutaneous nerve', N), '股外侧皮神经', aty(st, 'Lateral femoral cutaneous nerve', 0.86)),
                        (('Common fibular nerve', N), '腓骨颈处的腓总神经', (a5[0] - 20, a5[1])),
                        (('Deep fibular nerve', N), '腓深神经', aty(st, 'Deep fibular nerve', 0.18))], 100, 250, 1400, anchor='end', size=14)
        spread(f, 625, [(('Inguinal ligament', LIG), '腹股沟韧带', mid(st, 'Inguinal ligament')),
                        (('Femoral artery', ARTERY), '股动脉', aty(st, 'Femoral artery', 0.76)),
                        (('Saphenous nerve', N), '隐神经', aty(st, 'Saphenous nerve', 0.50)),
                        ('Anterior compartment of the leg', '小腿前骨筋膜鞘', (a6[0] + 30, a6[1] + 30))], 100, 250, 1400, size=14)
        panel(f, 900, 150, 360, 1280, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.085, -0.50, 1090, 795, 1240)
        skin(sp, op=0.5); lower(sp, op=0.85)
        sp.cord('Popliteal artery', ARTERY, 4); sp.cord('Posterior tibial artery', ARTERY, 3)
        sp.cord('Sciatic nerve', N, 4); sp.cord('Tibial nerve', N, 3.2); sp.cord('Common fibular nerve', N, 3)
        f.end()
        b4 = aty(sp, 'Popliteal artery', 0.44); b7 = aty(sp, 'Tibial nerve', 0.08)
        for p, r in ((b4, 30), (b7, 22)):
            f.raw(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{r}" ry="{r * 1.3}" fill="#e2552d" fill-opacity=".18" stroke="#c2401c" stroke-width="2.2" stroke-dasharray="6 4"/>')
        num(f, b4, 4, '#c2401c', dx=-48); num(f, b7, 7, '#c2401c', dx=-40)
        spread(f, 885, [(('Sciatic nerve', N), '坐骨神经', aty(sp, 'Sciatic nerve', 0.66)),
                        (('Tibial nerve behind the medial malleolus', N), '内踝后方的胫神经', (b7[0] - 20, b7[1] + 14))], 110, 500, 1400, anchor='end', size=14)
        spread(f, 1275, [(('Popliteal artery', ARTERY), '腘动脉', aty(sp, 'Popliteal artery', 0.48)),
                         (('Common fibular nerve', N), '腓总神经', aty(sp, 'Common fibular nerve', 0.43)),
                         (('Posterior tibial artery', ARTERY), '胫后动脉', aty(sp, 'Posterior tibial artery', 0.22))], 110, 500, 1400, size=14)
        steps_card(f, 1470, 150, 400, 'Seven places and what is squeezed', '七处位置，各压到什么', '#c2401c', [
            ('Under the inguinal ligament near the anterior superior iliac spine: lateral femoral cutaneous nerve. Burning on the outer thigh, no weakness.', '髂前上棘旁、腹股沟韧带下方：股外侧皮神经。大腿外侧烧灼感，没有肌力下降。'),
            ('Femoral canal, medial to the femoral vein: bowel can herniate here, below and lateral to the pubic tubercle.', '股静脉内侧的股管：肠管可由此疝出，位置在耻骨结节的外下方。'),
            ('Adductor canal: saphenous nerve and femoral artery. Medial knee and leg pain, or calf claudication.', '收肌管：隐神经和股动脉。膝内侧、小腿内侧痛，或小腿间歇性跛行。'),
            ('Popliteal fossa: popliteal artery, squeezed by the medial head of gastrocnemius or stretched in knee dislocation.', '腘窝：腘动脉，被腓肠肌内侧头压迫，或在膝关节脱位时受牵拉。'),
            ('Fibular neck: common fibular nerve lies on bone under the skin. Foot drop and numb dorsum of the foot.', '腓骨颈：腓总神经贴着骨面、紧靠皮下。足下垂，足背麻木。'),
            ('Compartments of the leg: pressure rises inside a closed fascial sleeve. Pain out of proportion, worse on passive stretch.', '小腿骨筋膜鞘：封闭的筋膜鞘内压力升高。疼痛与伤情不相称，被动牵拉时加重。'),
            ('Tarsal tunnel: tibial nerve under the flexor retinaculum. Burning and tingling in the sole.', '踝管：屈肌支持带下方的胫神经。足底烧灼感和刺麻。')], size=12)
        f.save('下肢神经血管易受压位置')

    @fig('16')
    def acupoints():
        f = Fig('16', 1900, 1520, 'Eight acupoints that lie over the vessels and nerves of the lower limb', '位于下肢血管和神经表面的八个穴位')
        panel(f, 250, 150, 360, 1280, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.085, -0.50, 430, 795, 1240)
        skin(st, op=0.5); lower(st, op=0.85)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.9, outer=True)
        st.cord('Femoral artery', ARTERY, 4); st.cord('Anterior tibial artery', ARTERY, 3, op=0.8); st.cord('Dorsalis pedis artery', ARTERY, 3)
        st.cord('Femoral nerve', NERVE, 2.8); st.cord('Deep fibular nerve', NERVE, 2.4)
        f.end()
        fa = aty(st, 'Femoral artery', 0.878)
        sp12 = (fa[0] - 16, fa[1]); sp11 = aty(st, 'Femoral artery', 0.742)
        st42 = aty(st, 'Dorsalis pedis artery', 0.045)
        m1, m2 = mid(st, 'First metatarsal bone'), mid(st, 'Second metatarsal bone')
        lr3 = ((m1[0] + m2[0]) / 2, (m1[1] + m2[1]) / 2 - 6)
        for p, c, dx, an in ((sp12, 'SP12', -12, 'end'), (sp11, 'SP11', -12, 'end'), (st42, 'ST42', -16, 'end'), (lr3, 'LR3', 16, 'start')): point(f, p[0], p[1], c, dx=dx, dy=5, anchor=an)
        spread(f, 235, [(('Femoral nerve', NERVE), '股神经', aty(st, 'Femoral nerve', 0.86)),
                        (('Deep fibular nerve', NERVE), '腓深神经', aty(st, 'Deep fibular nerve', 0.20))], 100, 250, 1400, anchor='end', size=14)
        spread(f, 625, [(('Inguinal ligament', LIG), '腹股沟韧带', mid(st, 'Inguinal ligament')),
                        (('Femoral artery', ARTERY), '股动脉', aty(st, 'Femoral artery', 0.66)),
                        (('Dorsalis pedis artery', ARTERY), '足背动脉', aty(st, 'Dorsalis pedis artery', 0.062))], 100, 250, 1400, size=14)
        panel(f, 900, 150, 360, 1280, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.085, -0.50, 1090, 795, 1240)
        skin(sp, op=0.5); lower(sp, op=0.85)
        sp.shape('Calcaneal tendon', MUS, tint(MUS), 1.1, op=0.5, rough=False, outer=True)
        sp.cord('Popliteal artery', ARTERY, 4); sp.cord('Posterior tibial artery', ARTERY, 3)
        sp.cord('Tibial nerve', NERVE, 3); sp.cord('Sural nerve', NERVE, 2.2); sp.cord('Small saphenous vein', VEIN, 2.4); sp.cord('Great saphenous vein', VEIN, 2.4, op=0.7)
        f.end()
        bl40 = aty(sp, 'Popliteal artery', 0.447)
        t = ext(sp, 'Tibia', 'left', 0.135, 0.175); sp6 = (t[0] - 8, t[1])
        ki3 = aty(sp, 'Posterior tibial artery', 0.085)
        fb, ct = ext(sp, 'Fibula', 'right', 0.056, 0.085), mid_at(sp, 'Calcaneal tendon', 0.07)
        bl60 = ((fb[0] + ct[0]) / 2 + 4, fb[1])
        for p, c, dx, an in ((bl40, 'BL40', 12, 'start'), (sp6, 'SP6', -12, 'end'), (ki3, 'KI3', -16, 'end'), (bl60, 'BL60', 12, 'start')): point(f, p[0], p[1], c, dx=dx, dy=5, anchor=an)
        spread(f, 885, [(('Tibial nerve', NERVE), '胫神经', aty(sp, 'Tibial nerve', 0.30)),
                        (('Great saphenous vein', VEIN), '大隐静脉', aty(sp, 'Great saphenous vein', 0.22))], 110, 700, 1400, anchor='end', size=14)
        spread(f, 1275, [(('Popliteal artery', ARTERY), '腘动脉', aty(sp, 'Popliteal artery', 0.49)),
                         (('Small saphenous vein', VEIN), '小隐静脉', aty(sp, 'Small saphenous vein', 0.24)),
                         (('Sural nerve', NERVE), '腓肠神经', aty(sp, 'Sural nerve', 0.14))], 110, 500, 1400, size=14)
        bullet_card(f, 1470, 150, 400, 'What lies under each point', '每个穴位下面是什么', '#a3271a', [
            ('SP12 Chongmen: femoral artery on its medial side, femoral nerve nearby.', 'SP12 冲门：内侧是股动脉，附近有股神经。'),
            ('SP11 Jimen: femoral artery, at the apex of the femoral triangle.', 'SP11 箕门：股动脉，在股三角尖附近。'),
            ('ST42 Chongyang: dorsalis pedis artery and deep fibular nerve.', 'ST42 冲阳：足背动脉和腓深神经。'),
            ('LR3 Taichong: deep fibular nerve and the first dorsal metatarsal artery.', 'LR3 太冲：腓深神经和第 1 跖背动脉。'),
            ('BL40 Weizhong: tibial nerve, popliteal vein and popliteal artery, from superficial to deep.', 'BL40 委中：由浅到深依次是胫神经、腘静脉、腘动脉。'),
            ('SP6 Sanyinjiao: great saphenous vein and saphenous nerve in the fat; tibial nerve and posterior tibial vessels deep.', 'SP6 三阴交：皮下有大隐静脉、隐神经；深部是胫神经、胫后血管。'),
            ('KI3 Taixi: posterior tibial artery and tibial nerve.', 'KI3 太溪：胫后动脉和胫神经。'),
            ('BL60 Kunlun: small saphenous vein and sural nerve.', 'BL60 昆仑：小隐静脉和腓肠神经。'),
            ('Positions are approximate on this schematic. This is a learning reference only and does not indicate needle depth, direction or path.', '图上位置为近似。此处仅作学习参照，不表示进针深度、方向或路径。 ')], size=12)
        f.save('下肢血管神经表面的穴位')
