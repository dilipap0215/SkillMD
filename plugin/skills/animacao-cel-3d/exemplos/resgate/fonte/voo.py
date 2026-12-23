from estudio import *
import mundo as m
from mundo import box,line,obj,key
from cavalo import egg
def bairro(tree):
 m.group('Entorno')
 root=obj('Casas da rua alagada')
 for f,s in [(0,1),(87,1),(88,0)]:key(root,'scale',f,(s,)*3)
 for x,y,z,w,c in [(-7,.13,1.03,5.34,'d87746/853839'),(6.8,.18,.45,5.41,'ac4c3f/6c3640'),(-4.34,-7.5,.73,5.49,'c96240/8c3131'),(5.25,-7.82,.87,4.96,'e1944f/9e4936'),(-3.7,-15,.35,5.1,'bd5140/774239'),(4,-14.8,.56,5.86,'4c7682/354859')]:
  box('Casa',(x,y,z-1),(w,3.98,2.01),'e0b989/ae675a',root)
  for sign in [-1,1]:
   box('Janela',(x+sign*w*.21,y+2.01,z-.81),(1.19,.062,1.07),'#2c4354',root)
   box('Telhado',(x,y+sign*1.1,z+.4),(w+.39,2.316,.148),c,root).rotation_euler.x=-sign*.334
   for j in range(28):
    a=x+(j/27-.5)*(w+.34)
    line('Telha',[(a,y,z+.863),(a,y+sign*2.21,z+.095)],.037,c,root)
  line('Topo',[(x-w*.5-.224,y,z+.832),(x+w*.5+.226,y,z+.832)],.099,c,root)
  box('Chaminé',(x+.83,y+.61,z+.919),(.48,.48,1.08),'bd8463/834943',root)
  box('Chapéu',(x+.83,y+.61,z+1.45),(.59,.59,.151),'63444a',root)
 for x,y,z in [(-4.95,-2.91,1.65),(7.1,-3.31,1.86),(-3.6,-9.92,2.11),(-7.62,-5,1.48),(2.26,-9.7,1.43)]:tree(x,y,z,root)
 for j in range(28):
  x=sin(28.44*j)*5;y=-3.14-.071*j
  drift=line('Reflexo',[(x,y,.04),(x+.124,y+.013,.046),(x+.439,y+.033,.051)],.015,'#e9dabc',root,[.03,1,.08])
  for f in (0,87):key(drift,'location',f,(-f*.016,0,.021*sin(.19*f+j)))
def shot(a,z,name,p,q,t,v,lens=42):
 sc=b.context.scene;cam=sc.camera;cd=cam.data
 sc.timeline_markers.new(name,frame=a)
 for f in range(a,z):
  x=(f-a)/(z-1-a)
  e=x*x*(3-2*x)
  if a==0:
   u=x*.1+e*.9
   ang=radians(-9+43*u);pitch=radians(50-40*u)
   d=28.65*(5.07/28.65)**u
   target=Vector((.079+.269*u,.135*(1-u),1.051+.499*u))
   pt=target+Vector((d*sin(ang)*cos(pitch),-d*cos(ang)*cos(pitch),d*sin(pitch)))
   look=target-pt
  else:
   u=.55*x+.45*e
   pt=Vector(p).lerp(Vector(q),u);target=Vector(t).lerp(Vector(v),u)
   diff=Vector(q)-Vector(p)
   pt+=Vector((-diff.y,diff.x,0))*(sin(pi*x)*.059)
   look=target-pt
  rot=look.to_track_quat('-Z','Y')
  if rot.dot(cam.rotation_quaternion)<0:rot.negate()
  key(cam,'location',f,pt);key(cam,'rotation_quaternion',f,rot);key(cd,'lens',f,lens);key(cd.dof,'focus_distance',f,look.length)
