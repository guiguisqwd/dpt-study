"""Export the thigh, knee and leg meshes, nerve and vessel curves and label points the knee figures need from Z-Anatomy Startup.blend.

    <python with bpy> -I export-knee.py -- <Startup.blend> <out.npz>
Coordinates are written in model axes (x, z_blender, -y_blender), metres (x<0 = right side, y up, z anterior).
Then run project-outlines.py on the .npz."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
BONES = ['Femur', 'Tibia', 'Fibula', 'Patella', 'Hip bone', 'Talus', 'Calcaneus']
GROUPS = ['Anterior compartment of thigh.g', 'Medial compartment of thigh.g', 'Posterior compartment of thigh.g', 'Knee joint.g',
          'Superior tibiofibular joint.g', 'Superficial part of posterior compartment of leg.g', 'Deep part of posterior compartment of leg.g',
          'Anterior compartment of leg.g', 'Lateral compartment of leg.g', 'Bursae of lower limb.g', 'Superficial gluteal muscles.g']
EXTRA = ['Iliotibial tract', 'Fascia lata', 'Popliteal fascia', 'Tensor fasciae latae', 'Sacrum', 'Interosseous membrane of leg']
want = {b + '.r' for b in BONES + EXTRA} | {'Sacrum'}
for o in D:
    if o.type == 'MESH' and o.name.endswith('.r') and o.parent and o.parent.name in GROUPS: want.add(o.name)
dg = bpy.context.evaluated_depsgraph_get()
def conv(v): return np.c_[v[:,0], v[:,2], -v[:,1]]
meshes = {}
for n in sorted(want):
    o = D.get(n)
    if not o or o.type != 'MESH': print('MISSING', n); continue
    ev = o.evaluated_get(dg); me = ev.to_mesh()
    me.calc_loop_triangles()
    v = np.array([ev.matrix_world @ x.co for x in me.vertices], dtype=float)
    f = np.array([t.vertices[:] for t in me.loop_triangles], dtype=int)
    if len(f) == 0: print('NOFACES', n); ev.to_mesh_clear(); continue
    meshes[n] = (conv(v), f)
    ev.to_mesh_clear()
curves = {}
CUR = r'^(Femoral nerve|Saphenous nerve|Infrapatellar branch|Medial crural|Anterior cutaneous branches of femoral|Sciatic nerve|Tibial nerve|Common fibular nerve|Superficial fibular nerve|Deep fibular nerve|Medial sural|Sural|Lateral sural|Obturator nerve|Anterior branch of obturator|Posterior branch of obturator|Lateral femoral cutaneous|Posterior femoral cutaneous|Femoral artery|Popliteal artery|Popliteal vein|Femoral vein|Great saphenous vein|Small saphenous vein|Superior lateral genicular|Superior medial genicular|Inferior lateral genicular|Inferior medial genicular|Middle genicular|Descending genicular|Anterior tibial artery|Posterior tibial artery|Patellar anastomosis|Muscular branches of femoral|Muscular branches of tibial|Nerve to)'
for o in D:
    if o.type != 'CURVE' or not o.name.endswith('.r'): continue
    anc = []; p = o.parent
    while p: anc.append(p.name); p = p.parent
    if re.search(CUR, o.name) or any(re.search(r'^(Femoral nerve|Tibial nerve|Common fibular nerve|Sciatic nerve|Saphenous nerve)', a) for a in anc):
        sp = []
        for s in o.data.splines:
            pts = [o.matrix_world @ (bp.co) for bp in s.bezier_points] if s.type == 'BEZIER' else [o.matrix_world @ p.co.xyz for p in s.points]
            if len(pts) > 1: sp.append(conv(np.array(pts, dtype=float)).round(5).tolist())
        curves[o.name] = {'splines': sp, 'bevel': o.data.bevel_depth, 'parents': anc[:2]}
labels = {}
for o in D:
    if o.type == 'MESH' and o.name.endswith(('.j', '.i')) and len(o.data.vertices) == 2 and o.parent and o.parent.parent:
        gp = o.parent.parent.name
        if gp in ('Femur.r', 'Tibia.r', 'Fibula.r', 'Patella.r') or (gp.endswith('.r') and gp in want):
            lab = conv(np.array([o.parent.matrix_world.translation], dtype=float))[0]
            vs = conv(np.array([o.matrix_world @ v.co for v in o.data.vertices], dtype=float))
            labels[o.name[:-2] + '|' + gp] = {'label': lab.round(5).tolist(), 'line': vs.round(5).tolist()}
np.savez_compressed(outp, names=np.array(list(meshes), dtype=object), **{f'v{i}': m[0] for i, m in enumerate(meshes.values())}, **{f'f{i}': m[1] for i, m in enumerate(meshes.values())})
json.dump({'curves': curves, 'labels': labels}, open(outp + '.json', 'w'))
print('meshes', len(meshes)); print(sorted(meshes))
print('curves', sorted(curves))
print('labels', sorted(labels))
for n in ['Femur.r', 'Tibia.r', 'Patella.r', 'Fibula.r']:
    v = meshes[n][0]; print(n, v.min(0).round(3), v.max(0).round(3))
