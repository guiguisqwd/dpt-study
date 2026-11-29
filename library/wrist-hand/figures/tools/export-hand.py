"""Export the forearm and hand meshes, nerve and vessel curves the wrist-hand figures need from Z-Anatomy Startup.blend.

    <python with bpy> -I export-hand.py -- <Startup.blend> <out.npz>
Coordinates are written in model axes (x, z_blender, -y_blender), metres. Then run project-outlines.py on the .npz."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
BONES = ['Humerus', 'Radius', 'Ulna', 'Scaphoid bone', 'Lunate bone', 'Triquetrum bone', 'Pisiform bone', 'Trapezium bone', 'Trapezoid bone', 'Capitate bone', 'Hamate bone']
BONES += [f'{n} metacarpal bone' for n in ('First', 'Second', 'Third', 'Fourth', 'Fifth')]
BONES += [f'{p} phalanx of {n} finger of hand' for n in ('first', 'second', 'third', 'fourth', 'fifth') for p in ('Proximal', 'Middle', 'Distal') if not (n == 'first' and p == 'Middle')]
MUS = ['Flexor carpi radialis', 'Palmaris longus muscle', 'Humeral head of flexor carpi ulnaris', 'Ulnar head of flexor carpi ulnaris', 'Humero-ulnar head of flexor digitorum superficialis',
       'Radial head of flexor digitorum superficialis', 'Flexor digitorum profundus', 'Flexor pollicis longus', 'Pronator quadratus', 'Superficial head of pronator teres', 'Deep head of pronator teres',
       'Brachioradialis muscle', 'Extensor carpi radialis longus', 'Extensor carpi radialis brevis', 'Extensor digitorum', 'Extensor digiti minimi', 'Humeral head of extensor carpi ulnaris',
       'Ulnar head of extensor carpi ulnaris', 'Abductor pollicis longus', 'Extensor pollicis brevis', 'Extensor pollicis longus', 'Extensor indicis', 'Supinator',
       'Abductor digiti minimi of hand', 'Abductor pollicis brevis', 'Deep head of flexor pollicis brevis', 'Superficial head of flexor pollicis brevis', 'Flexor digiti minimi of hand',
       'Opponens digiti minimi muscle of hand', 'Opponens pollicis muscle', 'Oblique head of adductor pollicis', 'Transverse head of adductor pollicis', 'Lumbrical muscles of hand',
       'Palmar interossei muscles', 'Dorsal interossei muscles of hand', 'Palmaris brevis muscle', 'Palmaris brevis']
OTHER = ['Flexor retinaculum of wrist', 'Extensor retinaculum of wrist', 'Palmar aponeurosis', 'Interosseous membrane of forearm', 'Articular disc of distal radio-ulnar joint',
         'Common flexor tendon sheath', 'Tendon sheath of flexor pollicis longus', 'Tendon sheath of flexor carpi radialis', 'Synovial sheaths of digits of hand',
         'Tendon sheath - abd. pollicis longus - ext. pollicis brevis', 'Tendon sheath of extensors carpi radialis', 'Tendon sheath of extensor pollicis longus',
         'Tendon sheath of extensor digitorum and extensor indicis', 'Tendon sheath of extensor digiti minimi manus', 'Tendon sheath of extensor carpi ulnaris',
         'Scapholunate interosseous ligament', 'Lunotriquetral interosseous ligament', 'Radioscaphocapitate ligament', 'Dorsal radiocarpal ligament', 'Radial collateral ligament of wrist joint',
         'Ulnar collateral ligament of wrist joint', 'Palmar radio-ulnar ligament', 'Dorsal radio-ulnar ligament', 'Deep transverse metacarpal ligament', 'Pisohamate ligament',
         'Collateral metacarpophalangeal ligaments', 'Palmar interphalangeal ligaments', 'Cruciform part of fibrous sheath of digit of hand', 'Annular part of fibrous sheath of digit of hand',
         'Ulnolunate ligament', 'Ulnotriquetral ligament']
want = {n + '.r' for n in BONES + MUS + OTHER}
dg = bpy.context.evaluated_depsgraph_get()
def conv(v): return np.c_[v[:, 0], v[:, 2], -v[:, 1]]   # blender (x, y, z-up) -> model (x, y-up, z-anterior)
meshes = {}
for n in sorted(want):
    o = D.get(n)
    if not o or o.type != 'MESH': print('MISSING', n); continue
    ev = o.evaluated_get(dg); me = ev.to_mesh()
    me.calc_loop_triangles()
    v = np.array([ev.matrix_world @ x.co for x in me.vertices], dtype=float)
    f = np.array([t.vertices[:] for t in me.loop_triangles], dtype=int)
    if len(f) == 0: print('NOFACES', n); continue
    meshes[n] = (conv(v), f)
    ev.to_mesh_clear()
curves = {}
CUR = r'(median nerve|ulnar nerve|radial nerve|interosseous nerve of forearm|Radial artery|Ulnar artery|palmar arch|digital branches|Palmar branch|Dorsal branch of ulnar|Median nerve|Ulnar nerve|Radial nerve|Cephalic vein|Dorsal venous network|Principal artery of thumb)'
for o in D:
    if o.type != 'CURVE' or not o.name.endswith('.r') or not re.search(CUR, o.name) or 'vein' in o.name.lower() and 'ephalic' not in o.name: continue
    sp = []
    for s in o.data.splines:
        pts = [o.matrix_world @ bp.co for bp in s.bezier_points] if s.type == 'BEZIER' else [o.matrix_world @ p.co.xyz for p in s.points]
        if len(pts) > 1: sp.append(conv(np.array(pts, dtype=float)).round(5).tolist())
    curves[o.name] = {'splines': sp}
np.savez_compressed(outp, names=np.array(list(meshes), dtype=object), **{f'v{i}': m[0] for i, m in enumerate(meshes.values())}, **{f'f{i}': m[1] for i, m in enumerate(meshes.values())})
json.dump({'curves': curves}, open(outp + '.json', 'w'))
print('meshes', len(meshes), 'curves', len(curves))
print(sorted(curves))
