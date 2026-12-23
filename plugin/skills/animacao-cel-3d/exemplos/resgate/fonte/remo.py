from estudio import *
from mathutils import Matrix
from mundo import line,box,key,obj
from cavalo import egg,skin
def modelar(p):
 line('Haste',[(0,0,-1.58),(0,0,0)],.021,'7d4325/39253a',p)
 line('Verniz',[(.008,-.019,-1.478),(.008,-.019,-.025)],.004,'#f7be6b',p)
 for z in [-.047,-.549,-1.164,-1.23,-1.416]:
  line('Anel de união',[(0,0,z-.022),(0,0,z+.022)],.025,'183b4d/111933',p)
 line('Empunhadura',[(-.081,0,0),(.081,0,0)],.023,'172837/101728',p)
 for s in [-1,1]:
  egg('Ponteira',(.081*s,0,0),(.023,.025,.025),'#243842',p)
 skin('Pá',[(-1.936,0,0,.006,.051),(-1.917,0,0,.018,.099),(-1.89,0,0,.019,.112),(-1.67,0,0,.021,.105),(-1.53,0,0,.027,.076),(-1.466,0,0,.027,.025),(-1.409,0,0,.024,.024)],'ffb414/e8781a',p)
 line('Nervura',[(0,0,-1.416),(.026,0,-1.601),(.02,0,-1.84)],.013,'#f57b14',p,[1,1,.03])
def remar(f,boat):
 x,y,z=boat(f);t=(f-332)*2*pi/24
 hand=Vector((x-.652-.034*cos(t),y-.828-.014*sin(t),z+1.076+.077*sin(t)))
 return hand,Euler((-.877-.077*sin(t),-.295*cos(t),0))
def grip(ik,r,f,boat):
 start,angles=remar(f,boat);rot=angles.to_matrix()
 def align(y,z):
  y=Vector(y).normalized();x=y.cross(Vector(z)).normalized()
  return Matrix((x,y,x.cross(y))).transposed().to_quaternion()
 ik(r,f,'R',start+Vector((.013,.083,.031)),(-1,.28,-1),align((0,-1,-.02),(0,0,-1)))
 axis=rot@Vector((0,0,1))
 y=Vector((-1,0,0));y=(y-y.dot(axis)*axis).normalized()
 dorsal=axis.cross(y).normalized()
 pos=start-.363*axis-.079*y+.026*dorsal
 ik(r,f,'L',pos,(1,.29,-1),align(y,dorsal))
