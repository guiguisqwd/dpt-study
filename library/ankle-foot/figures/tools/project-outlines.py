#!/usr/bin/env python3
"""Project the leg and foot meshes exported by export-leg.py to 2D outlines for the chapter figures.

    python3 project-outlines.py leg.npz        (needs numpy and shapely)
Writes outlines.json next to this file: {view: {name: [rings]}} in model metres (right limb; x<0 = right side, y up,
z anterior), 2D y pointing down. Views: ant (from the front), post (from behind), lat (from the lateral side, toes to
the right), med (from the medial side, toes to the left), plantar (sole seen from below, toes up) and dorsal (from
above, toes up). Meshes the model splits into parts (for example 'Soleus muscle.o1r') are merged into the base name.
'curves' holds nerve and vessel centre lines as 3D polylines. build-figures.py only reads the JSON.
Adapted from library/tmj/figures/tools/project-outlines.py."""
import json, re, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union

VIEWS = {'ant': lambda v: np.c_[v[:, 0], -v[:, 1]], 'post': lambda v: np.c_[-v[:, 0], -v[:, 1]],
         'lat': lambda v: np.c_[v[:, 2], -v[:, 1]], 'med': lambda v: np.c_[-v[:, 2], -v[:, 1]],
         'plantar': lambda v: np.c_[v[:, 0], -v[:, 2]], 'dorsal': lambda v: np.c_[-v[:, 0], -v[:, 2]]}


def rings_of(shape, min_area=3e-7):
    rings = []
    for poly in getattr(shape, 'geoms', [shape]):
        if poly.is_empty or poly.geom_type != 'Polygon': continue
        for ring in [poly.exterior, *poly.interiors]:
            if Polygon(ring).area > min_area: rings.append([[round(x, 5), round(y, 5)] for x, y in ring.coords])
    return rings


def outline(parts, view, simp=0.0004):
    tris = []
    for v, f in parts:
        pts = VIEWS[view](v)
        tris += [Polygon(pts[t]) for t in f]
    shape = unary_union([t for t in tris if t.is_valid and t.area > 1e-13])
    shape = shape.buffer(0.0005, join_style=1).buffer(-0.0005, join_style=1).simplify(simp)
    return rings_of(shape)


def main():
    src = Path(sys.argv[1])
    z = np.load(src, allow_pickle=True)
    groups = {}
    for i, n in enumerate(z['names']):
        base = re.sub(r'\.(r|[eo]\d+r)$', '', n)
        groups.setdefault(base, []).append((z[f'v{i}'], z[f'f{i}']))
    out = {v: {} for v in VIEWS}
    for base, parts in sorted(groups.items()):
        foot_only = max(p[0][:, 1].max() for p in parts) < 0.12
        for view in VIEWS:
            if view in ('plantar', 'dorsal') and not foot_only and base not in ('Tibia', 'Fibula'):
                # long muscles: only the part below the ankle is useful in the sole and dorsum views
                cut = []
                for v, f in parts:
                    keep = v[f][:, :, 1].max(axis=1) < 0.075
                    if keep.any(): cut.append((v, f[keep]))
                if cut: out[view][base] = outline(cut, view)
                continue
            out[view][base] = outline(parts, view)
    extra = json.loads(Path(str(src) + '.json').read_text())
    out['curves'] = {re.sub(r'\.r$', '', k): v for k, v in extra['curves'].items() if not k.endswith('.l')}
    dst = Path(__file__).with_name('outlines.json')
    dst.write_text(json.dumps({'_note': __doc__.splitlines()[0], 'source': 'Z-Anatomy (CC BY-SA 4.0), Startup.blend', **out}), encoding='utf-8')
    print('wrote', dst, {k: len(v) for k, v in out.items()}, dst.stat().st_size)


if __name__ == '__main__':
    main()
