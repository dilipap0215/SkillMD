from pathlib import Path
import bpy as b,re,numpy as np,json,hashlib,collections
D=Path(__file__).resolve().parents[1]
b.ops.wm.open_mainfile(filepath=str(D/'cenas/Caramelo-V4.blend'))
targets={'Enchente':('Folhas','Copa','Ramo','Arruela','Cabeça de parafuso','Pedra','Parafuso'),'Campo':('Folhas','Copa','Ramo','Flor'),'Entorno':('Folhas','Copa','Ramo'),'Reboque':('Folhas','Copa','Ramo'),'Dique':('Torrão','Arvoredo','Mata ciliar','Pedra','Luminária'),'Botes':('Ilhós','Remendo')}
records={};cache=set();stats=collections.Counter()
for col,types in targets.items():
 for o in b.data.collections[col].objects:
  n=re.sub(r'\.\d+$','',o.name)
  if o.type!='MESH' or n not in types or len(o.modifiers) or o.data.shape_keys or len(o.data.materials)!=1:continue
  m=o.data
  xyz=np.empty(len(m.vertices)*3,dtype='f');m.vertices.foreach_get('co',xyz)
  xyz=xyz.reshape((-1,3))
  mid=(xyz.max(0)+xyz.min(0))/2;scale=np.ptp(xyz,axis=0)/2
  if min(scale)<1e-5:continue
  v=((xyz-mid)/scale).round(5)+0.0
  m.calc_loop_triangles()
  t=np.empty(len(m.loop_triangles)*3,dtype='i');m.loop_triangles.foreach_get('vertices',t)
  ratio=.24 if n in ['Folhas','Flor','Arvoredo','Pedra','Torrão'] else .35
  k=hashlib.sha256(v.tobytes()+t.tobytes()+str(ratio).encode()).hexdigest()[:16]
  records[o.name]=dict(key=k,n=n,c=col,ratio=ratio,mid=mid.tolist(),scale=scale.tolist(),tri=len(t)//3)
  stats[n]+=1
  if k in cache:continue
  cache.add(k)
  body=''.join('v %.5f %.5f %.5f\n'%tuple(r) for r in v)+''.join('f %d %d %d\n'%tuple(r) for r in 1+t.reshape((-1,3)))
  (D/'originais'/f'{k}.obj').write_text(body)
(D/'dados/manifesto.json').write_text(json.dumps(records,ensure_ascii=False))
print(len(records),len(cache),stats)
