import bpy as b, numpy as np,sys,json,hashlib,random
from pathlib import Path
from mathutils import Vector,Quaternion,Euler
from math import *
P=Path(__file__).resolve().parent;D=P.parent
sys.path.insert(0,str(P))
from corpo import Modelo,ELENCO,rgb
import maos,rostos
def setup():
 b.ops.wm.read_factory_settings(use_empty=True)
 sc=b.context.scene;sc.render.engine='CYCLES';sc.render.fps=24
 sc.view_settings.view_transform='Standard';sc.view_settings.look='None'
 sc.render.resolution_percentage=100;sc.cycles.samples=7;sc.cycles.use_denoising=False
 sc.cycles.max_bounces=1;sc.cycles.transparent_max_bounces=32;sc.cycles.use_adaptive_sampling=False;sc.render.dither_intensity=.42
 sc.world=b.data.worlds.new('Linho');sc.world.use_nodes=True;sc.world.node_tree.nodes.get('Background').inputs[0].default_value=rgb('eee5d3')
 try:
  pf=b.context.preferences.addons['cycles'].preferences;pf.compute_device_type='METAL';pf.refresh_devices()
  for dv in pf.devices:dv.use=dv.type=='METAL'
  sc.cycles.device='GPU' if any(x.use for x in pf.devices) else 'CPU'
 except:pass
 cd=b.data.cameras.new('Vista de trabalho');cam=b.data.objects.new('Câmera',cd)
 sc.collection.objects.link(cam);sc.camera=cam;cd.type='ORTHO';cd.ortho_scale=3.55;cam.location=(0,-5,.967);cam.rotation_euler=(pi/2,0,0)
 sc.render.resolution_x=1720;sc.render.resolution_y=990
 return sc
def render(file,samples=7):
 sc=b.context.scene;sc.cycles.samples=samples;sc.render.filepath=str(file)
 b.ops.render.render(write_still=True)
def create(a):
 col=b.data.collections.new('FAROL_'+a['id']);b.context.scene.collection.children.link(col)
 md=Modelo(a,col,maos);hd,ctrl=md.finish(rostos);col.asset_mark()
 col.asset_data.description=a['papel']+' '+a['marca']
 b.context.view_layer.update()
 print('Pronto',a['id'],len(col.objects),len(md.rig.data.bones),flush=True)
 return md,ctrl
if __name__=='__main__':
 sc=setup()
 A=[create(a) for a in ELENCO]
 for i,(model,ctl) in enumerate(A):model.rig.location.x=[-1.218,-.391,.405,1.142][i]
 sc.render.use_persistent_data=True
 for ang in [0,67,165]:
  for model,ctl in A:model.rig.rotation_euler.z=radians(ang)
  render(D/'testes'/f'corpos{ang}.png',5)
