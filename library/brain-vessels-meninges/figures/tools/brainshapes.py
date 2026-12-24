"""Hand-drawn brain, dura, sinus and ventricle shapes for the brain-vessels-meninges figures.
All coordinates are model coordinates of the right lateral view (z forward, y up, metres) so they sit inside the projected skull."""
from brainfig import *  # noqa: F401,F403

BRAIN, BRAIN_E = '#f3ddd3', '#b08373'
CSF, CSF_E = '#bfe0ea', '#3f8fa6'
DURA = '#7a5aa6'
SINUS = '#3d5fa8'

CEREBRUM = [(0.086, 1.618), (0.084, 1.648), (0.068, 1.676), (0.040, 1.692), (0.005, 1.698), (-0.030, 1.694), (-0.062, 1.678), (-0.084, 1.650),
            (-0.091, 1.620), (-0.082, 1.603), (-0.060, 1.602), (-0.035, 1.604), (-0.012, 1.600), (0.004, 1.590), (0.026, 1.586), (0.042, 1.592),
            (0.050, 1.604), (0.066, 1.606)]
CEREBELLUM = [(-0.078, 1.592), (-0.058, 1.597), (-0.036, 1.598), (-0.020, 1.590), (-0.018, 1.574), (-0.030, 1.562), (-0.052, 1.560), (-0.072, 1.568), (-0.081, 1.580)]
STEM = [(0.000, 1.606), (0.008, 1.598), (0.010, 1.586), (0.004, 1.575), (-0.002, 1.562), (-0.006, 1.546), (-0.016, 1.546), (-0.014, 1.562), (-0.014, 1.578), (-0.012, 1.592), (-0.012, 1.604)]
CAVITY = [(0.092, 1.612), (0.091, 1.650), (0.074, 1.681), (0.042, 1.698), (0.005, 1.704), (-0.032, 1.700), (-0.066, 1.684), (-0.089, 1.654),
          (-0.097, 1.620), (-0.092, 1.592), (-0.078, 1.566), (-0.054, 1.553), (-0.030, 1.549), (-0.012, 1.546), (0.000, 1.560), (0.008, 1.578),
          (0.016, 1.596), (0.030, 1.580), (0.046, 1.586), (0.056, 1.602), (0.072, 1.604)]
# midline partitions and sinuses
TOP = [(0.090, 1.630), (0.086, 1.660), (0.070, 1.684), (0.040, 1.699), (0.005, 1.705), (-0.032, 1.701), (-0.066, 1.685), (-0.088, 1.656), (-0.096, 1.624), (-0.092, 1.604)]
IOP = (-0.092, 1.604)
FALX_EDGE = [(0.078, 1.622), (0.060, 1.640), (0.030, 1.652), (0.000, 1.652), (-0.026, 1.642), (-0.042, 1.626)]
STRAIGHT = [(-0.042, 1.626), (-0.066, 1.614), IOP]
TENT = [IOP, (-0.066, 1.608), (-0.040, 1.612), (-0.018, 1.608), (-0.004, 1.602)]
TRANSVERSE = [IOP, (-0.078, 1.598), (-0.058, 1.595), (-0.040, 1.594)]
SIGMOID = [(-0.040, 1.594), (-0.030, 1.588), (-0.032, 1.579), (-0.024, 1.573), (-0.019, 1.570)]
CAVERNOUS = (0.014, 1.606)


def pts(st, arr): return [st.L(a, b) for a, b in arr]


def head_lat(st, op=0.55, skin=True, neck=True, face=True):
    if skin: st.shape('skin', SKIN, SKIN_F, 1.4, rough=False)
    for n in ('Occipital bone|right', 'Parietal bone', 'Frontal bone|right'): st.bone(n, 1.4, op, outer=True)
    st.bone('Sphenoid bone|right', 1.4, op, fill=SHADE, outer=True); st.bone('Temporal bone', 1.4, op, outer=True)
    if face:
        st.bone('Maxilla', 1.4, op, outer=True); st.bone('Zygomatic bone', 1.4, op, outer=True); st.bone('Mandible|right', 1.4, op, outer=True)
    if neck:
        for n in ('Vertebra C3', 'Axis (C2)', 'Atlas (C1)'): st.bone(n, 1.4, op, outer=True)


def cavity(st, fill='#fffdf8', op=1.0):
    """Midline cut: the inside of the skull as a pale cavity over the bone silhouettes."""
    st.f.path(blob(pts(st, CAVITY), 0.5), BONE_E, 1.2, fill, op=op, rough=False)


def brain_lat(st, op=1.0, cerebellum=True, stem=True, sulci=True, fill=BRAIN):
    f = st.f
    if stem: f.path(blob(pts(st, STEM), 0.5), BRAIN_E, 1.4, '#ecd0c4', op=op)
    if cerebellum:
        f.path(blob(pts(st, CEREBELLUM), 0.5), BRAIN_E, 1.4, fill, op=op)
        for k in range(5):
            y = 1.566 + k * 0.006
            f.raw('<path d="%s" fill="none" stroke="%s" stroke-width="1" opacity="%.2f"/>' % (curve(pts(st, [(-0.076, y + 0.004), (-0.05, y), (-0.024, y + 0.004)])), BRAIN_E, 0.6 * op))
    f.path(blob(pts(st, CEREBRUM), 0.5), BRAIN_E, 1.5, fill, op=op)
    if sulci:
        for arr in ([(0.012, 1.692), (0.006, 1.668), (0.012, 1.648), (0.004, 1.632)],  # central sulcus
                    [(0.050, 1.610), (0.030, 1.618), (0.004, 1.626), (-0.024, 1.634)],  # lateral sulcus
                    [(0.050, 1.680), (0.046, 1.656), (0.052, 1.636)], [(-0.030, 1.688), (-0.032, 1.664), (-0.024, 1.650)],
                    [(-0.062, 1.670), (-0.060, 1.646), (-0.068, 1.626)], [(0.030, 1.598), (0.006, 1.606), (-0.030, 1.614)]):
            f.raw('<path d="%s" fill="none" stroke="%s" stroke-width="1.3" stroke-linecap="round" opacity="%.2f"/>' % (curve(pts(st, arr)), BRAIN_E, 0.75 * op))


def tube(f, p, col, w=6, op=1.0, dash=None):
    """Vessel or sinus drawn as a smooth cord through figure points."""
    cord(f, p, col, w, dash, op if op != 1.0 else None)


def num(f, p, n, col=GOLD): f.step(p[0], p[1], n, col)
