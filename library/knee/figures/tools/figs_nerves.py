"""Figures 08-11: bursae, femoral and saphenous nerves, popliteal fossa, common fibular nerve."""
from kneefig import *
from figs_muscles import thigh


def ghost(st, mid, op=0.35): st.muscle(mid, op=op, w=1.1)


def register(fig):
    @fig('08')
    def _():
        f = Fig('08', 1500, 1100, 'Bursae and fat pad of the right knee, lateral view', '右膝的滑囊与髌下脂肪垫：外侧面观')
        s = Stage(f, 'lat', -0.02, -0.44, 700, 560, 3900)
        clip_begin(f, 380, 130, 640, 880)
        skin = [s.L(z, y) for z, y in [(0.066, 0.58), (0.054, 0.52), (0.038, 0.48), (0.027, 0.458), (0.0245, 0.435), (0.021, 0.41), (0.0185, 0.39), (0.017, 0.36), (0.016, 0.31)]]
        f.raw(f'<path d="{curve(skin)}" fill="none" stroke="{SKIN}" stroke-width="2.2"/>')
        bones(s, patella=False)
        s.shape('Rectus femoris muscle', LIG, LIG_F, 1.4, op=0.95, outer=True)     # tendon and patellar ligament in this region
        s.bone('Patella', outer=True)
        s.shape('Infrapatellar fat pad', FAT, FAT_F, 1.5, op=0.95, outer=True)
        for n in ('Suprapatellar bursa', 'Subcutaneous prepatellar bursa', 'Subcutaneous infrapatellar bursa', 'Deep infrapatellar bursa'):
            s.shape(n, BURSA, BURSA_F, 1.6, op=0.95, outer=True)
        s.shape('Semimembranosus bursa', BURSA, BURSA_F, 1.4, op=0.8, dash='5 4', outer=True)
        s.shape('Anserine bursa', BURSA, BURSA_F, 1.4, op=0.8, dash='5 4', outer=True)
        f.end()
        R = lambda y, en, zh, to, col=INK: label(f, 1010, y, en, zh, col, 'start', 14, to=to)
        R(190, 'Quadriceps tendon', '股四头肌腱', (868, 300))
        R(270, 'Suprapatellar bursa: opens into the joint', '髌上囊：与关节腔相通', (800, 250), BURSA)
        R(350, 'Skin', '皮肤', (900, 400), GREY)
        R(430, 'Patella', '髌骨', (812, 530))
        R(510, 'Prepatellar bursa', '髌前囊', (846, 555), BURSA)
        R(590, 'Infrapatellar fat pad', '髌下脂肪垫', (752, 588), '#8a6d1b')
        R(670, 'Deep infrapatellar bursa', '髌下深囊', (794, 655), BURSA)
        R(750, 'Subcutaneous infrapatellar bursa', '髌下皮下囊', (818, 680), BURSA)
        R(830, 'Patellar ligament', '髌韧带', (792, 770))
        L = lambda y, en, zh, to, col=INK: label(f, 40, y, en, zh, col, 'start', 14, to=to)
        L(250, 'Femur', '股骨', (700, 300))
        L(520, 'Lateral femoral condyle', '股骨外侧髁', (600, 520))
        L(640, 'Semimembranosus bursa (medial side, behind)', '半膜肌囊（在内侧后方）', (640, 680), BURSA)
        L(760, 'Anserine bursa (medial side)', '鹅足囊（在内侧）', (668, 800), BURSA)
        L(880, 'Head of the fibula', '腓骨头', (585, 665))
        L(960, 'Tibia', '胫骨', (720, 930))
        f.bi(40, 150, 'Back ← → Front', '后 ← → 前', 13, GREY, 'start', '400')
        note(f, 1010, 920, ['Dashed outlines lie on the medial side of the knee.', 'Swelling above the patella = fluid in the joint.'], ['虚线轮廓的结构位于膝内侧。', '髌骨上方肿胀 = 关节内有积液。'], size=13)
        f.save('膝关节滑囊与脂肪垫')

    @fig('09')
    def _():
        f = Fig('09', 1700, 1180, 'Femoral nerve (L2–L4) and saphenous nerve', '股神经（L2–L4）与隐神经')
        k = 1250
        s = Stage(f, 'ant', -0.085, -0.62, 330, 600, k)
        clip_begin(f, 50, 110, 560, 960); thigh(s)
        for m in ('vastus-lateralis', 'vastus-medialis', 'rectus-femoris', 'sartorius'): ghost(s, m, 0.3)
        s.cord('Femoral artery', ARTERY, 2.4, op=0.7)
        s.cord('Great saphenous vein', VEIN, 2.0, op=0.45, splines=[0])
        s.cord('Femoral nerve', NERVE, 4.5); s.cord('Anterior cutaneous branches of femoral nerve', NERVE, 2.2)
        s.cord('Saphenous nerve', NERVE, 3.4, splines=[0, 1]); s.cord('Infrapatellar branch of saphenous nerve', NERVE, 2.6)
        f.end()
        ing = [s.P(pt('Anterior superior iliac spine')), s.P(pt('Pubic tubercle'))]
        f.path('M%.1f,%.1f L%.1f,%.1f' % (*ing[0], *ing[1]), LIG, 3, dash='7 4', rough=False)
        for n, p3 in ((1, [-0.073, 0.893, 0]), (2, [-0.074, 0.80, 0]), (3, [-0.060, 0.62, 0]), (4, [-0.046, 0.415, 0]), (5, [-0.058, 0.27, 0])):
            q = s.P(p3); f.step(q[0] + (26 if n != 2 else -30), q[1], n, '#7a5a12')
        lab(s, 60, 250, 'Inguinal ligament', '腹股沟韧带', None, to=(ing[0][0] + 40, ing[0][1] + 18), size=13)
        lab(s, 60, 520, 'Branches to the quadriceps', '到股四头肌的肌支', [-0.068, 0.66, 0], size=13)
        lab(s, 60, 900, 'Infrapatellar branch', '髌下支', [-0.078, 0.35, 0], size=13, col='#7a5a12')
        lab(s, 470, 420, 'Femoral artery', '股动脉', [-0.058, 0.70, 0], size=13, col=ARTERY)
        lab(s, 470, 640, 'Saphenous nerve', '隐神经', [-0.050, 0.50, 0], size=13, col='#7a5a12')
        lab(s, 470, 780, 'Great saphenous vein', '大隐静脉', [-0.036, 0.46, 0], size=13, col=VEIN)
        lab(s, 470, 180, 'Femoral nerve (L2–L4)', '股神经（L2–L4）', [-0.066, 0.955, 0], size=14, col='#7a5a12')
        y = 150
        for n, (ten, tzh, en, zh) in enumerate([
            ('Under the inguinal ligament', '腹股沟韧带下方', 'The femoral nerve enters the thigh lateral to the femoral artery.', '股神经在股动脉外侧进入大腿。'),
            ('Muscular branches', '肌支', 'It breaks up about 4 cm below the ligament: branches to sartorius and the four heads of the quadriceps.', '在韧带下方约 4 cm 处分支：到缝匠肌和股四头肌的四个头。'),
            ('Adductor canal', '收肌管', 'The saphenous nerve runs with the femoral artery and crosses in front of it from lateral to medial.', '隐神经伴股动脉下行，从动脉前方由外侧跨到内侧。'),
            ('Medial side of the knee', '膝内侧', 'It reaches the skin between the tendons of sartorius and gracilis; the infrapatellar branch turns forward below the patella.', '在缝匠肌腱和股薄肌腱之间到达皮下；髌下支转向髌骨下方。'),
            ('Leg and foot', '小腿和足', 'It follows the great saphenous vein: skin of the medial leg and foot. No muscles.', '伴大隐静脉下行：小腿和足内侧的皮肤。不支配肌肉。')], 1):
            y = card(f, 760, y, 560, en, zh, col='#7a5a12', size=14, title=(ten, tzh), num=n)
        note(f, 760, y + 30, ['Test: resisted knee extension; patellar reflex (L2–L4).'], ['检查：抗阻伸膝；髌腱反射（L2–L4）。'], size=13)
        f.save('股神经与隐神经')

    @fig('10')
    def _():
        f = Fig('10', 1700, 1180, 'Popliteal fossa: the sciatic nerve (L4–S3) divides', '腘窝：坐骨神经（L4–S3）在这里分支')
        s = Stage(f, 'post', 0.08, -0.455, 620, 600, 3000)
        clip_begin(f, 330, 120, 600, 950); bones(s, patella=False)
        s.muscle('popliteus', op=0.6)
        for m in ('semimembranosus', 'semitendinosus', 'biceps-femoris', 'plantaris', 'gastrocnemius-lateral', 'gastrocnemius-medial'): s.muscle(m, op=0.72)
        s.cord('Popliteal artery', ARTERY, 6); s.cord('Popliteal vein', VEIN, 6)
        s.cord('Small saphenous vein', VEIN, 2.6, op=0.8)
        s.cord('Sciatic nerve', NERVE, 7, splines=[0]); s.cord('Tibial nerve', NERVE, 5.5); s.cord('Common fibular nerve', NERVE, 4.5)
        f.end()
        L = lambda y, en, zh, to, col=INK: label(f, 40, y, en, zh, col, 'start', 14, to=to)
        L(200, 'Semitendinosus', '半腱肌', (530, 260))
        L(290, 'Semimembranosus', '半膜肌', (462, 420))
        L(400, 'Popliteal artery: the deepest', '腘动脉：位置最深', (598, 440), ARTERY)
        L(510, 'Popliteal vein', '腘静脉', (610, 560), VEIN)
        L(800, 'Medial head of gastrocnemius', '腓肠肌内侧头', (540, 820))
        L(950, 'Small saphenous vein', '小隐静脉', (617, 960), VEIN)
        R = lambda y, en, zh, to, col=INK: label(f, 960, y, en, zh, col, 'start', 14, to=to)
        R(170, 'Sciatic nerve (L4–S3)', '坐骨神经（L4–S3）', (606, 200), '#7a5a12')
        R(260, 'Biceps femoris', '股二头肌', (700, 300))
        R(350, 'The nerve divides at the top of the fossa', '神经在腘窝上角分支', (610, 345), '#7a5a12')
        R(440, 'Plantaris', '跖肌', (678, 450))
        R(530, 'Tibial nerve: midline, the most superficial', '胫神经：沿正中下行，位置最浅', (624, 560), '#7a5a12')
        R(620, 'Common fibular nerve: along biceps femoris', '腓总神经：沿股二头肌内侧缘', (672, 650), '#7a5a12')
        R(800, 'Lateral head of gastrocnemius', '腓肠肌外侧头', (735, 880))
        f.bi(350, 1090, 'Medial', '内侧', 13, GREY, 'start', '400'); f.bi(900, 1090, 'Lateral', '外侧', 13, GREY, 'end', '400')
        card(f, 1330, 240, 330, 'Popliteal artery, then popliteal vein, then tibial nerve.', '腘动脉 → 腘静脉 → 胫神经。', col='#324c44', size=14, title=('Deep to superficial', '由深到浅'))
        card(f, 1330, 420, 330, 'Above: semimembranosus with semitendinosus (medial), biceps femoris (lateral). Below: the two heads of gastrocnemius, with plantaris on the lateral side.',
             '上界内侧为半膜肌和半腱肌，外侧为股二头肌；下界为腓肠肌的两个头，外侧还有跖肌。', col='#324c44', size=14, title=('Borders of the diamond', '菱形的四条边'))
        f.save('腘窝与坐骨神经分支')

    @fig('11')
    def _():
        f = Fig('11', 1700, 1180, 'Common fibular nerve (L4–S2) at the neck of the fibula', '腓骨颈处的腓总神经（L4–S2）')
        s = Stage(f, 'lat', -0.03, -0.40, 520, 600, 3000)
        clip_begin(f, 200, 120, 660, 950); bones(s)
        s.muscle('biceps-femoris', op=0.6); s.muscle('gastrocnemius-lateral', op=0.4)
        s.shape('Fibularis longus muscle', '#8a6d3b', tint('#8a6d3b'), 1.3, op=0.45, outer=True)
        s.shape('Tibialis anterior muscle', '#7d8a99', tint('#7d8a99'), 1.3, op=0.45, outer=True)
        s.cord('Sciatic nerve', NERVE, 7, splines=[0]); s.cord('Tibial nerve', NERVE, 4, op=0.5); s.cord('Common fibular nerve', NERVE, 5)
        s.cord('Superficial fibular nerve', NERVE, 3.4); s.cord('Deep fibular nerve', NERVE, 3.4)
        f.end()
        nk = s.P([0, 0.381, -0.043])
        f.raw(f'<circle cx="{nk[0]:.1f}" cy="{nk[1]:.1f}" r="34" fill="none" stroke="#c0392b" stroke-width="2.4" stroke-dasharray="6 4"/>')
        L = lambda y, en, zh, to, col=INK: label(f, 40, y, en, zh, col, 'start', 14, to=to)
        L(330, 'Common fibular nerve', '腓总神经', (437, 340), '#7a5a12')
        L(560, 'Lateral head of gastrocnemius', '腓肠肌外侧头', (350, 620))
        L(660, 'Neck of the fibula: the exposed spot', '腓骨颈：容易受伤的位置', (nk[0] - 34, nk[1]), '#c0392b')
        L(900, 'Fibularis longus', '腓骨长肌', (440, 900))
        R = lambda y, en, zh, to, col=INK: label(f, 760, y, en, zh, col, 'start', 14, to=to)
        R(170, 'Sciatic nerve', '坐骨神经', (498, 150), '#7a5a12')
        R(260, 'Biceps femoris', '股二头肌', (510, 280))
        R(440, 'Patella', '髌骨', (640, 460))
        R(590, 'Head of the fibula', '腓骨头', (478, 590))
        R(730, 'Superficial fibular nerve', '腓浅神经', (488, 760), '#7a5a12')
        R(820, 'Deep fibular nerve', '腓深神经', (519, 830), '#7a5a12')
        R(910, 'Tibialis anterior', '胫骨前肌', (585, 900))
        f.bi(210, 1090, 'Back', '后', 13, GREY, 'start', '400'); f.bi(700, 1090, 'Front', '前', 13, GREY, 'end', '400')
        y = card(f, 1130, 200, 520, 'The nerve lies on bone with only skin over it. A fracture of the fibular neck, a tight cast or a blow to the outer side of the knee can injure it.',
                 '神经紧贴骨面，表面只有皮肤。腓骨颈骨折、石膏过紧或膝外侧受撞击都可能伤到它。', col='#c0392b', size=14, title=('Why here', '为什么是这里'))
        y = card(f, 1130, y + 10, 520, 'Deep fibular nerve: ankle dorsiflexion and toe extension are lost, so the foot drops. Superficial fibular nerve: eversion is lost.',
                 '腓深神经：踝背屈和伸趾丧失，出现足下垂。腓浅神经：足外翻丧失。', col='#7a5a12', size=14, title=('Movement lost', '丧失的运动'))
        y = card(f, 1130, y + 10, 520, 'Numb: lateral leg and top of the foot. Normal: medial leg (saphenous nerve) and sole (tibial nerve).',
                 '麻木：小腿外侧和足背。正常：小腿内侧（隐神经）和足底（胫神经）。', col='#324c44', size=14, title=('Sensation', '感觉'))
        f.save('腓总神经绕腓骨颈')
