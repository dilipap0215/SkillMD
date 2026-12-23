import sys,bpy as b,numpy as np,json
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent.parent
b.ops.wm.open_mainfile(filepath=str(D/'cenas/Caramelo-V4.blend'))
sc=b.context.scene;sc.render.use_sequencer=False
for c in sc.view_layers[0].layer_collection.children:c.exclude=c.name not in ['Remo','Botes','FAROL_MARA']
sc.frame_set(360)
O=b.data.objects
r=next(o for o in b.data.collections['FAROL_MARA'].objects if o.type=='ARMATURE')
H=O['MARA • Orientação'];ob=O['Remo de resgate'];raft=O['Bote inflável']
pts=[];dg=b.context.evaluated_depsgraph_get()
def local(o,m):
 e=o.evaluated_get(dg);me=e.to_mesh()
 if not me:return None
 a=np.empty(len(me.vertices)*3,dtype=np.float32);me.vertices.foreach_get('co',a)
 a=a.reshape((-1,3));mm=np.array(m@e.matrix_world)
 e.to_mesh_clear();return a@mm[:3,:3].T+mm[:3,3]
for x in list(H.children_recursive):
 if x.type in ['MESH','CURVE']:
  a=local(x,H.matrix_world.inverted())
  if a is not None and len(a):pts.append(a)
print('HEAD',len(pts),flush=True)
P=np.vstack(pts)
print('VÉRTICES',len(P),flush=True)
def distance(a,start,end):
 v=end-start
 q=a-start
 t=np.clip((q*v).sum(1)/(v@v),0,1)
 return np.linalg.norm(q-t[:,None]*v,axis=1).min()
stats=[]
for f in range(332,408):
 sc.frame_set(f)
 m=np.array(ob.matrix_world.inverted()@H.matrix_world)
 a=P@m[:3,:3].T+m[:3,3]
 gap=min(distance(a,np.array([0.,0.,0.]),np.array([0.,0.,-1.58]))-.021,distance(a,np.array([-.081,0.,0.]),np.array([.081,0.,0.]))-.023)
 c=np.array(ob.matrix_world.inverted()@raft.matrix_world@Vector((0,-1.29,.23)))
 axis=np.array(ob.matrix_world.to_3x3().inverted()@Vector((1,0,0)))
 samp=np.linspace(-1.58,0,151)[:,None]*np.array([0,0,1])
 clear=np.linalg.norm(np.cross(samp-c,axis),axis=1).min()-.245-.021
 stats.append([f,round(gap,4),round(clear,4)])
print('DISTÂNCIAS MÍNIMAS',np.min(stats,axis=0),flush=True)
(D/'cenas/folgas.json').write_text(json.dumps(dict(colunas=['quadro','folga da haste e do punho até os vértices da cabeça em m','folga da haste até o tubo lateral aproximado em m'],dados=stats),ensure_ascii=False))
if 'vistas' in sys.argv:
 cam=sc.camera;cam.animation_data_clear();cam.data.animation_data_clear();cam.data.dof.use_dof=False;cam.data.lens=48
 sc.render.resolution_x=448;sc.render.resolution_y=448;sc.cycles.device='CPU';sc.render.use_persistent_data=True;sc.cycles.samples=4
 for f in [362,369,376]:
  sc.frame_set(f)
  for j,d in enumerate([(-3.25,0,.67),(0,-3.25,.67)]):
   center=r.matrix_world.translation+Vector((-.38,-.299,.577))
   cam.location=center+Vector(d);cam.rotation_quaternion=(-Vector(d)).to_track_quat('-Z','Y')
   sc.render.filepath=str(D/f'testes/ortho-{f}-{j}.png');b.ops.render.render(write_still=True)
