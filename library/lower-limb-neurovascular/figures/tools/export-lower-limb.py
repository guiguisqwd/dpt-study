"""Export the meshes and the artery, vein and nerve centre lines the lower-limb neurovascular figures need
from Z-Anatomy Startup.blend (right side: pelvis to foot).

    <python with bpy> -I export-lower-limb.py -- <Startup.blend> <out.npz>
Coordinates are written in model axes (x, z_blender, -y_blender), metres. Then run project-outlines.py on the .npz."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--') + 1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
MID = ['Vertebra L4', 'Vertebra L5', 'Sacrum', 'Coccyx']
SIDE = ['Hip bone', 'Femur', 'Patella', 'Tibia', 'Fibula', 'Talus', 'Calcaneus', 'Cuboid bone', 'Navicular bone',
        'Medial cuneiform bone', 'Intermediate cuneiform bone', 'Lateral cuneiform bone',
        'Sartorius muscle', 'Adductor longus', 'Pectineus muscle', 'Iliacus muscle', 'Psoas major', 'Adductor magnus', '(Adductor minimus)',
        'Adductor brevis', 'Gracilis muscle', 'Vastus medialis muscle', 'Vastus lateralis muscle', 'Vastus intermedius muscle',
        'Rectus femoris muscle', 'Tensor fasciae latae', 'Long head of biceps femoris', 'Short head of biceps femoris',
        'Semimembranosus muscle', 'Semitendinosus muscle', 'Lateral head of gastrocnemius', 'Medial head of gastrocnemius',
        'Soleus muscle', 'Plantaris muscle', 'Popliteus muscle', 'Tibialis anterior muscle', 'Extensor digitorum longus',
        'Extensor hallucis longus', 'Fibularis longus muscle', 'Fibularis brevis muscle', 'Fibularis tertius muscle',
        'Tibialis posterior muscle', 'Flexor digitorum longus', 'Flexor hallucis longus', 'Calcaneal tendon', 'Gluteus maximus muscle',
        'Piriformis muscle', 'Inguinal ligament', 'Fascia lata', 'Crural fascia', 'Iliotibial tract', 'Lateral femoral intermuscular septum',
        'Medial femoral intermuscular septum', 'Anterior intermuscular septum of leg', 'Posterior intermuscular septum of leg',
        'Transverse intermuscular septum of leg', 'Interosseous membrane of leg', 'Flexor retinaculum of ankle',
        'Superior extensor retinaculum of ankle', 'Inferior extensor retinaculum of ankle', 'Superior fibular retinaculum',
        'Popliteal fascia', 'Iliopectineal arch', 'Inferior superficial inguinal nodes', 'Superolateral superficial inguinal nodes',
        'Superomedial superficial inguinal nodes', '(Proximal deep inguinal node)', '(Intermediate deep inguinal node)',
        'Deep popliteal nodes', 'Superficial popliteal nodes', 'Sacrotuberous ligament', 'Sacrospinous ligament', 'Obturator membrane',
        'Abductor hallucis', 'Extensor digitorum brevis', 'Extensor hallucis brevis', 'Plantar aponeurosis']
want = set(MID) | {n + '.r' for n in SIDE}
for o in D:
    if o.type == 'MESH' and o.name.endswith('.r') and re.search(r'(metatarsal bone|phalanx of .* of foot)', o.name) and 'ligament' not in o.name:
        want.add(o.name)
dg = bpy.context.evaluated_depsgraph_get()
def conv(v): return np.c_[v[:, 0], v[:, 2], -v[:, 1]]
meshes = {}
for n in sorted(want):
    o = D.get(n)
    if not o or o.type != 'MESH': print('MISSING', n); continue
    ev = o.evaluated_get(dg); me = ev.to_mesh(); me.calc_loop_triangles()
    v = np.array([ev.matrix_world @ x.co for x in me.vertices], dtype=float)
    f = np.array([t.vertices[:] for t in me.loop_triangles], dtype=int)
    if len(f) == 0: print('NOFACES', n); continue
    meshes[n] = (conv(v), f); ev.to_mesh_clear()
SKIP = re.compile(r'(palmar|ulnar|radial|median|hand|carp|antebrach|interosseous a|penis|colic|sigmoid|mesenteric|anorectal|ileo|Ileal|vesical|uter|vagin|rectal|Appendicular|ovarian|testicular|deferen|umbilical|aort)', re.I)
curves = {}
for o in D:
    if o.type != 'CURVE' or o.name.endswith('.l') or SKIP.search(o.name): continue
    sp = []
    for s in o.data.splines:
        pts = [o.matrix_world @ bp.co for bp in s.bezier_points] if s.type == 'BEZIER' else [o.matrix_world @ p.co.xyz for p in s.points]
        if len(pts) > 1: sp.append(conv(np.array(pts, dtype=float)).round(5).tolist())
    if not sp: continue
    a = np.array([p for s in sp for p in s])
    if a[:, 1].min() > 0.97 or a[:, 0].max() > 0.03: continue   # lower limb only; right side (x < 0)
    curves[o.name] = {'splines': sp, 'bevel': o.data.bevel_depth, 'parent': o.parent.name if o.parent else ''}
np.savez_compressed(outp, names=np.array(list(meshes), dtype=object), **{f'v{i}': m[0] for i, m in enumerate(meshes.values())}, **{f'f{i}': m[1] for i, m in enumerate(meshes.values())})
json.dump({'curves': curves}, open(outp + '.json', 'w'))
print('meshes', len(meshes), 'curves', len(curves))
for k, c in sorted(curves.items()):
    a = np.array([p for s in c['splines'] for p in s])
    print(k, '|', c['parent'], '|', len(c['splines']), a.min(0).round(3).tolist(), a.max(0).round(3).tolist())
