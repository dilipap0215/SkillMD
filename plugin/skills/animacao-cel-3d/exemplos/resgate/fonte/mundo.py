from math import *
import numpy as np,random
from mathutils import Vector
import bpy as b
from corpo import rgb
def key(o,k,i,v):
 setattr(o,k,v);o.keyframe_insert(data_path=k,frame=i)
def group(n):
 global co
 co=b.data.collections.new(n);b.context.scene.collection.children.link(co)
def obj(n,geo=None,pa=None,p=(0,0,0)):
 o=b.data.objects.new(n,geo);co.objects.link(o);o.parent=pa;o.location=p
 return o
inks={}
def pigment(h):
 if not isinstance(h,str):return h
 if h in inks:return inks[h]
 m=b.data.materials.new(h);inks[h]=m;m.use_nodes=True
 nd=m.node_tree;nd.nodes.clear();N=nd.nodes.new;lk=nd.links.new
 vals=h.strip('#').split('/');c=rgb(vals[0]);m.diffuse_color=c
 out=N('ShaderNodeEmission');out.inputs[0].default_value=c
 if h[0]!='#':
  n=N('ShaderNodeNewGeometry');dp=N('ShaderNodeVectorMath');dp.operation='DOT_PRODUCT';lk(n.outputs['Normal'],dp.inputs[0]);dp.inputs[1].default_value=(-.6,-.23,.772)
  u=N('ShaderNodeMath');u.operation='GREATER_THAN';lk(dp.outputs[1],u.inputs[0]);u.inputs[1].default_value=.01
  mix=N('ShaderNodeMixRGB');mix.inputs[1].default_value=rgb(vals[1]) if len(vals)>1 else tuple((np.array(c[:3])*[.48,.51,.66]+.007).clip(0,1))+(1,)
  mix.inputs[2].default_value=c;lk(u.outputs[0],mix.inputs[0]);lk(mix.outputs[0],out.inputs[0])
 lk(out.outputs[0],N('ShaderNodeOutputMaterial').inputs[0]);return m
def mesh(n,v,f,h,parent=None,p=(0,0,0)):
 m=b.data.meshes.new(n);m.from_pydata(v,[],f);m.update();m.materials.append(pigment(h));return obj(n,m,parent,p)
def box(n,p,r,h,parent=None,be=0):
 v=[(a*r[0]/2,c*r[1]/2,d*r[2]/2) for d in [-1,1] for a,c in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 o=mesh(n,v,[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],h,parent,p)
 if be:
  q=o.modifiers.new('Madeira','BEVEL');q.segments=3;q.width=be
 return o
def line(n,v,r,h,parent=None,w=None,cy=False):
 d=b.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=1;d.use_fill_caps=True
 s=d.splines.new('POLY');s.points.add(len(v)-1);s.use_cyclic_u=cy
 for i,pt in enumerate(v):s.points[i].co=(*pt,1);s.points[i].radius=w[i] if w else 1
 d.materials.append(pigment(h))
 return obj(n,d,parent)
def torus(n,root,r,t,h):
 return line(n,[(r*cos(q),r*sin(q),0) for q in np.arange(64)*pi/32],t,h,root,cy=True)
def water(parent,dist,scuro=False):
 import rio
 m=rio.material()
 size=242
 xx,yy=np.meshgrid(np.linspace(-dist,dist,size),np.linspace(-dist,dist,size))
 def wave(ph):
  zz=.033*np.sin(yy*3.51+xx*1.18+ph)+.025*np.sin(xx*2.04-yy*3.18-ph)+.012*np.sin(yy*5.3+xx*3.81+ph)
  return np.stack((xx,yy,zz),-1).reshape(-1,3).astype('f')
 F=[(i,i+1,i+1+size,i+size) for i in range(size*(size-1)) if i%size!=size-1]
 base=wave(0);water=mesh('Água',base,F,m,parent);water.data.polygons.foreach_set('use_smooth',np.ones(len(F),bool));water.shape_key_add(name='Nível')
 for j in range(2):
  k=water.shape_key_add(name='Onda');k.slider_min=-1
  delta=wave(pi*.5) if j else base.copy();delta[:,:2]=0
  k.data.foreach_set('co',(delta+base).ravel())
  if not j:k.slider_min=-2
  for i in range(0,1109,6):
   a=i*pi/24
   key(k,'value',i,sin(a) if j else cos(a)-1)
 return water
