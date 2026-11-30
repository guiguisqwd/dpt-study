"""Figures 01-02: bones and bony landmarks; ligaments of the ankle."""
from legfig import *  # noqa: F401,F403

MT = lambda r: f'{r} metatarsal bone'


def register(fig):

    @fig('01')
    def bones_landmarks():
        f = Fig('01', 2000, 1300, 'Bones and bony landmarks of the leg and foot (right side)', '小腿与足的骨和骨性标志（右侧）')
        # A: leg, anterior view
        panel(f, 40, 130, 'Leg from the front', '小腿前面观', 'A')
        st = Stage(f, 'ant', -0.095, -0.22, 400, 700, 2350)
        bones(st)
        callouts(f, [('Head of the fibula', '腓骨头', at(st, 'Fibula', 0.5, 0.03)), ('Neck of the fibula', '腓骨颈', within(st, 'Fibula', 0.09)),
                     ('Fibula', '腓骨', within(st, 'Fibula', 0.5)), ('Lateral malleolus', '外踝', at(st, 'Fibula', 0.45, 0.97))], 240, 260, 1080, 'end')
        callouts(f, [('Tibia', '胫骨', within(st, 'Tibia', 0.45)), ('Anterior border of the tibia', '胫骨前缘', within(st, 'Tibia', 0.3, 0.45)),
                     ('Interosseous membrane (between the two bones)', '骨间膜（两骨之间）', lerp(within(st, 'Tibia', 0.6, 0.0), within(st, 'Fibula', 0.63, 1.0), 0.5)),
                     ('Medial malleolus', '内踝', at(st, 'Tibia', 0.8, 0.985)), ('Talus', '距骨', at(st, 'Talus', 0.5, 0.3))], 560, 330, 1100, 'start')
        # B: foot, dorsal view
        panel(f, 800, 130, 'Foot from above (dorsal view)', '足背面观', 'B')
        sb = Stage(f, 'dorsal', 0.098, -0.02, 1080, 640, 3700)
        bones(sb)
        callouts(f, [('Navicular', '足舟骨', at(sb, 'Navicular bone', 0.45, 0.5)), ('Medial cuneiform', '内侧楔骨', at(sb, 'Medial cuneiform bone', 0.4, 0.5)),
                     ('Head of the talus', '距骨头', at(sb, 'Talus', 0.4, 0.12)), ('Trochlea of the talus', '距骨滑车', at(sb, 'Talus', 0.5, 0.55)),
                     ('First metatarsal', '第 1 跖骨', within(sb, MT('First'), 0.5)), ('Phalanges', '趾骨', at(sb, 'Proximal phalanx of first finger of foot', 0.5, 0.5))], 900, 250, 900, 'end')
        callouts(f, [('Cuboid', '骰骨', at(sb, 'Cuboid bone', 0.6, 0.5)), ('Tuberosity of the fifth metatarsal', '第 5 跖骨粗隆', within(sb, MT('Fifth'), 0.95, 0.85)),
                     ('Sinus tarsi', '跗骨窦', lerp(at(sb, 'Talus', 0.92, 0.35), at(sb, 'Calcaneus', 0.75, 0.2), 0.5)),
                     ('Calcaneus', '跟骨', at(sb, 'Calcaneus', 0.6, 0.75)), ('Lateral cuneiform', '外侧楔骨', at(sb, 'Lateral cuneiform bone', 0.5, 0.5)),
                     ('Fifth metatarsal', '第 5 跖骨', within(sb, MT('Fifth'), 0.4))], 1290, 470, 1010, 'start')
        # C: foot, medial view
        panel(f, 1420, 130, 'Foot from the medial side', '足内侧面观', 'C')
        clip_begin(f, 1400, 175, 590, 560)
        sm = Stage(f, 'med', -0.02, -0.10, 1700, 470, 2400)
        bones(sm, ['Fibula'] + [b for b in FOOT_BONES if b != 'Talus'] + ['Talus', 'Tibia'])
        f.end()
        callouts(f, [('Medial malleolus', '内踝', at(sm, 'Tibia', 0.45, 0.985)), ('Navicular tuberosity', '足舟骨粗隆', at(sm, 'Navicular bone', 0.5, 0.75)),
                     ('Sustentaculum tali', '载距突', at(sm, 'Calcaneus', 0.42, 0.3)), ('Calcaneal tuberosity', '跟骨结节', at(sm, 'Calcaneus', 0.9, 0.6)),
                     ], 1640, 860, 1120, 'start', sort='x')
        callouts(f, [('Sesamoid bones', '籽骨（第 1 跖骨头下方）', at(sm, MT('First'), 0.08, 0.95))], 1420, 900, 900, 'start')
        f.save('小腿与足的骨和骨性标志')


    LIG = '#4a7d8c'

    def lig(st, name, n, col=LIG, w=11):
        """Ligament drawn as the model's outline plus a number tag; returns the tag point."""
        st.shape(name, col, tint(col, 0.45), 1.6, op=0.92, outer=True)
        c = within(st, name, 0.5)
        st.f.step(c[0], c[1], n, col)
        return c

    def legend(f, x, y, rows, cols=2, dx=440, dy=58):
        for k, (n, en, zh, col) in enumerate(rows):
            xx, yy = x + (k % cols) * dx, y + (k // cols) * dy
            f.step(xx, yy - 5, n, col); label(f, xx + 24, yy, en, zh, col, 'start', 14)

    @fig('02')
    def ankle_ligaments():
        f = Fig('02', 2000, 1320, 'Ligaments of the ankle (right side)', '踝关节的韧带（右侧）')
        panel(f, 40, 130, 'Lateral view', '外侧面观', 'A')
        clip_begin(f, 40, 170, 920, 720)
        st = Stage(f, 'lat', -0.012, -0.075, 500, 520, 4700)
        bones(st)
        M = centroid(edge(st, 'Fibula', 'bottom', 0.01, 3))          # tip of the lateral malleolus
        tx0, ty0, tx1, ty1 = bbox(st, 'Talus'); cx0, cy0, cx1, cy1 = bbox(st, 'Calcaneus')
        def band_(n, a, b, col=LIG, w=13):
            strip(f, [a, b], col, w, 0.85); c = lerp(a, b, 0.5); f.step(c[0], c[1], n, col)
        band_(5, (M[0] - 30, M[1] - 150), (M[0] - 62, M[1] - 205))
        band_(4, (M[0] + 28, M[1] - 150), (M[0] + 95, M[1] - 215))
        band_(3, (M[0] - 22, M[1] - 34), (tx0 + 6, M[1] - 44))
        band_(2, (M[0] - 4, M[1] - 4), (cx0 + (cx1 - cx0) * 0.3, cy0 + (cy1 - cy0) * 0.42))
        band_(1, (M[0] + 70, M[1] - 58), (M[0] + 142, M[1] - 72), RED)
        f.end()
        for en, zh, p in [('Tibia', '胫骨', (425, 300)), ('Fibula', '腓骨', (322, 300)), ('Talus', '距骨', (482, 585)), ('Lateral malleolus', '外踝', (338, 500)),
                          ('Calcaneus', '跟骨', (232, 730)), ('Cuboid', '骰骨', (527, 660))]:
            label(f, p[0], p[1], en, zh, INK, 'middle', 13)
        legend(f, 60, 960, [(1, 'Anterior talofibular ligament (weakest, torn first)', '距腓前韧带（最薄弱，最先撕裂）', RED), (2, 'Calcaneofibular ligament', '跟腓韧带', LIG),
                            (3, 'Posterior talofibular ligament (strongest)', '距腓后韧带（最强）', LIG), (4, 'Anterior tibiofibular ligament (syndesmosis)', '胫腓前韧带（胫腓连结）', LIG),
                            (5, 'Posterior tibiofibular ligament (syndesmosis)', '胫腓后韧带（胫腓连结）', LIG)], dx=460)
        panel(f, 1040, 130, 'Medial view', '内侧面观', 'B')
        clip_begin(f, 1040, 170, 920, 720)
        sm = Stage(f, 'med', 0.012, -0.075, 1500, 520, 4700)
        bones(sm)
        lig(sm, 'Long plantar ligament', 10, '#8a6d3b'); lig(sm, 'Plantar calcaneonavicular ligament', 9, '#3f8f5f')
        lig(sm, 'Posterior tibiotalar ligament', 8, PURP); lig(sm, 'Tibiocalcaneal ligament', 7, PURP); lig(sm, 'Tibionavicular ligament', 6, PURP)
        f.end()
        for en, zh, p in [('Tibia', '胫骨', (1625, 300)), ('Talus', '距骨', (1695, 585)), ('Calcaneus', '跟骨', (1785, 730)), ('Navicular', '足舟骨', (1420, 600)),
                          ('Sustentaculum tali', '载距突', (1640, 668))]:
            label(f, p[0], p[1], en, zh, INK, 'middle', 13)
        legend(f, 1060, 960, [(6, 'Deltoid ligament: tibionavicular part', '三角韧带：胫舟部', PURP), (7, 'Deltoid ligament: tibiocalcaneal part', '三角韧带：胫跟部', PURP),
                              (8, 'Deltoid ligament: posterior tibiotalar part', '三角韧带：胫距后部', PURP), (9, 'Spring (plantar calcaneonavicular) ligament', '弹簧韧带（跟舟足底韧带）', '#3f8f5f'),
                              (10, 'Long plantar ligament', '足底长韧带', '#8a6d3b')], dx=460)
        note(f, 60, 1160, ['Lateral ligaments resist inversion; the deltoid ligament resists eversion. The anterior tibiotalar part of the deltoid lies deep and is not drawn.'],
             ['外侧韧带限制内翻；三角韧带限制外翻。三角韧带的胫距前部位置较深，图中未画出。'], size=14)
        f.save('踝关节韧带外侧与内侧')
