#!/usr/bin/env python3
"""Project the meshes exported by export-lower-limb.py to 2D outlines and cut transverse sections for the chapter figures.

    python3 project-outlines.py ll.npz        (needs numpy and shapely)
Writes outlines.json next to this file: {view: {name: [rings]}} in model metres (x<0 = right side, y up, z anterior),
2D y pointing down. Views: ant (seen from the front), post (from behind), lat (right limb seen from the right, anterior to
the right of the drawing), med (seen from the midline, anterior to the left). 'sections' holds transverse cuts of every mesh
at fixed heights, seen from below (anterior up, lateral side of the right limb on the left): {height: {name: [rings]}}.
'curves' holds artery, vein and nerve centre lines as 3D polylines. Midline structures keep their full names; right-side
names lose the '.r'. build-figures.py only reads the JSON."""
import json, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union, polygonize, linemerge

VIEWS = {'ant': lambda v: np.c_[v[:, 0], -v[:, 1]], 'post': lambda v: np.c_[-v[:, 0], -v[:, 1]],
         'lat': lambda v: np.c_[v[:, 2], -v[:, 1]], 'med': lambda v: np.c_[-v[:, 2], -v[:, 1]]}
SECTIONS = [0.84, 0.80, 0.70, 0.64, 0.58, 0.50, 0.30, 0.26, 0.14]   # heights above the floor, metres


def rings_of(shape, min_area=2e-7):
    rings = []
    for poly in getattr(shape, 'geoms', [shape]):
        if poly.is_empty or poly.geom_type != 'Polygon': continue
        for ring in [poly.exterior, *poly.interiors]:
            if Polygon(ring).area > min_area: rings.append([[round(x, 5), round(y, 5)] for x, y in ring.coords])
    return rings


def outline(v, f, view, simp=0.0005):
    pts = VIEWS[view](v)
    tris = [Polygon(pts[t]) for t in f]
    shape = unary_union([t for t in tris if t.is_valid and t.area > 1e-13])
    shape = shape.buffer(0.0004, join_style=1).buffer(-0.0004, join_style=1).simplify(simp)
    return rings_of(shape)


def section(v, f, h):
    """Cut the mesh with the horizontal plane y = h; returns rings in (x, -z)."""
    y = v[:, 1] - h
    segs = []
    for t in f:
        d = y[t]
        if (d > 0).all() or (d < 0).all(): continue
        pts = []
        for a, b in ((0, 1), (1, 2), (2, 0)):
            da, db = d[a], d[b]
            if (da > 0) != (db > 0) and da != db:
                u = da / (da - db); p = v[t[a]] + (v[t[b]] - v[t[a]]) * u
                pts.append((round(float(p[0]), 5), round(float(-p[2]), 5)))
        if len(pts) == 2 and pts[0] != pts[1]: segs.append(LineString(pts))
    if not segs: return []
    merged = linemerge(unary_union(segs))
    polys = list(polygonize(merged))
    if polys:
        shape = unary_union(polys).simplify(0.0003)
        return rings_of(shape, 1e-7)
    lines = getattr(merged, 'geoms', [merged])   # open surface (fascia sheet, septum): keep as open lines
    return [[[round(x, 5), round(z, 5)] for x, z in ln.simplify(0.0003).coords] for ln in lines if ln.length > 0.004]


def main():
    src = Path(sys.argv[1])
    z = np.load(src, allow_pickle=True)
    names = list(z['names'])
    M = {n: (z[f'v{i}'], z[f'f{i}']) for i, n in enumerate(names)}
    extra = json.loads(Path(str(src) + '.json').read_text())
    short = lambda n: n[:-2] if n.endswith('.r') else n
    out = {v: {} for v in VIEWS}
    for n, (v, f) in M.items():
        for view in VIEWS: out[view][short(n)] = outline(v, f, view)
    out['sections'] = {}
    for h in SECTIONS:
        sec = {}
        for n, (v, f) in M.items():
            if v[:, 1].min() < h < v[:, 1].max():
                r = section(v, f, h)
                if r: sec[short(n)] = r
        out['sections']['%.2f' % h] = sec
    out['curves'] = {short(k): [[[round(c, 4) for c in p] for p in sp] for sp in c['splines']] for k, c in extra['curves'].items()
                     if not any(w in k for w in ('forearm', 'Basilic', 'Cephalic', 'Bezier', 'Medulla', 'Oesophagus', 'Ureter', 'Urethra', 'Ejaculatory'))}
    dst = Path(__file__).with_name('outlines.json')
    dst.write_text(json.dumps({'_note': __doc__.splitlines()[0], 'source': 'Z-Anatomy (CC BY-SA 4.0), Startup.blend', **out}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print('wrote', dst, {k: len(v) for k, v in out.items()}, dst.stat().st_size)
    for h, sec in out['sections'].items(): print(h, sorted(sec))


if __name__ == '__main__':
    main()
