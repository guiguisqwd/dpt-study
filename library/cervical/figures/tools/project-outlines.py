#!/usr/bin/env python3
"""Project the neck meshes exported by export-neck.py to 2D outlines for the chapter figures.

    python3 project-outlines.py neck.npz        (needs numpy and shapely)
Writes outlines.json next to this file: {view: {name: [rings]}} in model metres (x<0 = right side, y up, z anterior),
2D y pointing down. Views: lat (right side seen from the right), ant (from the front; the posterior view mirrors it),
sup (vertebrae and first rib seen from above, anterior up). 'curves' holds nerve and vessel centre lines as 3D polylines.
build-figures.py only reads the JSON."""
import json, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union

VIEWS = {'lat': lambda v: np.c_[v[:, 2], -v[:, 1]], 'ant': lambda v: np.c_[v[:, 0], -v[:, 1]], 'sup': lambda v: np.c_[-v[:, 0], -v[:, 2]]}


def rings_of(shape, min_area=1e-7):
    rings = []
    for poly in getattr(shape, 'geoms', [shape]):
        if poly.is_empty or poly.geom_type != 'Polygon': continue
        for ring in [poly.exterior, *poly.interiors]:
            if Polygon(ring).area > min_area: rings.append([[round(x, 5), round(y, 5)] for x, y in ring.coords])
    return rings


def outline(v, f, view, keep=None, simp=0.00025):
    pts = VIEWS[view](v)
    faces = f if keep is None else f[keep]
    tris = [Polygon(pts[t]) for t in faces]
    shape = unary_union([t for t in tris if t.is_valid and t.area > 1e-13])
    shape = shape.buffer(0.0004, join_style=1).buffer(-0.0004, join_style=1).simplify(simp)
    return rings_of(shape)


def main():
    src = Path(sys.argv[1])
    z = np.load(src, allow_pickle=True)
    names = list(z['names'])
    M = {n: (z[f'v{i}'], z[f'f{i}']) for i, n in enumerate(names)}
    extra = json.loads(Path(str(src) + '.json').read_text())
    out = {v: {} for v in VIEWS}
    for n, (v, f) in M.items():
        side = 'l' if n.endswith('.l') else ('r' if n.endswith('.r') else '')
        out['ant'][n] = outline(v, f, 'ant')
        if side != 'l': out['lat'][n] = outline(v, f, 'lat')
        if n.startswith(('Atlas', 'Axis', 'Vertebra C', 'Vertebra T1', 'First rib', 'Scalenus', 'Clavicle', 'Manubrium', 'Second rib')):
            out['sup'][n] = outline(v, f, 'sup')
    # right halves of midline structures for the lateral view; midline slabs of the vertebrae for sagittal drawings
    for n in ('Occipital bone', 'Mandible', 'Hyoid bone', 'Sphenoid bone', 'Frontal bone', 'Thyroid cartilage', 'Cricoid cartilage', 'Trachea', 'Manubrium of sternum'):
        v, f = M[n]; c = v[f].mean(axis=1)
        out['lat'][n + '|right'] = outline(v, f, 'lat', c[:, 0] < 0.0)
    for n in M:
        if n.startswith(('Atlas', 'Axis', 'Vertebra', 'Occipital')):
            v, f = M[n]; c = v[f].mean(axis=1)
            keep = np.abs(c[:, 0]) < 0.005
            if keep.any(): out['lat'][n + '|mid'] = outline(v, f, 'lat', keep)
    def polys(view, keys):
        r = []
        for n in keys:
            for ring in out[view].get(n, [])[:1]:
                p = Polygon(ring).buffer(0)
                if not p.is_empty: r.append(p)
        return r
    # SKIN: soft outline around the bones and muscles (the model has no skin), with a schematic nose and chin.
    soft = [n for n in M if not n.endswith('.l') and not any(k in n for k in ('Platysma', 'Scapula', 'rib', 'sternum', 'T4', 'T5', 'T6', 'T7', 'Spinal', 'spinal'))]
    nose = Polygon([(0.083, -1.602), (0.113, -1.566), (0.106, -1.556), (0.086, -1.553)])
    lips = Polygon([(0.086, -1.553), (0.097, -1.546), (0.094, -1.538), (0.097, -1.531), (0.090, -1.524), (0.092, -1.512), (0.080, -1.505), (0.075, -1.53)])
    shape = unary_union(polys('lat', soft) + [nose, lips]).buffer(0.012, join_style=1).buffer(-0.007, join_style=1).simplify(0.0008)
    out['lat']['skin'] = rings_of(shape)[:1]
    softa = [n for n in M if not any(k in n for k in ('Scapula', 'T4', 'T5', 'T6', 'T7', 'Spinal', 'spinal', 'Third rib'))]
    shape = unary_union(polys('ant', softa)).buffer(0.012, join_style=1).buffer(-0.007, join_style=1).simplify(0.0008)
    out['ant']['skin'] = rings_of(shape)[:1]
    out['curves'] = {k: c['splines'] for k, c in extra['curves'].items() if not any(w in k for w in ('iliac', 'mandibular', 'retromandibular'))}
    dst = Path(__file__).with_name('outlines.json')
    dst.write_text(json.dumps({'_note': __doc__.splitlines()[0], 'source': 'Z-Anatomy (CC BY-SA 4.0), Startup.blend', **out}), encoding='utf-8')
    print('wrote', dst, {k: len(v) for k, v in out.items()}, dst.stat().st_size)


if __name__ == '__main__':
    main()
