"""Figures 05-07: the eight test muscles with origin and insertion.
These figures are re-embedded in the muscle cards, so they contain no id attributes (no clip paths, no arrow markers)."""
import os
from bsfig import (Fig, Stage, label, blob, curve, cord, tag, note, area, oi, legend_oi, key_oi, strip, skull_lat, COLOR, CONTENT, NERVE, INK, ZH,
                   BONE, BONE_E, SKIN, SKIN_F, ORIGIN_C, INSERT_C, tint, shade)

GRID = bool(os.environ.get('BS_GRID'))
M = {m['id']: m for m in CONTENT.get('muscles', [])}


def row(mid):
    m = M[mid]
    return (mid, m['origin']['en'], m['origin']['zh'], m['insertion']['en'], m['insertion']['zh'])


def dashed(f, pts):
    d = 'M' + ' L'.join('%.1f,%.1f' % p for p in pts)
    f.raw(f'<path d="{d}" stroke="#324c44" stroke-width="1.6" stroke-dasharray="7 5" fill="none"/>')


def register(fig):
    @fig('05')
    def orbit():
        f = Fig('05', 1900, 1420, 'Three muscles of the orbit: origin and insertion', '眼眶的三块肌肉：起点与止点')
        LP, SO, LR = COLOR['levator-palpebrae-superioris'], COLOR['superior-oblique'], COLOR['lateral-rectus']
        # ---- panel A: right orbit from above (front is up, nose is to the left)
        f.bi(500, 120, 'Right orbit from above', '右眼眶上面观', 18, INK, 'middle', '700')
        f.path('M330,250 L352,742 L404,760 L742,330', BONE_E, 5, '#f8f0e0')
        f.circle(520, 330, 112, '#fdfbf6', BONE_E, 2.2)
        f.raw(f'<path d="M448,244 Q520,196 592,244" fill="none" stroke="{BONE_E}" stroke-width="2"/>')  # cornea
        cord(f, [(378, 726), (420, 560), (488, 438)], '#d9c27a', 13)  # optic nerve
        strip(f, [(398, 716), (500, 590), (610, 440), (636, 330), (622, 286)], LR, 26, .8)
        strip(f, [(356, 712), (348, 500), (344, 290)], SO, 20, .8)
        f.path('M344,290 L346,236 L520,372', SO, 5, rough=False)
        f.circle(346, 236, 9, '#fff', SO, 3)
        f.path(blob([(372, 716), (392, 716), (470, 480), (612, 236), (590, 206), (450, 206), (428, 236), (410, 470)], .3), LP, 1.6, tint(LP), op=.6)
        f.raw(f'<ellipse cx="380" cy="728" rx="22" ry="13" fill="none" stroke="{INK}" stroke-width="2.2"/>')
        area(f, [(374, 706), (390, 706)], ORIGIN_C); area(f, [(452, 214), (588, 214)], INSERT_C); dashed(f, [(382, 706), (520, 214)])
        area(f, [(356, 712)], ORIGIN_C); area(f, [(520, 372)], INSERT_C); dashed(f, [(356, 712), (346, 236), (520, 372)])
        area(f, [(400, 716)], ORIGIN_C); area(f, [(622, 290)], INSERT_C); dashed(f, [(400, 716), (622, 290)])
        tag(f, 520, 250, 'LP', LP, 14); tag(f, 322, 470, 'SO', SO, 14); tag(f, 596, 520, 'LR', LR, 14)
        label(f, 150, 250, 'Trochlea (pulley)', '滑车', INK, 'start', 15, to=(338, 236))
        label(f, 110, 600, 'Medial wall of the orbit', '眶内侧壁', INK, 'start', 15, to=(342, 560))
        label(f, 150, 800, 'Common tendinous ring', '总腱环', INK, 'start', 15, to=(362, 736))
        label(f, 700, 640, 'Optic nerve (CN II)', '视神经（CN II）', INK, 'start', 15, to=(440, 520))
        label(f, 760, 440, 'Lateral wall of the orbit', '眶外侧壁', INK, 'start', 15, to=(660, 436))
        label(f, 700, 190, 'Eyeball', '眼球', INK, 'start', 15, to=(600, 290), dot=False)
        # ---- panel B: right orbit from the side (front is to the right)
        f.bi(1400, 120, 'Right orbit from the right side', '右眼眶外侧面观', 18, INK, 'middle', '700')
        f.path('M1050,470 Q1300,250 1640,270', BONE_E, 5); f.path('M1050,520 Q1320,640 1620,640', BONE_E, 5)
        f.circle(1500, 450, 112, '#fdfbf6', BONE_E, 2.2)
        f.raw(f'<path d="M1590,384 Q1636,450 1590,516" fill="none" stroke="{BONE_E}" stroke-width="2"/>')
        cord(f, [(1066, 500), (1230, 478), (1390, 460)], '#d9c27a', 13)
        strip(f, [(1066, 494), (1250, 470), (1420, 450), (1530, 446)], LR, 26, .8)
        f.path(blob([(1060, 470), (1066, 486), (1300, 372), (1470, 322), (1590, 340), (1640, 402), (1652, 392), (1606, 318), (1476, 296), (1290, 346)], .35), LP, 1.6, tint(LP), op=.75)
        f.path('M1612,344 Q1660,392 1650,446', SKIN, 9, rough=False)  # upper eyelid with tarsus
        f.path('M1622,362 Q1652,400 1648,440', '#8d7a66', 3, rough=False)
        f.path('M1640,470 Q1650,520 1604,560', SKIN, 9, rough=False)
        f.raw(f'<ellipse cx="1062" cy="494" rx="13" ry="26" fill="none" stroke="{INK}" stroke-width="2.2"/>')
        area(f, [(1062, 474)], ORIGIN_C); area(f, [(1630, 372), (1650, 420)], INSERT_C); dashed(f, [(1062, 474), (1640, 396)])
        area(f, [(1064, 500)], ORIGIN_C); area(f, [(1530, 446)], INSERT_C); dashed(f, [(1064, 500), (1530, 446)])
        tag(f, 1380, 330, 'LP', LP, 14); tag(f, 1300, 480, 'LR', LR, 14)
        label(f, 1570, 215, 'Upper eyelid with the superior tarsus', '上睑和上睑板', INK, 'start', 15, to=(1650, 400))
        label(f, 1040, 300, 'Roof of the orbit', '眶上壁', INK, 'start', 15, to=(1240, 322))
        label(f, 1010, 640, 'Apex of the orbit', '眶尖', INK, 'start', 15, to=(1058, 524))
        label(f, 1700, 560, 'Cornea', '角膜', INK, 'start', 15, to=(1614, 450))
        note(f, 1000, 730, ['Superior oblique lies on the medial wall and is hidden in this view.'], ['上斜肌贴在内侧壁上，在这个方向看不到。'])
        yy = legend_oi(f, 60, 900, [row('levator-palpebrae-superioris'), row('superior-oblique'), row('lateral-rectus')])
        key_oi(f, 60, yy + 6)
        note(f, 760, yy - 4, ['The dashed line of superior oblique bends at the trochlea, because the tendon turns there before it reaches the eyeball.'],
             ['上斜肌的虚线在滑车处转折，因为肌腱在这里转向后才到眼球。'])
        f.save('眼眶三块肌肉起点与止点')

    @fig('06')
    def face_neck():
        f = Fig('06', 1900, 1250, 'Masseter, orbicularis oculi and sternocleidomastoid: origin and insertion', '咬肌、眼轮匝肌和胸锁乳突肌：起点与止点')
        st = Stage(f, 'lat', 0.0, -1.545, 520, 590, 2700); L = st.L
        st.shape('skin', SKIN, SKIN_F, 1.6, rough=False)
        skull_lat(st, hyoid=True)
        st.muscle('sternocleidomastoid'); st.muscle('masseter'); st.muscle('orbicularis-oculi', op=.8)
        if GRID: st.grid(-0.10, 0.12, 1.38, 1.70, 0.02)
        # origin and insertion areas
        area(f, [L(0.058, 1.572), (L(0.030, 1.570))], ORIGIN_C); area(f, [L(0.022, 1.512), L(0.040, 1.508)], INSERT_C); dashed(f, [L(0.044, 1.571), L(0.030, 1.510)])
        area(f, [L(0.086, 1.600), L(0.086, 1.585)], ORIGIN_C); area(f, [L(0.060, 1.604), L(0.052, 1.590)], INSERT_C); dashed(f, [L(0.086, 1.592), L(0.054, 1.596)])
        area(f, [L(0.052, 1.386), L(0.030, 1.384)], ORIGIN_C); area(f, [L(-0.020, 1.566), L(-0.046, 1.572)], INSERT_C); dashed(f, [L(0.040, 1.385), L(-0.030, 1.568)])
        tag(f, *L(0.040, 1.540), 'Ma', COLOR['masseter'], 14); tag(f, *L(0.070, 1.612), 'OO', COLOR['orbicularis-oculi'], 14); tag(f, *L(0.008, 1.470), 'SCM', COLOR['sternocleidomastoid'], 16)
        label(f, 870, 250, 'Zygomatic arch', '颧弓', INK, 'start', 15, to=L(0.030, 1.574))
        label(f, 870, 330, 'Medial palpebral ligament and the medial rim of the orbit', '睑内侧韧带和眶内侧缘', INK, 'start', 15, to=L(0.088, 1.594))
        label(f, 870, 420, 'Mastoid process', '乳突', INK, 'start', 15, to=L(-0.018, 1.562))
        label(f, 870, 500, 'Ramus and angle of the mandible', '下颌支和下颌角', INK, 'start', 15, to=L(0.026, 1.518))
        label(f, 870, 580, 'Lower end of sternocleidomastoid, toward the sternum and clavicle (not drawn)', '胸锁乳突肌下端，走向胸骨和锁骨（未画出）', INK, 'start', 15, to=L(0.046, 1.392))
        yy = legend_oi(f, 870, 720, [row('masseter'), row('orbicularis-oculi'), row('sternocleidomastoid')])
        key_oi(f, 870, yy + 10)
        note(f, 60, 1120, ['Right side. The skull, masseter, orbicularis oculi and sternocleidomastoid are projected from the Z-Anatomy 3D model; the skin outline is schematic.'],
             ['右侧面观。颅骨、咬肌、眼轮匝肌和胸锁乳突肌由 Z-Anatomy 3D 模型投影得到；皮肤轮廓为示意。'])
        f.save('咬肌眼轮匝肌与胸锁乳突肌起点与止点')

    @fig('07')
    def throat():
        f = Fig('07', 1900, 1290, 'Stylopharyngeus and genioglossus: origin and insertion', '茎突咽肌和颏舌肌：起点与止点')
        SP, GG = COLOR['stylopharyngeus'], COLOR['genioglossus']
        st = Stage(f, 'lat', 0.03, -1.525, 470, 590, 5600); L = st.L
        f.path(blob([L(-0.030, 1.590), L(0.020, 1.590), L(0.024, 1.572), L(0.006, 1.566), L(0.003, 1.546), L(-0.001, 1.547), L(-0.004, 1.564), L(-0.028, 1.566)], .3), BONE_E, 1.6, BONE)  # skull base with the styloid process
        f.path(blob([L(-0.004, 1.566), L(0.022, 1.562), L(0.020, 1.535), L(0.012, 1.505), L(0.016, 1.470), L(-0.002, 1.462), L(-0.004, 1.500), L(-0.008, 1.540)], .35), '#b58f8a', 1.4, '#f7e9e4', dash='6 4', op=.9)
        st.bone('Mandible|right', 1.5, .8, outer=True)
        st.bone('Hyoid bone|right', 1.5, outer=True); st.bone('Thyroid cartilage', 1.5, .9, fill='#e9eef0', outer=True)
        st.shape('Tongue', '#b9837a', '#f3d9d2', 1.6, outer=True)
        f.path(blob([L(0.071, 1.497), L(0.084, 1.499), L(0.086, 1.512), L(0.080, 1.524), L(0.072, 1.520), L(0.069, 1.508)], .4), BONE_E, 2.6, '#efe2c6')  # symphysis, cut
        gg = [L(0.070, 1.509), L(0.074, 1.531), L(0.060, 1.538), L(0.044, 1.538), L(0.030, 1.530), L(0.026, 1.516), L(0.036, 1.505)]
        f.path(blob(gg, .25), GG, 1.6, tint(GG), op=.8)
        for q in [L(0.073, 1.529), L(0.062, 1.536), L(0.050, 1.537), L(0.038, 1.534), L(0.029, 1.524), L(0.030, 1.511), L(0.037, 1.506)]:
            p0 = L(0.070, 1.509); f.raw(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} L{q[0]:.1f},{q[1]:.1f}" stroke="{GG}" stroke-width="1.1" opacity=".7" fill="none"/>')
        strip(f, [L(-0.002, 1.561), L(0.004, 1.535), L(0.010, 1.508), L(0.006, 1.486)], SP, 13, .8)
        if GRID: st.grid(-0.03, 0.11, 1.45, 1.60, 0.01)
        area(f, [L(0.070, 1.509)], ORIGIN_C); area(f, [L(0.072, 1.533), L(0.050, 1.540), L(0.030, 1.531), L(0.027, 1.516)], INSERT_C); area(f, [L(0.036, 1.5045)], INSERT_C)
        dashed(f, [L(0.070, 1.509), L(0.046, 1.539)]); dashed(f, [L(0.070, 1.509), L(0.036, 1.5045)])
        area(f, [L(-0.002, 1.561)], ORIGIN_C); area(f, [L(0.011, 1.510), L(0.006, 1.486)], INSERT_C); dashed(f, [L(-0.002, 1.561), L(0.008, 1.498)])
        tag(f, *L(0.052, 1.524), 'GG', GG, 15); tag(f, *L(-0.006, 1.530), 'SP', SP, 15)
        X = 900
        label(f, X, 200, 'Styloid process of the temporal bone (skull base drawn by hand)', '颞骨茎突（颅底为手绘）', INK, 'start', 15, to=L(0.001, 1.553))
        label(f, X, 280, 'Wall of the pharynx (dashed outline)', '咽壁（虚线轮廓）', INK, 'start', 15, to=L(0.018, 1.548))
        label(f, X, 360, 'Tongue', '舌', INK, 'start', 15, to=L(0.066, 1.538))
        label(f, X, 440, 'Mandible, cut at the midline of the chin; the superior mental spine is on its inner surface', '下颌骨（颏部正中切面）；上颏棘在其内面', INK, 'start', 15, to=L(0.078, 1.512))
        label(f, X, 520, 'Body of the hyoid bone', '舌骨体', INK, 'start', 15, to=L(0.034, 1.498))
        label(f, X, 600, 'Posterior border of the thyroid cartilage', '甲状软骨后缘', INK, 'start', 15, to=L(0.003, 1.478))
        yy = legend_oi(f, X, 740, [row('stylopharyngeus'), row('genioglossus')])
        key_oi(f, X, yy + 10)
        note(f, 60, 1150, ['Right side. The mandible, hyoid bone, tongue and thyroid cartilage are projected from the Z-Anatomy 3D model; the two muscles, the skull base, the cut through the chin and the pharynx are drawn by hand.',
                           'Stylopharyngeus runs down between the superior and middle constrictors; genioglossus fans back from the chin into the whole tongue.'],
             ['右侧面观。下颌骨、舌骨、舌和甲状软骨由 Z-Anatomy 3D 模型投影得到；两块肌肉、颅底、颏部切面和咽为手绘。', '茎突咽肌在咽上缩肌和咽中缩肌之间下行；颏舌肌自颏部向后呈扇形进入整个舌体。'])
        f.save('茎突咽肌与颏舌肌起点与止点')
