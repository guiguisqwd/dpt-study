#!/usr/bin/env python3
"""Project the forearm and hand meshes exported by export-hand.py to 2D outlines for the chapter figures.

    python3 project-outlines.py hand.npz        (needs numpy and shapely)
All points are first moved into a hand frame (metres): r = towards the radial (thumb) side, u = distal (towards the
fingertips), n = palmar. Origin = centre of the capitate. Writes outlines.json next to this file:
{view: {name: [rings]}} with views pal (palm seen from the front, fingers up, thumb on the right), dor (back of the hand,
thumb on the left) and rad (seen from the radial side, palm to the right); 2D y points down. 'curves' holds nerve and
vessel centre lines as 3D polylines in the hand frame, 'centres' the 3D centre and extent of every mesh.
build-figures.py only reads the JSON."""
import json, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union

VIEWS = {'pal': lambda v: np.c_[v[:, 0], -v[:, 1]], 'dor': lambda v: np.c_[-v[:, 0], -v[:, 1]], 'rad': lambda v: np.c_[v[:, 2], -v[:, 1]]}


def rings_of(shape, min_area=2e-8):
    rings = []
    for poly in getattr(shape, 'geoms', [shape]):
        if poly.is_empty or poly.geom_type != 'Polygon': continue
        for ring in [poly.exterior, *poly.interiors]:
            if Polygon(ring).area > min_area: rings.append([[round(x, 5), round(y, 5)] for x, y in ring.coords])
    return rings


def outline(v, f, view, simp=0.00015):
    pts = VIEWS[view](v)
    tris = [Polygon(pts[t]) for t in f]
    shape = unary_union([t for t in tris if t.is_valid and t.area > 1e-13])
    shape = shape.buffer(0.0003, join_style=1).buffer(-0.0003, join_style=1).simplify(simp)
    return rings_of(shape)


def main():
    src = Path(sys.argv[1])
    z = np.load(src, allow_pickle=True)
    names = list(z['names'])
    M = {n[:-2]: (z[f'v{i}'], z[f'f{i}']) for i, n in enumerate(names)}
    c = lambda n: M[n][0].mean(axis=0)
    head = lambda n: M[n][0][np.argmin(M[n][0][:, 1])]  # most distal vertex (the limb hangs down)
    origin = c('Capitate bone')
    u = c('Third metacarpal bone') - c('Capitate bone'); u /= np.linalg.norm(u)
    t = c('Second metacarpal bone') - c('Fifth metacarpal bone'); t -= u * (t @ u); t /= np.linalg.norm(t)
    n = np.cross(u, t)
    if (c('Pisiform bone') - c('Triquetrum bone')) @ n < 0: n = -n   # the pisiform lies palmar to the triquetrum
    R = np.array([t, u, n])
    tf = lambda v: (np.asarray(v, dtype=float) - origin) @ R.T
    out = {v: {} for v in VIEWS}
    centres = {}
    for name, (v, f) in M.items():
        w = tf(v)
        centres[name] = {'c': w.mean(axis=0).round(5).tolist(), 'min': w.min(axis=0).round(5).tolist(), 'max': w.max(axis=0).round(5).tolist()}
        for view in VIEWS: out[view][name] = outline(w, f, view)
    extra = json.loads(Path(str(src) + '.json').read_text())
    out['curves'] = {k[:-2]: [tf(s).round(5).tolist() for s in cv['splines']] for k, cv in extra['curves'].items()}
    out['centres'] = centres
    dst = Path(__file__).with_name('outlines.json')
    dst.write_text(json.dumps({'_note': __doc__.splitlines()[0], 'source': 'Z-Anatomy (CC BY-SA 4.0), Startup.blend', 'frame': {'origin': origin.round(5).tolist(), 'axes': R.round(5).tolist()}, **out}), encoding='utf-8')
    print('wrote', dst, {k: len(v) for k, v in out.items() if isinstance(v, dict)}, dst.stat().st_size)


if __name__ == '__main__':
    main()
