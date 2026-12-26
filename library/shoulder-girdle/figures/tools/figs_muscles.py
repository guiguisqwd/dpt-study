"""Figures 03-07: the muscles that move the scapula, with origins and insertions.
O/I label texts are the short figure labels; content.json diagram labels repeat them (figure-labels.json)."""
from girdlefig import *  # noqa: F401,F403
from figs_bones import ridge


def Ls(st, pts): return [st.L(*p) for p in pts]


def mk(f, pts, letter, kind='o', dx=22, dy=-18):
    """mark(); a single-point area gets its tag beside the point, so a leader dot can sit on the point itself."""
    mark(f, pts, letter, kind, at=(pts[0][0] + dx, pts[0][1] + dy) if len(pts) == 1 else None)


def register(fig):

    @fig('03')
    def trapezius():
        f = Fig('03', 1900, 1300, 'Trapezius (right side, posterior view)', '斜方肌（右侧，后面观）')
        m = 'trapezius'
        clip_begin(f, 330, 150, 790, 880)
        st = Stage(f, 'post', 0.07, -1.35, 720, 590, 1600)
        torso(st, lumbar=True, rib_op=0.5)
        st.muscle('trapezius-lower', op=0.8); st.muscle('trapezius-middle', op=0.8); st.muscle('trapezius-upper', op=0.8)
        f.end()
        o1, o2, o3 = Ls(st, [(-0.022, 1.57), (0, 1.562), (0, 1.50), (0, 1.447)]), Ls(st, [(0, 1.44), (0, 1.364)]), Ls(st, [(0, 1.356), (0, 1.122)])
        i1, i2, i3 = Ls(st, [(-0.108, 1.426), (-0.146, 1.422)]), Ls(st, [(-0.163, 1.413), (-0.135, 1.398), (-0.10, 1.386)]), Ls(st, [(-0.068, 1.375)])
        for o, i in ((o1, i1), (o2, i2), (o3, i3)):
            dash_line(f, centroid(o), centroid(i))
        for o in (o1, o2, o3): mk(f, o, LETTER[m])
        for i in (i1, i2, i3): mk(f, i, LETTER[m], 'i')
        spread(f, 40, [('Superior nuchal line', '上项线', o1[0]), ('External occipital protuberance', '枕外隆凸', o1[1]), ('Nuchal ligament, down to C7', '项韧带，向下到 C7', o1[2]),
                       ('Spinous processes T1–T4', 'T1–T4 棘突', lerp(o2[0], o2[1], 0.08)), ('Spinous processes T4–T12', 'T4–T12 棘突', lerp(o3[0], o3[1], 0.6))], 80, 200, 1000)
        spread(f, 1140, [(('Descending part (upper fibres)', COLOR[m]), '降部（上部纤维）', st.L(-0.07, 1.47)), ('Lateral third of the clavicle', '锁骨外侧三分之一', i1[1]),
                         ('Acromion and spine of the scapula', '肩峰和肩胛冈', i2[0]), (('Transverse part (middle fibres)', COLOR[m]), '横部（中部纤维）', st.L(-0.11, 1.405)),
                         ('Medial end of the spine of the scapula', '肩胛冈内侧端', i3[0]), (('Ascending part (lower fibres)', COLOR[m]), '升部（下部纤维）', st.L(-0.035, 1.25))], 80, 200, 1000)
        y = card(f, 1500, 190, 360, 'Elevates the scapula and, with the ascending part, rotates it upward.', '上提肩胛骨，并与升部一起使肩胛骨上回旋。', COLOR[m], 13, ('Descending part', '降部'))
        y = card(f, 1500, y + 10, 360, 'Retracts the scapula toward the spine.', '使肩胛骨向脊柱后缩。', COLOR[m], 13, ('Transverse part', '横部'))
        y = card(f, 1500, y + 10, 360, 'Depresses the scapula and, with the descending part, rotates it upward.', '下降肩胛骨，并与降部一起使肩胛骨上回旋。', COLOR[m], 13, ('Ascending part', '升部'))
        card(f, 1500, y + 10, 360, 'Motor supply: accessory nerve (cranial nerve XI).', '运动支配：副神经（第 XI 对脑神经）。', NERVE, 13)
        key_oi(f, 60, 1085)
        legend_oi(f, 40, 1140, [(m, 'superior nuchal line, external occipital protuberance, nuchal ligament, spinous processes of T1–T12', '上项线、枕外隆凸、项韧带、T1–T12 棘突',
                                 'lateral third of the clavicle, acromion and spine of the scapula', '锁骨外侧三分之一、肩峰和肩胛冈')])
        f.save('斜方肌起点与止点')

    @fig('04')
    def levator_rhomboids():
        f = Fig('04', 1900, 1300, 'Levator scapulae and the rhomboids (right side, posterior view)', '肩胛提肌与菱形肌（右侧，后面观）')
        clip_begin(f, 360, 150, 800, 880)
        st = Stage(f, 'post', 0.05, -1.40, 730, 600, 2700)
        torso(st, ribs=8, rib_op=0.5)
        st.muscle('rhomboid-major', op=0.82); st.muscle('rhomboid-minor', op=0.82); st.muscle('levator-scapulae', op=0.82)
        ridge(f, st, 0.7)
        f.end()
        lo, li = Ls(st, [(-0.036, 1.543), (-0.029, 1.522), (-0.029, 1.506), (-0.031, 1.494)]), Ls(st, [(-0.082, 1.409), (-0.071, 1.392), (-0.064, 1.378)])
        mo, mi = Ls(st, [(0, 1.458), (0, 1.432)]), Ls(st, [(-0.062, 1.369)])
        Mo, Mi = Ls(st, [(0, 1.414), (0, 1.335)]), Ls(st, [(-0.061, 1.358), (-0.062, 1.30), (-0.088, 1.262)])
        for mid_, o, i in (('levator-scapulae', lo, li), ('rhomboid-minor', mo, mi), ('rhomboid-major', Mo, Mi)):
            dash_line(f, centroid(o), centroid(i)); mk(f, o, LETTER[mid_]); mk(f, i, LETTER[mid_], 'i')
        spread(f, 40, [('Transverse processes C1–C4', 'C1–C4 横突', lo[1]), ('Nuchal ligament, spinous processes C7–T1', '项韧带、C7–T1 棘突', mo[0]),
                       ('Spinous processes T2–T5', 'T2–T5 棘突', lerp(Mo[0], Mo[1], 0.12))], 80, 200, 1000)
        spread(f, 1180, [(('Levator scapulae', COLOR['levator-scapulae']), '肩胛提肌', st.L(-0.05, 1.46)), ('Superior angle to the root of the spine', '上角至肩胛冈根部', li[0]),
                         (('Rhomboid minor', COLOR['rhomboid-minor']), '小菱形肌', st.L(-0.035, 1.405)), ('Medial border at the root of the spine', '内侧缘，肩胛冈根部', mi[0]),
                         (('Rhomboid major', COLOR['rhomboid-major']), '大菱形肌', st.L(-0.04, 1.34)), ('Medial border, root of the spine to inferior angle', '内侧缘，肩胛冈根部至下角', Mi[1])], 80, 200, 1000)
        card(f, 1560, 190, 310, 'All three lift the medial border, pull it toward the spine and turn the glenoid cavity downward.', '三块肌都上提内侧缘、把它拉向脊柱，并使关节盂转向下。', INK, 13, ('Shared action', '共同动作'))
        key_oi(f, 60, 1070)
        legend_oi(f, 40, 1125, [('levator-scapulae', 'transverse processes of C1–C4', 'C1–C4 横突', 'medial border, superior angle to root of the spine', '内侧缘，上角至肩胛冈根部')])
        legend_oi(f, 640, 1125, [('rhomboid-minor', 'nuchal ligament, spinous processes of C7–T1', '项韧带、C7–T1 棘突', 'medial border at the root of the spine', '内侧缘，肩胛冈根部')])
        legend_oi(f, 1240, 1125, [('rhomboid-major', 'spinous processes of T2–T5', 'T2–T5 棘突', 'medial border, root of the spine to inferior angle', '内侧缘，肩胛冈根部至下角')])
        f.save('肩胛提肌与菱形肌起点与止点')

    @fig('05')
    def serratus():
        f = Fig('05', 1900, 1300, 'Serratus anterior (right side, lateral and anterior views)', '前锯肌（右侧，外侧面观和前面观）')
        m = 'serratus-anterior'
        title(f, 700, 140, 'Lateral view', '外侧面观')
        clip_begin(f, 380, 170, 600, 870)
        st = Stage(f, 'lat', -0.02, -1.285, 700, 610, 2900)
        torso(st, spine=False, skull=False, girdle=False, humerus=False, rib_op=0.75)
        st.muscle(m, op=0.82)
        st.shape('Scapula', BONE_E, 'none', 1.6, dash='7 5', outer=True)
        st.bone('Clavicle', op=0.8, outer=True)
        st.cord('Long thoracic nerve', w=3)
        f.end()
        o = Ls(st, [(0.004, 1.388), (0.016, 1.353), (0.032, 1.318), (0.061, 1.269), (0.047, 1.238), (0.0455, 1.202), (0.021, 1.171)])
        i = Ls(st, [(-0.086, 1.405), (-0.105, 1.34), (-0.102, 1.262)])
        dash_line(f, centroid(o), centroid(i)); mk(f, o, LETTER[m]); mk(f, i, LETTER[m], 'i')
        spread(f, 40, [('Superior angle: upper slips', '上角：上部肌齿', i[0]), ('Medial border, costal surface', '内侧缘肋面', i[1]), ('Inferior angle: lower slips, the strongest', '下角：下部肌齿，最强', i[2]),
                       ('Scapula (outline)', '肩胛骨（轮廓）', st.L(-0.06, 1.30))], 80, 220, 1000)
        spread(f, 1000, [('Ribs 1 to 8 or 9, outer surfaces', '第 1 至 8 或 9 肋外面', o[2]), (('Long thoracic nerve (C5–C7)', NERVE), '胸长神经（C5–C7）', on(st, 'Long thoracic nerve', 0.75)),
                         (('Serratus anterior', COLOR[m]), '前锯肌', st.L(0.0, 1.30))], 80, 220, 1000)
        title(f, 1610, 140, 'Anterior view', '前面观')
        clip_begin(f, 1330, 170, 540, 870)
        st = Stage(f, 'ant', -0.095, -1.285, 1610, 610, 2700)
        st.bone('Scapula', op=0.7, outer=True)
        torso(st, spine=False, skull=False, girdle=False, humerus=False, rib_op=0.75)
        st.muscle(m, op=0.82); st.bone('Clavicle', outer=True)
        f.end()
        key_oi(f, 60, 1085)
        legend_oi(f, 40, 1140, [(m, 'outer surfaces of ribs 1 to 8 or 9', '第 1 至 8 或 9 肋的外面', 'costal surface of the medial border of the scapula, superior angle to inferior angle', '肩胛骨内侧缘的肋面，自上角至下角')])
        card(f, 1000, 1110, 860, 'The muscle passes backward between the ribs and the scapula; it holds the medial border against the chest wall and pulls the scapula forward.',
             '此肌向后走在肋骨与肩胛骨之间；它把内侧缘贴在胸壁上，并把肩胛骨向前拉。', COLOR[m], 13)
        f.save('前锯肌起点与止点')

    @fig('06')
    def pec_minor_subclavius():
        f = Fig('06', 1900, 1300, 'Pectoralis minor and subclavius (right side, anterior view)', '胸小肌与锁骨下肌（右侧，前面观）')
        clip_begin(f, 360, 150, 800, 880)
        st = Stage(f, 'ant', -0.085, -1.345, 760, 590, 4200)
        torso(st, ribs=6, spine=False, skull=False, rib_op=0.7)
        st.muscle('subclavius', op=0.85); st.muscle('pectoralis-minor', op=0.82)
        f.end()
        po, pi = Ls(st, [(-0.0814, 1.3307), (-0.091, 1.3188), (-0.0964, 1.2974), (-0.104, 1.283), (-0.1076, 1.265)]), Ls(st, [(-0.122, 1.397)])
        so, si = Ls(st, [(-0.031, 1.389)]), Ls(st, [(-0.062, 1.402), (-0.095, 1.409)])
        for mid_, o, i in (('pectoralis-minor', po, pi), ('subclavius', so, si)):
            dash_line(f, centroid(o), centroid(i)); mk(f, o, LETTER[mid_]); mk(f, i, LETTER[mid_], 'i')
        spread(f, 40, [('Coracoid process', '喙突', pi[0]), (('Pectoralis minor', COLOR['pectoralis-minor']), '胸小肌', st.L(-0.108, 1.345)), ('Humerus', '肱骨', st.L(-0.168, 1.33))], 80, 220, 1000)
        spread(f, 1180, [('Subclavian groove of the clavicle', '锁骨的锁骨下肌沟', si[0]), (('Subclavius', COLOR['subclavius']), '锁骨下肌', st.L(-0.05, 1.396)),
                         ('First rib and its costal cartilage', '第 1 肋与肋软骨交界', so[0]), ('Ribs 3 to 5, near the costal cartilages', '第 3 至 5 肋，近肋软骨处', po[2])], 80, 220, 1000)
        card(f, 1540, 190, 330, 'Pectoralis minor pulls the coracoid process forward and down, tilting the scapula forward. Subclavius pulls the clavicle toward the sternum and steadies the sternoclavicular joint.',
             '胸小肌把喙突向前下方拉，使肩胛骨前倾。锁骨下肌把锁骨拉向胸骨，稳定胸锁关节。', INK, 13, ('Actions', '动作'))
        key_oi(f, 60, 1085)
        legend_oi(f, 40, 1140, [('pectoralis-minor', 'anterior surfaces of ribs 3 to 5', '第 3 至 5 肋前面', 'coracoid process of the scapula', '肩胛骨喙突')])
        legend_oi(f, 900, 1140, [('subclavius', 'junction of the first rib and its costal cartilage', '第 1 肋与肋软骨交界处', 'groove on the inferior surface of the clavicle', '锁骨下面的锁骨下肌沟')])
        f.save('胸小肌与锁骨下肌起点与止点')

    @fig('07')
    def pec_major_lat():
        f = Fig('07', 2000, 1260, 'Pectoralis major (anterior view) and latissimus dorsi (posterior view), right side', '胸大肌（前面观）与背阔肌（后面观），右侧')
        m = 'pectoralis-major'
        title(f, 680, 140, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, 330, 175, 700, 760)
        st = Stage(f, 'ant', -0.105, -1.30, 680, 560, 2400)
        torso(st, ribs=8, spine=False, skull=False, rib_op=0.6)
        st.muscle(m, op=0.8)
        f.end()
        o1, o2, o3 = Ls(st, [(-0.03, 1.403), (-0.085, 1.402)]), Ls(st, [(-0.012, 1.39), (-0.01, 1.30), (-0.03, 1.255)]), Ls(st, [(-0.06, 1.215), (-0.075, 1.185)])
        i = Ls(st, [(-0.181, 1.385), (-0.186, 1.355)])
        for o in (o1, o2, o3): dash_line(f, centroid(o), centroid(i)); mk(f, o, LETTER[m])
        mk(f, i, LETTER[m], 'i')
        spread(f, 40, [('Lateral lip of the intertubercular sulcus', '结节间沟外侧唇', i[0]), (('Clavicular head', COLOR[m]), '锁骨头', st.L(-0.12, 1.385)),
                       (('Sternocostal head', COLOR[m]), '胸肋头', st.L(-0.13, 1.32)), (('Abdominal part', COLOR[m]), '腹部', st.L(-0.13, 1.255))], 80, 240, 900)
        spread(f, 1050, [('Medial half of the clavicle', '锁骨内侧半', o1[0]), ('Sternum, costal cartilages 1–6', '胸骨和第 1–6 肋软骨', o2[1]), ('Rectus sheath', '腹直肌鞘', o3[1])], 80, 240, 900)
        m = 'latissimus-dorsi'
        title(f, 1560, 140, name_of(m)['en'], name_of(m)['zh'], COLOR[m], 19)
        clip_begin(f, 1330, 175, 420, 760)
        st = Stage(f, 'post', 0.115, -1.175, 1560, 550, 1400)
        torso(st, lumbar=True, pelvis=True, skull=False, rib_op=0.6)
        st.shape('Posterior layer of thoracolumbar fascia', GREY, '#e6e3da', 1.2, op=0.9, outer=True)
        st.muscle(m, op=0.8)
        f.end()
        o1, o2, o3, o4, o5 = Ls(st, [(0, 1.262), (0, 1.125)]), Ls(st, [(-0.012, 1.10), (-0.02, 1.0)]), Ls(st, [(-0.06, 1.0), (-0.1, 1.008)]), Ls(st, [(-0.125, 1.16), (-0.12, 1.10)]), Ls(st, [(-0.093, 1.258)])
        i = Ls(st, [(-0.178, 1.372)])
        for o in (o1, o2, o3, o4, o5): mk(f, o, LETTER[m])
        dash_line(f, centroid(o2), i[0]); mk(f, i, LETTER[m], 'i')
        spread(f, 1765, [('Intertubercular sulcus (front)', '结节间沟沟底（在前面）', i[0]), ('Inferior angle of scapula', '肩胛骨下角', o5[0]), ('Spinous processes T7–T12', 'T7–T12 棘突', o1[0]),
                         ('Ribs 9–12', '第 9–12 肋', o4[0]), ('Thoracolumbar fascia', '胸腰筋膜', o2[0]), ('Iliac crest, posterior third', '髂嵴后三分之一', o3[1])], 80, 240, 900)
        key_oi(f, 60, 985)
        legend_oi(f, 40, 1040, [('pectoralis-major', 'medial half of the clavicle, sternum and costal cartilages 1–6, rectus sheath', '锁骨内侧半、胸骨和第 1–6 肋软骨、腹直肌鞘',
                                 'lateral lip of the intertubercular sulcus of the humerus', '肱骨结节间沟外侧唇')])
        legend_oi(f, 1000, 1040, [('latissimus-dorsi', 'spinous processes T7–T12, thoracolumbar fascia, iliac crest, ribs 9–12, inferior angle of the scapula', 'T7–T12 棘突、胸腰筋膜、髂嵴、第 9–12 肋、肩胛骨下角',
                                   'floor of the intertubercular sulcus of the humerus (on the front of the bone)', '肱骨结节间沟的沟底（在骨的前面）')])
        f.save('胸大肌与背阔肌起点与止点')
