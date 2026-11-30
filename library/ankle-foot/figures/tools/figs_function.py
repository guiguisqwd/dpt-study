"""Figures 11-15: axes and tendon quadrants, arches and windlass, gait, sprain and Ottawa points, acupoints."""
from legfig import *  # noqa: F401,F403
MT = lambda r: f'{r} metatarsal bone'
PP = lambda r: f'Proximal phalanx of {r} finger of foot'


def line(f, a, b, col, w=3, dash=None):
    f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def register(fig):

    @fig('11')
    def axes_quadrants():
        f = Fig('11', 2000, 1200, 'Two axes at the ankle and the four tendon quadrants (right foot)', '踝部的两条运动轴与肌腱的四个象限（右足）')
        panel(f, 40, 130, 'Foot from above with the two axes', '足背面观与两条运动轴', 'A')
        st = Stage(f, 'dorsal', 0.098, -0.022, 420, 600, 3400)
        bones(st)
        c = at(st, 'Talus', 0.5, 0.55)
        AX, SX = BLUE, PURP
        a1, a2 = (c[0] - 230, c[1] - 40), (c[0] + 230, c[1] + 62)
        line(f, a1, a2, AX, 4)
        h = at(st, 'Calcaneus', 0.72, 0.95); n = at(st, 'Navicular bone', 0.2, 0.0)
        s1, s2 = lerp(h, n, -0.25), lerp(h, n, 1.9)
        line(f, s1, s2, SX, 4)
        label(f, 60, 900, 'Ankle axis (through the two malleoli)', '踝关节轴（穿过内、外踝）', AX, 'start', 14, to=lerp(a1, a2, 0.08))
        label(f, 60, 250, 'Subtalar axis (oblique, about 16° medial)', '距下关节轴（斜行，向内约 16°）', SX, 'start', 14, to=lerp(s1, s2, 0.9))
        f.bi(300, 1060, 'Medial', '内侧', 14, ZH, 'middle', '600'); f.bi(560, 1060, 'Lateral', '外侧', 14, ZH, 'middle', '600')
        panel(f, 900, 130, 'Where each tendon crosses the two axes', '各肌腱从两条轴的哪一侧经过', 'B')
        cx, cy, R = 1330, 620, 300
        f.box(cx - R - 60, cy - R - 60, 2 * R + 120, 2 * R + 120, GREY, '#fffdf7')
        line(f, (cx - R - 40, cy), (cx + R + 40, cy), AX, 4); line(f, (cx, cy - R - 40), (cx, cy + R + 40), SX, 4)
        f.bi(cx, cy - R - 76, 'Front of the ankle axis: dorsiflexors', '踝关节轴前方：背屈肌', 14, AX, 'middle', '700')
        f.bi(cx, cy + R + 96, 'Behind the ankle axis: plantarflexors', '踝关节轴后方：跖屈肌', 14, AX, 'middle', '700')
        f.bi(cx - R - 40, cy - 44, 'Medial: invertors', '内侧：内翻肌', 14, SX, 'start', '700'); f.bi(cx + R + 40, cy - 44, 'Lateral: evertors', '外侧：外翻肌', 14, SX, 'end', '700')
        dots = [('tibialis-anterior', -200, -210), ('extensor-hallucis-longus', -70, -240), ('extensor-digitorum-longus', 110, -235), ('fibularis-tertius', 225, -190),
                ('fibularis-brevis', 235, 90), ('fibularis-longus', 265, 190), ('tibialis-posterior', -250, 80), ('flexor-digitorum-longus', -215, 165), ('flexor-hallucis-longus', -130, 225),
                ('gastrocnemius', -55, 285), ('soleus', -20, 230)]
        for m, dx, dy in dots:
            tag(f, cx + dx, cy + dy, LETTER[m], COLOR[m], 20)
        y = 250
        f.bi(1760, 200, 'Key', '图例', 14, INK, 'start', '700')
        for m, _, _ in dots:
            tag(f, 1772, y - 5, LETTER[m], COLOR[m], 14); f.bi(1796, y, name_of(m)['en'], name_of(m)['zh'], 12, COLOR[m], 'start', '600'); y += 46
        note(f, 920, 1090, ['Gastrocnemius and soleus pull through the calcaneal tendon, just medial to the subtalar axis.'], ['腓肠肌和比目鱼肌经跟腱发力，跟腱略偏在距下关节轴的内侧。'], size=13)
        f.save('踝部两条运动轴与肌腱象限')

    @fig('12')
    def arches_windlass():
        f = Fig('12', 2000, 1360, 'Arches of the foot and the windlass mechanism (right foot)', '足弓与卷扬机机制（右足）')
        MEDC, LATC = '#e7c9a0', '#bcd3c0'
        panel(f, 40, 130, 'Medial longitudinal arch (medial view)', '内侧纵弓（内侧面观）', 'A')
        clip_begin(f, 40, 170, 940, 500)
        sm = Stage(f, 'med', -0.0235, -0.07, 510, 400, 3600)
        medial = ['Calcaneus', 'Talus', 'Navicular bone', 'Medial cuneiform bone', 'Intermediate cuneiform bone', 'Lateral cuneiform bone', MT('First'), MT('Second'), MT('Third')]
        for n in [b for b in FOOT_BONES if b != 'Talus'] + ['Talus']: sm.bone(n, 1.3, fill=MEDC if n in medial else BONE, outer=True)
        sm.shape('Plantar aponeurosis', '#8a6d3b', tint('#8a6d3b', 0.5), 1.5, op=0.8, outer=True)
        sm.shape('Plantar calcaneonavicular ligament', '#3f8f5f', tint('#3f8f5f', 0.5), 1.5, op=0.95, outer=True)
        f.end()
        label(f, 60, 250, 'Head of the talus (keystone)', '距骨头（弓顶）', INK, 'start', 14, to=at(sm, 'Talus', 0.12, 0.45))
        label(f, 520, 250, 'Spring ligament', '弹簧韧带', '#3f8f5f', 'start', 14, to=within(sm, 'Plantar calcaneonavicular ligament', 0.5))
        label(f, 300, 710, 'Plantar aponeurosis', '足底腱膜', '#8a6d3b', 'start', 14, to=within(sm, 'Plantar aponeurosis', 0.5, 0.5, axis='x'))
        panel(f, 1040, 130, 'Lateral longitudinal arch (lateral view)', '外侧纵弓（外侧面观）', 'B')
        clip_begin(f, 1040, 170, 940, 500)
        sl = Stage(f, 'lat', 0.0235, -0.07, 1510, 400, 3600)
        lateral = ['Calcaneus', 'Cuboid bone', MT('Fourth'), MT('Fifth')]
        for n in ['Talus'] + FOOT_BONES[::-1]: sl.bone(n, 1.3, fill=LATC if n in lateral else BONE, outer=True)
        f.end()
        label(f, 1060, 250, 'Cuboid (keystone)', '骰骨（弓顶）', INK, 'start', 14, to=at(sl, 'Cuboid bone', 0.5, 0.4))
        label(f, 1500, 710, 'Fifth metatarsal', '第 5 跖骨', INK, 'start', 14, to=within(sl, MT('Fifth'), 0.5, 0.5, axis='x'))
        panel(f, 40, 800, 'Windlass mechanism', '卷扬机机制', 'C')
        def truss(x, y, ext, en, zh):
            heel, apex, head = (x, y + 150), (x + 190, y + (38 if ext else 70)), (x + (400 if ext else 430), y + 150)
            toe = (head[0] + 95, head[1] - 95) if ext else (head[0] + 130, head[1] + 4)
            f.raw(f'<path d="M{heel[0]},{heel[1]} L{apex[0]},{apex[1]} L{head[0]},{head[1]}" fill="none" stroke="{BONE_E}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>')
            f.raw(f'<path d="M{heel[0]},{heel[1]} L{apex[0]},{apex[1]} L{head[0]},{head[1]}" fill="none" stroke="{BONE}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>')
            line(f, head, toe, BONE_E, 14); line(f, head, toe, BONE, 10)
            f.circle(head[0], head[1], 15, BONE, BONE_E, 2)
            wrap_pt = (head[0] + 12, head[1] + 12)
            f.raw(f'<path d="M{heel[0] + 6},{heel[1] + 12} L{head[0] - 4},{head[1] + 19} Q{head[0] + 22},{head[1] + 16} {lerp(head, toe, 0.55)[0]:.0f},{lerp(head, toe, 0.55)[1] + (4 if ext else 12):.0f}" fill="none" stroke="#8a6d3b" stroke-width="5" stroke-linecap="round"/>')
            line(f, (x - 40, y + 172), (x + 600, y + 172), GREY, 2)
            f.bi(x + 200, y + 220, en, zh, 14, INK, 'middle', '700')
            return heel, apex, head, toe
        truss(120, 860, False, 'Toes straight: aponeurosis slack, arch lower', '足趾伸直：腱膜松弛，足弓较低')
        h, a, hd, t = truss(820, 860, True, 'Toes extended: aponeurosis wound tight, arch higher', '足趾背伸：腱膜被卷紧，足弓升高')
        arrow(f, [(a[0], a[1] + 60), (a[0], a[1] + 22)], RED, 3)
        arrow(f, [(t[0] + 40, t[1] + 70), (t[0] + 34, t[1] + 10)], RED, 3)
        card(f, 1460, 860, 500, 'The plantar aponeurosis runs from the calcaneus, under the metatarsal heads, to the toes. Extending the toes winds it around the metatarsal heads, pulls heel and forefoot together, raises the arch and stiffens the foot for push-off.',
             '足底腱膜从跟骨出发，经跖骨头下方到足趾。足趾背伸时腱膜绕着跖骨头被卷紧，把足跟和前足拉近，抬高足弓，使足在蹬地时变硬。', size=14)
        swatch = lambda x, col, en, zh: (f.box(x, 1220, 26, 18, BONE_E, col), f.bi(x + 36, 1234, en, zh, 13, INK, 'start', '600'))
        swatch(60, MEDC, 'Bones of the medial longitudinal arch', '内侧纵弓的骨'); swatch(480, LATC, 'Bones of the lateral longitudinal arch', '外侧纵弓的骨')
        f.save('足弓与卷扬机机制')

    @fig('13')
    def gait():
        f = Fig('13', 2000, 1180, 'Ankle and foot through the gait cycle (right foot, lateral view)', '步态周期中的踝与足（右足，外侧面观）')
        X0, X1 = 120, 1880
        px = lambda pct: X0 + (X1 - X0) * pct / 100
        phases = [(5, 'Heel strike', '足跟着地', 'Heel rocker', '足跟支点', -16, 'heel', 0), (28, 'Mid-stance', '支撑中期', 'Ankle rocker', '踝支点', 0, 'ankle', 0),
                  (52, 'Heel-off to toe-off', '足跟离地到足趾离地', 'Forefoot rocker', '前足支点', 32, 'toe', 0), (80, 'Swing', '摆动期', 'Foot clears the ground', '足离开地面', -4, 'heel', -60)]
        ground = 440
        line(f, (X0 - 40, ground), (X1 + 40, ground), GREY, 3)
        for pct, en, zh, ren, rzh, deg, pivot, lift in phases:
            cx = px(pct)
            st = Stage(f, 'lat', 0.02, 0.0, cx, ground + lift, 1250)
            heel = st.L(-0.085, 0.0); toe = st.L(0.075, 0.0)
            pv = heel if pivot != 'toe' else toe
            dot = st.L(-0.04, 0.082) if pivot == 'ankle' else (pv[0], pv[1] - 2)
            f.g(f'rotate({deg} {pv[0]:.1f} {pv[1]:.1f})')
            clip_begin(f, cx - 220, ground + lift - 290, 440, 305)
            bones(st, w=1.1)
            f.end(); f.end()
            if lift == 0: f.circle(dot[0], dot[1], 9, RED)
            f.bi(cx, 500, en, zh, 16, INK, 'middle', '700'); f.bi(cx, 552, ren, rzh, 14, RED, 'middle', '700')
        y0 = 640
        line(f, (X0, y0), (X1, y0), INK, 2)
        for pct in range(0, 101, 10):
            line(f, (px(pct), y0 - 6), (px(pct), y0 + 6), INK, 2); f.text(px(pct), y0 - 14, f'{pct}%', 12, ZH, 'middle')
        f.box(px(0), y0 + 16, px(60) - px(0), 44, INK, '#e9e3d2'); f.bi(px(30), y0 + 36, 'Stance, about 60%', '支撑期，约 60%', 13, INK, 'middle', '700', gap=15)
        f.box(px(60), y0 + 16, px(100) - px(60), 44, INK, '#f6f2e6'); f.bi(px(80), y0 + 36, 'Swing, about 40%', '摆动期，约 40%', 13, INK, 'middle', '700', gap=15)
        ECC, CON = '55', 'ff'
        rows = [('tibialis-anterior', 'Tibialis anterior and toe extensors', '胫骨前肌和趾伸肌', [(0, 12, 'ecc'), (60, 100, 'con')]),
                ('tibialis-posterior', 'Tibialis posterior', '胫骨后肌', [(0, 15, 'ecc'), (15, 58, 'con')]),
                ('soleus', 'Soleus and gastrocnemius', '比目鱼肌和腓肠肌', [(12, 40, 'ecc'), (40, 60, 'con')])]
        y = 760
        for m, en, zh, bars in rows:
            col = COLOR[m]
            f.bi(X0, y, en, zh, 14, col, 'start', '700')
            for a, b, kind in bars:
                f.raw(f'<rect x="{px(a):.0f}" y="{y + 30}" width="{px(b) - px(a):.0f}" height="26" rx="5" fill="{col}" fill-opacity="{0.35 if kind == "ecc" else 0.9}" stroke="{col}" stroke-width="1.5"/>')
            y += 100
        f.raw(f'<rect x="{X0}" y="1075" width="46" height="20" rx="4" fill="{GREY}" fill-opacity=".35" stroke="{GREY}"/>'); label(f, X0 + 58, 1090, 'Eccentric (lengthening under load)', '离心收缩（受力时被拉长）', INK, 'start', 13)
        f.raw(f'<rect x="{X0 + 420}" y="1075" width="46" height="20" rx="4" fill="{GREY}" fill-opacity=".9" stroke="{GREY}"/>'); label(f, X0 + 478, 1090, 'Concentric (shortening)', '向心收缩（缩短）', INK, 'start', 13)
        f.circle(X0 + 800, 1085, 9, RED); label(f, X0 + 820, 1090, 'Pivot (rocker) of this phase', '这一期的支点', RED, 'start', 13)
        for _, en, zh, ren, rzh, *_ in phases: TEXTS.setdefault(f.n, []).extend([(en, zh), (ren, rzh)])
        f.save('步态周期中的踝与足')

    @fig('14')
    def sprain_ottawa():
        f = Fig('14', 2000, 1280, 'Lateral ankle sprain and the Ottawa tenderness points (right foot)', '外侧踝扭伤与渥太华规则的压痛点（右足）')
        ZONE = '#d9822b'
        panel(f, 40, 130, 'Lateral view', '外侧面观', 'A')
        clip_begin(f, 40, 170, 960, 760)
        st = Stage(f, 'lat', 0.02, -0.085, 640, 520, 3300)
        bones(st)
        M = centroid(edge(st, 'Fibula', 'bottom', 0.01, 3))
        k = 3300 / 4700
        tx0 = bbox(st, 'Talus')[0]; cx0, cy0, cx1, cy1 = bbox(st, 'Calcaneus')
        ligs = [(3, (M[0] - 22 * k, M[1] - 34 * k), (tx0 + 6, M[1] - 44 * k)), (2, (M[0] - 4, M[1] - 4), (cx0 + (cx1 - cx0) * 0.3, cy0 + (cy1 - cy0) * 0.42)), (1, (M[0] + 70 * k, M[1] - 58 * k), (M[0] + 142 * k, M[1] - 72 * k))]
        for n, a, b in ligs: strip(f, [a, b], RED, 11, 0.85)
        post = [within(st, 'Fibula', v, 0.04) for v in (0.84, 0.88, 0.92, 0.96)]
        area(f, post, ZONE); area(f, [M], ZONE)
        b5 = at(st, MT('Fifth'), 0.06, 0.45); area(f, [b5], ZONE)
        f.end()
        for n, a, b in ligs: f.step(*lerp(a, b, 0.5), n, RED)
        label(f, 50, 420, 'Posterior edge of the distal 6 cm of the fibula', '腓骨远端 6 cm 的后缘', ZONE, 'start', 14, to=post[1])
        label(f, 60, 880, 'Tip of the lateral malleolus', '外踝尖', ZONE, 'start', 14, to=M)
        label(f, 620, 880, 'Base of the fifth metatarsal', '第 5 跖骨底', ZONE, 'start', 14, to=b5)
        arrow(f, [(M[0] + 330, M[1] - 150), (M[0] + 380, M[1] - 60), (M[0] + 330, M[1] + 30)], RED, 4)
        f.bi(M[0] + 400, M[1] - 70, 'Inversion with plantarflexion', '跖屈位内翻', 14, RED, 'start', '700')
        panel(f, 1040, 130, 'Medial view', '内侧面观', 'B')
        clip_begin(f, 1040, 170, 940, 760)
        sm = Stage(f, 'med', -0.02, -0.085, 1500, 520, 3600)
        bones(sm)
        tpost = [within(sm, 'Tibia', v, 0.96) for v in (0.84, 0.88, 0.92, 0.96)]
        tip = at(sm, 'Tibia', 0.45, 0.985); nav = at(sm, 'Navicular bone', 0.5, 0.55)
        area(f, tpost, ZONE); area(f, [tip], ZONE); area(f, [nav], ZONE)
        f.end()
        label(f, 1060, 250, 'Posterior edge of the distal 6 cm of the tibia', '胫骨远端 6 cm 的后缘', ZONE, 'start', 14, to=tpost[1])
        label(f, 1060, 420, 'Tip of the medial malleolus', '内踝尖', ZONE, 'start', 14, to=tip)
        label(f, 1060, 860, 'Navicular', '足舟骨', ZONE, 'start', 14, to=nav)
        y = 990
        for n, en, zh in [(1, 'Anterior talofibular ligament: torn first', '距腓前韧带：最先撕裂'), (2, 'Calcaneofibular ligament: second', '跟腓韧带：其次'), (3, 'Posterior talofibular ligament: last, rarely', '距腓后韧带：最后，少见')]:
            f.step(74, y - 5, n, RED); label(f, 100, y, en, zh, RED, 'start', 14); y += 56
        card(f, 700, 960, 1260, 'Ottawa rules: with pain near a malleolus, bone tenderness at any orange ankle zone, or inability to take four steps, calls for an ankle radiograph. With midfoot pain, tenderness at the base of the fifth metatarsal or the navicular, or inability to take four steps, calls for a foot radiograph.',
             '渥太华规则：踝部疼痛，并且任何一个橙色踝部区域有骨压痛，或不能负重走 4 步，需要拍踝部 X 线片。中足疼痛，并且第 5 跖骨底或足舟骨有压痛，或不能负重走 4 步，需要拍足部 X 线片。', col=ZONE, size=14)
        f.save('外侧踝扭伤与渥太华规则压痛点')

    @fig('15')
    def acupoints():
        f = Fig('15', 2000, 1320, 'Ten acupoints on the leg and foot (right side)', '小腿和足的 10 个穴位（右侧）')
        K = 1750
        def leg(view, cx, fx, clipx, w, muscles=()):
            clip_begin(f, clipx, 170, w, 960)
            st = Stage(f, view, cx, -0.245, fx, 660, K)
            if view in ('ant', 'lat'):
                order = {'ant': ['Fibula', 'Tibia'] + FOOT_BONES, 'lat': ['Tibia'] + FOOT_BONES[::-1] + ['Fibula']}[view]
            elif view == 'post': order = ['Tibia', 'Fibula'] + FOOT_BONES[::-1]
            else: order = ['Fibula'] + [b for b in FOOT_BONES if b != 'Talus'] + ['Talus', 'Tibia']
            st.bone('Femur', 1.1, outer=True); bones(st, order, 1.1)
            for m in muscles: st.muscle(m, op=0.45)
            if view == 'post': st.shape('Calcaneal tendon', '#8d8f86', '#e9e6dc', 1.2, op=0.8, outer=True)
            f.end()
            return st
        cun = 0.358 / 14.0 * K            # one cun in pixels: tibial plateau to medial malleolus tip taken as 14 cun (between the 13 and 15 cun spans)
        panel(f, 40, 130, 'Anterior', '前面观', 'A')
        sa = leg('ant', -0.095, 230, 40, 400, ['tibialis-anterior'])
        st35 = at(sa, 'Tibia', 0.22, 0.01); st41 = lerp(at(sa, 'Tibia', 0.8, 0.985), at(sa, 'Fibula', 0.45, 0.97), 0.5); st41 = (st41[0], st41[1] - 12)
        st36 = lerp(st35, st41, 3 / 16)
        line(f, st35, st41, '#a3271a', 1.2, '5 5')
        point(f, *st36, 'ST36', dx=14, dy=5, anchor='start'); point(f, *st41, 'ST41', dx=14, dy=5, anchor='start')
        f.circle(st35[0], st35[1], 4, GREY); f.text(st35[0] - 10, st35[1] + 4, 'ST35', 11, ZH, 'end')
        panel(f, 450, 130, 'Lateral', '外侧面观', 'B')
        sl = leg('lat', -0.02, 660, 450, 420, ['fibularis-longus'])
        head = at(sl, 'Fibula', 0.5, 0.03); M = centroid(edge(sl, 'Fibula', 'bottom', 0.01, 3))
        point(f, head[0] + 16, head[1] + 34, 'GB34', dx=14, dy=5, anchor='start')
        point(f, M[0] + 42, M[1] - 8, 'GB40', dx=12, dy=22, anchor='start'); point(f, M[0] - 34, M[1] - 6, 'BL60', dx=-12, dy=5, anchor='end')
        panel(f, 880, 130, 'Posterior', '后面观', 'C')
        sp = leg('post', 0.095, 1060, 880, 380, ['gastrocnemius'])
        mh, lh = bbox(sp, 'Medial head of gastrocnemius'), bbox(sp, 'Lateral head of gastrocnemius')
        bl57 = ((mh[2] + lh[0]) / 2, min(mh[3], lh[3]) - 0.1 * (mh[3] - mh[1]))
        point(f, *bl57, 'BL57', dx=14, dy=5, anchor='start')
        panel(f, 1270, 130, 'Medial', '内侧面观', 'D')
        sm = leg('med', 0.02, 1440, 1270, 380, ['flexor-digitorum-longus'])
        tip = at(sm, 'Tibia', 0.45, 0.985)
        sp6 = (within(sm, 'Tibia', 0.78, 1.0)[0] + 6, tip[1] - 3 * cun)
        line(f, tip, (sp6[0], tip[1]), '#a3271a', 1.2, '5 5'); line(f, (sp6[0], tip[1]), sp6, '#a3271a', 1.2, '5 5'); f.text(sp6[0] + 8, (tip[1] + sp6[1]) / 2, '3 cun', 12, '#a3271a')
        point(f, *sp6, 'SP6', dx=12, dy=-6, anchor='start'); point(f, tip[0] + 36, tip[1] - 4, 'KI3', dx=16, dy=5, anchor='start')
        panel(f, 1660, 130, 'Dorsal', '足背面观', 'E')
        sd = Stage(f, 'dorsal', 0.098, -0.022, 1830, 410, 1900); bones(sd, w=1.1)
        lr3 = lerp(at(sd, MT('First'), 0.75, 0.8), at(sd, MT('Second'), 0.35, 0.86), 0.5)
        point(f, *lr3, 'LR3', dx=-12, dy=5, anchor='end')
        panel(f, 1660, 700, 'Plantar', '足底面观', 'F')
        spl = Stage(f, 'plantar', -0.098, -0.022, 1830, 930, 1900); bones(spl, w=1.1)
        web = lerp(at(spl, PP('second'), 0.5, 0.3), at(spl, PP('third'), 0.5, 0.3), 0.5); heelp = at(spl, 'Calcaneus', 0.5, 1.0)
        ki1 = lerp(web, heelp, 1 / 3)
        line(f, web, heelp, '#a3271a', 1.2, '5 5'); point(f, *ki1, 'KI1', dx=14, dy=5, anchor='start')
        names = [('ST36', 'Zusanli', '足三里'), ('GB34', 'Yanglingquan', '阳陵泉'), ('SP6', 'Sanyinjiao', '三阴交'), ('BL57', 'Chengshan', '承山'), ('ST41', 'Jiexi', '解溪'),
                 ('GB40', 'Qiuxu', '丘墟'), ('BL60', 'Kunlun', '昆仑'), ('KI3', 'Taixi', '太溪'), ('LR3', 'Taichong', '太冲'), ('KI1', 'Yongquan', '涌泉')]
        for k, (code, en, zh) in enumerate(names):
            x, y = 60 + (k % 5) * 310, 1170 + (k // 5) * 52
            f.circle(x, y - 5, 6, '#c0392b'); label(f, x + 16, y, f'{code} {en}', zh, INK, 'start', 13)
        note(f, 1640, 1200, ['Learning reference only; it does not indicate', 'needle depth, direction or path.'], ['仅作学习参照，不表示进针深度、', '方向或路径。'], size=12)
        f.save('小腿和足的穴位')
