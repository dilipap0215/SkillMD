from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from estudio import *
import mundo as m, cavalo as ca
from mundo import key,box,obj,line
from cavalo import egg
from mathutils import Matrix
sc=setup();sc.name='Caramelo • Canoas';sc.frame_start=0;sc.frame_end=1039;sc.cycles.max_bounces=0
sc.render.resolution_x=720;sc.render.resolution_y=1280;sc.render.image_settings.compression=8;sc.render.image_settings.color_mode='RGB'
cam=sc.camera;cd=cam.data;cam.rotation_mode='QUATERNION';cd.type='PERSP';cd.sensor_fit='VERTICAL';cd.sensor_height=36;cd.clip_start=.018
cd.dof.use_dof=True;cd.dof.aperture_fstop=7
import rio,arte
rio.sky(sc)
R=random.Random(673);u=R.uniform
from voo import shot,bairro
def load(name,col):
 with b.data.libraries.load(str(D/'elenco'/(name+'.blend')),link=False) as (src,tgt):tgt.collections=[col]
 c=tgt.collections[0];sc.collection.children.link(c);return c
horse=load('Caramelo','Elenco • Caramelo');O=horse.objects;h=O['Caramelo']
m.co=horse;arte.acabamento_cavalo(h)
def move(o,i,pos,x=0,y=0,z=0):
 key(o,'location',i,pos);key(o,'rotation_euler',i,tuple(radians(a) for a in (x,y,z)))
for i in [0,591]:move(h,i,(0,0,.425))
for i,a,b1 in [(0,-2,1),(22,5,1),(44,12,5),(65,-3,-1),(81,2,-3),(148,8,1),(202,2,3),(245,1,1),(266,4,-1),(294,10,6),(323,-4,-4),(372,4,1),(405,1,1),(435,9,0),(470,7,-2),(513,7,0),(560,18,5),(591,32,7),(592,3,0),(759,3,0),(760,7,-2),(838,3,-1),(882,-4,3),(911,-3,0),(912,-3,-2),(945,1,-3),(964,11,2),(986,5,-1),(1018,-2,0),(1039,1,-2)]:
 for ob,angle in [('Pescoço',a),('Cabeça',b1)]:key(O[ob],'rotation_euler',i,(0,radians(angle),0))
for f in range(0,1047,6):
 key(O['Respiração'],'scale',f,(1,1+.019*sin(f/9),1+.022*sin(f/9)))
 key(O['Cauda'],'rotation_euler',f,(.169*sin(f/9)+.053*sin(f/4.67) if f<592 or f>759 else 0,.06*cos(f/12),0))
 for s in (-1,1):key(O['Orelha '+str(s)],'rotation_euler',f,(s*(.19+.14*cos(f*.19)),.26*sin(f/11+s),0))
for s in (-1,1):
 for f in [22,160,199,290,410,473,840,949,1002]:
  for j,r in [(-3,1),(0,.07),(3,1)]:key(O['Olho '+str(s)],'scale',f+j,(1,1,r))
 for i,r in [(539,1),(564,.06),(759,.06),(760,1)]:key(O['Olho '+str(s)],'scale',i,(1,1,r))
for i,r in [(0,0),(455,0),(456,1),(911,1),(912,0)]:key(O['Cabresto'],'scale',i,(r,r,r))
m.group('Enchente');city=obj('Mathias Velho');m.water(city,28)
def tree(x,y,z,pa):
 arte.folhagem(x,y,z,pa)
 line('Tronco',[(x,y,0),(x,y,z)],.14,'594449',pa)
 for j in range(8):
  egg('Copa',(x+u(-1,1),y+u(-.88,.88),z+u(-.74,.52)),(u(.73,1.38),1,.95),R.choice(['278664/194a50','74ad43/146556','469741/154355']),pa)
for row in range(1,4):
 for k in range(-3,4):
  x,y=k*7.6+u(-1,1),row*7+u(-.8,.8);z=u(.1,1.46);w=u(4.45,6.4)
  col=R.choice(['d95533/99243b','ed8241/b24837','446389/1f3655','d54436/762836'])
  arte.bairro(x,y,z,w,city,col)
  box('Casa',(x,y,z-1),(w,4.1,2),R.choice(['ffb849','ffdfa4','5acbb6','ef9067']),city)
  for j in (-1,1):
   box('Janela',(x+j*1.2,y-2.06,z-.87),(1.11,.05,1.09),'#314053',city)
   box('Caixilho',(x+j*1.2,y-2.1,z-.87),(.066,.05,1.09),'#e5c89e',city)
   box('Telhado',(x,y+j*1.1,z+.392),(w+.46,2.4,.128),col,city).rotation_euler.x=-j*.33
   for l in range(21):
    a=x+(l/20-.5)*(w+.38)
    line('Telha',[(a,y,z+.87),(a,y+j*2.23,z+.099)],.036,col,city)
  line('Cumeeira',[(x-w*.5-.24,y,z+.85),(x+w*.5+.24,y,z+.85)],.108,col,city)
  if R.random()<.67:tree(x-3.51,y+1.9,u(1.32,3.55),city)
for y in [3.68,11.74]:
 for i in range(-2,3):
  x=4.45+9*i
  line('Poste',[(x,y,-.1),(x,y,3.95)],.089,'786959',city)
  box('Travessa',(x,y,3.6),(.095,1.12,.089),'504142',city)
  for off in [-.44,0,.44]:
   box('Isolador',(x,y+off,3.69),(.085,.081,.122),'243441',city)
   line('Fio',[(x+9*t,y+off,3.75-1.82*t*(1-t)) for t in np.linspace(0,1,18)],.011,'#24273b',city)
for i in range(26):
 x=u(-27,27);arte.skyline(x,25,u(1,3),u(6,15)/2,city,R.choice(['#89b7c4','#aec8c5','#b2c4af']))
for j in [-1,1]:
 box('Aba',(0,j*1.25,.154),(5.48,2.13,.096),'497d91/30435b',city).rotation_euler.x=-j*.218
 for k in range(-22,23):
  x=k*.121
  line('Fibrocimento',[(x,.262*j,.414),(x,2.31*j,-.031)],.035,'779caf/395366',city)
box('Cumeeira',(0,0,.361),(5.52,.555,.124),'d6c5a6/595463',city,.033)
for x in [-2.6,-1.61,-.12,1.38,2.58]:
 for y in (-.19,.19):egg('Parafuso',(x,y,.422),(.026,.025,.015),'#4a4550',city)
egg('Sombra',(.06,0,.423),(1.04,.22,.002),'#655453',city)
arte.telhado(city)
for j in range(27):
 x=.121*((j%10)-3)+.061
 drip=line('Filete de água',[(0,0,0),(0,-.071,-.016),(0,-.176,-.039)],.0084,'#c1d6d3',city,[.024,.69,.98])
 for f in [208,238]:
  y=-.32-.749*((j*.77)%1)-.036*(f-208)
  key(drip,'location',f,(x,y,.459+y*.221))
 for f,a in [(207,0),(210,1),(236,1),(238,0)]:key(drip,'scale',f,(a,)*3)
def save():
 arte.volume()
 for c in sc.collection.children:
  if c.name=='Reboque':
   for o in c.objects:
    if o.parent and o.parent.name=='Bote inflável':
     for f,scale in [(0,0),(591,0),(592,1)]:key(o,'scale',f,(scale,)*3)
 sc.frame_set(0);sc.render.use_sequencer=False  # Exemplo silencioso
 b.context.preferences.filepaths.save_version=0
 b.ops.wm.save_as_mainfile(filepath=str(D/'cenas'/('Caramelo.blend' if 'previa' in sys.argv else 'Caramelo-V4.blend')),compress=True,relative_remap=True)
bairro(tree)
for f,z in [(0,-.03),(32,-.075),(56,-.21),(78,-.33),(111,0)]:
 head=O['Cabeça'];sc.frame_set(f);key(head,'rotation_euler',f,(0,head.rotation_euler.y,z))
for leg in O:
 if leg.name.startswith('Perna dianteira') and leg.location.y<0:
  for f,r in [(209,0),(231,0),(238,-.036),(243,-.044),(252,.019),(259,.017),(267,0)]:
   key(leg,'rotation_euler',f,(r*.88,r*.19,0));key(leg,'location',f,(.484-1.19*r*.19,-.17+1.19*r*.88,.004*abs(r)*22))
if 'piloto' in sys.argv:
 shot(0,88,'Do bairro ao Caramelo',None,None,None,None,36)
 save();sys.exit(0)
poses=json.loads((D/'elenco/poses.json').read_text())
def actor(name):
 c=load(name,'FAROL_'+name)
 r=next(o for o in c.objects if o.type=='ARMATURE')
 r.rotation_mode='XYZ'
 return r
M=actor('MARA');V=actor('BENTO')
def pose(r,i,n,p,ang,head=(0,0,0)):
 move(r,i,p,z=ang)
 for pb in r.pose.bones:
  pb.rotation_quaternion=poses['poses'][n].get(pb.name,(1,0,0,0))
  if pb.name=='head':pb.rotation_quaternion=Euler(tuple(map(radians,head))).to_quaternion()
  pb.keyframe_insert('rotation_quaternion',frame=i)
  if pb.name=='hips':
   pb.location=[x*r['altura']/1.8 for x in poses['deslocamentos'].get(n,{}).get(pb.name,[0,0,0])]
   pb.keyframe_insert('location',frame=i)
m.group('Botes');raft=obj('Bote inflável')
def inflatable(pa):
 box('Base',(0,0,.088),(4.05,2.44,.222),'364457',pa,.09)
 for i in range(15):
  box('Piso',((i-7)*.25,0,.202),(.246,2.33,.058),'757975/443c4a',pa,.018)
 v=[]
 for j in range(84):
  t=2*pi*j/84
  v.append((2.11*copysign(abs(cos(t))**.42,cos(t)),1.29*copysign(abs(sin(t))**.42,sin(t)),.23))
 line('Flutuador',v,.239,'fc6024/ab2c25',pa,cy=True)
 line('Friso',[(x*1.11,y*1.18,z) for x,y,z in v],.031,'#272338',pa,cy=True)
 for j in range(0,84,7):line('Faixa refletiva',[v[j-1],v[j],v[j+1]],.243,'f9d579/b96c48',pa)
 for s in [-1,1]:
  for i in [-1,0,1]:
   line('Alça',[(i-.14,s*1.39,.43),(i-.1,s*1.39,.51),(i+.1,s*1.39,.51),(i+.14,s*1.39,.43)],.024,'#303140',pa)
inflatable(raft)
arte.casco(raft)
for f,w in [(0,.787),(591,.787),(592,1.)]:key(raft,"scale",f,(1,w,1))
def boat(f):
 if f<592:return (7.4-2.47*min(1,(f-332)/76),-.82,.021*sin(f*.19))
 return (3.44-(f-592)*.05,-6.4,.024*sin(f*.24))
for f in [0,331]:move(raft,f,(0,0,-18));move(M,f,(0,0,-15))
for f in [0,407]:move(V,f,(0,0,-15))
m.group('Remo');paddle=obj('Remo de resgate');bench=box('Banco',(0,-.67,.49),(.5,.89,.094),'523942',raft,.047)
for i,scale in [(591,1),(592,0)]:key(bench,'scale',i,(scale,)*3)
import remo
remo.modelar(paddle)
def row(f):return remo.remar(f,boat)
for k in range(4):
 a=345+24*k
 if a>407:continue
 orig,ang=row(a+6)
 pt=orig+ang.to_matrix()@Vector((0,0,-1.86))
 for n in range(3):
  ring=line('Ondas da remada',[(.27*cos(t),.154*sin(t),0) for t in np.linspace(.54+n*1.88,1.79+n*1.88,16)],.014,'#ffdfb4',None,[sin(pi*j/15)**.61 for j in range(16)])
  ring.location=(pt.x,pt.y,.064)
  for frame,sz in [(a,0),(a+5,.92),(a+13,2.025),(a+20,2.87)]:
   key(ring,'scale',frame,(sz,sz,1));key(ring.data,'bevel_depth',frame,.014*max(.002,sin(pi*(frame-a)/20)))
 for j in range(12):
  d=egg('Gotas do remo',(0,0,0),(.019,.023,.039),'#fff3d8',None)
  for t in [0,.42,1]:
   f=a+5+j%3+9*t
   key(d,'location',f,(pt.x+.22+.51*t*cos(j*2.3),pt.y+.43*t*sin(j*2.3),(.76+.068*(j%6))*t*(1-t)))
   key(d,'scale',f,(sin(pi*t),)*3)
for f in [0,331,408]:move(paddle,f,(0,0,-18))
for f in [*range(332,408,3),407,408,454,506,590,591]:
 x,y,z=boat(f);move(raft,f,(x,y,z))
 pose(M,f,'Remar',(x,y-.7,z+.22),-90,(-6+6*sin((f-332)*pi/12),0,0))
 if f<=407:
  for side in ('R','L'):
   for n,q in maos.pose(side,'pegar').items():
    pb=M.pose.bones[n];pb.rotation_quaternion=q;pb.keyframe_insert('rotation_quaternion',frame=f)
  a,rot=row(f);key(paddle,'location',f,a);key(paddle,'rotation_euler',f,rot)
for f in [408,428,454,456,475,504,539,568,591]:
 pose(V,f,'Espera' if f<420 else ('Agachar' if f>540 else 'Segurar'),(2.04,.004,.425),-84,(1+max(0,f-513)/5,0,-3))
m.group('Reboque')
import lancha
lead,_=lancha.criar(m.co)
box('Manta',(0,0,.26),(3.11,2.159,.059),'527d87/323e56',raft,.029)
box('Margem',(-25.35,-7,.035),(20,29,.36),'918574/4e565c')
box('Asfalto',(-26.87,-7,.091),(20,29,.33),'57535b')
for k in range(-19,5):
 box('Calçada',(-15.93,k,.19),(1.12,.98,.12),'ceba99/7f6c5d')
 if k%3==0:box('Linha',(-18.11,k,.27),(.16,1.48,.02),'#e4be68')
for k in range(-13,0,5):tree(-19.6,k,2.17,None)
for k in range(4):
 line('Tronco à deriva',[(k*4-12,-9.5,.018),(k*4-11.52,-9.7,.022)],.041,'795350')

for f in [0,591]:move(lead,f,(0,0,-15))
for s in [-1,1]:
 line('Cabo de reboque',[(-2.24,s*.65,.332),(-2.91,s*.25,.19),(-3.75,s*.25,.28),(-4.59,s*.57,.44)],.026,'#ffd879',raft)
 for i in range(7):
  foam=line('Espuma',[(-4.83+j*.212,s*(.845+.16*j+i*.058)+.09*sin(j*3+i),.046) for j in range(10)],.022,'#eee5ca',raft,[.06,.5,1.4,1,.84,1.2,1,.31,.52,.08])
  for f in range(592,765,4):
   key(foam,'location',f,(.116*sin(f*.376+i),.045*sin(f*.271+i),.013*sin(f*.321+i)))
for f in [*range(592,760,6),759]:
 x,y,z=boat(f)
 move(raft,f,(x,y,z));move(lead,f,(x-6.38,y,-z),z=-90)
 move(h,f,(x,y-1.06,z+.582),x=-90)
 pose(V,f,'Ajoelhar',(x+1.56,y-.42,z+.238),-65,(14+7*sin(f/18),0,6+6*cos(f/16)))
 for pb in V.pose.bones:
  if pb.name.startswith(('upper_arm','forearm','hand')):
   pb.rotation_quaternion=poses['poses']['Espera'].get(pb.name,(1,0,0,0))
   pb.keyframe_insert('rotation_quaternion',frame=f)
 pose(M,f,'Segurar',(x-6.04,y-.351,.20-z),-90,(-5,0,5*sin(f/14)))
for ob in [lead,raft,V,M]:
 for f in [760,1039]:move(ob,f,(0,0,-18))
def towshot(a,z,title,cam1,cam2,t1,t2,lens):
 start=Vector(boat(a));end=Vector(boat(z-1))
 shot(a,z,title,start+Vector(cam1),end+Vector(cam2),start+Vector(t1),end+Vector(t2),lens)
def contacts():
 def ik(rig,f,side,target,pole,orientation=None):
  # Travar o centro do punho em contato. Vetor do polo define o plano do cotovelo.
  sc.frame_set(f);b.context.view_layer.update()
  U,F,H=[rig.pose.bones[tag+'.'+side] for tag in ['upper_arm','forearm','hand']]
  org=U.head.copy();dest=rig.matrix_world.inverted()@Vector(target)
  a=U.length;ab=F.length
  d=dest-org;dist=min(d.length,a+ab-.001);d.normalize()
  n=Vector(pole);n=(n-d*n.dot(d)).normalized()
  u=(a*a-ab*ab+dist*dist)/(2*dist);joint=org+d*u+n*sqrt(max(.0,a*a-u*u))
  for el,to in [(U,joint),(F,dest)]:
   rm=(el.tail-el.head).rotation_difference(to-el.head)@el.matrix.to_quaternion()
   el.matrix=Matrix.LocRotScale(el.head,rm,Vector((1,1,1)))
   b.context.view_layer.update()
  if orientation is not None:
   handrot=rig.matrix_world.to_quaternion().inverted()@orientation
   H.matrix=Matrix.LocRotScale(H.head,handrot,Vector((1,1,1)))
   b.context.view_layer.update()
  for el in [U,F,H]:
   el.location=(0,0,0);el.scale=(1,1,1)
   el.keyframe_insert('rotation_quaternion',frame=f,group=el.name)
  print('contato',f,side,round((rig.matrix_world@H.head-Vector(target)).length*1000,1),'mm',flush=True)
 for f in [*range(332,408,3),407]:
  remo.grip(ik,M,f,boat)
 for f in [428,454,456,475,504,539,568,591]:
  sc.frame_set(f);b.context.view_layer.update()
  for side,s in [('L',-1),('R',1)]:
   y=s*(.225 if f>428 else .24)
   target=O['Cabeça'].matrix_world@Vector((.411 if f==428 else .328,y,-.264))
   ik(V,f,side,target+Vector((.093,0,-.035)),(-s,.3,-1))
contacts()
if 'meio' in sys.argv:
 import planos
 planos.montar(shot,towshot)
 save();sys.exit(0)
m.group('Hospital')
def ground(x,clr,shade):
 base=obj('Terra',None,None,(x,0,0))
 box('Piso',(0,0,-.093),(32,30,.183),clr,base)
 egg('Sombra',(0,.16,.002),(1.14,.435,.005),shade,base)
 for a in [.54,.69,-.74,-.62]:
  egg('Contato',(a,.17 if a in [.69,-.62] else -.17,.008),(.118,.09,.005),shade,base)
 return base
stall=ground(52,'deb47c','#85534a')
for k in range(122):
 a=u(-3,3);y=u(-2.62,1.92)
 line('Palha',[(a,y,.013),(a+u(-.22,.25),y+u(-.15,.15),.011)],.008,R.choice(['#ffe0a4','#bc8255','#f6ca83']),stall)
box('Parede',(0,2.14,1.55),(16,.26,5.2),'#e4e6d6',stall)
box('Azulejos',(0,1.99,.7),(16,.05,1.4),'#4b8583',stall)
for j in range(33):
 box('Junta',(j*.5-8,1.96,.69),(.009,.016,1.4),'#77a499',stall)
for j in range(4):
 box('Junta',(0,1.94,.37*j),(16,.02,.013),'#78a79f',stall)
for k in range(-4,4):
 a=k*3.12
 box('Pilar',(a-1.56,1.87,1.85),(.13,.2,3.74),'9a684a',stall)
 box('Esquadria',(a,1.89,2.39),(2.66,.17,1.381),'#574144',stall)
 for j in range(4):
  box('Vidro',(a+(j-1.5)*.64,1.79,2.39),(.59,.043,1.22),'#fff2c4',stall)
 box('Travessa',(a,1.76,2.68),(2.66,.067,.043),'#73514b',stall)
 box('Peitoril',(a,1.73,1.687),(2.81,.31,.092),'b9845f',stall)
 box('Sinalização',(a,1.91,1.15),(.57,.072,.57),'fffae5',stall,.045)
 for w,z in [(.375,.118),(.118,.375)]:box('Cruz verde',(a,1.861,1.15),(w,.023,z),'#126f64',stall)
arte.verticais(stall)
for f in (760,911):move(h,f,(52,0,.012))
for leg in O:
 if leg.name.startswith('Perna dianteira') and leg.location.y<0:
  leg.location.x=.484
  for f,x,z in [(759,.484,0),(760,.394,.042),(764,.441,.059),(770,.51,.001),(778,.51,0),(911,.51,0),(912,.484,0)]:
   key(leg,'location',f,(x,-.17,z))
m.group('Campo')
field=ground(102,'91cc43','#667746')
for j in range(-5,6):
 tree(j*2.88,u(5.44,8),u(1.12,2.92),field)
 box('Mourão',(2*j,2.4,.665),(.164,.166,1.327),'9b6750/654044',field,.021)
 for a in [.55,1.025]:box('Cerca',(2*j+1,2.29,a),(2.002,.072,.147),'d69661/8b5942',field,.01)
for i in range(310):
 x,y=u(-4.8,5),u(-2.5,4.2)
 if abs(x)<1 and abs(y)<.28:continue
 for s in [-1,0,1]:
  line('Capim',[(x,y,0),(x+.064*s,y+.02,u(.071,.178))],.016,R.choice(['#768c47','#f2d363','#95a23e']),field,[1,.04])
 if i%6==0:egg('Flor',(x,y,.125),(.045,.037,.042),'#ffe8a7' if i%12 else '#fa9161',field)
for f in [912,1039]:move(h,f,(102,0,.012))
for f,a in [(912,0),(941,-.15),(976,-.18),(1004,-.35),(1039,-.317)]:
 neck=O['Pescoço'];sc.frame_set(f);key(neck,'rotation_euler',f,(0,neck.rotation_euler.y,a))
m.group('Relógio')
watch=obj('Noventa minutos',None,None,(50.18,1.461,1.849))
for r,y,col in [(.503,0,'#233846'),(.452,-.024,'#fff6d4')]:
 egg('Mostrador',(0,y,0),(r,.036,r),col,watch)
for j in range(60):
 ang=j*pi/30;d=.333 if j%5==0 else .393
 line('Minutos',[(t*sin(ang),-.064,t*cos(ang)) for t in (d,.427)],.015 if j%5==0 else .005,'#283442',watch)
for length,speed,color in [(.248,.75,'#1c3542'),(.362,9,'#cb3928')]:
 arm=line('Ponteiro',[(0,-.077,-.055),(0,-.077,length)],.018,color,watch)
 for f in (788,815):key(arm,'rotation_euler',f,(0,(0 if length>.3 else -pi/2)+(f-788)/27*speed*pi/3,0))
egg('Centro',(0,-.101,0),(.031,.012,.031),'#19283d',watch)
import planos
planos.montar(shot,towshot)
if 'previa' not in sys.argv:
 import dique
 dique.montar()
 arte.margem()
 arte.recuar()
 arte.limpar_fundo()
markers=sorted(sc.timeline_markers,key=lambda k:k.frame)
(D/'cenas'/'cortes.json').write_text(json.dumps([dict(inicio=o.frame,plano=o.name) for o in markers],ensure_ascii=False,indent=1))
save()
