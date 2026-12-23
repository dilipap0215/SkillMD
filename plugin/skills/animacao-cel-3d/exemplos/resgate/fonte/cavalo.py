from pathlib import Path
import sys
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from estudio import *
import mundo as m
from mundo import line,obj,key
def tom(cor):
 if cor.startswith('#'):return m.pigment(cor)
 if cor in m.inks:return m.inks[cor]
 mat=m.pigment(cor);t=mat.node_tree;N=t.nodes.new;lk=t.links.new
 geom=next(k for k in t.nodes if k.type=='NEW_GEOMETRY')
 sh=next(k for k in t.nodes if k.type=='EMISSION')
 v=next(k for k in t.nodes if k.type=='MIX_RGB')
 dot=N('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';lk(geom.outputs['Normal'],dot.inputs[0]);lk(geom.outputs['Incoming'],dot.inputs[1])
 a=N('ShaderNodeMath');a.operation='ABSOLUTE';lk(dot.outputs[1],a.inputs[0])
 b1=N('ShaderNodeMath');b1.operation='LESS_THAN';lk(a.outputs[0],b1.inputs[0]);b1.inputs[1].default_value=.175
 out=N('ShaderNodeMixRGB');out.inputs[2].default_value=rgb('30192a');lk(b1.outputs[0],out.inputs[0]);lk(v.outputs[0],out.inputs[1]);lk(out.outputs[0],sh.inputs[0])
 return mat
def skin(n,rows,col,pa,xaxis=False,seg=24,sub=1):
 # Cada seção contém altura, centro longitudinal, centro lateral e dois raios.
 v=[];faces=[]
 for i,(z,x,y,rx,ry) in enumerate(rows):
  for j in range(seg):
   t=2*pi*j/seg;u=x+rx*cos(t);w=y+ry*sin(t)
   v.append((z,w,u) if xaxis else (u,w,z))
   if i:
    a=(i-1)*seg+j;d=(i-1)*seg+(j+1)%seg
    faces.append((a,d,d+seg,a+seg))
 faces+=[tuple(reversed(range(seg))),tuple(range(len(v)-seg,len(v)))]
 if xaxis:faces=[f[::-1] for f in faces]
 o=m.mesh(n,v,faces,tom(col),pa);o.data.polygons.foreach_set('use_smooth',np.ones(len(faces),bool))
 if sub:
  sm=o.modifiers.new('Contorno','SUBSURF');sm.levels=sm.render_levels=sub
 return o
def egg(n,p,r,col,pa,ang=0):
 rx,ry,rz=r
 o=skin(n,[(rz*sin(t),0,0,rx*cos(t),ry*cos(t)) for t in np.linspace(-1.569,1.569,14)],col,pa,False,20,0)
 o.location=p;o.rotation_euler.y=ang
 return o
def criar():
 m.group('Elenco • Caramelo')
 h=obj('Caramelo');h['versao']='2.0';h['guia']='Origem sob o tórax. Frente em +X. Incline o pescoço em Y.'
 coat='ba6235/813932';shade='9e492d/673136';lit='d78043/aa4f30';hair='43252a/261d2a';ink='#2a1821';warm='#783334';cream='ffe7be/dda57e'
 trunk=obj('Respiração',None,h,(0,0,1.2))
 body=[(-.99,.03,.01,.01),(-.97,.04,.12,.15),(-.88,.06,.254,.264),(-.72,.071,.316,.329),(-.51,.055,.301,.287),(-.365,.019,.275,.255),(-.12,-.026,.32,.321),(.19,-.004,.343,.349),(.405,.065,.36,.315),(.56,.078,.363,.29),(.72,.051,.303,.248),(.812,.063,.188,.162),(.835,.07,.035,.032)]
 skin('Dorso e costelas',[(x,z,0,a,d) for x,z,a,d in body],coat,trunk,True,36,2)
 for s in (-1,1):
  front=.548+(.064 if s>0 else -.064);back=-.665+(.066 if s>0 else -.066)
  for side,x in [('dianteira',front),('traseira',back)]:
   y=s*.17;leg=obj('Perna '+side,None,h,(x,y,0))
   if side=='dianteira':
    rs=[(.115,.025,.051),(.178,0,.053),(.226,-.012,.062),(.282,-.001,.04),(.463,.016,.036),(.515,.022,.052),(.551,.026,.057),(.61,.028,.047),(.785,.015,.076),(.89,.006,.098),(.971,-.016,.137),(1.125,.026,.154),(1.26,.056,.161),(1.404,.024,.125),(1.512,-.017,.047),(1.528,-.023,.007)]
    egg('Escápula',(-.002,-s*.036,1.201),(.169,.151,.281),coat,leg,-.26)
   else:
    rs=[(.109,-.043,.046),(.18,-.079,.049),(.22,-.101,.065),(.28,-.108,.041),(.447,-.126,.039),(.52,-.14,.056),(.55,-.141,.063),(.62,-.108,.063),(.74,-.038,.086),(.831,.032,.121),(.891,.066,.164),(.997,.013,.186),(1.093,-.037,.212),(1.255,-.047,.217),(1.381,-.038,.183),(1.501,-.03,.094),(1.53,-.024,.018)]
   skin('Músculo • '+side,[(z,dx,0,r,r*.87) for z,dx,r in rs],coat,leg,False,24,2)
   skin('Meia branca',[(z,dx,0,r+.0025,r*.87+.0025) for z,dx,r in rs[:4]]+[(.315,rs[3][1],0,.041,.036)],cream,leg)
   q=rs[0][1]
   skin('Casco',[(z,q+dx,0,r,r*.92) for z,dx,r in [(0,.03,.075),(.005,.032,.079),(.024,.026,.078),(.096,.006,.057),(.126,0,.052),(.139,0,.037)]],'473237/292333',leg)
   line('Coroa',[(q-.048,-s*.01,.103),(q-.023,s*.048,.111),(q+.037,s*.052,.098),(q+.068,0,.09)],.003,'#cf9466',leg,[.1,1,.87,.08])
   if side=='dianteira':
    line('Tendão',[(.002,s*.048,.57),(.009,s*.066,.695),(-.019,s*.084,.824)],.003,warm,leg,[.06,1,.02])
   else:
    line('Jarrete',[(-.152,s*.04,.499),(-.14,s*.055,.544),(-.113,s*.055,.599)],.003,warm,leg,[.05,1,.02])
  for j in range(5):
   x=-.66+.023*j
   line('Pelo da garupa',[(x,s*.286,1.39),(x+.01,s*.31,1.328),(x+.044,s*.308,1.279)],.002,'#8b412f',trunk,[0,1,0]).location.z=-1.2
 tail=obj('Cauda',None,h,(-.921,0,1.417))
 for j in range(13):
  r=.015*(j-6)
  pts=[(-.01,r*.18,-.01),(-.101+r*.3,r*.63,-.13),(-.146+r*.7,r*.75,-.334),(-.166+r*.83,r,-.642),(-.18+r*.84,r,-.861),(-.233+r,r*.68,-1.064),(-.272+r,r*.84,-1.168+.08*cos(j*3))]
  line('Mecha de cauda',pts,.04,[hair,'#4b2426','#291b24'][j%3],tail,[.77,1.52,1.36,1.19,.99,.64,.04])
 neck=obj('Pescoço',None,h,(.512,0,1.30))
 skin('Colo',[(z,x,0,a,d) for z,x,a,d in [(-.265,.085,.054,.078),(-.171,.11,.169,.181),(.005,.11,.236,.218),(.178,.14,.251,.204),(.336,.215,.236,.163),(.488,.328,.191,.139),(.602,.446,.141,.124),(.662,.50,.103,.089),(.691,.531,.028,.021)]],coat,neck,False,32,2)
 for j in range(26):
  t=j/25;x=-.124+.626*t;z=.132+.562*(1-(1-t)**2.12)
  line('Crina',[(x,.02,z-.08),(x-.032,0,z+.011),(x-.078,-.066,z+.022),(x-.098,-.12,z-.013),(x-.12,-.155,z-.081),(x-.155,-.158,z-.133-.034*sin(j))],.036,[hair,'#38212a','#5b2e25','#34212b'][j%4],neck,[.55,1.3,1.1,1,.72,.04])
 head=obj('Cabeça',None,neck,(.486,0,.507))
 skin('Face',[(z,x,0,a,d) for z,x,a,d in [(-.416,.366,.048,.067),(-.391,.349,.105,.114),(-.345,.344,.126,.129),(-.292,.329,.137,.119),(-.239,.289,.146,.115),(-.174,.213,.174,.128),(-.132,.155,.201,.15),(-.083,.108,.207,.17),(-.023,.092,.185,.157),(.093,.071,.139,.13),(.15,.023,.106,.112),(.175,.012,.055,.064)]],coat,head,False,36,2)
 egg('Bochecha',(.063,0,-.079),(.17,.17,.155),coat,head)
 nose=obj('Plano do focinho',None,head,(.376,0,-.344))
 nose.rotation_euler.y=-.69
 skin('Focinho',[(-.127,.002,0,.046,.084),(-.115,.01,0,.08,.116),(-.094,.016,0,.113,.135),(-.041,.02,0,.125,.151),(.018,.019,0,.127,.15),(.051,.018,0,.114,.142),(.081,.016,0,.095,.127),(.098,.016,0,.058,.092),(.104,.015,0,.025,.04)],'78453d/492a34',nose,False,32,2)
 egg('Queixo',(-.086,0,-.033),(.065,.116,.085),'693c34/452634',nose)
 egg('Lábio inferior',(-.037,0,-.099),(.082,.117,.041),'633336/382232',nose)
 line('Friso da testa',[(.17,0,.1),(.241,0,.027),(.286,0,-.036),(.325,0,-.101),(.369,0,-.161),(.428,0,-.221),(.452,0,-.258)],.024,'#f5d9af',head,[.52,1.36,1,.62,.54,.31,.06])
 for s in [-1,1]:
  e=obj('Orelha '+str(s),None,head,(.004,s*.076,.118))
  skin('Ponta da orelha',[(z,x,s*z*.223,r,r*.65) for x,z,r in [(0,0,.035),(-.015,.053,.059),(-.031,.112,.052),(-.026,.188,.03),(-.009,.235,.002)]],shade,e)
  egg('Interior da orelha',(.011,.027*s,.117),(.012,.026,.078),'#cd8157',e,-.095)
  egg('Arcada',(.141,s*.099,.009),(.098,.058,.071),coat,head,-.08)
  eye=obj('Olho '+str(s),None,head,(.17,.14*s,.004))
  eye.rotation_euler.z=-s*.49
  egg('Órbita',(0,0,0),(.065,.024,.041),ink,eye,-.096)
  egg('Esclerótica',(.001,s*.012,0),(.048,.018,.031),'#f9dcb4',eye)
  egg('Íris',(.014,s*.024,0),(.032,.013,.032),'#71341f',eye)
  egg('Pupila',(.017,s*.032,.001),(.026,.009,.025),'#221921',eye)
  egg('Luz',(.027,s*.039,.012),(.008,.004,.009),'#fff9dc',eye)
  line('Pálpebra', [(-.065,.009*s,-.002),(-.028,.024*s,.035),(.012,.025*s,.043),(.064,.017*s,.012)],.008,ink,eye,[.01,.93,1,.08])
  line('Sobrancelha',[(.091,s*.127,.056),(.157,s*.115,.071),(.217,s*.086,.049)],.006,'#512528',head,[.05,1,.15])
  wing=obj('Asa nasal',None,nose,(.086,s*.118,.004))
  wing.rotation_euler.z=-s*.685
  egg('Relevo da narina',(0,0,0),(.059,.019,.049),'84473d/512830',wing,.14)
  egg('Narina',(.004,s*.013,-.002),(.04,.011,.028),'#301929',wing,-.14)
  line('Rebordo', [(-.043,.008*s,-.01),(-.039,.015*s,.015),(-.017,.02*s,.031),(.018,.019*s,.031),(.039,.014*s,.017)],.006,'#b36745',wing,[.08,.58,.92,.71,.06])
  line('Boca',[(-.117,s*.084,-.056),(-.077,s*.113,-.075),(-.027,s*.13,-.092),(.012,s*.127,-.11),(.029,s*.098,-.118),(.038,s*.046,-.122),(.042,0,-.122)],.005,'#301824',nose,[.1,1.0,1,1,.9,.74,.67])
  line('Rosto',[(.176,s*.146,-.08),(.236,s*.128,-.139),(.294,s*.117,-.226)],.0025,warm,head,[.02,1,.03])
  for j in range(3):
   line('Queixo',[(.063+.02*j,.165*s,-.08),(.083+.02*j,.153*s,-.117)],.002,warm,head,[1,.05])
 for j in range(8):
  y=(j-4)*.019
  line('Topete',[(-.067,y,.143),(.062,y,.19),(.136,y-.019,.149),(.201,y-.036,.077+.03*sin(j))],.028,'#382029' if j%2 else hair,head,[.27,1.06,.87,.04])
 hal=obj('Cabresto',None,head)
 for x,z,rx,ry in [(.308,-.230,.112,.124),(.032,-.016,.205,.177)]:
  v=[(x+rx*cos(t)*.72,ry*sin(t),z+rx*cos(t)*.70) for t in np.arange(40)*pi/20]
  line('Fita',v,.015,'1d7275/153547',hal,cy=True)
 for s in [-1,1]:
  line('Tira lateral',[(.025,s*.172,-.01),(.198,s*.152,-.12),(.308,s*.123,-.23)],.016,'19636b',hal)
  for x,y,z in [(.025,.179,-.01),(.308,.129,-.23)]:egg('Fivela',(x,s*y,z),(.019,.009,.019),'#eec15e',hal)
 hal.scale=(0,0,0)
 return h
if __name__=='__main__':
 sc=setup();h=criar();sc.cycles.device='CPU';sc.camera.data.ortho_scale=3.42;sc.camera.location=(.132,-6,1.11);sc.render.resolution_x=1032;sc.render.resolution_y=784
 b.context.preferences.filepaths.save_version=0
 m.co.asset_mark()
 b.ops.wm.save_as_mainfile(filepath=str(D/'elenco'/'Caramelo.blend'),compress=True)
 sc.camera.data.ortho_scale=1.3;sc.render.resolution_x=640;sc.render.resolution_y=544
 for j in (0,-36,-90):
  h.rotation_euler.z=radians(j);sc.camera.location=(1.176*cos(radians(j)),-6,1.655);render(D/'provas'/f'perfil{j}.png',5)
