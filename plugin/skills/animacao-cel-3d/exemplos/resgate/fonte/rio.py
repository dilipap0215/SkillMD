from estudio import *
from mundo import key
def nodes(tr):
 tr.nodes.clear()
 def make(typ,**kw):
  n=tr.nodes.new('ShaderNode'+typ)
  j=len(tr.nodes);n.location=(j%6*222,-(j//6)*328)
  for k,v in kw.items():setattr(n,k,v)
  return n
 def setv(n,k,v):
  if isinstance(v,b.types.NodeSocket):tr.links.new(v,n.inputs[k])
  else:n.inputs[k].default_value=v
  return n
 def op(t,a,v):
  n=make('Math',operation=t);setv(n,0,a);setv(n,1,v);return n.outputs[0]
 def ramp(val,colors,interp='EASE'):
  n=make('ValToRGB');setv(n,0,val)
  r=n.color_ramp;r.interpolation=interp
  for k,(pos,col) in enumerate(colors):
   e=r.elements[k] if k<2 else r.elements.new(pos)
   e.position=pos;e.color=rgb(col)
  return n.outputs[0]
 return make,setv,op,ramp
def sky(sc):
 sc.cycles.max_bounces=1;sc.cycles.glossy_bounces=1;sc.cycles.diffuse_bounces=0
 make,setv,op,ramp=nodes(sc.world.node_tree)
 vec=make('TexCoord').outputs['Generated']
 sep=setv(make('SeparateXYZ'),0,vec)
 z=op('ABSOLUTE',sep.outputs['Z'],0)
 c=ramp(z,[(0,'ffefcd'),(.052,'c4edfa'),(.22,'61c7f6'),(.57,'358de7'),(1.,'2376cc')])
 n=make('TexNoise');setv(n,0,vec);setv(n,'Scale',5.5);setv(n,'Detail',3.)
 mix=make('MixRGB')
 setv(mix,0,op('MINIMUM',.77,op('MAXIMUM',0,op('MULTIPLY',11,op('SUBTRACT',n.outputs['Fac'],.535)))))
 setv(mix,1,c);setv(mix,2,rgb('fffbe7'))
 bg=setv(make('Background'),0,mix.outputs[0]);setv(make('OutputWorld'),0,bg.outputs[0])
def material(mud=False):
 mat=b.data.materials.new('Torrente • limo e espuma' if mud else 'Rio • corrente e reflexos')
 mat.use_nodes=True;make,setv,op,ramp=nodes(mat.node_tree)
 geo=make('NewGeometry')
 def ripple(scale,vel,detail):
  n=make('VectorMath',operation='MULTIPLY');setv(n,0,geo.outputs['Position']);setv(n,1,scale)
  s=make('VectorMath',operation='ADD');setv(s,0,n.outputs[0])
  for f in [0,1040]:key(s.inputs[1],'default_value',f,tuple(f*x/24 for x in vel))
  noise=make('TexNoise');setv(noise,0,s.outputs[0]);setv(noise,'Scale',1.);setv(noise,'Detail',detail);setv(noise,'Roughness',.48)
  return noise.outputs['Fac']
 main=ripple((.32,1.09,.27),(.18,.46,.022),2.4)
 fine=ripple((1.39,6.3,1.18),(-.42,1.65,.123),1.87)
 height=op('ADD',op('MULTIPLY',main,.8),op('MULTIPLY',fine,.2))
 bump=make('Bump');setv(bump,'Height',height);setv(bump,'Distance',.165 if not mud else .23);setv(bump,'Strength',.42)
 normal=bump.outputs[0]
 grad=[(.19,'073f54'),(.44,'0c6775'),(.58,'258689'),(.73,'60aca7'),(.895,'c4e3bb')] if not mud else [(.15,'433838'),(.4,'785232'),(.56,'ae7544'),(.7,'d39a55'),(.888,'f9cc90')]
 col=ramp(height,grad)
 rf=make('Fresnel');setv(rf,'IOR',1.37);setv(rf,'Normal',normal)
 fr=op('ADD',.165 if mud else .325,op('MULTIPLY',rf.outputs[0],.494))
 refl=make('BsdfAnisotropic')
 setv(refl,'Color',fr);setv(refl,'Roughness',.043);setv(refl,'Normal',normal)
 dot=make('VectorMath',operation='DOT_PRODUCT');setv(dot,0,normal);setv(dot,1,(.108,-.193,.975))
 glint=op('MULTIPLY',op('MAXIMUM',0,op('SUBTRACT',dot.outputs[1],.9977)),307.)
 foam=op('MAXIMUM',0,op('MULTIPLY',op('SUBTRACT',height,.662 if mud else .713),9))
 mix=make('MixRGB');setv(mix,0,op('MINIMUM',1.,op('ADD',glint,foam)));setv(mix,1,col);setv(mix,2,rgb('fff9d8'))
 emission=make('Emission');setv(emission,0,mix.outputs[0]);setv(emission,1,.76)
 add=make('AddShader');setv(add,0,emission.outputs[0]);setv(add,1,refl.outputs[0])
 setv(make('OutputMaterial'),0,add.outputs[0])
 return mat
