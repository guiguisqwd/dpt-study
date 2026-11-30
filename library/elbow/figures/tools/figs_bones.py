"""Figures 01-02: bones and landmarks of the elbow; the joint and its ligaments."""
from elbowfig import *  # noqa: F401,F403


def register(fig):

    @fig('01')
    def bones():
        f = Fig('01', 1960, 1330, 'Bones of the elbow: humerus, ulna and radius (right side)', '肘部的骨：肱骨、尺骨与桡骨（右侧）')
        # anterior
        f.bi(380, 130, 'Anterior view', '前面观', 18, INK, 'middle', '700')
        clip_begin(f, 30, 165, 700, 1050)
        st = Stage(f, 'ant', -0.215, -1.155, 380, 700, 3800)
        limb(st)
        spot(f, st.P(lmp('coronoid-fossa')), 22, 15); spot(f, st.P(lmp('radial-fossa')), 17, 12)
        f.end()
        spread(f, 40, lm_items(st, ['deltoid-tuberosity', 'lateral-supracondylar-ridge', 'radial-fossa', 'lateral-epicondyle', 'capitulum', 'head-of-radius', 'neck-of-radius', 'radial-tuberosity']), 78, 200, 1180)
        spread(f, 560, lm_items(st, ['medial-supracondylar-ridge', 'coronoid-fossa', 'medial-epicondyle', 'trochlea', 'coronoid-process', 'ulnar-tuberosity']), 78, 200, 1180)
        for en, zh, p, dy in [('Humerus', '肱骨', (-0.2, 1.27, 0), 0), ('Radius', '桡骨', (-0.258, 1.021, 0), 42), ('Ulna', '尺骨', (-0.21, 1.021, 0), 42)]:
            x, y = st.P(p); f.bi(x, y + dy, en, zh, 16, '#7a6a45', 'middle', '700')
        # posterior
        f.bi(1040, 130, 'Posterior view', '后面观', 18, INK, 'middle', '700')
        clip_begin(f, 740, 165, 640, 1050)
        st = Stage(f, 'post', 0.215, -1.155, 1040, 700, 3800)
        limb(st)
        spot(f, st.P(lmp('olecranon-fossa')), 28, 17)
        f.end()
        spread(f, 750, lm_items(st, ['medial-epicondyle', ('Groove for the ulnar nerve', '尺神经沟', PT['Groove for ulnar nerve']), 'olecranon'], {'olecranon': [-0.214, 1.097, -0.055]}), 78, 200, 1180)
        spread(f, 1200, lm_items(st, ['radial-groove', 'olecranon-fossa', 'lateral-epicondyle', 'head-of-radius']), 78, 200, 1180)
        # proximal ulna, lateral view
        f.bi(1680, 130, 'Proximal ulna, lateral view', '尺骨近端外侧面观', 18, INK, 'middle', '700')
        clip_begin(f, 1400, 165, 540, 700)
        st = Stage(f, 'lat', -0.036, -1.075, 1640, 500, 6200)
        st.bone('Ulna', outer=True)
        spot(f, st.P(lmp('radial-notch')), 18, 13)
        f.end()
        spread(f, 1410, lm_items(st, ['olecranon', 'supinator-crest']), 78, 200, 840)
        spread(f, 1750, lm_items(st, ['trochlear-notch', 'coronoid-process', 'radial-notch', 'ulnar-tuberosity']), 78, 200, 840)
        card(f, 1400, 900, 520, 'The trochlea of the humerus sits in the trochlear notch; the head of the radius meets the capitulum above and the radial notch at its side.',
             '肱骨滑车嵌在滑车切迹里；桡骨头上方对着肱骨小头，侧面对着桡切迹。', INK, 14)
        f.save('肱骨尺骨桡骨与骨性标志')

    @fig('02')
    def ligaments():
        f = Fig('02', 1900, 1280, 'Elbow joint and its ligaments (right side)', '肘关节与韧带（右侧）')
        C = {'ant': '#2f7f8f', 'post': '#7a5aa6', 'trans': '#9a958a', 'rcl': '#a0527a', 'ann': '#4f7fb5', 'lucl': '#c2573a'}
        # medial view
        title(f, 470, 130, 'Medial view: ulnar collateral ligament', '内侧面观：尺侧副韧带')
        clip_begin(f, 30, 170, 900, 720)
        st = Stage(f, 'med', 0.036, -1.093, 470, 530, 7600)
        limb(st)
        me, sub = [-0.186, 1.107, -0.036], PT['Sublime tubercle']
        ol, co = [-0.207, 1.100, -0.052], [-0.208, 1.086, -0.027]
        strip(f, [st.P(ol), st.P(co)], C['trans'], 11, 0.7)
        strip(f, [st.P(me), st.P([-0.2, 1.104, -0.046]), st.P(ol)], C['post'], 20, 0.6)
        strip(f, [st.P(me), st.P(sub)], C['ant'], 20, 0.75)
        st.cord('Ulnar nerve', w=4)
        f.end()
        spread(f, 40, [(('Anterior bundle', C['ant']), '前束', lerp(st.P(me), st.P(sub), 0.55)), (('Transverse bundle', C['trans']), '横束', lerp(st.P(ol), st.P(co), 0.6)),
                       ('Coronoid process and sublime tubercle', '冠突与高耸结节', st.P(sub)), ('Humerus', '肱骨', st.L(-0.03, 1.135))], 78, 230, 860)
        spread(f, 700, [('Medial epicondyle', '内上髁', st.P([-0.184, 1.111, -0.037])), (('Posterior bundle', C['post']), '后束', st.P([-0.2, 1.104, -0.046])),
                        (('Ulnar nerve in the cubital tunnel', NERVE), '肘管内的尺神经', st.P([-0.2, 1.097, -0.043])), ('Olecranon', '鹰嘴', st.P([-0.214, 1.103, -0.058])), ('Ulna', '尺骨', st.L(-0.045, 1.05))], 78, 230, 860)
        # lateral view
        title(f, 1420, 130, 'Lateral view: lateral collateral ligament complex', '外侧面观：外侧副韧带复合体')
        clip_begin(f, 980, 170, 890, 720)
        st = Stage(f, 'lat', -0.036, -1.093, 1420, 530, 7600); L = st.L
        limb(st)
        le = L(-0.044, 1.112)
        strip(f, [le, L(-0.050, 1.092), L(-0.046, 1.074), L(-0.040, 1.060)], C['lucl'], 16, 0.7)
        strip(f, [le, L(-0.034, 1.091)], C['rcl'], 20, 0.65)
        strip(f, [L(-0.047, 1.088), L(-0.033, 1.086), L(-0.019, 1.088)], C['ann'], 17, 0.7)
        f.end()
        spread(f, 990, [('Olecranon', '鹰嘴', L(-0.058, 1.103)), (('Lateral ulnar collateral ligament', C['lucl']), '外侧尺侧副韧带', L(-0.049, 1.09)), ('Supinator crest', '旋后肌嵴', L(-0.040, 1.059)), ('Ulna', '尺骨', L(-0.045, 1.045))], 78, 230, 860)
        spread(f, 1640, [('Lateral epicondyle', '外上髁', le), (('Radial collateral ligament', C['rcl']), '桡侧副韧带', L(-0.039, 1.099)), (('Annular ligament', C['ann']), '环状韧带', L(-0.021, 1.088)),
                         ('Neck of the radius', '桡骨颈', L(-0.028, 1.076)), ('Radius', '桡骨', L(-0.022, 1.05))], 78, 230, 860)
        y = 925
        card(f, 40, y, 580, 'Runs from the medial epicondyle to the sublime tubercle. It is the main restraint against valgus stress.', '从内上髁到高耸结节，是抵抗外翻应力的主要结构。', C['ant'], 14, ('Anterior bundle', '前束'))
        card(f, 40, y + 160, 580, 'Fans from the medial epicondyle to the olecranon and forms the floor of the cubital tunnel.', '从内上髁呈扇形到鹰嘴，构成肘管的底。', C['post'], 14, ('Posterior bundle', '后束'))
        card(f, 660, y, 580, 'A ring from the front to the back of the radial notch that holds the head of the radius against the ulna.', '从桡切迹前缘绕到后缘的环，把桡骨头固定在尺骨上。', C['ann'], 14, ('Annular ligament', '环状韧带'))
        card(f, 660, y + 160, 580, 'Runs from the lateral epicondyle into the annular ligament.', '从外上髁到环状韧带。', C['rcl'], 14, ('Radial collateral ligament', '桡侧副韧带'))
        card(f, 1280, y, 580, 'Runs from the lateral epicondyle behind the head of the radius to the supinator crest. It resists posterolateral rotation of the forearm.', '从外上髁经桡骨头后方到旋后肌嵴，抵抗前臂的后外侧旋转。', C['lucl'], 14, ('Lateral ulnar collateral ligament', '外侧尺侧副韧带'))
        f.save('肘关节与韧带')
