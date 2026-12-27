"""Figures 08-09: the ten key muscles (one for each limb level) with origin and insertion."""
from plexfig import *  # noqa: F401,F403


def tops(st, names, frac=0.06, n=3):
    pts = []
    for nm in names: pts += edge(st, nm, 'top', frac, n)
    return pts


def register(fig):

    @fig('08')
    def upper_keys():
        f = Fig('08', 1900, 1420, 'Key muscles of the upper limb: one for each level from C5 to T1 (right side)', '上肢关键肌：C5 至 T1 每个节段一块（右侧）')
        panel(f, 40, 170, 520, 1150, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.215, -1.07, 300, 760, 1480)
        upper(st, neck=False, ribs=False)
        st.muscle('flexor-digitorum-profundus', op=0.8); st.muscle('biceps-brachii', op=0.8); st.muscle('abductor-digiti-minimi', op=0.9)
        f.end()
        m = 'biceps-brachii'
        mark(f, [ext(st, 'Short head of biceps brachii', 'top')], LETTER[m], 'o'); mark(f, [ext(st, 'Long head of biceps brachii', 'top')], LETTER[m], 'o')
        mark(f, [ext(st, 'Short head of biceps brachii', 'bottom')], LETTER[m], 'i')
        m = 'flexor-digitorum-profundus'
        mark(f, edge(st, 'Flexor digitorum profundus', 'top', 0.3, 3), LETTER[m], 'o')
        mark(f, [mid(st, f'Distal phalanx of {k} finger of hand') for k in ('second', 'third', 'fourth', 'fifth')], LETTER[m], 'i')
        m = 'abductor-digiti-minimi'
        mark(f, [ext(st, 'Abductor digiti minimi of hand', 'top')], LETTER[m], 'o', at=(ext(st, 'Abductor digiti minimi of hand', 'top')[0] + 30, ext(st, 'Abductor digiti minimi of hand', 'top')[1] - 6))
        mark(f, [ext(st, 'Abductor digiti minimi of hand', 'bottom')], LETTER[m], 'i', at=(ext(st, 'Abductor digiti minimi of hand', 'bottom')[0] + 30, ext(st, 'Abductor digiti minimi of hand', 'bottom')[1]))
        label(f, 400, 1010, 'Pisiform', '豌豆骨', to=mid(st, 'Pisiform bone'))
        label(f, 60, 560, 'Biceps brachii', '肱二头肌', COLOR['biceps-brachii'], to=mid(st, 'Long head of biceps brachii'))
        label(f, 380, 800, 'Flexor digitorum profundus', '指深屈肌', COLOR['flexor-digitorum-profundus'], to=mid(st, 'Flexor digitorum profundus'), anchor='start', size=13)
        label(f, 400, 1120, 'Abductor digiti minimi', '小指展肌', COLOR['abductor-digiti-minimi'], to=mid(st, 'Abductor digiti minimi of hand'), size=13)
        panel(f, 590, 170, 520, 1150, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.215, -1.07, 850, 760, 1480)
        upper(sp, neck=False, ribs=False)
        sp.muscle('triceps-brachii', op=0.8); sp.muscle('extensor-carpi-radialis-longus', op=0.85)
        f.end()
        m = 'triceps-brachii'
        mark(f, [ext(sp, 'Long head of triceps brachii', 'top')], LETTER[m], 'o')
        mark(f, edge(sp, 'Lateral head of triceps brachii', 'top', 0.25, 3), LETTER[m], 'o')
        mark(f, [ext(sp, 'Ulna', 'top')], LETTER[m], 'i')
        m = 'extensor-carpi-radialis-longus'
        mark(f, [ext(sp, 'Extensor carpi radialis longus', 'top')], LETTER[m], 'o'); mark(f, [ext(sp, 'Extensor carpi radialis longus', 'bottom')], LETTER[m], 'i')
        label(f, 610, 640, 'Triceps brachii', '肱三头肌', COLOR['triceps-brachii'], to=mid(sp, 'Long head of triceps brachii'))
        label(f, 610, 900, 'Extensor carpi radialis longus', '桡侧腕长伸肌', COLOR['extensor-carpi-radialis-longus'], to=mid(sp, 'Extensor carpi radialis longus'), size=13)
        y = legend_oi(f, 1150, 190, [
            ('biceps-brachii', 'coracoid process (short head); supraglenoid tubercle (long head)', '喙突（短头）；盂上结节（长头）', 'radial tuberosity and the bicipital aponeurosis', '桡骨粗隆和肱二头肌腱膜'),
            ('extensor-carpi-radialis-longus', 'lateral supracondylar ridge of the humerus', '肱骨外侧髁上嵴', 'back of the base of the second metacarpal', '第 2 掌骨底背面'),
            ('triceps-brachii', 'infraglenoid tubercle (long head); back of the humerus (lateral and medial heads)', '盂下结节（长头）；肱骨后面（外侧头和内侧头）', 'olecranon of the ulna', '尺骨鹰嘴'),
            ('flexor-digitorum-profundus', 'front and medial side of the ulna and the interosseous membrane', '尺骨前面和内侧面及骨间膜', 'bases of the distal phalanges of the four fingers', '第 2–5 指远节指骨底'),
            ('abductor-digiti-minimi', 'pisiform', '豌豆骨', 'ulnar side of the base of the proximal phalanx of the little finger', '小指近节指骨底尺侧')])
        key_oi(f, 1150, y + 20, line=False)
        bullet_card(f, 1150, y + 70, 700, 'Test movement for each level', '每个节段的检查动作', INK, [
            ('C5 elbow flexion · C6 wrist extension · C7 elbow extension', 'C5 屈肘 · C6 伸腕 · C7 伸肘'),
            ('C8 flexion of the tip of the middle finger · T1 abduction of the little finger', 'C8 屈中指末节 · T1 小指外展')])
        f.save('上肢关键肌起点与止点')

    @fig('09')
    def lower_keys():
        f = Fig('09', 1900, 1480, 'Key muscles of the lower limb: one for each level from L2 to S1 (right side)', '下肢关键肌：L2 至 S1 每个节段一块（右侧）')
        panel(f, 40, 170, 560, 1210, 'Anterior view', '前面观')
        st = Stage(f, 'ant', -0.085, -0.58, 330, 790, 1020)
        lower(st)
        st.muscle('iliopsoas', op=0.75); st.muscle('quadriceps-femoris', op=0.75, parts=['Vastus lateralis muscle', 'Vastus medialis muscle', 'Rectus femoris muscle'])
        st.muscle('tibialis-anterior', op=0.85); st.muscle('extensor-hallucis-longus', op=0.9)
        st.bone('Patella', op=0.9, outer=True)
        f.end()
        m = 'iliopsoas'
        mark(f, edge(st, 'Psoas major', 'top', 0.45, 3), LETTER[m], 'o'); mark(f, edge(st, 'Iliacus muscle', 'top', 0.12, 3), LETTER[m], 'o')
        mark(f, [ext(st, 'Psoas major', 'bottom')], LETTER[m], 'i')
        m = 'quadriceps-femoris'
        mark(f, [ext(st, 'Rectus femoris muscle', 'top')], LETTER[m], 'o', at=(ext(st, 'Rectus femoris muscle', 'top')[0] - 30, ext(st, 'Rectus femoris muscle', 'top')[1]))
        mark(f, edge(st, 'Vastus lateralis muscle', 'top', 0.12, 2), LETTER[m], 'o')
        tt = ext(st, 'Patella', 'bottom'); mark(f, [(tt[0], tt[1] + 48)], LETTER[m], 'i')
        m = 'tibialis-anterior'
        mark(f, edge(st, 'Tibialis anterior muscle', 'top', 0.2, 2), LETTER[m], 'o'); mark(f, [ext(st, 'Tibialis anterior muscle', 'bottom')], LETTER[m], 'i')
        m = 'extensor-hallucis-longus'
        mark(f, [ext(st, 'Extensor hallucis longus', 'top')], LETTER[m], 'o', at=(ext(st, 'Extensor hallucis longus', 'top')[0] - 28, ext(st, 'Extensor hallucis longus', 'top')[1]))
        mark(f, [ext(st, 'Extensor hallucis longus', 'bottom')], LETTER[m], 'i', at=(ext(st, 'Extensor hallucis longus', 'bottom')[0] + 30, ext(st, 'Extensor hallucis longus', 'bottom')[1]))
        label(f, 60, 330, 'Iliopsoas', '髂腰肌', COLOR['iliopsoas'], to=mid(st, 'Iliacus muscle'))
        label(f, 60, 720, 'Quadriceps femoris', '股四头肌', COLOR['quadriceps-femoris'], to=mid(st, 'Vastus lateralis muscle'))
        label(f, 60, 1090, 'Tibialis anterior', '胫骨前肌', COLOR['tibialis-anterior'], to=mid(st, 'Tibialis anterior muscle'))
        label(f, 400, 1200, 'Extensor hallucis longus', '踇长伸肌', COLOR['extensor-hallucis-longus'], to=mid(st, 'Extensor hallucis longus'), size=13)
        panel(f, 630, 170, 480, 1210, 'Posterior view', '后面观')
        sp = Stage(f, 'post', 0.085, -0.58, 870, 790, 1020)
        lower(sp)
        sp.muscle('gastrocnemius', op=0.85, parts=['Lateral head of gastrocnemius', 'Medial head of gastrocnemius'])
        f.end()
        m = 'gastrocnemius'
        mark(f, [ext(sp, 'Medial head of gastrocnemius', 'top')], LETTER[m], 'o'); mark(f, [ext(sp, 'Lateral head of gastrocnemius', 'top')], LETTER[m], 'o')
        cal = mid(sp, 'Calcaneus')
        gb = ext(sp, 'Medial head of gastrocnemius', 'bottom')
        f.raw(f'<path d="M{gb[0] - 22:.1f},{gb[1]:.1f} L{cal[0] - 8:.1f},{cal[1] - 6:.1f} L{cal[0] + 8:.1f},{cal[1] - 6:.1f} L{gb[0] + 30:.1f},{gb[1]:.1f} Z" fill="#f1ece0" stroke="{COLOR[m]}" stroke-width="1.3" opacity="0.9"/>')
        mark(f, [cal], LETTER[m], 'i')
        label(f, 650, 1020, 'Gastrocnemius', '腓肠肌', COLOR[m], to=mid(sp, 'Medial head of gastrocnemius'))
        label(f, 940, 1230, 'Calcaneal tendon', '跟腱', to=(cal[0] + 6, cal[1] - 90), size=13)
        y = legend_oi(f, 1150, 190, [
            ('iliopsoas', 'lumbar vertebrae from T12 to L4 (psoas major); iliac fossa (iliacus)', 'T12 至 L4 的腰椎（腰大肌）；髂窝（髂肌）', 'lesser trochanter of the femur', '股骨小转子'),
            ('quadriceps-femoris', 'anterior inferior iliac spine (rectus femoris); shaft of the femur (three vasti)', '髂前下棘（股直肌）；股骨体（三块股肌）', 'patella, then the tibial tuberosity through the patellar ligament', '髌骨，再经髌韧带止于胫骨粗隆'),
            ('tibialis-anterior', 'lateral condyle and lateral surface of the tibia', '胫骨外侧髁和外侧面', 'medial cuneiform and the base of the first metatarsal', '内侧楔骨和第 1 跖骨底'),
            ('extensor-hallucis-longus', 'medial surface of the shaft of the fibula', '腓骨体内侧面', 'base of the distal phalanx of the great toe', '踇趾远节趾骨底'),
            ('gastrocnemius', 'back of the medial and lateral femoral condyles', '股骨内、外侧髁后面', 'back of the calcaneus through the calcaneal tendon', '经跟腱止于跟骨后面')])
        key_oi(f, 1150, y + 20, line=False)
        bullet_card(f, 1150, y + 70, 700, 'Test movement for each level', '每个节段的检查动作', INK, [
            ('L2 hip flexion · L3 knee extension · L4 ankle dorsiflexion', 'L2 屈髋 · L3 伸膝 · L4 踝背屈'),
            ('L5 extension of the great toe · S1 ankle plantar flexion', 'L5 伸踇趾 · S1 踝跖屈')])
        f.save('下肢关键肌起点与止点')
