from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from estudio import *
data=json.loads((P/"poses.json").read_text(encoding="utf-8"))
out=D/'elenco';out.mkdir(exist_ok=True)
(out/'poses.json').write_text(json.dumps(data,ensure_ascii=False,indent=1))
cat=[]
for a in ELENCO:
 sc=setup()
 md,ctl=create(a)
 k=a['id'];arq=out/(k+'.blend')
 sc.camera.data.ortho_scale=2.22;sc.camera.location.z=a['altura']*.524;sc.render.resolution_x=760;sc.render.resolution_y=1260
 sc.name='Farol • '+a['nome']
 for area in b.context.screen.areas:
  if area.type=='VIEW_3D':
   q=area.spaces.active;q.overlay.show_overlays=False;q.shading.color_type='MATERIAL'
   q.region_3d.view_perspective='CAMERA'
 b.context.preferences.filepaths.save_version=0
 b.ops.wm.save_as_mainfile(filepath=str(arq),compress=True)
 cat.append(dict(**a,colecao=md.c.name,arquivo=arq.name,sha256=hashlib.sha256(arq.read_bytes()).hexdigest(),ossos=len(md.rig.data.bones)))
(out/'catalogo.json').write_text(json.dumps(dict(versao='1.2',atores=cat),ensure_ascii=False,indent=2))
print('ELENCO SALVO',len(cat))
