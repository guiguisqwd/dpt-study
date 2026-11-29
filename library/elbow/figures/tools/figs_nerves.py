"""Figures 07-09: the four nerves that cross the elbow, and the cubital fossa."""
from elbowfig import *  # noqa: F401,F403

N2 = '#8f5f0a'  # second nerve in a figure: darker gold


def register(fig):

    @fig('07')
    def front_nerves():
        f = Fig('07', 1900, 1330, 'Musculocutaneous and median nerves (right arm, anterior view)', '肌皮神经与正中神经（右臂前面观）')
        clip_begin(f, 40, 130, 1040, 1110)
        st = Stage(f, 'ant', -0.185, -1.175, 560, 690, 1950)
        limb(st, scapula=True)
        st.muscle('coracobrachialis', op=0.4); st.muscle('pronator-teres', op=0.4)
        st.muscle('biceps-brachii', fill=False, dash='6 5', op=0.5, w=1.2)
        st.cord('Brachial artery', ARTERY, 2.5, op=0.75)
        cord(f, [st.P([-0.111, 1.389, -0.02]), st.P([-0.150, 1.345, -0.01]), st.P([-0.175, 1.31, -0.009])], NERVE, 3.5)
        st.cord('Musculocutaneous nerve', NERVE, 3.5); st.cord('Lateral antebrachial cutaneous nerve', NERVE, 2.6, dash='9 5')
        st.cord('Median nerve', N2, 3.5); st.cord('Anterior interosseous nerve of forearm', N2, 2.4, dash='9 5')
        f.end()
        mc = [st.P([-0.125, 1.375, 0]), st.P([-0.163, 1.325, 0]), on(st, 'Musculocutaneous nerve', 0.45), on(st, 'Musculocutaneous nerve', 0.97), on(st, 'Lateral antebrachial cutaneous nerve', 0.5)]
        for k, p in enumerate(mc, 1): num(f, p, k, NERVE, dx=-22)
        md = [on(st, 'Median nerve', 0.03), on(st, 'Median nerve', 0.3), on(st, 'Median nerve', 0.52), on(st, 'Median nerve', 0.62), on(st, 'Anterior interosseous nerve of forearm', 0.5)]
        for k, p in enumerate(md, 1): num(f, p, k, N2, dx=22)
        spread(f, 50, [(('Musculocutaneous nerve', NERVE), '肌皮神经', on(st, 'Musculocutaneous nerve', 0.2)), (('Biceps brachii (outline)', COLOR['biceps-brachii']), '肱二头肌（轮廓）', st.P([-0.222, 1.2, 0])),
                       (('Lateral cutaneous nerve of the forearm', NERVE), '前臂外侧皮神经', on(st, 'Lateral antebrachial cutaneous nerve', 0.8))], 80, 200, 1200)
        spread(f, 800, [(('Coracobrachialis', COLOR['coracobrachialis']), '喙肱肌', mid(st, 'Coracobrachialis muscle')), (('Median nerve', N2), '正中神经', on(st, 'Median nerve', 0.4)), (('Brachial artery', ARTERY), '肱动脉', on(st, 'Brachial artery', 0.6)),
                        ('Medial epicondyle', '内上髁', st.P(lmp('medial-epicondyle'))), (('Pronator teres', COLOR['pronator-teres']), '旋前圆肌', mid(st, 'Superficial head of pronator teres')),
                        (('Anterior interosseous nerve', N2), '骨间前神经', on(st, 'Anterior interosseous nerve of forearm', 0.8))], 80, 200, 1200)
        y = steps_card(f, 1130, 140, 730, 'Musculocutaneous nerve (C5–C7)', '肌皮神经（C5–C7）', NERVE, [
            ('Leaves the lateral cord of the brachial plexus.', '发自臂丛外侧束。'),
            ('Pierces coracobrachialis and supplies it.', '穿过喙肱肌并支配它。'),
            ('Runs down between biceps brachii and brachialis and supplies both.', '在肱二头肌和肱肌之间下行，支配这两块肌。'),
            ('Pierces the deep fascia lateral to the biceps tendon, just above the elbow.', '在肘上方、肱二头肌腱外侧穿出深筋膜。'),
            ('Continues as the lateral cutaneous nerve of the forearm.', '延续为前臂外侧皮神经。')])
        steps_card(f, 1130, y + 6, 730, 'Median nerve (C6–T1)', '正中神经（C6–T1）', N2, [
            ('Formed by a root from the lateral cord and a root from the medial cord.', '由外侧束和内侧束各发一根合成。'),
            ('Runs down the arm with the brachial artery and crosses in front of it from lateral to medial.', '伴肱动脉下行，从其前方由外侧跨到内侧。'),
            ('Enters the cubital fossa medial to the artery, under the bicipital aponeurosis.', '在动脉内侧、肱二头肌腱膜深面进入肘窝。'),
            ('Leaves the fossa between the two heads of pronator teres.', '从旋前圆肌两头之间离开肘窝。'),
            ('Gives off the anterior interosseous nerve.', '发出骨间前神经。')])
        f.save('肌皮神经与正中神经走行')

    @fig('08')
    def back_nerves():
        f = Fig('08', 1960, 1330, 'Radial and ulnar nerves (right arm)', '桡神经与尺神经（右臂）')
        title(f, 330, 130, 'Posterior view', '后面观')
        clip_begin(f, 30, 170, 640, 1060)
        st = Stage(f, 'post', 0.19, -1.195, 340, 700, 2050)
        limb(st, scapula=True)
        st.muscle('triceps-brachii', fill=False, dash='6 5', op=0.5, w=1.2)
        st.cord('Posterior cord of brachial plexus', NERVE, 3.5); st.cord('Radial nerve', NERVE, 3.5); st.cord('Ulnar nerve', N2, 3.5)
        f.end()
        for k, p in [(1, on(st, 'Radial nerve', 0.05)), (2, st.P(PT['Radial groove'])), (3, on(st, 'Radial nerve', 0.8))]: num(f, p, k, NERVE, dx=24)
        for k, p in [(1, on(st, 'Ulnar nerve', 0.2)), (2, on(st, 'Ulnar nerve', 0.42)), (3, st.P([-0.2, 1.1, -0.04]))]: num(f, p, k, N2, dx=-24)
        spread(f, 40, [(('Ulnar nerve', N2), '尺神经', on(st, 'Ulnar nerve', 0.33)), ('Medial epicondyle', '内上髁', st.P(lmp('medial-epicondyle'))), ('Olecranon', '鹰嘴', st.P([-0.214, 1.1, -0.055]))], 80, 600, 1200)
        spread(f, 480, [(('Radial nerve', NERVE), '桡神经', on(st, 'Radial nerve', 0.45)), (('Triceps brachii (outline)', COLOR['triceps-brachii']), '肱三头肌（轮廓）', st.P([-0.2, 1.2, 0])),
                        ('Lateral epicondyle', '外上髁', st.P(lmp('lateral-epicondyle')))], 80, 420, 1200)
        title(f, 990, 130, 'Anterior view of the elbow', '肘部前面观')
        clip_begin(f, 690, 170, 600, 1060)
        st = Stage(f, 'ant', -0.224, -1.045, 1000, 700, 4000)
        limb(st)
        st.muscle('supinator', op=0.45)
        st.cord('Radial nerve', NERVE, 3.5); st.cord('Deep branch of radial nerve', NERVE, 3.2); st.cord('Superficial branch of radial nerve', NERVE, 2.6, dash='9 5', splines=[0])
        st.cord('Ulnar nerve', N2, 3.5, dash='3 6')
        f.end()
        for k, p in [(4, on(st, 'Radial nerve', 0.93)), (5, st.P([-0.234, 1.092, -0.017])), (6, on(st, 'Deep branch of radial nerve', 0.22))]: num(f, p, k, NERVE, dx=-26)
        num(f, on(st, 'Ulnar nerve', 0.7), 4, N2, dx=28)
        spread(f, 700, [('Lateral epicondyle', '外上髁', st.P(lmp('lateral-epicondyle'))), (('Supinator', COLOR['supinator']), '旋后肌', st.P([-0.256, 1.05, 0])), (('Superficial branch', NERVE), '浅支', on(st, 'Superficial branch of radial nerve', 0.3)),
                        (('Deep branch', NERVE), '深支', on(st, 'Deep branch of radial nerve', 0.4))], 80, 300, 1200, size=13)
        label(f, 1150, 560, 'Ulnar nerve (behind)', '尺神经（在骨后方）', N2, 'start', 13)
        y = steps_card(f, 1320, 140, 610, 'Radial nerve (C5–T1)', '桡神经（C5–T1）', NERVE, [
            ('Continues from the posterior cord of the brachial plexus.', '延续自臂丛后束。'),
            ('Runs obliquely in the radial groove on the back of the humerus.', '在肱骨后面的桡神经沟内斜行。'),
            ('Pierces the lateral intermuscular septum to reach the front.', '穿过外侧肌间隔到前方。'),
            ('Passes in front of the lateral epicondyle, between brachioradialis and brachialis.', '经外上髁前方，在肱桡肌和肱肌之间。'),
            ('Divides into a superficial branch and a deep branch.', '分为浅支和深支。'),
            ('The deep branch passes through supinator and becomes the posterior interosseous nerve.', '深支穿过旋后肌，成为骨间后神经。')])
        steps_card(f, 1320, y + 6, 610, 'Ulnar nerve (C8–T1)', '尺神经（C8–T1）', N2, [
            ('Continues from the medial cord and runs down the medial side of the arm.', '延续自内侧束，沿上臂内侧下行。'),
            ('Pierces the medial intermuscular septum at mid-arm.', '在上臂中部穿过内侧肌间隔。'),
            ('Passes behind the medial epicondyle in the cubital tunnel.', '在肘管内经内上髁后方。'),
            ('Enters the forearm between the two heads of flexor carpi ulnaris.', '从尺侧腕屈肌两头之间进入前臂。')])
        f.save('桡神经与尺神经走行')

    @fig('09')
    def cubital_fossa():
        f = Fig('09', 1900, 1250, 'Cubital fossa: borders and contents (right elbow, anterior view)', '肘窝的边界与内容（右肘前面观）')
        clip_begin(f, 40, 130, 1100, 1030)
        st = Stage(f, 'ant', -0.221, -1.088, 590, 640, 6200)
        limb(st)
        st.muscle('brachialis', op=0.3); st.muscle('supinator', op=0.3)
        st.muscle('brachioradialis', op=0.7); st.muscle('pronator-teres', op=0.7, parts=['Superficial head of pronator teres'])
        st.muscle('biceps-brachii', op=0.8)
        le, me, apex = st.P(lmp('lateral-epicondyle')), st.P(lmp('medial-epicondyle')), st.P([-0.243, 1.038, 0])
        f.path('M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' % (*le, *me, *apex), INK, 2.4, dash='10 7', rough=False)
        st.cord('Radial nerve', NERVE, 4); st.cord('Deep branch of radial nerve', NERVE, 3); st.cord('Superficial branch of radial nerve', NERVE, 2.6, splines=[0])
        st.cord('Brachial artery', ARTERY, 4.5); st.cord('Radial artery', ARTERY, 3.2); st.cord('Ulnar artery', ARTERY, 3.2)
        st.cord('Median nerve', NERVE, 4)
        f.end()
        yl = 1.104
        sites = [st.P([-0.238, yl, 0]), st.P([-0.2215, yl, 0]), on(st, 'Brachial artery', 0.93), on(st, 'Median nerve', 0.515)]
        for k, p in enumerate(sites, 1): num(f, p, k, INK, dy=-34 if k % 2 else 34)
        spread(f, 50, [('Lateral epicondyle', '外上髁', le), (('Brachioradialis: lateral border', COLOR['brachioradialis']), '肱桡肌：外侧界', st.P([-0.256, 1.075, 0])),
                       (('Supinator and brachialis: floor', COLOR['supinator']), '旋后肌和肱肌：底', st.P([-0.243, 1.07, 0])), ('Apex', '尖', apex)], 82, 200, 1120)
        spread(f, 880, [('Base: line between the epicondyles', '底边：两上髁的连线', lerp(le, me, 0.8)), ('Medial epicondyle', '内上髁', me), (('Pronator teres: medial border', COLOR['pronator-teres']), '旋前圆肌：内侧界', mid(st, 'Superficial head of pronator teres')),
                        (('Ulnar artery', ARTERY), '尺动脉', on(st, 'Ulnar artery', 0.2)), (('Radial artery', ARTERY), '桡动脉', on(st, 'Radial artery', 0.25))], 82, 200, 1120)
        y = steps_card(f, 1180, 140, 680, 'Contents, from lateral to medial', '内容：由外侧到内侧', INK, [
            ('Radial nerve, under the edge of brachioradialis; it divides here into superficial and deep branches.', '桡神经，在肱桡肌边缘深面；在此分为浅支和深支。'),
            ('Tendon of biceps brachii, the cord in the middle of the fossa.', '肱二头肌腱，肘窝中央的条索。'),
            ('Brachial artery, medial to the tendon; it divides into the radial and ulnar arteries at the apex.', '肱动脉，在肌腱内侧；在肘窝尖分为桡动脉和尺动脉。'),
            ('Median nerve, the most medial; it leaves between the two heads of pronator teres.', '正中神经，最靠内侧；从旋前圆肌两头之间离开。')])
        y = card(f, 1180, y, 680, 'Skin, fascia and the bicipital aponeurosis. The median cubital vein runs in the roof, superficial to the aponeurosis.',
                 '皮肤、筋膜和肱二头肌腱膜。肘正中静脉走在顶内，位于腱膜浅面。', INK, 14, ('Roof', '顶'))
        card(f, 1180, y, 680, 'Brachialis and supinator.', '肱肌和旋后肌。', INK, 14, ('Floor', '底'))
        f.save('肘窝的边界与内容')
