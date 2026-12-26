#!/usr/bin/env python3
"""Project the brain and skull meshes exported by export-brain.py to 2D outlines for the chapter figures.

    python3 project-outlines.py brain.npz        (needs numpy, shapely, trimesh and opencv-python-headless)
Writes outlines.json next to this file, in model metres (x<0 = right side, y up, z anterior), 2D y pointing down:
  lat   right hemisphere seen from the right (z, -y); hidden surfaces removed with a depth buffer
  med   right half seen from the midline (-z, -y); only triangles on the right of the midline
  sup   both hemispheres seen from above (-x, -z), anterior up, the right side on the right
  axial horizontal section at y = AXIAL_Y, drawn (-x, -z) like sup; cor  coronal section at z = COR_Z, drawn (x, -y)
  ant   silhouettes of the brainstem seen from the front (x, -y)
  skull_lat / skull_sup  bone silhouettes in the lat and sup views
build-figures.py only reads the JSON."""
import json, sys
from pathlib import Path
import numpy as np, cv2, trimesh
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union

AXIAL_Y, COR_Z, PX = 1.6305, -0.002, 0.00025
VIEW = {'lat': (lambda v: np.c_[v[:, 2], -v[:, 1]], lambda v: v[:, 0]),      # depth: smaller = nearer
        'med': (lambda v: np.c_[-v[:, 2], -v[:, 1]], lambda v: -v[:, 0]),
        'sup': (lambda v: np.c_[-v[:, 0], -v[:, 2]], lambda v: -v[:, 1]),
        'ant': (lambda v: np.c_[v[:, 0], -v[:, 1]], lambda v: -v[:, 2])}
CORTEX_PARENTS = ('Frontal lobe.g', 'Parietal lobe.g', 'Temporal lobe.g', 'Occipital lobe.g', 'Limbic lobe.g', 'Insula.g', 'Interlobar sulci.g', 'Inferior frontal sulcus.r', 'Inferior frontal sulcus.l')
BONES = ['Frontal bone', 'Occipital bone', 'Parietal bone.r', 'Parietal bone.l', 'Temporal bone.r', 'Temporal bone.l', 'Sphenoid bone', 'Mandible', 'Maxilla.r', 'Zygomatic bone.r', 'Nasal bone.r']


LOBE = [  # first match wins; the model's surface patches follow the Destrieux parcellation
    ('central', ['Central sulcus']), ('lateral-sulcus', ['Lat_Fis-post', 'Temporal plane']),
    ('insula', ['Circular sulcus of insula']), ('subcentral', ['Insula (Subcentral']),
    ('limbic', ['Cingulate', 'Hippocampus', 'Medial occipitotemporal', 'Subparietal']),
    ('occipital', ['Cuneus', 'Lingual', 'Occipital pole', 'occipital gyr', 'Lunate', 'Transverse occipital', 'Calcarine', 'Anterior occipital', 'Parieto-occipital', 'Inferior occipital']),
    ('temporal', ['temporal', 'Temporal', 'occipitotemporal', 'Occipitotemporal', 'Collateral', 'collateral']),
    ('parietal', ['Postcentral', 'Supramarginal', 'Angular', 'Superior parietal', 'Intraparietal', 'Precuneus', 'Jensen']),
    ('frontal', ['frontal', 'Frontal', 'Precentral', 'Paracentral', 'Orbital', 'orbital', 'Straight', 'Olfactory', 'Lat_Fis-ant', 'frontopolar']),
]


def lobe_of(name):
    for lobe, keys in LOBE:
        if any(k in name for k in keys): return lobe
    return None


def poly(rings):
    ps = [Polygon(r).buffer(0) for r in rings if len(r) > 3]
    return unary_union(ps) if ps else Polygon()


def derived(view):
    """Lobe unions, sulcus lines and approximate functional areas built from the projected surface patches."""
    g = {n: poly(r) for n, r in view.items()}
    def U(names, close=0.0006):
        ps = [g[n] for n in names if n in g and not g[n].is_empty]
        return unary_union(ps).buffer(close, join_style=1).buffer(-close, join_style=1) if ps else Polygon()
    def has(*keys): return [n for n in g if any(k in n for k in keys) and lobe_of(n)]
    d = {}
    for lobe in ('frontal', 'parietal', 'temporal', 'occipital', 'limbic', 'insula', 'subcentral'):
        d['lobe|' + lobe] = U([n for n in g if lobe_of(n) == lobe])
    hemi = U([n for n in g if lobe_of(n)], 0.0012)
    d['hemisphere'] = hemi
    d['cerebellum'] = U([n for n in g if any(k in n for k in ('lobule', 'Tonsil', 'Flocculus', 'floccul', 'vermis', 'Culmen', 'Declive', 'Lingula', 'Central lobule', 'Wing', 'cerebellar'))], 0.0012)
    d['brainstem'] = U([n for n in g if any(k in n for k in ('Midbrain', 'Pons', 'Medulla', 'peduncle.r', 'colliculus'))], 0.0008)
    pre, post = U(has('Precentral gyrus')), U(has('Postcentral gyrus'))
    para = U(has('Paracentral gyrus'))
    d['sulcus|central'] = pre.buffer(0.0011).intersection(post.buffer(0.0011))
    fp = U([n for n in g if lobe_of(n) in ('frontal', 'parietal', 'subcentral')]); te = d['lobe|temporal']
    d['sulcus|lateral'] = unary_union([fp.buffer(0.0012).intersection(te.buffer(0.0012)), U([n for n in g if lobe_of(n) == 'lateral-sulcus'])])
    front = U([n for n in g if lobe_of(n) == 'frontal' and 'Precentral gyrus' not in n and 'Paracentral gyrus' not in n])
    m1 = unary_union([pre, para]) if not para.is_empty else pre
    d['area|m1'] = pre
    d['area|6'] = m1.buffer(0.0135).intersection(front).difference(U(has('Opercular', 'Triangular', 'Orbital part')).buffer(0.0002))
    d['area|8'] = m1.buffer(0.022).intersection(front).difference(d['area|6'].buffer(0.0002)).difference(U(has('Opercular', 'Triangular', 'Orbital', 'Inferior frontal', 'Lat_Fis')).buffer(0.0002))
    d['area|broca'] = U(has('Opercular part', 'Triangular part'))
    d['area|s1'] = post
    d['area|5-7'] = U(has('Superior parietal', 'Precuneus'))
    d['area|39-40'] = U(has('Supramarginal', 'Angular'))
    stg = U(has('Superior temporal gyrus'))
    if not stg.is_empty:
        x0, y0, x1, y1 = stg.bounds
        back = Polygon([(x0 - 1, y0 - 1), (x0 + 0.42 * (x1 - x0), y0 - 1), (x0 + 0.42 * (x1 - x0), y1 + 1), (x0 - 1, y1 + 1)])
        d['area|wernicke'] = stg.intersection(back)
    d['area|a1'] = U(has('Transverse temporal'))
    cal = U(has('Calcarine'))
    d['area|v1'] = unary_union([cal.buffer(0.0035).intersection(U(has('Cuneus', 'Lingual', 'Calcarine', 'Occipital pole'))), Polygon()])
    d['area|v-assoc'] = d['lobe|occipital'].difference(d['area|v1'].buffer(0.0002))
    d['area|paracentral'] = para
    return {k: rings_of(v.simplify(0.00025)) for k, v in d.items() if not v.is_empty and rings_of(v)}


def raster(items, view, keep=None):
    """items: [(name, v, f)] -> {name: rings} of the visible part of each mesh (depth buffer)."""
    proj, depth = VIEW[view]
    P = [(n, proj(v), depth(v), f if keep is None else f[keep(v, f)]) for n, v, f in items]
    allp = np.vstack([p for _, p, _, f in P if len(f)])
    x0, y0 = allp.min(0) - 4 * PX; x1, y1 = allp.max(0) + 4 * PX
    W, H = int((x1 - x0) / PX) + 1, int((y1 - y0) / PX) + 1
    zb = np.full((H, W), np.inf); ib = np.full((H, W), -1, dtype=np.int32)
    for idx, (n, p, d, f) in enumerate(P):
        q = (p - [x0, y0]) / PX
        for t in f:
            a, b, c = q[t]; da, db, dc = d[t]
            mnx, mxx = int(max(min(a[0], b[0], c[0]), 0)), int(min(max(a[0], b[0], c[0]) + 1, W - 1))
            mny, mxy = int(max(min(a[1], b[1], c[1]), 0)), int(min(max(a[1], b[1], c[1]) + 1, H - 1))
            if mxx < mnx or mxy < mny: continue
            xs, ys = np.meshgrid(np.arange(mnx, mxx + 1) + 0.5, np.arange(mny, mxy + 1) + 0.5)
            den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
            if abs(den) < 1e-12: continue
            w1 = ((b[1] - c[1]) * (xs - c[0]) + (c[0] - b[0]) * (ys - c[1])) / den
            w2 = ((c[1] - a[1]) * (xs - c[0]) + (a[0] - c[0]) * (ys - c[1])) / den
            w3 = 1 - w1 - w2
            inside = (w1 >= -0.02) & (w2 >= -0.02) & (w3 >= -0.02)
            z = w1 * da + w2 * db + w3 * dc
            sub_z = zb[mny:mxy + 1, mnx:mxx + 1]; sub_i = ib[mny:mxy + 1, mnx:mxx + 1]
            upd = inside & (z < sub_z)
            sub_z[upd] = z[upd]; sub_i[upd] = idx
    out = {}
    for idx, (n, *_rest) in enumerate(P):
        mask = (ib == idx).astype(np.uint8) * 255
        if mask.sum() < 255 * 30: continue
        mask = cv2.GaussianBlur(mask, (0, 0), 1.6); mask = (mask > 110).astype(np.uint8)
        cs, hier = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        rings = []
        for c in cs:
            if cv2.contourArea(c) < 60: continue
            c = cv2.approxPolyDP(c, 1.1, True)[:, 0, :]
            if len(c) < 3: continue
            rings.append([[round(float(x0 + (px + 0.5) * PX), 5), round(float(y0 + (py + 0.5) * PX), 5)] for px, py in c])
        if rings: out[n] = sorted(rings, key=len, reverse=True)
    return out


def section(v, f, axis, value, a, b, sa=1, sb=1):
    """Closed polygons where the plane axis=value cuts a mesh; 2D = (sa*coord a, sb*coord b)."""
    m = trimesh.Trimesh(v, f, process=True)
    normal = [0, 0, 0]; normal[axis] = 1; origin = [0, 0, 0]; origin[axis] = value
    sec = m.section(plane_origin=origin, plane_normal=normal)
    if sec is None: return []
    polys = []
    for ent in sec.discrete:
        pts = [(sa * p[a], sb * p[b]) for p in ent]
        if len(pts) >= 4:
            pg = Polygon(pts).buffer(0)
            if not pg.is_empty and pg.area > 2e-7: polys.append(pg)
    if not polys: return []
    shape = unary_union(polys).buffer(0.0003, join_style=1).buffer(-0.0003, join_style=1).simplify(0.0002)
    return rings_of(shape)


def rings_of(shape, min_area=2e-7):
    rings = []
    for poly in getattr(shape, 'geoms', [shape]):
        if poly.is_empty or poly.geom_type != 'Polygon': continue
        for ring in [poly.exterior, *poly.interiors]:
            if Polygon(ring).area > min_area: rings.append([[round(x, 5), round(y, 5)] for x, y in ring.coords])
    return rings


def silhouette(v, f, view, keep=None):
    proj = VIEW[view][0]; pts = proj(v); faces = f if keep is None else f[keep]
    tris = [Polygon(pts[t]) for t in faces]
    shape = unary_union([t for t in tris if t.is_valid and t.area > 1e-13])
    return rings_of(shape.buffer(0.0004, join_style=1).buffer(-0.0004, join_style=1).simplify(0.0003))


def main():
    src = Path(sys.argv[1]); z = np.load(src, allow_pickle=True); names = list(z['names'])
    M = {n: (z[f'v{i}'], z[f'f{i}']) for i, n in enumerate(names)}
    info = json.loads(Path(str(src) + '.json').read_text())
    v, f = M['Hypothalamus']  # the source mesh has stray vertices far below the head
    ok = (v[f][:, :, 1] > 1.55).all(axis=1); M['Hypothalamus'] = (v, f[ok])
    cortex = [n for n in names if info[n]['parents'][0] in CORTEX_PARENTS]
    brainstem = [n for n in names if info[n]['parents'][0] in ('Brainstem.g', 'Midbrain.g', 'Cerebellum.g', 'Cerebral peduncle.g', 'Tectum of midbrain.g', 'Medulla oblongata.r', 'Medulla oblongata.l')]
    deep_mid = ['Corpus callosum', 'Fornix.r', 'Thalamus.r', 'Hypothalamus', 'Septum pellucidum', 'Pineal gland', 'Adenohypophysis', 'Neurohypophysis', 'Mamillary body.r', 'Optic chiasm.r',
                'Anterior commissure', 'Posterior commissure', 'Habenula', 'White matter of telencephalon.r', 'Fourth ventricle', 'Aqueduct of midbrain']
    out = {}
    R = lambda ns: [(n, *M[n]) for n in ns if n in M]
    right = lambda ns: [n for n in ns if not n.endswith('.l')]
    out['lat'] = raster(R(right(cortex) + right(brainstem)), 'lat')
    out['med'] = raster(R(right(cortex) + right(brainstem) + deep_mid), 'med', keep=lambda v, f: v[f][:, :, 0].mean(axis=1) < 0.0006)
    out['sup'] = raster(R(cortex), 'sup')
    for view in ('lat', 'med'): out[view + '_d'] = derived(out[view])
    sup_r = {n: r for n, r in out['sup'].items() if n.endswith('.r')}; sup_l = {n: r for n, r in out['sup'].items() if n.endswith('.l')}
    out['sup_d'] = {k + '.r': v for k, v in derived(sup_r).items()} | {k + '.l': v for k, v in derived(sup_l).items()}
    deep = ['Thalamus', 'Caudate nucleus', 'Putamen', 'Globus pallidus', 'Lateral ventricle', 'White matter of telencephalon', 'Fornix', 'Hippocampus', 'Amygdaloid body',
            'Red nucleus', 'Base of peduncle', 'Midbrain', 'Pons', 'Medulla oblongata', 'Optic tract', 'Lateral geniculate body', 'Medial geniculate body', 'Mamillary body']
    out['axial'], out['cor'] = {}, {}
    for base in deep + ['Corpus callosum', 'Third ventricle', 'Hypothalamus', 'Septum pellucidum', 'Pineal gland', 'Anterior commissure']:
        for n in ([base] if base in M else [base + '.r', base + '.l']):
            if n not in M: continue
            r = section(*M[n], 1, AXIAL_Y, 0, 2, -1, -1)
            if r: out['axial'][n] = r
            r = section(*M[n], 2, COR_Z, 0, 1, 1, -1)
            if r: out['cor'][n] = r
    for key in ('axial', 'cor'):  # pial surface: the cortex is drawn as a 3 mm band around the white matter section
        for side in ('r', 'l'):
            rings = out[key].get('White matter of telencephalon.' + side)
            if not rings: continue
            shape = unary_union([Polygon(r).buffer(0) for r in rings if len(r) > 3]).buffer(0.0032, join_style=1).simplify(0.0003)
            out[key]['Cortex.' + side] = rings_of(shape)
    out['ant'] = {n: silhouette(*M[n], 'ant') for n in ['Midbrain.r', 'Midbrain.l', 'Pons.r', 'Pons.l', 'Medulla oblongata.r', 'Medulla oblongata.l', 'Base of peduncle.r', 'Base of peduncle.l',
                                                         'Pyramid of medulla oblongata.r', 'Pyramid of medulla oblongata.l', 'Olive.r', 'Olive.l'] if n in M}
    out['skull_lat'] = {n: silhouette(*M[n], 'lat') for n in BONES if n in M and not n.endswith('.l')}
    out['skull_sup'] = {n: silhouette(*M[n], 'sup') for n in ['Frontal bone', 'Occipital bone', 'Parietal bone.r', 'Parietal bone.l', 'Temporal bone.r', 'Temporal bone.l', 'Nasal bone.r'] if n in M}
    dst = Path(__file__).with_name('outlines.json')
    dst.write_text(json.dumps({'_note': __doc__.splitlines()[0], 'source': 'Z-Anatomy (CC BY-SA 4.0), Startup.blend', 'axialY': AXIAL_Y, 'coronalZ': COR_Z, **out}), encoding='utf-8')
    print('wrote', dst, {k: len(v) for k, v in out.items() if isinstance(v, dict)}, dst.stat().st_size)


if __name__ == '__main__':
    main()
