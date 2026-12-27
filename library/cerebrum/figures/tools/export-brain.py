"""Export brain meshes (and skull bones) from Z-Anatomy Startup.blend.
    <python with bpy> -I export-brain.py -- <Startup.blend> <out.npz>
Coordinates in model axes (x, z_blender, -y_blender), metres."""
import bpy, sys, json, re
import numpy as np
blend, outp = sys.argv[sys.argv.index('--')+1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend, use_scripts=False)
D = bpy.data.objects
def anc(o):
    r=[]; p=o.parent
    while p: r.append(p.name); p=p.parent
    return r
ROOTS = ('Brain.g','Encephalon.g','Brain','Telencephalon.g','Diencephalon.g','Brainstem.g','Cerebellum.g','Hypophysis.g')
BONES = ['Frontal bone','Occipital bone','Parietal bone.r','Parietal bone.l','Temporal bone.r','Temporal bone.l','Sphenoid bone','Mandible','Maxilla.r','Zygomatic bone.r','Nasal bone.r','Atlas (C1)','Axis (C2)']
dg = bpy.context.evaluated_depsgraph_get()
def conv(v): return np.c_[v[:,0], v[:,2], -v[:,1]]
meshes = {}; info={}
for o in D:
    if o.type!='MESH' or len(o.data.vertices)<10: continue
    a = anc(o)
    isbrain = any(x in ROOTS for x in a) or o.name in ('Pineal gland',)
    if not (isbrain or o.name in BONES): continue
    if re.search(r'\.[a-z]?[ijst]$|\.o[lr]?$|\.e[lr]?$', o.name): continue
    ev=o.evaluated_get(dg); me=ev.to_mesh(); me.calc_loop_triangles()
    v=np.array([ev.matrix_world @ x.co for x in me.vertices],dtype=float)
    f=np.array([t.vertices[:] for t in me.loop_triangles],dtype=int)
    ev.to_mesh_clear()
    if len(f)==0: continue
    meshes[o.name]=(conv(v),f); info[o.name]={'parents':a[:3],'min':conv(v).min(0).round(4).tolist(),'max':conv(v).max(0).round(4).tolist()}
np.savez_compressed(outp, names=np.array(list(meshes),dtype=object), **{f'v{i}':m[0] for i,m in enumerate(meshes.values())}, **{f'f{i}':m[1] for i,m in enumerate(meshes.values())})
json.dump(info, open(outp+'.json','w'), indent=0)
print('meshes', len(meshes))
for n in sorted(meshes): print(n, '|', info[n]['parents'][0], info[n]['min'], info[n]['max'])
