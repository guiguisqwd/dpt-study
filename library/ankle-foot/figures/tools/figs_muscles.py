"""Figures 03-06: muscles of the leg and sole with origins and insertions (AN-13)."""
from legfig import *  # noqa: F401,F403


def omark(f, st, mid, where_o, where_i, fo=0.25, fi=0.05, mesh=None, lo=0.0, hi=1.0):
    """Origin / insertion areas taken from the ends of the muscle's projected outline."""
    name = mesh or MESH[mid][0]
    o = edge(st, name, where_o, fo, 5, lo=lo, hi=hi)
    i = edge(st, MESH[mid][-1] if mesh is None else mesh, where_i, fi, 3)
    return oi(f, o, i, LETTER[mid], LETTER[mid], line=False)


def register(fig):

    @fig('03')
    def anterior_lateral():
        f = Fig('03', 2000, 1400, 'Anterior and lateral compartments of the leg (right side)', '小腿前鞘与外侧鞘（右侧）')
        panel(f, 40, 130, 'Anterior view', '前面观', 'A')
        st = Stage(f, 'ant', -0.095, -0.22, 330, 690, 2300)
        bones(st)
        for m in ('fibularis-tertius', 'extensor-digitorum-longus', 'extensor-hallucis-longus', 'tibialis-anterior'): st.muscle(m, op=0.82)
        for m in ('tibialis-anterior', 'extensor-hallucis-longus', 'extensor-digitorum-longus', 'fibularis-tertius'): omark(f, st, m, 'top', 'bottom')
        panel(f, 700, 130, 'Lateral view', '外侧面观', 'B')
        sl = Stage(f, 'lat', -0.02, -0.22, 1000, 690, 2300)
        bones(sl)
        for m in ('extensor-digitorum-brevis', 'fibularis-brevis', 'fibularis-longus'): sl.muscle(m, op=0.82)
        for m in ('fibularis-longus', 'fibularis-brevis'): omark(f, sl, m, 'top', 'bottom')
        omark(f, sl, 'extensor-digitorum-brevis', 'back', 'front', 0.12, 0.05)
        key_oi(f, 60, 1290)
        rows = [('tibialis-anterior', 'lateral condyle and upper lateral surface of the tibia, interosseous membrane', '胫骨外侧髁、胫骨外侧面上部和骨间膜', 'medial cuneiform and base of the first metatarsal', '内侧楔骨和第 1 跖骨底'),
                ('extensor-hallucis-longus', 'middle of the anterior surface of the fibula, interosseous membrane', '腓骨前面中部和骨间膜', 'base of the distal phalanx of the great toe', '踇趾远节趾骨底'),
                ('extensor-digitorum-longus', 'lateral condyle of the tibia, upper anterior fibula, interosseous membrane', '胫骨外侧髁、腓骨前面上部和骨间膜', 'middle and distal phalanges of the lateral four toes', '外侧四趾的中节和远节趾骨'),
                ('fibularis-tertius', 'lower anterior surface of the fibula', '腓骨前面下部', 'dorsal base of the fifth metatarsal', '第 5 跖骨底背面')]
        y = 200
        for r in rows[:4]: y = legend_oi(f, 1330, y, [r])
        rows2 = [('fibularis-longus', 'head and upper lateral surface of the fibula', '腓骨头和腓骨外侧面上部', 'medial cuneiform and base of the first metatarsal (plantar side)', '内侧楔骨和第 1 跖骨底（足底面）'),
                 ('fibularis-brevis', 'lower lateral surface of the fibula', '腓骨外侧面下部', 'tuberosity of the fifth metatarsal', '第 5 跖骨粗隆'),
                 ('extensor-digitorum-brevis', 'upper surface of the calcaneus', '跟骨上面', 'extensor tendons of toes 2–4 and the great toe', '第 2–4 趾的伸肌腱和踇趾')]
        for r in rows2: y = legend_oi(f, 1330, y, [r])
        f.save('前鞘与外侧鞘肌起止点')

    TENDON = '#8d8f86'

    @fig('04')
    def superficial_posterior():
        f = Fig('04', 2000, 1400, 'Superficial posterior compartment (right leg, posterior view)', '后鞘浅群（右小腿后面观）')
        def base(fx, clip_x):
            clip_begin(f, clip_x, 170, 600, 1090)
            st = Stage(f, 'post', 0.095, -0.26, fx, 690, 2050)
            for n in ('Femur', 'Tibia', 'Fibula'): st.bone(n, outer=True)
            for n in FOOT_BONES[::-1]: st.bone(n, 1.2, outer=True)
            return st
        panel(f, 40, 130, 'Gastrocnemius and plantaris', '腓肠肌与跖肌', 'A')
        st = base(330, 40)
        st.muscle('soleus', op=0.35); st.muscle('plantaris', op=0.9)
        st.shape('Calcaneal tendon', TENDON, '#e9e6dc', 1.5, op=0.95, outer=True)
        st.muscle('gastrocnemius', op=0.85)
        f.end()
        o = edge(st, 'Medial head of gastrocnemius', 'top', 0.08, 3) + edge(st, 'Lateral head of gastrocnemius', 'top', 0.08, 3)
        ins = edge(st, 'Calcaneal tendon', 'bottom', 0.05, 3)
        oi(f, o, ins, 'GA', 'GA', line=False)
        oi(f, edge(st, 'Plantaris muscle', 'top', 0.04, 2), [(ins[0][0] + 26, ins[0][1] - 6)], 'PL', 'PL', line=False)
        label(f, 60, 330, 'Medial head', '内侧头', COLOR['gastrocnemius'], 'start', 14, to=within(st, 'Medial head of gastrocnemius', 0.4, 0.3))
        label(f, 500, 330, 'Lateral head', '外侧头', COLOR['gastrocnemius'], 'start', 14, to=within(st, 'Lateral head of gastrocnemius', 0.55, 0.6))
        label(f, 60, 760, 'Soleus (deep, shown faint)', '比目鱼肌（深面，淡色）', COLOR['soleus'], 'start', 14, to=within(st, 'Soleus muscle', 0.75, 0.2))
        label(f, 60, 900, 'Calcaneal (Achilles) tendon', '跟腱', INK, 'start', 14, to=within(st, 'Calcaneal tendon', 0.6))
        label(f, 60, 1040, 'Calcaneal tuberosity', '跟骨结节', INK, 'start', 14, to=at(st, 'Calcaneus', 0.5, 0.55))
        panel(f, 680, 130, 'Soleus (gastrocnemius removed)', '比目鱼肌（已去掉腓肠肌）', 'B')
        s2 = base(970, 680)
        s2.shape('Calcaneal tendon', TENDON, '#e9e6dc', 1.5, op=0.95, outer=True)
        s2.muscle('soleus', op=0.88); s2.muscle('gastrocnemius', op=0.6, fill=False, dash='7 5')
        f.end()
        oi(f, edge(s2, 'Soleus muscle', 'top', 0.1, 5), edge(s2, 'Calcaneal tendon', 'bottom', 0.05, 3), 'SO', 'SO', line=False)
        label(f, 700, 250, 'Outline of gastrocnemius', '腓肠肌轮廓', COLOR['gastrocnemius'], 'start', 14, to=within(s2, 'Lateral head of gastrocnemius', 0.3, 0.05))
        key_oi(f, 60, 1290)
        y = 200
        for r in [('gastrocnemius', 'medial head: above the medial femoral condyle; lateral head: lateral femoral condyle', '内侧头：股骨内侧髁上方；外侧头：股骨外侧髁', 'calcaneal tuberosity, through the calcaneal tendon', '经跟腱止于跟骨结节'),
                  ('soleus', 'soleal line and medial border of the tibia, head and upper fibula, tendinous arch', '胫骨比目鱼肌线和内侧缘、腓骨头和腓骨上部、腱弓', 'calcaneal tuberosity, through the calcaneal tendon', '经跟腱止于跟骨结节'),
                  ('plantaris', 'lateral supracondylar line of the femur', '股骨外侧髁上线', 'calcaneus, medial to the calcaneal tendon', '跟骨，跟腱内侧')]:
            y = legend_oi(f, 1330, y, [r])
        card(f, 1330, y + 20, 620, 'Gastrocnemius crosses the knee and the ankle; soleus crosses only the ankle. With the knee bent, plantarflexion depends mainly on soleus.',
             '腓肠肌跨膝关节和踝关节；比目鱼肌只跨踝关节。屈膝时跖屈主要靠比目鱼肌。', size=14)
        f.save('后鞘浅群起止点')

    @fig('05')
    def deep_posterior():
        f = Fig('05', 2000, 1400, 'Deep posterior compartment and the tendons behind the medial malleolus (right side)', '后鞘深群与内踝后方的肌腱（右侧）')
        panel(f, 40, 130, 'Posterior view', '后面观', 'A')
        clip_begin(f, 40, 170, 600, 1090)
        st = Stage(f, 'post', 0.095, -0.24, 330, 690, 2250)
        for n in ('Femur', 'Tibia', 'Fibula'): st.bone(n, outer=True)
        for n in FOOT_BONES[::-1]: st.bone(n, 1.2, outer=True)
        for m in ('tibialis-posterior', 'flexor-hallucis-longus', 'flexor-digitorum-longus'): st.muscle(m, op=0.8)
        f.end()
        for m in ('tibialis-posterior', 'flexor-digitorum-longus', 'flexor-hallucis-longus'):
            o = edge(st, MESH[m][0], 'top', 0.2, 4)
            area(f, o, ORIGIN_C); tag(f, *free_spot(f, centroid(o)), LETTER[m], ORIGIN_C)
        panel(f, 680, 130, 'Medial view of the ankle and foot', '踝与足内侧面观', 'B')
        clip_begin(f, 680, 170, 620, 660)
        sm = Stage(f, 'med', -0.0235, -0.10, 990, 520, 2600)
        bones(sm)
        for m in ('flexor-hallucis-longus', 'flexor-digitorum-longus', 'tibialis-posterior'): sm.muscle(m, op=0.82)
        sm.cord('Posterior tibial artery', ARTERY, 3.2); sm.cord('Tibial nerve', NERVE, 3.6)
        f.end()
        label(f, 700, 830, 'Medial malleolus', '内踝', INK, 'start', 13, to=at(sm, 'Tibia', 0.45, 0.985))
        label(f, 900, 830, 'Navicular tuberosity', '足舟骨粗隆', INK, 'start', 13, to=at(sm, 'Navicular bone', 0.5, 0.75))
        for m in ('tibialis-posterior', 'flexor-digitorum-longus', 'flexor-hallucis-longus'):
            ins = edge(sm, MESH[m][0], 'back', 0.03, 2)
            area(f, ins, INSERT_C); tag(f, *free_spot(f, centroid(ins)), LETTER[m], INSERT_C)
        note(f, 700, 900, ['Behind the medial malleolus, from front to back:', 'tibialis posterior, flexor digitorum longus, artery and veins, tibial nerve, flexor hallucis longus.'],
             ['内踝后方，从前到后：', '胫骨后肌腱、趾长屈肌腱、动脉和静脉、胫神经、踇长屈肌腱。'], size=14)
        f.raw(f'<path d="M700,1070 L760,1070" stroke="{ARTERY}" stroke-width="4"/>'); label(f, 772, 1075, 'Posterior tibial artery', '胫后动脉', ARTERY, 'start', 13)
        f.raw(f'<path d="M990,1070 L1050,1070" stroke="{NERVE}" stroke-width="4"/>'); label(f, 1062, 1075, 'Tibial nerve', '胫神经', NERVE, 'start', 13)
        key_oi(f, 60, 1290)
        y = 200
        for r in [('tibialis-posterior', 'interosseous membrane and the adjoining posterior surfaces of the tibia and fibula', '骨间膜及相邻的胫骨、腓骨后面', 'navicular tuberosity and medial cuneiform; slips to metatarsals 2–4', '足舟骨粗隆和内侧楔骨；分束到第 2–4 跖骨'),
                  ('flexor-digitorum-longus', 'posterior surface of the tibia below the soleal line', '比目鱼肌线以下的胫骨后面', 'bases of the distal phalanges of the lateral four toes', '外侧四趾的远节趾骨底'),
                  ('flexor-hallucis-longus', 'lower two-thirds of the posterior surface of the fibula', '腓骨后面下三分之二', 'base of the distal phalanx of the great toe', '踇趾远节趾骨底')]:
            y = legend_oi(f, 1330, y, [r], )
        f.save('后鞘深群与内踝后方肌腱')

    @fig('06')
    def sole_layers():
        f = Fig('06', 2000, 1480, 'Muscles of the sole in four layers (right foot, plantar view)', '足底肌的四层（右足，足底面观）')
        EXTRA = {'lumbricals': '#d1678f', 'adductor-hallucis': '#3d7ea6', 'flexor-digiti-minimi-brevis': '#7d8a4a', 'plantar-interossei': '#a0527a', 'dorsal-interossei': '#5f7fb0'}
        layers = [('First layer', '第 1 层', ['flexor-digitorum-brevis', 'abductor-hallucis', 'abductor-digiti-minimi']),
                  ('Second layer', '第 2 层', ['quadratus-plantae', 'lumbricals']),
                  ('Third layer', '第 3 层', ['adductor-hallucis', 'flexor-hallucis-brevis', 'flexor-digiti-minimi-brevis']),
                  ('Fourth layer', '第 4 层', ['dorsal-interossei', 'plantar-interossei'])]
        NAME = {'lumbricals': ('Lumbricals', '蚓状肌'), 'adductor-hallucis': ('Adductor hallucis', '踇收肌'), 'flexor-digiti-minimi-brevis': ('Flexor digiti minimi brevis', '小趾短屈肌'),
                'plantar-interossei': ('Plantar interossei', '骨间足底肌'), 'dorsal-interossei': ('Dorsal interossei', '骨间背侧肌')}
        for k, (en, zh, ms) in enumerate(layers):
            x0 = 40 + k * 490
            panel(f, x0, 130, en, zh, k + 1)
            st = Stage(f, 'plantar', -0.098, -0.022, x0 + 235, 520, 2700)
            bones(st)
            for m in ms: st.muscle(m, op=0.82, col=EXTRA.get(m), outer=m in COLOR and m != 'flexor-digitorum-brevis')
            yy = 880
            for m in ms:
                col = EXTRA.get(m) or COLOR[m]
                if m in COLOR:
                    o = edge(st, MESH[m][0], 'bottom', 0.1, 3); i = edge(st, MESH[m][0], 'top', 0.05, 3)
                    oi(f, o, i, LETTER[m], LETTER[m], line=False)
                    f.circle(x0 + 12, yy - 5, 8, col); f.bi(x0 + 30, yy, name_of(m)['en'], name_of(m)['zh'], 14, col, 'start', '700')
                else:
                    f.circle(x0 + 12, yy - 5, 8, col); label(f, x0 + 30, yy, NAME[m][0], NAME[m][1], col, 'start', 14)
                yy += 48
        key_oi(f, 60, 1060)
        rows = [('abductor-hallucis', 'medial process of the calcaneal tuberosity', '跟骨结节内侧突', 'medial base of the proximal phalanx of the great toe', '踇趾近节趾骨底内侧'),
                ('flexor-digitorum-brevis', 'medial process of the calcaneal tuberosity, plantar aponeurosis', '跟骨结节内侧突和足底腱膜', 'middle phalanges of the lateral four toes', '外侧四趾的中节趾骨'),
                ('abductor-digiti-minimi', 'calcaneal tuberosity', '跟骨结节', 'lateral base of the proximal phalanx of the little toe', '小趾近节趾骨底外侧'),
                ('quadratus-plantae', 'medial and lateral plantar surface of the calcaneus', '跟骨足底面的内、外侧', 'tendons of flexor digitorum longus', '趾长屈肌腱'),
                ('flexor-hallucis-brevis', 'plantar surface of the cuboid and lateral cuneiform', '骰骨和外侧楔骨的足底面', 'both sides of the base of the proximal phalanx of the great toe', '踇趾近节趾骨底两侧')]
        for k, r in enumerate(rows): legend_oi(f, 40 + (k % 3) * 650, 1130 + (k // 3) * 130, [r])
        note(f, 1340, 1265, ['The tendons of flexor digitorum longus and flexor hallucis longus run in the second layer;', 'those of fibularis longus and tibialis posterior run in the fourth.'],
             ['趾长屈肌腱和踇长屈肌腱走在第 2 层；', '腓骨长肌腱和胫骨后肌腱走在第 4 层。'], size=13)
        f.save('足底肌四层')
