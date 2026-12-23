"""Rostos originais de Farol. Entrada independente para Blender 5.x."""

# Paleta, dimensões crânio/queixo e desvios locais em relação ao estudo Zelva.
# A ordem dos fatores é largura, profundidade, nariz, asa, abertura dos olhos,
# canto dos olhos, arco da sobrancelha, espessura, maxilar e largura labial.
FICHAS={
 'NINA':('bd7550 bc5341 944132 6c3333 7f3236 ab4944 44242a 271925 150f1b 5d3a36 975345',134,101,(1.004,.969,.77,1.16,.895,1.3,4.5,3.,-.04,32)),
 'BENTO':('a95b3e a03d2c 7d3027 5a282b 672930 944232 4c3227 1c1722 100e19 45313b 7e5040',143,116,(1.17,1.097,1.19,1.22,.69,-1.5,-3.,7.,.18,39)),
 'CAIO':('d38b61 c75b47 a54737 773e35 a04c39 be6149 67402c 33202a 211622 6b3836 9a563b',126,88,(1.009,.917,.58,1.02,1.04,-.66,2.45,3.,.08,28)),
 'MARA':('edaa7f e46d5c bc603b 8e4036 a5403c d65a4a 475044 9d4030 5c2530 c15f36 eb9050',135,107,(.972,1.028,1.,.87,.82,3.,5.,3.6,-.05,34)),
}

def criar(id,colecao):
    pal,coroa,queixo,forma=FICHAS[id]
    ID, grupo, pal = id, colecao, pal.split()

    # base
    """Funções geométricas adaptadas do estudo paramétrico de Cortina-V2."""
    import bpy as b, numpy as np, random
    from math import cos,sin,pi,sqrt,exp
    unit=.00072
    larg,prof,ponte,asa,abertura,inclinacao,arco,espessura,mandibula,labio=forma
    tom,rubor,pinta,sombra0,batom,labial,iris,cast,baixo,reflexo,luz=pal
    def world(v):
     v=np.asarray(v,dtype=float)
     x,y,z=np.moveaxis(v,-1,0)
     f=np.clip((-z-38.)/83,0.,1.)
     # Suavização entre o queixo e o lábio inferior.
     y=y-8.2*np.exp(-((z+136.)/21.)**2)*np.clip((y-72.)/41.,0.,1.)
     return np.stack([x*larg*(1+mandibula*f*(2.-f))*unit,-y*prof*unit,z*np.where(z>0,coroa/172000.,queixo/139800.65)],-1)
    def objeto(nome,geo=None,parent=None):
     r=b.data.objects.new(ID+" • "+nome,geo);grupo.objects.link(r);r.parent=parent
     if not geo:r.empty_display_size=.010
     return r
    head=objeto('Orientação')
    ctrl=objeto('Expressão',None,head);ctrl.location=(0,.11,.13)
    def prop(k,val=0,low=0,high=1):
     ctrl[k]=float(val);ctrl.id_properties_ui(k).update(min=float(low),max=float(high))
    for nm,v in [('Pálpebras',0),('Alarme',0),('Tensão',0),('Boca',0),('Cantos',0),('Lágrimas',0),('Contraluz',0)]:prop(nm,v)
    def driver(k,target=ctrl,name=None,attr='value'):
     name=name or k.name;dr=k.driver_add(attr).driver;dr.type='AVERAGE'
     v=dr.variables.new();v.type='SINGLE_PROP';v.name='atua';v.targets[0].id=target;v.targets[0].data_path='["'+name+'"]'
    def rgb(h):
     a=np.array(list(bytes.fromhex(h)),float)/255
     return (*np.where(a<.04045,a/12.92,((a+.055)/1.055)**2.4),1.)
    def mat(nome):
     m=b.data.materials.new(ID+" • "+nome);m.use_nodes=True;m.node_tree.nodes.clear();return m
    def node(m,k,*src):
     tree=m.node_tree;no=tree.nodes.new('ShaderNode'+k)
     no.location=(195*(len(tree.nodes)%8),-230*(len(tree.nodes)//8))
     for i,x in enumerate(src):
      if x is None:continue
      if isinstance(x,b.types.NodeSocket):tree.links.new(x,no.inputs[i])
      else:no.inputs[i].default_value=x
     return no
    def calc(m,op,x,y):
     z=node(m,'Math');z.operation=op
     for i,u in enumerate([x,y]):
      if isinstance(u,b.types.NodeSocket):m.node_tree.links.new(u,z.inputs[i])
      else:z.inputs[i].default_value=u
     return z.outputs[0]
    def mix(m,fac,a,c):return node(m,'MixRGB',fac,a,c).outputs[0]
    def out(m,c):node(m,'OutputMaterial',node(m,'Emission',c).outputs[0])
    def tinta(label,c):
     m=mat(label);m.diffuse_color=rgb(c);out(m,rgb(c));return m
    ink=tinta('Traço • castanho escuro','180d0e');carv=tinta('Traço • carvão','0d0809')
    orelha=tinta('Hélice • pele',tom)
    soft=tinta('Traço • bochecha',sombra0);freck=tinta('Textura • pigmento',pinta)
    black=mat('Contorno em volta do volume')
    outB=node(black,'NewGeometry').outputs['Backfacing']
    shader=node(black,'MixShader',outB,node(black,'BsdfTransparent').outputs[0],node(black,'Emission',rgb('190b0b')).outputs[0])
    node(black,'OutputMaterial',shader.outputs[0])
    def surf(nome,pts,faces,m,par=None,cont=0):
     p=world(np.asarray(pts).reshape(-1,3)).astype('f')
     d=b.data.meshes.new(nome);d.from_pydata(p.tolist(),[],faces);d.update();d.materials.append(m)
     d.polygons.foreach_set('use_smooth',np.ones(len(d.polygons),bool))
     ob=objeto(nome,d,par or head)
     if cont:
      r=d.copy();r.materials.clear();r.materials.append(black);a=np.empty(p.size,np.float32);d.vertices.foreach_get('normal',a)
      r.vertices.foreach_set('co',(p.ravel()+a*cont*unit).astype('f'));r.update()
      line=objeto('Traço externo • '+nome,r,ob);line.hide_select=True;line.display_type='WIRE'
     return ob
    def grade(nome,p,m,par=None,fechar=False,rev=False,cont=0):
     a,c=len(p),len(p[0]);faces=[]
     for j in range(a-1):
      for i in range(c-1+int(fechar)):
       u=j*c+i;v=j*c+(i+1)%c;faces.append([u,v,v+c,u+c])
     if fechar:faces.extend([list(range(c))[::-1],list(range((a-1)*c,a*c))])
     if rev:faces=[q[::-1] for q in faces]
     return surf(nome,p,faces,m,par,cont)
    def chave(ob,k,p):
     if not ob.data.shape_keys:ob.shape_key_add(name='Neutra',from_mix=False)
     sk=ob.shape_key_add(name=k,from_mix=False)
     sk.data.foreach_set('co',world(np.array(p).reshape(-1,3)).astype('f').ravel());driver(sk);return sk
    def bez(a,b,c,d,n=18):
     t=np.linspace(0.,1.,n)[:,None]
     return (1.-t)**3*np.array(a)+3*t*(1.-t)**2*np.array(b)+3*t*t*(1.-t)*np.array(c)+t**3*np.array(d)
    def cinto(pts,r=1,taper=True,seg=7):
     P=np.asarray(pts);v=np.gradient(P,axis=0);v/=np.maximum(.000001,np.linalg.norm(v,axis=1))[:,None]
     u=np.cross(v,np.array([0.,1.,0.]));k=np.linalg.norm(u,axis=1)<.01;u[k]=np.cross(v[k],[1,0,0])
     u/=np.maximum(.00001,np.linalg.norm(u,axis=1))[:,None];w=np.cross(v,u)
     t=np.linspace(0,pi,len(v))
     rs=(.16+.84*np.sin(t)**.43 if taper else np.ones(len(v)))*r
     a=np.arange(seg)[None,:,None]*2*pi/seg
     return P[:,None,:]+rs[:,None,None]*(u[:,None,:]*np.cos(a)+w[:,None,:]*np.sin(a))
    def linha(label,ps,r=.63,m=ink,taper=True,par=None):
     return grade(label,cinto(ps,r,taper),m,par,True,True)
    def inter(table):
     table=np.array(table,float);zz=table[:,0];q=table[:,1:];gap=np.diff(zz)
     sl=np.diff(q,axis=0)/gap[:,None]
     m=np.empty_like(q);m[[0,-1]]=sl[[0,-1]]
     a=sl[:-1];c=sl[1:]
     m[1:-1]=np.where(a*c>0,2*a*c/np.where(a*c>0,a+c,1.),0)
     def fn(z):
      z=np.clip(z,zz[0],zz[-1]);j=np.clip(np.searchsorted(zz,z)-1,0,len(gap)-1)
      h=gap[j][...,None];t=(z-zz[j])[...,None]/h
      return np.moveaxis(q[j]*(1.-t)**2*(1.+2*t)+m[j]*t*(1.-t)**2*h+q[j+1]*t*t*(3.-2*t)+m[j+1]*(t-1.)*t*t*h,-1,0)
     return fn
    def suave(x):
     t=np.clip(x,0.,1.);return t*t*(3-2*t)

    # pele
    # Centro do perfil traçado em F1350, larguras em F000 e F1141. O limite interno do crânio é estimado.

    secoes=inter([
    [-145.5,5,114,110,106],[-144.3,20,122,103,84],[-141,33,130,96,52],[-137,42,132,87,37],[-130,53,133.4,79,17],
    [-116,68,131.5,60,-21],[-104,79,129.5,47,-44],[-90,87,128,32,-68],[-73,94.,126,17,-92],[-57,98,124,10,-106],
    [-32,102,122,4,-122],[-8,102.6,120,3,-138],[20,103,126,2,-143],[47,106,136,-2,-146],
    [63,107,140,-3,-143],[84,106,139,-6,-137],[101,102,136,-10,-126],[119,93,129,-10,-106],
    [139,78,115,-6,-79],[156,55,86,4,-50],[168,27,54,10,-24],[172,3,26,19,16]])
    # Altura, espinha central do perfil e largura do plano nasal.
    nariz=inter([[-70,0,12],[-58,1.8,14],[-51,14.1,13.7],[-45,23.5,14.4],[-39,33.,14.9],[-34,36.3,14.9],[-30,35.5,14.7],[-24,34.5,14.5],[-14,29.7,13.4],[-4,21.5,13],[7,14.4,12],[19,8,15],[35,3,19],[48,0,21]])
    def cornea(x,z):
     return 70.4+np.sqrt(np.maximum(1.,49.1**2-(np.abs(x)-41.1)**2-(z-2.35)**2))
    def borda(x):
     u=(np.abs(x)-50)/23
     w=np.maximum(0.,1.-u*u)**.84
     return 2.2+13.85*w*abertura+inclinacao*u,2.2-13.8*w*abertura+inclinacao*u
    def frente(x,z):
     x=np.abs(x);w,p,d,_=secoes(z)
     t=np.clip(1.-(x/w)**2,0,1)
     centro=d+(p-d)*t**.451
     def g(x0,z0,a,c):return np.exp(-((x-x0)/a)**2-((z-z0)/c)**2)
     # As linhas da órbita e do osso malar definem a projeção quando a cabeça vira.
     r=10.8*g(68,-32,28,29)+6.3*g(72,-61,34,26)+5.3*g(73,13,27,24)
     r+=6.83*g(48,26,29,11)-5.35*g(42,8,23,14)-3.6*g(29,5,16,13)
     r+=5.77*g(14,-53,24,28)+6.87*g(19,-73,30,22)-3.7*g(53,-87,19,23)
     r+=11.14*g(0,-58,16.2,12.4)+8.82*g(0,-70,24,7.85)+8.07*g(0,-85,22,8.45)-1.18*g(0,-78,27,3.4)-1.12*g(0,-99,21,6.6)
     r+=2.33*g(4.7,-61,4.3,7.3)+2.6*g(0,-112,24,18)-1.9*g(0,-59,4,7)
     a,h=nariz(z)
     if ID=='CAIO':a=a+9.1*g(0,-38,19,8)-4.*g(0,-16,18,14)
     if ID=='BENTO':a=a+5.8*g(0,-15,21,13)
     if ID=='NINA':r+=3.7*g(63,-32,30,24)
     r+=ponte*a*np.exp(-(x/(h*asa))**2)+8.13*g(14,-47,6.9,6.)-2.53*g(10,-51,4.7,2.4)
     r+=3.21*g(72,1,17,24)+2.51*g(54,-9,28,14)
     v=centro+r*suave(t/.43)
     u,l=borda(x)
     sep=np.hypot(np.maximum(0.,np.abs(x-50)-23),np.maximum(0.,np.maximum(z-u,l-z)))
     orb=cornea(x,z)+np.interp(sep,[0.,2.,4.,10.],[-2.05,-.6,1.,1.3])
     return v+(orb-v)*(1.-suave((sep-1.8)/9.9))
    def pontos(x,z,dist=.65):
     return np.stack(np.broadcast_arrays(x,frente(x,z)+dist,z),-1)
    def arco2(p,d=.85):
     p=np.asarray(p);return pontos(p[...,0],p[...,1],d)
    z=np.linspace(-145.5,172,177);theta=np.arange(234)*2*pi/234
    h,a=np.meshgrid(z,theta,indexing='ij')
    w,_,e,k=secoes(h);xx=w*np.sin(a);dd=np.where(np.cos(a)>=0.,frente(xx,h),e+(e-k)*np.cos(a))
    pele=mat('Pele • grão, sombra e pigmento');pele.diffuse_color=rgb(tom)
    attr=node(pele,'Attribute');attr.attribute_name='Mancha'
    tc=node(pele,'TexCoord').outputs['Object']
    def grao(t):
     no=node(pele,'TexNoise',tc);no.inputs['Scale'].default_value=t;no.inputs['Detail'].default_value=1.3
     return no.outputs['Fac']
    g1=grao(834);g2=grao(274)
    def op(s,x,y):return calc(pele,s,x,y)
    u=op('SUBTRACT',op('ADD',op('MULTIPLY',g1,1.24),op('MULTIPLY',g2,1.01)),.56)
    alpha=op('MULTIPLY',attr.outputs['Fac'],u)
    pig=mix(pele,alpha,rgb(tom),rgb(rubor))
    pig=mix(pele,op('MULTIPLY',attr.outputs['Fac'],op('GREATER_THAN',g1,.63)),pig,rgb(pinta))
    # Sombra em duas faixas.
    norm=node(pele,'NewGeometry').outputs['Normal']
    dv=node(pele,'VectorMath',norm,(.62,-.48,.62));dv.operation='DOT_PRODUCT'
    back=node(pele,'Value');back.outputs[0].default_value=0.;driver(back.outputs[0],name='Contraluz',attr='default_value')
    sombra=op('LESS_THAN',dv.outputs[1],op('ADD',-.202,op('MULTIPLY',back.outputs[0],.86)))
    canal=node(pele,'Attribute');canal.attribute_name='Poente'
    baixa=op('LESS_THAN',dv.outputs[1],-.83)
    limiar=op('GREATER_THAN',canal.outputs['Fac'],op('SUBTRACT',1.16,op('MULTIPLY',back.outputs[0],.71)))
    nivel=op('MAXIMUM',op('MULTIPLY',baixa,.17),op('MULTIPLY',limiar,.81))
    pig=mix(pele,nivel,pig,rgb(sombra0))
    softpart=op('MULTIPLY',op('SUBTRACT',.08,dv.outputs[1]),2.7);softpart.node.use_clamp=True
    pig=mix(pele,op('MULTIPLY',softpart,.32),pig,rgb(sombra0))
    out(pele,pig)
    def apoio_do_queixo(x,d,z):
     # Curva sob a sínfise e transição para os ramos da mandíbula.
     t=suave((-z-100.)/41.)
     return (4.54+8.24*suave((128.-d)/59.)+1.17*suave((np.abs(x)-20.)/53.))*t
    altura=h+apoio_do_queixo(xx,dd,h)
    projecao=dd+3.09*suave((-h-99.)/33.)*suave((dd-89.)/36.)+3.1*np.exp(-((h+122.)/13.6)**2-((np.abs(xx)-39.)/24.)**2)*suave((dd-71.)/40.)
    face=grade('Superfície facial',np.stack([xx,projecao,altura],-1),pele,fechar=True,cont=1.73)
    def zona(x0,d0,z0,s,l,t):
     return np.exp(-((np.abs(xx)-x0)/s)**2-((dd-d0)/l)**2-((h-z0)/t)**2)
    mancha=np.minimum(1.,1.39*zona(59,109,-40,27.5,32,22)+.67*zona(0,146,-33,17,32,30))
    lado=suave((118-dd+8.*np.sin(h/45.)+8.)/30.)
    face.data.attributes.new('Poente','FLOAT','POINT').data.foreach_set('value',lado.astype('f').ravel())
    face.data.attributes.new('Mancha','FLOAT','POINT').data.foreach_set('value',mancha.astype('f').ravel())
    # A mandíbula desce com a boca. As variantes de expressão conservam a origem e as têmporas.
    queda=suave((-h-61)/76.)*suave((dd+75)/160.)
    jf=np.stack([xx*(1.-.048*queda),dd-1.7*queda,h-9.1*queda],-1)
    for fobj in [face,*list(face.children)]:
     deltas=jf-np.stack([xx,dd,h],-1)
     chave(fobj,'Boca',np.stack([xx,projecao,altura],-1)+deltas)
     if fobj!=face:
      # Manter a pequena folga da casca durante a abertura do maxilar.
      co=np.empty(xx.size*3,'f');fobj.data.vertices.foreach_get('co',co)
      desloc=co-world(np.stack([xx,projecao,altura],-1)).astype('f').ravel()
      key=fobj.data.shape_keys.key_blocks['Boca']
      key.data.foreach_get('co',co);key.data.foreach_set('co',co+desloc)

    # expressao
    # Cada íris usa o centro de um controle no espaço 3D. A cor é recortada pela abertura do olho.
    irisctl=[]
    prop('Olhar X',0,-1,1);prop('Olhar Z',0,-1,1)
    prop('Aperto',0)
    prop('Desânimo',0)
    castanho=tinta("Sobrancelha • base",baixo)
    def olho(s):
     vazio=objeto('Fixação da íris '+('D' if s<0 else 'E'),None,head);irisctl.append(vazio)
     vazio.location=world([s*49,119,1.85])
     for n,nome,delta in ((0,'Olhar X',.0081*larg),(2,'Olhar Z',.0058*abertura)):
      dr=vazio.driver_add('location',n).driver;dr.type='SCRIPTED'
      v=dr.variables.new();v.type='SINGLE_PROP';v.name='g';v.targets[0].id=ctrl;v.targets[0].data_path='["'+nome+'"]'
      dr.expression=f'{vazio.location[n]}+g*{delta}'
     m=mat('Olho • íris e pupila');m.diffuse_color=rgb('ede0e1')
     tex=node(m,'TexCoord');tex.object=vazio
     V=node(m,'VectorMath',tex.outputs['Object'],(1.,.035,1.));V.operation='MULTIPLY'
     mag=node(m,'VectorMath',V.outputs[0]);mag.operation='LENGTH'
     def limite(k):return calc(m,'LESS_THAN',mag.outputs[1],unit*k*abertura**.43)
     cor=mix(m,limite(11.9),rgb('ffeee2'),rgb('281a11'))
     cor=mix(m,limite(10.74),cor,rgb(iris))
     cor=mix(m,limite(5.26),cor,rgb('20140c'))
     dot=node(m,'VectorMath',V.outputs[0],(-unit*3,0.,unit*3.5));dot.operation='DISTANCE'
     cor=mix(m,calc(m,'LESS_THAN',dot.outputs[1],unit*1.92),cor,rgb('ffedbb'))
     out(m,cor)
     ts=np.linspace(-1,1,55);x=s*(50+ts*23.)
     def fim(k):
      a,b=borda(x)
      v=1.-ts*ts
      if k=='Pálpebras':
       a=b+v*.35
      if k=='Aperto':
       b=b-2.1+22.91*v+2.9*ts;a=b+.18*v
      if k=='Desânimo':
       a=a+1.16*v-2.21*ts;b=b-.33*v-2.1*ts
      if k=='Alarme':
       a=a+6.51*v;b=b-4.68*v
      if k=='Cantos':
       b+=v*(4.4+1.84*ts);a+=v*(1.1+1.91*ts)
      return a,b
     def globo(k):
      u,v=fim(k);z=v+(u-v)*np.linspace(0.,1.,19)[:,None]
      return np.stack(np.broadcast_arrays(x,cornea(x,z),z),-1)
     def lamina(k,top=True):
      a,b=fim(k)
      u,l=fim(0)
      q=(np.linspace(0,1,21 if top else 7)**1.2)[:,None]
      y= (a+(u+11.-a)*q) if top else b+(l-10-b)*q
      d=np.maximum(cornea(x,y)+.42,frente(x,y)+.45)
      d+=.59*np.sin(pi*q)
      return np.stack(np.broadcast_arrays(x,d,y),-1)
     def anim(label,fn,m,rev=False):
      ob=grade(label,fn(0),m,rev=rev)
      for k in ('Pálpebras','Alarme','Aperto','Desânimo','Cantos'):
       sk=chave(ob,k,fn(k))
       # Apertar fecha os olhos por conta própria. Alarme não atravessa a pálpebra fechada.
       if k!='Aperto':
        dr=sk.driver_add('value').driver;dr.type='SCRIPTED'
        for nome,alvo in [('p','Pálpebras'),('a','Aperto')]:
         v=dr.variables.new();v.type='SINGLE_PROP';v.name=nome;v.targets[0].id=ctrl;v.targets[0].data_path='["'+alvo+'"]'
        dr.expression='atua*(1-a)' if k=='Pálpebras' else 'atua*(1-a)*(1-p)'
      return ob
     sombra=tinta('Pálpebra • pêssego',tom)
     anim('Superfície do olho',globo,m,s<0)
     anim('Pálpebra superior',lamina,sombra,s<0)
     anim('Rebordo inferior',lambda k:lamina(k,False),sombra,s>0)
     def line(k):
      p=lamina(k)[0].copy();p[:,1]+=1.19
      return cinto(p,1.46 if ID in ('BENTO','CAIO') else 1.98)
     anim('Pálpebra • traço superior',line,ink)
     def vinco(k):
      p=lamina(k)[-11 if k!='Pálpebras' else 10,2:-2].copy()
      p[:,1]+=1.33
      if k in ('Pálpebras','Aperto'):
       p=lamina(k)[0,2:-2].copy();p[:,2]+=4.92;p[:,1]=np.maximum(frente(p[:,0],p[:,2]),cornea(p[:,0],p[:,2]))+1.81
      if k=='Desânimo':
       p=lamina(0)[-11,2:-2].copy();p[:,1]+=1.33;p[:,2]+=lamina(k)[0,2:-2,2]-lamina(0)[0,2:-2,2]
      if k=='Alarme':p[:,2]+=1.76;p[:,1]+=1.21
      return cinto(p,.615)
     anim('Pálpebra • vinco',vinco,ink)
     # Cílios curtos e falha de tinta no meio da pálpebra inferior.
     for t in ([-.7,-.17,.58] if ID in ('BENTO','CAIO') else [-.76,-.45,-.12,.24,.51,.74,.91]):
      def cilio(k):
       p=lamina(k,False)[0,round(27+27*t)]
       u=np.linspace(0,1.,8);a=p[0]+s*(4*t+.18)*u;z=p[2]-(.26 if k=='Aperto' else 4.42)*u
       return cinto(np.stack((a,np.maximum(frente(a,z),cornea(a,z))+1.53,z),-1),.629)
      anim('Cílio',cilio,ink)
     brilho=tinta('Lágrima • traço','fff7ff')
     for j in (-1,1):
      def chuva(k):
       u=np.linspace(-1.,1.,28);a=s*(48.+u*10.36)
       z=-9.2+j*2.98*np.sqrt(1.-u*u)-.77*u
       return cinto(np.stack((a,np.maximum(frente(a,z),cornea(a,z))+1.89,z),-1),.642)
      el=grade('Luz na pálpebra',chuva(0),brilho)
      def liga(o,tag):
       dr=o.driver_add(tag).driver;dr.type='SCRIPTED'
       v=dr.variables.new();v.type='SINGLE_PROP';v.name='v';v.targets[0].id=ctrl;v.targets[0].data_path='["Lágrimas"]';dr.expression='v < 0.5'
      liga(el,'hide_render');liga(el,'hide_viewport')
     # Sobrancelhas riscadas uma a uma, com tensão e assimetria independentes da pálpebra.
     ger=random.Random(464+s)
     for i in range(1):
      a=s*(15+63*np.linspace(0.,1.,32))
      def forma_fina(k):
       t=(np.abs(a)-15)/63
       z=33.+arco*np.sin(t*3.9)-.5*t+(2.-s) * t
       if k=='Tensão':z+=7.68-10.66*t-1.26*s+1.15*np.sin(4.*pi*t)
       if k=='Desânimo':z+=3.61-6.66*t
       if k=='Aperto':z+=-8.+16.7*t
       if k=='Alarme':z+=11.-2*t
       return cinto(pontos(a,z+espessura*.6,1.08),espessura*(1.-.46*t))
      ob=grade('Traço da sobrancelha',forma_fina(0),castanho)
      for k in ('Tensão','Alarme','Desânimo','Aperto'):chave(ob,k,forma_fina(k))
     for j in range(19):
      t=(j+.23+ger.uniform(-.29,.29))/19
      a=15.+61*t;w=ger.uniform(2.0,6.);length=ger.uniform(1.,3.)+1.48*espessura-1.24*t
      def fio(k):
       z=32.3+arco*sin(3.9*t)-.5*t+(2.-s)*t
       if k=='Tensão':z+=7.68-10.66*t-1.26*s+1.15*np.sin(4.*pi*t)
       if k=='Desânimo':z+=3.61-6.66*t
       if k=='Aperto':z+=-8.+16.7*t
       if k=='Alarme':z+=11.-2*t
       q=bez([s*(a-1.81),z-1.15],[s*(a-.11),z+1],[s*(a+w-1),z+length*.66],[s*(a+w),z+length],7)
       return cinto(arco2(q,1.68),.7)
      ob=grade('Sobrancelha • pelos',fio(0),ink)
      for k in ('Tensão','Alarme','Desânimo','Aperto'):chave(ob,k,fio(k))
     q=arco2(bez((s*7,57),(s*3,52),(s*4,46),(s*11,41),16))
     ob=linha('Glabela',q,.81)
     driver0=ob.driver_add('hide_render').driver;driver0.type='SCRIPTED'
     v=driver0.variables.new();v.name='v';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path='["Tensão"]';driver0.expression='v<0.35'
    for s in [-1,1]:olho(s)
    # Dois traços distintos para as duas orientações do rosto.
    prop('Traço nasal',-1,-1,1)
    for s in (-1,1):
     narizL=np.vstack([bez([s*6,20],[s*2,12],[s*1.9,7],[s*3,-2],13),bez([s*3,-2],[s*4.92,-14],[s*13.1,-29],[s*10.3,-39],20)[1:],bez([s*10.3,-39],[s*9,-44],[s*4,-46],[s*2,-51],10)[1:]])
     for tag,a,rad in [('Nariz • linha lateral',narizL,.84),('Asa do nariz',bez([-s*5,-47],[-s*8,-46.3],[-s*11,-46.8],[-s*14,-49]),.87)]:
      o=linha(tag,arco2(a,1.88),rad)
      for campo in ['hide_viewport','hide_render']:
       d=o.driver_add(campo).driver;d.type='SCRIPTED';v=d.variables.new();v.name='side';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path='["Traço nasal"]'
       d.expression='side > -0.5' if s==-1 else 'side < 0.5'
     for j in range(3):
      x=s*(47+13.7*j);z=-40.-j
      a=bez((x-5.6,z-11.+j),(x-1,z-4),(x+3,z+4),(x+7,z+12.5-j))
      linha('Hachura do rosto',arco2(a,1.23),.68,soft)
    R=random.Random(143)
    sinais={'NINA':[(-61,-22),(19,-65)],'BENTO':[(25,73)],'CAIO':[(s*R.uniform(15,72),R.uniform(-42,-23)) for s in [-1,1] for i in range(20)],'MARA':[(63,-28),(-35,69)]}
    for x,z in sinais[ID]:
     a=np.linspace(0.,pi*2,12,endpoint=False)
     r=R.uniform(.74,1.94);surf("Sinal do rosto",pontos(x+r*np.cos(a),z+r*.92*np.sin(a)),[tuple(range(12))],soft)
    # Lábios e uma boca com interior paramétrico.
    up=tinta('Lábios • superior',batom);lo=tinta('Lábios • inferior',labial);dente=tinta('Dentes','f6e2dd')
    cav=tinta('Interior da boca','130d14');lingua=tinta('Língua','b55a46')
    xt=np.linspace(-1.,1.,65);lx=labio*xt;curv=np.maximum(0.,1-xt**2)**.71
    def boca(k):
     linha0=-77.2+.83*xt-1.24*xt**2
     if k=='Cantos':linha0+=-3.1*curv+8.6*xt*xt+.97
     if k=='Alarme':linha0-=2.*xt*xt
     a=linha0+(16.85*np.maximum(0.,1.-xt**4)**.56-11.8*xt**6)*(k=='Boca')
     b0=linha0-.64*curv-(16.71-4.91*xt**2)*(k=='Boca')
     return a,b0
    def comp(nome,fn,material):
     ob=grade(nome,fn(0),material)
     for k in ('Boca','Cantos','Alarme'):chave(ob,k,fn(k))
     return ob
    def faixa(k,tag):
     a,b0=boca(k);t=np.linspace(0,1,14)[:,None]
     if tag=='alto':z=a+t*curv*((6.6 if ID in ("CAIO","BENTO") else 9.12)+1.37*np.sin(np.abs(xt)*6.2))
     if tag=='baixo':z=b0-t*curv*(7.7 if ID in ("CAIO","BENTO") else 11.4)
     if tag=='dentro':z=b0+t*(a-b0)
     if tag=='dentes':z=a-(a-b0)*t*.227*curv
     if tag=='lingua':z=b0+(a-b0)*t*.24*curv*(.82+.43*np.sin(np.abs(xt)*5.4))
     # O centro avança mais que os cantos.
     u={'alto':2.4,'baixo':2.33,'dentro':2.2,'dentes':2.98,'lingua':2.73}[tag]
     return pontos(lx*(.879 if k=='Boca' else 1.),z,u+(.9*np.sin(t*pi) if tag in ('alto','baixo') else 0.))
    for nome,tag,mat0 in [('Lábio superior','alto',up),('Lábio inferior','baixo',lo),('Fenda','dentro',cav),('Dentes','dentes',dente),('Língua','lingua',lingua)]:
     comp(nome,lambda k:faixa(k,tag),mat0)
    comp('Contorno da boca',lambda k:cinto(pontos(lx*(.879 if k=='Boca' else 1.),boca(k)[0],3.38),.85,False),ink)
    comp('Sombra sob o lábio',lambda k:cinto(pontos(xt*8.54,-95.5-19*(k=='Boca')+.34*xt**2,.85),.69,False),ink)
    for s in [-1,1]:
     # Concha da orelha orientada para a têmpora. A margem externa tem luz e perfil próprios.
     def pos(x,z,d):
      return [s*(99.+(.83 if ID=='CAIO' else .68)*x+.32*d),32.5-.77*x+d,z-29.+.24*x]
     q=np.array([[-9,-16],[-10,6],[1,17],[12,26],[23,33],[34,31],[42,21],[41,5],[35,-12],[29,-19],[16,-30],[1,-26]])
     shapes=[]
     for i in range(len(q)):
      a,b1,c,d=[q[k%len(q)] for k in (i-1,i,i+1,i+2)]
      for t in np.arange(5)/5.:shapes.append(b1+.5*t*(c-a+t*(2*a-5*b1+4*c-d+t*(-a+3*b1-3*c+d))))
     rows=[[pos(13+(x-13)*f,z*f,y) for x,z in shapes] for f,y in [(.02,-7),(.6,-5),(.92,-3),(1.,1),(.94,4),(.77,7),(.63,7),(.47,3.82),(.15,3),(.01,4)]]
     grade('Pavilhão',rows,orelha,fechar=True,rev=s>0,cont=1.37)
     for c in [[(2,2),(14,15),(34,20),(33,10)],[(24,14),(23,11),(25,7),(25,5)],[(10,16),(22,6),(32,-7),(9,-14)],[(10,9),(-1,3),(10,-3),(12,-4)],[(4,11),(3,3),(14,-10),(12,-26)],[(14,13),(12,7),(8,2),(6,-2)]]:
      linha('Hélice • linha',[pos(x,z,8.36) for x,z in bez(*c)],1.18)

    # cabelo
    """Cortes originais. Calota de implantação, massas secundárias, cachos e fios."""
    R=random.Random(3144)
    def cel(nome,frontal,sombra,realce):
     m=mat(nome);m.diffuse_color=rgb(frontal)
     n=node(m,'NewGeometry').outputs['Normal']
     v=node(m,'VectorMath',n,(-.41,-.2,.89));v.operation='DOT_PRODUCT'
     p=mix(m,calc(m,'LESS_THAN',v.outputs[1],-.088),rgb(frontal),rgb(sombra))
     p=mix(m,calc(m,'GREATER_THAN',v.outputs[1],.66),p,rgb(realce));out(m,p)
     return m
    fios=cel('Cabelo • massas',cast,baixo,reflexo)
    meio=tinta('Mechas • sombra',baixo);claro=tinta('Mechas • brilho',luz)
    chao=tinta('Mechas • corpo',cast);plano=tinta('Mechas • plano de luz',reflexo)
    def bolha(nome,c,raio,m=fios,cont=1.4,v=16,dy=0,dx=0):
     a,u=np.meshgrid(np.arange(v*2)*pi/v,np.linspace(-1.562,1.562,v))
     x,y,z=raio
     X=x*np.cos(u)*np.sin(a);Y=y*np.cos(u)*np.cos(a);Z=z*np.sin(u)
     P=np.stack([X+dy*Z,Y+dx*Z,Z],-1)+np.array(c)
     return grade(nome,P,m,fechar=True,cont=cont)
    def mecha(p,r,m=fios,cont=1.32,taper=True,titulo="Mecha"):
     return grade(titulo,cinto(p,r,taper,11),m,fechar=True,rev=True,cont=cont)
    def cota_cabelo(a,z,folga=0):
     # Os raios seguem as secções reais da cabeça. A folga evita que o couro
     # cabeludo atravesse as têmporas e que os fios flutuem atrás das orelhas.
     w,d,c,k=secoes(np.minimum(163.,z*.907))
     X=(w*1.08+folga)*np.sin(a)
     Y=c+np.where(np.cos(a)>0,(d-c)*1.095+folga,(c-k)*1.078+folga)*np.cos(a)
     f=1.-np.sqrt(np.clip((189.-z)/9.3,0.,1.))
     return np.stack([X*(1-f),Y*(1-f),z],-1)
    def coste(a,t,folga=0):
     B={'MARA':111,'NINA':88,'CAIO':72,'BENTO':104}[ID]
     e=B-47*np.sin(a)**2-123*(1-np.cos(a))*.5-6*np.sin(4*a)-5*np.sin(11*a)
     e-=({'BENTO':44,'MARA':39,'CAIO':9,'NINA':18}[ID])*np.exp(-((abs(a)-1.11)/.147)**2)
     e-=39*np.exp(-((abs(a)-2.65)/.81)**2)
     return cota_cabelo(a,189.-(189.-e)*(1-np.cos(t*1.571)),folga)
    a,t=np.meshgrid(np.linspace(-pi,pi,144,endpoint=False),np.r_[.001,np.linspace(.044,1,35),1.003,1.008])
    m=coste(a,t);m[-2:]*=np.array([.94,.69])[:,None,None]
    grade('Implantação',m,fios,fechar=True,rev=True,cont=1.5)
    for j in range(95):
     a=R.uniform(-pi,pi)
     t=np.linspace(R.uniform(.3,.81),R.uniform(.951,1.006),24)
     q=coste(a+1.26*(1-t)**2+.06*np.sin(7*t+1.5*j)*(1-t),t,1.03)
     linha('Risco de pente',q,R.uniform(.43,1.32),R.choice([ink,meio,meio,plano,claro]))
    # Feixes curtos em torno das áreas iluminadas, com interrupções entre os fios.
    Risc=random.Random(913)
    for trecho in (-2.74,-2.08,-1.62,-.86,.66,1.62,2.23):
     for j in range(11):
      v=trecho+j*.034+Risc.uniform(-.006,.012)
      t=np.linspace(Risc.uniform(.52,.58),Risc.uniform(.63,.84),11)
      a=v+1.15*(1.-t)**2
      linha('Fio de luz',coste(a,t,1.4),Risc.uniform(.64,1.99),Risc.choice([plano,plano,meio,ink,claro]))
    def cacho(c,r,volta=0):
     x,y,z=c
     bolha('Cacho • núcleo',c,(r,r*.93,r*1.07),fios,1.0,11)
     # Fita de contorno de cada anel enrolada sobre a superfície exterior.
     u=np.linspace(-1.31,3.78,23)+volta
     for w,mat0 in ((.77,ink),(.92,plano)):
      P=np.stack([x+r*w*np.cos(u),y+r*(sqrt(1-w*w)+.05)*np.ones_like(u),z+r*1.07*w*np.sin(u)],-1)
      linha('Anel de tinta',P,r*.055,mat0)
    def fio_solto(s,p,r=2.1):
     q=np.vstack([bez(*p[j:j+4],13)[:-1] for j in range(0,len(p)-3,3)])
     q[:,0]*=s
     linha('Fio solto',q,r,meio)
    if ID=='NINA':
     # Massa elevada junto à nuca e contorno quebrado nos dois eixos.
     bolha('Puff alto • centro',(-8,-54,163),(113,108,83),fios,1.35,27,dy=-.08)
     for z,count,r in [(133,15,30),(177,16,34),(215,11,30),(231,6,28)]:
      for j in range(count):
       v=(j+.31*R.random())*2*pi/count
       w=(96 if z<=177 else 72 if z==215 else 43)*R.uniform(.91,1.1)
       cacho((-9+w*sin(v),-54+w*cos(v),z+R.uniform(-9,8)),r*R.uniform(.8,1.26),v)
     faixa=cel('Faixa • coral','ed504d','9e2742','ff8366')
     a,t=np.meshgrid(np.linspace(-pi,pi,122,endpoint=False),np.linspace(0,2*pi,18))
     v=95+15*np.sin(t)-5*np.sin(a+.8)-52*(1-np.cos(a))
     W=1.016+.036*np.cos(t)
     q=cota_cabelo(a,v,5.1+4.6*np.cos(t))
     # Enrolado na diagonal, com borda superior de luz.
     grade('Faixa de tecido',q,faixa,rev=False,cont=1.25)
     for i in (2,15):
      linha('Costura da faixa',q[i]*1.009,1.24,claro if i==10 else ink,False)
     for s in (-1,1):
      for i in range(4):
       cacho((s*(93+5*i),84-i*11,51-i*11),14+R.random()*5,s*i)
      fio_solto(s,[(91,108,71),(118,99,58),(70,111,35),(87,104,14),(105,98,-8),(66,102,-1),(91,81,-27)],3.1)
      bolha('Brinco',(s*106,33,-49),(6,6,6),cel('Ouro','eca34b','a54126','ffde7c'),1.07,12)
    elif ID=='CAIO':
     for z,n,w in [(75,18,117),(119,17,112),(149,13,83),(173,8,49)]:
      for j in range(n):
       a=(j+R.uniform(-.11,.21))*2*pi/n
       X=w*.92*sin(a);Y=w*1.25*cos(a)
       Z=z-34*(1-cos(a))*(1.04 if z<88 else .46)
       cacho((X,Y,Z+R.uniform(-12,11)),R.uniform(21.,33.5),a)
     for i in range(6):
      u=i*15
      cacho((u-38,151.-u*.177,85.-u*.124),19+i*1.3,.4*i)
     for s in (-1,1):
      fio_solto(s,[(38,143,92),(49,168,75),(17,150,52),(31,152,45),(49,158,34),(55,146,60),(44,151,56)],3)
    elif ID=='MARA':
     # Mechas separadas por uma risca à esquerda do rosto.
     for s in (-1,1):
      for i in range(10):
       t=i/9
       P=bez([-21,123-39*t,136+28*t],[s*38,193-35*t,74+97*t],[s*141,85-88*t,116+19*t],[s*87,19-69*t,-2.+32*t],36)
       mecha(P,16.7-1.7*t,fios,.82)
       for k in (-1,1):
        ligne=P+np.array([0,11.,k*3])
        ligne[:,1]+=4*np.sin(np.linspace(0,pi,len(P)))
        linha('Reflexo',ligne,.93,claro if k==1 else meio)
      fio_solto(s,[(88,103,115),(117,112,48),(78,91,21),(97,77,-8),(112,67,-22),(91,78,-39),(95,59,-46)],3.45)
      fio_solto(s,[(82,110,115),(105,123,78),(109,80,54),(92,84,16)],.81)
      bolha('Ponto de luz',(s*108,30,-50),(4,5,5),tinta('Prata','ffdfc2'),1.,11)
     # Três mechas alternadas e ponta amarrada.
     for j in range(8):
      z=50-j*22
      s=(-1)**j
      x=37+j*11
      r=34-j*1.6
      bolha('Trança',(x+s*r*.43,-139+4*j,z),(r,r,1.32*r),fios,1.48,16,dy=-s*.6)
     bolha('Laço',(116,-109,-118),(19,24,12),meio)
     bolha('Ponta da trança',(121,-102,-137),(18,21,27),fios,1.,16,dy=-.14,dx=-.51)
    else:
     # Cabelo recuado, quiff lateral e costeletas.
     for i in range(17):
      t=i/16
      P=bez([-88+75*t,71-25*t,74+90*t],[-58+82*t,162-76*t,139+47*t],[32+65*t,152-113*t,129+10*t],[95+7*t,55-88*t,53+13*t],39)
      mecha(P,23.-3.*t,fios,1.1)
      linha('Reflexo do topete',P+np.array([0,16,10]),1.6,plano)
     for s in (-1,1):
      for j in range(6):
       Q=bez([94*s,57-j*7,82],[113*s,76-j*8,59],[113*s,19-j*7,33],[98*s,34-j*5,-17],26)
       mecha(Q,11.-.5*j,meio,1.)
      for j in range(3):
       linha('Pé de galinha',arco2(bez((s*48,-17-j*3),(s*56,-21-j*3),(s*62,-19-j*3),(s*76,-11-j*4)),1.4),.63,soft)
     # Barba desenhada sobre uma segunda pele, segue a abertura da mandíbula.
     a,t=np.meshgrid(np.linspace(-1.43,1.43,117),np.linspace(0,1,29))
     lim=np.interp(abs(a),[0,.13,.29,.43,.63,.97,1.28,1.43],[-99,-104,-104,-91,-71,-54,-1,14])
     H=-145.28+(lim+145.28)*t
     w,*_=secoes(H)
     X=w*np.sin(a);D=frente(X,H)
     Z=H+apoio_do_queixo(X,D,H)
     Y=D+3.09*suave((-H-99.)/33.)*suave((D-89.)/36.)+3.1*np.exp(-((H+122.)/13.6)**2-((np.abs(X)-39.)/24.)**2)*suave((D-71.)/40.)
     def barb(p):
      x,y,z=np.moveaxis(p,-1,0)
      f=suave((-z-61)/76.)*suave((y+75)/160.)
      return np.stack([x*(1.-.048*f),y-1.7*f,z-9.1*f],-1)
     P=np.stack([X*1.055,Y+7,Z-4],-1)
     ob=grade('Barba curta',P,fios);chave(ob,'Boca',barb(P))
     for i in range(65):
      k=R.randrange(117);j=R.randrange(10,28)
      p=P[j-4:j+2,k]*np.array([1.012,1.012,1.006])
      ob=linha('Pelos da barba',p,.85,R.choice([ink,plano,meio]));chave(ob,'Boca',cinto(barb(p),.85))
     for s in (-1,1):
      for j in range(4):
       p=arco2(bez([0,-60-j*2],[s*17,-54-j*3],[s*37,-59-j*3],[s*46,-81-j*3],31),3.7)
       ob=mecha(p,5.-j*.34,meio,0)
       moved=p.copy();moved[:,2]+=12*np.linspace(1,0,31)
       chave(ob,'Boca',cinto(moved,5.-j*.34,True,11))
       moved=p.copy();moved[:,2]+=10*np.linspace(0,1,31)**1.7
       chave(ob,'Cantos',cinto(moved,5.-j*.34,True,11))
    return head, ctrl
