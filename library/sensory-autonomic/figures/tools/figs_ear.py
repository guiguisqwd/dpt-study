"""Figures 03-04: the three parts of the ear with the two middle-ear muscles; the membranous labyrinth and its receptors."""
from sensfig import *  # noqa: F401,F403

AIR, ENDO = '#fffdf8', '#7fb3c8'


def register(fig):

    @fig('03')
    def ear():
        f = Fig('03', 1750, 1230, 'Right ear in coronal section: external, middle and inner ear', '右耳冠状切面：外耳、中耳和内耳')
        C = COLOR
        shape(f, [(560, 300), (900, 230), (1300, 250), (1560, 380), (1580, 640), (1380, 860), (1000, 900), (700, 840), (560, 700)], '#b7ab95', '#f1e9d8', 1.6)
        # auricle
        shape(f, [(318, 330), (220, 270), (140, 350), (118, 520), (160, 700), (250, 800), (318, 760), (300, 650), (322, 600), (322, 510), (300, 440)], SKIN, SKIN_F, 2)
        f.path(curve([(290, 350), (215, 320), (170, 390), (160, 520), (190, 640)]), SKIN, 1.6)
        # external acoustic meatus
        up = [(320, 512), (450, 488), (600, 520), (772, 498)]; lo = [(796, 626), (600, 604), (450, 572), (320, 598)]
        f.raw(f'<path d="{line(up + lo)}Z" fill="{AIR}" stroke="none"/>')
        f.path(curve(up), BONE_E, 2); f.path(curve(list(reversed(lo))), BONE_E, 2)
        f.raw(f'<path d="{curve(up[:2] + [(480, 492)])}" fill="none" stroke="#7aa7c7" stroke-width="9" opacity=".7"/><path d="{curve([(320, 598), (450, 572), (480, 576)])}" fill="none" stroke="#7aa7c7" stroke-width="9" opacity=".7"/>')
        # middle ear cavity and auditory tube
        shape(f, [(790, 430), (850, 392), (930, 400), (962, 470), (964, 640), (930, 700), (840, 690), (800, 650)], BONE_E, AIR, 1.8)
        f.raw(f'<path d="{line([(918, 690), (1150, 930), (1196, 906), (958, 650)])}Z" fill="{AIR}" stroke="{BONE_E}" stroke-width="1.6"/>')
        f.path(line([(772, 498), (796, 626)]), '#b9584f', 6, rough=False)
        # inner ear
        for pts in ([(985, 500), (960, 330), (1060, 290), (1090, 420), (1040, 500)], [(1040, 500), (1100, 360), (1200, 380), (1180, 480), (1080, 520)], [(1000, 500), (1020, 410), (1150, 430), (1150, 500), (1060, 520)]):
            f.raw(f'<path d="{curve(pts)}" fill="none" stroke="{shade(ENDO)}" stroke-width="15" stroke-linecap="round"/><path d="{curve(pts)}" fill="none" stroke="{FLUID}" stroke-width="10" stroke-linecap="round"/>')
        shape(f, [(975, 500), (1040, 480), (1095, 520), (1090, 590), (1030, 620), (975, 590)], shade(ENDO), FLUID, 2)
        sp = [(1170 + (8 + 4.6 * t) * math.cos(t * 0.9 + 2.2), 668 + (8 + 4.6 * t) * math.sin(t * 0.9 + 2.2) * 0.85) for t in range(0, 19)]
        f.raw(f'<path d="{curve(sp + [(1075, 600)])}" fill="none" stroke="{shade(ENDO)}" stroke-width="17" stroke-linecap="round"/><path d="{curve(sp + [(1075, 600)])}" fill="none" stroke="{FLUID}" stroke-width="12" stroke-linecap="round"/>')
        f.raw(f'<ellipse cx="966" cy="536" rx="6" ry="20" fill="#fff" stroke="{BONE_E}" stroke-width="1.6"/><ellipse cx="968" cy="606" rx="6" ry="13" fill="#fff" stroke="{BONE_E}" stroke-width="1.6"/>')
        # internal acoustic meatus and nerves
        f.raw(f'<path d="{line([(1130, 520), (1500, 440), (1520, 520), (1150, 610)])}Z" fill="#faf5ea" stroke="{BONE_E}" stroke-width="1.4"/>')
        cord(f, [(1090, 540), (1250, 520), (1560, 450)], NERVE, 14); cord(f, [(1172, 668), (1240, 590), (1320, 512)], NERVE, 8)
        # muscles
        band(f, [(1120, 850), (1020, 750), (950, 672)], C['tensor-tympani'], 16)
        f.raw(f'<path d="{line([(950, 672), (905, 610), (818, 520)])}" fill="none" stroke="{shade(C["tensor-tympani"])}" stroke-width="4" stroke-linecap="round"/>')
        shape(f, [(930, 452), (958, 462), (956, 500), (930, 492)], BONE_E, '#e6dcc6', 1.4)
        band(f, [(934, 486), (910, 520)], C['stapedius'], 9)
        # ossicles
        f.raw(f'<path d="M828,456 L792,562" stroke="{BONE_E}" stroke-width="9" stroke-linecap="round"/><path d="M828,456 L792,562" stroke="{BONE}" stroke-width="5.5" stroke-linecap="round"/><circle cx="830" cy="452" r="16" fill="{BONE}" stroke="{BONE_E}" stroke-width="1.8"/>')
        shape(f, [(850, 436), (884, 440), (888, 468), (860, 474)], BONE_E, BONE, 1.8)
        f.raw(f'<path d="M878,468 L896,532" stroke="{BONE_E}" stroke-width="8" stroke-linecap="round"/><path d="M878,468 L896,532" stroke="{BONE}" stroke-width="4.5" stroke-linecap="round"/>')
        f.raw(f'<path d="M898,534 L958,522 L958,550 Z" fill="{BONE}" stroke="{BONE_E}" stroke-width="2.4" stroke-linejoin="round"/>')
        oi_mark(f, (1090, 822), (826, 528), dash=False); tag(f, 1010, 742, 'TT', C['tensor-tympani'])
        oi_mark(f, (944, 474), (906, 526), dash=False)
        # region brackets
        for x0, x1, en, zh in [(110, 770, 'External ear', '外耳'), (790, 962, 'Middle ear', '中耳'), (975, 1560, 'Inner ear, in the petrous part of the temporal bone', '内耳，位于颞骨岩部')]:
            f.raw(f'<path d="M{x0},196 l0,-12 L{x1},184 l0,12" fill="none" stroke="{INK}" stroke-width="1.6"/>'); f.bi((x0 + x1) / 2, 150, en, zh, 15, INK, 'middle', '700')
            TEXTS.setdefault('03', []).append((en, zh))
        column(f, 40, 880, 80, [
            ('Auricle', '耳廓', (200, 700)),
        ], 'start', 14)
        column(f, 330, 720, 80, [
            ('External acoustic meatus (outer third cartilage, inner two thirds bone)', '外耳道（外三分之一软骨，内三分之二骨）', (520, 590)),
            ('Tympanic membrane', '鼓膜', (790, 600)),
        ], 'start', 14)
        column(f, 600, 250, 0, [('Malleus', '锤骨', (826, 440))], 'start', 14)
        column(f, 720, 330, 0, [('Incus', '砧骨', (866, 448))], 'start', 14)
        label(f, 560, 400, 'Stapes, in the oval window', '镫骨，嵌在前庭窗', INK, 'start', 14, to=(930, 536))
        label(f, 1130, 250, 'Semicircular canals', '半规管', INK, 'start', 14, to=(1100, 362))
        label(f, 1380, 300, 'Vestibule', '前庭', INK, 'start', 14, to=(1060, 548))
        column(f, 1330, 650, 82, [
            ('Internal acoustic meatus', '内耳道', (1420, 530)),
            ('Vestibulocochlear nerve (CN VIII)', '前庭蜗神经（CN VIII）', (1480, 474), shade(NERVE)),
            ('Cochlea', '耳蜗', (1230, 720)),
            ('Round window', '蜗窗', (970, 608)),
            ('Auditory tube, to the nasopharynx', '咽鼓管，通向鼻咽部', (1150, 900)),
        ], 'start', 14)
        label(f, 760, 960, 'Pyramidal eminence', '锥隆起', INK, 'start', 14, to=(950, 480))
        legend_oi(f, 40, 1010, [('stapedius', 'pyramidal eminence of the tympanic cavity', '鼓室的锥隆起', 'neck of the stapes', '镫骨颈')])
        legend_oi(f, 620, 1010, [('tensor-tympani', 'auditory tube, greater wing of the sphenoid bone and its own bony canal', '咽鼓管、蝶骨大翼和它自己的骨管', 'handle of the malleus', '锤骨柄')])
        key_oi(f, 1330, 1100)
        f.save('外耳中耳与内耳')

    @fig('04')
    def labyrinth():
        f = Fig('04', 1750, 1180, 'Membranous labyrinth of the right ear and its receptors, lateral view', '右耳膜迷路及其感受器，外侧面观')
        def duct(pts, w=18):
            f.raw(f'<path d="{curve(pts)}" fill="none" stroke="{shade(ENDO)}" stroke-width="{w}" stroke-linecap="round"/><path d="{curve(pts)}" fill="none" stroke="{FLUID}" stroke-width="{w - 5}" stroke-linecap="round"/>')
        Gg = (760, 930)
        # nerves behind
        for to in [(800, 470), (960, 505), (880, 600)]: cord(f, [(Gg[0] + 20, Gg[1] - 10), ((Gg[0] + to[0]) / 2 + 60, (Gg[1] + to[1]) / 2), to], NERVE, 4)
        for to in [(700, 650), (990, 650)]: cord(f, [(Gg[0] - 10, Gg[1] - 6), ((Gg[0] + to[0]) / 2, (Gg[1] + to[1]) / 2 + 30), to], NERVE, 4)
        cord(f, [(430, 640), (520, 860), (640, 990)], NERVE, 7)
        cord(f, [Gg, (700, 990), (640, 1040), (560, 1080)], NERVE, 10)
        f.raw(f'<ellipse cx="{Gg[0]}" cy="{Gg[1]}" rx="42" ry="24" fill="{NERVE}" stroke="{shade(NERVE)}" stroke-width="1.8"/>')
        # ducts
        duct([(800, 500), (760, 330), (900, 220), (1040, 300), (1000, 520)])       # anterior
        duct([(980, 560), (1180, 500), (1300, 640), (1200, 800), (1010, 700), (990, 620)])  # posterior
        duct([(960, 520), (1100, 430), (1260, 450), (1250, 540), (1060, 572), (990, 578)], 16)   # lateral
        for c, rx, ry in [((800, 480), 26, 34), ((965, 512), 30, 24), ((992, 648), 26, 32)]:
            f.raw(f'<ellipse cx="{c[0]}" cy="{c[1]}" rx="{rx}" ry="{ry}" fill="{FLUID}" stroke="{shade(ENDO)}" stroke-width="2.5"/><path d="M{c[0] - 12},{c[1] + 8} q12,-22 24,0" fill="#35566a" stroke="#35566a" stroke-width="2"/>')
        f.raw(f'<ellipse cx="880" cy="570" rx="120" ry="58" fill="{FLUID}" stroke="{shade(ENDO)}" stroke-width="2.5"/><path d="M820,612 q60,22 120,0" fill="none" stroke="#35566a" stroke-width="9" stroke-linecap="round"/>')
        f.raw(f'<circle cx="716" cy="660" r="50" fill="{FLUID}" stroke="{shade(ENDO)}" stroke-width="2.5"/><path d="M690,632 q-22,30 0,58" fill="none" stroke="#35566a" stroke-width="9" stroke-linecap="round"/>')
        duct([(760, 625), (790, 610)], 9)
        sp = [(430 + (14 + 9.2 * t) * math.cos(-t * 0.92 + 0.4), 640 + (14 + 9.2 * t) * math.sin(-t * 0.92 + 0.4) * 0.85) for t in range(0, 19)]
        duct(sp + [(640, 720), (690, 700)], 20)
        f.bi(1100, 610, 'Posterior', '后', 13, ZH, 'start', '600') if False else None
        f.bi(240, 230, 'Anterior', '前', 14, ZH, 'middle', '600'); arrow(f, [(320, 280), (170, 280)], GREY, 2.2)
        column(f, 40, 420, 0, [('Cochlear duct, with the organ of Corti', '蜗管，内有螺旋器', (330, 600))], 'start', 14)
        column(f, 40, 840, 84, [
            ('Saccule and its macula', '球囊及其囊斑', (690, 662)),
            ('Cochlear nerve', '蜗神经', (520, 860), shade(NERVE)),
            ('Vestibulocochlear nerve (CN VIII), to the brainstem', '前庭蜗神经（CN VIII），入脑干', (600, 1062), shade(NERVE)),
        ], 'start', 14)
        label(f, 480, 250, 'Anterior semicircular duct', '前半规管', INK, 'start', 14, to=(790, 300))
        label(f, 520, 400, 'Ampulla with its crista', '壶腹及壶腹嵴', INK, 'start', 14, to=(790, 486))
        label(f, 1090, 250, 'Lateral semicircular duct', '外半规管', INK, 'start', 14, to=(1200, 432))
        label(f, 1110, 880, 'Posterior semicircular duct', '后半规管', INK, 'start', 14, to=(1240, 760))
        label(f, 1060, 660, 'Utricle and its macula', '椭圆囊及其囊斑', INK, 'start', 14, to=(960, 606))
        label(f, 850, 1000, 'Vestibular ganglion: superior and inferior divisions', '前庭神经节：上部和下部', shade(NERVE), 'start', 14, to=(Gg[0] + 36, Gg[1] + 6))
        # insets
        x = 1400
        f.box(x, 160, 320, 300, INK); f.bi(x + 16, 190, 'Crista in an ampulla', '壶腹嵴', 15, INK, 'start', '700')
        f.raw(f'<path d="M{x + 40},400 q120,-190 240,0" fill="{FLUID}" stroke="{shade(ENDO)}" stroke-width="2.5"/><path d="M{x + 130},400 q30,-150 60,0 Z" fill="#cfe3c4" stroke="#6f9a5c" stroke-width="2" opacity=".9"/><path d="M{x + 110},400 q50,-40 100,0 Z" fill="#35566a"/>')
        for k in range(5): f.raw(f'<path d="M{x + 140 + k * 10},376 l0,-40" stroke="#35566a" stroke-width="1.6"/>')
        arrow(f, [(x + 60, 330), (x + 120, 310)], BLUE, 2.5)
        label(f, x + 16, 240, 'Cupula', '壶腹帽', '#4f7a3f', 'start', 13, to=(x + 160, 300))
        f.bi(x + 16, 432, 'Endolymph flow bends the cupula', '内淋巴流动使壶腹帽弯曲', 13, BLUE, 'start', '600')
        TEXTS.setdefault('04', []).append(('Endolymph flow bends the cupula', '内淋巴流动使壶腹帽弯曲'))
        f.box(x, 480, 320, 300, INK); f.bi(x + 16, 510, 'Macula of the utricle or saccule', '椭圆囊斑或球囊斑', 15, INK, 'start', '700')
        f.raw(f'<rect x="{x + 40}" y="700" width="240" height="26" fill="#35566a"/><rect x="{x + 40}" y="640" width="240" height="46" rx="10" fill="#cfe3c4" stroke="#6f9a5c" stroke-width="2"/>')
        for k in range(11):
            f.raw(f'<path d="M{x + 52 + k * 21},700 l0,-34" stroke="#35566a" stroke-width="1.6"/><rect x="{x + 46 + k * 21}" y="{626 + (k % 3) * 3}" width="12" height="10" fill="#f3efe4" stroke="#8d8069" stroke-width="1.2" transform="rotate({k * 17} {x + 52 + k * 21} 632)"/>')
        label(f, x + 16, 560, 'Otoconia on a gelatinous membrane', '胶状膜上的耳石', INK, 'start', 13, to=(x + 160, 628))
        f.bi(x + 16, 752, 'Gravity and linear acceleration drag it', '重力和直线加速度拖动耳石膜', 13, BLUE, 'start', '600')
        TEXTS.setdefault('04', []).append(('Gravity and linear acceleration drag it', '重力和直线加速度拖动耳石膜'))
        f.box(x, 800, 320, 330, INK); f.bi(x + 16, 830, 'Hair cell', '毛细胞', 15, INK, 'start', '700')
        f.raw(f'<path d="M{x + 120},1070 q-30,-60 0,-110 l80,0 q30,50 0,110 Z" fill="#e8dcc6" stroke="#8d8069" stroke-width="2"/>')
        for k in range(5): f.raw(f'<path d="M{x + 130 + k * 13},960 l{6},-{26 + k * 9}" stroke="#35566a" stroke-width="3" stroke-linecap="round"/>')
        f.raw(f'<path d="M{x + 196},960 l8,-84" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>')
        arrow(f, [(x + 130, 900), (x + 190, 892)], GREEN, 2.5)
        label(f, x + 222, 900, 'Kinocilium', '动纤毛', RED, 'start', 13)
        f.bi(x + 16, 1098, 'Bending toward it: more firing', '向动纤毛弯曲：放电增加', 12, GREEN, 'start', '600')
        TEXTS.setdefault('04', []).append(('Bending toward it: more firing', '向动纤毛弯曲：放电增加'))
        f.save('膜迷路与感受器')
