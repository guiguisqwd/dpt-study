"""Figures 08-09: nerves of the shoulder girdle drawn on the body (AN-04, AN-12). Nerve centre lines come from the model."""
from girdlefig import *  # noqa: F401,F403
from figs_bones import ridge

DSN = '#9a5b12'


def register(fig):

    @fig('08')
    def accessory_dorsal_scapular():
        f = Fig('08', 1900, 1240, 'Course of the accessory nerve and the dorsal scapular nerve (right side, posterior view)', '副神经与肩胛背神经的走行（右侧，后面观）')
        clip_begin(f, 340, 150, 820, 880)
        st = Stage(f, 'post', 0.05, -1.42, 720, 600, 2400)
        torso(st, ribs=8, rib_op=0.5)
        st.muscle('rhomboid-major', op=0.45); st.muscle('rhomboid-minor', op=0.45); st.muscle('levator-scapulae', op=0.45)
        for part in ('trapezius-lower', 'trapezius-middle', 'trapezius-upper'): st.muscle(part, fill=False, dash='8 5', op=0.9)
        ridge(f, st, 0.5)
        for k in range(7): st.cord('Roots of brachial plexus', w=2.5, splines=[k], op=0.55)
        st.cord('Dorsal scapular nerve', col=DSN, w=3.5)
        st.cord('Accessory nerve (XI)', w=3.5, splines=[0, 2])
        f.end()
        acc = [on(st, 'Accessory nerve (XI)', 0.05, 0), on(st, 'Accessory nerve (XI)', 0.6, 0), on(st, 'Accessory nerve (XI)', 0.3, 2), on(st, 'Accessory nerve (XI)', 0.75, 2)]
        dsn = [on(st, 'Dorsal scapular nerve', 0.0), on(st, 'Dorsal scapular nerve', 0.25), on(st, 'Dorsal scapular nerve', 0.5), on(st, 'Dorsal scapular nerve', 0.85)]
        for k, p in enumerate(acc, 1): num(f, p, k, NERVE, -22, 0)
        for k, p in enumerate(dsn, 1): num(f, p, k, DSN, 24, 6)
        spread(f, 40, [(('Accessory nerve (cranial nerve XI)', NERVE), '副神经（第 XI 对脑神经）', on(st, 'Accessory nerve (XI)', 0.4, 0)), ('C5 root of the brachial plexus', '臂丛的 C5 根', st.L(-0.02, 1.488)),
                       (('Dorsal scapular nerve (C5)', DSN), '肩胛背神经（C5）', on(st, 'Dorsal scapular nerve', 0.65))], 90, 240, 1000, anchor='start')
        spread(f, 1180, [(('Trapezius (outline)', COLOR['trapezius']), '斜方肌（轮廓）', st.L(-0.10, 1.445)), (('Levator scapulae', COLOR['levator-scapulae']), '肩胛提肌', st.L(-0.055, 1.455)),
                         (('Rhomboid minor', COLOR['rhomboid-minor']), '小菱形肌', st.L(-0.04, 1.40)), (('Rhomboid major', COLOR['rhomboid-major']), '大菱形肌', st.L(-0.04, 1.33))], 80, 520, 1000)
        y = steps_card(f, 1480, 150, 390, 'Accessory nerve', '副神经', NERVE, [
            ('Leaves the skull through the jugular foramen.', '经颈静脉孔出颅。'), ('Supplies sternocleidomastoid.', '支配胸锁乳突肌。'),
            ('Crosses the posterior triangle of the neck close to the surface.', '在颈后三角的浅层穿过。'), ('Enters the deep surface of trapezius.', '进入斜方肌深面。')])
        steps_card(f, 1480, y + 150, 390, 'Dorsal scapular nerve', '肩胛背神经', DSN, [
            ('Leaves the C5 root.', '自 C5 根发出。'), ('Pierces the middle scalene muscle.', '穿过中斜角肌。'),
            ('Runs down deep to levator scapulae.', '在肩胛提肌深面下行。'), ('Runs along the deep surface of the rhomboids near the medial border.', '沿菱形肌深面、靠近内侧缘下行。')])
        note(f, 40, 1080, ['Both nerves lie deep to the muscles shown; they are drawn on top so that the course can be followed.'], ['两条神经都在图中肌肉的深面；为了看清走行，把它们画在上面。'])
        f.save('副神经与肩胛背神经走行')

    @fig('09')
    def long_thoracic_thoracodorsal_pectoral():
        f = Fig('09', 1900, 1330, 'Course of the long thoracic, thoracodorsal and pectoral nerves (right side)', '胸长神经、胸背神经与胸肌神经的走行（右侧）')
        title(f, 470, 140, 'Lateral view', '外侧面观')
        clip_begin(f, 230, 170, 480, 730)
        st = Stage(f, 'lat', -0.02, -1.30, 470, 590, 2200)
        torso(st, spine=False, skull=False, girdle=False, humerus=False, rib_op=0.75)
        st.muscle('latissimus-dorsi', op=0.6); st.muscle('serratus-anterior', op=0.7)
        st.shape('Scapula', BONE_E, 'none', 1.6, dash='7 5', outer=True); st.bone('Clavicle', op=0.8, outer=True)
        for k in range(7): st.cord('Roots of brachial plexus', w=2.5, splines=[k], op=0.55)
        st.cord('Thoracodorsal nerve', col=DSN, w=3.2, splines=[0]); st.cord('Long thoracic nerve', w=3.2, splines=[0])
        f.end()
        lt = [on(st, 'Long thoracic nerve', t) for t in (0.0, 0.3, 0.6, 0.95)]
        td = [on(st, 'Thoracodorsal nerve', t) for t in (0.0, 0.5, 1.0)]
        for k, p in enumerate(lt, 1): num(f, p, k, NERVE, 20, 0)
        for k, p in enumerate(td, 1): num(f, p, k, DSN, -20, 0)
        spread(f, 730, [(('Long thoracic nerve (C5–C7)', NERVE), '胸长神经（C5–C7）', on(st, 'Long thoracic nerve', 0.45)), (('Serratus anterior', COLOR['serratus-anterior']), '前锯肌', st.L(0.03, 1.30)),
                        (('Thoracodorsal nerve (C6–C8)', DSN), '胸背神经（C6–C8）', on(st, 'Thoracodorsal nerve', 0.75)), (('Latissimus dorsi', COLOR['latissimus-dorsi']), '背阔肌', st.L(-0.105, 1.20))], 90, 300, 880)
        title(f, 1330, 140, 'Anterior view', '前面观')
        clip_begin(f, 1070, 170, 520, 730)
        st = Stage(f, 'ant', -0.09, -1.335, 1330, 540, 3300)
        torso(st, ribs=6, spine=False, skull=False, rib_op=0.6)
        st.muscle('pectoralis-minor', op=0.75)
        st.muscle('pectoralis-major', fill=False, dash='8 5', op=0.9)
        st.cord('Axillary artery', col=ARTERY, w=6, op=0.8)
        st.cord('Medial pectoral nerve', col=DSN, w=3.2); st.cord('Lateral pectoral nerve', w=3.2, splines=[0, 4])
        f.end()
        spread(f, 1610, [(('Lateral pectoral nerve (C5–C7)', NERVE), '胸外侧神经（C5–C7）', on(st, 'Lateral pectoral nerve', 0.5)), (('Axillary artery', ARTERY), '腋动脉', on(st, 'Axillary artery', 0.5)),
                         (('Medial pectoral nerve (C8–T1)', DSN), '胸内侧神经（C8–T1）', on(st, 'Medial pectoral nerve', 0.6, 1)), (('Pectoralis minor', COLOR['pectoralis-minor']), '胸小肌', st.L(-0.105, 1.32)),
                         (('Pectoralis major (outline)', COLOR['pectoralis-major']), '胸大肌（轮廓）', st.L(-0.06, 1.25))], 90, 240, 880)
        steps_card(f, 40, 930, 590, 'Long thoracic nerve', '胸长神经', NERVE, [
            ('Leaves the C5, C6 and C7 roots.', '自 C5、C6、C7 根发出。'), ('Descends behind the brachial plexus and crosses the first and second ribs.', '在臂丛后方下行，越过第 1、2 肋。'),
            ('Runs down the outer surface of serratus anterior.', '沿前锯肌外面下行。'), ('Near the eighth or ninth rib only skin and fascia cover it.', '在第 8 或 9 肋附近只有皮肤和筋膜覆盖。')])
        steps_card(f, 655, 930, 590, 'Thoracodorsal nerve', '胸背神经', DSN, [
            ('Leaves the posterior cord in the axilla.', '在腋窝自后束发出。'), ('Runs down the posterior wall of the axilla with the thoracodorsal artery.', '与胸背动脉一起沿腋窝后壁下行。'),
            ('Enters the deep surface of latissimus dorsi.', '进入背阔肌深面。')])
        card(f, 1270, 930, 590, 'The lateral pectoral nerve crosses in front of the axillary artery and enters pectoralis major above pectoralis minor. The medial pectoral nerve pierces pectoralis minor and goes on to the lower part of pectoralis major.',
             '胸外侧神经从腋动脉前方越过，在胸小肌上方进入胸大肌。胸内侧神经穿过胸小肌，再到胸大肌下部。', INK, 13, ('Pectoral nerves', '胸肌神经'))
        f.save('胸长神经胸背神经与胸肌神经走行')
