"""Figures 04-07: quadriceps, hamstrings, pes anserinus and iliotibial tract, muscles behind the knee."""
from kneefig import *


def thigh(st, hip=True, patella=True):
    order = {'ant': ['Hip bone', 'Fibula', 'Femur', 'Tibia'], 'post': ['Tibia', 'Femur', 'Fibula', 'Hip bone'],
             'lat': ['Hip bone', 'Tibia', 'Femur', 'Fibula'], 'med': ['Fibula', 'Femur', 'Tibia', 'Hip bone']}[st.view]
    for b in order:
        if b == 'Hip bone' and not hip: continue
        st.bone(b, 1.4, outer=True)
    if patella: st.bone('Patella', 1.4, outer=True)


def patellar_lig(st, w=11):
    a, b = st.P([-0.084, 0.426, 0.01]), st.P(pt('Tibial tuberosity'))
    st.f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{LIG}" stroke-width="{w}" stroke-linecap="round" opacity=".9"/>')
    st.f.raw(f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke="{LIG_F}" stroke-width="{w - 3}" stroke-linecap="round"/>')


def register(fig):
    @fig('04')
    def _():
        f = Fig('04', 1700, 1180, 'Quadriceps femoris: four heads, one tendon', '股四头肌：四个头，一条腱')
        panel_title(f, 300, 118, 'Superficial layer', '浅层'); panel_title(f, 760, 118, 'Deep layer, rectus femoris removed', '深层（去掉股直肌）')
        k = 1450
        a = Stage(f, 'ant', -0.10, -0.66, 300, 600, k)
        clip_begin(f, 60, 150, 470, 835); thigh(a, patella=False)
        a.muscle('vastus-intermedius', op=0.5); a.muscle('vastus-lateralis'); a.muscle('vastus-medialis'); a.muscle('rectus-femoris')
        patellar_lig(a); a.bone('Patella', 1.4, outer=True, op=0.9); f.end()
        b = Stage(f, 'ant', -0.10, -0.66, 760, 600, k)
        clip_begin(f, 520, 150, 470, 835); thigh(b, patella=False)
        b.muscle('vastus-lateralis', op=0.35); b.muscle('vastus-medialis', op=0.35); b.muscle('vastus-intermedius')
        patellar_lig(b); b.bone('Patella', 1.4, outer=True, op=0.9); f.end()
        for st_, mids in ((a, ['rectus-femoris', 'vastus-lateralis', 'vastus-medialis']), (b, ['vastus-intermedius'])):
            for mid, p3 in {'rectus-femoris': [-0.105, 0.70, 0], 'vastus-lateralis': [-0.150, 0.62, 0], 'vastus-medialis': [-0.065, 0.54, 0], 'vastus-intermedius': [-0.11, 0.66, 0]}.items():
                if mid in mids: tag(f, *st_.P(p3), LETTER[mid], COLOR[mid], 14)
        # origin and insertion marks
        oi(f, [a.P(pt('Anterior inferior iliac spine'))], [a.P(pt('Tibial tuberosity'))])
        arrow(f, [a.P([-0.02, 0.50, 0]), a.P([-0.02, 0.58, 0])], COLOR['rectus-femoris'], 3)
        f.bi(a.P([-0.02, 0.60, 0])[0] - 30, a.P([-0.02, 0.60, 0])[1] - 20, 'Pull', '拉力', 13, COLOR['rectus-femoris'], 'start', '600')
        lab(a, 70, 250, 'Anterior inferior iliac spine', '髂前下棘', pt('Anterior inferior iliac spine'), size=13)
        lab(a, 70, 880, 'Quadriceps tendon', '股四头肌腱', [-0.090, 0.485, 0], size=13)
        lab(a, 70, 940, 'Patella', '髌骨', [-0.095, 0.447, 0], size=13)
        lab(a, 70, 995, 'Patellar ligament', '髌韧带', [-0.089, 0.412, 0], size=13)
        lab(a, 250, 1040, 'Tibial tuberosity', '胫骨粗隆', pt('Tibial tuberosity'), size=13)
        lab(b, 660, 1040, 'Lowest, oblique fibres of vastus medialis', '股内侧肌最下部的斜行纤维', [-0.058, 0.48, 0], size=13)
        legend_oi(f, 1010, 200, [
            ('rectus-femoris', 'anterior inferior iliac spine; groove above the acetabulum', '髂前下棘；髋臼上缘的沟', 'base of the patella, then tibial tuberosity', '髌底，再到胫骨粗隆'),
            ('vastus-lateralis', 'greater trochanter; lateral lip of the linea aspera', '大转子；股骨粗线外侧唇', 'base and lateral border of the patella', '髌底和髌骨外侧缘'),
            ('vastus-medialis', 'intertrochanteric line; medial lip of the linea aspera', '转子间线；股骨粗线内侧唇', 'base and medial border of the patella', '髌底和髌骨内侧缘'),
            ('vastus-intermedius', 'front and lateral side of the femoral shaft', '股骨体前面和外侧面', 'base of the patella (deep part of the tendon)', '髌底（肌腱深层）')])
        key_oi(f, 1010, 700)
        note(f, 1010, 760, ['All four heads: femoral nerve (L2–L4); all extend the knee.', 'Only rectus femoris crosses the hip and also flexes it.',
                            'The patellar ligament carries the pull of all four heads to the tibial tuberosity.'],
             ['四个头都由股神经（L2–L4）支配，都伸膝。', '只有股直肌跨过髋关节，还能屈髋。', '髌韧带把四个头的拉力传到胫骨粗隆。'], size=13)
        f.save('股四头肌起止点')

    @fig('05')
    def _():
        f = Fig('05', 1700, 1180, 'Hamstrings, posterior view of the right thigh', '腘绳肌：右大腿后面观')
        panel_title(f, 300, 118, 'Superficial layer', '浅层')
        panel_title(f, 780, 118, 'Deep layer', '深层')
        k = 1450
        a = Stage(f, 'post', 0.09, -0.62, 300, 600, k)
        clip_begin(f, 60, 160, 470, 825); thigh(a, patella=False)
        a.muscle('semimembranosus', op=0.55); a.muscle('biceps-femoris-short', op=0.55); a.muscle('semitendinosus'); a.muscle('biceps-femoris-long'); f.end()
        b = Stage(f, 'post', 0.09, -0.62, 780, 600, k)
        clip_begin(f, 540, 160, 470, 825); thigh(b, patella=False)
        b.muscle('semimembranosus'); b.muscle('biceps-femoris-short'); f.end()
        tag(f, *a.P([-0.105, 0.66, 0]), 'BF', COLOR['biceps-femoris'], 14); tag(f, *a.P([-0.062, 0.62, 0]), 'ST', COLOR['semitendinosus'], 14)
        tag(f, *b.P([-0.055, 0.60, 0]), 'SM', COLOR['semimembranosus'], 14); tag(f, *b.P([-0.108, 0.53, 0]), 'BF', COLOR['biceps-femoris'], 14)
        oi(f, [a.P(pt('Ischial tuberosity'))], [a.P([-0.125, 0.405, 0])])
        area(f, [a.P([-0.052, 0.385, 0])], INSERT_C); area(f, [b.P([-0.048, 0.415, 0])], INSERT_C); area(f, [b.P(pt('Ischial tuberosity'))], ORIGIN_C)
        area(f, [b.P([-0.098, 0.60, 0]), b.P([-0.102, 0.52, 0])], ORIGIN_C); area(f, [b.P([-0.125, 0.405, 0])], INSERT_C)
        lab(a, 70, 250, 'Ischial tuberosity', '坐骨结节', pt('Ischial tuberosity'), size=13)
        lab(a, 70, 1040, 'Pes anserinus (semitendinosus)', '鹅足（半腱肌）', [-0.052, 0.385, 0], size=13)
        lab(a, 330, 1040, 'Head of the fibula', '腓骨头', [-0.125, 0.405, 0], size=13)
        lab(b, 600, 1040, 'Back of the medial tibial condyle', '胫骨内侧髁后面', [-0.048, 0.415, 0], size=13)
        lab(b, 880, 400, 'Linea aspera', '股骨粗线', [-0.098, 0.60, 0], size=13)
        lab(b, 880, 1040, 'Head of the fibula', '腓骨头', [-0.125, 0.405, 0], size=13)
        legend_oi(f, 1030, 200, [
            ('biceps-femoris', 'long head: ischial tuberosity; short head: linea aspera', '长头：坐骨结节；短头：股骨粗线', 'head of the fibula', '腓骨头'),
            ('semitendinosus', 'ischial tuberosity', '坐骨结节', 'medial proximal tibia, through the pes anserinus', '经鹅足止于胫骨近端内侧面'),
            ('semimembranosus', 'ischial tuberosity', '坐骨结节', 'back of the medial tibial condyle', '胫骨内侧髁后面')])
        key_oi(f, 1030, 580)
        note(f, 1030, 640, ['Sciatic nerve (L5–S2): tibial division, except the short head of', 'biceps femoris, which takes the common fibular division.',
                            'All flex the knee. Biceps femoris turns the flexed leg outward;', 'semitendinosus and semimembranosus turn it inward.'],
             ['坐骨神经（L5–S2）：胫神经部支配；', '只有股二头肌短头由腓总神经部支配。', '都屈膝。屈膝时股二头肌使小腿外旋；', '半腱肌和半膜肌使小腿内旋。'], size=13)
        f.save('腘绳肌起止点')

    @fig('06')
    def _():
        f = Fig('06', 1700, 1180, 'Pes anserinus and iliotibial tract', '鹅足与髂胫束')
        panel_title(f, 300, 118, 'Medial view: pes anserinus', '内侧面观：鹅足'); panel_title(f, 1080, 118, 'Lateral view: iliotibial tract', '外侧面观：髂胫束')
        k = 1400
        a = Stage(f, 'med', 0.0, -0.66, 300, 550, k)
        clip_begin(f, 40, 160, 520, 860); thigh(a)
        a.muscle('semitendinosus'); a.muscle('gracilis'); a.muscle('sartorius'); f.end()
        tag(f, *a.P([0, 0.70, 0.045]), 'Sa', COLOR['sartorius'], 14); tag(f, *a.P([0, 0.64, -0.005]), 'Gr', COLOR['gracilis'], 14); tag(f, *a.P([0, 0.60, -0.05]), 'ST', COLOR['semitendinosus'], 14)
        area(f, [a.P([0, 0.392, -0.012]), a.P([0, 0.372, -0.018])], INSERT_C)
        lab(a, 60, 1065, 'Pes anserinus on the medial surface of the tibia', '鹅足：胫骨近端内侧面', [0, 0.38, -0.016], size=13)
        lab(a, 60, 240, 'Anterior superior iliac spine', '髂前上棘', pt('Anterior superior iliac spine'), size=13)
        legend_oi(f, 560, 300, [('sartorius', 'anterior superior iliac spine', '髂前上棘', 'pes anserinus, front tendon', '鹅足（最前面的腱）'),
                                ('gracilis', 'body and inferior ramus of the pubis', '耻骨体和耻骨下支', 'pes anserinus, middle tendon', '鹅足（中间的腱）'),
                                ('semitendinosus', 'ischial tuberosity', '坐骨结节', 'pes anserinus, back tendon', '鹅足（最后面的腱）')])
        note(f, 572, 700, ['Three muscles, three compartments, three nerves', '(femoral, obturator, sciatic), one shared insertion.', 'All flex the knee and turn the flexed leg inward.'],
             ['三块肌肉、三个肌群、三条神经', '（股神经、闭孔神经、坐骨神经），共用一个止点。', '都屈膝，并在屈膝时使小腿内旋。'], size=13)
        b = Stage(f, 'lat', -0.01, -0.66, 1080, 550, k)
        clip_begin(f, 880, 160, 440, 860); thigh(b)
        b.shape('Tensor fasciae latae', '#8a6d3b', tint('#8a6d3b'), 1.5, op=0.9, outer=True)
        b.shape('Iliotibial tract', LIG, LIG_F, 1.6, op=0.92, outer=True); f.end()
        lab(b, 1340, 300, 'Tensor fasciae latae', '阔筋膜张肌', [0, 0.90, 0.03], size=13)
        lab(b, 1340, 500, 'Iliotibial tract', '髂胫束', [0, 0.65, -0.012], size=13)
        lab(b, 1340, 780, 'Lateral epicondyle of the femur', '股骨外上髁', pt('Lateral epicondyle of femur'), size=13)
        lab(b, 1340, 860, "Gerdy's tubercle", 'Gerdy 结节', pt('Tubercle of iliotibial tract'), size=13)
        lab(b, 1340, 940, 'Head of the fibula', '腓骨头', pt('Head of fibula'), size=13)
        note(f, 1340, 580, ['A thick band of the deep fascia', 'from the iliac crest to the tibia.', 'It passes over the lateral epicondyle.'], ['大腿深筋膜增厚形成的带，', '从髂嵴到胫骨，', '越过股骨外上髁。'], size=13)
        f.save('鹅足与髂胫束')

    @fig('07')
    def _():
        f = Fig('07', 1700, 1180, 'Muscles behind the right knee', '右膝后方的肌肉')
        panel_title(f, 300, 118, 'Superficial: gastrocnemius', '浅层：腓肠肌'); panel_title(f, 820, 118, 'Deep: popliteus and plantaris', '深层：腘肌和跖肌')
        k = 2700
        a = Stage(f, 'post', 0.08, -0.40, 300, 600, k)
        clip_begin(f, 60, 160, 480, 830); bones(a, patella=False)
        a.muscle('plantaris', op=0.5); a.muscle('gastrocnemius-lateral'); a.muscle('gastrocnemius-medial'); f.end()
        area(f, [a.P([-0.048, 0.478, 0]), a.P([-0.066, 0.492, 0])], ORIGIN_C); area(f, [a.P([-0.100, 0.474, 0]), a.P([-0.112, 0.468, 0])], ORIGIN_C)
        tag(f, *a.P([-0.058, 0.40, 0]), 'Ga', COLOR['gastrocnemius'], 14); tag(f, *a.P([-0.106, 0.385, 0]), 'Ga', COLOR['gastrocnemius'], 14)
        arrow(f, [a.P([-0.082, 0.30, 0]), a.P([-0.082, 0.262, 0])], INSERT_C, 3)
        f.bi(a.P([-0.082, 0.30, 0])[0], 1035, 'To the calcaneal tendon and the calcaneus', '向下到跟腱和跟骨', 13, INSERT_C, 'middle', '600')
        lab(a, 50, 250, 'Medial head', '内侧头', [-0.052, 0.45, 0], size=13); lab(a, 420, 250, 'Lateral head', '外侧头', [-0.108, 0.44, 0], size=13)
        b = Stage(f, 'post', 0.08, -0.40, 820, 600, k)
        clip_begin(f, 580, 160, 480, 830); bones(b, patella=False)
        b.muscle('popliteus'); b.muscle('plantaris'); f.end()
        area(f, [b.P([-0.113, 0.452, 0])], ORIGIN_C); area(f, [b.P([-0.062, 0.375, 0]), b.P([-0.066, 0.335, 0])], INSERT_C)
        area(f, [b.P([-0.105, 0.492, 0])], ORIGIN_C)
        tag(f, *b.P([-0.085, 0.405, 0]), 'Po', COLOR['popliteus'], 14); tag(f, *b.P([-0.092, 0.455, 0]), 'Pl', COLOR['plantaris'], 14)
        lab(b, 590, 250, 'Lateral supracondylar line', '外侧髁上线', [-0.105, 0.492, 0], size=13)
        lab(b, 950, 400, 'Lateral femoral condyle', '股骨外侧髁', [-0.113, 0.452, 0], size=13)
        lab(b, 590, 1035, 'Tibia above the soleal line', '比目鱼肌线以上的胫骨后面', [-0.064, 0.355, 0], size=13)
        lab(b, 900, 1035, 'Long thin tendon of plantaris', '跖肌细长的腱', [-0.062, 0.30, 0], size=13)
        legend_oi(f, 1130, 200, [
            ('gastrocnemius', 'back of the medial and lateral femoral condyles', '股骨内、外侧髁后面', 'calcaneus, through the calcaneal tendon', '经跟腱止于跟骨'),
            ('popliteus', 'lateral femoral condyle; lateral meniscus', '股骨外侧髁；外侧半月板', 'back of the tibia above the soleal line', '胫骨后面比目鱼肌线以上'),
            ('plantaris', 'lateral supracondylar line of the femur', '股骨外侧髁上线', 'calcaneus, medial to the calcaneal tendon', '跟骨，跟腱内侧')])
        key_oi(f, 1130, 580)
        note(f, 1130, 640, ['All three: tibial nerve (popliteus L4–S1; the others S1–S2).', 'Popliteus unlocks the straight knee.', 'Gastrocnemius flexes the knee and plantarflexes the ankle.'],
             ['三块肌都由胫神经支配（腘肌 L4–S1，其余 S1–S2）。', '腘肌解除伸直膝的锁定。', '腓肠肌屈膝并使踝跖屈。'], size=13)
        f.save('腘肌腓肠肌与跖肌')
