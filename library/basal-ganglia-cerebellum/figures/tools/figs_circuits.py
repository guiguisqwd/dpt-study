"""Figures 07-09 and 11: circuit diagrams (cerebellar cortex, basal ganglia pathways, the crossed cerebellar loop, disease states)."""
from bgcfig import *

PK = '#b94334'  # Purkinje cell: the inhibitory output neuron of the cortex


def seg(f, pts, col, w=3, dash=None, arrow=False):
    d = curve(pts)
    if arrow: f.arrow(d, col, w, dash=dash)
    else: f.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def cell(f, x, y, r, col, fill=None): f.circle(x, y, r, fill or tint(col, 0.45), col, 2)


def register(fig):
    @fig('07')
    def f07():
        f = Fig('07', 1180, 980, 'Cerebellar cortex: one circuit repeated everywhere', '小脑皮质：到处重复的同一个回路')
        X0, X1 = 300, 900
        bands = [(130, 330, '#f4efe2'), (330, 400, '#efe2d6'), (400, 560, '#ece6d4'), (560, 700, '#fbf8f0')]
        for y0, y1, col in bands: f.raw(f'<rect x="{X0}" y="{y0}" width="{X1 - X0}" height="{y1 - y0}" fill="{col}" stroke="{BRAIN_E}" stroke-width="1"/>')
        # parallel fibers and granule cells
        for y in (190, 250, 295): seg(f, [(X0 + 20, y), (X1 - 20, y)], EXC, 2.2)
        for gx, gy, top in ((740, 490, 190), (400, 505, 250)):
            seg(f, [(gx, gy - 9), (gx, top)], EXC, 2.2); cell(f, gx, gy, 9, EXC)
        for gx, gy in ((700, 520), (770, 530), (440, 530), (365, 535)): cell(f, gx, gy, 7, EXC)
        # Purkinje cell with a fan of dendrites
        px, py = 560, 366
        for k, (dx, top) in enumerate(((-95, 200), (-62, 160), (-30, 150), (0, 145), (30, 150), (62, 160), (95, 200))):
            seg(f, [(px, py - 22), (px + dx * 0.45, py - 90), (px + dx, top)], PK, 2.4)
            seg(f, [(px + dx * 0.45, py - 90), (px + dx * 0.9 + 14, top + 46)], PK, 1.6)
        f.path(blob(ell(px, py, 21, 26, 10)), PK, 2, tint(PK, 0.55), rough=False)
        link(f, (px, py + 27), (575, 714), 'inh', 3.4)
        # climbing fiber from the inferior olive
        seg(f, [(410, 838), (430, 700), (500, 480), (540, 400), (536, 330), (548, 250)], '#1f5f3a', 3.4, arrow=True)
        link(f, (418, 790), (492, 752), 'exc', 2.4)
        # mossy fiber
        seg(f, [(760, 838), (762, 700), (752, 560), (743, 506)], EXC, 3.4, arrow=True)
        link(f, (762, 790), (672, 752), 'exc', 2.4)
        # interneurons
        cell(f, 690, 218, 8, GREY); cell(f, 655, 312, 8, GREY); cell(f, 640, 462, 10, GREY)
        # nodes
        node(f, 580, 742, 180, 48, 'Deep cerebellar nucleus', '小脑深部核', 'dentate')
        node(f, 400, 866, 170, 48, 'Inferior olive', '下橄榄核', '#1f5f3a')
        node(f, 780, 866, 250, 48, 'Pons, spinal cord, vestibular nuclei', '脑桥、脊髓、前庭神经核', EXC, size=12)
        link(f, (580, 767), (580, 850), 'exc', 3.4)
        tag(f, 592, 905, 'Output of the cerebellum', '小脑的输出', C['dentate'], 'middle')
        L, R = 40, 930
        label(f, L, 200, 'Molecular layer', '分子层', INK, to=(X0 + 6, 230))
        label(f, L, 345, 'Purkinje cell layer', '浦肯野细胞层', INK, to=(X0 + 6, 365))
        label(f, L, 470, 'Granule cell layer', '颗粒细胞层', INK, to=(X0 + 6, 480))
        label(f, L, 560, 'White matter', '白质', INK, to=(X0 + 6, 630))
        label(f, L, 660, 'Climbing fiber: one per Purkinje cell', '攀缘纤维：每个浦肯野细胞只有一条', '#1f5f3a', to=(432, 690))
        label(f, R, 180, 'Parallel fibers', '平行纤维', EXC, to=(X1 - 22, 190))
        label(f, R, 245, 'Stellate cell', '星状细胞', ZH, to=(690, 218))
        label(f, R, 310, 'Basket cell', '篮状细胞', ZH, to=(655, 312))
        label(f, R, 375, 'Purkinje cell (inhibitory)', '浦肯野细胞（抑制性）', PK, to=(px + 20, py))
        label(f, R, 440, 'Golgi cell', '高尔基细胞', ZH, to=(640, 462))
        label(f, R, 505, 'Granule cell', '颗粒细胞', EXC, to=(749, 490))
        label(f, R, 620, 'Mossy fiber', '苔藓纤维', EXC, to=(761, 650))
        legend(f, 40, 790, [(EXC, 'Excitatory', '兴奋性', 'exc'), (INH, 'Inhibitory', '抑制性', 'inh')], gap=46)
        f.save('小脑皮质回路')

    @fig('08')
    def f08():
        f = Fig('08', 1180, 990, 'Basal ganglia circuit: direct, indirect and hyperdirect pathways', '基底节回路：直接、间接和超直接通路')
        f.box(235, 262, 550, 96, GREY, '#f7f3ea', dash='6 5')
        tag(f, 780, 234, 'Striatum', '纹状体', ZH, 'end')
        node(f, 560, 150, 420, 50, 'Cerebral cortex', '大脑皮质', 'cortex')
        node(f, 360, 310, 200, 50, 'D2 neurons', 'D2 型神经元', 'putamen')
        node(f, 660, 310, 200, 50, 'D1 neurons', 'D1 型神经元', 'caudate')
        node(f, 360, 470, 170, 50, 'GPe', '苍白球外侧部', 'gpe')
        node(f, 360, 640, 200, 50, 'STN', '底丘脑核', 'stn')
        node(f, 660, 640, 220, 50, 'GPi / SNr', '苍白球内侧部 / 黑质网状部', 'gpi', size=12)
        node(f, 960, 400, 190, 50, 'Thalamus (VA, VL)', '丘脑（腹前核、腹外侧核）', 'thalamus', size=12)
        node(f, 545, 455, 130, 46, 'SNc', '黑质致密部', 'sn')
        link(f, (430, 177), (372, 283), 'exc'); link(f, (640, 177), (658, 283), 'exc')
        link(f, (660, 337), (660, 612), 'inh', 4)
        link(f, (360, 337), (360, 443), 'inh'); link(f, (360, 497), (360, 612), 'inh')
        link(f, (462, 640), (547, 640), 'exc')
        link(f, (770, 628), (935, 428), 'inh', 4)
        link(f, (960, 373), (772, 163), 'exc', 4)
        link(f, (352, 172), (254, 626), 'exc', 3, bend=195, dash='8 5')
        link(f, (505, 431), (420, 338), 'da'); link(f, (575, 431), (625, 338), 'da')
        tag(f, 676, 480, 'Direct', '直接通路', C['caudate'], 'start')
        tag(f, 376, 560, 'Indirect', '间接通路', C['putamen'], 'start')
        tag(f, 95, 430, 'Hyperdirect', '超直接通路', C['stn'], 'middle')
        tag(f, 545, 505, 'excites D1, inhibits D2', '兴奋 D1，抑制 D2', DA, 'middle', 12)
        legend(f, 900, 560, [(EXC, 'Excitatory (glutamate)', '兴奋性（谷氨酸）', 'exc'), (INH, 'Inhibitory (GABA)', '抑制性（GABA）', 'inh'), (DA, 'Dopamine', '多巴胺', 'da')], gap=46)
        step_cards(f, 40, 730, [
            ('Direct: cortex excites D1 neurons, they inhibit GPi/SNr, the thalamus is released. More movement.', '直接通路：皮质兴奋 D1 型神经元，它们抑制 GPi/SNr，丘脑被放开。动作增加。'),
            ('Indirect: cortex excites D2 neurons, they inhibit GPe, STN is released and excites GPi/SNr, the thalamus is inhibited more. Less movement.', '间接通路：皮质兴奋 D2 型神经元，它们抑制 GPe，STN 被放开并兴奋 GPi/SNr，丘脑受到更强的抑制。动作减少。'),
            ('Hyperdirect: cortex excites STN directly, STN excites GPi/SNr. A fast, broad brake.', '超直接通路：皮质直接兴奋 STN，STN 兴奋 GPi/SNr。快而广泛的刹车。')], w=1100)
        f.save('基底节三条通路')

    @fig('09')
    def f09():
        f = Fig('09', 1180, 1090, 'The cerebellar loop: why one hemisphere serves its own side of the body', '小脑环路：为什么一侧小脑半球管同侧身体')
        MX = 520
        f.path(f'M{MX},128 L{MX},930', GREY, 1.6, 'none', dash='4 6', rough=False)
        tag(f, MX, 950, 'Midline', '正中线', ZH, 'middle', 12)
        tag(f, 60, 135, 'LEFT side of the brain', '脑的左侧', ZH, 'start', 14)
        tag(f, 1120, 135, 'RIGHT side', '右侧', ZH, 'end', 14)
        node(f, 270, 200, 250, 50, 'Left motor cortex', '左侧运动皮质', 'cortex')
        node(f, 330, 330, 200, 50, 'VL thalamus', '丘脑腹外侧核', 'thalamus')
        node(f, 350, 440, 170, 50, 'Red nucleus', '红核', 'red')
        node(f, 330, 570, 200, 50, 'Pontine nuclei', '脑桥核', '#8a7a55')
        node(f, 760, 500, 200, 50, 'Dentate nucleus', '齿状核', 'dentate')
        node(f, 790, 640, 260, 50, 'Right cerebellar hemisphere', '右侧小脑半球', 'lateral')
        node(f, 770, 880, 300, 50, 'Right spinal cord: right arm and leg', '右侧脊髓：右侧上下肢', 'intermediate', size=12)
        G = GOLD
        seg(f, [(175, 226), (130, 330), (130, 480), (228, 562)], EXC, 3.4, arrow=True); step(f, 130, 400, 1)
        seg(f, [(432, 578), (540, 610), (656, 634)], EXC, 3.4, arrow=True); step(f, MX, 603, 2)
        link(f, (790, 613), (772, 528), 'inh', 3.4); step(f, 812, 572, 3)
        seg(f, [(658, 492), (560, 462), (438, 444)], EXC, 3.4, arrow=True)
        seg(f, [(660, 484), (560, 410), (434, 342)], EXC, 3.4, arrow=True); step(f, MX, 425, 4)
        link(f, (318, 303), (290, 228), 'exc', 3.4); step(f, 330, 262, 5)
        seg(f, [(150, 222), (62, 420), (70, 660), (250, 780), (480, 820), (628, 868)], '#8c6239', 4, arrow=True); step(f, MX, 828, 6)
        seg(f, [(900, 853), (1010, 760), (985, 680), (922, 652)], BLUE, 3, dash='8 5', arrow=True)
        tag(f, 150, 700, 'Corticospinal tract', '皮质脊髓束', '#8c6239', 'start')
        tag(f, 395, 870, 'Pyramidal decussation', '锥体交叉', '#8c6239', 'middle', 12)
        tag(f, 560, 660, 'Middle peduncle', '小脑中脚', C['intermediate'], 'middle', 12)
        tag(f, 600, 380, 'Superior peduncle', '小脑上脚', C['sca'], 'middle', 12)
        tag(f, 1150, 890, 'Posterior spinocerebellar tract', '脊髓小脑后束', BLUE, 'end', 12)
        tag(f, 1150, 925, '(does not cross)', '（不交叉）', BLUE, 'end', 12)
        note(f, 40, 1000, ['Crossings 2 and 4 link the right cerebellum with the left cortex; crossing 6 takes the command to the right side of the body.'],
             ['第 2 步和第 4 步的交叉把右侧小脑和左侧皮质连在一起；第 6 步的交叉把指令送到右侧身体。'], INK)
        f.save('小脑环路与交叉')

    @fig('11')
    def f11():
        f = Fig('11', 1180, 900, 'The circuit in three states: normal, Parkinson\'s disease, Huntington\'s disease', '回路的三种状态：正常、帕金森病、亨廷顿病')
        THIN, NORM, THICK = 1.4, 3, 5

        def mini(x0, en, zh, wt, lost=None, out_en=(), out_zh=()):
            f.box(x0, 128, 360, 600, GREY, '#fdfbf5', sw=1.2)
            TEXTS.setdefault(f.n, []).append((en, zh))
            f.bi(x0 + 180, 160, en, zh, 15, INK, 'middle', '700')
            def nd(x, y, w, txt, key, faded=False):
                col = C[key]
                f.raw(f'<rect x="{x0 + x - w / 2}" y="{y - 17}" width="{w}" height="34" rx="7" fill="{tint(col, 0.8)}" stroke="{col}" stroke-width="2"' + (' stroke-dasharray="4 3" opacity=".45"' if faded else '') + '/>')
                f.text(x0 + x, y + 5, txt, 13, col, 'middle', '700')
            def ln(a, b, kind, key):
                w = wt.get(key, NORM)
                link(f, (x0 + a[0], a[1]), (x0 + b[0], b[1]), kind, w, dash='5 4' if w == THIN else None)
            ln((120, 248), (85, 293), 'exc', 'cx'); ln((200, 248), (230, 293), 'exc', 'cx')
            ln((230, 328), (230, 492), 'inh', 'direct')
            ln((75, 328), (75, 382), 'inh', 'd2'); ln((75, 418), (75, 492), 'inh', 'gpe')
            ln((132, 510), (168, 510), 'exc', 'stn')
            ln((262, 492), (312, 420), 'inh', 'gpi')
            ln((318, 382), (262, 246), 'exc', 'thal')
            ln((140, 372), (100, 330), 'da', 'da'); ln((165, 372), (205, 330), 'da', 'da')
            nd(160, 230, 220, 'Cortex', 'cortex')
            nd(75, 310, 100, 'D2', 'putamen', lost == 'd2'); nd(230, 310, 100, 'D1', 'caudate')
            nd(75, 400, 90, 'GPe', 'gpe'); nd(152, 390, 64, 'SNc', 'sn', lost == 'snc')
            nd(75, 510, 110, 'STN', 'stn'); nd(230, 510, 120, 'GPi/SNr', 'gpi')
            nd(315, 400, 76, 'Thal.', 'thalamus')
            for k, (a, b) in enumerate(zip(out_en, out_zh)):
                TEXTS.setdefault(f.n, []).append((a, b))
                f.bi(x0 + 18, 580 + k * 46, a, b, 13, INK, 'start', '600')

        mini(40, 'Normal', '正常', {}, None, ['Direct and indirect pathways', 'are in balance.'], ['直接通路和间接通路', '保持平衡。'])
        mini(410, "Parkinson's disease", '帕金森病', {'da': THIN, 'direct': THIN, 'd2': THICK, 'gpe': THIN, 'stn': THICK, 'gpi': THICK, 'thal': THIN}, 'snc',
             ['Dopamine neurons of the SNc are lost.', 'GPi/SNr overactive, thalamus held down:', 'too little movement.'], ['黑质致密部的多巴胺神经元丢失。', 'GPi/SNr 过度活跃，丘脑被压住：', '动作过少。'])
        mini(780, "Huntington's disease", '亨廷顿病', {'d2': THIN, 'gpe': THICK, 'stn': THIN, 'gpi': THIN, 'thal': THICK}, 'd2',
             ['Indirect-pathway (D2) neurons are lost first.', 'GPi/SNr underactive, thalamus released:', 'too much movement (chorea).'], ['间接通路（D2 型）神经元先丢失。', 'GPi/SNr 活动不足，丘脑被放开：', '动作过多（舞蹈样动作）。'])
        legend(f, 40, 775, [(EXC, 'Excitatory', '兴奋性', 'exc')]); legend(f, 250, 775, [(INH, 'Inhibitory', '抑制性', 'inh')]); legend(f, 450, 775, [(DA, 'Dopamine', '多巴胺', 'da')])
        TEXTS.setdefault(f.n, []).append(('Thick line: more active. Thin dashed line: less active.', '粗线：活动增强。细虚线：活动减弱。'))
        f.bi(650, 775, 'Thick line: more active. Thin dashed line: less active.', '粗线：活动增强。细虚线：活动减弱。', 13, INK, 'start', '600')
        TEXTS.setdefault(f.n, []).append(('Thal. = thalamus', 'Thal. = 丘脑'))
        f.bi(650, 825, 'Thal. = thalamus', 'Thal. = 丘脑', 13, ZH, 'start', '400')
        f.save('回路的三种状态')
