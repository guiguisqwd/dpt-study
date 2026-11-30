"""Figures 01-02: bones of the wrist and hand; joints, ligaments and the TFCC."""
from handfig import *  # noqa: F401,F403

JOINT_C = {'druj': '#7a5aa6', 'rc': '#c2573a', 'mc': '#2f7f8f', 'cmc': '#b8862b', 'mcp': '#3f8f5f', 'ip': '#4f7fb5'}


def pt(st, name): return st.P(C(name))


def register(fig):

    @fig('01')
    def bones():
        f = Fig('01', 1900, 1290, 'Bones of the right wrist and hand, palmar and dorsal views', '右腕和手的骨：掌侧面与背侧面')
        # palmar
        f.bi(520, 120, 'Palmar view (thumb on the right)', '掌侧面观（拇指在右）', 17, INK, 'middle', '700')
        st = Stage.at(f, 'pal', 0.003, 0.05, 520, 640, 4300); L = st.L
        clip_begin(f, 240, 150, 550, 1010); skeleton(st); f.end()
        autocol(f, 50, [
            ('Distal phalanx', '远节指骨', mid(st, 'Distal phalanx of fifth finger of hand')),
            ('Middle phalanx', '中节指骨', mid(st, 'Middle phalanx of fifth finger of hand')),
            ('Proximal phalanx', '近节指骨', mid(st, 'Proximal phalanx of fifth finger of hand')),
            ('Fifth metacarpal', '第 5 掌骨', mid(st, 'Fifth metacarpal bone')),
            ('Hook of the hamate', '钩骨钩', L(-0.010, 0.006)),
            ('Hamate', '钩骨', L(-0.017, 0.001)),
            ('Pisiform', '豌豆骨', pt(st, 'Pisiform bone')),
            ('Triquetrum', '三角骨', L(-0.019, -0.011)),
            ('Lunate', '月骨', L(-0.011, -0.015)),
            ('Ulnar styloid process', '尺骨茎突', L(-0.022, -0.020)),
            ('Head of the ulna', '尺骨头', L(-0.014, -0.028)),
            ('Ulna', '尺骨', L(-0.014, -0.058))], dy=48, ymax=1150)
        autocol(f, 800, [
            ('Metacarpal heads', '掌骨头', mid(st, 'Second metacarpal bone', 0.93)),
            ('First metacarpal', '第 1 掌骨', mid(st, 'First metacarpal bone')),
            ('Trapezoid', '小多角骨', pt(st, 'Trapezoid bone')),
            ('Capitate', '头状骨', L(0.002, 0.003)),
            ('Trapezium', '大多角骨', L(0.021, 0.004)),
            ('Tubercle of the trapezium', '大多角骨结节', L(0.015, -0.002)),
            ('Tubercle of the scaphoid', '手舟骨结节', L(0.012, -0.007)),
            ('Scaphoid', '手舟骨', L(0.008, -0.014)),
            ('Radial styloid process', '桡骨茎突', L(0.024, -0.015)),
            ('Radius', '桡骨', L(0.012, -0.058))], dy=48, ymax=1150)
        # dorsal
        f.bi(1470, 120, 'Dorsal view (thumb on the left)', '背侧面观（拇指在左）', 17, INK, 'middle', '700')
        s2 = Stage.at(f, 'dor', 0.003, 0.05, 1470, 640, 4300); L2 = s2.L
        clip_begin(f, 1220, 150, 520, 1010); skeleton(s2); f.end()
        autocol(f, 1000, [
            ('Thumb: two phalanges', '拇指：两节指骨', mid(s2, 'Proximal phalanx of first finger of hand', 0.9)),
            ('First metacarpal', '第 1 掌骨', mid(s2, 'First metacarpal bone', 0.5)),
            ('Trapezium', '大多角骨', L2(0.019, 0.003)),
            ('Trapezoid', '小多角骨', s2.P(C('Trapezoid bone'))),
            ('Scaphoid', '手舟骨', L2(0.011, -0.011)),
            ('Radial styloid process', '桡骨茎突', L2(0.024, -0.015)),
            ('Dorsal tubercle of the radius', '桡骨背结节', L2(0.008, -0.024)),
            ('Radius', '桡骨', L2(0.012, -0.058))], dy=48, ymax=1150)
        autocol(f, 1745, [
            ('Third metacarpal', '第 3 掌骨', mid(s2, 'Third metacarpal bone')),
            ('Capitate', '头状骨', L2(0.0, 0.001)),
            ('Hamate', '钩骨', L2(-0.013, 0.003)),
            ('Triquetrum', '三角骨', L2(-0.019, -0.008)),
            ('Lunate', '月骨', L2(-0.010, -0.013)),
            ('Head of the ulna', '尺骨头', L2(-0.014, -0.027)),
            ('Ulna', '尺骨', L2(-0.014, -0.058))], dy=48, ymax=1150)
        note(f, 1000, 230, ['Proximal row: scaphoid, lunate,', 'triquetrum, pisiform.', 'Distal row: trapezium, trapezoid,', 'capitate, hamate.'],
             ['近侧列：手舟骨、月骨、', '三角骨、豌豆骨。', '远侧列：大多角骨、小多角骨、', '头状骨、钩骨。'], INK, 13)
        f.save('腕与手的骨掌侧面与背侧面')

    @fig('02')
    def joints():
        f = Fig('02', 1900, 1180, 'Joints of the wrist, the TFCC and the ligaments', '腕部的关节、TFCC 与韧带')
        f.bi(500, 120, 'Right wrist, palmar view (thumb on the right)', '右腕，掌侧面观（拇指在右）', 17, INK, 'middle', '700')
        st = Stage.at(f, 'pal', 0.002, -0.006, 500, 620, 10500); L = st.L
        clip_begin(f, 60, 320, 880, 570)
        skeleton(st)
        st.shape('Articular disc of distal radio-ulnar joint', TEAL, tint(TEAL, 0.3), 1.6, op=0.85, outer=True)
        def line(key, pts, w=11):
            d = curve([L(*p) for p in pts])
            f.raw(f'<path d="{d}" fill="none" stroke="{JOINT_C[key]}" stroke-width="{w}" stroke-opacity=".45" stroke-linecap="round"/>')
        line('druj', [(-0.0065, -0.040), (-0.006, -0.031), (-0.0065, -0.023)])
        line('rc', [(0.024, -0.013), (0.016, -0.018), (0.006, -0.0205), (-0.004, -0.0215), (-0.012, -0.020), (-0.021, -0.015)])
        line('mc', [(0.019, -0.008), (0.011, -0.005), (0.006, -0.010), (-0.001, -0.013), (-0.008, -0.011), (-0.013, -0.006), (-0.020, -0.003)])
        line('cmc', [(0.030, 0.006), (0.021, 0.010), (0.014, 0.008), (0.006, 0.0105), (-0.006, 0.010), (-0.013, 0.009), (-0.021, 0.004)])
        # ligaments (schematic bands)
        for a, b, col in [((0.024, -0.016), (0.019, -0.006), GREEN), ((-0.022, -0.020), (-0.021, -0.009), GREEN), ((0.004, -0.014), (-0.004, -0.014), GOLD)]:
            strip(f, [L(*a), L(*b)], col, 8, 0.7)
        strip(f, [L(0.014, -0.026), L(0.006, -0.012), L(0.001, -0.004)], RED, 8, 0.55)
        f.end()
        label(f, 70, 200, 'Carpometacarpal joints', '腕掌关节', JOINT_C['cmc'], 'start', 14, to=L(-0.013, 0.009))
        label(f, 70, 270, 'Midcarpal joint', '腕中关节', JOINT_C['mc'], 'start', 14, to=L(-0.016, -0.0045))
        label(f, 70, 1010, 'Ulnar collateral ligament', '尺侧副韧带', GREEN, 'start', 14, to=L(-0.0215, -0.014))
        label(f, 70, 1070, 'Articular disc of the TFCC', 'TFCC 的关节盘', TEAL, 'start', 14, to=L(-0.010, -0.0205))
        label(f, 330, 1070, 'Distal radioulnar joint', '桡尺远侧关节', JOINT_C['druj'], 'start', 14, to=L(-0.0062, -0.029))
        label(f, 600, 200, 'First carpometacarpal joint (saddle)', '第 1 腕掌关节（鞍状）', JOINT_C['cmc'], 'start', 14, to=L(0.026, 0.008))
        label(f, 660, 270, 'Scapholunate ligament', '舟月韧带', shade(GOLD), 'start', 14, to=L(0.0, -0.014))
        label(f, 700, 940, 'Radial collateral ligament', '桡侧副韧带', GREEN, 'start', 14, to=L(0.0215, -0.011))
        label(f, 700, 1000, 'Palmar radiocarpal ligament', '桡腕掌侧韧带', RED, 'start', 14, to=L(0.010, -0.019))
        label(f, 620, 1070, 'Radiocarpal joint', '桡腕关节', JOINT_C['rc'], 'start', 14, to=L(0.006, -0.0205))
        x, y = 1000, 150
        y = card(f, x, y, 840, 'Pivot joint. The radius turns around the head of the ulna in pronation and supination.', '车轴关节。旋前、旋后时桡骨绕尺骨头转动。', JOINT_C['druj'], 14, ('Distal radioulnar joint', '桡尺远侧关节'))
        y = card(f, x, y, 840, 'Ellipsoid joint. Distal radius and articular disc with scaphoid, lunate and triquetrum. The ulna does not touch the carpus.', '椭圆关节。桡骨远端和关节盘对手舟骨、月骨、三角骨。尺骨不接触腕骨。', JOINT_C['rc'], 14, ('Radiocarpal joint', '桡腕关节'))
        y = card(f, x, y, 840, 'Gliding joint between the two carpal rows. It shares every wrist movement with the radiocarpal joint.', '两排腕骨之间的滑动关节，与桡腕关节共同完成每个腕部动作。', JOINT_C['mc'], 14, ('Midcarpal joint', '腕中关节'))
        y = card(f, x, y, 840, 'The first is a saddle joint and lets the thumb oppose. The second and third hardly move; the fourth and fifth move a little.', '第 1 个是鞍状关节，使拇指能对掌。第 2、3 个几乎不动，第 4、5 个稍能活动。', JOINT_C['cmc'], 14, ('Carpometacarpal joints', '腕掌关节'))
        y = card(f, x, y, 840, 'Articular disc, meniscus homologue, ulnocarpal ligaments, dorsal and palmar radioulnar ligaments, and the sheath of extensor carpi ulnaris. Main stabiliser of the distal radioulnar joint.', '关节盘、半月板同系物、尺腕韧带、桡尺背侧和掌侧韧带、尺侧腕伸肌腱鞘。桡尺远侧关节的主要稳定结构。', TEAL, 14, ('Triangular fibrocartilage complex (TFCC)', '三角纤维软骨复合体（TFCC）'))
        y = card(f, x, y, 840, 'About 80 per cent of an axial load passes to the radius and about 20 per cent through the disc to the ulna.', '纵向负荷约 80% 传到桡骨，约 20% 经关节盘传到尺骨。', INK, 14, ('Load across the wrist', '腕部的负荷分配'))
        f.save('腕部关节韧带与TFCC')
