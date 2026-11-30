#!/usr/bin/env python3
"""Project the thigh, knee and leg meshes exported by export-knee.py to 2D outlines for the chapter figures.

    python3 project-outlines.py knee.npz        (needs numpy and shapely)
Writes outlines.json next to this file: {view: {name: [rings]}} in model metres (x<0 = right side, y up, z anterior),
2D y pointing down. Views of the right limb: ant (from the front), post (from behind), lat (from the right side, anterior
to the right), med (from the midline, anterior to the left), sup (tibial plateau from above, anterior up, lateral right).
'curves' holds nerve and vessel centre lines as 3D polylines, 'points' holds 3D landmark points taken from the model's own
label leader lines. build-figures.py only reads the JSON."""
import json, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union

VIEWS = {'ant': lambda v: np.c_[v[:, 0], -v[:, 1]], 'post': lambda v: np.c_[-v[:, 0], -v[:, 1]],
         'lat': lambda v: np.c_[v[:, 2], -v[:, 1]], 'med': lambda v: np.c_[-v[:, 2], -v[:, 1]],
         'sup': lambda v: np.c_[-v[:, 0], -v[:, 2]]}


def rings_of(shape, min_area=2e-7):
    rings = []
    for poly in getattr(shape, 'geoms', [shape]):
        if poly.is_empty or poly.geom_type != 'Polygon': continue
        for ring in [poly.exterior, *poly.interiors]:
            if Polygon(ring).area > min_area: rings.append([[round(x, 5), round(y, 5)] for x, y in ring.coords])
    return rings


def outline(v, f, view, keep=None, simp=0.0004):
    pts = VIEWS[view](v)
    faces = f if keep is None else f[keep]
    tris = [Polygon(pts[t]) for t in faces]
    shape = unary_union([t for t in tris if t.is_valid and t.area > 1e-13])
    shape = shape.buffer(0.0005, join_style=1).buffer(-0.0005, join_style=1).simplify(simp)
    return rings_of(shape)


def main():
    src = Path(sys.argv[1])
    z = np.load(src, allow_pickle=True)
    names = list(z['names'])
    M = {n: (z[f'v{i}'], z[f'f{i}']) for i, n in enumerate(names)}
    extra = json.loads(Path(str(src) + '.json').read_text())
    out = {v: {} for v in VIEWS}
    for n, (v, f) in M.items():
        for view in ('ant', 'post', 'lat', 'med'):
            out[view][n] = outline(v, f, view)
    # tibial plateau from above: the top of the tibia and fibula, the menisci and the cut cruciate ligaments
    top = M['Tibia.r'][0][:, 1].max()
    for n in ['Tibia.r', 'Fibula.r', 'Medial meniscus.r', 'Lateral meniscus.r', 'Transverse ligament of knee.r', 'Anterior cruciate ligament.r',
              'Posterior cruciate ligament.r', 'Patella.r', 'Popliteus muscle.r', 'Superficial part of tibial collateral ligament.r',
              'Deep part of tibial collateral ligament.r', 'Fibular collateral ligament.r', 'Femur.r']:
        v, f = M[n]; c = v[f].mean(axis=1)
        if n in ('Tibia.r', 'Fibula.r'): keep = c[:, 1] > top - 0.035
        elif 'cruciate' in n: keep = c[:, 1] < top + 0.006
        elif 'collateral' in n or 'Popliteus' in n: keep = (c[:, 1] < top + 0.012) & (c[:, 1] > top - 0.012)
        elif n == 'Femur.r': keep = c[:, 1] < top + 0.06
        else: keep = np.ones(len(f), bool)
        if keep.any(): out['sup'][n] = outline(v, f, 'sup', keep, 0.0002)
    # distal femur alone and proximal tibia alone (for joint close-ups the shafts are clipped by the figure)
    # SKIN: soft outline around the right thigh and leg (schematic; the model has no skin)
    skip = ('bursa', 'Bursa', 'Sacrum', 'Hip bone', 'fascia', 'Fascia', 'Gluteus', 'gluteal')
    for view in ('ant', 'post', 'lat', 'med'):
        ps = []
        for n in M:
            if any(k in n for k in skip): continue
            for ring in out[view][n][:1]:
                p = Polygon(ring).buffer(0)
                if not p.is_empty: ps.append(p)
        body = unary_union(ps).buffer(0.016, join_style=1).buffer(-0.008, join_style=1).simplify(0.001)
        out[view]['skin'] = rings_of(body)[:1]
    out['curves'] = {k: c['splines'] for k, c in extra['curves'].items()}
    out['points'] = {k: v['line'][0] for k, v in extra['labels'].items()}
    out['points2'] = {k: v['line'][1] for k, v in extra['labels'].items()}
    dst = Path(__file__).with_name('outlines.json')
    dst.write_text(json.dumps({'_note': __doc__.splitlines()[0], 'source': 'Z-Anatomy (CC BY-SA 4.0), Startup.blend', **out}), encoding='utf-8')
    print('wrote', dst, {k: len(v) for k, v in out.items()}, dst.stat().st_size)


if __name__ == '__main__':
    main()
