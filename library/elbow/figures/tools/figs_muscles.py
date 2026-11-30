"""Figures 03-06: muscles of the arm and the forearm rotators, with origins and insertions.
O/I label texts are the short figure labels; content.json diagram labels repeat them (figure-labels.json)."""
from elbowfig import *  # noqa: F401,F403


def register(fig):

    @fig('03')
    def biceps_coraco():
        f = Fig('03', 1900, 1330, 'Biceps brachii and coracobrachialis (right arm, anterior view)', '肱二头肌与喙肱肌（右臂前面观）')
        m = 'biceps-brachii'
        title(f, 470, 150, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, 40, 185, 880, 820)
        st = Stage(f, 'ant', -0.195, -1.225, 470, 595, 2050)
        limb(st, scapula=True)
        st.muscle('biceps-short', op=0.82); st.muscle('biceps-long', op=0.82)
        sg, co, rt = st.P(PT['Supraglenoid tubercle']), st.P(PT['Coracoid process']), st.P(PT['Radial tuberosity'])
        ap = [st.P([-0.227, 1.105, 0]), st.P([-0.212, 1.088, 0]), st.P([-0.200, 1.070, 0])]
        strip(f, ap, COLOR[m], 13, 0.4)
        f.end()
        dash_line(f, sg, rt); dash_line(f, co, rt)
        mark(f, [sg], LETTER[m]); mark(f, [co], LETTER[m]); mark(f, [rt], LETTER[m], 'i')
        spread(f, 50, [('Supraglenoid tubercle', '盂上结节', sg), (('Long head', COLOR[m]), '长头', mid(st, 'Long head of biceps brachii')), ('Radial tuberosity', '桡骨粗隆', rt)], 80, 230, 980)
        spread(f, 740, [('Coracoid process', '喙突', co), (('Short head', COLOR[m]), '短头', mid(st, 'Short head of biceps brachii')), (('Bicipital aponeurosis', COLOR[m]), '肱二头肌腱膜', ap[1])], 80, 230, 980)
        m = 'coracobrachialis'
        title(f, 1420, 150, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, 990, 185, 870, 820)
        st = Stage(f, 'ant', -0.195, -1.225, 1420, 595, 2050)
        limb(st, scapula=True)
        st.muscle(m, op=0.85)
        st.cord('Musculocutaneous nerve', w=3.5)
        co = st.P(PT['Coracoid process']); ins = edge(st, 'Coracobrachialis muscle', 'bottom', 0.12, 3)
        f.end()
        oi(f, [co], ins, LETTER[m], LETTER[m])
        spread(f, 1000, [(('Musculocutaneous nerve pierces the muscle', NERVE), '肌皮神经穿过此肌', on(st, 'Musculocutaneous nerve', 0.3)), ('Humerus', '肱骨', st.P([-0.222, 1.2, 0]))], 80, 230, 980)
        spread(f, 1600, [('Coracoid process', '喙突', co), ('Middle of the humerus, medial side', '肱骨体中部内侧', centroid(ins))], 80, 230, 980)
        key_oi(f, 60, 1050)
        legend_oi(f, 40, 1110, [('biceps-brachii', 'supraglenoid tubercle (long head) and coracoid process (short head)', '盂上结节（长头）和喙突（短头）',
                                 'radial tuberosity, and the forearm fascia through the bicipital aponeurosis', '桡骨粗隆，并经肱二头肌腱膜止于前臂筋膜')])
        legend_oi(f, 990, 1110, [('coracobrachialis', 'coracoid process, together with the short head of biceps', '喙突，与肱二头肌短头同起',
                                  'anteromedial surface of the middle of the humerus', '肱骨体中部前内侧面')])
        f.save('肱二头肌与喙肱肌起点与止点')

    @fig('04')
    def brachialis_brachioradialis():
        f = Fig('04', 1900, 1330, 'Brachialis and brachioradialis (right arm, anterior view)', '肱肌与肱桡肌（右臂前面观）')
        m = 'brachialis'
        title(f, 470, 150, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, 40, 185, 880, 820)
        st = Stage(f, 'ant', -0.215, -1.168, 470, 595, 3300)
        limb(st)
        st.muscle(m, op=0.85)
        st.muscle('biceps-brachii', fill=False, dash='6 5', op=0.55, w=1.3)
        top, bot = centroid(edge(st, 'Brachialis muscle', 'top', 0.06, 3)), mid(st, 'Brachialis muscle')
        o = [lerp(top, bot, t) for t in (0.15, 0.6, 1.1)]
        ins = [st.P(lmp('coronoid-process')), st.P(lmp('ulnar-tuberosity'))]
        f.end()
        oi(f, o, ins, LETTER[m], LETTER[m])
        spread(f, 50, [('Deltoid tuberosity', '三角肌粗隆', st.P(lmp('deltoid-tuberosity'))), (('Biceps brachii lies in front (outline)', COLOR['biceps-brachii']), '肱二头肌在其前方（轮廓）', st.P([-0.224, 1.2, 0])),
                       ('Radius', '桡骨', st.P([-0.25, 1.06, 0]))], 80, 230, 980)
        spread(f, 650, [('Anterior surface of the humerus', '肱骨前面', lerp(top, bot, 0.35)), ('Coronoid process', '冠突', ins[0]), ('Ulnar tuberosity', '尺骨粗隆', ins[1])], 80, 230, 980)
        m = 'brachioradialis'
        title(f, 1420, 150, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, 990, 185, 870, 820)
        st = Stage(f, 'ant', -0.245, -1.03, 1420, 595, 2200)
        limb(st, hand=True)
        st.muscle(m, op=0.85)
        o = edge(st, 'Brachioradialis muscle', 'top', 0.14, 4); ins = [st.P([-0.283, 0.876, 0.01])]
        f.end()
        oi(f, o, ins, LETTER[m], LETTER[m])
        spread(f, 1000, [('Lateral supracondylar ridge', '外侧髁上嵴', o[0]), ('Lateral surface of the distal radius', '桡骨远端外侧面', ins[0])], 80, 230, 980)
        spread(f, 1600, [('Humerus', '肱骨', st.P([-0.213, 1.14, 0])), ('Ulna', '尺骨', st.P([-0.225, 1.0, 0])), ('Radius', '桡骨', st.P([-0.262, 0.95, 0])), ('Styloid process of the radius', '桡骨茎突', st.P(PT['Radial styloid process']))], 80, 230, 980)
        key_oi(f, 60, 1050)
        legend_oi(f, 40, 1110, [('brachialis', 'distal half of the anterior surface of the humerus', '肱骨前面下半', 'ulnar tuberosity and coronoid process of the ulna', '尺骨粗隆和尺骨冠突')])
        legend_oi(f, 990, 1110, [('brachioradialis', 'upper two-thirds of the lateral supracondylar ridge', '外侧髁上嵴的近侧三分之二',
                                  'lateral surface of the distal radius, just above the styloid process', '桡骨远端外侧面，紧靠茎突近侧')])
        f.save('肱肌与肱桡肌起点与止点')

    @fig('05')
    def triceps_anconeus():
        f = Fig('05', 1900, 1330, 'Triceps brachii and anconeus (right arm, posterior view)', '肱三头肌与肘肌（右臂后面观）')
        m = 'triceps-brachii'
        title(f, 470, 150, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, 40, 185, 880, 820)
        st = Stage(f, 'post', 0.195, -1.235, 470, 595, 2250)
        limb(st, scapula=True)
        st.muscle('triceps-medial', op=0.75); st.muscle('triceps-long', op=0.8); st.muscle('triceps-lateral', op=0.8)
        st.cord('Radial nerve', w=3)
        ig, ol = st.P(PT['Infraglenoid tubercle']), st.P([-0.214, 1.103, -0.055])
        ol_ = edge(st, 'Lateral head of triceps brachii', 'top', 0.1, 3); om = edge(st, 'Medial head of triceps brachii', 'top', 0.1, 3)
        f.end()
        dash_line(f, ig, ol)
        mark(f, [ig], LETTER[m]); mark(f, ol_, LETTER[m]); mark(f, [ol], LETTER[m], 'i')
        spread(f, 50, [('Infraglenoid tubercle', '盂下结节', ig), (('Long head', COLOR[m]), '长头', mid(st, 'Long head of triceps brachii')),
                       (('Medial head (deep, below the radial groove)', COLOR[m]), '内侧头（深层，桡神经沟以下）', st.P([-0.214, 1.16, 0])), ('Olecranon', '鹰嘴', ol)], 80, 230, 980)
        spread(f, 640, [(('Radial nerve in the radial groove', NERVE), '桡神经沟内的桡神经', st.P(PT['Radial groove'])), (('Lateral head', COLOR[m]), '外侧头', mid(st, 'Lateral head of triceps brachii')),
                        ('Common tendon', '共同肌腱', st.P([-0.218, 1.135, 0]))], 80, 230, 980)
        m = 'anconeus'
        title(f, 1420, 150, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, 990, 185, 870, 820)
        st = Stage(f, 'post', 0.226, -1.082, 1420, 595, 6200)
        limb(st)
        st.muscle(m, op=0.85)
        o = [st.P([-0.247, 1.110, -0.05])]; ins = edge(st, 'Anconeus muscle', 'back', 0.22, 4)
        fibres(f, o, ins, COLOR[m], 6, 0.5, 1.1)
        f.end()
        oi(f, o, ins, LETTER[m], LETTER[m])
        spread(f, 1000, [('Olecranon', '鹰嘴', st.P([-0.214, 1.1, -0.055])), ('Posterior surface of the ulna', '尺骨后面', st.P([-0.222, 1.05, 0]))], 80, 230, 980)
        spread(f, 1640, [('Lateral epicondyle', '外上髁', st.P(lmp('lateral-epicondyle'))), ('Head of the radius', '桡骨头', st.P([-0.238, 1.083, 0]))], 80, 230, 980)
        key_oi(f, 60, 1050)
        legend_oi(f, 40, 1110, [('triceps-brachii', 'infraglenoid tubercle (long head); posterior humerus above (lateral head) and below (medial head) the radial groove',
                                 '盂下结节（长头）；桡神经沟以上（外侧头）和以下（内侧头）的肱骨后面', 'olecranon of the ulna', '尺骨鹰嘴')])
        legend_oi(f, 1040, 1110, [('anconeus', 'posterior surface of the lateral epicondyle', '外上髁后面', 'lateral surface of the olecranon and the proximal posterior ulna', '鹰嘴外侧面和尺骨近端后面')])
        f.save('肱三头肌与肘肌起点与止点')

    @fig('06')
    def rotators():
        f = Fig('06', 2000, 1360, 'Pronator teres, supinator and pronator quadratus (right forearm, anterior view)', '旋前圆肌、旋后肌与旋前方肌（右前臂前面观）')
        X = [30, 690, 1350]
        m = 'pronator-teres'; x0 = X[0]
        title(f, x0 + 320, 150, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, x0, 185, 640, 800)
        st = Stage(f, 'ant', -0.222, -1.052, x0 + 320, 585, 3700)
        limb(st)
        st.muscle(m, op=0.8, parts=['Deep head of pronator teres']); st.muscle(m, op=0.8, parts=['Superficial head of pronator teres'])
        st.cord('Median nerve', w=3)
        o1, o2, ins = st.P(lmp('medial-epicondyle')), st.P([-0.212, 1.088, -0.02]), st.P(PT['Pronator tuberosity'])
        f.end()
        dash_line(f, o1, ins)
        mark(f, [o1], LETTER[m]); mark(f, [o2], LETTER[m]); mark(f, [ins], LETTER[m], 'i')
        spread(f, x0 + 5, [('Humerus', '肱骨', st.P([-0.235, 1.14, 0])), ('Middle of the radius', '桡骨中部', ins)], 74, 230, 960, size=13)
        spread(f, x0 + 490, [('Medial epicondyle', '内上髁', o1), (('Humeral head', COLOR[m]), '肱头', lerp(o1, ins, 0.3)), (('Ulnar head', COLOR[m]), '尺头', o2), (('Median nerve', NERVE), '正中神经', on(st, 'Median nerve', 0.68))], 74, 230, 960, size=13)
        f.bi(x0 + 320, 1010, 'The median nerve passes between the two heads.', '正中神经从两头之间穿过。', 13, INK, 'middle', '600')
        m = 'supinator'; x0 = X[1]
        title(f, x0 + 320, 150, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, x0, 185, 640, 800)
        st = Stage(f, 'ant', -0.236, -1.055, x0 + 320, 585, 4300)
        limb(st)
        st.muscle(m, op=0.82)
        for sp in ('Deep branch of radial nerve', 'Radial nerve'): st.cord(sp, w=3)
        o = [st.P(lmp('lateral-epicondyle')), st.P([-0.246, 1.094, 0])]
        ins = [st.P([-0.249, 1.066, 0]), st.P([-0.253, 1.04, 0]), st.P([-0.257, 1.016, 0])]
        f.end()
        oi(f, o, ins, LETTER[m], LETTER[m])
        spread(f, x0 + 5, [('Lateral epicondyle', '外上髁', o[0]), ('Proximal radius', '桡骨近段', ins[1])], 74, 230, 960, size=13)
        spread(f, x0 + 490, [(('Deep branch', NERVE), '桡神经深支', on(st, 'Deep branch of radial nerve', 0.25)), ('Supinator crest', '旋后肌嵴', st.P(lmp('supinator-crest'))), ('Ulna', '尺骨', st.P([-0.222, 1.02, 0]))], 74, 230, 960, size=13)
        f.bi(x0 + 320, 1010, 'The deep branch of the radial nerve runs through the muscle.', '桡神经深支从肌肉中穿过。', 13, INK, 'middle', '600')
        m = 'pronator-quadratus'; x0 = X[2]
        title(f, x0 + 320, 150, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, x0, 185, 640, 800)
        st = Stage(f, 'ant', -0.258, -0.925, x0 + 320, 585, 4000)
        limb(st, hand=True)
        st.muscle(m, op=0.85)
        o = edge(st, 'Pronator quadratus', 'front', 0.15, 3); ins = edge(st, 'Pronator quadratus', 'back', 0.15, 3)
        fibres(f, o, ins, COLOR[m], 6, 0.5, 1.1)
        st.cord('Anterior interosseous nerve of forearm', w=3)
        f.end()
        oi(f, o, ins, LETTER[m], LETTER[m])
        spread(f, x0 + 5, [('Radius', '桡骨', st.P([-0.268, 0.97, 0])), ('Distal radius', '桡骨远段', centroid(ins))], 74, 230, 960, size=13)
        spread(f, x0 + 460, [('Ulna', '尺骨', st.P([-0.238, 0.99, 0])), (('Anterior interosseous nerve', NERVE), '骨间前神经', on(st, 'Anterior interosseous nerve of forearm', 0.55)), ('Distal ulna', '尺骨远段', centroid(o))], 74, 230, 960, size=13)
        f.bi(x0 + 320, 1010, 'The fibres run straight across from the ulna to the radius.', '肌纤维从尺骨横行到桡骨。', 13, INK, 'middle', '600')
        key_oi(f, 60, 1085)
        legend_oi(f, X[0], 1140, [('pronator-teres', 'medial epicondyle (humeral head); coronoid process (ulnar head)', '内上髁（肱头）；尺骨冠突（尺头）', 'middle of the lateral surface of the radius', '桡骨外侧面中部')])
        legend_oi(f, X[1], 1140, [('supinator', 'lateral epicondyle, radial collateral and annular ligaments, supinator crest', '外上髁、桡侧副韧带、环状韧带、旋后肌嵴', 'proximal third of the radius', '桡骨近侧三分之一')])
        legend_oi(f, X[2], 1140, [('pronator-quadratus', 'anterior surface of the distal ulna', '尺骨远段前面', 'anterior surface of the distal radius', '桡骨远段前面')])
        f.save('旋前圆肌旋后肌与旋前方肌起点与止点')
