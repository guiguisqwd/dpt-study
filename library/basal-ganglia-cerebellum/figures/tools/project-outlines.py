#!/usr/bin/env python3
"""Project Z-Anatomy brain meshes to 2D outlines and sections for this chapter's figures.

The bundled 3D models (library/shoulder/3d/public/models) hold bones and muscles only, so the brain meshes are read
straight from the pinned Z-Anatomy source file (site/build/atlas/source.json: Z-Anatomy/Startup.blend, CC BY-SA 4.0).
Needs Python 3.13 with: pip install bpy==5.2.0 trimesh shapely numpy
    python library/basal-ganglia-cerebellum/figures/tools/project-outlines.py /path/to/Z-Anatomy/Startup.blend
Writes outlines.json next to this file: {view: {name: [ring, ...]}} in metres, 2D y pointing down.
Model frame (same as the other chapters): x < 0 = right side, y up, z anterior.
Views: lat (right half seen from the right, anterior to the right), sup (from above, anterior up), inf (from below,
anterior up), post (from behind). Sections: midsag (cut 1 mm right of the midline, seen from the right, anterior to
the right), coronal (frontal cut through the lentiform nucleus, seen from the front), axial (horizontal cut through the
striatum and thalamus, seen from above, anterior up). build-figures.py only reads the JSON."""
import json, re, sys
from pathlib import Path
import bpy
import numpy as np
import trimesh
from shapely.geometry import LineString, Polygon
from shapely.ops import polygonize, unary_union

PAIRED = ['Caudate nucleus', 'Putamen', 'Globus pallidus', 'Lentiform nucleus', 'Thalamus', 'Lateral ventricle',
          'Amygdaloid body', 'Red nucleus', 'Midbrain', 'Pons', 'Medulla oblongata', 'Base of peduncle', 'Olive',
          'Superior colliculus', 'Inferior colliculus', 'Superior cerebellar peduncle', 'Flocculus', 'Tonsil of cerebellum',
          'Anterior quadrangular lobule', 'Posterior quadrangular lobule', 'Superior semilunar lobule',
          'Inferior semilunar lobule', 'Gracile lobule', 'Biventral lobule', 'Wing of central lobule', 'Hippocampus',
          'Fornix', 'White matter of telencephalon', 'Insula (Subcentral gyrus and ant. and post. sulci*)']
MIDLINE = ['Third ventricle', 'Fourth ventricle', 'Corpus callosum', 'Lingula of cerebellum', 'Central lobule', 'Culmen',
           'Declive', 'Folium of vermis', 'Tuber of vermis', 'Pyramis of vermis', 'Uvula of vermis', 'Nodule of vermis',
           'Hypothalamus', 'Aqueduct of midbrain']
BONES_PAIRED = ['Parietal bone', 'Temporal bone']  # skeletal collection: skull behind the cerebellum (acupoint figure)
BONES_MIDLINE = ['Occipital bone', 'Atlas (C1)', 'Axis (C2)']
CORTEX = re.compile(r'gyr|sulc|parietal lobule|Cuneus|Precuneus|pole|Temporal plane|Lat_Fis|Insula', re.I)
VIEWS = {'lat': lambda v: np.c_[v[:, 2], -v[:, 1]], 'sup': lambda v: np.c_[-v[:, 0], -v[:, 2]],
         'inf': lambda v: np.c_[v[:, 0], -v[:, 2]], 'post': lambda v: np.c_[-v[:, 0], -v[:, 1]],
         'ant': lambda v: np.c_[v[:, 0], -v[:, 1]]}


def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', re.sub(r'\(.*?\)', '', name).lower()).strip('-')


def load(path):
    bpy.ops.wm.open_mainfile(filepath=str(path))
    deps = bpy.context.evaluated_depsgraph_get()
    found, cortex = {}, {'right': [], 'left': []}
    for obj in bpy.data.objects:
        if obj.type != 'MESH': continue
        base, side = (obj.name[:-2], obj.name[-1]) if obj.name.endswith(('.l', '.r')) else (obj.name, '')
        base = base.strip()
        nervous = any('Nervous' in c.name for c in obj.users_collection)
        skeletal = any('Skeletal' in c.name for c in obj.users_collection)
        wanted = (nervous and ((base in PAIRED and side) or (base in MIDLINE and not side))) or \
                 (skeletal and ((base in BONES_PAIRED and side) or (base in BONES_MIDLINE and not side)))
        is_cortex = nervous and bool(CORTEX.search(base)) and side and len(obj.data.vertices) > 60
        if not wanted and not is_cortex: continue
        ev = obj.evaluated_get(deps); mesh = ev.to_mesh(); mesh.calc_loop_triangles()
        mw = np.array(ev.matrix_world)
        v = np.array([list(x.co) for x in mesh.vertices]); v = v @ mw[:3, :3].T + mw[:3, 3]
        v = np.c_[v[:, 0], v[:, 2], -v[:, 1]]  # Blender (x, y back, z up) → model (x, y up, z anterior)
        f = np.array([list(t.vertices) for t in mesh.loop_triangles])
        ev.to_mesh_clear()
        tm = trimesh.Trimesh(v, f, process=False)
        if wanted: found[slug(base) + ({'l': '-left', 'r': '-right'}.get(side, ''))] = tm
        if is_cortex: cortex['left' if side == 'l' else 'right'].append(tm)
    for side, parts in cortex.items(): found['cortex-' + side] = trimesh.util.concatenate(parts)
    missing = [n for n in PAIRED + BONES_PAIRED for s in ('-left', '-right') if slug(n) + s not in found] + [n for n in MIDLINE + BONES_MIDLINE if slug(n) not in found]
    if missing: raise SystemExit('Not in the source file: ' + ', '.join(missing))
    return found


def rings_of(shape, min_area=3e-7):
    rings = []
    for poly in getattr(shape, 'geoms', [shape]):
        if poly.is_empty or poly.geom_type != 'Polygon': continue
        for ring in [poly.exterior, *poly.interiors]:
            if Polygon(ring).area > min_area: rings.append([[round(x, 5), round(y, 5)] for x, y in ring.coords])
    return rings


def outline(mesh, view, keep=None):
    pts = VIEWS[view](mesh.vertices)
    faces = mesh.faces if keep is None else mesh.faces[keep(mesh.triangles_center)]
    tris = [Polygon(pts[f]) for f in faces]
    shape = unary_union([t for t in tris if t.is_valid and t.area > 1e-12])
    shape = shape.buffer(0.0004, join_style=1).buffer(-0.0004, join_style=1).simplify(0.00025)
    return rings_of(shape)


def section(mesh, origin, normal, to2d, close=0.0006):
    """Cut the mesh with a plane. Closed meshes give cut faces; open surface meshes (gyri) give ribbons, so the cut
    lines are buffered and merged instead."""
    segments = trimesh.intersections.mesh_plane(mesh, plane_normal=normal, plane_origin=origin)
    if len(segments) == 0: return []
    lines = unary_union([LineString(to2d(np.asarray(seg))) for seg in segments])
    polys = [p.buffer(0) for p in polygonize(lines)]
    polys = [p for p in polys if p.area > 1e-7]
    shape = unary_union(polys) if polys else lines.buffer(close)
    if polys: shape = unary_union([shape, lines.buffer(0.0002)])
    return rings_of(shape.buffer(close, join_style=1).buffer(-close, join_style=1).simplify(0.0002))


def main():
    m = load(sys.argv[1])
    out = {k: {} for k in ['lat', 'sup', 'inf', 'post', 'ant', 'midsag', 'coronal', 'axial']}
    right = lambda c: c[:, 0] < 0.0005
    for name, mesh in m.items():
        if name.endswith('-left'):
            if name.startswith(('cortex', 'white')): continue
        if not name.endswith('-left'): out['lat'][name] = outline(mesh, 'lat', None if name.endswith('-right') else right)
        if not name.startswith(('cortex', 'white', 'insula')):
            for view in ('sup', 'inf', 'post', 'ant'): out[view][name] = outline(mesh, view)
    for side in ('left', 'right'):
        for view in ('sup', 'ant'): out[view]['cortex-' + side] = outline(m['cortex-' + side], view)
    # sections
    cz = float(np.mean([m['globus-pallidus-right'].bounds[:, 2].mean(), m['thalamus-right'].bounds[:, 2].mean()]))
    cy = float(m['globus-pallidus-right'].bounds[:, 1].mean())
    planes = {'midsag': ([-0.0012, 0, 0], [1, 0, 0], lambda p: np.c_[p[:, 2], -p[:, 1]]),
              'coronal': ([0, 0, cz], [0, 0, 1], lambda p: np.c_[p[:, 0], -p[:, 1]]),
              'axial': ([0, cy, 0], [0, 1, 0], lambda p: np.c_[-p[:, 0], -p[:, 2]])}
    for key, (origin, normal, to2d) in planes.items():
        for name, mesh in m.items():
            rings = section(mesh, origin, normal, to2d)
            if rings: out[key][name] = rings
    out['planes'] = {'coronal-z': round(cz, 5), 'axial-y': round(cy, 5), 'midsag-x': -0.0012}
    out['bounds'] = {name: [[round(float(x), 5) for x in row] for row in mesh.bounds] for name, mesh in m.items()}
    path = Path(__file__).resolve().parent / 'outlines.json'
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print('wrote', path, path.stat().st_size, 'bytes', {k: len(v) for k, v in out.items()})


if __name__ == '__main__': main()
