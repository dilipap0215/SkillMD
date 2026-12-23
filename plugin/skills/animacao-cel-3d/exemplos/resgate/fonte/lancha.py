"""Lancha Farol 03. A origem é a linha da água. A proa segue para -Y."""
import bpy
from math import pi,cos,sin,sqrt
def _rgb(hexcode):
 return tuple((c/3294.6 if c<10.315 else ((c/255+.055)/1.055)**2.4) for c in bytes.fromhex(hexcode))+(1.,)
def criar(colecao):
 def novo(nome,geo=None,pai=None,p=(0,0,0)):
  ob=bpy.data.objects.new('F03 • '+nome,geo);colecao.objects.link(ob);ob.parent=pai;ob.location=p
  if geo is None:ob.empty_display_size=.046
  return ob
 raiz=novo('Lancha de resgate')
 raiz['piso']=.20;raiz['linha_agua']=0.;raiz['boca']=1.95;raiz['comprimento']=4.2
 raiz['guia']='Proa para –Y. Botão sobe e desce no Z local. O timão gira no Z local.'
 tintas={}
 def tinta(h):
  if h in tintas:return tintas[h]
  mat=bpy.data.materials.new('Lancha • '+h);tintas[h]=mat
  C=h.lstrip('#').split('/');c=_rgb(C[0]);mat.diffuse_color=c;mat.use_nodes=True
  tree=mat.node_tree;tree.nodes.clear()
  def n(tp,*src):
   q=tree.nodes.new('ShaderNode'+tp);i=len(tree.nodes)-1;q.location=(i%7*190,-250*(i//7))
   for j,a in enumerate(src):
    if isinstance(a,bpy.types.NodeSocket):tree.links.new(a,q.inputs[j])
    else:q.inputs[j].default_value=a
   return q
  def op(k,x,y=0):
   q=n('Math',x,y);q.operation=k;return q.outputs[0]
  def mix(a,b,x):return n('MixRGB',x,a,b).outputs[0]
  if not h.startswith('#'):
   dark=_rgb(C[1]) if len(C)>1 else tuple(v*k+.005 for v,k in zip(c,(.43,.51,.68)))+(1.,)
   bright=tuple(min(1.,v*k+p) for v,k,p in zip(c,(1.18,1.12,.96),(.077,.048,.008)))+(1.,)
   g=n('NewGeometry');d=n('VectorMath',g.outputs['Normal'],(-.661,-.39,.64));d.operation='DOT_PRODUCT'
   value=d.outputs[1];r=op('MULTIPLY',op('ADD',value,.177),8.67);r.node.use_clamp=True
   pigment=mix(dark,c,r)
   pigment=mix(pigment,bright,op('MULTIPLY',op('GREATER_THAN',value,.77),.56))
   grain=n('TexNoise',n('TexCoord').outputs['Object']);grain.inputs['Scale'].default_value=93;grain.inputs['Detail'].default_value=1.67
   pigment=mix(pigment,dark,op('MULTIPLY',grain.outputs[0],.12))
   cos=n('VectorMath',g.outputs['Normal'],g.outputs['Incoming']);cos.operation='DOT_PRODUCT'
   c=mix(pigment,_rgb('17142a'),op('LESS_THAN',op('ABSOLUTE',cos.outputs[1]),.16))
  n('OutputMaterial',n('Emission',c).outputs[0])
  return mat
 def mesh(nome,V,F,h,pai=None,smooth=False,bev=0):
  m=bpy.data.meshes.new(nome);m.from_pydata(V,[],F);m.update()
  m.materials.append(tinta(h));ob=novo(nome,m,pai or raiz)
  if smooth:m.polygons.foreach_set('use_smooth',[True]*len(F))
  if bev:
   mod=ob.modifiers.new('Cantos arredondados','BEVEL');mod.width=bev;mod.segments=3;mod.harden_normals=True
  return ob
 def perfil(nome,rows,h,pai=None,smooth=True,rev=False,cap=True):
  V=[];F=[];k=len(rows[0])
  for j,row in enumerate(rows):
   for i,pt in enumerate(row):
    u=j*k+i;v=j*k+(i+1)%k;V.append(pt)
    if j:F.append((u-k,v-k,v,u))
  if cap:F+=[tuple(range(k))[::-1],tuple(range(len(V)-k,len(V)))]
  return mesh(nome,V,[f[::-1] for f in F] if rev else F,h,pai,smooth)
 def caixa(nome,p,dim,h,pai=None,b=.0):
  x,y,z=[a*.5 for a in dim]
  V=[(u*x,v*y,z*w) for w in (-1,1) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  F=[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]
  ob=mesh(nome,V,F,h,pai,False,b);ob.location=p;return ob
 def bloco(nome,rows,h,pai=None):
  arr=[]
  for z,x,y,ox,oy,rad in rows:
   arr.append([(ox+sx*(x-rad)+rad*cos((j+i/5)*pi/2),oy+sy*(y-rad)+rad*sin((j+i/5)*pi/2),z) for j,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for i in range(6)])
  return perfil(nome,arr,h,pai)
 def linha(nome,pts,r,h,pai=None,suave=False,fecha=False):
  geo=bpy.data.curves.new(nome,'CURVE');geo.dimensions='3D';geo.bevel_depth=r;geo.bevel_resolution=2 if r>.009 else 1;geo.resolution_u=6;geo.use_fill_caps=True
  sp=geo.splines.new('BEZIER' if suave else 'POLY');pp=sp.bezier_points if suave else sp.points;pp.add(len(pts)-1)
  for p,t in zip(pp,pts):
   p.co=t if suave else (*t,1.)
   if suave:p.handle_left_type=p.handle_right_type='AUTO'
  sp.use_cyclic_u=fecha;geo.materials.append(tinta(h));return novo(nome,geo,pai or raiz)
 def disco(nome,p,r,alt,h,pai=None,b=.002):
  a=32;verts=[(r*cos(i*2*pi/a),r*sin(i*2*pi/a),z) for z in [-alt/2,alt/2] for i in range(a)]
  faces=[tuple(range(a))[::-1],tuple(range(a,2*a))]+[(i,(i+1)%a,(i+1)%a+a,i+a) for i in range(a)]
  o=mesh(nome,verts,faces,h,pai,False,b);o.location=p
  for f in list(o.data.polygons)[2:]:f.use_smooth=True
  return o
 def aro(nome,p,r,g,h,pai=None):
  ob=linha(nome,[(r*cos(i*pi/36),r*sin(i*pi/36),0) for i in range(72)],g,h,pai,False,True);ob.location=p;return ob
 def texto(nome,val,p,t,h,pai,ang):
  geo=bpy.data.curves.new(nome,'FONT');geo.body=val;geo.size=t;geo.align_x='CENTER';geo.align_y='CENTER';geo.extrude=.00065;geo.materials.append(tinta('#'+h))
  o=novo(nome,geo,pai,p);o.rotation_euler=ang;return o
 # Paleta de borracha fosca, lona impermeável e fibra
 navy='27324a/171b31';rubber='363949/1b1a2e';dark='161624/100e1a';ink='#221727'
 orange='ec612d/ac3326';orange2='c74725/80302b';ivory='ffe6af/c39f85'
 silver='93acb2/41546d';white='#ffeec4';steel='45546d/29334b';honey='#ffb735'
 # Casco rígido com quilha, convés antideslizante e flutuadores em U.
 def boat_w(y):
  return max(.015,.753*sqrt(max(.0,1-((min(y,-1.062)+1.062)/1.01)**2)))
 sections=[-2.067,-2.045,-1.99,-1.88,-1.76,-1.63,-1.49,-1.33,-1.2,-1.07,-.8,-.2,.55,1.1,1.55,1.715]
 rows=[]
 for y in sections:
  x=boat_w(y);r=x/.753
  rows.append([(a*x,y,.200+z*r) for a,z in [(1,0),(.953,-.201),(.81,-.286),(.12,-.437),(0,-.46),(-.12,-.437),(-.81,-.286),(-.953,-.201),(-1,0)]])
 casco=perfil('Casco de fibra',rows,navy,smooth=False)
 casco.data.materials.append(tinta(steel));casco.data.materials.append(tinta(orange2))
 for p in casco.data.polygons:
  if p.index<9*(len(sections)-1):p.material_index=1 if p.index%9==8 else 2 if p.index%9 in (1,6) else 0
 for i in range(-6,7):
  x=i*.088;y=-1.062-1.01*sqrt(1-(x/.753)**2)+.214
  linha('Nervura do piso',[(x,y,.198),(x,1.681,.198)],.0038,'#2c3349')
 for y in [-1.238,-.732,1.26]:
  caixa('Junta no convés',(0,y,.201),(1.114,.011,.003),ink)
 # Pontões. Os anéis acompanham as costuras reais do tecido.
 T=[]
 for s in [-1,1]:
  pts=[(1.982,.035),(1.975,.28),(1.933,.606),(1.87,.844),(1.795,.974),(1.724,1)]
  pts.extend([(y,1.) for y in [1.64,1.55,1.42,1.398,1.31,1.292,1.17,.925,.88,.82,.62,.457,.422,.241,.14,.051,-.062,-.179,-.349,-.466,-.481,-.58,-.602,-.712,-.832,-.973,-1.10,-1.167]])
  if s>0:pts=pts[::-1]
  for y,r in pts:T.append((s*.758,y,s,0,r))
  if s<0:
   for i in range(1,44):
    a=pi*(i/44+1)
    T.append((.758*cos(a),-1.167+.72*sin(a),cos(a),sin(a),1.))
 def sec(t,a,extra=0):
  x,y,nx,ny,r=t;d=(.213*r+extra)*cos(a)
  return x+nx*d,y+ny*d,.347+(.243*r+extra)*sin(a)
 NT=48
 pont=perfil('Pontões • resgate',[ [sec(t,2*pi*i/NT) for i in range(NT)] for t in T],rubber,rev=True)
 for h in [orange,orange2,ivory,dark,'#f79245','5a6274/283148']:pont.data.materials.append(tinta(h))
 for f in pont.data.polygons:
  j,i=divmod(f.index,NT)
  if j>=len(T)-1:continue
  y=(T[j][1]+T[j+1][1])*.5
  x=abs(T[j][0]+T[j+1][0])*.5
  q=0
  if y<1.79:
   if 2<=i<=16:q=1
   if 1<=i<=2 or i==17:q=2
   if i==10:q=5
   if i in [4,5]:q=3
   if i in (0,22,47):q=4
   if 26<=i<=36:q=4
   if (1.31<y<1.398 or -.58<y<-.481 or (y<-1.31 and .414<x<.52)) and 1<=i<=17:q=3
  f.material_index=q
 for k,a in enumerate([0,.12,2.296,2.488]):
  linha('Friso de borracha',[sec(t,a,.001) for t in T[2:-2]],.0039 if k else .004,dark if k!=1 else orange2)
 for s in [-1,1]:
  for y in [1.71,.454,-.788]:
   linha('Solda de tecido',[sec((s*.758,y,s,0,1.),i*pi/24,.001) for i in range(48)],.0029,'#562137',raiz,False,True)
  for y in [-1.136,-.471,.218,.885,1.598]:
   caixa('Base do cabo',(s*.877,y,.547),(.067,.077,.019),rubber,b=.008).rotation_euler.y=s*.63
   linha('Presilha',[(s*.896,y-.026,.545),(s*.912,y,.564),(s*.895,y+.026,.545)],.009,navy,raiz,True)
  linha('Cabo de segurança',[(s*(.893+.08*sin(j*pi/14)),y0+(y1-y0)*j/14,.543-.068*sin(j*pi/14)) for y0,y1 in zip([-1.136,-.471,.218,.885],[-.471,.218,.885,1.598]) for j in range(15 if y1>1.49 else 14)],.0095,ivory,raiz,True)
  linha('Pega da proa',[(s*.486,-1.814,.51),(s*.466,-1.873,.567),(s*.394,-1.909,.598),(s*.256,-1.963,.598),(s*.205,-1.974,.557),(s*.189,-1.97,.497)],.018,rubber,raiz,True)
 # Pequenos pontos de desgaste do debrum e pontos de amarração
 for s in (-1,1):
  for y in [-.822,-.801,-.772,1.217,1.244]:
   linha('Desgaste',[(s*.970,y,.385),(s*.963,y+.033,.427)],.0021,'#942935')
  for y in [-1.031,1.437]:
   caixa('Argola da caixa',(s*.548,y,.211),(.088,.084,.017),rubber,b=.006)
   aro('Aro de amarração',(s*.548,y,.225),.03,.005,silver)
 # Proa e lona da caixa de proa
 bloco('Paiol de proa',[(.201,.411,.24,0,-1.331,.13),(.414,.364,.212,0,-1.331,.104),(.429,.346,.202,0,-1.331,.102)],ivory)
 caixa('Assento de proa',(0,-1.334,.459),(.698,.391,.068),rubber,b=.028)
 caixa('Trinco',(0,-1.106,.347),(.115,.045,.051),silver,b=.011)
 # Popa e motor
 caixa('Travessa de popa',(0,1.643,.34),(1.287,.133,.52),navy,b=.028)
 caixa('Proteção da popa',(0,1.639,.604),(1.241,.141,.03),rubber,b=.013)
 bloco('Rabeta',[(-.342,.048,.06,0,1.916,.03),(-.143,.071,.105,0,1.933,.046),(.334,.081,.123,0,1.929,.069),(.491,.131,.152,0,1.923,.07)],dark)
 caixa('Base da rabeta',(0,1.907,-.119),(.205,.288,.037),navy,b=.013)
 caixa('Fixação do motor',(0,1.743,.53),(.334,.221,.253),steel,b=.031)
 bloco('Motor • tampa',[(.439,.159,.147,0,1.87,.049),(.52,.222,.203,0,1.86,.078),(.831,.239,.237,0,1.861,.101),(.967,.205,.201,0,1.841,.091),(.992,.181,.181,0,1.847,.075)],rubber)
 bloco('Motor • faixa',[(.724,.241,.239,0,1.861,.102),(.788,.242,.239,0,1.861,.102)],orange)
 texto('Motor • identificação','40',(0,2.1,.663),.112,'ffe0a2',raiz,(pi/2,0,pi))
 for i in range(3):caixa('Respiro',(0,2.071-i*.008,.868+.027*i),(.262,.029,.011),dark)
 for x in [-.11,.114]:
  linha('Chicote do motor',[(x,1.71,.678),(x*1.15,1.532,.629),(x*1.34,1.489,.365),(x*.5,1.56,.263),(x*.39,1.624,.251)],.011,ink,raiz,True)
 # Boia circular a bombordo
 boia=novo('Boia circular',None,raiz,(-1.026,.58,.327))
 boia.rotation_euler=(pi/2,0,-pi/2)
 aro('Boia • espuma',(0,0,0),.218,.053,orange,boia)
 for i in range(4):
  phi=i*pi/2+.785
  linha('Refletor da boia',[(.218*cos(phi+t*.044),.218*sin(phi+t*.044),0) for t in range(-5,6)],.055,ivory,boia)
  linha('Cinta da boia',[(.236*cos(phi),.236*sin(phi),0),(.298*cos(phi+.785),.298*sin(phi+.785),.012),(.236*cos(phi+pi/2),.236*sin(phi+pi/2),0)],.007,ivory,boia,True)
 for y in [.412,.745]:
  linha('Correia da boia',[(-.91,y,.54),(-1.031,y,.566),(-1.063,y,.479)],.011,rubber,raiz,True)
 # Contatos das alças
 for y in [1.715,-1.025]:
  for s in [-1,1]:
   caixa('Amarra do pontão',(s*.539,y,.264),(.047,.12,.049),rubber,b=.013)
 # Console monobloco, cantos grandes. Instrumentos no lado acessível à piloto.
 bloco('Console • fibra',[(.202,.274,.228,.25,-.28,.061),(.235,.276,.231,.25,-.28,.062),(.865,.238,.194,.25,-.28,.056),(1.024,.294,.243,.25,-.305,.066),(1.204,.305,.217,.25,-.341,.065),(1.335,.278,.138,.25,-.383,.064)],ivory)
 bloco('Console • borracha',[(.203,.281,.239,.25,-.279,.061),(.295,.278,.236,.25,-.28,.061)],navy)
 bloco('Console • faixa',[(.937,.269,.223,.25,-.299,.066),(1.024,.301,.25,.25,-.305,.066)],orange)
 caixa('Número da equipe',(.25,-.529,1.164),(.389,.061,.21),navy,b=.017)
 texto('Identificação do casco','03',(.25,-.564,1.171),.174,'fff0cb',raiz,(pi/2,0,0))
 caixa('Alça do painel',(.25,-.379,1.35),(.571,.291,.036),rubber,b=.016)
 for x in [.033,.467]:
  linha('Pega frontal',[(x,-.45,1.347),(x,-.441,1.456),(x,-.41,1.482)],.013,dark,raiz,True)
 linha('Pega frontal • apoio',[(.025,-.41,1.482),(.476,-.41,1.482)],.014,steel)
 # Painel inclinado e mostradores
 painel=novo('Painel',None,raiz,(.25,-.095,1.152));painel.rotation_euler.x=.392
 caixa('Moldura',(0,0,0),(.569,.048,.274),rubber,painel,.022)
 caixa('Injetado',(0,.025,.002),(.533,.011,.231),'31374f',painel,.005)
 for x in [-.181,.178]:
  d=novo('Instrumento',None,painel,(x,.032,.041));d.rotation_euler.x=-pi/2;d.rotation_euler.y=pi
  disco('Aro do instrumento',(0,0,0),.064,.011,silver,d)
  disco('Mostrador',(0,0,.007),.058,.009,'#13192c',d)
  for i in range(14):
   a=(-.179+1.358*i/13)*pi
   linha('Marca',[(r*cos(a),r*sin(a),.013) for r in [.042 if i%2 else .046,.052]],.0017,white if i<10 else honey,d)
  linha('Indicador',[(0,0,.014),(.023 if x<0 else -.028,.031,.014)],.0021,'#ff5532',d)
  disco('Centro',(0,0,.016),.006,.005,orange,d)
 for j in range(3):
  x=-.198+j*.046
  caixa('Tecla',(x,.041,-.067),(.028,.021,.034),['#64d6b8',orange,navy][j],painel,.004)
 # Posição final do volante. O giro do timão local em Z conserva a inclinação.
 hub=novo('Manche • suporte',None,raiz,(.31,-.01,1.17));hub.rotation_euler.x=-1.127
 disco('Eixo do volante',(0,0,-.074),.049,.164,rubber,hub,.006)
 wheel=novo('Timão',None,hub)
 aro('Timão • couro',(0,0,0),.159,.0145,'242334/0e1122',wheel)
 for a in [-.097,pi+.097,pi*.5]:
  raio=caixa('Raio do timão',(.094*cos(a),.094*sin(a),-.011),(.141,.029,.017),silver,wheel,.007)
  raio.rotation_euler.z=a
 disco('Núcleo',(0,0,0),.054,.046,navy,wheel,.009)
 disco('Anel de centro',(0,0,.021),.04,.009,silver,wheel,.003)
 disco('Centro',(0,0,.026),.029,.008,orange2,wheel,.002)
 linha('Marca no volante',[(.159*cos(i*.031),.159*sin(i*.031),0) for i in [150,151,152,153]],.0153,honey,wheel)
 # O número do grupo e o anel de salvamento aparecem pelo lado da proa
 placa=novo('Emblema',None,raiz,(.253,-.488,.646));placa.rotation_euler.x=pi/2
 disco('Distintivo',(0,0,0),.135,.023,navy,placa,.004)
 aro('Anel branco',(0,0,.014),.102,.0085,ivory,placa)
 caixa('Cruz vertical',(0,0,.019),(.042,.131,.012),orange,placa,.003)
 caixa('Cruz horizontal',(0,0,.019),(.131,.042,.012),orange,placa,.003)
 for s in [-1,1]:
  linha('Friso da consola',[(.25+s*.184,-.501,.438),(.25+s*.164,-.486,.81)],.0045,silver)
 # Botão grande tipo cogumelo, com raiz exatamente na superfície de contato
 caixa('Suporte da emergência',(-.05,-.142,1.047),(.278,.185,.105),steel,b=.017)
 disco('Chapa amarela',(-.12,-.105,1.098),.076,.016,'f7b52e',raiz,.004)
 disco('Bucha do botão',(-.12,-.105,1.109),.051,.017,dark,raiz,.003)
 for i in range(4):
  a=i*pi/2+.785
  disco('Parafuso',(-.12+.062*cos(a),-.105+.062*sin(a),1.107),.004,.003,navy)
 alavanca=novo('PARAR • botão vermelho',None,raiz,(-.12,-.105,1.18))
 alavanca['curso_m']=.028;alavanca['altura_livre']=1.18;alavanca['altura_pressionado']=1.152
 alavanca['guia']='Animar Z local de 1,180 a 1,152 m.'
 disco('Pino de contato',(0,0,-.052),.031,.069,'9a162b',alavanca)
 disco('Botão de parada',(0,0,-.017),.066,.034,'f52329/aa112d',alavanca,.012)
 disco('Tampa vermelha',(0,0,-.002),.051,.004,'#ff3432',alavanca,.001)
 linha('Luz na borda',[(.055*cos(i*pi/96),.055*sin(i*pi/96),-.0024) for i in range(98,134)],.0019,'#ffb473',alavanca)
 texto('Sinalização','PARE',(-.091,-.047,1.048),.037,'ffe9b7',raiz,(pi/2,0,pi))
 return raiz,alavanca
