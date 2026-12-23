"""Farol · anatomia das mãos.

Em escala 1, as distâncias são milímetros de escultura e metros de cena.
O eixo D sai pelo dorso, o eixo S vai do indicador ao mínimo e L desce.
Todos os pontos de pele, unha e tinta são ponderados pelo mesmo esqueleto.
"""
import math
from math import pi, sin, cos, radians, exp
import bpy
from mathutils import Vector, Quaternion

# nome, posição radial/dorsal, altura do nó, comprimentos, raio, desvio.
_DIG = [
 ('index', 1.1,-27.5, 93.,(41.,24.,18.),10.05, -3.4),
 ('middle',2.4, -8.5, 95.,(44.,26.,18.),10.28, -.8),
 ('ring',1.3, 9.6, 92.,(40.,25.,18.),9.63, 2.1),
 ('pinky',-1.6,26.9,84.,(34.,19.,16.),8.42, 6.3),
]
_TH=[(-5.,-16.,20.),(-14.,-41.,54.),(-20.,-55.,78.),(-22.,-68.,98.)]
def _rad(lado):
    if lado not in ('L','R'):
        raise ValueError('L ou R')
    return 1 if lado=='L' else -1
def _matriz(lado):
    s=_rad(lado)
    return lambda d,y,t: Vector((s*d,y,-t))
def _nom(nome,i,lado):return f'{nome}.{i+1:02d}.{lado}'
def _art(lado):
    v=_matriz(lado)
    res={}
    for name,d,y,l,ll,_,dx in _DIG:
        res[name]=[v(d,y+k*dx/sum(ll),l+k) for k in [0,ll[0],ll[0]+ll[1],sum(ll)]]
    res['thumb']=[v(*p) for p in _TH]
    return res
def ossos(arm,lado,punho,escala):
    """Em modo Edit. O braço deve terminar na origem do punho."""
    bb=arm.data.edit_bones
    origem=Vector(punho);mm=float(escala)*.001
    def bone(n,a,b,par,conect):
        if bb.get(n):raise ValueError('Osso duplicado '+n)
        o=bb.new(n);o.parent=par
        o.head=origem+a*mm;o.tail=origem+b*mm
        if conect and (par.tail-o.head).length<.00002:o.use_connect=True
        o.align_roll(Vector((1,0,0)))
        o.head_radius=.005*escala;o.tail_radius=.004*escala
        o.use_deform=True
        return o
    wrist=bone('hand.'+lado,Vector((0,0,0)),Vector((0,0,-88.)),bb['forearm.'+lado],True)
    for dig,pts in _art(lado).items():
        prev=wrist
        for j in range(3):
            prev=bone(_nom(dig,j,lado),pts[j],pts[j+1],prev,j>0)
    return wrist

# Flexão de cada junta móvel. O quinto conjunto define a oposição do polegar.
_SHAPES={
 'aberta':([(-4,5,2),(-6,4,1),(-3,5,2),(0,8,4)],[12,4,-4,-12],
           [(-11,-33,26),(-5,-20,22),(1,-16,19)]),
 'relaxada':([(10,13,8),(12,17,11),(14,22,13),(17,25,17)],[1,0,0,-1],
           [(-11,-24,35),(-4,-10,23),(2,-4,23)]),
 'pegar':([(54,54,29),(54,58,31),(56,62,35),(58,67,39)],[1.,0.,0.,-.5],
           [(-33,-15,25),(-18,2,19),(-3,16,21)]),
 'punho':([(79,95,55),(80,96,57),(81,96,58),(83,99,59)],[0,0,0,0],
           [(-32,-15,26),(-21,9,21),(1,20,15)]),
 'bater':([(45,86,45),(47,91,47),(49,93,55),(56,93,58)],[0,0,0,0],
           [(-30,-18,25),(-22,10,17),(-8,20,12)]),
 'pinça':([(43,81,29),(28,26,18),(26,36,28),(27,43,32)],[0,-1,-4,-7],
           [(-21,-24,30),(-22,-1,20),(-10,9,22)]),
 'dois':([(-4,5,2),(-3,4,1),(76,97,56),(79,94,54)],[7,-8,1,0],
           [(-27,-9,28),(-16,15,20),(1,18,13)]),
 'apontar':([(-4,4,1),(75,90,52),(77,94,54),(78,91,52)],[4,0,0,-1],
           [(-29,-13,27),(-23,11,14),(-1,18,16)])}
def pose(lado,tipo):
    """Quaternions wxyz locais dos quinze ossos digitais. O rádio e o carpo ficam livres."""
    s=_rad(lado);coords=_matriz(lado)
    curl,spread,thumb=_SHAPES[tipo];out={}
    for idx,(name,*_) in enumerate(_DIG):
        for j,v in enumerate(curl[idx]):
            q=Quaternion((1,0,0),-s*radians(v))
            if not j:q=Quaternion((0,0,1),-radians(spread[idx]))@q
            out[_nom(name,j,lado)]=list(q.normalized())
    # O primeiro metacarpo sai do eixo da palma. Resolver em espaço global
    # evita que a mão espelhada perca a oposição entre polegar e indicador.
    pts=_art(lado)['thumb'];prev=Quaternion()
    for j,xyz in enumerate(thumb):
        d=(pts[j+1]-pts[j]).normalized()
        # align_roll(global X) gera Z na projeção ortogonal a Y
        from mathutils import Matrix
        cx=d.cross(Vector((1,0,0))).normalized();cz=cx.cross(d).normalized()
        basis=Matrix([cx,d,cz]).transposed().to_quaternion()
        desired=coords(*xyz).normalized()
        turn=(prev@d).rotation_difference(desired)
        out[_nom('thumb',j,lado)]=list((basis.inverted()@prev.inverted()@turn@prev@basis).normalized())
        prev=turn@prev
    return out

def _rgb(hexcode):
    a=bytes.fromhex(hexcode.lstrip('#'))
    return tuple((v/3294.6 if v<10.315 else ((v/255+.055)/1.055)**2.4) for v in a)+(1.,)
def _mist(a,b,t):return tuple((1-t)*p+t*q for p,q in zip(a,b))
def _tintas(pele,sombra):
    skin,shade=_rgb(pele),_rgb(sombra)
    blush=_mist(skin,_rgb('dc6250'),.12)
    def mat(label,c,d=None,edge=0.):
        nome='Mão • '+label+' • '+pele+' '+sombra
        if bpy.data.materials.get(nome):return bpy.data.materials[nome]
        m=bpy.data.materials.new(nome);m.diffuse_color=c;m.use_nodes=True
        t=m.node_tree;t.nodes.clear()
        def n(kind,x,y,*src):
            k=t.nodes.new('ShaderNode'+kind);k.location=(x,y)
            for i,v in enumerate(src):
                if v is None:continue
                if isinstance(v,bpy.types.NodeSocket):t.links.new(v,k.inputs[i])
                else:k.inputs[i].default_value=v
            return k
        def op(kind,x,y,a,b=0,clip=False):
            u=n('Math',x,y,a,b);u.operation=kind;u.use_clamp=clip;return u.outputs[0]
        if d:
            geom=n('NewGeometry',-1150,100)
            dot=n('VectorMath',-950,200,geom.outputs['Normal'],(-.661,-.39,.64));dot.operation='DOT_PRODUCT'
            grad=op('MULTIPLY',-560,200,op('ADD',-750,210,dot.outputs[1],.17),8.5,True)
            lit=n('MixRGB',-330,200,grad,d,c)
            high=tuple(min(1.,q*x+k) for q,x,k in zip(c,(1.18,1.1,.97,1),(.064,.029,.012,0)))
            cast=op('MULTIPLY',-310,360,op('GREATER_THAN',-560,380,dot.outputs[1],.772),.62)
            shine=n('MixRGB',-120,350,cast,lit.outputs[0],high)
            noise=n('TexNoise',-760,-410,n('TexCoord',-940,-390).outputs['Generated'])
            noise.inputs['Scale'].default_value=101.;noise.inputs['Detail'].default_value=1.42
            pigmentation=n('MixRGB',-120,540,op('MULTIPLY',-390,-285,noise.outputs[0],.109),shine.outputs[0],d)
            rim=n('VectorMath',-950,-120,geom.outputs['Normal'],geom.outputs['Incoming']);rim.operation='DOT_PRODUCT'
            border=op('MULTIPLY',-560,-80,op('LESS_THAN',-750,-80,op('ABSOLUTE',-750,-240,rim.outputs[1]),edge),.84)
            c=n('MixRGB',-85,60,border,pigmentation.outputs[0],_mist(d,_rgb('160c1c'),.93)).outputs[0]
        sh=n('Emission',130,80,c);n('OutputMaterial',350,80,sh.outputs[0])
        return m
    return [mat('Palma',skin,shade,.221),mat('Falanges',blush,_mist(shade,skin,.08),.254),
            mat('Lâmina da unha',_mist(blush,_rgb('ffcfb7'),.46),_mist(blush,shade,.4),.06),
            mat('Traço',_mist(shade,_rgb('220d20'),.85)),mat('Luz',_mist(skin,_rgb('ffddad'),.69)),
            mat('Vinco',_mist(shade,_rgb('4a1521'),.39))]

def _suave(a,b,t):
    f=max(0.,min(1.,(t-a)/(b-a)));return f*f*(3-2*f)
def _peso(a,b,t):
    if t<1e-5:return {a:1.}
    if t>.99999:return {b:1.}
    return {a:1.-t,b:t}
def _cat(p,j,t):
    a,b,c,d=[p[min(max(0,j+i),len(p)-1)] for i in (-1,0,1,2)]
    return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t)
def construir(arm,lado,punho,escala,colecao,pele,sombra):
    """Em Object. Malha única por mão. O Armature mantém o volume na flexão."""
    s=_rad(lado);v=_matriz(lado);wrist='hand.'+lado
    origem=Vector(punho);mm=float(escala)*.001
    verts=[];faces=[];indices=[];weights={}
    def vert(p,w):
        i=len(verts);verts.append(origem+p*mm)
        for k,g in w.items():weights.setdefault(k,{}).setdefault(round(g,6),[]).append(i)
        return i
    def face(ids,mat,rev=False):
        faces.append(ids[::-1] if rev else ids);indices.append(mat)
    def tubo(rows,mat,invert=False):
        first=len(verts)
        for j,(ring,weight) in enumerate(rows):
            r=len(ring);u=first+j*r
            for i,pt in enumerate(ring):
                z=vert(pt,weight if not callable(weight) else weight(pt))
                if j>0:
                    t=u+(i+1)%r
                    face((z-r,t-r,t,z),mat,invert)
        face(tuple(range(first,first+r))[::-1],mat,invert)
        face(tuple(range(u,u+r)),mat,invert)
    def linha(pts,ww,thick=.35,m=5):
        # Pequeno contorno de raio variável. Extremidades afinadas.
        rows=[];base=Vector((1,0,0))
        for k,p in enumerate(pts):
            d=(pts[min(k+1,len(pts)-1)]-pts[max(0,k-1)]).normalized()
            if abs(d.dot(base))>.94:base=Vector((0,0,1))
            base=(base-d*d.dot(base)).normalized();a=d.cross(base)
            r=thick*(.055+.945*max(0,sin(pi*k/(len(pts)-1)))**.57)
            rows.append(([p+(base*cos(i*pi/3)+a*sin(i*pi/3))*r for i in range(6)],ww[k]))
        tubo(rows,m)
    # Metacarpos assimétricos, com escavação central da palma
    # e envolvimento do primeiro metacarpo.
    palm=[(-10,18.9,27.,0.,0.),(-4,23.,30.7,0.,0.),(0,24.,32.,0.,0.),
          (8,22.9,31.,-.4,-.5),(17,21.0,31.9,-.5,-1.),
          (31,20.4,34.8,-.8,-1.8),(45,19.67,37.5,-1.2,-1.),
          (63,17.25,39.,.12,-.4),(76,16.6,40.,.87,-.42),
          (86,15.7,40.7,.78,-.4),(94,13.2,39.5,.78,-.4),
          (98,9.12,37.,.59,-.4),(99.4,4.5,32.,.43,-.5),(100.,1.,31.,.43,-.5)]
    def palm_point(row,a):
        length,rx,ry,cx,cy=row;ca=cos(a);sa=sin(a)
        shape=_suave(10,70,length)
        xx=math.copysign(abs(ca)**(1-.18*shape),ca)
        yy=math.copysign(abs(sa)**(1-.36*shape),sa)
        y=cy+ry*yy
        dl= (12*max(0.,yy)**3+4*max(0.,-yy)**3)*_suave(59,97,length)
        dl+=3.35*sum(exp(-((y-q)/4.6)**2) for q in (-18.,.4,18.))*_suave(87.,99.,length)
        l=length-dl
        def dose(c,d):return exp(-((y-c)/d)**2)
        hollow=6.14*exp(-((l-58)/23)**2)*dose(0,13)
        thenar=7*exp(-((l-41)/22)**2)*dose(-18,12.7)
        hypo=4.5*exp(-((l-48)/26)**2)*dose(19,13)
        bonys=sum(dose(u,6.) for u in (-27,-8,10,28))
        base=cx+rx*xx
        if xx<0:base+=(hollow-thenar-hypo)*(-xx)
        else:
            base+=bonys*2.18*exp(-((l-86)/19)**2)*xx
            base-=1.3*exp(-((l-61)/15)**2)*xx
        return v(base,y,l)
    def palm_weight(pt):
        l=-pt.z;y=pt.y
        if l<7:return _peso('forearm.'+lado,wrist,_suave(-8,7,l))
        if l<71:return {wrist:1.}
        name,_,_,z,*_=min(_DIG,key=lambda q:abs(q[2]-y))
        return _peso(wrist,_nom(name,0,lado),.65*_suave(z-13,z+6,l))
    profiles=palm
    rows=[]
    for j in range(len(profiles)-1):
        for u in [0,.5]:
            pp=[_cat(seq,j,u) for seq in zip(*profiles)]
            rows.append(([palm_point(pp,i*pi/18) for i in range(36)],palm_weight))
    tubo(rows,0,s>0)
    def surfl(l,a,lift=.17):
        j=max(0,min(len(palm)-2,sum(1 for p in palm if p[0]<l)-1))
        t=(l-palm[j][0])/(palm[j+1][0]-palm[j][0])
        q=[_cat(seq,j,t) for seq in zip(*palm)]
        return palm_point(q,a)+v(lift*cos(a),lift*sin(a),0)
    # Linhas curtas de palma, sinais de flexão no punho e tendões no dorso.
    for a0,a1,l0,l1,offset,wiggle,r,k in [
        (1.97,3.36,78,70,6,1.8,.45,5),(2.95,4.17,73,57,-5,-1.3,.38,5),
        (3.99,3.55,57,15,-3,-2.6,.36,5),(2.73,4.16,12,10,-2,-1,.33,5),
        (2.28,3.69,8,6,0,1.2,.29,5),(-.6,-.2,86,29,-1.8,1,.31,4),
        (.53,.04,87,38,-2,1,.29,5),(-.18,.08,86,41,-1.,.6,.29,4),(2.82,3.76,57,51,-1,1.6,.27,5)]:
        pts=[]
        for i in range(19):
            u=i/18;a=a0+(a1-a0)*u;l=l0+(l1-l0)*u+offset*sin(u*pi)+wiggle*sin(2*pi*u)
            pts.append(surfl(l,a))
        linha(pts,[palm_weight(p) for p in pts],r,k)
    for a,start in [(-.717,86.),(-.146,88.),(.19,85.),(.644,79.)]:
        for k in range(3):
            ax=a-.08+k*.063
            pts=[surfl(start-u*(8.2+k*3.2),ax*(1-u*.24)+.019*u*u,lift=.27) for u in [0,.25,.5,.72,1.]]
            linha(pts,[palm_weight(p) for p in pts],.35,(5 if k!=1 else 4))
    for name,d,y,l,ll,rr,dx in _DIG+[('thumb',0,0,0,(43,28,24),11.3,0)]:
        thumb=name=='thumb'
        points=_art(lado)[name];ll=[(r-q).length for q,r in zip(points,points[1:])]
        p0,p1,p2,p3=0,ll[0],sum(ll[:2]),sum(ll)
        noms=[_nom(name,i,lado) for i in range(3)]
        def wt(t):
            for j,(origin,r) in enumerate(zip((0,p1,p2),((10 if not thumb else 17),8.75,6.4))):
                if t<origin+r:
                    return _peso(wrist if not j else noms[j-1],noms[j],_suave(origin-r,origin+r,t))
            return {noms[2]:1.}
        def center(t):
            j=0 if t<p1 else 1 if t<p2 else 2
            a,b=points[j:j+2]
            return a.lerp(b,(t-[0,p1,p2][j])/ll[j])
        def normal(t):
            axis=(center(t+6)-center(t-6)).normalized()
            n=v(.65,-1,-.1) if thumb else v(1,0,0)
            n=(n-axis*axis.dot(n)).normalized()
            return n,axis.cross(n).normalized()
        pr=[(-15,.47,.42),(-8,1.215,1.02),(-.6,1.19,1.08),
            (7,.99,.972),(p1*.57,.93,.941),(p1-5,.915,.912),
            (p1-.8,.977,.962),(p1+3,.936,.932),
            (p1+ll[1]*.48,.865,.872),(p2-3.5,.802,.81),
            (p2,.836,.849),(p2+3,.79,.81),(p3-9.6,.756,.784),
            (p3-5.4,.724,.755),(p3-2.2,.56,.59),(p3-.52,.306,.34),(p3,.08,.16)]
        if thumb:pr[:5]=[(-11,.17,.18),(-3,1.05,.94),(7,1.32,1.31),(18,1.4,1.415),(31,1.21,1.22)]
        def surf(t,a,extra=0):
            j=max(0,min(len(pr)-2,sum(1 for p in pr if p[0]<t)-1))
            u=(t-pr[j][0])/(pr[j+1][0]-pr[j][0])
            _,x,y=[_cat(seq,j,u) for seq in zip(*pr)]
            n,b=normal(t)
            fade=_suave(p2-3,p3-1,t)
            return center(t)+n*((rr*x+extra)*cos(a)-fade*rr*.096)+b*(rr*y+extra)*sin(a)
        seq=[]
        for j in range(len(pr)-1):
            a,b=[p[0] for p in pr[j:j+2]]
            seq.extend([a,(a+b)/2])
        seq.append(p3)
        tubo([([surf(t,i*pi/9) for i in range(18)],wt(t)) for t in seq],1)
        # Lâmina e bordo livre acompanham a falange distal em toda pose.
        def nail(theta,scale,extra):
            a=.79*sin(theta)*scale
            t=p3-8.23+cos(theta)*5.64*scale
            return surf(t,a,extra),wt(t)
        shell=[]
        for size,salto in [(1.018,-.26),(1,.22),(.94,.33),(.71,.51),(.32,.62),(.03,.68)]:
            indexes=[]
            for i in range(32):
                pt,g=nail(i*pi/16,size,salto);indexes.append(vert(pt,g))
            shell.append(indexes)
        face(tuple(shell[0]),2)
        for r0,r1 in zip(shell,shell[1:]):
            for m,k in enumerate(r0):
                n=(m+1)%len(r0)
                face((k,r1[m],r1[n],r0[n]),2)
        face(tuple(shell[-1])[::-1],2)
        for start,end,scl,offset,thick,material in [(-.92,.97,.86,.34,.32,4),(1.05,5.58,1.02,.25,.29,5)]:
            p,w=zip(*(nail(start+(end-start)*t/21,scl,offset) for t in range(22)))
            linha(p,w,thick,material)
        # Nós, cutículas e pregas. Microtraços de largura variável em ambos os lados.
        for t0,r,shift,sz,material in [(p1,.86,0,.415,3),(p1+2.31,.55,.11,.32,5),(p1-2.67,.53,-.12,.36,5),(p2,.61,-.08,.33,5),(p1-1.17,.75,pi,.36,5),(p2-.45,.62,pi,.31,5),(p1-5.,.32,-.34,.46,4)]:
            ts=[(i/6-1) for i in range(13)]
            cs=[t0+1.2*(t*t-.25)+.305*t for t in ts]
            linha([surf(f,shift+r*u,.15) for f,u in zip(cs,ts)],[wt(f) for f in cs],sz,material)
    geo=bpy.data.meshes.new('Mão • anatomia.'+lado)
    geo.from_pydata(verts,[],faces)
    for m in _tintas(pele,sombra):geo.materials.append(m)
    geo.polygons.foreach_set('material_index',indices)
    geo.polygons.foreach_set('use_smooth',[True]*len(faces));geo.update()
    obj=bpy.data.objects.new('Mão • articulada.'+lado,geo)
    colecao.objects.link(obj);obj.parent=arm
    for nome,valores in weights.items():
        vg=obj.vertex_groups.new(name=nome)
        for pct,ids in valores.items():vg.add(ids,pct,'REPLACE')
    am=obj.modifiers.new('Carpo e falanges','ARMATURE');am.object=arm;am.use_deform_preserve_volume=True
    obj['farol_mao']=lado
    return obj
