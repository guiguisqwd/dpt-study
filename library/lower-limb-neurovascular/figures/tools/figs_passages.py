"""Figures 01-07: landmarks and the five passages (femoral triangle, adductor canal, popliteal fossa, leg compartments, tarsal tunnel)."""
from nvfig import *  # noqa: F401,F403

HAM = '#8a6d9c'


def register(fig):

    @fig('01')
    def landmarks():
        f = Fig('01', 1900, 1500, 'Bony landmarks and the five passages of the lower limb (right side)', '下肢的骨性标志与五处通道（右侧）')
        panel(f, 330, 150, 380, 1270, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.085, -0.50, 520, 790, 1230)
        skin(st, op=0.7); lower(st)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.9, outer=True)
        asis, pt = ext(st, 'Inguinal ligament', 'left'), ext(st, 'Inguinal ligament', 'right')
        apex = st.P(triangle_apex(st)); hiatus = aty(st, 'Femoral artery', 0.566)
        zone(f, [asis, pt, apex], ARTERY)
        for n in ('Femoral artery', 'Anterior tibial artery', 'Dorsalis pedis artery'): st.cord(n, ARTERY, 3, op=0.85)
        canal = part(st, 'Femoral artery', lo=0.566, hi=triangle_apex(st)[1])
        f.raw('<path d="M' + ' L'.join('%.1f,%.1f' % p for p in canal) + f'" fill="none" stroke="{PURP}" stroke-width="20" stroke-opacity=".28" stroke-linecap="round"/>')
        mip = aty(st, 'Femoral artery', 0.89)
        f.end()
        spread(f, 315, [('Anterior superior iliac spine', '髂前上棘', asis), ('Greater trochanter', '大转子', ext(st, 'Femur', 'left', 0.83, 0.88)),
                        ('Patella', '髌骨', mid(st, 'Patella')), ('Head of the fibula', '腓骨头', ext(st, 'Fibula', 'top')),
                        ('Neck of the fibula', '腓骨颈', st.P([-0.118, 0.395, 0])), ('Lateral malleolus', '外踝', ext(st, 'Fibula', 'bottom'))], 80, 200, 1390, anchor='end', size=14)
        spread(f, 725, [(('Inguinal ligament', LIG), '腹股沟韧带', mid(st, 'Inguinal ligament')), ('Pubic tubercle', '耻骨结节', pt),
                        (('Mid-inguinal point', ARTERY), '腹股沟中点（髂前上棘与耻骨联合连线中点）', mip),
                        (('1  Femoral triangle', ARTERY), '① 股三角', lerp(apex, pt, 0.45)),
                        (('2  Adductor canal', PURP), '② 收肌管', canal[len(canal) // 2]),
                        ('Adductor tubercle', '收肌结节', ext(st, 'Femur', 'right', 0.47, 0.50)),
                        ('Tibial tuberosity', '胫骨粗隆', st.P([-0.083, 0.395, 0])),
                        (('Anterior tibial artery', ARTERY), '胫前动脉', aty(st, 'Anterior tibial artery', 0.25)),
                        ('Medial malleolus', '内踝', ext(st, 'Tibia', 'bottom'))], 96, 200, 1390, size=14)
        panel(f, 1120, 150, 380, 1270, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.085, -0.50, 1310, 790, 1230)
        skin(sp, op=0.7); lower(sp)
        for n in ('Popliteal artery', 'Posterior tibial artery', 'Fibular artery'): sp.cord(n, ARTERY, 3, op=0.85, splines=[0])
        top, bot = sp.P([-0.077, 0.545, 0]), sp.P([-0.085, 0.385, 0])
        zone(f, [top, sp.P([-0.118, 0.47, 0]), bot, sp.P([-0.05, 0.47, 0])], TEAL)
        mm = ext(sp, 'Tibia', 'bottom')
        tt = [(mm[0] + 6, mm[1] - 26), (mm[0] + 26, mm[1] + 4), (mm[0] + 8, mm[1] + 40), (mm[0] - 14, mm[1] + 8)]
        zone(f, tt, GOLD, op=0.3)
        zone(f, [sp.P([-0.135, 0.36, 0]), sp.P([-0.045, 0.36, 0]), sp.P([-0.058, 0.16, 0]), sp.P([-0.115, 0.16, 0])], GREEN, op=0.1)
        f.end()
        spread(f, 1515, [('Ischial tuberosity', '坐骨结节', ext(sp, 'Hip bone', 'bottom')), ('Linea aspera (back of the femur)', '股骨粗线（股骨后面）', sp.P([-0.095, 0.68, 0])),
                         (('3  Popliteal fossa', TEAL), '③ 腘窝', sp.P([-0.1, 0.48, 0])),
                         ('Head of the fibula', '腓骨头', ext(sp, 'Fibula', 'top')),
                         (('4  Compartments of the leg', GREEN), '④ 小腿骨筋膜鞘', sp.P([-0.118, 0.27, 0])),
                         (('Fibular artery', ARTERY), '腓动脉', aty(sp, 'Fibular artery', 0.2, 0)),
                         ('Lateral malleolus', '外踝', ext(sp, 'Fibula', 'bottom')), ('Calcaneal tuberosity', '跟骨结节', ext(sp, 'Calcaneus', 'bottom'))], 96, 200, 1390, size=14)
        spread(f, 1105, [(('Popliteal artery', ARTERY), '腘动脉', aty(sp, 'Popliteal artery', 0.46)),
                         (('Posterior tibial artery', ARTERY), '胫后动脉', aty(sp, 'Posterior tibial artery', 0.22)),
                         ('Medial malleolus', '内踝', mm), (('5  Tarsal tunnel', shade(GOLD)), '⑤ 踝管', tt[2])], 110, 500, 1390, anchor='end', size=14)
        f.save('骨性标志与五处通道')

    @fig('02')
    def femoral_triangle():
        f = Fig('02', 1900, 1400, 'Femoral triangle: borders, floor and contents (right side, anterior view)', '股三角：边界、底和内容（右侧，前面观）')
        panel(f, 330, 130, 640, 1180)
        st = Stage(f, 'ant', -0.075, -0.80, 650, 720, 3150)
        bones(st, ['Hip bone', 'Femur'], op=0.75)
        ctx(st, ['Iliacus muscle', 'Psoas major'], MUS, 0.5)
        st.muscle('pectineus', op=0.8); st.muscle('adductor-longus', op=0.8); st.muscle('sartorius', op=0.8)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.6, op=0.95, outer=True)
        st.cord('Deep femoral artery', ARTERY, 4.5, op=0.7); st.cord('Great saphenous vein', VEIN, 5, splines=[0])
        st.cord('Femoral vein', VEIN, 10); st.cord('External iliac vein', VEIN, 10, op=0.5)
        st.cord('Femoral artery', ARTERY, 9); st.cord('External iliac artery', ARTERY, 9, op=0.5)
        st.cord('Femoral nerve', NERVE, 6.5, splines=[0]); st.cord('Anterior cutaneous branches of femoral nerve', NERVE, 3, dash='9 5'); st.cord('Saphenous nerve', NERVE, 3.5, splines=[0])
        for n in ('Inferior superficial inguinal nodes', 'Superolateral superficial inguinal nodes', 'Superomedial superficial inguinal nodes', '(Proximal deep inguinal node)', '(Intermediate deep inguinal node)'):
            st.shape(n, LYMPH, tint(LYMPH, 0.3), 1.2, rough=False)
        v = aty(st, 'Femoral vein', 0.868)
        f.raw(f'<ellipse cx="{v[0] + 30:.1f}" cy="{v[1] + 6:.1f}" rx="13" ry="30" fill="#fff" fill-opacity=".6" stroke="{LYMPH}" stroke-width="2.2" stroke-dasharray="5 4"/>')
        canal = (v[0] + 30, v[1] + 6)
        apex = st.P(triangle_apex(st))
        f.end()
        asis, pt = ext(st, 'Inguinal ligament', 'left'), ext(st, 'Inguinal ligament', 'right')
        spread(f, 315, [('Anterior superior iliac spine', '髂前上棘', asis),
                        (('Iliopsoas (floor)', shade(MUS)), '髂腰肌（底）', st.P([-0.098, 0.855, 0])),
                        (('Femoral nerve', shade(NERVE, 0.8)), '股神经', aty(st, 'Femoral nerve', 0.865, 0)),
                        (('Sartorius (lateral border)', COLOR['sartorius']), '缝匠肌（外侧界）', st.P([-0.098, 0.79, 0])),
                        (('Deep artery of the thigh', ARTERY), '股深动脉', aty(st, 'Deep femoral artery', 0.79)),
                        (('Apex, leading into the adductor canal', INK), '尖，向下通入收肌管', apex)], 96, 200, 1280, anchor='end', size=14)
        spread(f, 985, [(('Inguinal ligament (base)', LIG), '腹股沟韧带（底边，上界）', lerp(asis, pt, 0.3)), ('Pubic tubercle', '耻骨结节', pt),
                        (('Femoral artery', ARTERY), '股动脉', aty(st, 'Femoral artery', 0.875)),
                        (('Femoral vein', VEIN), '股静脉', aty(st, 'Femoral vein', 0.85)),
                        (('Femoral canal with deep inguinal nodes', LYMPH), '股管与腹股沟深淋巴结', canal),
                        (('Pectineus (floor)', COLOR['pectineus']), '耻骨肌（底）', st.P([-0.04, 0.83, 0])),
                        (('Great saphenous vein', VEIN), '大隐静脉', aty(st, 'Great saphenous vein', 0.80, 0)),
                        (('Adductor longus (medial border and floor)', COLOR['adductor-longus']), '长收肌（内侧界和底）', st.P([-0.04, 0.76, 0]))], 92, 200, 1280, size=14)
        y = bullet_card(f, 1400, 130, 460, 'Borders', '边界', INK, [
            ('Base (superior): inguinal ligament.', '底边（上界）：腹股沟韧带。'), ('Lateral: medial border of sartorius.', '外侧界：缝匠肌内侧缘。'),
            ('Medial: medial border of adductor longus.', '内侧界：长收肌内侧缘。')])
        y = bullet_card(f, 1400, y, 460, 'Floor and roof', '底和顶', shade(MUS), [
            ('Floor, lateral to medial: iliopsoas, pectineus, adductor longus.', '底，由外向内：髂腰肌、耻骨肌、长收肌。'),
            ('Roof: fascia lata, superficial fascia and skin.', '顶：阔筋膜、浅筋膜和皮肤。')])
        bullet_card(f, 1400, y, 460, 'Contents, lateral to medial', '内容，由外向内', ARTERY, [
            ('Femoral nerve, outside the femoral sheath.', '股神经，在股鞘之外。'), ('Femoral artery, at the mid-inguinal point.', '股动脉，位于腹股沟中点。'),
            ('Femoral vein, which receives the great saphenous vein.', '股静脉，接受大隐静脉。'),
            ('Femoral canal: space, lymph vessels and a deep inguinal node.', '股管：空隙、淋巴管和一个腹股沟深淋巴结。')])
        f.save('股三角的边界与内容')

    @fig('03')
    def boundary_muscles():
        f = Fig('03', 1900, 1420, 'Origins and insertions of the four muscles that wall the passages of the thigh', '围成大腿通道的四块肌：起点与止点')
        panel(f, 60, 150, 470, 1180, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.075, -0.665, 300, 740, 1760)
        lower(st, leg=True, foot=False)
        st.muscle('pectineus', op=0.8); st.muscle('adductor-longus', op=0.8); st.muscle('sartorius', op=0.8)
        so, si = edge(st, 'Sartorius muscle', 'top', 0.03, 2), edge(st, 'Sartorius muscle', 'bottom', 0.05, 3)
        po, pi = edge(st, 'Pectineus muscle', 'top', 0.12, 4, lo=0.45), edge(st, 'Pectineus muscle', 'bottom', 0.15, 3)
        ao, ai = edge(st, 'Adductor longus', 'top', 0.06, 3), edge(st, 'Adductor longus', 'bottom', 0.35, 4, lo=0.0, hi=0.6)
        mark(f, so, 'O', 'o'); mark(f, si, 'I', 'i'); mark(f, po, 'O', 'o'); mark(f, pi, 'I', 'i'); mark(f, ao, 'O', 'o'); mark(f, ai, 'I', 'i')
        for a, b in ((so, si), (po, pi), (ao, ai)): dash_line(f, centroid(a), centroid(b))
        for m, p in (('sartorius', st.P([-0.1, 0.80, 0])), ('pectineus', st.P([-0.058, 0.815, 0])), ('adductor-longus', st.P([-0.05, 0.72, 0]))): tag(f, *p, LETTER[m], COLOR[m], 14)
        f.end()
        panel(f, 560, 150, 470, 1180, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.075, -0.665, 800, 740, 1760)
        lower(sp, leg=True, foot=False)
        sp.muscle('adductor-magnus', op=0.8)
        sp.cord('Femoral artery', ARTERY, 4, op=0.35, dash='8 5'); sp.cord('Popliteal artery', ARTERY, 5)
        mo = edge(sp, 'Adductor magnus', 'top', 0.1, 4)
        mi1 = [sp.P([-0.098, y, 0]) for y in (0.78, 0.72, 0.66, 0.60)]
        mi2 = [ext(sp, 'Adductor magnus', 'bottom')]
        mark(f, mo, 'O', 'o'); mark(f, mi1, 'I', 'i'); mark(f, mi2, 'I', 'i', at=(mi2[0][0] - 26, mi2[0][1] + 6))
        hi = aty(sp, 'Popliteal artery', 0.555)
        f.raw(f'<ellipse cx="{hi[0]:.1f}" cy="{hi[1]:.1f}" rx="17" ry="26" fill="#fff" fill-opacity=".75" stroke="{INK}" stroke-width="2.2" stroke-dasharray="5 4"/>')
        tag(f, *sp.P([-0.05, 0.70, 0]), LETTER['adductor-magnus'], COLOR['adductor-magnus'], 14)
        f.end()
        spread(f, 1045, [('Adductor hiatus', '收肌腱裂孔', (hi[0] + 14, hi[1])), (('Popliteal artery', ARTERY), '腘动脉', aty(sp, 'Popliteal artery', 0.47)),
                         (('Femoral artery, in front of the muscle', ARTERY), '股动脉，在大收肌前方', aty(sp, 'Femoral artery', 0.66))], 90, 800, 1300, size=14)
        key_oi(f, 1270, 760)
        legend_oi(f, 1270, 190, [
            ('sartorius', 'anterior superior iliac spine', '髂前上棘', 'upper medial surface of the tibia (pes anserinus)', '胫骨上端内侧面（鹅足）'),
            ('pectineus', 'pectineal line of the pubis', '耻骨梳', 'pectineal line of the femur, below the lesser trochanter', '股骨耻骨肌线，小转子下方'),
            ('adductor-longus', 'body of the pubis, below the pubic crest', '耻骨体，耻骨嵴下方', 'middle third of the linea aspera', '股骨粗线中 1/3'),
            ('adductor-magnus', 'ischiopubic ramus and ischial tuberosity', '坐骨耻骨支和坐骨结节', 'linea aspera and adductor tubercle of the femur', '股骨粗线和收肌结节')])
        note(f, 1270, 840, ['Muscle outlines come from the 3D model; attachment areas are marked on the bones.',
                           'The adductor hiatus is the gap between the two insertions of adductor magnus.'],
             ['肌肉轮廓来自 3D 模型；起止点区标在所附着的骨面上。', '收肌腱裂孔是大收肌两个止点之间的缺口。'], size=13)
        f.save('四块边界肌起点与止点')

    @fig('04')
    def adductor_canal():
        f = Fig('04', 1900, 1400, 'Adductor canal: course in the thigh and a section through the middle of the thigh', '收肌管：在大腿内的走行与大腿中部横断面')
        panel(f, 250, 150, 420, 1160, 'Anterior view, sartorius shown transparent', '前面观，缝匠肌画成半透明')
        st = Stage(f, 'ant', -0.07, -0.66, 460, 730, 3300)
        bones(st, ['Femur'], op=0.8)
        st.muscle('adductor-magnus', op=0.75); st.muscle('adductor-longus', op=0.75)
        ctx(st, ['Vastus medialis muscle'], MUS, 0.55)
        st.cord('Femoral vein', VEIN, 9, op=0.9); st.cord('Popliteal vein', VEIN, 9, op=0.45)
        st.cord('Femoral artery', ARTERY, 8); st.cord('Popliteal artery', ARTERY, 8, op=0.45)
        st.cord('Saphenous nerve', NERVE, 4, splines=[0])
        st.muscle('sartorius', op=0.35)
        ap = triangle_apex(st); hi = aty(st, 'Femoral artery', 0.566)
        f.raw(f'<ellipse cx="{hi[0]:.1f}" cy="{hi[1]:.1f}" rx="22" ry="30" fill="#fff" fill-opacity=".7" stroke="{INK}" stroke-width="2.2" stroke-dasharray="5 4"/>')
        cutline = st.P([-0.12, 0.64, 0]), st.P([-0.02, 0.64, 0])
        f.raw(f'<path d="M{cutline[0][0]:.1f},{cutline[0][1]:.1f} L{cutline[1][0]:.1f},{cutline[1][1]:.1f}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="3 5"/>')
        f.end()
        spread(f, 235, [(('Vastus medialis', shade(MUS)), '股内侧肌', st.P([-0.1, 0.62, 0])), (('Sartorius (roof)', COLOR['sartorius']), '缝匠肌（顶）', st.P([-0.085, 0.70, 0])),
                        ('Level of the section', '横断面的高度', cutline[0]), ('Adductor hiatus', '收肌腱裂孔', (hi[0] - 20, hi[1]))], 100, 300, 1290, anchor='end', size=14)
        spread(f, 685, [('Apex of the femoral triangle', '股三角的尖', st.P(ap)), (('Femoral artery', ARTERY), '股动脉', aty(st, 'Femoral artery', 0.70)),
                        (('Femoral vein', VEIN), '股静脉', aty(st, 'Femoral vein', 0.675)), (('Saphenous nerve', shade(NERVE, 0.8)), '隐神经', aty(st, 'Saphenous nerve', 0.62, 0)),
                        (('Adductor longus', COLOR['adductor-longus']), '长收肌', st.P([-0.045, 0.66, 0])), (('Adductor magnus', COLOR['adductor-magnus']), '大收肌', st.P([-0.045, 0.56, 0]))], 92, 300, 1290, size=14)
        panel(f, 1040, 150, 600, 760, 'Transverse section of the mid-thigh, seen from below', '大腿中部横断面，从下方看')
        sc = Stage(f, 'sec', -0.085, 0.005, 1340, 540, 3500, h='0.64')
        open_lines(sc, 'Fascia lata', SKIN, 2.5)
        grey = ['Rectus femoris muscle', 'Vastus intermedius muscle', 'Vastus lateralis muscle', 'Long head of biceps femoris', 'Short head of biceps femoris',
                'Semimembranosus muscle', 'Semitendinosus muscle', 'Gracilis muscle']
        for n in grey: sc.shape(n, '#8d8778', '#ece7da', 1.1, rough=False)
        sc.shape('Vastus medialis muscle', MUS, tint(MUS), 1.3, rough=False)
        sc.shape('Femur', BONE_E, BONE, 1.6)
        for m in ('adductor-magnus', 'adductor-longus', 'sartorius'): sc.shape(MESH[m][0], COLOR[m], tint(COLOR[m]), 1.5, op=0.9, rough=False)
        art, vein, sn = sc.P([-0.0815, 0.64, 0.0335]), sc.P([-0.0835, 0.64, 0.0275]), sc.P([-0.0775, 0.64, 0.0365])
        zone(f, [(art[0] - 34, art[1] - 26), (art[0] + 30, art[1] - 30), (art[0] + 16, art[1] + 40), (art[0] - 30, art[1] + 30)], PURP, op=0.22)
        vessel_dot(f, vein, VEIN, 10); vessel_dot(f, art, ARTERY, 10); vessel_dot(f, sn, NERVE, 6)
        dfa, sci, gsv = cut(sc, 'Deep femoral artery'), cut(sc, 'Sciatic nerve'), cut(sc, 'Great saphenous vein', 0)
        vessel_dot(f, dfa, ARTERY, 7); vessel_dot(f, sci, NERVE, 10); vessel_dot(f, gsv, VEIN, 7)
        f.end()
        for (x, y, en, zh) in ((1340, 172, 'Anterior', '前'), (1340, 880, 'Posterior', '后'), (1068, 530, 'Lateral', '外'), (1612, 530, 'Medial', '内')): f.bi(x, y, en, zh, 13, '#7c766a', 'middle', '600')
        spread(f, 1025, [(('Vastus medialis (anterolateral wall)', shade(MUS)), '股内侧肌（前外侧壁）', sc.P([-0.097, 0.64, 0.035])), ('Femur', '股骨', mid(sc, 'Femur')),
                         (('Deep artery of the thigh', ARTERY), '股深动脉', dfa), (('Sciatic nerve', shade(NERVE, 0.8)), '坐骨神经', sci)], 100, 330, 880, anchor='end', size=14)
        spread(f, 1655, [(('Sartorius (roof)', COLOR['sartorius']), '缝匠肌（顶）', mid(sc, 'Sartorius muscle')), (('Saphenous nerve', shade(NERVE, 0.8)), '隐神经', sn),
                         (('Femoral artery', ARTERY), '股动脉', art), (('Femoral vein', VEIN), '股静脉', vein), (('Great saphenous vein', VEIN), '大隐静脉', gsv),
                         (('Adductor longus (posterior wall)', COLOR['adductor-longus']), '长收肌（后壁）', sc.P([-0.073, 0.64, 0.012])),
                         (('Adductor magnus (posterior wall)', COLOR['adductor-magnus']), '大收肌（后壁）', sc.P([-0.05, 0.64, -0.008]))], 86, 200, 880, size=13)
        bullet_card(f, 1040, 960, 820, 'What runs in the canal', '收肌管里走什么', PURP, [
            ('Femoral artery and femoral vein: both leave through the adductor hiatus and become the popliteal vessels.', '股动脉和股静脉：都从收肌腱裂孔穿出，改名为腘动脉和腘静脉。'),
            ('Saphenous nerve: crosses in front of the artery from lateral to medial and leaves before the hiatus, between sartorius and gracilis.', '隐神经：从外向内跨过动脉前方，在裂孔以上、缝匠肌和股薄肌之间穿出。'),
            ('Nerve to vastus medialis and the descending genicular artery (not drawn).', '股内侧肌支和膝降动脉（图中未画）。')])
        f.save('收肌管走行与大腿横断面')

    @fig('05')
    def popliteal_fossa():
        f = Fig('05', 1900, 1400, 'Popliteal fossa: borders and contents (right knee, posterior view)', '腘窝：边界与内容（右膝，后面观）')
        panel(f, 340, 130, 640, 1180)
        st = Stage(f, 'post', 0.082, -0.47, 660, 720, 3900)
        bones(st, ['Femur', 'Tibia', 'Fibula'], op=0.8)
        ctx(st, ['Popliteus muscle'], MUS, 0.4)
        ctx(st, ['Long head of biceps femoris', 'Short head of biceps femoris'], HAM, 0.5); ctx(st, ['Semimembranosus muscle', 'Semitendinosus muscle'], TEAL, 0.5)
        ctx(st, ['Lateral head of gastrocnemius', 'Medial head of gastrocnemius', 'Plantaris muscle'], MUS, 0.5)
        for n in ('Superior lateral genicular artery', 'Superior medial genicular artery', 'Inferior lateral genicular artery', 'Inferior medial genicular artery'): st.cord(n, ARTERY, 2.6, op=0.75, splines=[0])
        st.cord('Popliteal artery', ARTERY, 9); st.cord('Femoral artery', ARTERY, 9, op=0.4)
        st.cord('Popliteal vein', VEIN, 10, op=0.92)
        st.cord('Small saphenous vein', VEIN, 4.5, op=0.9)
        st.cord('Sciatic nerve', NERVE, 8, splines=[0]); st.cord('Tibial nerve', NERVE, 6.5); st.cord('Common fibular nerve', NERVE, 5)
        st.cord('Medial sural cutaneous nerve', NERVE, 2.8, dash='9 5'); st.cord('Sural communicating branch of common fibular nerve', NERVE, 2.8, dash='9 5')
        f.end()
        spread(f, 325, [(('Semimembranosus and semitendinosus', TEAL), '半膜肌和半腱肌（上内侧界）', st.P([-0.045, 0.56, 0])),
                        (('Popliteal vein', VEIN), '腘静脉', aty(st, 'Popliteal vein', 0.50)), (('Popliteal artery (deepest)', ARTERY), '腘动脉（最深）', aty(st, 'Popliteal artery', 0.455)),
                        (('Medial head of gastrocnemius', shade(MUS)), '腓肠肌内侧头（下内侧界）', st.P([-0.05, 0.41, 0])),
                        (('Small saphenous vein', VEIN), '小隐静脉', aty(st, 'Small saphenous vein', 0.38)),
                        (('Medial sural cutaneous nerve', shade(NERVE, 0.8)), '腓肠内侧皮神经', aty(st, 'Medial sural cutaneous nerve', 0.43))], 104, 220, 1290, anchor='end', size=14)
        spread(f, 995, [(('Sciatic nerve', shade(NERVE, 0.8)), '坐骨神经', aty(st, 'Sciatic nerve', 0.58, 0)), (('Biceps femoris', HAM), '股二头肌（上外侧界）', st.P([-0.118, 0.54, 0])),
                        (('Tibial nerve (most superficial)', shade(NERVE, 0.8)), '胫神经（最浅）', aty(st, 'Tibial nerve', 0.49)),
                        (('Common fibular nerve', shade(NERVE, 0.8)), '腓总神经', aty(st, 'Common fibular nerve', 0.46)),
                        (('Lateral head of gastrocnemius and plantaris', shade(MUS)), '腓肠肌外侧头和跖肌（下外侧界）', st.P([-0.118, 0.42, 0])),
                        ('Head of the fibula', '腓骨头', ext(st, 'Fibula', 'top')),
                        (('Sural communicating branch', shade(NERVE, 0.8)), '腓肠交通支', aty(st, 'Sural communicating branch of common fibular nerve', 0.375))], 100, 220, 1290, size=14)
        y = bullet_card(f, 1420, 130, 440, 'Borders of the diamond', '菱形的四条边', INK, [
            ('Upper medial: semimembranosus and semitendinosus.', '上内侧：半膜肌和半腱肌。'), ('Upper lateral: biceps femoris.', '上外侧：股二头肌。'),
            ('Lower medial: medial head of gastrocnemius.', '下内侧：腓肠肌内侧头。'), ('Lower lateral: lateral head of gastrocnemius and plantaris.', '下外侧：腓肠肌外侧头和跖肌。'),
            ('Floor: popliteal surface of the femur, knee capsule, popliteus.', '底：股骨腘面、膝关节囊、腘肌。'), ('Roof: popliteal fascia and skin.', '顶：腘筋膜和皮肤。')])
        bullet_card(f, 1420, y, 440, 'Contents, superficial to deep', '内容，由浅到深', ARTERY, [
            ('Tibial nerve and, laterally, the common fibular nerve.', '胫神经；外侧是腓总神经。'), ('Popliteal vein.', '腘静脉。'),
            ('Popliteal artery, against the capsule of the knee.', '腘动脉，紧贴膝关节囊。'), ('Also: small saphenous vein, popliteal lymph nodes, fat.', '还有：小隐静脉、腘淋巴结、脂肪。')])
        f.save('腘窝的边界与内容')

    @fig('06')
    def leg_compartments():
        f = Fig('06', 1900, 1300, 'Compartments of the leg and their neurovascular bundles (section of the right mid-leg, seen from below)', '小腿骨筋膜鞘及其神经血管束（右小腿中部横断面，从下方看）')
        panel(f, 330, 150, 700, 1050)
        sc = Stage(f, 'sec', -0.088, 0.045, 680, 690, 6300, h='0.26')
        open_lines(sc, 'Crural fascia', SKIN, 3)
        C = {'ant': '#c2573a', 'lat': '#3f8f5f', 'deep': '#7a5aa6', 'sup': '#4f7fb5'}
        groups = {'ant': ['Tibialis anterior muscle', 'Extensor hallucis longus', 'Extensor digitorum longus'], 'lat': ['Fibularis longus muscle', 'Fibularis brevis muscle'],
                  'deep': ['Tibialis posterior muscle', 'Flexor digitorum longus', 'Flexor hallucis longus'], 'sup': ['Soleus muscle', 'Lateral head of gastrocnemius', 'Medial head of gastrocnemius', 'Plantaris muscle']}
        for g, names in groups.items():
            for n in names: sc.shape(n, C[g], tint(C[g]), 1.3, op=0.9, rough=False)
        sc.shape('Tibia', BONE_E, BONE, 1.8); sc.shape('Fibula', BONE_E, BONE, 1.8)
        for n in ('Anterior intermuscular septum of leg', 'Posterior intermuscular septum of leg', 'Transverse intermuscular septum of leg', 'Interosseous membrane of leg'):
            open_lines(sc, n, INK, 3)
            for ring in sc.rings(n) or []:
                if ring[0] == ring[-1]: sc.shape(n, INK, INK, 1.5, rough=False)
        dfn = cut(sc, 'Deep fibular nerve'); ata = (dfn[0] + 20, dfn[1] - 6)
        sfn, pta, tn, fa = cut(sc, 'Superficial fibular nerve'), cut(sc, 'Posterior tibial artery'), cut(sc, 'Tibial nerve'), cut(sc, 'Fibular artery', 0)
        gsv, sn, ssv, sur = cut(sc, 'Great saphenous vein', 0), cut(sc, 'Saphenous nerve', 1), cut(sc, 'Small saphenous vein'), cut(sc, 'Sural nerve', 0) or cut(sc, 'Medial sural cutaneous nerve')
        for p, c, r in ((ata, ARTERY, 9), (dfn, NERVE, 6), (sfn, NERVE, 6), (pta, ARTERY, 9), (tn, NERVE, 8), (fa, ARTERY, 8), (gsv, VEIN, 8), (sn, NERVE, 5), (ssv, VEIN, 8)):
            if p: vessel_dot(f, p, c, r)
        if sur: vessel_dot(f, sur, NERVE, 5)
        f.end()
        for (x, y, en, zh) in ((680, 172, 'Anterior', '前'), (680, 1170, 'Posterior', '后'), (362, 690, 'Lateral', '外'), (1000, 690, 'Medial', '内')): f.bi(x, y, en, zh, 13, '#7c766a', 'middle', '600')
        spread(f, 315, [(('Anterior compartment', C['ant']), '前骨筋膜鞘', mid(sc, 'Tibialis anterior muscle')),
                        (('Deep fibular nerve and anterior tibial artery', INK), '腓深神经和胫前动脉', dfn),
                        (('Superficial fibular nerve', shade(NERVE, 0.8)), '腓浅神经', sfn), (('Lateral compartment', C['lat']), '外侧骨筋膜鞘', mid(sc, 'Fibularis longus muscle')),
                        ('Fibula', '腓骨', mid(sc, 'Fibula')), (('Fibular artery', ARTERY), '腓动脉', fa),
                        (('Superficial posterior compartment', C['sup']), '后骨筋膜鞘浅部', mid(sc, 'Lateral head of gastrocnemius'))], 104, 230, 1180, anchor='end', size=14)
        right = [('Tibia', '胫骨', mid(sc, 'Tibia')), (('Great saphenous vein and saphenous nerve', VEIN), '大隐静脉和隐神经', gsv),
                 (('Deep posterior compartment', C['deep']), '后骨筋膜鞘深部', mid(sc, 'Flexor digitorum longus')),
                 (('Tibial nerve and posterior tibial artery', INK), '胫神经和胫后动脉', pta),
                 ('Transverse intermuscular septum', '小腿横肌间隔', (pta[0] + 60, pta[1] - 24)),
                 (('Small saphenous vein and sural nerve', VEIN), '小隐静脉和腓肠神经', ssv)]
        spread(f, 1045, right, 104, 230, 1180, size=14)
        y = 150
        for col, en, zh, rows in ((C['ant'], 'Anterior', '前鞘', [('Tibialis anterior, extensor hallucis longus, extensor digitorum longus, fibularis tertius.', '胫骨前肌、踇长伸肌、趾长伸肌、第三腓骨肌。'), ('Deep fibular nerve; anterior tibial artery and veins.', '腓深神经；胫前动脉和静脉。')]),
                                  (C['lat'], 'Lateral', '外侧鞘', [('Fibularis longus and brevis.', '腓骨长肌和腓骨短肌。'), ('Superficial fibular nerve; blood from perforating branches of the fibular artery.', '腓浅神经；血液来自腓动脉的穿支。')]),
                                  (C['sup'], 'Superficial posterior', '后鞘浅部', [('Gastrocnemius, soleus, plantaris.', '腓肠肌、比目鱼肌、跖肌。'), ('Branches of the tibial nerve; sural arteries.', '胫神经的分支；腓肠动脉。')]),
                                  (C['deep'], 'Deep posterior', '后鞘深部', [('Tibialis posterior, flexor digitorum longus, flexor hallucis longus, popliteus.', '胫骨后肌、趾长屈肌、踇长屈肌、腘肌。'), ('Tibial nerve; posterior tibial and fibular arteries and veins.', '胫神经；胫后动、静脉和腓动、静脉。')])):
            y = bullet_card(f, 1440, y, 420, en, zh, col, rows)
        f.save('小腿骨筋膜鞘与神经血管束')

    @fig('07')
    def tarsal_tunnel():
        f = Fig('07', 1900, 1300, 'Tarsal tunnel: what passes behind the medial malleolus (right ankle, medial view)', '踝管：内踝后方通过的结构（右踝，内侧面观）')
        panel(f, 330, 140, 760, 1070)
        st = Stage(f, 'med', 0.02, -0.075, 690, 640, 5600)
        bones(st, ['Fibula'], op=0.35)
        for n in list(OUTLINES['med']):
            if FOOT_RE.search(n): st.shape(n, BONE_E, BONE, 1.2, rough=False, outer=True)
        bones(st, ['Tibia'])
        st.shape('Calcaneal tendon', '#8d8778', '#ece7da', 1.3, op=0.9, outer=True)
        T = {'Tibialis posterior muscle': '#c2573a', 'Flexor digitorum longus': '#3f8f5f', 'Flexor hallucis longus': '#4f7fb5'}
        for n, c in reversed(list(T.items())): st.shape(n, c, tint(c), 1.4, op=0.85, outer=True)
        st.cord('Posterior tibial veins', VEIN, 5, op=0.8); st.cord('Posterior tibial artery', ARTERY, 6)
        st.cord('Medial plantar artery', ARTERY, 4); st.cord('Lateral plantar artery', ARTERY, 4)
        st.cord('Tibial nerve', NERVE, 6); st.cord('Medial plantar nerve', NERVE, 4, splines=[0]); st.cord('Lateral plantar nerve', NERVE, 4)
        st.cord('Great saphenous vein', VEIN, 4, splines=[0], op=0.8); st.cord('Saphenous nerve', NERVE, 2.5, splines=[1], dash='9 5')
        st.shape('Flexor retinaculum of ankle', LIG, tint(LIG), 1.8, op=0.45, outer=True)
        f.end()
        spread(f, 315, [(('Great saphenous vein', VEIN), '大隐静脉，在内踝前方', aty(st, 'Great saphenous vein', 0.10, 0)),
                        ('Medial malleolus', '内踝', ext(st, 'Tibia', 'bottom')),
                        (('1  Tibialis posterior tendon', T['Tibialis posterior muscle']), '① 胫骨后肌腱', mid_at(st, 'Tibialis posterior muscle', 0.085)),
                        (('2  Flexor digitorum longus tendon', T['Flexor digitorum longus']), '② 趾长屈肌腱', mid_at(st, 'Flexor digitorum longus', 0.10)),
                        (('Medial plantar artery and nerve', INK), '足底内侧动脉和神经', aty(st, 'Medial plantar nerve', 0.035, 0)),
                        ('Navicular', '足舟骨', mid(st, 'Navicular bone'))], 104, 230, 1190, anchor='end', size=14)
        spread(f, 1105, [(('3  Posterior tibial artery and veins', ARTERY), '③ 胫后动脉和静脉', aty(st, 'Posterior tibial artery', 0.09)),
                         (('4  Tibial nerve', shade(NERVE, 0.8)), '④ 胫神经', aty(st, 'Tibial nerve', 0.10)),
                         (('5  Flexor hallucis longus tendon', T['Flexor hallucis longus']), '⑤ 踇长屈肌腱', mid_at(st, 'Flexor hallucis longus', 0.09)),
                         ('Calcaneal tendon', '跟腱', mid(st, 'Calcaneal tendon')),
                         (('Flexor retinaculum (roof)', LIG), '屈肌支持带（顶）', mid(st, 'Flexor retinaculum of ankle')),
                         (('Lateral plantar artery and nerve', INK), '足底外侧动脉和神经', aty(st, 'Lateral plantar nerve', 0.03)),
                         ('Calcaneus', '跟骨', st.P([0, 0.03, -0.075]))], 100, 230, 1190, size=14)
        y = steps_card(f, 1480, 140, 380, 'From front to back', '从前到后', INK, [
            ('Tibialis posterior tendon.', '胫骨后肌腱。'), ('Flexor digitorum longus tendon.', '趾长屈肌腱。'), ('Posterior tibial artery and veins.', '胫后动脉和静脉。'),
            ('Tibial nerve.', '胫神经。'), ('Flexor hallucis longus tendon.', '踇长屈肌腱。')])
        bullet_card(f, 1480, y, 380, 'Walls', '壁', LIG, [
            ('Roof: flexor retinaculum, from the medial malleolus to the calcaneus.', '顶：屈肌支持带，从内踝连到跟骨。'),
            ('Floor: medial surfaces of the tibia, talus and calcaneus.', '底：胫骨、距骨和跟骨的内侧面。')])
        f.save('踝管内容')
