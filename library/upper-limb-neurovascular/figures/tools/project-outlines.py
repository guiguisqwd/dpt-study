#!/usr/bin/env python3
"""Project the right upper-limb and chest-wall meshes exported by export-limb.py to 2D outlines for the chapter figures.

    python3 project-outlines.py limb.npz        (needs numpy and shapely)
Writes outlines.json next to this file: {view: {name: [rings]}} in model metres (x<0 = right side, y up, z anterior),
2D y pointing down. Views: ant (seen from the front), post (from behind), lat (right limb seen from the right, anterior to
the right of the drawing), med (seen from the midline, anterior to the left). 'curves' holds nerve and vessel centre lines
as 3D polylines, 'points' holds 3D landmark points taken from the bone end of the model's own label leader lines.
build-figures.py only reads the JSON."""
import json, re, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union

VIEWS = {'ant': lambda v: np.c_[v[:, 0], -v[:, 1]], 'post': lambda v: np.c_[-v[:, 0], -v[:, 1]],
         'lat': lambda v: np.c_[v[:, 2], -v[:, 1]], 'med': lambda v: np.c_[-v[:, 2], -v[:, 1]]}


def rings_of(shape, min_area=2e-7):
    rings = []
    for poly in getattr(shape, 'geoms', [shape]):
        if poly.is_empty or poly.geom_type != 'Polygon': continue
        for ring in [poly.exterior, *poly.interiors]:
            if Polygon(ring).area > min_area: rings.append([[round(x, 5), round(y, 5)] for x, y in ring.coords])
    return rings


def outline(v, f, view, keep=None, simp=0.0003):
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
        for view in VIEWS: out[view][n[:-2] if n.endswith('.r') else n] = outline(v, f, view)
    out['centres'] = {(n[:-2] if n.endswith('.r') else n): M[n][0].mean(0).round(5).tolist() for n in M}
    out['curves'] = {(k[:-2] if k.endswith('.r') else k): c['splines'] for k, c in extra['curves'].items() if 'maxillary' not in k.lower()}
    pts = {}
    for key, lab in extra['labels'].items():
        name, gp = key.split('|')
        if gp not in M: continue
        v = M[gp][0]
        ends = np.array(lab['ends'])
        d = [np.min(np.linalg.norm(v - e, axis=1)) for e in ends]
        pts[name if name not in pts else key] = ends[int(np.argmin(d))].round(5).tolist()
    out['points'] = pts
    # skin silhouette of the free limb (front view; the back view is its mirror image): union of the limb outlines, grown by 7 mm
    limb = [n for n in M if n.endswith('.r') and not re.search(r'rib|Scapula|Clavicle|Hip bone|pectoralis|Latissimus|Serratus|Subscapularis|Subclavius|Scalenus|nodes|fascia|triangle|Teres', n)]
    shape = unary_union([Polygon(r) for n in limb for r in out['ant'][n[:-2]][:1] if len(r) > 3]).buffer(0.007, join_style=1).simplify(0.0008)
    out['skin'] = rings_of(shape)[:1]
    dst = Path(__file__).with_name('outlines.json')
    dst.write_text(json.dumps({'_note': __doc__.splitlines()[0], 'source': 'Z-Anatomy (CC BY-SA 4.0), Startup.blend', **out}), encoding='utf-8')
    print('wrote', dst, {k: len(v) for k, v in out.items()}, dst.stat().st_size)


if __name__ == '__main__':
    main()
