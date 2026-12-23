from math import *
import bpy as b,numpy as np
from mathutils import Vector,Quaternion
import json,random
from pathlib import Path
P=Path(__file__).resolve().parent
ELENCO=json.loads((P/'elenco.json').read_text())
def rgb(h):
 c=np.array(list(bytes.fromhex(h)),float)/255
 return tuple(np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4))+(1.,)
def interp(t,a,b):
 u=max(0,min(1,(t-a)/(b-a)));return u*u*(3-2*u)
def cadeia(z,points):
 if z<=points[0][0]:return {points[0][1]:1}
 for (a,n),(v,h) in zip(points,points[1:]):
  if z<=v:
   t=interp(z,a,v)
   return {n:1-t,h:t} if n!=h else {h:1}
 return {points[-1][1]:1}
class Modelo:
 def __init__(self,actor,col,m):
  self.d=actor;self.n=n=actor["id"];self.c=col;self.m=m
  self.h=H=actor['altura'];self.s=s=H/1.8;self.w=w=actor['largura']*{'NINA':.927,'BENTO':1.025,'CAIO':.966,'MARA':.911}[n]
  self.youth=n in ('NINA','CAIO')
  self.hs=hs={'CAIO':.75,'BENTO':1.085,'MARA':.94,'NINA':.865}[n]
  self.eye=E=H-actor['cranio'];self.chin=E-actor['queixo']
  self.S=S=self.chin-(.107 if n!='CAIO' else .125)*s;self.hip=H*(.499 if self.youth else .504);self.k=H*(.275 if self.youth else .28);self.a=H*.052
  self.arx=(.188 if n in ['BENTO','NINA'] else .18)*w
  self.el=S-H*(.17 if self.youth else .174)
  self.wr=self.el-H*(.149 if n!='CAIO' else .138)
  self.legx=.094*w;self.chest=S-.111*s
  self.r=random.Random(293);self.mats={}
  self.skin=actor['pele']+'/'+actor['sombra'];self.dark='#251728';self.light='#fff3cd'
  ar=b.data.armatures.new(n+' • esqueleto')
  self.rig=o=b.data.objects.new(n+' • corpo',ar);col.objects.link(o)
  o['farol_id']=n;o['farol_versao']='1.2';o['altura']=H
  o.show_in_front=False;ar.display_type='STICK'
  b.context.view_layer.objects.active=o;o.select_set(True)
  b.ops.object.mode_set(mode='EDIT')
  bones=ar.edit_bones
  def bone(n,a,c,par=None,connected=False):
   q=bones.new(n);q.head=a;q.tail=c
   if par:q.parent=bones[par];q.use_connect=connected
   q.align_roll(Vector((0,-1 if c[2]>=a[2] else 1,0)))
   return q
  hip=self.hip
  bone('root',(0,0,0),(0,0,.12*s)).use_deform=False
  bone('hips',(0,0,hip),(0,0,hip+.078*s),'root')
  spine=S-.172*s
  bone('spine',(0,0,hip+.078*s),(0,0,spine),'hips',True)
  bone('chest',(0,0,spine),(0,0,S+.017*s),'spine',True)
  bone('neck',(0,0,S+.017*s),(0,0,E-.068*s),'chest',True)
  bone('head',(0,0,E-.068*s),(0,0,E+.104*s),'neck',True)
  for sg,L in [(1,'L'),(-1,'R')]:
   p=lambda z:self.armpos(z,sg)
   bone('clavicle.'+L,(sg*.023*w,0,S+.012*s),p(S),'chest')
   bone('upper_arm.'+L,p(S),p(self.el),'clavicle.'+L,True)
   bone('forearm.'+L,p(self.el),p(self.wr),'upper_arm.'+L,True)
   if m:m.ossos(o,L,Vector(p(self.wr)),hs)
   else:bone('hand.'+L,p(self.wr),Vector(p(self.wr))+Vector((0,0,-hs*.17)),'forearm.'+L,True)
   l=lambda z:self.legpos(z,sg)
   bone('thigh.'+L,l(hip),l(self.k),'hips')
   bone('shin.'+L,l(self.k),l(self.a),'thigh.'+L,True)
   pt=(l(self.a)[0]+sg*.015*s,-.141*s,.033*s)
   foot=bone('foot.'+L,l(self.a),pt,'shin.'+L,True);foot.align_roll(Vector((0,0,1)))
   bone('toe.'+L,pt,(pt[0]+sg*.005*s,-.188*s,.032*s),'foot.'+L,True).align_roll(Vector((0,0,1)))
  b.ops.object.mode_set(mode='OBJECT')
  for po in o.pose.bones:po.rotation_mode='QUATERNION'
  for ix,n in enumerate(["Tronco e cabeça","Braços e pernas","Mãos"]):
   bc=ar.collections.new(n)
   for bone0 in ar.bones:
    name=bone0.name.split('.')[0]
    i=0 if name in ['root','hips','spine','chest','neck','head'] else 1 if name in ['clavicle','upper_arm','forearm','thigh','shin','foot','toe'] else 2
    if ix==i:bc.assign(bone0)
 def armpos(self,z,sg):
  f=(self.S-z)/(self.S-self.wr)
  return (sg*(self.arx+.071*self.s*f),self.s*(.014*sin(pi*f)-.038*f),z)
 def legpos(self,z,sg):
  u=(self.hip-z)/(self.hip-self.a)
  return (sg*(self.legx+.043*self.s*u),-.022*self.s*sin(pi*u),z)
 def mat(self,h):
  if h in self.mats:return self.mats[h]
  mat=b.data.materials.new(self.n+' • '+h);self.mats[h]=mat;mat.use_nodes=True
  T=mat.node_tree;T.nodes.clear()
  def nn(tag,*inp):
   o=T.nodes.new('ShaderNode'+tag);o.location=(200*(len(T.nodes)%6),-240*(len(T.nodes)//6))
   for i,v in enumerate(inp):
    if isinstance(v,b.types.NodeSocket):T.links.new(v,o.inputs[i])
    else:o.inputs[i].default_value=v
   return o
  def op(k,*args):
   u=nn('Math',*args);u.operation=k;return u.outputs[0]
  def mix(a,y,z):return nn('MixRGB',a,y,z).outputs[0]
  base=h.strip('#').split('/');c=rgb(base[0]);mat.diffuse_color=c
  if h[0]!='#':
   shadow=rgb(base[1]) if len(base)>1 else tuple((np.array(c[:3])*[.47,.49,.62]+[.008,.002,.014]).clip(0,1))+(1,)
   nnrm=nn('NewGeometry')
   dot=nn('VectorMath',nnrm.outputs['Normal'],(-.661,-.39,.64));dot.operation='DOT_PRODUCT'
   v=dot.outputs[1]
   lead=op('MULTIPLY',op('ADD',v,.17),8.5);lead.node.use_clamp=True
   tint=mix(lead,shadow,c)
   br=tuple((np.array(c[:3])*[1.18,1.1,.97]+[.064,.029,.012]).clip(0,1))+(1,)
   tint=mix(op('MULTIPLY',op('GREATER_THAN',v,.772),.62),tint,br)
   grain=nn('TexNoise',nn('TexCoord').outputs['Generated']);grain.inputs['Scale'].default_value=118.;grain.inputs['Detail'].default_value=1.34
   tint=mix(op('MULTIPLY',grain.outputs[0],.109),tint,shadow)
   cosv=nn('VectorMath',nnrm.outputs['Normal'],nnrm.outputs['Incoming']);cosv.operation='DOT_PRODUCT'
   c=mix(op('LESS_THAN',op('ABSOLUTE',cosv.outputs[1]),.203),tint,rgb('211928'))
  nn('OutputMaterial',nn('Emission',c).outputs[0]);return mat
 def geo(self,name,V,F,col,W,sub=0,smooth=True):
  me=b.data.meshes.new(name);me.from_pydata(V,[],F);me.update()
  ob=b.data.objects.new(name,me);self.c.objects.link(ob);ob.parent=self.rig
  me.materials.append(self.mat(col))
  if smooth:me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
  if isinstance(W,str):ob.vertex_groups.new(name=W).add(list(range(len(V))),1,'REPLACE')
  else:
   groups={}
   for i,pt in enumerate(V):
    wt=W(*pt)
    for k,v in wt.items():
     if v<=0:continue
     if k not in groups:groups[k]=ob.vertex_groups.new(name=k)
     groups[k].add([i],v,'REPLACE')
  m=ob.modifiers.new('Articulação','ARMATURE');m.object=self.rig;m.use_deform_preserve_volume=True
  if sub:
   q=ob.modifiers.new('Volume','SUBSURF');q.levels=q.render_levels=sub
  return ob
 def loft(self,name,rows,h,W,n=32,sub=1,power=1.,fold=0):
  # seção (z,rx,ry,x,y,inclinação, giro)
  V=[];F=[]
  for j,row in enumerate(rows):
   z,rx,ry,cx,cy,sl,ang=(list(row)+[0]*6)[:7]
   for i in range(n):
    t=2*pi*i/n;u=sin(t);v=-cos(t)
    bump=1+fold*(.61*sin(9*t+.24*j)+.39*cos(14*t-.38*j))
    x=rx*copysign(abs(u)**power,u)*bump;y=ry*copysign(abs(v)**power,v)*bump
    V.append((cx+x*cos(ang)-y*sin(ang),cy+x*sin(ang)+y*cos(ang),z+sl*u))
    if j:
     l=(j-1)*n+i;r=(j-1)*n+(i+1)%n;F.append((l,r,r+n,l+n))
  F.extend([tuple(range(n))[::-1],tuple(range(len(V)-n,len(V)))])
  return self.geo(name,V,F,h,W,sub)
 def egg(self,name,p,r,h,W,n=16):
  return self.loft(name,[(p[2]+r[2]*sin(a),r[0]*cos(a),r[1]*cos(a),p[0],p[1]) for a in np.linspace(-1.569,1.569,14)],h,W,n,0)
 def line(self,name,pts,r,h,W,thick=None,n=6,sub=0):
  F=[];V=[];A=Vector((0,1,0))
  for j,G in enumerate(np.gradient(pts,axis=0)):
   d=Vector(G).normalized()
   if abs(A.dot(d))>.97:A=Vector((0,0,1)) if abs(d.z)<.85 else Vector((1,0,0))
   A=(A-d.dot(A)*d).normalized();B=d.cross(A)
   for i in range(n):
    a=i*pi*2/n
    V.append(tuple(Vector(pts[j])+r*(1 if thick is None else thick[j])*(A*cos(a)+B*sin(a))))
    if j:
     l=(j-1)*n+i;k=(j-1)*n+(i+1)%n;F.append((l,k,k+n,l+n))
  F.extend([list(range(n))[::-1],list(range(len(V)-n,len(V)))])
  return self.geo(name,V,F,h,W,sub)
 def box(self,name,p,size,h,W,bv=.002):
  V=[(p[0]+i*size[0]*.5,p[1]+j*size[1]*.5,p[2]+k*size[2]*.5) for k in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  F=[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]
  o=self.geo(name,V,F,h,W,0,False)
  if bv:
   mod=o.modifiers.new('Arestas','BEVEL');mod.segments=3;mod.width=min(bv,min(size)*.38)
  return o
 def trunk(self,x,y,z):
  return cadeia(z,[(self.hip-.064*self.s,'hips'),(self.hip+.125*self.s,'spine'),(self.S-.249*self.s,'spine'),(self.S-.071*self.s,'chest')])
 def attach(self,ob,bone):
  a=ob.matrix_basis.copy();ob.parent=self.rig;ob.parent_type='BONE';ob.parent_bone=bone
  ob.matrix_parent_inverse=self.rig.data.bones[bone].matrix_local.copy()
  ob.matrix_parent_inverse.translation=self.rig.data.bones[bone].tail_local
  ob.matrix_parent_inverse=ob.matrix_parent_inverse.inverted();ob.matrix_basis=a

 def lower(self):
  s,w,k,H,a=self.s,self.w,self.k,self.hip,self.a
  kid,ma,be=self.n=='CAIO',self.n=='MARA',self.n=='BENTO'
  cloth=self.d['calca'];sole=self.d['bota'];dark=self.dark
  self.loft('Cós e quadril',[(H+z*s,x*w,y*w,0,.006*w) for z,x,y in [(-.073,.136,.083),(-.05,.167,.122),(.015,.177,.134),(.091,.168,.123),(.142,.147,.118)]],cloth,'hips',40,1,.86)
  for sg,L in [(-1,'R'),(1,'L')]:
   leg='thigh.'+L;shin='shin.'+L;foot='foot.'+L
   def wt(x,y,z):return cadeia(z,[(k-(.078+.019*tanh((y+.016*s)*28))*s,shin),(k+(.08+.018*tanh((y+.016*s)*28))*s,leg),(H-.066*s,leg),(H+.076*s,'hips')])
   def rings(name,q,c,B=wt,n=32,sub=1,fold=.0):
    r=[]
    for z,x,y,*ex in q:
     u,v,_=self.legpos(z,sg)
     # Molde mais fino abaixo do joelho, volume anterior da patela
     t=(z-k)/s
     if name in ('Calças','Bermuda','Bainha','Joelho e panturrilha'):
      m=.86 if self.n=='NINA' else .915 if ma else .946 if be else 1.
      g=m+(1-m)*interp(z,H-.228*s,H-.045*s)
      x*=g;y*=g
      if not kid and abs(t)<.070:
       x=.45*x+.55*.074*g;y=.5*y+.5*.082*g;v-=.007*w*exp(-((t+.005)/.043)**2)
       if len(ex)>2:ex[2]*=.46
     r.append((z,x*w,y*w,u+sg*w*(ex[0] if ex else 0),v+w*(ex[1] if len(ex)>1 else 0),s*sg*(ex[2] if len(ex)>2 else 0)))
    return self.loft(name,r,c,B,n,sub,.94,fold)
   if kid:
    rings('Joelho e panturrilha',[(a,.036,.042),(a+.097*s,.046,.046),(k-.21*s,.057,.066,0,.013),(k-.115*s,.062,.062,.002,.012),(k-.054*s,.054,.059),(k,.057,.064,0,-.004),(k+.058*s,.057,.056),(k+.22*s,.081,.077)],self.skin)
    rings('Meia canelada',[(a,.037,.045),(a+.158*s,.057,.064,0,.009),(a+.171*s,.058,.064,0,.008)],'fbecd3',shin)
    for z in [.135,.16]:
     rings('Listra da meia',[(a+(z+dz)*s,.058,.066,0,.008) for dz in [0,.012]],'cf3e33',shin,28,0)
    q=[(k+.052*s,.092,.096,0,0,.014),(k+.082*s,.092,.097),(k+.092*s,.096,.098),(k+.137*s,.091,.092)]
   else:
    q=[(a+.024*s,.047,.05),(a+.068*s,.058,.057),(a+.098*s,.075,.068,0,0,-.012),(a+.111*s,.063,.061,.002,0,.015),(a+.141*s,.074,.074,.004,0,-.009),(k-.172*s,.082,.086,0,.014),(k-.119*s,.076,.073,.002,.009),(k-.078*s,.083,.083,0,.004,.014),(k-.056*s,.065,.072,.002,0,.008),(k-.026*s,.078,.083,0,-.005,-.009),(k+.016*s,.074,.081,0,-.007),(k+.031*s,.067,.076,0,-.006,.013),(k+.052*s,.081,.078,.005,0,.007),(k+.128*s,.08,.089,.004,.005)]
   if be or ma:q=[(z,rx*.66,ry*.66,0.,0.) if z<a+(.212 if be else .15)*s else (z,rx,ry,*rest) for z,rx,ry,*rest in q]
   rings('Bermuda' if kid else 'Calças',q+[(k+.227*s,.09,.098,0,.002),(H-.12*s,.097,.113,.001,.002),(H-.059*s,.098,.129,-.008,.003),(H+.018*s,.098,.131,-.011,.008),(H+.081*s,.081,.099,-.018,.007)],cloth,wt,40,2,.024)
   z0=k+.053*s if kid else a+.091*s
   if kid:rings('Bainha',[(z0,.095,.099,0,0,.011),(z0+.025*s,.096,.1,0,0,.01)],'5784a5',leg,32,0)
   def pt(z,x,y):
    u,v,_=self.legpos(z,sg);return u+sg*w*x,v+w*y,z
   for i in range(6):
    z=H-(.057+i*.021)*s
    self.line('Vinco', [pt(z,.009,-.124),pt(z-.017*s,.044,-.112),pt(z-.022*s,.067,-.081)],.001*w,'#171933',wt,[.03,1,.055])
   if ma or be:
    base=H-.242*s
    self.box('Bolso cargo',pt(base,.084,0),(.025*w,.161*w,.176*s),cloth,leg,.011*s)
    self.box('Lapela',pt(base+.053*s,.101,0),(.016*w,.169*w,.066*s),'385575' if ma else '456581',leg)
    self.egg('Botão de pressão',pt(base+.044*s,.11,0),(.002*w,.009*w,.009*w),'c2905d',leg)
   if ma:
    self.egg('Joelheira',pt(k,.0,-.056),(.066*w,.036*w,.083*s),'1a243b',wt,26)
    for z in [-.043,-.008,.026]:
     self.line('Ranhura',[pt(k+z*s,x,y) for x,y in [(-.049,-.079),(0,-.094),(.049,-.079)]],.0037*s,'#465774',wt,[.31,1,.27])
   # Calçado, volume assimétrico de peito do pé, calcanhar e sola
   fx,fy,_=self.legpos(a,sg);ang=sg*.09
   def fpt(x,y,z):return (fx+s*(x*cos(ang)-y*sin(ang)),fy+s*(x*sin(ang)+y*cos(ang)),z*s)
   def shoe(n,rs,h):
    return self.loft(n,[(s*z,s*rx*.94,s*ry*.965,*fpt(0,cy,z)[:2],0,ang) for z,rx,ry,cy in rs],h,foot,40,1,.76)
   for j,(start,end,mat) in enumerate([(0,.018,'171327'),(.017,.035,'f5d5a2' if self.youth else '463643')]):
    shoe('Solado',[(start,.067,.132,-.062),(start,.071,.137,-.062),(end,.071,.138,-.062),(end,.07,.134,-.062)],mat)
   shoe('Cabedal',[(.032,.069,.133,-.062),(.044,.069,.134,-.062),(.064,.065,.127,-.058),(.083,.062,.105,-.043),(.106,.056,.08,-.019),(.124,.057,.07,-.002),(.14,.055,.061,0)],sole)
   if be or ma:
    zt=a+(.20 if be else .135)*s
    rings('Cano de borracha',[(a-.037*s,.056,.066),(a+.04*s,.06,.074),(zt-.039*s,.082,.091),(zt,.079,.09),(zt+.012*s,.08,.089)],sole,shin)
    rings('Reforço de borracha',[(zt+j*s,.082,.094) for j in [-.017,.008]],'70402b' if be else '435468',shin,32,0)
   else:
    for j in range(4):
     z=.077+.012*j
     self.line('Cadarço',[fpt(x,-.152+j*.019+abs(x)*.13,z-.012*(abs(x)/.038)) for x in [-.038,0,.038]],.0038*s,'fff1cf' if kid else 'c64536',foot)
    self.line('Forro',[fpt(.061*sg,y,z) for y,z in [(-.098,.055),(-.041,.081),(.012,.055)]],.006*s,'ffe4b7' if kid else 'bd4736',foot)
   for j in range(4):
    y=-.139+j*.042
    self.line('Ranhura da sola',[fpt(.065*sg,y,.004),fpt(.065*sg,y-.004,.017)],.002*s,'#675350',foot)
 def upper(self):
  s,w,E,S,H=self.s,self.w,self.eye,self.S,self.hip
  skin=self.skin;dark=self.dark;cloth=self.d['casaco'];vest=self.d['cor'];T=self.trunk
  be,ma,kid=self.n=='BENTO',self.n=='MARA',self.n=='CAIO'
  neckr={'NINA':.038,'BENTO':.051,'MARA':.045,'CAIO':.034}[self.n]
  nw=lambda x,y,z:cadeia(z,[(S,'chest'),(S+.048*s,'neck'),(E-.09*s,'neck'),(E-.02*s,'head')])
  self.loft('Pescoço',[(z,neckr*r,neckr*r*.956,0,y*s) for z,r,y in [(S-.073*s,2,.018),(S,1.67,.009),(S+.033*s,1.036,.002),(self.chin+.004*s,1,0),(self.chin+.035*s,1.06,0),(E-.027*s,1.19,.008),(E+.011*s,1.13,.007)]],skin,nw,32)
  y0=H+.047*s
  levels=[(y0,.165,.119,.0),(y0+.044*s,.178,.129,.0),(y0+.064*s,.169,.129,.005),(y0+.079*s,.176,.122,0),(self.chest-.085*s,.165,.12,0),(self.chest,.193,.136,0),(S-.044*s,.198,.117,.004),(S-.005*s,.186,.102,.004),(S+.03*s,.135,.085,.011),(S+.058*s,.079,.064,.008)]
  self.loft('Camisa base',[(z,rx*w,ry*w,0,j*s) for z,rx,ry,j in levels],cloth,T,48,1,.92,.015)
  if self.youth:
   self.loft('Capuz em repouso',[(z*s+S,r*w,d*s,0,y*s) for z,r,d,y in [(-.179,.072,.044,.128),(-.148,.127,.069,.123),(-.079,.169,.102,.107),(.015,.147,.104,.072),(.034,.113,.089,.066),(.036,.093,.07,.079)]],cloth,'chest',40,2,.028)
   for z in [-.036,-.061]:
    self.line('Dobra do capuz',[(x*w,.202*s-abs(x)*.115,S+s*(z+abs(x)*.24)) for x in [-.14,-.08,0,.08,.14]],.002*s,'#4f2735' if kid else '#27404b','chest',[.03,1,1,1,.02],6,1)
  if not be:
   # Colete com painéis curvados e espessura real
   back='243049' if ma else vest
   hem=y0+.035*s
   Z=[hem,hem+.013*s,hem+.046*s,self.chest-.104*s,self.chest-.033*s,S-.043*s,S-.012*s,S+.015*s,S+.042*s]
   X=[.164,.179,.173,.183,.2,.198,.189,.15,.085]
   Y=[.12,.146,.152,.145,.16,.151,.133,.096,.06]
   self.loft('Colete • costas',[(z,x*w,y*w*.84,0,.034*w) for z,x,y in zip(Z,X,Y)],back,T,48,1,.82)
   def surf(sg,u,z,d=0):
    factor=np.interp(z,Z,Y);width=np.interp(z,Z,X)
    return (sg*w*(.019+.168*u)*width/.19, -w*(factor*sqrt(max(.036,1-(.91*u+.061)**2))+d),z)
   for sg in [-1,1]:
    f=lambda t,z,k=0:surf(sg,t,z,k)
    shape=[];fac=[];N=19
    for j,z in enumerate(Z):
     for i in range(N):
      u=i/(N-1);d=sin(u*pi)
      shape.append(f(u,z,.012+.006*d))
      if j and i:
       a=j*N+i;fac.append((a-N-1,a-N,a,a-1)[::sg])
    q=self.geo('Painel dianteiro',shape,fac,vest,T,1)
    mod=q.modifiers.new('Acolchoado','SOLIDIFY');mod.thickness=.026*w;mod.offset=-1
    self.line('Debrum',[f(.007,z,.016) for z in Z],.004*s,dark,T)
    self.line('Pesponto',[f(.071,z,.021) for z in Z],.00097*s,'#642136' if not kid else '#bc6322',T)
    for i in range(6):
     z=self.chest+(.059+i*.004)*s
     self.line('Costura reforçada',[f(u,z,.024) for u in [.19,.29,.39,.49,.59,.69]],.002*w,'#e5edd1' if not kid else '#fff4bb',T)
    for j in range(5):
     z=hem+(.032+j*.015)*s
     self.line('Vinco triangular',[f(.76,z,.022),f(.68,z+.016*s,.024),f(.56,z+.044*s,.023)],.00087*w,'#733431' if not kid else '#a66329',T,[.2,1,.01])
    if ma and sg==1:
     self.box('Rádio',f(.385,self.chest+.006*s,.036),(.063*w,.038*s,.087*s),'182333','chest',.007)
     self.line('Antena',[f(.5,self.chest+.024*s,.037),f(.5,self.chest+.133*s,.044)],.005*s,dark,'chest')
     for k in range(4):
      zz=self.chest+(.002+k*.008)*s
      self.line('Alto-falante',[f(.26,zz,.056),f(.49,zz,.062)],.0016*s,'#507080','chest')
   for j,z in enumerate([hem+.082*s,self.chest-.014*s]):
    ry=np.interp(z,Z,Y);rx=np.interp(z,Z,X)
    self.loft('Cinta de ajuste',[(z+dz*s,(rx+.009)*w,(ry+.02)*w,0,.001*s) for dz in [-.018,-.008,.008,.018]],'292433',T,48,0,.86)
    self.box('Fecho',(0,-(ry+.038)*w,z),(.086*w,.027*w,.053*s),'141729',T,.006)
    self.box('Trava',(0,-(ry+.055)*w,z),(.04*w,.013*w,.028*s),'566475',T)
    for sg in [-1,1]:self.box('Lingueta',(sg*.03*w,-(ry+.052)*w,z),(.009*w,.013*w,.039*s),'da944e',T)
   self.line('Zíper',[(0,-(y+.003)*w,z) for z,y in zip(Z,Y)],.006*w,dark,T)
  else:
   for sg in [-1,1]:
    vs=[(sg*x*w,y*w,S+z*s) for x,y,z in [(.048,-.053,.041),(.119,-.082,.012),(.085,-.139,-.076),(.013,-.128,-.041)]]
    ob=self.geo('Gola de lona',vs,[(0,1,2,3)],'9c9b61','chest',0,False)
    ob.modifiers.new('Espessura','SOLIDIFY').thickness=.009
    for i in [0,1]:
     self.box('Bolso' if not i else 'Lapela',(sg*.087*w,-(.125+.012*i)*w,self.chest+(-.055+.045*i)*s),(.103*w,.023*w,(.117 if not i else .038)*s),'556541' if i==0 else '7c8753',T,.01)
    self.egg('Botão',(sg*.09*w,-.151*w,self.chest-.011*s),(.007*s,.004*w,.007*s),'#f6ce77',T)
   for j in range(5):
    z=self.chest-j*.062*s
    self.egg('Botão de madeira',(0,-.137*w,z),(.0074*s,.007*w,.0075*s),'e9c081',T)
   for j in range(10):
    z=H+s*(.08+j*.013)
    self.line('Prega',[(.124*w,-.081*w,z),(.092*w,-.114*w,z-.012*s),(.049*w,-.129*w,z-.018*s)],.0009*s,'#3e3832',T,[.02,1,.02])
   self.loft('Cinto em couro',[(H+j*s,.179*w,.135*w) for j in [.007,.046]],'5a3025','hips',40,0)
   self.box('Fivela',(0,-.135*w,H+.027*s),(.093*s,.023*s,.041*s),'c49a63','hips')

 def arms(self):
  S,s,w,E,R=self.S,self.s,self.w,self.el,self.wr
  be,ma=self.n=='BENTO',self.n=='MARA'
  cloth=self.d['casaco']
  for sg,L in [(-1,'R'),(1,'L')]:
   up='upper_arm.'+L;fore='forearm.'+L
   def wt(x,y,z):
    # A dobra interna tem uma faixa curta de mistura. A externa acompanha o olécrano.
    largura=.066+.024*tanh((y-.001)*23)
    lateral=sg*x-self.arx
    return cadeia(z,[(R-.017*s,'hand.'+L),(R+.023*s,fore),(E-largura*s,fore),(E+largura*s,up),(S-.078*s+.32*lateral,up),(S+.028*s+.36*lateral,'clavicle.'+L)])
   def arm(n,pr,col,W=wt,ss=1):
    rows=[]
    for z,x,y,*roll in pr:
     u,v,_=self.armpos(z,sg)
     if n=='Manga de trabalho':
      # Deltoide arredondado e costura mais alta na parte interna
      t=(z-S)/s
      g={'NINA':.814,'CAIO':.923,'MARA':.895,'BENTO':.986}[self.n]
      g+=(1-g)*max(1-interp(z,R+.015*s,R+.115*s),interp(t,-.12,-.042))
      x*=g;y*=g
      if t>-.06:u-=sg*.013*w*interp(t,-.06,.021)
      if abs((z-E)/s)<.055:
       v+=.006*s*exp(-((z-E)/(.028*s))**2)
      roll=[-.015*interp(t,-.056,.026) if t>-.056 else (roll[0]*.57 if roll else 0)]
     rows.append((z,x*w,y*w,u,v,(roll[0] if roll else 0)*s*sg))
    return self.loft(n,rows,col,W,36,ss,1,.018 if col==cloth else 0)
   arm('Antebraço',[(R-.015*s,.022,.025),(R,.023,.031),(R+.028*s,.026,.034),(R+.082*s,.034,.039),(E-.083*s,.049,.053),(E-.037*s,.045,.049),(E,.042,.048),(E+.026*s,.047,.05),(E+.048*s,.049,.052),(E+.113*s,.045,.056)],self.skin)
   q=[(E+.046*s,.064,.068),(E+.069*s,.069,.071),(E+.09*s,.062,.071,.016),(E+.116*s,.076,.078,-.009),(S-.117*s,.066,.076),(S-.055*s,.071,.079),(S-.023*s,.068,.077),(S+.003*s,.057,.066),(S+.019*s,.037,.045),(S+.022*s,.011,.016)]
   if be:
    arm('Punho dobrado',[(E+z*s,x,x+.004,.009) for z,x in [(.031,.057),(.035,.067),(.047,.067),(.053,.062),(.059,.068),(.076,.067),(.087,.063)]],'a19c65',up)
    if sg==1:
     arm('Relógio',[(R+.028*s,.032,.038),(R+.055*s,.039,.043)],'392132',fore,0)
     x,y,z=self.armpos(R+.044*s,sg)
     self.egg('Mostrador',(x+.037*w,y,z),(.007,.021,.022),'#efc677',fore)
   else:
    q=[(R+.017*s,.033,.04),(R+.04*s,.043,.049),(R+.061*s,.054,.052,-.012),(R+.076*s,.044,.055,.006),(E-.114*s,.064,.069),(E-.065*s,.059,.069,-.01),(E-.031*s,.072,.069,.008),(E-.016*s,.061,.066,.011),(E+.012*s,.064,.071,-.019),(E+.029*s,.07,.071)]+q
    arm('Punho de malha',[(R+z*s,.036,.04) for z in [.007,.041]],'162439' if ma else '1c4e56' if self.n=='NINA' else '86273a',fore,0)
    if ma:
     for k in [-.137,.13]:arm('Refletor',[(E+(k+dz)*s,.069 if k>0 else .060,.073 if k>0 else .065) for dz in [-.018,.019]],'f6ebbc',fore if k<0 else up,0)
    if self.n=='NINA':
     for j in range(3):
      z=R+(.01+j*.011)*s;x,y,_=self.armpos(z,sg)
      self.line('Marcas no punho',[(x+sg*.024*w,y-.033*w,z),(x,y-.042*w,z+.003*s),(x-sg*.014*w,y-.038*w,z+.001*s)],.0013*s,'#fabe6d',fore)
   arm('Manga de trabalho',q,cloth,wt,2)
   for j in range(5):
    z=E+(.08+j*.01)*s
    def pt(dx,dy,dz):
     x,y,_=self.armpos(z+dz*s,sg);return (x+dx*sg*w,y+dy*w,z+dz*s)
    self.line('Dobra da manga',[pt(-.044,-.056,.013),pt(-.026,-.072,.003),pt(.003,-.077,0)],.00089*w,'#1b1726',wt,[.05,1,.03])
   if self.m:self.m.construir(self.rig,L,Vector(self.armpos(self.wr,sg)),self.hs,self.c,self.d['pele'],self.d['sombra'])
 def finish(self,rostos):
  self.lower();self.upper();self.arms();self.finishcloth()
  # Costuras não podem flutuar quando uma articulação se fecha.
  recip={'Ranhura da sola':'Solado','Riscos':'Calças','Vinco':'Calças','Vinco sobre o joelho':'Calças','Pesponto do quadril':'Calças','Cadarço':'Cabedal','Forro':'Cabedal','Prega do ombro':'Manga de trabalho','Pregas de compressão':'Manga de trabalho','Dobra da manga':'Manga de trabalho','Três pontos':'Manga de trabalho','Marcas no punho':'Punho de malha','Prega':'Camisa base','Costura longitudinal':'Camisa base','Ranhura':'Joelheira','Vinco triangular':'Painel dianteiro'}
  def center(o):return sum((Vector(v) for v in o.bound_box),Vector((0.,0.,0.)))/8.
  def nome(o):return o.name.split('.')[0]
  b.context.view_layer.update()
  allmesh=[v for v in self.c.objects if v.type=='MESH']
  centers={v:center(v) for v in allmesh}
  for v in allmesh:
   if nome(v) not in recip:continue
   destino=recip[nome(v)]
   if destino=='Calças' and self.n=='CAIO':destino='Bermuda'
   targets=[o for o in allmesh if nome(o)==destino]
   if not targets:continue
   m=v.modifiers.new('Aderir à roupa','SHRINKWRAP');m.wrap_method='NEAREST_SURFACEPOINT';m.wrap_mode='ABOVE_SURFACE'
   m.target=min(targets,key=lambda o:(centers[o]-centers[v]).length);m.offset=.00065*self.s
  h,c=rostos.criar(self.n,self.c);h.scale=tuple(z*{'NINA':1.055,'MARA':1.073,'BENTO':1.018,'CAIO':1.185}[self.n] for z in (1.067,1.037,1.034));h.location.z=self.eye;self.attach(h,'head')
  c['farol_face']=self.n
  b.context.view_layer.update()
  assert abs(h.matrix_world.translation.z-self.eye)<.00001,h.matrix_world.translation.z
  return h,c
 def finishcloth(self):
  s,w,S,H=self.s,self.w,self.S,self.hip
  T=self.trunk;be=self.n=='BENTO';ma=self.n=='MARA'
  if be:
   # Valor no decote e pestana frontal
   q=self.geo('Gola • abertura',[(x*w,y*w,S+z*s) for x,y,z in [(-.057,-.083,.036),(.057,-.083,.036),(0,-.13,-.053)]],[(0,1,2)],self.skin,'chest',0,False)
   self.line('Vista da camisa',[(.016*w,-y*w,S-z*s) for y,z in [(.124,.054),(.142,.116),(.126,.219),(.132,.323)]],.0015*w,'#323425',T)
  else:
   # V do colete. Costuras ao redor do recorte.
   vs=[]
   for j,(z,dx,y) in enumerate([(-.06,.001,-.168),(-.029,.027,-.154),(.004,.046,-.133),(.031,.072,-.097),(.043,.068,-.071)]):
    for sg in [-1,1]:vs.append((dx*w*sg,y*w,S+z*s))
   self.geo('Decote',vs,[(i,i+1,i+3,i+2) for i in range(0,8,2)],'182335','chest',0,False)
   for sg in [-1,1]:
    self.line('Debrum do decote',[(x,y-.006*w,z) for x,y,z in vs[(sg+1)//2::2]],.004*s,'#241427','chest')
   self.box('Puxador',(0,-.176*w,S-.074*s),(.018*w,.011*s,.032*s),'#edc179','chest')
   if ma:
    for z in [-.09,-.13]:self.box('Nas costas',(0,.18*w,S+z*s),(.236*w,.016*w,.020*s),'#eadfb1','chest')
  for sg,L in [(-1,'R'),(1,'L')]:
   # Marca da cava e pregas radiais de compressão
   u='upper_arm.'+L
   for j in range(5):
    self.line('Prega do ombro',[(sg*w*(.169+x+.003*j),(y+.003)*w,S+s*(z-.006*j-.021)) for x,y,z in [(-.001,-.066,.013),(.014,-.081,-.012),(.025,-.078,-.053),(.029,-.076,-.082)]],.00121*w,'#271c2b',u,[.06,.96,.65,.03],5,1)
   for j in range(4):
    z=self.el+(.103+.013*j)*s
    pos=self.armpos(z,sg)
    self.line('Pregas de compressão',[(pos[0]+sg*x*w,pos[1]-y*w,z+h*s) for x,y,h in [(.059,.048,-.005),(.036,.07,.006),(.012,.083,.022)]],.00097*w,'#281928',u,[.03,.96,.04])
   if not be:
    self.line('Costura longitudinal',[(sg*w*x,w*y,H+s*z) for x,y,z in [(.125,-.111,.097),(.106,-.122,.115),(.094,-.131,.145)]],.001*s,self.dark,T,[.01,1,.05])
   # Dobra central da calça, joelho e costura externa.
   l='thigh.'+L
   def p(x,y,z):
    cx,cy,_=self.legpos(H+z*s,sg);return cx+sg*x*w,cy+y*w,H+z*s
   self.line('Pesponto do quadril',[p(x,y,z) for x,y,z in [(.041,-.122,.005),(.062,-.103,-.049),(.084,-.06,-.099)]],.0014*w,'#151731',l,[.02,1,.09])
   for j in range(5):
    z=-.152-j*.014
    self.line('Riscos',[p(x,y,z+zz) for x,y,zz in [(-.017,-.111,.025),(-.009,-.11,.002),(.01,-.103,-.039)]],.00091*w,'#1e1c32',l,[.01,1,.02])
   if not self.n=='CAIO':
    for j in range(4):
     z=self.k-H+s*(.061+.009*j)
     self.line('Vinco sobre o joelho',[p(x,y,z/s+zz) for x,y,zz in [(-.066,-.05,-.017),(-.043,-.073,-.007),(-.004,-.084,.002)]],.0011*w,'#151327',l,[.01,.93,.04])
  # Borda escura no contato entre a pele e o tecido
  n=H+.049*s
  if self.n=='NINA':
   for j in range(3):
    z=self.wr+(.045+.009*j)*s;x,y,_=self.armpos(z,-1)
    self.line('Três pontos',[(x-.014*w,y-.047*w,z),(x+.017*w,y-.047*w,z+.003*s)],.00143*s,'#fcdf96','forearm.R')
