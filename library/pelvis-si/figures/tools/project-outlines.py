#!/usr/bin/env python3
"""Project 3D model meshes to 2D outlines, so the pelvis chapter's figures sit on the same bones as the 3D viewer.

Run once when the structure list changes (needs: pip install trimesh shapely):
    python3 library/pelvis-si/figures/tools/project-outlines.py
Writes outlines.json next to this file: {view: {structureId: [[ [x, y], ... ], ...]}} in model metres, y pointing down.
Views: ant (from the front), post (from behind), lat (right side seen from the right), med (right half seen from the
midline), sup (from above, anterior up), inf (from below, anterior up). Keys ending in "@r" hold only the right half
of a midline bone (for the hemipelvis views). "auricular" is the part of the right hip bone that lies against the
sacrum in the model (the sacroiliac joint surface, approximate). build-figures.py only reads the JSON.
Adapted from library/lumbar/figures/tools/project-outlines.py."""
import json
from pathlib import Path
import numpy as np
import trimesh
from shapely.geometry import MultiPoint, Polygon
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[4]
MODELS = ROOT / 'library/shoulder/3d/public/models'
STRUCTURES = {
    'skeletal': ['skeleton-sacrum', 'skeleton-coccyx', 'skeleton-hip-bone-right', 'skeleton-hip-bone-left',
                 'skeleton-vertebra-l3', 'skeleton-vertebra-l4', 'skeleton-vertebra-l5',
                 'appendicular-skeleton-femur-right', 'appendicular-skeleton-femur-left'],
    'muscular': ['superficial-gluteal-muscles-gluteus-maximus-muscle-right', 'superficial-gluteal-muscles-gluteus-maximus-muscle-left',
                 'deep-gluteal-muscles-piriformis-muscle-right', 'deep-gluteal-muscles-piriformis-muscle-left'],
    'hip-addon': ['biceps-femoris-muscles-long-head-of-biceps-femoris-right'],
    'lumbar-addon': ['multifidus-lumborum-muscles-multifidus-lumborum-muscle-right', 'multifidus-lumborum-muscles-multifidus-lumborum-muscle-left'],
    'thorax-abdomen-addon': ['coccygeus-muscles-coccygeus-muscle-right', 'coccygeus-muscles-coccygeus-muscle-left'],
}
VIEWS = {'ant': lambda v: np.c_[v[:, 0], -v[:, 1]], 'post': lambda v: np.c_[-v[:, 0], -v[:, 1]],
         'lat': lambda v: np.c_[v[:, 2], -v[:, 1]], 'med': lambda v: np.c_[-v[:, 2], -v[:, 1]],
         'sup': lambda v: np.c_[-v[:, 0], -v[:, 2]], 'inf': lambda v: np.c_[v[:, 0], -v[:, 2]]}
MIDLINE = ['skeleton-sacrum', 'skeleton-coccyx', 'skeleton-vertebra-l3', 'skeleton-vertebra-l4', 'skeleton-vertebra-l5']


def meshes(kind):
    scene = trimesh.load(MODELS / f'z-anatomy-1.4.0-{kind}.glb')
    found = {}
    for node in scene.graph.nodes_geometry:
        sid = node.split('__')[0]
        if sid in STRUCTURES[kind]:
            transform, geom = scene.graph[node]
            mesh = scene.geometry[geom].copy(); mesh.apply_transform(transform)
            found[sid] = trimesh.util.concatenate([found[sid], mesh]) if sid in found else mesh
    missing = set(STRUCTURES[kind]) - set(found)
    if missing: raise SystemExit('Not in the model: ' + ', '.join(sorted(missing)))
    return found


def rings_of(shape, min_area=2e-7):
    rings = []
    for poly in getattr(shape, 'geoms', [shape]):
        if poly.is_empty: continue
        for ring in [poly.exterior, *poly.interiors]:
            if Polygon(ring).area > min_area: rings.append([[round(x, 5), round(y, 5)] for x, y in ring.coords])
    return rings


def outline(mesh, view, faces=None):
    pts = VIEWS[view](mesh.vertices)
    tris = [Polygon(pts[f]) for f in (mesh.faces if faces is None else faces)]
    shape = unary_union([t for t in tris if t.is_valid and t.area > 1e-12])
    if faces is not None: shape = shape.buffer(0.0005, join_style=1).buffer(-0.0005, join_style=1)
    return rings_of(shape.simplify(0.0003))


def main():
    out = {view: {} for view in VIEWS}
    all_meshes = {}
    for kind in STRUCTURES:
        for sid, mesh in meshes(kind).items():
            all_meshes[sid] = mesh
            for view in VIEWS:
                out[view][sid] = outline(mesh, view)
                if kind != 'skeletal':  # thin, folded muscle sheets leave false holes; keep the outer outline only
                    out[view][sid] = [max(out[view][sid], key=lambda r: Polygon(r).area)]
    # Right halves of the midline bones (x < 0 is the right side), for the hemipelvis views.
    for sid in MIDLINE:
        mesh = all_meshes[sid]; keep = mesh.triangles_center[:, 0] <= 0.0005
        for view in ('med', 'lat'): out[view][sid + '@r'] = outline(mesh, view, mesh.faces[keep])
    # Depth slabs of the sacrum: back third (crests) and front half (pelvic surface), so the foramina keep their edges.
    mesh = all_meshes['skeleton-sacrum']; c = mesh.triangles_center
    z0, z1 = mesh.bounds[:, 2]; frac = (c[:, 2] - z0) / (z1 - z0)
    out['post']['skeleton-sacrum@back'] = outline(mesh, 'post', mesh.faces[frac < 0.45])
    out['ant']['skeleton-sacrum@front'] = outline(mesh, 'ant', mesh.faces[frac > 0.5])
    # Sacroiliac joint surface: vertices of the right hip bone within 3 mm of the sacrum.
    hip, sac = all_meshes['skeleton-hip-bone-right'].vertices, all_meshes['skeleton-sacrum'].vertices
    near = sac[sac[:, 0] < -0.02]
    d = np.array([np.min(np.linalg.norm(near - p, axis=1)) for p in hip[(hip[:, 0] > -0.09) & (hip[:, 2] < -0.01)]])
    pts = hip[(hip[:, 0] > -0.09) & (hip[:, 2] < -0.01)][d < 0.003]
    for view in ('med', 'lat', 'post', 'ant', 'sup'):
        shape = unary_union([MultiPoint(VIEWS[view](pts)).buffer(0.0035)]).buffer(-0.002).simplify(0.0006)
        out[view]['auricular'] = rings_of(shape)[:1]
    out['points'] = {'auricular-centre': [round(float(x), 4) for x in pts.mean(axis=0)],
                     'bounds': {sid: [[round(float(x), 4) for x in row] for row in m.bounds] for sid, m in all_meshes.items()}}
    path = Path(__file__).with_name('outlines.json')
    path.write_text(json.dumps({'_note': __doc__.splitlines()[0], 'source': 'Z-Anatomy 1.4.0 via Vanatome (CC BY-SA 4.0)', **out}), encoding='utf-8')
    print('wrote', path.relative_to(ROOT), {k: len(v) for k, v in out.items()}, path.stat().st_size)


if __name__ == '__main__':
    main()
