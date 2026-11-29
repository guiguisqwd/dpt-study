"""Export the right upper-limb meshes, nerve and vessel curves and label points the elbow figures need from Z-Anatomy Startup.blend.

    <python with bpy> -I export-arm.py -- <Startup.blend> <out.npz>
Coordinates are written in model axes (x, z_blender, -y_blender), metres. Then run project-outlines.py on the .npz."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
BONES = ['Humerus', 'Radius', 'Ulna', 'Scapula', 'Clavicle']
MUS = ['Long head of biceps brachii', 'Short head of biceps brachii', 'Brachialis muscle', 'Coracobrachialis muscle',
       'Long head of triceps brachii', 'Lateral head of triceps brachii', 'Medial head of triceps brachii', 'Anconeus muscle',
       'Brachioradialis muscle', 'Superficial head of pronator teres', 'Deep head of pronator teres', 'Supinator', 'Pronator quadratus',
       'Extensor carpi radialis longus', 'Extensor carpi radialis brevis', 'Extensor digitorum', 'Extensor digiti minimi',
       'Humeral head of extensor carpi ulnaris', 'Ulnar head of extensor carpi ulnaris', 'Flexor carpi radialis', 'Palmaris longus muscle',
       'Humeral head of flexor carpi ulnaris', 'Ulnar head of flexor carpi ulnaris', 'Humero-ulnar head of flexor digitorum superficialis',
       'Radial head of flexor digitorum superficialis', 'Deltoid muscle', 'Acromial part of deltoid muscle', 'Clavicular part of deltoid muscle',
       'Scapular spinal part of deltoid muscle',
       'Ulnar collateral ligament', 'Radial collateral ligament', 'Annular ligament of radius', 'Articular capsule of elbow joint',
       'Interosseous membrane of forearm', 'Bicipitoradial bursa', 'Subtendinous bursa of triceps brachii muscle', 'Cubital fossa']
want = {n + '.r' for n in BONES + MUS}
for o in D:  # hand bones for context
    if o.type == 'MESH' and o.name.endswith('.r') and re.search(r'(metacarpal|phalanx of .* of hand|Scaphoid|Lunate|Triquetrum|Pisiform|Trapezium|Trapezoid|Capitate|Hamate)', o.name): want.add(o.name)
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
CUR = r'^(Musculocutaneous nerve|Lateral antebrachial cutaneous nerve|Median nerve|Anterior interosseous nerve of forearm|Ulnar nerve|Radial nerve|Deep branch of radial nerve|Superficial branch of radial nerve|Posterior interosseous nerve of forearm|Medial antebrachial cutaneous nerve|Posterior antebrachial cutaneous nerve|Muscular branches of (radial|median|ulnar) nerve|Brachial artery|Radial artery|Ulnar artery|Deep brachial artery|Basilic vein|Cephalic vein|Median cubital vein|Axillary nerve|Lateral cord of brachial plexus|Medial cord of brachial plexus|Posterior cord of brachial plexus|Axillary artery|Superior ulnar collateral artery|Inferior ulnar collateral artery|Radial collateral artery|Common interosseous artery)\.r$'
curves = {}
for o in D:
    if o.type != 'CURVE' or not re.search(CUR, o.name): continue
    sp = []
    for s in o.data.splines:
        pts = [o.matrix_world @ bp.co for bp in s.bezier_points] if s.type == 'BEZIER' else [o.matrix_world @ p.co.xyz for p in s.points]
        if len(pts) > 1: sp.append(conv(np.array(pts, dtype=float)).round(5).tolist())
    curves[o.name] = {'splines': sp, 'bevel': o.data.bevel_depth}
labels = {}
for o in D:
    if o.type == 'MESH' and o.name.endswith(('.j', '.i')) and len(o.data.vertices) == 2 and o.parent and o.parent.parent:
        gp = o.parent.parent.name
        if gp in ('Humerus.r', 'Radius.r', 'Ulna.r') or (gp in want):
            vs = conv(np.array([o.matrix_world @ v.co for v in o.data.vertices], dtype=float))
            lab = conv(np.array([o.parent.matrix_world.translation], dtype=float))[0]
            labels[o.name[:-2] + '|' + gp] = {'ends': vs.round(5).tolist(), 'text': lab.round(5).tolist()}
np.savez_compressed(outp, names=np.array(list(meshes), dtype=object), **{f'v{i}': m[0] for i, m in enumerate(meshes.values())}, **{f'f{i}': m[1] for i, m in enumerate(meshes.values())})
json.dump({'curves': curves, 'labels': labels}, open(outp + '.json', 'w'))
print('meshes', len(meshes), 'curves', len(curves), 'labels', len(labels))
print(sorted(curves)); print(sorted(labels))
for n in ('Humerus.r','Radius.r','Ulna.r'):
    v=meshes[n][0]; print(n, v.min(0).round(3), v.max(0).round(3))
