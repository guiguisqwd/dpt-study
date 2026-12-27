"""Figures 10-13: courses of the terminal nerves of both plexuses."""
from plexfig import *  # noqa: F401,F403

N2 = '#8f5f0a'   # second nerve: darker gold
N3 = '#e0b548'   # third nerve: light gold, drawn dashed
MUS = '#b0765c'


def nums(f, pts, col, dx=24, dy=0):
    for k, p in enumerate(pts, 1):
        num(f, p, k, col, dx=dx[k - 1] if isinstance(dx, list) else dx, dy=dy[k - 1] if isinstance(dy, list) else dy)


def register(fig):

    @fig('10')
    def front_arm():
        f = Fig('10', 1900, 1480, 'Musculocutaneous, median and ulnar nerves (right upper limb, anterior view)', '肌皮神经、正中神经与尺神经（右上肢前面观）')
        panel(f, 320, 120, 600, 1260)
        st = Stage(f, 'ant', -0.185, -1.09, 600, 760, 1560)
        upper(st, neck=True, ribs=False)
        st.shape('Flexor retinaculum of wrist', LIG, tint(LIG), 1.2, op=0.8, outer=True)
        st.cord('Brachial artery', ARTERY, 2.4, op=0.6)
        lat = [st.P([-0.11, 1.4, 0]), st.P([-0.14, 1.372, 0])]
        cord(f, lat + [st.P([-0.158, 1.34, 0])] + part(st, 'Musculocutaneous nerve'), NERVE, 3.6)
        st.cord('Lateral antebrachial cutaneous nerve', NERVE, 2.6, dash='9 5')
        cord(f, [lat[1], st.P([-0.15, 1.345, 0])] + part(st, 'Median nerve', hi=1.33), N2, 3.8)
        st.cord('Anterior interosseous nerve of forearm', N2, 2.4, dash='9 5')
        st.cord('Ulnar nerve', N3, 3.8)
        f.raw('')
        f.end()
        nums(f, [lat[0], st.P([-0.158, 1.34, 0]), aty(st, 'Musculocutaneous nerve', 1.2), aty(st, 'Lateral antebrachial cutaneous nerve', 1.0)], NERVE, dx=-26)
        nums(f, [st.P([-0.15, 1.345, 0]), aty(st, 'Median nerve', 1.2), aty(st, 'Median nerve', 1.06), aty(st, 'Median nerve', 0.96), aty(st, 'Median nerve', 0.85)], N2, dx=[34, -26, -26, -26, -26], dy=[14, 0, 0, 0, 0])
        nums(f, [aty(st, 'Ulnar nerve', 1.38), aty(st, 'Ulnar nerve', 1.22), aty(st, 'Ulnar nerve', 1.1), aty(st, 'Ulnar nerve', 1.0), aty(st, 'Ulnar nerve', 0.885)], shade(N3, 0.85), dx=26)
        spread(f, 300, [(('Musculocutaneous nerve', NERVE), '肌皮神经', aty(st, 'Musculocutaneous nerve', 1.26)),
                        (('Lateral cutaneous nerve of the forearm', NERVE), '前臂外侧皮神经', aty(st, 'Lateral antebrachial cutaneous nerve', 0.96)),
                        (('Median nerve', N2), '正中神经', aty(st, 'Median nerve', 1.14)),
                        (('Anterior interosseous nerve', N2), '骨间前神经', aty(st, 'Anterior interosseous nerve of forearm', 1.0)),
                        (('Flexor retinaculum', LIG), '屈肌支持带', mid(st, 'Flexor retinaculum of wrist'))], 84, 300, 1340, anchor='end', size=14)
        spread(f, 940, [(('Ulnar nerve', shade(N3, 0.8)), '尺神经', aty(st, 'Ulnar nerve', 1.3)),
                        ('Medial epicondyle of the humerus', '肱骨内上髁', ext(st, 'Humerus', 'right', 1.08, 1.14)),
                        (('Brachial artery', ARTERY), '肱动脉', aty(st, 'Brachial artery', 1.18)),
                        ('Pisiform', '豌豆骨', mid(st, 'Pisiform bone'))], 84, 300, 1340, size=14)
        y = steps_card(f, 1200, 120, 660, 'Musculocutaneous nerve (C5–C7)', '肌皮神经（C5–C7）', NERVE, [
            ('Leaves the lateral cord of the brachial plexus.', '发自臂丛外侧束。'),
            ('Pierces coracobrachialis.', '穿过喙肱肌。'),
            ('Runs down between biceps brachii and brachialis and supplies all three muscles.', '在肱二头肌和肱肌之间下行，支配这三块肌。'),
            ('Continues as the lateral cutaneous nerve of the forearm.', '延续为前臂外侧皮神经。')])
        y = steps_card(f, 1200, y, 660, 'Median nerve (C6–T1)', '正中神经（C6–T1）', N2, [
            ('Formed by one root from the lateral cord and one from the medial cord.', '由外侧束和内侧束各发一根合成。'),
            ('Runs down the arm with the brachial artery and crosses it from lateral to medial.', '伴肱动脉沿上臂下行，从外侧跨到内侧。'),
            ('Enters the forearm between the two heads of pronator teres and gives off the anterior interosseous nerve.', '从旋前圆肌两头之间进入前臂，发出骨间前神经。'),
            ('Runs down the forearm between the superficial and deep finger flexors.', '在指浅屈肌和指深屈肌之间沿前臂下行。'),
            ('Passes through the carpal tunnel, under the flexor retinaculum, into the hand.', '经屈肌支持带深面的腕管入手。')])
        steps_card(f, 1200, y, 660, 'Ulnar nerve (C8–T1)', '尺神经（C8–T1）', shade(N3, 0.8), [
            ('Leaves the medial cord of the brachial plexus.', '发自臂丛内侧束。'),
            ('Runs down the medial side of the arm and passes to the back of it at mid-arm.', '沿上臂内侧下行，在上臂中部转到后面。'),
            ('Passes behind the medial epicondyle in the cubital tunnel.', '在内上髁后方经过肘管。'),
            ('Enters the forearm between the two heads of flexor carpi ulnaris and runs down under that muscle.', '从尺侧腕屈肌两头之间进入前臂，在该肌深面下行。'),
            ('Enters the hand beside the pisiform, superficial to the flexor retinaculum.', '在豌豆骨旁、屈肌支持带浅面入手。')])
        f.save('肌皮神经正中神经与尺神经走行')

    @fig('11')
    def back_arm():
        f = Fig('11', 1900, 1480, 'Axillary and radial nerves (right upper limb, posterior view)', '腋神经与桡神经（右上肢后面观）')
        panel(f, 320, 120, 600, 1260)
        st = Stage(f, 'post', 0.185, -1.09, 640, 760, 1560)
        upper(st, neck=True, ribs=False)
        st.shape('Supinator', MUS, tint(MUS), 1.2, op=0.5, outer=True)
        st.cord('Posterior cord of brachial plexus', NERVE, 3.6)
        pc = st.P([-0.122, 1.379, 0])
        ax = [pc, st.P([-0.15, 1.36, 0]), st.P([-0.163, 1.351, 0]), st.P([-0.185, 1.352, 0]), st.P([-0.2, 1.345, 0])]
        cord(f, ax, N2, 3.4)
        st.cord('Radial nerve', NERVE, 3.8)
        st.cord('Superficial branch of radial nerve', NERVE, 2.6, dash='9 5', splines=[0])
        st.cord('Deep branch of radial nerve', NERVE, 3.2)
        f.end()
        nums(f, [pc, ax[2], ax[4]], N2, dx=[0, 0, 26], dy=[-26, -26, 0])
        nums(f, [aty(st, 'Radial nerve', 1.32), aty(st, 'Radial nerve', 1.24), aty(st, 'Radial nerve', 1.13), aty(st, 'Radial nerve', 1.092), aty(st, 'Deep branch of radial nerve', 1.04), aty(st, 'Deep branch of radial nerve', 0.93)], NERVE, dx=-26)
        spread(f, 300, [('Medial epicondyle of the humerus', '肱骨内上髁', ext(st, 'Humerus', 'left', 1.08, 1.14)),
                        (('Radial nerve', NERVE), '桡神经', aty(st, 'Radial nerve', 1.3)),
                        (('Superficial branch of the radial nerve', NERVE), '桡神经浅支', aty(st, 'Superficial branch of radial nerve', 0.95, 0))], 84, 300, 1340, anchor='end', size=14)
        spread(f, 940, [(('Axillary nerve', N2), '腋神经', ax[3]),
                        ('Surgical neck of the humerus', '肱骨外科颈', ext(st, 'Humerus', 'right', 1.34, 1.35)),
                        ('Radial groove', '桡神经沟', aty(st, 'Radial nerve', 1.21)),
                        (('Supinator', MUS), '旋后肌', mid(st, 'Supinator')),
                        (('Deep branch, then posterior interosseous nerve', NERVE), '深支，延续为骨间后神经', aty(st, 'Deep branch of radial nerve', 0.98))], 84, 300, 1340, size=14)
        y = steps_card(f, 1200, 120, 660, 'Axillary nerve (C5–C6)', '腋神经（C5–C6）', N2, [
            ('Leaves the posterior cord of the brachial plexus.', '发自臂丛后束。'),
            ('Passes backward through the quadrangular space and winds around the surgical neck of the humerus.', '向后穿四边孔，绕过肱骨外科颈。'),
            ('Supplies deltoid and teres minor and ends as a cutaneous nerve over the lower deltoid.', '支配三角肌和小圆肌，终支为三角肌下部表面的皮神经。')])
        steps_card(f, 1200, y, 660, 'Radial nerve (C5–T1)', '桡神经（C5–T1）', NERVE, [
            ('Continues the posterior cord behind the axillary artery and gives branches to triceps brachii.', '在腋动脉后方延续自后束，发支到肱三头肌。'),
            ('Winds around the back of the humerus in the radial groove.', '在桡神经沟内绕过肱骨后面。'),
            ('Pierces the lateral intermuscular septum and comes to the front of the lateral epicondyle.', '穿外侧肌间隔，来到外上髁前方。'),
            ('Divides into a superficial branch (skin) and a deep branch (muscles).', '分为浅支（皮肤）和深支（肌肉）。'),
            ('The deep branch passes through supinator.', '深支穿过旋后肌。'),
            ('It continues as the posterior interosseous nerve to the extensors of the fingers and thumb.', '延续为骨间后神经，支配伸指和伸拇的肌肉。')])
        f.save('腋神经与桡神经走行')

    @fig('12')
    def front_leg():
        f = Fig('12', 1900, 1480, 'Femoral, obturator and lateral cutaneous nerves (right lower limb, anterior view)', '股神经、闭孔神经与股外侧皮神经（右下肢前面观）')
        panel(f, 280, 120, 600, 1260)
        st = Stage(f, 'ant', -0.085, -0.58, 580, 750, 1060)
        lower(st)
        st.shape('Inguinal ligament', LIG, tint(LIG), 1.2, op=0.85, outer=True)
        st.cord('Femoral artery', ARTERY, 2.4, op=0.6)
        st.cord('Lateral femoral cutaneous nerve', N3, 3.2, splines=[0])
        st.cord('Femoral nerve', NERVE, 4); st.cord('Anterior cutaneous branches of femoral nerve', NERVE, 2.2, dash='9 5')
        st.cord('Saphenous nerve', NERVE, 2.8, splines=[0, 1], dash='9 5')
        st.cord('Obturator nerve', N2, 3.6); st.cord('Anterior branch of obturator nerve', N2, 2.8); st.cord('Posterior branch of obturator nerve', N2, 2.4, dash='9 5')
        f.end()
        nums(f, [aty(st, 'Femoral nerve', 1.0, 0), aty(st, 'Femoral nerve', 0.9, 0), aty(st, 'Femoral nerve', 0.8, 0), aty(st, 'Saphenous nerve', 0.6, 0), aty(st, 'Saphenous nerve', 0.12, 1)], NERVE, dx=[-28, -30, -30, 28, 28])
        nums(f, [aty(st, 'Obturator nerve', 1.03, 1), aty(st, 'Obturator nerve', 0.9, 1), aty(st, 'Anterior branch of obturator nerve', 0.78)], N2, dx=[28, 34, 28])
        nums(f, [aty(st, 'Lateral femoral cutaneous nerve', 1.02, 0), aty(st, 'Lateral femoral cutaneous nerve', 0.94, 0), aty(st, 'Lateral femoral cutaneous nerve', 0.7, 0)], shade(N3, 0.85), dx=-26)
        spread(f, 260, [(('Lateral cutaneous nerve of the thigh', shade(N3, 0.8)), '股外侧皮神经', aty(st, 'Lateral femoral cutaneous nerve', 0.8, 0)),
                        ('Anterior superior iliac spine', '髂前上棘', ext(st, 'Inguinal ligament', 'left')),
                        (('Femoral nerve', NERVE), '股神经', aty(st, 'Femoral nerve', 0.85, 0)),
                        (('Saphenous nerve', NERVE), '隐神经', aty(st, 'Saphenous nerve', 0.3, 1))], 84, 250, 1340, anchor='end', size=14)
        spread(f, 900, [(('Obturator nerve', N2), '闭孔神经', aty(st, 'Obturator nerve', 0.96, 1)),
                        (('Inguinal ligament', LIG), '腹股沟韧带', mid(st, 'Inguinal ligament')),
                        ('Obturator foramen', '闭孔', mid(st, 'Obturator membrane')),
                        (('Femoral artery', ARTERY), '股动脉', aty(st, 'Femoral artery', 0.7)),
                        ('Medial malleolus', '内踝', ext(st, 'Tibia', 'bottom'))], 84, 250, 1340, size=14)
        y = steps_card(f, 1200, 120, 660, 'Femoral nerve (L2–L4)', '股神经（L2–L4）', NERVE, [
            ('Forms inside psoas major and leaves its lateral border.', '在腰大肌内形成，从其外侧缘穿出。'),
            ('Passes under the inguinal ligament, lateral to the femoral artery.', '在股动脉外侧，经腹股沟韧带深面进入大腿。'),
            ('Divides in the femoral triangle into branches to quadriceps femoris, sartorius and pectineus and to the skin of the front of the thigh.', '在股三角内分支到股四头肌、缝匠肌、耻骨肌和大腿前面的皮肤。'),
            ('Its longest branch, the saphenous nerve, runs through the adductor canal with the femoral artery.', '最长的分支隐神经伴股动脉穿过收肌管。'),
            ('The saphenous nerve supplies the skin of the medial leg as far as the medial malleolus.', '隐神经分布于小腿内侧直到内踝的皮肤。')])
        y = steps_card(f, 1200, y, 660, 'Obturator nerve (L2–L4)', '闭孔神经（L2–L4）', N2, [
            ('Leaves the medial border of psoas major.', '从腰大肌内侧缘穿出。'),
            ('Runs along the side wall of the pelvis and leaves it through the obturator canal.', '沿骨盆侧壁走行，经闭膜管出骨盆。'),
            ('Divides into an anterior and a posterior branch, which supply the adductor muscles and a patch of skin on the medial thigh.', '分为前支和后支，支配内收肌群和大腿内侧的一小片皮肤。')])
        steps_card(f, 1200, y, 660, 'Lateral cutaneous nerve of the thigh (L2–L3)', '股外侧皮神经（L2–L3）', shade(N3, 0.8), [
            ('Leaves the lateral border of psoas major and crosses iliacus.', '从腰大肌外侧缘穿出，跨过髂肌。'),
            ('Passes under the lateral end of the inguinal ligament, just medial to the anterior superior iliac spine.', '在髂前上棘内侧，从腹股沟韧带外侧端的深面穿过。'),
            ('Supplies the skin of the outer thigh; it has no motor fibres.', '分布于大腿外侧的皮肤；不含运动纤维。')])
        f.save('股神经闭孔神经与股外侧皮神经走行')

    @fig('13')
    def back_leg():
        f = Fig('13', 1900, 1480, 'Sciatic, tibial and common fibular nerves (right lower limb, posterior view)', '坐骨神经、胫神经与腓总神经（右下肢后面观）')
        panel(f, 280, 120, 600, 1260)
        st = Stage(f, 'post', 0.085, -0.58, 560, 750, 1060)
        lower(st)
        st.shape('Piriformis muscle', MUS, tint(MUS), 1.2, op=0.6, outer=True)
        st.shape('Flexor retinaculum of ankle', LIG, tint(LIG), 1.2, op=0.8, outer=True)
        st.cord('Superior gluteal nerve', N3, 2.6, splines=[0, 2])
        cord(f, part(st, 'Sciatic nerve', hi=0.93), NERVE, 5)
        st.cord('Tibial nerve', NERVE, 4)
        st.cord('Medial plantar nerve', NERVE, 2.2, dash='7 4'); st.cord('Lateral plantar nerve', NERVE, 2.2, dash='7 4')
        st.cord('Common fibular nerve', N2, 3.8)
        st.cord('Superficial fibular nerve', N2, 2.6, dash='9 5'); st.cord('Deep fibular nerve', N2, 2.6, dash='3 5')
        f.end()
        nums(f, [aty(st, 'Sciatic nerve', 0.89, 0), aty(st, 'Sciatic nerve', 0.82, 0), aty(st, 'Sciatic nerve', 0.68, 0), aty(st, 'Sciatic nerve', 0.545, 0)], NERVE, dx=-26)
        nums(f, [aty(st, 'Tibial nerve', 0.47), aty(st, 'Tibial nerve', 0.33), aty(st, 'Tibial nerve', 0.085), aty(st, 'Lateral plantar nerve', 0.03)], shade(NERVE, 0.85), dx=-26)
        nums(f, [aty(st, 'Common fibular nerve', 0.47), aty(st, 'Common fibular nerve', 0.39), aty(st, 'Superficial fibular nerve', 0.25)], N2, dx=26)
        spread(f, 260, [(('Piriformis', MUS), '梨状肌', mid(st, 'Piriformis muscle')),
                        (('Sciatic nerve', NERVE), '坐骨神经', aty(st, 'Sciatic nerve', 0.75, 0)),
                        (('Tibial nerve', NERVE), '胫神经', aty(st, 'Tibial nerve', 0.4)),
                        ('Medial malleolus', '内踝', ext(st, 'Tibia', 'bottom')),
                        (('Flexor retinaculum of the ankle', LIG), '踝屈肌支持带', mid(st, 'Flexor retinaculum of ankle'))], 84, 250, 1340, anchor='end', size=14)
        spread(f, 900, [(('Superior gluteal nerve', shade(N3, 0.8)), '臀上神经', st.P([-0.1, 0.915, 0])),
                        (('Common fibular nerve', N2), '腓总神经', aty(st, 'Common fibular nerve', 0.5)),
                        ('Neck of the fibula', '腓骨颈', ext(st, 'Fibula', 'right', 0.375, 0.39)),
                        (('Superficial fibular nerve', N2), '腓浅神经', aty(st, 'Superficial fibular nerve', 0.3)),
                        (('Deep fibular nerve (in front of the leg)', N2), '腓深神经（在小腿前面）', aty(st, 'Deep fibular nerve', 0.18))], 84, 250, 1340, size=14)
        y = steps_card(f, 1200, 120, 660, 'Sciatic nerve (L4–S3)', '坐骨神经（L4–S3）', NERVE, [
            ('Leaves the pelvis through the greater sciatic foramen, below piriformis.', '经坐骨大孔、梨状肌下方出骨盆。'),
            ('Runs down deep to gluteus maximus, midway between the ischial tuberosity and the greater trochanter.', '在臀大肌深面下行，位于坐骨结节与大转子连线的中点。'),
            ('Runs down the back of the thigh and supplies the hamstrings.', '沿大腿后面下行，支配腘绳肌。'),
            ('Divides above the popliteal fossa into the tibial and the common fibular nerve.', '在腘窝上方分为胫神经和腓总神经。')])
        y = steps_card(f, 1200, y, 660, 'Tibial nerve (L4–S3)', '胫神经（L4–S3）', shade(NERVE, 0.85), [
            ('Runs straight down the middle of the popliteal fossa.', '沿腘窝正中垂直下行。'),
            ('Passes deep to soleus and runs down the calf, supplying its muscles.', '进入比目鱼肌深面，沿小腿后面下行并支配小腿后群肌。'),
            ('Passes behind the medial malleolus through the tarsal tunnel, under the flexor retinaculum.', '在内踝后方、屈肌支持带深面穿过踝管。'),
            ('Divides into the medial and lateral plantar nerves of the sole.', '分为足底内侧神经和足底外侧神经。')])
        steps_card(f, 1200, y, 660, 'Common fibular nerve (L4–S2)', '腓总神经（L4–S2）', N2, [
            ('Follows the medial edge of the biceps femoris tendon along the outer side of the popliteal fossa.', '沿腘窝外侧、股二头肌腱内侧缘下行。'),
            ('Winds around the neck of the fibula, directly on the bone.', '紧贴骨面绕过腓骨颈。'),
            ('Divides into the superficial fibular nerve (evertors; skin of the top of the foot) and the deep fibular nerve (dorsiflexors; skin between the first two toes).', '分为腓浅神经（外翻肌；足背皮肤）和腓深神经（背屈肌；第 1、2 趾之间的皮肤）。')])
        f.save('坐骨神经胫神经与腓总神经走行')
