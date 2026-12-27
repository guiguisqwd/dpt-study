"""Figures 08-11: arteries, veins and lymph nodes, nerves that travel with the vessels, cutaneous nerves."""
from nvfig import *  # noqa: F401,F403

N2 = '#8f5f0a'


def nums(f, pts, col, dx=24, dy=0):
    for k, p in enumerate(pts, 1):
        num(f, p, k, col, dx=dx[k - 1] if isinstance(dx, list) else dx, dy=dy[k - 1] if isinstance(dy, list) else dy)


def register(fig):

    @fig('08')
    def arteries():
        f = Fig('08', 1900, 1520, 'Arteries of the lower limb: from the inguinal ligament to the foot (right side)', '下肢动脉：从腹股沟韧带到足（右侧）')
        panel(f, 250, 150, 360, 1280, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.085, -0.50, 430, 795, 1240)
        skin(st, op=0.5); lower(st, op=0.85)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.9, outer=True)
        st.cord('External iliac artery', ARTERY, 4, op=0.5)
        for n in ('Lateral circumflex femoral artery', 'Medial circumflex femoral artery', 'Descending branch of lateral circumflex femoral artery', 'Perforating femoral arteries'): st.cord(n, ARTERY, 1.8, op=0.75)
        st.cord('Deep femoral artery', ARTERY, 3, op=0.8); st.cord('Femoral artery', ARTERY, 4.6)
        st.cord('Popliteal artery', ARTERY, 4.6, op=0.3, dash='7 5')
        st.cord('Anterior tibial artery', ARTERY, 3.4); st.cord('Dorsalis pedis artery', ARTERY, 3.2); st.cord('Arcuate artery', ARTERY, 1.8); st.cord('Dorsal metatarsal arteries', ARTERY, 1.4)
        f.end()
        a = [aty(st, 'Femoral artery', 0.885), aty(st, 'Deep femoral artery', 0.80), aty(st, 'Femoral artery', 0.66), aty(st, 'Femoral artery', 0.57), aty(st, 'Anterior tibial artery', 0.30), aty(st, 'Dorsalis pedis artery', 0.07)]
        nums(f, a, ARTERY, dx=[26, -24, 26, 26, -24, 26])
        spread(f, 235, [(('Lateral circumflex femoral artery', ARTERY), '旋股外侧动脉', aty(st, 'Lateral circumflex femoral artery', 0.845, 0)),
                        (('Deep artery of the thigh', ARTERY), '股深动脉', aty(st, 'Deep femoral artery', 0.74)),
                        (('Perforating arteries', ARTERY), '穿动脉', aty(st, 'Perforating femoral arteries', 0.70, 1)),
                        (('Anterior tibial artery', ARTERY), '胫前动脉', aty(st, 'Anterior tibial artery', 0.22))], 100, 250, 1400, anchor='end', size=14)
        spread(f, 625, [(('Inguinal ligament', LIG), '腹股沟韧带', mid(st, 'Inguinal ligament')), (('Femoral artery', ARTERY), '股动脉', aty(st, 'Femoral artery', 0.75)),
                        ('Adductor hiatus', '收肌腱裂孔', aty(st, 'Femoral artery', 0.566)),
                        (('Dorsalis pedis artery', ARTERY), '足背动脉', aty(st, 'Dorsalis pedis artery', 0.06))], 100, 250, 1400, size=14)
        panel(f, 900, 150, 360, 1280, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.085, -0.50, 1090, 795, 1240)
        skin(sp, op=0.5); lower(sp, op=0.85)
        sp.cord('Femoral artery', ARTERY, 4.6, op=0.3, dash='7 5')
        for n in ('Superior lateral genicular artery', 'Superior medial genicular artery', 'Inferior lateral genicular artery', 'Inferior medial genicular artery', 'Perforating femoral arteries'): sp.cord(n, ARTERY, 1.8, op=0.75)
        sp.cord('Popliteal artery', ARTERY, 4.6); sp.cord('Anterior tibial artery', ARTERY, 3, op=0.35, dash='7 5')
        sp.cord('Posterior tibial artery', ARTERY, 3.6); sp.cord('Fibular artery', ARTERY, 2.8, splines=[0])
        sp.cord('Medial plantar artery', ARTERY, 2); sp.cord('Lateral plantar artery', ARTERY, 2); sp.cord('Plantar arch', ARTERY, 2)
        f.end()
        b = [aty(sp, 'Popliteal artery', 0.50), aty(sp, 'Popliteal artery', 0.385), aty(sp, 'Posterior tibial artery', 0.25), aty(sp, 'Fibular artery', 0.25, 0), aty(sp, 'Posterior tibial artery', 0.075)]
        for k, (p, dx) in enumerate(zip(b, (-26, -26, -26, 26, -26)), 7): num(f, p, k, ARTERY, dx=dx)
        spread(f, 885, [(('Popliteal artery', ARTERY), '腘动脉', aty(sp, 'Popliteal artery', 0.46)), (('Posterior tibial artery', ARTERY), '胫后动脉', aty(sp, 'Posterior tibial artery', 0.18)),
                        ('Medial malleolus', '内踝', ext(sp, 'Tibia', 'bottom'))], 110, 600, 1400, anchor='end', size=14)
        spread(f, 1275, [(('Genicular arteries', ARTERY), '膝动脉', aty(sp, 'Superior lateral genicular artery', 0.50)),
                         (('Fibular artery', ARTERY), '腓动脉', aty(sp, 'Fibular artery', 0.18, 0)),
                         (('Plantar arteries and plantar arch', ARTERY), '足底动脉和足底弓', aty(sp, 'Lateral plantar artery', 0.03))], 110, 600, 1400, size=14)
        steps_card(f, 1470, 150, 400, 'The main channel, in order', '主干，按顺序', ARTERY, [
            ('The external iliac artery passes under the inguinal ligament at the mid-inguinal point and is renamed the femoral artery.', '髂外动脉在腹股沟中点经腹股沟韧带深面，改名为股动脉。'),
            ('The deep artery of the thigh leaves it in the femoral triangle and supplies the thigh.', '股深动脉在股三角内发出，供应大腿。'),
            ('The femoral artery runs through the adductor canal.', '股动脉穿过收肌管。'),
            ('At the adductor hiatus it reaches the back of the knee.', '在收肌腱裂孔转到膝后。'),
            ('The anterior tibial artery passes above the interosseous membrane into the anterior compartment.', '胫前动脉从骨间膜上方穿到前骨筋膜鞘。'),
            ('At the ankle it is renamed the dorsalis pedis artery.', '到踝前改名为足背动脉。'),
            ('The popliteal artery lies deepest in the popliteal fossa and gives the genicular arteries.', '腘动脉在腘窝最深处，发出膝动脉。'),
            ('It divides at the lower border of popliteus.', '在腘肌下缘分叉。'),
            ('The posterior tibial artery runs in the deep posterior compartment.', '胫后动脉走在后鞘深部。'),
            ('The fibular artery runs down behind the fibula.', '腓动脉沿腓骨后方下行。'),
            ('Behind the medial malleolus the posterior tibial artery divides into the plantar arteries.', '胫后动脉在内踝后方分为足底内、外侧动脉。')], size=12)
        f.save('下肢动脉')

    @fig('09')
    def veins():
        f = Fig('09', 1900, 1520, 'Veins and lymph nodes of the lower limb: superficial and deep (right side)', '下肢静脉与淋巴结：浅层和深层（右侧）')
        V2 = '#7f9bd6'
        panel(f, 250, 150, 360, 1280, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.085, -0.50, 430, 795, 1240)
        skin(st, op=0.5); lower(st, op=0.8)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.9, outer=True)
        for n in ('Anterior tibial veins', 'Deep femoral vein'): st.cord(n, V2, 2.6, op=0.9)
        st.cord('External iliac vein', V2, 5, op=0.6); st.cord('Femoral vein', V2, 5.4)
        st.cord('Dorsal venous arch of foot', VEIN, 2.4); st.cord('Great saphenous vein', VEIN, 3.6, splines=[0])
        for n in ('Inferior superficial inguinal nodes', 'Superolateral superficial inguinal nodes', 'Superomedial superficial inguinal nodes', '(Proximal deep inguinal node)'):
            st.shape(n, LYMPH, tint(LYMPH, 0.3), 1.4, rough=False)
        f.end()
        g = [aty(st, 'Great saphenous vein', 0.075, 0), aty(st, 'Great saphenous vein', 0.25, 0), aty(st, 'Great saphenous vein', 0.45, 0), aty(st, 'Great saphenous vein', 0.70, 0), aty(st, 'Great saphenous vein', 0.845, 0)]
        nums(f, g, VEIN, dx=[28, 28, 28, 28, 28])
        spread(f, 235, [(('Superficial inguinal lymph nodes', LYMPH), '腹股沟浅淋巴结', mid(st, 'Superolateral superficial inguinal nodes')),
                        (('Femoral vein (deep)', shade(V2, 0.8)), '股静脉（深）', aty(st, 'Femoral vein', 0.72)),
                        (('Anterior tibial veins (deep)', shade(V2, 0.8)), '胫前静脉（深）', aty(st, 'Anterior tibial veins', 0.28)),
                        (('Dorsal venous arch', VEIN), '足背静脉弓', aty(st, 'Dorsal venous arch of foot', 0.055))], 110, 250, 1400, anchor='end', size=14)
        spread(f, 625, [(('Saphenous opening', VEIN), '隐静脉裂孔', aty(st, 'Great saphenous vein', 0.85, 0)),
                        (('Great saphenous vein (superficial)', VEIN), '大隐静脉（浅）', aty(st, 'Great saphenous vein', 0.60, 0)),
                        ('Medial condyle of the femur', '股骨内侧髁', ext(st, 'Femur', 'right', 0.44, 0.48)), ('Medial malleolus', '内踝', ext(st, 'Tibia', 'bottom'))], 110, 250, 1400, size=14)
        panel(f, 900, 150, 360, 1280, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.085, -0.50, 1090, 795, 1240)
        skin(sp, op=0.5); lower(sp, op=0.8)
        for n in ('Posterior tibial veins', 'Fibular veins'): sp.cord(n, V2, 2.6, op=0.9)
        sp.cord('Popliteal vein', V2, 5.4); sp.cord('Femoral vein', V2, 5.4, op=0.35, dash='7 5')
        sp.cord('Small saphenous vein', VEIN, 3.4)
        for n in ('Deep popliteal nodes', 'Superficial popliteal nodes'): sp.shape(n, LYMPH, tint(LYMPH, 0.3), 1.4, rough=False)
        f.end()
        s = [aty(sp, 'Small saphenous vein', 0.06), aty(sp, 'Small saphenous vein', 0.25), aty(sp, 'Small saphenous vein', 0.40), aty(sp, 'Small saphenous vein', 0.48)]
        nums(f, s, N2, dx=[30, 30, 30, 30])
        spread(f, 885, [(('Popliteal vein (deep)', shade(V2, 0.8)), '腘静脉（深）', aty(sp, 'Popliteal vein', 0.52)), (('Popliteal lymph nodes', LYMPH), '腘淋巴结', mid(sp, 'Deep popliteal nodes')),
                        (('Posterior tibial veins (deep)', shade(V2, 0.8)), '胫后静脉（深）', aty(sp, 'Posterior tibial veins', 0.2))], 110, 560, 1400, anchor='end', size=14)
        spread(f, 1275, [(('Small saphenous vein (superficial)', VEIN), '小隐静脉（浅）', aty(sp, 'Small saphenous vein', 0.32)),
                         (('Fibular veins (deep)', shade(V2, 0.8)), '腓静脉（深）', aty(sp, 'Fibular veins', 0.15)), ('Lateral malleolus', '外踝', ext(sp, 'Fibula', 'bottom'))], 110, 600, 1400, size=14)
        y = steps_card(f, 1470, 150, 400, 'Great saphenous vein', '大隐静脉', VEIN, [
            ('Begins at the medial end of the dorsal venous arch and passes in front of the medial malleolus.', '起自足背静脉弓内侧端，经内踝前方。'),
            ('Ascends the medial side of the leg with the saphenous nerve.', '伴隐神经沿小腿内侧上行。'),
            ('Passes behind the medial condyle of the femur.', '经股骨内侧髁后方。'),
            ('Ascends the medial side of the thigh.', '沿大腿内侧上行。'),
            ('Passes through the saphenous opening and joins the femoral vein.', '穿隐静脉裂孔，注入股静脉。')], size=12)
        y = steps_card(f, 1470, y, 400, 'Small saphenous vein', '小隐静脉', N2, [
            ('Begins at the lateral end of the dorsal venous arch and passes behind the lateral malleolus.', '起自足背静脉弓外侧端，经外踝后方。'),
            ('Ascends the back of the leg with the sural nerve.', '伴腓肠神经沿小腿后面上行。'),
            ('Passes between the two heads of gastrocnemius.', '从腓肠肌两头之间穿过。'),
            ('Pierces the popliteal fascia and joins the popliteal vein.', '穿腘筋膜，注入腘静脉。')], size=12)
        legend(f, 1480, y + 30, [(VEIN, 'Superficial vein, above the deep fascia', '浅静脉，在深筋膜以外', 'line'), (V2, 'Deep vein, beside the artery of the same name', '深静脉，与同名动脉伴行', 'line'), (LYMPH, 'Lymph nodes', '淋巴结', 'fill')], 13, 50)
        f.save('下肢静脉与淋巴结')

    @fig('10')
    def nerves_with_vessels():
        f = Fig('10', 1900, 1560, 'Nerves of the lower limb and the vessels they travel with (right side)', '下肢神经及其伴行的血管（右侧）')
        N3 = '#e0b548'
        panel(f, 290, 150, 300, 1280, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.085, -0.50, 440, 795, 1240)
        skin(st, op=0.5); lower(st, op=0.8)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.9, outer=True)
        for n in ('Femoral artery', 'Anterior tibial artery', 'Dorsalis pedis artery'): st.cord(n, ARTERY, 2.6, op=0.45)
        st.cord('Great saphenous vein', VEIN, 2.4, splines=[0], op=0.45)
        st.cord('Lateral femoral cutaneous nerve', N3, 2.6, splines=[0], dash='8 5')
        st.cord('Femoral nerve', NERVE, 4.2, splines=[0]); st.cord('Anterior cutaneous branches of femoral nerve', NERVE, 2.2, dash='8 5')
        st.cord('Saphenous nerve', NERVE, 3, splines=[0, 1])
        st.cord('Common fibular nerve', N2, 3, op=0.5); st.cord('Deep fibular nerve', N2, 3.2); st.cord('Superficial fibular nerve', N2, 2.6, dash='8 5')
        st.cord('Medial dorsal cutaneous nerve of foot', N2, 1.8, dash='8 5', splines=[0]); st.cord('Intermediate dorsal cutaneous nerve of foot', N2, 1.8, dash='8 5', splines=[0])
        f.end()
        a = [aty(st, 'Femoral nerve', 0.90, 0), aty(st, 'Femoral nerve', 0.83, 0), aty(st, 'Saphenous nerve', 0.66, 0), aty(st, 'Saphenous nerve', 0.42, 0), aty(st, 'Saphenous nerve', 0.20, 1)]
        nums(f, a, NERVE, dx=[-26, -26, 28, 28, 28])
        d = [st.P([-0.118, 0.395, 0]), aty(st, 'Deep fibular nerve', 0.28), aty(st, 'Deep fibular nerve', 0.07)]
        nums(f, d, N2, dx=[-28, -26, -26])
        spread(f, 278, [(('Lateral cutaneous nerve of the thigh', shade(N3, 0.75)), '股外侧皮神经', aty(st, 'Lateral femoral cutaneous nerve', 0.78, 0)),
                        (('Femoral nerve', shade(NERVE, 0.8)), '股神经', aty(st, 'Femoral nerve', 0.87, 0)),
                        (('Common fibular nerve', N2), '腓总神经（绕腓骨颈）', d[0]),
                        (('Superficial fibular nerve', N2), '腓浅神经', aty(st, 'Superficial fibular nerve', 0.22)),
                        (('Deep fibular nerve', N2), '腓深神经', aty(st, 'Deep fibular nerve', 0.16))], 110, 250, 1400, anchor='end', size=13)
        spread(f, 602, [(('Femoral artery', ARTERY), '股动脉', aty(st, 'Femoral artery', 0.78)),
                        (('Saphenous nerve (adductor canal)', shade(NERVE, 0.8)), '隐神经（收肌管内）', aty(st, 'Saphenous nerve', 0.60, 0)),
                        (('Saphenous nerve (medial leg)', shade(NERVE, 0.8)), '隐神经（小腿内侧）', aty(st, 'Saphenous nerve', 0.30, 1)),
                        (('Great saphenous vein', VEIN), '大隐静脉', aty(st, 'Great saphenous vein', 0.14, 0))], 110, 250, 1400, size=13)
        panel(f, 990, 150, 300, 1280, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.085, -0.50, 1140, 795, 1240)
        skin(sp, op=0.5); lower(sp, op=0.8)
        ctx(sp, ['Piriformis muscle'], MUS, 0.5)
        for n in ('Popliteal artery', 'Posterior tibial artery'): sp.cord(n, ARTERY, 2.6, op=0.45)
        sp.cord('Small saphenous vein', VEIN, 2.4, op=0.5)
        sp.cord('Posterior femoral cutaneous nerve', N3, 2.4, dash='8 5', splines=[0])
        sp.cord('Sciatic nerve', NERVE, 5, splines=[0]); sp.cord('Tibial nerve', NERVE, 4); sp.cord('Medial plantar nerve', NERVE, 2, splines=[0]); sp.cord('Lateral plantar nerve', NERVE, 2)
        sp.cord('Common fibular nerve', N2, 3.4)
        sp.cord('Medial sural cutaneous nerve', NERVE, 2.2, dash='8 5'); sp.cord('Sural communicating branch of common fibular nerve', N2, 2.2, dash='8 5'); sp.cord('Sural nerve', NERVE, 2.2, dash='8 5', splines=[0])
        f.end()
        b = [aty(sp, 'Sciatic nerve', 0.86, 0), aty(sp, 'Sciatic nerve', 0.68, 0), aty(sp, 'Tibial nerve', 0.50), aty(sp, 'Tibial nerve', 0.27), aty(sp, 'Tibial nerve', 0.075)]
        nums(f, b, NERVE, dx=[-28, -28, -28, -28, -28])
        spread(f, 978, [(('Sciatic nerve', shade(NERVE, 0.8)), '坐骨神经', aty(sp, 'Sciatic nerve', 0.76, 0)),
                        (('Tibial nerve', shade(NERVE, 0.8)), '胫神经', aty(sp, 'Tibial nerve', 0.45)),
                        (('Posterior tibial artery', ARTERY), '胫后动脉', aty(sp, 'Posterior tibial artery', 0.18))], 110, 560, 1400, anchor='end', size=13)
        spread(f, 1302, [(('Piriformis', shade(MUS)), '梨状肌', mid(sp, 'Piriformis muscle')),
                         (('Posterior femoral cutaneous nerve', shade(N3, 0.75)), '股后皮神经', aty(sp, 'Posterior femoral cutaneous nerve', 0.74, 0)),
                         (('Common fibular nerve', N2), '腓总神经', aty(sp, 'Common fibular nerve', 0.47)),
                         (('Sural nerve', shade(NERVE, 0.8)), '腓肠神经', aty(sp, 'Sural nerve', 0.22, 0))], 110, 250, 1400, size=13)
        y = steps_card(f, 1545, 150, 335, 'Femoral nerve to saphenous nerve (L2–L4)', '股神经到隐神经（L2–L4）', NERVE, [
            ('Passes under the inguinal ligament, lateral to the femoral artery and outside the femoral sheath.', '经腹股沟韧带深面，在股动脉外侧、股鞘之外。'),
            ('Divides about 4 cm below the ligament into muscular and cutaneous branches.', '在韧带下约 4 cm 处分为肌支和皮支。'),
            ('The saphenous nerve runs through the adductor canal and crosses in front of the femoral artery.', '隐神经穿过收肌管，从前方跨过股动脉。'),
            ('It becomes superficial on the medial side of the knee, between sartorius and gracilis.', '在膝内侧、缝匠肌和股薄肌之间穿到皮下。'),
            ('It runs down the medial leg with the great saphenous vein.', '伴大隐静脉沿小腿内侧下行。')], size=12)
        y = steps_card(f, 1545, y, 335, 'Sciatic nerve to tibial nerve (L4–S3)', '坐骨神经到胫神经（L4–S3）', shade(NERVE, 0.85), [
            ('Leaves the pelvis below piriformis.', '从梨状肌下方出骨盆。'),
            ('Runs down the back of the thigh deep to the long head of biceps femoris.', '在股二头肌长头深面沿大腿后面下行。'),
            ('Divides at the apex of the popliteal fossa; the tibial nerve lies superficial to the popliteal vein and artery.', '在腘窝上角分叉；胫神经位于腘静脉和腘动脉的浅面。'),
            ('Runs in the deep posterior compartment with the posterior tibial artery.', '在后鞘深部伴胫后动脉下行。'),
            ('Passes through the tarsal tunnel and divides into the plantar nerves.', '穿过踝管，分为足底内、外侧神经。')], size=12)
        steps_card(f, 1545, y, 335, 'Common fibular nerve (L4–S2)', '腓总神经（L4–S2）', N2, [
            ('Follows the biceps femoris tendon and winds around the neck of the fibula, where it divides.', '沿股二头肌腱走行，绕过腓骨颈并在此分叉。'),
            ('The deep fibular nerve joins the anterior tibial artery on the interosseous membrane.', '腓深神经在骨间膜前面与胫前动脉会合。'),
            ('It crosses the front of the ankle with the dorsalis pedis artery and ends in the first web space.', '伴足背动脉越过踝前，终于第 1 趾蹼。')], size=12)
        f.save('下肢神经及其伴行血管')

    @fig('11')
    def cutaneous():
        f = Fig('11', 1900, 1640, 'Cutaneous nerves of the lower limb: which nerve supplies which skin (right side)', '下肢皮神经：哪条神经管哪片皮肤（右侧）')
        K = {'lfcn': '#d98a2b', 'fem': '#c2573a', 'obt': '#a0527a', 'gf': '#8a7a3a', 'saph': '#b0457a', 'lsc': '#3f8f5f', 'sfn': '#4f8a9c', 'dfn': '#253b36',
             'sural': '#4f7fb5', 'pfcn': '#7a5aa6', 'calc': '#6b7f3a'}

        def Z(st, pts, col): zone(f, [st.P([x, y, 0]) for x, y in pts], col, op=0.42, dash='1 0', w=1.2)

        panel(f, 330, 150, 380, 1280, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.085, -0.50, 520, 795, 1240)
        skin(st, op=0.95); lower(st, op=0.35)
        Z(st, [(-0.15, 0.88), (-0.125, 0.86), (-0.118, 0.66), (-0.125, 0.50), (-0.142, 0.50), (-0.156, 0.68)], K['lfcn'])
        Z(st, [(-0.115, 0.83), (-0.06, 0.80), (-0.05, 0.64), (-0.062, 0.49), (-0.115, 0.49), (-0.112, 0.66)], K['fem'])
        Z(st, [(-0.045, 0.74), (-0.022, 0.72), (-0.026, 0.60), (-0.048, 0.60)], K['obt'])
        Z(st, [(-0.085, 0.885), (-0.03, 0.855), (-0.04, 0.815), (-0.09, 0.84)], K['gf'])
        Z(st, [(-0.066, 0.44), (-0.04, 0.42), (-0.037, 0.25), (-0.05, 0.085), (-0.062, 0.045), (-0.07, 0.085), (-0.066, 0.25)], K['saph'])
        Z(st, [(-0.142, 0.42), (-0.112, 0.42), (-0.108, 0.30), (-0.118, 0.24), (-0.14, 0.27)], K['lsc'])
        Z(st, [(-0.128, 0.235), (-0.085, 0.235), (-0.08, 0.10), (-0.078, 0.035), (-0.125, 0.03), (-0.118, 0.10)], K['sfn'])
        web = st.P([-0.092, 0.022, 0]); f.circle(web[0], web[1], 9, K['dfn'], '#fff', 2)
        f.end()
        spread(f, 318, [(('Lateral cutaneous nerve of the thigh', K['lfcn']), '股外侧皮神经（L2–L3）', st.P([-0.14, 0.70, 0])),
                        (('Anterior cutaneous branches (femoral nerve)', K['fem']), '股神经前皮支', st.P([-0.095, 0.62, 0])),
                        (('Lateral sural cutaneous nerve', K['lsc']), '腓肠外侧皮神经（腓总神经）', st.P([-0.127, 0.34, 0])),
                        (('Superficial fibular nerve', K['sfn']), '腓浅神经', st.P([-0.105, 0.15, 0])),
                        (('Deep fibular nerve: first web space', K['dfn']), '腓深神经：第 1 趾蹼', web)], 120, 300, 1400, anchor='end', size=13)
        spread(f, 725, [(('Genitofemoral and ilio-inguinal nerves', K['gf']), '生殖股神经股支和髂腹股沟神经', st.P([-0.05, 0.85, 0])),
                        (('Cutaneous branch of the obturator nerve', K['obt']), '闭孔神经皮支', st.P([-0.034, 0.66, 0])),
                        (('Saphenous nerve (femoral)', K['saph']), '隐神经（股神经）', st.P([-0.05, 0.30, 0]))], 130, 300, 1400, size=13)
        panel(f, 1050, 150, 380, 1280, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.085, -0.50, 1240, 795, 1240)
        skin(sp, op=0.95); lower(sp, op=0.35)
        Z(sp, [(-0.12, 0.83), (-0.058, 0.83), (-0.05, 0.62), (-0.062, 0.44), (-0.075, 0.33), (-0.1, 0.33), (-0.112, 0.44), (-0.125, 0.62)], K['pfcn'])
        Z(sp, [(-0.158, 0.80), (-0.128, 0.80), (-0.128, 0.58), (-0.15, 0.56)], K['lfcn'])
        Z(sp, [(-0.046, 0.76), (-0.02, 0.74), (-0.03, 0.56), (-0.046, 0.52)], K['obt'])
        Z(sp, [(-0.145, 0.42), (-0.115, 0.43), (-0.105, 0.31), (-0.125, 0.25), (-0.143, 0.30)], K['lsc'])
        Z(sp, [(-0.06, 0.42), (-0.038, 0.40), (-0.04, 0.22), (-0.052, 0.10), (-0.066, 0.12), (-0.07, 0.30)], K['saph'])
        Z(sp, [(-0.12, 0.24), (-0.075, 0.29), (-0.07, 0.14), (-0.082, 0.075), (-0.105, 0.03), (-0.125, 0.035), (-0.118, 0.12)], K['sural'])
        Z(sp, [(-0.093, 0.062), (-0.06, 0.06), (-0.058, 0.02), (-0.09, 0.015)], K['calc'])
        f.end()
        spread(f, 1038, [(('Medial calcaneal branches (tibial nerve)', K['calc']), '胫神经跟内侧支', sp.P([-0.07, 0.04, 0]))], 130, 620, 1400, anchor='end', size=13)
        spread(f, 1445, [(('Lateral cutaneous nerve of the thigh', K['lfcn']), '股外侧皮神经', sp.P([-0.142, 0.70, 0])),
                         (('Posterior cutaneous nerve of the thigh (S1–S3)', K['pfcn']), '股后皮神经（S1–S3）', sp.P([-0.09, 0.60, 0])),
                         (('Lateral sural cutaneous nerve', K['lsc']), '腓肠外侧皮神经', sp.P([-0.13, 0.35, 0])),
                         (('Sural nerve (tibial and common fibular)', K['sural']), '腓肠神经（胫神经和腓总神经）', sp.P([-0.1, 0.16, 0]))], 130, 300, 1400, size=13)
        bullet_card(f, 1445, 1310, 425, 'Sole of the foot (not shown)', '足底（图中未画）', INK, [
            ('Medial plantar nerve: medial part of the sole and the plantar side of the medial three and a half toes.', '足底内侧神经：足底内侧部和内侧三个半趾的跖面。'),
            ('Lateral plantar nerve: lateral part of the sole and the lateral one and a half toes.', '足底外侧神经：足底外侧部和外侧一个半趾。'),
            ('Medial calcaneal branches of the tibial nerve: the heel.', '胫神经跟内侧支：足跟。'),
            ('Sural nerve: lateral border of the foot. Saphenous nerve: medial border as far as the midfoot.', '腓肠神经：足外侧缘。隐神经：足内侧缘，到足中部。')], size=12)
        f.save('下肢皮神经分布')
