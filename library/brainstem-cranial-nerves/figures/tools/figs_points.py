"""Figure 15: six acupoints and the three divisions of the trigeminal nerve, on a face projected from the Z-Anatomy model."""
import os
from bsfig import (Fig, Stage, label, blob, cord, tag, note, point, skull_ant, skull_lat, OUTLINES, NERVE, INK, ZH, BONE_E, SKIN, SKIN_F, tint, shade)

GREY_E = '#9aa39c'

GRID = bool(os.environ.get('BS_GRID'))


def register(fig):
    @fig('15')
    def points():
        f = Fig('15', 1900, 1330, 'Six acupoints and the three divisions of the trigeminal nerve', '六个穴位与三叉神经的三个分支')
        st = Stage(f, 'ant', 0.0, -1.585, 760, 560, 3700); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.6, rough=False); skull_ant(st, op=.45)
        for n in ('Eyebrow.r', 'Eyebrow.l'): st.shape(n, '#8d7a66', '#cdbfae', 1.2, rough=False, outer=True)
        f.raw('<rect x="0" y="1010" width="1900" height="320" fill="#fcfaf4"/>')
        if GRID: st.grid(-0.08, 0.08, 1.48, 1.68, 0.01)
        # nerve exits on the right side of the face (left of the picture)
        ex = {'V1': L(-0.027, 1.619), 'V2': L(-0.031, 1.572), 'V3': L(-0.026, 1.512)}
        for p, fan in [(ex['V1'], [(-0.034, 1.650), (-0.026, 1.656), (-0.016, 1.650)]), (ex['V2'], [(-0.042, 1.562), (-0.032, 1.552), (-0.020, 1.556)]), (ex['V3'], [(-0.034, 1.520), (-0.022, 1.524), (-0.016, 1.506)])]:
            for q in fan: cord(f, [p, L(*q)], NERVE, 2.6)
            f.circle(*p, 7, NERVE, '#fff', 2)
        label(f, 40, 250, 'V1, ophthalmic nerve: supra-orbital nerve at the supra-orbital notch', 'V1 眼神经：眶上神经，经眶上切迹出眶', shade(NERVE, .7), 'start', 15, to=ex['V1'])
        label(f, 40, 640, 'V2, maxillary nerve: infra-orbital nerve at the infra-orbital foramen', 'V2 上颌神经：眶下神经，经眶下孔出面', shade(NERVE, .7), 'start', 15, to=ex['V2'])
        label(f, 40, 860, 'V3, mandibular nerve: mental nerve at the mental foramen', 'V3 下颌神经：颏神经，经颏孔出面', shade(NERVE, .7), 'start', 15, to=ex['V3'])
        P = {'BL2': (0.012, 1.617), 'GB14': (0.031, 1.640), 'ST2': (0.031, 1.572), 'LI20': (0.021, 1.560), 'CV24': (0.0, 1.513)}
        for code, (x, y) in P.items():
            for sx in ((-1, 1) if x else (1,)):
                point(f, *L(sx * x, y), code if sx > 0 else '', 7, dx=0)
        rows = [('GB14 Yangbai: 1 cun above the eyebrow, directly above the pupil', 'GB14 阳白：眉上 1 寸，瞳孔直上', 'GB14'), ('BL2 Cuanzhu: depression at the medial end of the eyebrow', 'BL2 攒竹：眉头凹陷中', 'BL2'),
                ('ST2 Sibai: in the infra-orbital foramen', 'ST2 四白：眶下孔处', 'ST2'), ('LI20 Yingxiang: in the nasolabial groove, level with the midpoint of the ala of the nose', 'LI20 迎香：鼻翼外缘中点旁，鼻唇沟中', 'LI20'),
                ('CV24 Chengjiang: centre of the groove between the lower lip and the chin', 'CV24 承浆：颏唇沟的正中凹陷处', 'CV24')]
        for k, (en, zh, code) in enumerate(rows):
            label(f, 1180, 200 + k * 96, en, zh, '#a3271a', 'start', 15, to=L(*P[code]), dot=False)
        # inset: under the chin from the right side, for CV23
        f.box(1180, 690, 660, 320, GREY_E, '#fffdf7')
        s2 = Stage(f, 'lat', 0.055, -1.535, 1540, 850, 2700); L2 = s2.L
        s2.bone('Mandible|right', 1.5, .9, outer=True); s2.bone('Hyoid bone|right', 1.5, outer=True)
        f.path('M' + ' L'.join('%.1f,%.1f' % L2(*q) for q in [(0.098, 1.536), (0.108, 1.522), (0.104, 1.512), (0.110, 1.502), (0.100, 1.493), (0.070, 1.497), (0.050, 1.501), (0.046, 1.490), (0.050, 1.480)]), SKIN, 3, rough=False)
        point(f, *L2(0.049, 1.503), 'CV23', 7, dx=-34, dy=-10); point(f, *L2(0.105, 1.512), 'CV24', 7, dx=40, dy=6)
        label(f, 1180, 650, 'CV23 Lianquan: on the midline, above the hyoid bone', 'CV23 廉泉：前正中线上，舌骨上缘凹陷中', '#a3271a', 'start', 15)
        label(f, 1210, 940, 'Hyoid bone', '舌骨', INK, 'start', 14, to=L2(0.028, 1.500))
        label(f, 1700, 760, 'Mandible', '下颌骨', INK, 'start', 14, to=L2(0.075, 1.530))
        note(f, 40, 1090, ['Front view; the skull is projected from the Z-Anatomy 3D model and the skin outline is schematic. Nerve exits are drawn on the right side of the face only. The inset shows the chin and upper neck from the right side.',
                           'Point positions are placed by eye from the standard descriptions; they are for learning the anatomy and do not show needle depth or direction.'],
             ['正面观；颅骨由 Z-Anatomy 3D 模型投影得到，皮肤轮廓为示意。神经出面部位只画在右侧面部。小图为颏部和颈上部的右侧面观。', '穴位位置按标准定位文字目测标出，仅用于学习解剖，不表示进针深度或方向。'])
        f.save('面部穴位与三叉神经分支')
