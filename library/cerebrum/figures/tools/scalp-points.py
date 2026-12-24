#!/usr/bin/env python3
"""Place the midline scalp points of figure 15 on the skull outline by proportional (bone) measurement.
Needs shapely (not a build dependency): run once, then copy the printed table into figs_clinical.py.
  python scalp-points.py <glabella z> <glabella y> <protuberance z> <protuberance y> <ear apex z>

Method: union of the skull bones of the lateral view -> outer contour; walk the contour over the vertex from the
glabella to the external occipital protuberance (both picked on the outline by eye). GV20 is put where the vertical
through the apex of the ear meets the midline (the note to GV20 in GB/T 12346-2021). The same standard puts GV20
5 cun above the anterior hairline and the hairline 3 cun above the glabella, so the arc glabella -> GV20 is 8 cun;
that fixes the length of one cun on this skull, and GV24 (3.5 cun), GV21 (6.5 cun) and the upper end of MS6 (7 cun)
follow. GV17 is the upper border of the protuberance itself. The points are therefore approximate."""
import json, math, sys
from pathlib import Path
from shapely.geometry import Polygon
from shapely.ops import unary_union

o = json.loads((Path(__file__).resolve().parent / 'outlines.json').read_text())['skull_lat']
polys = [Polygon(r).buffer(0) for k, rings in o.items() if k not in ('Mandible',) for r in rings if len(r) > 3]
ext = list(unary_union(polys).buffer(0.0008).buffer(-0.0008).geoms if hasattr(unary_union(polys), 'geoms') else [unary_union(polys)])
ring = list(max(ext, key=lambda p: p.area).exterior.coords)          # view coordinates (z, -y)
GLABELLA, EOP = (float(sys.argv[1]), -float(sys.argv[2])), (float(sys.argv[3]), -float(sys.argv[4]))
EAR_Z = float(sys.argv[5])
near = lambda p: min(range(len(ring)), key=lambda i: math.dist(ring[i], p))
a, b = near(GLABELLA), near(EOP)
def walk(i, j, step):
    out = [ring[i]]
    while i != j: i = (i + step) % len(ring); out.append(ring[i])
    return out
path = max((walk(a, b, 1), walk(a, b, -1)), key=lambda p: max(-q[1] for q in p))   # the way over the vertex
seg = [math.dist(path[i], path[i + 1]) for i in range(len(path) - 1)]
top = max(range(len(path)), key=lambda i: -path[i][1])
k20 = min((i for i in range(len(path)) if -path[i][1] > -path[top][1] - 0.02), key=lambda i: abs(path[i][0] - EAR_Z))
cun = sum(seg[:k20]) / 8
def at(n):
    t, d = n * cun, 0.0
    for i, s in enumerate(seg):
        if d + s >= t:
            u = (t - d) / s; p, q = path[i], path[i + 1]
            return (round(p[0] + (q[0] - p[0]) * u, 4), round(-(p[1] + (q[1] - p[1]) * u), 4))
        d += s
print('1 cun = %.1f mm; arc glabella -> protuberance = %.1f cun' % (cun * 1000, sum(seg) / cun))
for name, n in [('glabella', 0), ('hairline', 3), ('GV24', 3.5), ('GV21', 6.5), ('MS6-top', 7), ('GV20', 8)]:
    print(name, n, at(n))
print('GV17', (round(path[-1][0], 4), round(-path[-1][1], 4)))
print('ARC', [(round(p[0], 4), round(-p[1], 4)) for p in path[::max(1, len(path) // 40)]])
