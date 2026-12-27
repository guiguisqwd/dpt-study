"""Figures 01-02: bones and landmarks of the shoulder girdle; the sternoclavicular and acromioclavicular joints."""
from girdlefig import *  # noqa: F401,F403


def ridge(f, st, op=0.9):
    """Spine of the scapula drawn as a ridge on the posterior silhouette (the silhouette alone does not show it)."""
    pts = [st.L(*p) for p in [(-0.063, 1.373), (-0.085, 1.379), (-0.113, 1.388), (-0.135, 1.397), (-0.152, 1.405)]]
    f.raw(f'<path d="{curve(pts)}" fill="none" stroke="{BONE_E}" stroke-width="13" stroke-linecap="round" opacity="{op * 0.55:.2f}"/>')
    f.raw(f'<path d="{curve(pts)}" fill="none" stroke="#fbf3df" stroke-width="8" stroke-linecap="round" opacity="{op}"/>')


def register(fig):

    @fig('01')
    def bones():
        f = Fig('01', 1700, 1470, 'Clavicle, scapula and bony landmarks (right side)', '锁骨、肩胛骨与骨性标志（右侧）')
        # anterior
        title(f, 850, 112, 'Anterior view', '前面观')
        clip_begin(f, 330, 150, 1040, 590)
        st = Stage(f, 'ant', -0.08, -1.345, 850, 445, 3000)
        torso(st, ribs=6, spine=False, skull=False, rib_op=0.45)
        f.end()
        spread(f, 40, lm_items(st, ['acromial-end', 'acromion', 'coracoid-process', 'trapezoid-line', 'conoid-tubercle']), 78, 200, 700)
        column(f, 1240, 215, 78, lm_items(st, ['sternal-end', 'jugular-notch', 'clavicular-notch', 'costal-tuberosity', 'subclavian-groove']), size=14)
        for en, zh, p in [('Clavicle', '锁骨', (-0.075, 1.437, 0)), ('Scapula', '肩胛骨', (-0.118, 1.315, 0))]:
            x, y = st.P(p); f.bi(x, y, en, zh, 15, '#7a6a45', 'middle', '700')
        # posterior
        title(f, 850, 800, 'Posterior view', '后面观')
        clip_begin(f, 330, 838, 1040, 590)
        st = Stage(f, 'post', 0.08, -1.345, 850, 1133, 3000)
        torso(st, ribs=7, skull=False, rib_op=0.45)
        ridge(f, st)
        f.end()
        spread(f, 40, lm_items(st, ['superior-angle', 'root-of-spine', 'medial-border', 'inferior-angle']), 78, 890, 1390)
        spread(f, 1240, lm_items(st, ['acromial-end', 'acromion', 'spine-of-scapula']), 78, 890, 1390)
        for en, zh, p in [('Supraspinous fossa', '冈上窝', (-0.094, 1.397, 0)), ('Infraspinous fossa', '冈下窝', (-0.105, 1.325, 0))]:
            x, y = st.P(p); f.bi(x, y, en, zh, 12, '#7a6a45', 'middle', '700')
        f.save('锁骨肩胛骨与骨性标志')

    @fig('02')
    def joints():
        f = Fig('02', 1900, 1180, 'Sternoclavicular and acromioclavicular joints and their ligaments (right side, anterior view)', '胸锁关节、肩锁关节与韧带（右侧，前面观）')
        clip_begin(f, 30, 270, 1840, 600)
        st = Stage(f, 'ant', -0.075, -1.398, 950, 560, 7000)
        st.bone('Scapula', outer=True); st.bone('Humerus', op=0.5, outer=True)
        for r in ('Second', 'First'):
            st.shape(r + ' rib', BONE_E, BONE, 1.2, op=0.8, rough=False, outer=True)
            st.shape('Costal cartilage of ' + r.lower() + ' rib', BONE_E, '#f3ecdb', 1.0, op=0.9, rough=False, outer=True)
        st.bone('Manubrium of sternum', outer=True)
        lig = lambda n, op=0.9: st.shape(n, LIG, tint(LIG), 1.6, op=op, outer=True)
        lig('Costoclavicular ligament'); lig('Conoid ligament'); lig('Trapezoid ligament')
        st.bone('Clavicle', outer=True)
        lig('Anterior sternoclavicular ligament', 0.8); lig('Acromioclavicular ligament', 0.8); lig('Coraco-acromial ligament', 0.8)
        st.shape('Articular disc of sternoclavicular joint', '#324c44', 'none', 2.0, dash='5 4', outer=True)
        # interclavicular ligament: not in the model, drawn by hand across the jugular notch
        ic = [st.L(*p) for p in [(-0.02, 1.4125), (-0.008, 1.4055), (0.004, 1.4035), (0.03, 1.4035)]]
        f.raw(f'<path d="{curve(ic)}" fill="none" stroke="{LIG}" stroke-width="15" stroke-linecap="round" opacity=".85"/>')
        f.raw(f'<path d="{curve(ic)}" fill="none" stroke="{tint(LIG)}" stroke-width="10" stroke-linecap="round" opacity=".9"/>')
        f.end()
        top = [(250, 'Acromioclavicular ligament', '肩锁韧带', mid(st, 'Acromioclavicular ligament')),
               (640, 'Acromioclavicular joint', '肩锁关节', st.L(-0.1525, 1.4185)),
               (1010, 'Clavicle', '锁骨', st.L(-0.085, 1.416)),
               (1330, 'Sternoclavicular joint', '胸锁关节', st.L(-0.0165, 1.404)),
               (1680, 'Interclavicular ligament', '锁骨间韧带', ic[2])]
        for x, en, zh, to in top: label(f, x, 170, en, zh, anchor='middle', to=to)
        bottom = [(170, 'Coraco-acromial ligament', '喙肩韧带', mid(st, 'Coraco-acromial ligament')),
                  (470, 'Trapezoid ligament', '斜方韧带', mid(st, 'Trapezoid ligament')),
                  (730, 'Conoid ligament', '锥状韧带', mid(st, 'Conoid ligament')),
                  (1010, 'Costoclavicular ligament', '肋锁韧带', mid(st, 'Costoclavicular ligament')),
                  (1330, 'Anterior sternoclavicular ligament', '胸锁前韧带', mid(st, 'Anterior sternoclavicular ligament')),
                  (1690, 'Articular disc (inside the joint)', '关节盘（在关节内）', mid(st, 'Articular disc of sternoclavicular joint'))]
        for x, en, zh, to in bottom: label(f, x, 930, en, zh, anchor='middle', to=to)
        for en, zh, p in [('Acromion', '肩峰', (-0.166, 1.4105)), ('Coracoid process', '喙突', (-0.1165, 1.386)), ('Manubrium', '胸骨柄', (0.012, 1.378)), ('First rib', '第 1 肋', (-0.055, 1.377))]:
            x, y = st.L(*p); f.bi(x, y, en, zh, 14, '#7a6a45', 'middle', '700')
        card(f, 40, 1010, 880, 'The conoid and trapezoid ligaments together form the coracoclavicular ligament, which hangs the scapula from the clavicle and resists vertical separation. The acromioclavicular ligament resists forward and backward sliding.',
             '锥状韧带和斜方韧带合称喙锁韧带，把肩胛骨悬吊在锁骨上，限制上下分离。肩锁韧带限制前后滑动。', LIG, 14)
        card(f, 960, 1010, 900, 'The articular disc divides the sternoclavicular joint into two cavities. The costoclavicular ligament ties the clavicle to the first rib and is the main stabiliser of this joint.',
             '关节盘把胸锁关节分成两个腔。肋锁韧带把锁骨连到第 1 肋，是这个关节最主要的稳定结构。', LIG, 14)
        f.save('胸锁关节肩锁关节与韧带')
