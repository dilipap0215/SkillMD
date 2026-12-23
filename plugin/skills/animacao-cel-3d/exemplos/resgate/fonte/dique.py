from estudio import *
import mundo as m
from mundo import obj,key,line,box,mesh
from cavalo import egg
def montar():
 rng=random.Random(428);u=rng.uniform
 m.group('Dique')
 pa=obj('Canoas • rua junto ao dique',None,None,(200,0,0))
 river=obj('Rio',None,pa,(0,21.91,2.39))
 surf=m.water(river,22)
 for f,h in [(88,2.322),(98,2.58),(109,2.705),(128,2.823),(204,2.94)]:key(river,'location',f,(0,21.91,h))
 box('Pavimento',(0,-12,-.151),(50,31,.25),'#56556a',pa)
 for k in range(12):
  box('Centro da via',(0,-2.2-2*k,.011),(.131,1,.013),'#f7ce74',pa)
 for side in [-1,1]:
  box('Calçada',(side*10,-13,.027),(14.23,23,.265),'b3a799/847577',pa)
  for j in range(18):
   box('Meio-fio',(side*2.842,-3-j*1.22,.085),(.215,1.208,.182),'e6d4b3/8f8180',pa)
  for j in range(4):
   a=side*6.71;y=-6-j*5.3;w=4.88;z=u(2.7,3.17)
   box('Sobrado',(a,y,z/2),(5.24,w,z),rng.choice(['d1b580','f5d396','a5bfaa','c09980','d67250']),pa)
   for s in [-1,1]:
    x=a-side*2.65
    box('Batente',(x,y+s*1.07,1.35),(.08,1.39,2.276),'#fae8bd',pa)
    box('Porta' if s>0 else 'Janela',(x-side*.05,y+s*1.07,1.335),(.06,1.23,2.14 if s>0 else 1.33),'#263a4b',pa)
    box('Divisória',(x-side*.095,y+s*1.07,1.335),(.01,.064,2.14 if s>0 else 1.33),'#aab6ad',pa)
    box('Persiana',(a+s*1.21,y-w/2-.042,1.57),(1.106,.06,1.218),'#43394b',pa)
    col=['a74939/703136','d87246/883a30','566376/3e4051','b04e3b/813c36'][(j+side)%4]
    box('Telhado',(a+s*1.439,y,z+.54),(3.09,5.268,.113),col,pa).rotation_euler.y=s*.322
    for i in range(23):
     yy=y-2.558+i*.231
     line('Cerâmica',[(a,yy,z+1.093),(a+s*2.9,yy,z+.115)],.062,col,pa)
   line('Cumeeira',[(a,y-2.61,z+1.093),(a,y+2.61,z+1.093)],.096,col,pa)
  for k in range(3):
   x=side*3.29;y=-6.51-6.82*k
   line('Poste',[(x,y,0),(x,y,4.58)],.091,'685c58',pa)
   line('Iluminação',[(x,y,3.69),(x-side*.21,y,4.01),(x-side*.78,y,4.135)],.037,'494a5b',pa)
   egg('Luminária',(x-side*.852,y,4.101),(.236,.114,.099),'e8d79d/64545a',pa)
   for off in [0,.24]:
    line('Rede',[(x,y-6.82*t,4.5-off-1.287*t*(1-t)) for t in np.linspace(0,1,17)],.014,'#232739',pa)
 for i in range(6):
  for sign in [-1,1]:
   xc=sign*11.72;yc=-4.94-3.87*i
   box('Segunda quadra',(xc,yc,1.75),(4.42,3.72,3.61),'ce955c',pa)
   for k in [-1,1]:
    box('Telhado vizinho',(xc+k*1.15,yc,3.79),(2.45,3.89,.14),'965440/693532',pa).rotation_euler.y=k*.31
 for j in range(-14,15):
  box('Prédios',(j*1.61,16,1.8),(u(1.38,2),2.8,u(5.41,13.5)),rng.choice(['#9aabab','#a5b1b0','#798f94']),pa)
  egg('Mata ciliar',(j*1.51,11.7,2.77),(u(.8,1.6),1.3,u(1.02,2.01)),'637c63/475c53',pa)
 # Perfil de aterro com capa vegetal e erosão progressiva no centro
 def bloco(left,right,fall):
  x=(left+right)/2;w=right-left
  root=obj('Talude',None,pa,(x,0,0))
  cross=[(-2.41,-.236),(-1.22,1.62),(-.59,2.51),(.66,2.51),(2.53,-.21)]
  v=[(i*w/2,y,z) for i in (-1,1) for y,z in cross]
  mesh('Terra',v,[(k,5+k,5+(k+1)%5,(k+1)%5) for k in range(5)]+[(0,1,2,3,4),(9,8,7,6,5)],'a06543/6d4039',root)
  box('Coroa gramada',(0,0,2.521),(w,1.31,.108),'90a34f/4c6d53',root)
  for off in [0,.5,.94]:
   box('Grama',(0,-.638-off*.57,2.465-off*.81),(w,.082,.506),'768c41/506639',root).rotation_euler.x=-.602
  for k in range(int(w*13)):
   dx=u(-.47,.47)*w;z=u(1.29,2.52);dy=-.618+(z-2.51)*.678
   line('Vegetação',[(dx,dy-.094,z),(dx+u(-.113,.113),dy-.139,z+u(.04,.18))],.037,rng.choice(['#719345','#a7ab59','#617842']),root,[1,.05])
  for k in range(max(3,int(w*7))):
   a=u(-w/2,w/2);z=u(.05,1.26)
   egg('Pedra',(a,-2.24+z*.66,z),(u(.13,.42),.21,u(.081,.306)),rng.choice(['674740/442d35','856047/533736','895440/644038']),root)
  if fall:
   f=108+abs(x)*4.7+1.22*sin(x*5)
   for t,h,dy,r in [(f,0,0,0),(f+4,-.24,-.43,.24),(f+11,-1.89,-2.21,.71),(f+18,-4,-3.23,.99)]:
    key(root,'location',t,(x,dy,h));key(root,'rotation_euler',t,(r*(.87+.22*sin(9*x)),.37*sin(5*x)*r,.29*x*r))
 for side in [-1,1]:
  a,b1=sorted((2.22*side,19*side));bloco(a,b1,False)
 cuts=[-2.22,-1.84,-1.17,-.61,-.23,.376,.789,1.297,1.678,2.22]
 for a,b in zip(cuts,cuts[1:]):bloco(a,b,True)

 # Malha com frente móvel e chaves de forma para o avanço da água
 clip=lambda x:max(0,min(1,x))
 def level(f):return float(np.interp(f,[94,106,115,128,140,161,180,209],[0,.04,.08,.39,.651,1.145,1.631,2.8]))
 def reach(f):return float(np.interp(f,[93,100,108,115,123,139,158,175,210],[.03,.3,1.85,2.9,4.57,9.78,16.45,24,30]))
 def breadth(f,d):
  return min(18,.084+.38*clip((f-94)/20)+1.87*clip((f-115)/17)+d*(.049+.244*clip((f-115)/18))+max(0,f-162)*.36)
 def height(f,x,d):
  a=clip((f-108)/21)
  h=level(f);start=2.63+.158*clip((f-99)/11)
  slope=(start-h)*np.exp(-np.maximum(0,d-.43)**1.76/(2.18+a*1.15))
  edge=np.exp(-((d-reach(f)+.28)/.49)**2)
  return h+slope-.66*a*np.exp(-((d-1.04)/1.061)**2)+(.038+.049*a)*np.sin(4*x+1.61*d-f*.6)*np.sin(2.2*d-f*.7)+.059*np.sin(2.11*x+f*.37+.6*d)+(.045+.17*a)*edge
 cols=81;rows=123
 xx,yy=np.meshgrid(np.linspace(-1,1,cols),np.linspace(0,1,rows))
 def shape(f):
  d=yy*reach(f)-.54*(1-yy)
  d+=yy**7*(.19*np.sin(15*xx+f*.18)+.18*np.cos(6*xx))
  x=xx*np.minimum(18,.084+.38*clip((f-94)/20)+1.87*clip((f-115)/17)+np.maximum(0,d)*(.049+.244*clip((f-115)/18))+max(0,f-162)*.36)
  x+=.063*np.sin(d*5.6+f*.3)*np.abs(xx)**5
  z=height(f,x,d)
  z-=np.maximum(0,np.abs(xx)-.893)**2*230
  z[-1,:]=-.19
  return np.stack([x,-d,z],-1).reshape(-1,3).astype('f')
 faces=[(i,i+cols,i+cols+1,i+1) for i in range(cols*(rows-1)) if i%cols!=cols-1]
 import rio
 mat=rio.material(True)
 fo=mesh('Enxurrada',shape(94),faces,mat,pa)
 for f,s in [(93,0),(94,1)]:key(fo,'scale',f,(s,)*3)
 fo.data.polygons.foreach_set('use_smooth',np.ones(len(faces),bool));fo.shape_key_add(name='Base')
 for f in range(94,213,2):
  k=fo.shape_key_add(name='Fluxo '+str(f));k.data.foreach_set('co',shape(f).ravel())
  for j,v in [(f-2,0),(f,1),(f+2,0)]:key(k,'value',j,v)
 for j in range(128):
  q=u(-.93,.93);w=u(.043,.181)
  crest=egg('Espuma', (0,0,0),(w,.115,.043),rng.choice(['#e6d9bd','#fff4ce','#bda488']),pa)
  for f in range(96,183,4):
   d=reach(f)-.28+.16*sin(q*15+f*.18)+.15*cos(q*6)-.42*(j%6)/6
   x=q*breadth(f,d)
   key(crest,'location',f,(x,-d,height(f,x,d)+.021*sin(f+j)))
  for f,s in [(95,0),(106,.53),(124,1),(174,1),(178,0)]:key(crest,'scale',f,(s,)*3)
 for j in range(180):
  f=rng.randint(105,169);q=u(-.88,.88);speed=u(.14,.32)
  d=(u(.44,2.24) if j%2 and f<139 else reach(f)-u(.03,.57));x=q*breadth(f,d)
  f0=height(f,x,d)
  r=u(.017,.093);dur=rng.randint(9,18);high=u(.24,1.41)
  part=egg('Respingos',(0,0,0),(r,.88*r,r*1.22),rng.choice(['#fff5d5','#eed7b2','#e2bf94','#ba956b']),pa)
  for t in [0,.24,.49,.75,1]:
   a=f+dur*t
   key(part,'location',a,(x+q*t*.86,-d-speed*t*dur,f0+4*high*t*(1-t)-t**2*.95))
   key(part,'scale',a,(sin(t*pi),)*3)
 for i in range(35):
  f=rng.randint(112,123);x=u(-1.86,1.86)
  w=u(.072,.244);rock=egg('Torrão',(0,0,0),(w,w*.55,w*.727),rng.choice(['875343/50343a','623c38/3c2d36','937852/463b2a']),pa)
  for t in [0,.27,.56,.83,1]:
   key(rock,'location',f+t*19,(x+t*.3,-1.06-4.33*t,1.916+3*t-5.67*t*t))
   key(rock,'rotation_euler',f+t*19,(3*t,i+5*t,t*2))
   key(rock,'scale',f+t*19,(min(1,sin(t*pi)*2),)*3)
