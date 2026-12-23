from pathlib import Path
import bpy as b,json,numpy as np,collections
D=Path(__file__).resolve().parents[1]
b.ops.wm.open_mainfile(filepath=str(D/'cenas/Caramelo-V4.blend'))
sc=b.context.scene;data=json.loads((D/'dados/manifesto.json').read_text())
cache={}; stats=collections.defaultdict(lambda:[0,0,0])
def read(k):
 if k in cache:return cache[k]
 v=[];t=[]
 for l in (D/'reduzidos'/(k+'.obj')).read_text().splitlines():
  if l.startswith('v '):v.append(list(map(float,l.split()[1:])))
  if l.startswith('f '):t.append(tuple(int(i.split('/')[0])-1 for i in l.split()[1:]))
 a=np.array(v);assert len(v)>3 and len(t)>3 and np.isfinite(a).all()
 assert max(abs(a.min(0)+1).max(),abs(a.max(0)-1).max())<.13,k
 a=(a-a.min(0))*2/np.ptp(a,axis=0)-1
 cache[k]=(a,t);return a,t
def count():return sum(len(o.data.loop_triangles) for o in sc.objects if o.type=='MESH')
before=count()
for name,r in data.items():
 o=sc.objects[name];m=o.data
 assert m.users==1 and len(m.materials)==1 and not m.shape_keys
 v,t=read(r['key']);v=v*r['scale']+r['mid']
 smooth=m.polygons[0].use_smooth
 m.clear_geometry();m.from_pydata(v.tolist(),[],t);m.polygons.foreach_set('use_smooth',np.full(len(t),smooth,dtype=bool));m.update()
 assert not m.validate() and len(m.materials)==1
 cur=stats[r['c']];cur[0]+=1;cur[1]+=r['tri'];cur[2]+=len(t)
after=count()
print('MESH',before,after,dict(stats),flush=True)
assert before-after==sum(a-b for _,a,b in stats.values())
(D/'dados/malhas.json').write_text(json.dumps(dict(before=before,after=after,objects=len(sc.objects),groups=stats),ensure_ascii=False,indent=1))
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(D/'cenas/Hibrido.blend'),compress=True,relative_remap=True)
