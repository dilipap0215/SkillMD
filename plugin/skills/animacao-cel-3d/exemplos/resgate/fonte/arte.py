from estudio import *
import mundo as m
from mundo import key,obj,line,box,mesh
from cavalo import egg
def volume():
 for mat in list(b.data.materials):
  if not mat.use_nodes or mat.name.startswith(('Rio •','Torrente','Lancha')):continue
  if mat.name.startswith('ba6235'):
   sh=next((n for n in mat.node_tree.nodes if n.type=='MIX_RGB'),None)
   if sh:sh.inputs[2].default_value=rgb('d56b2b');sh.inputs[1].default_value=rgb('8b3027')
  nt=mat.node_tree;N=nt.nodes.new;lk=nt.links.new
  geom=next((n for n in nt.nodes if n.type=='NEW_GEOMETRY'),None)
  first=next((n for n in nt.nodes if n.type=='MATH' and n.operation=='GREATER_THAN' and abs(n.inputs[1].default_value-.01)<.001),None)
  if geom is None or first is None or not first.inputs[0].is_linked:continue
  original=first.inputs[0].links[0].from_socket
  first.operation='MULTIPLY_ADD';first.inputs[1].default_value=1.21;first.inputs[2].default_value=.42;first.use_clamp=True
  output=next((n for n in nt.nodes if n.type=='EMISSION'),None)
  if output is None or not output.inputs[0].is_linked:continue
  source=output.inputs[0].links[0].from_socket
  light=N('ShaderNodeMath');light.operation='MULTIPLY_ADD';light.inputs[1].default_value=.394;light.inputs[2].default_value=.87;lk(original,light.inputs[0])
  ct=N('ShaderNodeVectorMath');ct.operation='SCALE'
  lk(source,ct.inputs[0]);lk(light.outputs[0],ct.inputs['Scale']);lk(ct.outputs[0],output.inputs[0])
def bairro(x,y,z,w,pa,col):
 for j in [-1,1]:
  a=x+1.2*j
  box('Moldura',(a,y-2.061,z-.874),(1.276,.041,1.276),'#fff0c7',pa)
  box('Vidro',(a,y-2.091,z-.73),(1.089,.015,.564),'#417487',pa)
  box('Travessa',(a,y-2.113,z-.725),(1.14,.037,.038),'#f8ddba',pa)
  box('Peitoril',(a,y-2.13,z-1.41),(1.31,.19,.097),'c89468',pa)
  box('Sombra do beiral',(x,y+j*2.06,z-.07),(w,.06,.132),'#663939',pa)
  box('Calha',(x,y+j*2.256,z+.039),(w+.51,.145,.159),'77454a/482a32',pa,.03)
  line('Descida',[(x+j*(w*.5-.19),y-2.245,z+.021),(x+j*(w*.5-.19),y-2.167,z-.19),(x+j*(w*.5-.19),y-2.167,-.15)],.057,'d9bf94/814d44',pa)
  xx=x+j*(w*.5-.01)
  mesh('Empena',[(xx,y-2.11,z-.06),(xx,y,z+.762),(xx,y+2.11,z-.06)],[(0,1,2)],'#d9aa73',pa)
  for t in [.27,.55,.81]:
   box('Fiada',(x,y+j*2.21*t,z+.856-.758*t),(w+.428,.031,.025),'#873f35' if not col.startswith('60') else '#415571',pa)
def skyline(x,y,w,h,pa,shade):
 box('Edifício',(x,y,0),(w,2.,2*h),shade,pa)
 box('Ático',(x,y,h+.19),(.63*w,1.166,.393),'#90adaf',pa)
 box('Platibanda',(x,y,h-.026),(w+.121,2.14,.104),'#d7e4d5',pa)
 for i in range(int(h/.71)):
  z=h-.41-.716*i
  if z<1:break
  box('Faixa de janelas',(x,y-1.012,z),(w*.773,.029,.277),'#7398a7' if i%4 else '#c1e5e1',pa)
 for dx in [-.21,.19]:
  box('Coluna',(x+w*dx,y-1.045,h/2.),(w*.066,.03,h),shade,pa)
def folhagem(x,y,z,pa):
 R=random.Random(int((x+y)*48));u=R.uniform
 for i in range(12):
  a=2.4*i;px=x+1.13*cos(a);py=y+.954*sin(a);pz=z+u(-.58,1.043)
  line('Galho',[(x,y,z*.47),(px,py,pz)],.068,'75503c/442b35',pa,[1,.6])
  c=R.choice(['52a65b/126052','94c64f/228153','43ae76/126352','79b74b/1d6850'])
  sc=u(.62,.916)
  o=egg('Ramo',(px,py,pz),(sc,.82*sc,.81*sc),c,pa)
  for v in o.data.vertices:
   f=v.co;f*=1+.061*sin(f.x*11+f.y*4+i)*cos(f.z*9)+.033*sin(16*f.y+i)
  for k in range(3):
   ang=k*2.09+i
   egg('Folhas',(px+.668*sc*cos(ang),py+.65*sc*sin(ang),pz+.39*sc),(.44*sc,.41*sc,.395*sc),c,pa)
def casco(raft):
 for s in [-1,1]:
  for j in range(-2,2):
   line('Cabo de segurança',[(j*.854+.854*t,s*(1.452+.019*sin(pi*t)),.402-.078*sin(pi*t)) for t in np.linspace(0,1,13)],.012,'f8e7b3/876e58',raft)
   for x in (j*.854,(j+1)*.854):
    egg('Ilhós',(x,s*1.439,.401),(.068,.043,.053),'293751',raft)
  for x in [-1.39,-.65,.57,1.41]:
   line('Emenda',[(x,s*(1.29+.241*cos(a)),.231+.241*sin(a)) for a in np.linspace(0,pi,21)],.0055,'a52c1b',raft)
  box('Fita reforçada',(.077,1.534*s,.241),(1.902,.028,.114),'122c46',raft,.014)
  for i in range(3):
   box('Marca',(-.19+i*.086,1.552*s,.241),(.044,.014,.087),'#ffdf6b',raft).rotation_euler.y=.26
  for k in range(3):
   egg('Remendo',(1.897*s,(-.53+.55*k),.29),(.087,.087,.066),'29344a',raft)
def telhado(pa):
 for s in [-1,1]:
  for j in [-1,1]:
   x=j*2.721
   box('Arremate',(x,s*1.228,.172),(.067,2.134,.111),'225677/153449',pa,.012).rotation_euler.x=-s*.218
  line('Dobra da cumeeira',[(-2.718,s*.257,.418),(2.716,s*.257,.418)],.006,'#f8dfae',pa)
  for i in range(-21,22,5):
   for d in [.43,1.536]:
    x=i*.121
    egg('Arruela',(x,s*d,.445-.218*(d-.261)),(.028,.03,.014),'#25475a',pa)
    egg('Cabeça de parafuso',(x,s*d,.456-.218*(d-.261)),(.018,.016,.011),'#a0bcc8',pa)
  for j in range(17):
   x=(j-8)*.306
   a=1.911+.097*sin(j*21+s)
   line('Espuma na borda',[(x+.021*k,s*(a+.053*cos(.94*k+j)),.044) for k in range(11)],.012,'#bbe9dd',pa,[.05,.4,.7,1,1,.7,1,.8,.4,.2,.03])
def acabamento_cavalo(h):
 O=b.data.collections['Elenco • Caramelo'].objects
 for ob in O:
  if ob.name.startswith('Pupila'):ob.scale*=1.04
  if ob.name.startswith('Narina'):ob.scale*=1.046
  if ob.name.startswith('Luz'):ob.scale*=1.18
  if ob.name.startswith('Perna '):
   x=.025 if 'dianteira' in ob.name else -.043
   line('Apoio do casco',[(x-.04,-.055,.012),(x+.023,-.073,.013),(x+.071,-.065,.011),(x+.108,-.008,.01),(x+.073,.058,.011)],.006,'#241c31',ob,[.17,1,1,1,.17])
 neck=O['Pescoço']
 for j in range(13):
  t=(j*2+.625)/26;x=-.124+.626*t;z=.132+.562*(1-(1-t)**2.12)
  line('Fios',[(x-.089,-.102,z+.023),(x-.113,-.157,z-.025),(x-.153,-.171,z-.126)],.0036,'#672f25',neck,[.01,1,.04])
def verticais(base):
 for j in range(-4,4):
  x=j*3.12
  box('Viga',(x,1.59,3.172),(3.15,.313,.196),'9b5936/513042',base,.02)
  for side in [-1,1]:
   box('Mão francesa',(x+side*1.22,1.664,2.879),(.108,.144,.883),'ac6540/693040',base,.009).rotation_euler.y=-side*.86
   for k in range(4):
    box('Ladrilho',(x+side*(.45+.244*k),1.906,1.33),(.191,.027,.069),'#94dbc2',base)

def margem():
 m.co=b.data.collections['Dique']
 pa=next(o for o in m.co.objects if o.name.startswith('Canoas • rua'))
 for k in list(m.co.objects):
  if k.name.startswith('Prédios'):
   x,y,z=k.location
   w,_,h=k.dimensions
   skyline(x,y-.41,w,h*.5+z+.04,pa,'#99bbc9')
  if k.name.startswith('Mata ciliar'):
   x,y,z=k.location
   k.scale=(.95,.9,.85)
   for i in range(5):
    c=['499357/287252','8dbb4d/39764b','398958/204850'][i%3]
    egg('Arvoredo',(x+.54*sin(i*4),y-.77,z+.29+(i%3)*.54+.18*cos(x*2)),(.64+.081*i,.77,.96),c,pa)
 for k in list(m.co.objects):
  if k.name.startswith('Respingos'):
   for p in k.data.vertices:p.co*=.64
  if k.name.startswith('Pedra') or k.name.startswith('Torrão'):
   for v in k.data.vertices:
    c=v.co;c*=(1+.125*sin(35*c.x+4*k.location.y)*cos(c.z*24))

def recuar():
 import bpy as b
 for o in b.data.collections['Enchente'].objects:
  if o.name.startswith(('Poste','Fio','Isolador','Travessa')):
   o.location.x+=2.59
  if o.name.startswith('Fiada') and o.data.materials[0].name.startswith('#873f35'):
   o.data.materials[0].diffuse_color=(.32,.08,.04,1)
 for o in b.data.collections['Hospital'].objects:
  if o.name.startswith('Parede'):
   o.scale.z=2.7
def limpar_fundo():
 # Retirar a rede elétrica do campo do retrato e do plano baixo da pá.
 for o in b.data.collections['Enchente'].objects:
  if o.name.startswith(('Poste','Fio','Isolador','Travessa')):
   for f,hidden in [(357,False),(358,True),(407,True),(408,False)]:
    key(o,'hide_render',f,hidden)
    key(o,'hide_viewport',f,hidden)
