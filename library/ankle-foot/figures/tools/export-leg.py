"""Export the leg and foot meshes and the nerve and vessel curves the ankle-foot figures need from Z-Anatomy Startup.blend.

    <python with bpy> -I export-leg.py -- <Startup.blend> <out.npz>
Coordinates are written in model axes (x, z_blender, -y_blender), metres (x<0 = right side, y up, z anterior).
Only the right limb is exported. Then run project-outlines.py on the .npz.
Adapted from library/tmj/figures/tools/export-head.py."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--') + 1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
MESH_RE = re.compile(r'^(Tibia|Fibula|Talus|Calcaneus|Navicular bone|Cuboid bone|(Medial|Intermediate|Lateral) cuneiform bone|(First|Second|Third|Fourth|Fifth) metatarsal bone|'
                     r'(Proximal|Middle|Distal) phalanx of \w+ finger of foot|Femur|Patella|Sesamoid bones of foot|'
                     r'Tibialis anterior muscle|Tibialis posterior muscle|Extensor digitorum longus|Extensor hallucis longus|Tendon of extensor digitorum longus|'
                     r'Fibularis (longus|brevis|tertius) muscle|(Lateral|Medial) head of gastrocnemius|Soleus muscle|Plantaris muscle|Popliteus muscle|Calcaneal tendon|'
                     r'Flexor digitorum longus|Flexor hallucis longus|Abductor hallucis|Abductor digiti minimi of foot|Flexor digitorum brevis|Quadratus plantae muscle|'
                     r'Lumbrical muscles of foot|(Lateral|Medial) head of flexor hallucis brevis|(Oblique|Transverse) head of adductor hallucis|Flexor digiti minimi of foot|'
                     r'Plantar interossei muscles|Dorsal interossei muscles of foot|Extensor digitorum brevis|Extensor hallucis brevis|'
                     r'Plantar aponeurosis|Long plantar ligament|Plantar calcaneonavicular ligament|Plantar calcaneocuboid ligament|Interosseous membrane of leg|'
                     r'(Anterior|Posterior) talofibular ligament|Calcaneofibular ligament|(Anterior|Posterior|Transverse) tibiofibular ligament|Tibionavicular ligament|'
                     r'Tibiocalcaneal ligament|Posterior tibiotalar ligament|Talocalcaneal interosseous ligament|Calcaneonavicular ligament|Calcaneocuboid ligament|'
                     r'Flexor retinaculum of ankle|(Superior|Inferior) extensor retinaculum of ankle|(Superior|Inferior) fibular retinaculum|Deep transverse metatarsal ligament|'
                     r'Biceps femoris.*|Semitendinosus.*|Semimembranosus.*)\.(r|[eo]\d+r)$')
CURVE_RE = re.compile(r'^(Sciatic nerve|Tibial nerve|Common fibular nerve|Deep fibular nerve|Superficial fibular nerve|Sural nerve|Medial sural cutaneous nerve|'
                      r'Sural communicating branch of common fibular nerve|Saphenous nerve|Medial crural cutaneous branches of saphenous nerve|Medial plantar nerve|Lateral plantar nerve|'
                      r'Muscular branches of deep fibular nerve|Dorsal digital branches of (deep|superficial) fibular nerve|Common plantar digital branches of (medial|lateral) plantar nerve|'
                      r'Proper plantar digital branches of (medial|lateral) plantar nerve|Posterior tibial artery|Anterior tibial artery|Fibular artery|Small saphenous vein|Great saphenous vein|'
                      r'Lateral sural cutaneous nerve|Medial calcaneal branches.*|Lateral dorsal cutaneous nerve.*|(Medial|Intermediate) dorsal cutaneous nerve.*|Dorsalis pedis artery|Dorsal artery of foot)(\.r)?$')
dg = bpy.context.evaluated_depsgraph_get()
def conv(v): return np.c_[v[:, 0], v[:, 2], -v[:, 1]]   # blender (x, y, z-up) -> model (x, y-up, z-anterior)
meshes = {}
for o in D:
    if o.type != 'MESH' or not MESH_RE.match(o.name): continue
    ev = o.evaluated_get(dg); me = ev.to_mesh(); me.calc_loop_triangles()
    v = np.array([ev.matrix_world @ x.co for x in me.vertices], dtype=float)
    f = np.array([t.vertices[:] for t in me.loop_triangles], dtype=int)
    ev.to_mesh_clear()
    if len(f) == 0: print('NOFACES', o.name); continue
    meshes[o.name] = (conv(v), f)
curves = {}
for o in D:
    if o.type != 'CURVE' or not CURVE_RE.match(o.name): continue
    sp = []
    for s in o.data.splines:
        pts = [o.matrix_world @ bp.co for bp in s.bezier_points] if s.type == 'BEZIER' else [o.matrix_world @ p.co.xyz for p in s.points]
        if len(pts) > 1: sp.append(conv(np.array(pts, dtype=float)).round(5).tolist())
    curves[o.name] = sp
np.savez_compressed(outp, names=np.array(list(meshes), dtype=object), **{f'v{i}': m[0] for i, m in enumerate(meshes.values())}, **{f'f{i}': m[1] for i, m in enumerate(meshes.values())})
json.dump({'curves': curves}, open(outp + '.json', 'w'))
print('meshes', len(meshes), sorted(meshes)); print('curves', len(curves), sorted(curves))
for n, (v, f) in sorted(meshes.items()): print(n, v.min(0).round(3), v.max(0).round(3), len(f))
