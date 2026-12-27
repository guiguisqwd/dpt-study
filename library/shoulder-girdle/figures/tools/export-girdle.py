"""Export the meshes, nerve and vessel curves and label points the shoulder-girdle figures need from Z-Anatomy Startup.blend.

    <python with bpy> -I export-girdle.py -- <Startup.blend> <out.npz>
Right-side and midline objects only. Coordinates are written in model axes (x, z_blender, -y_blender), metres.
Then run project-outlines.py on the .npz. Z-Anatomy swaps the names of the ascending and descending parts of trapezius
(see library/shoulder/3d/atlas-addon.json); they are exported here under the corrected names."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
RIBS = ['First', 'Second', 'Third', 'Fourth', 'Fifth', 'Sixth', 'Seventh', 'Eighth', 'Ninth', 'Tenth', 'Eleventh', 'Twelfth']
SIDED = (['Clavicle', 'Scapula', 'Humerus', 'Hip bone'] + [r + ' rib' for r in RIBS]
         + ['Costal cartilage of ' + r.lower() + ' rib' for r in RIBS[:10]]
         + ['Ascending part of trapezius muscle', 'Transverse part of trapezius muscle', 'Descending part of trapezius muscle',
            'Rhomboid major muscle', 'Rhomboid minor muscle', 'Levator scapulae', 'Serratus anterior muscle', 'Pectoralis minor muscle',
            'Subclavius muscle', 'Clavicular head of pectoralis major muscle', 'Sternocostal head of pectoralis major muscle',
            '(Abdominal part of pectoralis major muscle)', 'Latissimus dorsi muscle', 'Acromial part of deltoid muscle',
            'Clavicular part of deltoid muscle', 'Scapular spinal part of deltoid muscle', 'Sternocleidomastoid muscle',
            'Anterior sternoclavicular ligament', 'Posterior sternoclavicular ligament', 'Costoclavicular ligament',
            'Articular disc of sternoclavicular joint', 'Articular capsule of sternoclavicular joint',
            'Acromioclavicular ligament', 'Articular capsule of acromioclavicular joint', 'Conoid ligament', 'Trapezoid ligament',
            'Coraco-acromial ligament', 'Coracoacromial ligament', 'Superior transverse scapular ligament',
            'Posterior layer of thoracolumbar fascia'])
MID = (['Manubrium of sternum', 'Body of sternum', 'Xiphoid process', 'Occipital bone', 'Sacrum', 'Atlas (C1)', 'Axis (C2)',
        'Interclavicular ligament', 'Mandible', 'Nuchal ligament']
       + ['Vertebra C%d' % i for i in range(3, 8)] + ['Vertebra T%d' % i for i in range(1, 13)] + ['Vertebra L%d' % i for i in range(1, 6)])
SWAP = {'Ascending part of trapezius muscle.r': 'Descending part of trapezius muscle.r',
        'Descending part of trapezius muscle.r': 'Ascending part of trapezius muscle.r'}
want = [n + '.r' for n in SIDED] + MID
dg = bpy.context.evaluated_depsgraph_get()
def conv(v): return np.c_[v[:,0], v[:,2], -v[:,1]]
meshes = {}
for n in want:
    o = D.get(n)
    if not o or o.type != 'MESH': print('MISSING', n); continue
    ev = o.evaluated_get(dg); me = ev.to_mesh(); me.calc_loop_triangles()
    v = np.array([ev.matrix_world @ x.co for x in me.vertices], dtype=float)
    f = np.array([t.vertices[:] for t in me.loop_triangles], dtype=int)
    if len(f) == 0: print('NOFACES', n); continue
    out = SWAP.get(n, n)
    meshes[out if out.endswith('.r') else out + '.m'] = (conv(v), f); ev.to_mesh_clear()
CUR = r'^(Accessory nerve \(XI\)|Dorsal scapular nerve|Long thoracic nerve|Thoracodorsal nerve|Lateral pectoral nerve|Medial pectoral nerve|Subclavian nerve|Suprascapular nerve|Roots of brachial plexus|Superior trunk of brachial plexus|Middle trunk of brachial plexus|Inferior trunk of brachial plexus|Lateral cord of brachial plexus|Medial cord of brachial plexus|Posterior cord of brachial plexus|Axillary artery|Subclavian artery|Subclavian vein|Axillary vein|Thoracodorsal artery|Lateral thoracic artery|Dorsal scapular artery|Thoraco-acromial artery|Thoracoacromial artery|Cephalic vein|Transverse cervical artery)\.r$'
curves = {}
for o in D:
    if o.type != 'CURVE' or not re.search(CUR, o.name): continue
    sp = []
    for s in o.data.splines:
        pts = [o.matrix_world @ bp.co for bp in s.bezier_points] if s.type == 'BEZIER' else [o.matrix_world @ p.co.xyz for p in s.points]
        if len(pts) > 1: sp.append(conv(np.array(pts, dtype=float)).round(5).tolist())
    curves[o.name] = {'splines': sp, 'bevel': o.data.bevel_depth}
LABEL_BONES = ('Clavicle.r', 'Scapula.r', 'Humerus.r', 'Manubrium of sternum', 'Body of sternum', 'Occipital bone', 'Vertebra C7', 'First rib.r')
labels = {}
for o in D:
    if o.type == 'MESH' and o.name.endswith(('.j', '.i')) and len(o.data.vertices) == 2 and o.parent and o.parent.parent:
        gp = o.parent.parent.name
        if gp in LABEL_BONES:
            vs = conv(np.array([o.matrix_world @ v.co for v in o.data.vertices], dtype=float))
            labels[o.name[:-2] + '|' + gp] = {'ends': vs.round(5).tolist()}
np.savez_compressed(outp, names=np.array(list(meshes), dtype=object), **{f'v{i}': m[0] for i, m in enumerate(meshes.values())}, **{f'f{i}': m[1] for i, m in enumerate(meshes.values())})
json.dump({'curves': curves, 'labels': labels}, open(outp + '.json', 'w'))
print('meshes', len(meshes), 'curves', len(curves), 'labels', len(labels))
print(sorted(curves)); print(sorted(labels))
for n in ('Scapula.r', 'Clavicle.r', 'Manubrium of sternum.m', 'Vertebra C7.m', 'Vertebra T12.m', 'Occipital bone.m', 'Ascending part of trapezius muscle.r', 'Descending part of trapezius muscle.r'):
    if n in meshes: v = meshes[n][0]; print(n, v.min(0).round(3), v.max(0).round(3))
