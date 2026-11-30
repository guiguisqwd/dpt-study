"""Figures 07-10: nerves of the leg and foot drawn on the bones and muscles (AN-04, AN-12)."""
from legfig import *  # noqa: F401,F403


def run(st, name, k=None):
    """Longest (or k-th) centre line of a nerve or vessel in this view."""
    pls = st.curve3(name)
    return max(pls, key=len) if k is None else pls[k]


def skeleton(st, femur=True, w=1.3):
    if femur: st.bone('Femur', w, outer=True)
    order = {'post': ['Tibia', 'Fibula'] + FOOT_BONES[::-1], 'ant': ['Fibula', 'Tibia'] + FOOT_BONES, 'lat': ['Tibia'] + FOOT_BONES[::-1] + ['Fibula']}.get(st.view)
    bones(st, order, w)


def swatch(f, x, y, col, en, zh, w=4):
    f.raw(f'<path d="M{x},{y - 5} L{x + 50},{y - 5}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    label(f, x + 62, y, en, zh, col, 'start', 14)


def register(fig):

    @fig('07')
    def tibial_sural():
        f = Fig('07', 2000, 1400, 'Tibial nerve and sural nerve (right leg, posterior view)', '胫神经与腓肠神经（右小腿后面观）')
        clip_begin(f, 40, 120, 640, 1140)
        st = Stage(f, 'post', 0.095, -0.30, 350, 690, 1900)
        skeleton(st)
        st.muscle('soleus', op=0.28); st.muscle('gastrocnemius', op=0.5, fill=False, dash='7 5')
        st.cord('Posterior tibial artery', ARTERY, 2.2, op=0.7)
        st.cord('Small saphenous vein', VEIN, 2.2, op=0.6)
        for n in ('Sciatic nerve', 'Common fibular nerve', 'Tibial nerve', 'Medial sural cutaneous nerve', 'Sural communicating branch of common fibular nerve', 'Sural nerve'): st.cord(n, NERVE, 4)
        f.end()
        tib, sur, cfn = run(st, 'Tibial nerve'), run(st, 'Sural nerve'), run(st, 'Common fibular nerve')
        tib = tib if tib[0][1] < tib[-1][1] else tib[::-1]; sur = sur if sur[0][1] < sur[-1][1] else sur[::-1]; cfn = cfn if cfn[0][1] < cfn[-1][1] else cfn[::-1]
        pts = [along(tib, 0.0), along(tib, 0.2), along(tib, 0.33), along(tib, 0.6), along(tib, 0.97), along(sur, 0.05), along(sur, 0.85)]
        for k, p in enumerate(pts): f.step(p[0] - 22, p[1], k + 1, GOLD)
        label(f, 470, 330, 'Common fibular nerve', '腓总神经', NERVE, 'start', 14, to=along(cfn, 0.6))
        label(f, 60, 250, 'Sciatic nerve', '坐骨神经', NERVE, 'start', 14, to=(pts[0][0] + 24, pts[0][1] - 60))
        label(f, 470, 620, 'Outline of gastrocnemius', '腓肠肌轮廓', COLOR['gastrocnemius'], 'start', 13, to=within(st, 'Lateral head of gastrocnemius', 0.6, 0.95))
        label(f, 60, 700, 'Soleus (faint)', '比目鱼肌（淡色）', COLOR['soleus'], 'start', 13, to=within(st, 'Soleus muscle', 0.5, 0.15))
        cards = [('Division of the sciatic nerve', '坐骨神经分叉', 'At the apex of the popliteal fossa the sciatic nerve divides into the tibial nerve (L4–S3) and the common fibular nerve (L4–S2).', '在腘窝上角，坐骨神经分为胫神经（L4–S3）和腓总神经（L4–S2）。'),
                 ('Between the heads of gastrocnemius', '腓肠肌两头之间', 'The tibial nerve runs down the midline of the fossa and passes between the two heads of gastrocnemius, giving branches to the superficial calf muscles.', '胫神经沿腘窝中线下行，从腓肠肌两头之间穿过，发支到小腿后群浅层肌。'),
                 ('Tendinous arch of soleus', '比目鱼肌腱弓', 'It passes deep to the tendinous arch of soleus.', '它从比目鱼肌腱弓的深面穿过。'),
                 ('On tibialis posterior', '贴在胫骨后肌上', 'It descends deep to soleus on tibialis posterior with the posterior tibial artery (red) and supplies the deep flexors.', '它在比目鱼肌深面贴着胫骨后肌下行，与胫后动脉（红色）伴行，支配后鞘深群。'),
                 ('Behind the medial malleolus', '内踝后方', 'It enters the tarsal tunnel, gives medial calcaneal branches and divides into the medial and lateral plantar nerves.', '它进入踝管，发出跟内侧支，分为足底内侧神经和足底外侧神经。'),
                 ('Sural nerve forms', '腓肠神经形成', 'The medial sural cutaneous nerve (from the tibial nerve) is joined by the sural communicating branch (from the common fibular nerve).', '腓肠内侧皮神经（来自胫神经）与腓肠交通支（来自腓总神经）汇合。'),
                 ('Behind the lateral malleolus', '外踝后方', 'The sural nerve runs with the small saphenous vein (blue) behind the lateral malleolus to the lateral border of the foot.', '腓肠神经与小隐静脉（蓝色）伴行，经外踝后方到足外侧缘。')]
        y = 150
        for k, (ten, tzh, en, zh) in enumerate(cards):
            if k == 4: y2 = y; 
            y = card(f, 720 if k < 4 else 1360, y if k != 4 else 150, 600, en, zh, title=(ten, tzh), num=k + 1)
        swatch(f, 720, 720, NERVE, 'Nerve', '神经'); swatch(f, 940, 720, ARTERY, 'Posterior tibial artery', '胫后动脉'); swatch(f, 1260, 720, VEIN, 'Small saphenous vein', '小隐静脉')
        f.save('胫神经与腓肠神经走行')

    @fig('08')
    def common_fibular():
        f = Fig('08', 2000, 1400, 'Common fibular nerve and its two branches (right leg)', '腓总神经及其两条分支（右小腿）')
        panel(f, 40, 130, 'Lateral view', '外侧面观', 'A')
        clip_begin(f, 40, 170, 760, 1090)
        st = Stage(f, 'lat', -0.01, -0.26, 400, 690, 2050)
        skeleton(st)
        st.muscle('fibularis-longus', op=0.3)
        for n in ('Common fibular nerve', 'Superficial fibular nerve', 'Deep fibular nerve', 'Medial dorsal cutaneous nerve of foot', 'Intermediate dorsal cutaneous nerve of foot', 'Sural communicating branch of common fibular nerve'): st.cord(n, NERVE, 4)
        f.end()
        neck = within(st, 'Fibula', 0.09)
        f.raw(f'<circle cx="{neck[0]:.0f}" cy="{neck[1]:.0f}" r="34" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>')
        up = lambda pl: pl if pl[0][1] < pl[-1][1] else pl[::-1]
        cfn, sfn, dfn = up(run(st, 'Common fibular nerve')), up(run(st, 'Superficial fibular nerve')), up(run(st, 'Deep fibular nerve'))
        label(f, 60, 250, 'Common fibular nerve (L4–S2)', '腓总神经（L4–S2）', NERVE, 'start', 14, to=along(cfn, 0.35))
        label(f, 60, 350, 'Neck of the fibula: the nerve lies on bone', '腓骨颈：神经直接贴着骨面', RED, 'start', 14, to=(neck[0] - 34, neck[1]))
        label(f, 60, 640, 'Fibularis longus (faint)', '腓骨长肌（淡色）', COLOR['fibularis-longus'], 'start', 13, to=within(st, 'Fibularis longus muscle', 0.35, 0.3))
        label(f, 520, 560, 'Deep fibular nerve', '腓深神经', NERVE, 'start', 14, to=along(dfn, 0.4))
        label(f, 520, 760, 'Superficial fibular nerve', '腓浅神经', NERVE, 'start', 14, to=along(sfn, 0.6))
        label(f, 520, 960, 'Dorsal cutaneous branches', '足背皮神经', NERVE, 'start', 14, to=along(up(run(st, 'Intermediate dorsal cutaneous nerve of foot')), 0.3))
        panel(f, 840, 130, 'Anterior view: deep fibular nerve', '前面观：腓深神经', 'B')
        clip_begin(f, 840, 170, 560, 1090)
        sa = Stage(f, 'ant', -0.095, -0.26, 1110, 690, 2050)
        skeleton(sa)
        for m in ('extensor-digitorum-longus', 'extensor-hallucis-longus', 'tibialis-anterior'): sa.muscle(m, op=0.3)
        sa.cord('Anterior tibial artery', ARTERY, 2.4, op=0.8); sa.cord('Dorsalis pedis artery', ARTERY, 2.4, op=0.8)
        for n in ('Common fibular nerve', 'Deep fibular nerve', 'Dorsal digital branches of deep fibular nerve'): sa.cord(n, NERVE, 4)
        f.end()
        d2 = up(run(sa, 'Deep fibular nerve'))
        web = lerp(at(sa, 'Proximal phalanx of first finger of foot', 0.5, 0.5), at(sa, 'Proximal phalanx of second finger of foot', 0.5, 0.5), 0.5)
        f.raw(f'<ellipse cx="{web[0]:.0f}" cy="{web[1]:.0f}" rx="20" ry="26" fill="{NERVE}" fill-opacity=".3" stroke="{NERVE}" stroke-width="2"/>')
        label(f, 860, 620, 'Deep fibular nerve', '腓深神经', NERVE, 'start', 14, to=along(d2, 0.5))
        label(f, 1230, 760, 'Anterior tibial artery', '胫前动脉', ARTERY, 'start', 14, to=along(up(run(sa, 'Anterior tibial artery')), 0.6))
        label(f, 1230, 1120, 'First web space', '第 1 趾蹼', NERVE, 'start', 14, to=web)
        y = card(f, 1440, 190, 520, 'It supplies fibularis longus and brevis (eversion) and the skin of the lower anterolateral leg and the dorsum of the foot.', '支配腓骨长肌和腓骨短肌（外翻），以及小腿前外侧下部和足背的皮肤。', title=('Superficial fibular nerve', '腓浅神经'))
        y = card(f, 1440, y + 10, 520, 'It supplies the four anterior compartment muscles, extensor digitorum brevis and extensor hallucis brevis (dorsiflexion, toe extension). Its only skin area is the first web space.', '支配前鞘四块肌、趾短伸肌和踇短伸肌（背屈、伸趾）。它唯一的皮肤区是第 1 趾蹼。', title=('Deep fibular nerve', '腓深神经'))
        y = card(f, 1440, y + 10, 520, 'An injury at the neck of the fibula takes both branches: foot drop, weak eversion and numbness of the lateral leg and dorsum of the foot.', '腓骨颈处的损伤使两条分支都受累：足下垂、外翻无力、小腿外侧和足背麻木。', col=RED, title=('Injury at the fibular neck', '腓骨颈处损伤'))
        f.save('腓总神经及其分支')

    @fig('09')
    def tarsal_tunnel():
        f = Fig('09', 2000, 1320, 'Tarsal tunnel and the plantar nerves (right foot)', '踝管与足底神经（右足）')
        panel(f, 40, 130, 'Medial view: the tarsal tunnel', '内侧面观：踝管', 'A')
        clip_begin(f, 40, 170, 900, 700)
        sm = Stage(f, 'med', 0.0, -0.085, 490, 520, 3900)
        bones(sm)
        for m in ('flexor-hallucis-longus', 'flexor-digitorum-longus', 'tibialis-posterior'): sm.muscle(m, op=0.85)
        sm.cord('Posterior tibial artery', ARTERY, 3.6); sm.cord('Tibial nerve', NERVE, 4.4); sm.cord('Medial plantar nerve', NERVE, 3.4); sm.cord('Lateral plantar nerve', NERVE, 3.4)
        sm.shape('Flexor retinaculum of ankle', '#5b6d7a', '#9fb2bf', 1.6, op=0.45, outer=True, dash='8 5')
        f.end()
        label(f, 60, 250, 'Medial malleolus', '内踝', INK, 'start', 14, to=at(sm, 'Tibia', 0.45, 0.985))
        label(f, 60, 400, 'Flexor retinaculum (roof of the tunnel)', '屈肌支持带（踝管的顶）', '#5b6d7a', 'start', 14, to=within(sm, 'Flexor retinaculum of ankle', 0.4, 0.6))
        label(f, 700, 820, 'Calcaneus', '跟骨', INK, 'start', 14, to=at(sm, 'Calcaneus', 0.75, 0.6))
        f.bi(60, 930, 'In the tunnel, from front to back', '踝管内，从前到后', 15, INK, 'start', '700')
        for k, (col, en, zh, w) in enumerate([(COLOR['tibialis-posterior'], 'Tibialis posterior tendon', '胫骨后肌腱', 8), (COLOR['flexor-digitorum-longus'], 'Flexor digitorum longus tendon', '趾长屈肌腱', 8),
                                              (ARTERY, 'Posterior tibial artery (with veins)', '胫后动脉（伴静脉）', 4), (NERVE, 'Tibial nerve', '胫神经', 5), (COLOR['flexor-hallucis-longus'], 'Flexor hallucis longus tendon', '踇长屈肌腱', 8)]):
            f.step(74, 990 + k * 52 - 5, k + 1, col); swatch(f, 100, 990 + k * 52, col, en, zh, w)
        panel(f, 1000, 130, 'Plantar view: the two plantar nerves', '足底面观：两条足底神经', 'B')
        sp = Stage(f, 'plantar', -0.098, -0.022, 1330, 560, 3300)
        bones(sp)
        MED, LATC = '#c69014', '#8a5a14'
        for n in ('Medial plantar nerve', 'Common plantar digital branches of medial plantar nerve', 'Proper plantar digital branches of medial plantar nerve'): sp.cord(n, MED, 3.6)
        for n in ('Lateral plantar nerve', 'Common plantar digital branches of lateral plantar nerve', 'Proper plantar digital branches of lateral plantar nerve'): sp.cord(n, LATC, 3.6)
        sp.cord('Tibial nerve', NERVE, 4.4)
        label(f, 1560, 420, 'Medial plantar nerve', '足底内侧神经', MED, 'start', 14, to=along(run(sp, 'Medial plantar nerve'), 0.5))
        label(f, 1010, 520, 'Lateral plantar nerve', '足底外侧神经', LATC, 'start', 14, to=along(run(sp, 'Lateral plantar nerve'), 0.5))
        label(f, 1560, 820, 'Tibial nerve', '胫神经', NERVE, 'start', 14, to=along(run(sp, 'Tibial nerve'), 0.97))
        y = card(f, 1000, 1010, 470, 'Abductor hallucis, flexor digitorum brevis, flexor hallucis brevis, first lumbrical. Skin of the medial three and a half toes.', '踇展肌、趾短屈肌、踇短屈肌、第 1 蚓状肌。内侧三个半足趾的皮肤。', col=MED, title=('Medial plantar nerve', '足底内侧神经'))
        card(f, 1490, 1010, 470, 'All the other muscles of the sole. Skin of the lateral one and a half toes.', '足底其余全部肌肉。外侧一个半足趾的皮肤。', col=LATC, title=('Lateral plantar nerve', '足底外侧神经'))
        f.save('踝管与足底神经')

    @fig('10')
    def skin_nerves():
        f = Fig('10', 2000, 1400, 'Skin nerves of the leg and foot (right leg)', '小腿和足的皮神经（右小腿）')
        ALLM = ['gastrocnemius', 'soleus', 'tibialis-anterior', 'extensor-digitorum-longus', 'extensor-hallucis-longus', 'fibularis-longus', 'fibularis-brevis', 'fibularis-tertius', 'flexor-digitorum-longus', 'tibialis-posterior', 'flexor-hallucis-longus']
        SAPH, SFN, DFN, SUR, LSC = '#3f8f5f', '#c2573a', '#c69014', '#7a5aa6', '#2f7f8f'
        up = lambda pl: [p for p in (pl if pl[0][1] < pl[-1][1] else pl[::-1]) if 230 < p[1] < 1150]
        def limb(view, cx, fx, clipx):
            clip_begin(f, clipx, 170, 560, 1090)
            st = Stage(f, view, cx, -0.26, fx, 690, 2050)
            for m in ALLM: st.muscle(m, op=1, col='#cbbfa8', w=1.0)
            st.shape('Calcaneal tendon', '#cbbfa8', tint('#cbbfa8'), 1.0, outer=True)
            skeleton(st, w=1.1)
            return st
        panel(f, 40, 130, 'Anterior view', '前面观', 'A')
        sa = limb('ant', -0.095, 330, 40)
        sa.cord('Saphenous nerve', SAPH, 4); sa.cord('Medial crural cutaneous branches of saphenous nerve', SAPH, 3)
        for n in ('Superficial fibular nerve', 'Medial dorsal cutaneous nerve of foot', 'Intermediate dorsal cutaneous nerve of foot', 'Dorsal digital branches of superficial fibular nerve'): sa.cord(n, SFN, 4)
        sa.cord('Dorsal digital branches of deep fibular nerve', DFN, 4)
        f.end()
        label(f, 490, 600, 'Saphenous nerve', '隐神经', SAPH, 'start', 14, to=along(up(run(sa, 'Saphenous nerve')), 0.6))
        label(f, 50, 760, 'Superficial fibular nerve', '腓浅神经', SFN, 'start', 14, to=along(up(run(sa, 'Superficial fibular nerve')), 0.8))
        label(f, 470, 1140, 'Deep fibular nerve (first web space)', '腓深神经（第 1 趾蹼）', DFN, 'start', 14, to=along(up(run(sa, 'Dorsal digital branches of deep fibular nerve')), 0.6))
        l4 = at(sa, 'Tibia', 0.85, 0.985); l5 = at(sa, 'Third metatarsal bone', 0.5, 0.9)
        for p, t in ((l4, 'L4'), (l5, 'L5')): tag(f, p[0], p[1], t, BLUE, 14)
        panel(f, 660, 130, 'Posterior view', '后面观', 'B')
        sb = limb('post', 0.095, 950, 660)
        for n in ('Medial sural cutaneous nerve', 'Sural communicating branch of common fibular nerve', 'Sural nerve'): sb.cord(n, SUR, 4)
        sb.cord('Saphenous nerve', SAPH, 4, op=0.8)
        f.end()
        label(f, 680, 640, 'Saphenous nerve', '隐神经', SAPH, 'start', 14, to=along(up(run(sb, 'Saphenous nerve')), 0.6))
        label(f, 1050, 420, 'Sural communicating branch', '腓肠交通支', SUR, 'start', 14, to=along(up(run(sb, 'Sural communicating branch of common fibular nerve')), 0.5))
        label(f, 1050, 300, 'Medial sural cutaneous nerve', '腓肠内侧皮神经', SUR, 'start', 14, to=along(up(run(sb, 'Medial sural cutaneous nerve')), 0.25))
        label(f, 1050, 900, 'Sural nerve', '腓肠神经', SUR, 'start', 14, to=along(up(run(sb, 'Sural nerve')), 0.5))
        s1 = at(sb, 'Calcaneus', 0.85, 0.6); tag(f, s1[0], s1[1], 'S1', BLUE, 14)
        rows = [(SAPH, 'Saphenous nerve (femoral nerve)', '隐神经（股神经）', 'anteromedial leg, medial border of the foot', '小腿前内侧、足内侧缘'),
                (LSC, 'Lateral sural cutaneous nerve (common fibular nerve; not drawn)', '腓肠外侧皮神经（腓总神经；图中未画）', 'upper lateral leg', '小腿外侧上部'),
                (SFN, 'Superficial fibular nerve', '腓浅神经', 'lower anterolateral leg, dorsum of the foot', '小腿前外侧下部、足背'),
                (DFN, 'Deep fibular nerve', '腓深神经', 'first web space', '第 1 趾蹼'),
                (SUR, 'Sural nerve (tibial + common fibular)', '腓肠神经（胫神经 + 腓总神经）', 'posterolateral leg, lateral border of the foot', '小腿后外侧、足外侧缘'),
                (NERVE, 'Tibial nerve: medial calcaneal branches, plantar nerves (not drawn)', '胫神经：跟内侧支、足底神经（图中未画）', 'heel and sole', '足跟和足底')]
        y = 200
        for col, en, zh, aen, azh in rows:
            f.circle(1300, y - 5, 9, col); label(f, 1322, y, en, zh, col, 'start', 14)
            f.bi(1322, y + 40, 'Skin: ' + aen, '皮肤：' + azh, 13, INK, 'start', '400'); y += 112
        tag(f, 1302, y + 10, 'L4', BLUE, 14)
        label(f, 1326, y + 4, 'Dermatome test points', '皮节检查点', BLUE, 'start', 14)
        note(f, 1326, y + 50, ['L4: medial malleolus', 'L5: dorsum of the foot at the third metatarsophalangeal joint', 'S1: lateral side of the heel'], ['L4：内踝', 'L5：足背第 3 跖趾关节处', 'S1：足跟外侧'], INK, 13)
        f.save('小腿和足的皮神经分布')
