"""Export the neck meshes, nerve and vessel curves the cervical figures need from Z-Anatomy Startup.blend.

    <python with bpy> -I export-neck.py -- <Startup.blend> <out.npz>
Coordinates are written in model axes (x, z_blender, -y_blender), metres. Then run project-outlines.py on the .npz."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
UNPAIRED = ['Occipital bone', 'Mandible', 'Hyoid bone', 'Atlas (C1)', 'Axis (C2)', 'Sphenoid bone', 'Frontal bone', 'Manubrium of sternum', 'Body of sternum',
            'Thyroid cartilage', 'Cricoid cartilage', 'Trachea', 'Thyroid gland', 'Nuchal ligament', 'White matter of spinal cord'] + \
           [f'Vertebra C{i}' for i in range(3, 8)] + [f'Vertebra T{i}' for i in range(1, 8)] + [f'Intervertebral disc C{i}-C{i+1}' for i in range(2, 7)]
PAIRED = ['Temporal bone', 'Parietal bone', 'Zygomatic bone', 'Maxilla', 'Nasal bone', 'Clavicle', 'First rib', 'Second rib', 'Third rib', 'Scapula',
          'Sternocleidomastoid muscle', 'Scalenus anterior muscle', 'Scalenus medius muscle', 'Scalenus posterior muscle', 'Longus colli muscle', 'Longus capitis muscle',
          'Rectus anterior capitis muscle', 'Rectus lateralis capitis muscle', 'Rectus posterior major capitis muscle', 'Rectus posterior minor capitis muscle',
          'Obliquus inferior capitis muscle', 'Obliquus superior capitis muscle', 'Splenius capitis muscle', 'Splenius colli muscle', 'Semispinalis colli muscle',
          'Spinalis capitis muscle', 'Spinalis colli muscle', 'Longissimus capitis muscle', 'Longissimus colli muscle', 'Multifidus colli muscle', 'Levator scapulae',
          'Descending part of trapezius muscle', 'Transverse part of trapezius muscle', 'Ascending part of trapezius muscle', 'Omohyoid muscle', 'Sternohyoid muscle',
          'Platysma', 'Spinal ganglion']
want = set(UNPAIRED)
for n in PAIRED: want |= {n + '.r', n + '.l'}
dg = bpy.context.evaluated_depsgraph_get()
def conv(v): return np.c_[v[:, 0], v[:, 2], -v[:, 1]]   # blender (x, y, z-up) -> model (x, y-up, z-anterior)
meshes = {}
for n in sorted(want):
    o = D.get(n)
    if not o or o.type != 'MESH': print('MISSING', n); continue
    ev = o.evaluated_get(dg); me = ev.to_mesh(); me.calc_loop_triangles()
    v = np.array([ev.matrix_world @ x.co for x in me.vertices], dtype=float)
    f = np.array([t.vertices[:] for t in me.loop_triangles], dtype=int)
    if len(f) == 0: print('NOFACES', n); continue
    meshes[n] = (conv(v), f); ev.to_mesh_clear()
CUR = r'^(Accessory nerve|Roots of brachial plexus|Superior trunk of brachial|Middle trunk of brachial|Inferior trunk of brachial|Vertebral artery|Right subclavian artery|Left subclavian artery|Right subclavian vein|Left subclavian vein|Right common carotid|Left common carotid|Internal carotid artery|External carotid artery|Internal jugular vein|External jugular vein|Sympathetic trunk|Anterior root of spinal nerve|Posterior root of spinal nerve|Occipital artery|Vagus nerve|Dorsal scapular nerve|Long thoracic nerve|Suprascapular nerve|Hypoglossal nerve|Brachiocephalic trunk|Thyrocervical trunk|Anterior division of|Posterior division of)'
curves = {}
for o in D:
    if o.type == 'CURVE' and re.search(CUR, o.name):
        sp = []
        for s in o.data.splines:
            pts = [o.matrix_world @ bp.co for bp in s.bezier_points] if s.type == 'BEZIER' else [o.matrix_world @ p.co.xyz for p in s.points]
            if len(pts) > 1: sp.append(conv(np.array(pts, dtype=float)).round(5).tolist())
        curves[o.name] = {'splines': sp, 'bevel': o.data.bevel_depth}
np.savez_compressed(outp, names=np.array(list(meshes), dtype=object), **{f'v{i}': m[0] for i, m in enumerate(meshes.values())}, **{f'f{i}': m[1] for i, m in enumerate(meshes.values())})
json.dump({'curves': curves}, open(outp + '.json', 'w'))
print('meshes', len(meshes), 'curves', len(curves))
for n, (v, f) in meshes.items(): print(n, len(f), v.min(0).round(3).tolist(), v.max(0).round(3).tolist())
print(sorted(curves))
