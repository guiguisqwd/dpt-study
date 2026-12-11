"""Export the meshes, nerve and vessel curves the nerve-plexus figures need from Z-Anatomy Startup.blend
(right side: neck to hand, lumbar spine to foot).

    <python with bpy> -I export-plexus.py -- <Startup.blend> <out.npz>
Coordinates are written in model axes (x, z_blender, -y_blender), metres. Then run project-outlines.py on the .npz."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
MID = ['Atlas (C1)', 'Axis (C2)'] + ['Vertebra C%d' % k for k in range(3, 8)] + ['Vertebra T%d' % k for k in (1, 2, 12)] + \
      ['Vertebra L%d' % k for k in range(1, 6)] + ['Sacrum', 'Coccyx', 'Manubrium of sternum', 'Spinal dura']
SIDE = ['Clavicle', 'Scapula', 'Humerus', 'Radius', 'Ulna', 'First rib', 'Second rib', 'Hip bone', 'Femur', 'Patella', 'Tibia', 'Fibula',
        'Talus', 'Calcaneus', 'Cuboid bone', 'Navicular bone', 'Medial cuneiform bone', 'Intermediate cuneiform bone', 'Lateral cuneiform bone',
        'Scalenus anterior muscle', 'Scalenus medius muscle', 'Pectoralis minor muscle', 'Psoas major', 'Iliacus muscle', 'Piriformis muscle',
        'Inguinal ligament', 'Sacrospinous ligament', 'Sacrotuberous ligament', 'Supinator', 'Superficial head of pronator teres',
        'Deep head of pronator teres', 'Flexor retinaculum of wrist', 'Flexor retinaculum of ankle', 'Coracobrachialis muscle',
        'Long head of biceps brachii', 'Short head of biceps brachii', 'Extensor carpi radialis longus', 'Long head of triceps brachii',
        'Lateral head of triceps brachii', 'Medial head of triceps brachii', 'Flexor digitorum profundus', 'Abductor digiti minimi of hand',
        'Rectus femoris muscle', 'Vastus lateralis muscle', 'Vastus medialis muscle', 'Vastus intermedius muscle', 'Tibialis anterior muscle',
        'Extensor hallucis longus', 'Lateral head of gastrocnemius', 'Medial head of gastrocnemius', 'Soleus muscle',
        'Obturator internus', 'Obturator membrane', 'Quadratus lumborum muscle']
want = set(MID) | {n + '.r' for n in SIDE}
for o in D:
    if o.type == 'MESH' and o.name.endswith('.r') and re.search(r'(metacarpal bone|phalanx of .* of hand|Scaphoid|Lunate bone|Triquetrum|Pisiform|Trapezium|Trapezoid bone|Capitate|Hamate|metatarsal bone|phalanx of .* of foot)', o.name) and 'ligament' not in o.name:
        want.add(o.name)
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
NERVE_GROUPS = ('brachial plexus', 'lumbar plexus', 'sacral plexus', 'lumbar nerves', 'Spinal nerves', 'sacral nerves')
def in_group(o):
    p = o
    while p is not None:
        if any(g.lower() in p.name.lower() for g in NERVE_GROUPS): return True
        if re.search(r'^(Median|Ulnar|Radial|Axillary|Musculocutaneous|Femoral|Obturator|Sciatic|Tibial|Common fibular|Deep fibular|Superficial fibular|Saphenous|Sural|Medial plantar|Lateral plantar) nerve', p.name): return True
        p = p.parent
    return False
ART = r'^(Subclavian artery|Axillary artery|Brachial artery|Femoral artery|Popliteal artery|External iliac artery|Cauda equina)(\.r)?$'
curves = {}
for o in D:
    if o.type != 'CURVE' or o.name.endswith('.l'): continue
    if not (re.search(ART, o.name) or (in_group(o) and (o.name.endswith('.r') or '.' not in o.name[-3:]))): continue
    sp = []
    for s in o.data.splines:
        pts = [o.matrix_world @ bp.co for bp in s.bezier_points] if s.type == 'BEZIER' else [o.matrix_world @ p.co.xyz for p in s.points]
        if len(pts) > 1: sp.append(conv(np.array(pts, dtype=float)).round(5).tolist())
    curves[o.name] = {'splines': sp, 'bevel': o.data.bevel_depth, 'parent': o.parent.name if o.parent else ''}
np.savez_compressed(outp, names=np.array(list(meshes), dtype=object), **{f'v{i}': m[0] for i, m in enumerate(meshes.values())}, **{f'f{i}': m[1] for i, m in enumerate(meshes.values())})
json.dump({'curves': curves}, open(outp + '.json', 'w'))
print('meshes', len(meshes), 'curves', len(curves))
for k, c in sorted(curves.items()):
    a = np.array([p for s in c['splines'] for p in s]) if c['splines'] else np.zeros((1, 3))
    print(k, '|', c['parent'], '|', len(c['splines']), a.min(0).round(3).tolist(), a.max(0).round(3).tolist())
for n in ('Humerus.r', 'Femur.r', 'Vertebra C7', 'Vertebra L5', 'Sacrum', 'Tibia.r', 'Radius.r'):
    v = meshes[n][0]; print(n, v.min(0).round(3), v.max(0).round(3))
