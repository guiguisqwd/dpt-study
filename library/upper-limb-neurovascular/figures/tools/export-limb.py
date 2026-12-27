"""Export the right upper-limb and chest-wall meshes, nerve, artery and vein centre lines and label points that the
upper limb nerves and vessels figures need from Z-Anatomy Startup.blend (the pinned file in site/build/atlas/source.json).

    <python with bpy> -I export-limb.py -- <Startup.blend> <out.npz>
Coordinates are written in model axes (x, z_blender, -y_blender), metres. Then run project-outlines.py on the .npz.
Adapted from library/elbow/figures/tools/export-arm.py."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
BONES = ['Humerus', 'Radius', 'Ulna', 'Scapula', 'Clavicle', 'First rib', 'Second rib', 'Third rib', 'Fourth rib', 'Fifth rib', 'Sixth rib',
         'Costal cartilage of first rib', 'Costal cartilage of second rib', 'Costal cartilage of third rib', 'Costal cartilage of fourth rib',
         'Costal cartilage of fifth rib', 'Costal cartilage of sixth rib',
         'Seventh rib', 'Eighth rib', 'Ninth rib', 'Tenth rib', 'Eleventh rib', 'Twelfth rib', 'Hip bone']
MID = ['Manubrium of sternum', 'Body of sternum', 'Vertebra C7', 'Sacrum'] + ['Vertebra T%d' % k for k in range(1, 13)] + ['Vertebra L%d' % k for k in range(1, 6)]
MUS = ['Clavicular head of pectoralis major muscle', 'Sternocostal head of pectoralis major muscle', '(Abdominal part of pectoralis major muscle)',
       'Pectoralis minor muscle', 'Subclavius muscle', 'Latissimus dorsi muscle', 'Teres major muscle', 'Teres minor muscle', 'Subscapularis muscle',
       'Serratus anterior muscle', 'Coracobrachialis muscle', 'Long head of biceps brachii', 'Short head of biceps brachii', 'Brachialis muscle',
       'Long head of triceps brachii', 'Lateral head of triceps brachii', 'Medial head of triceps brachii',
       'Acromial part of deltoid muscle', 'Clavicular part of deltoid muscle', 'Scapular spinal part of deltoid muscle',
       'Brachioradialis muscle', 'Superficial head of pronator teres', 'Deep head of pronator teres', 'Supinator', 'Pronator quadratus',
       'Flexor carpi radialis', 'Palmaris longus muscle', 'Humeral head of flexor carpi ulnaris', 'Ulnar head of flexor carpi ulnaris',
       'Humero-ulnar head of flexor digitorum superficialis', 'Radial head of flexor digitorum superficialis', 'Flexor digitorum profundus',
       'Flexor pollicis longus', 'Abductor pollicis longus', 'Extensor pollicis brevis', 'Extensor pollicis longus',
       'Extensor carpi radialis longus', 'Extensor carpi radialis brevis', 'Scalenus anterior muscle', 'Scalenus medius muscle',
       'Oblique head of adductor pollicis', 'Transverse head of adductor pollicis', 'Abductor digiti minimi of hand',
       'Flexor retinaculum of wrist', 'Palmar aponeurosis', 'Pisohamate ligament', 'Interosseous membrane of forearm', 'Clavipectoral fascia',
       'Anterior axillary nodes', 'Posterior axillary nodes', 'Lateral axillary nodes', 'Central axillary nodes', 'Apical axillary nodes',
       'Infraclavicular nodes', 'Interpectoral nodes', 'Cubital nodes', 'Supratrochlear nodes', 'Brachial nodes',
       'Cubital fossa', 'Deltopectoral triangle', 'Medial bicipital groove', 'Lateral bicipital groove',
       'Medial intermuscular septum of arm', 'Lateral intermuscular septum of arm']
want = {n + '.r' for n in BONES + MUS} | set(MID)
for o in D:  # hand bones
    if o.type == 'MESH' and o.name.endswith('.r') and re.search(r'(metacarpal bone|phalanx of .* of hand|Scaphoid|Lunate|Triquetrum|Pisiform|Trapezium|Trapezoid|Capitate|Hamate) ?', o.name) and not re.search(r'ligament|joint', o.name): want.add(o.name)
dg = bpy.context.evaluated_depsgraph_get()
def conv(v): return np.c_[v[:,0], v[:,2], -v[:,1]]
meshes = {}
for n in sorted(want):
    o = D.get(n)
    if not o or o.type != 'MESH': print('MISSING', n); continue
    ev = o.evaluated_get(dg); me = ev.to_mesh(); me.calc_loop_triangles()
    v = np.array([ev.matrix_world @ x.co for x in me.vertices], dtype=float)
    f = np.array([t.vertices[:] for t in me.loop_triangles], dtype=int)
    if len(f) == 0: print('NOFACES', n); continue
    meshes[n] = (conv(v), f); ev.to_mesh_clear()
CUR = r'((?<!m)axillary|brachial|radial|ulnar|cephalic|basilic|cubital|palmar|thoracic artery|thoracic vein|thoraco-acromial|thoracodorsal|subscapular|circumflex (humeral|scapular)|interosseous|collateral|antebrachial|pectoral nerve|long thoracic|median nerve|musculocutaneous|dorsal (venous network|digital|metacarpal|carpal)|deep brachial|subclavian nerve)'
SKIP = r'(heart|vena cava|aorta|Maxillary|sacral|plantar|fibular|foot|Internal thoracic)'
curves = {}
for o in D:
    if o.type != 'CURVE': continue
    ok = (o.name.endswith('.r') and re.search(CUR, o.name, re.I) and not re.search(SKIP, o.name)) or o.name in ('Right subclavian artery', 'Right subclavian vein', 'Brachiocephalic trunk', 'Right brachiocephalic vein')
    if not ok: continue
    sp = []
    for s in o.data.splines:
        pts = [o.matrix_world @ bp.co for bp in s.bezier_points] if s.type == 'BEZIER' else [o.matrix_world @ p.co.xyz for p in s.points]
        if len(pts) > 1: sp.append(conv(np.array(pts, dtype=float)).round(5).tolist())
    curves[o.name] = {'splines': sp, 'bevel': o.data.bevel_depth}
labels = {}
for o in D:
    if o.type == 'MESH' and o.name.endswith(('.j', '.i')) and len(o.data.vertices) == 2 and o.parent and o.parent.parent:
        gp = o.parent.parent.name
        if gp in ('Humerus.r', 'Radius.r', 'Ulna.r', 'Scapula.r', 'Clavicle.r', 'First rib.r', 'Hamate bone.r', 'Scaphoid bone.r', 'Trapezium bone.r'):
            vs = conv(np.array([o.matrix_world @ v.co for v in o.data.vertices], dtype=float))
            labels[o.name[:-2] + '|' + gp] = {'ends': vs.round(5).tolist()}
np.savez_compressed(outp, names=np.array(list(meshes), dtype=object), **{f'v{i}': m[0] for i, m in enumerate(meshes.values())}, **{f'f{i}': m[1] for i, m in enumerate(meshes.values())})
json.dump({'curves': curves, 'labels': labels}, open(outp + '.json', 'w'))
print('meshes', len(meshes), 'curves', len(curves), 'labels', len(labels))
print(sorted(curves))
for n in ('Humerus.r', 'Radius.r', 'First rib.r', 'Clavicle.r'):
    v = meshes[n][0]; print(n, v.min(0).round(3), v.max(0).round(3))
