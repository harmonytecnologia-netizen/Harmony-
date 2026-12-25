import json
src=open('cena.py').read()
p1,rest=src.split('# --- placas de acabamento');_,rest=rest.split('# --- sala',1);sala,rest=rest.split('# --- cabos/eletrodutos',1);_,rest=rest.split('# --- exterior',1);PEX,_=rest.split('# --- luz: dia',1)
exec(p1);exec('# '+sala);exec('# '+PEX)
from tempo import I,DUR
from mathutils import Matrix
for o in bpy.data.objects:o.animation_data_clear()
for m in bpy.data.materials:
    if m.node_tree.animation_data:m.node_tree.animation_data_clear()
def B(m):return m.node_tree.nodes['Principled BSDF']
def em(m,e):B(m).inputs['Emission Strength'].default_value=e
base=lambda o:o.name.split('.')[0]
def vazio(n,loc=(0,0,0),pai=None):
    e=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(e);e.location=loc;e.parent=pai;return e
def grupo(n,nomes,piv,f=lambda o:True):
    e=vazio('g_'+n,piv);r=[]
    for o in list(bpy.data.objects):
        if o.type=='MESH' and base(o) in nomes and o.parent is None and f(o):
            o.parent=e;o.matrix_parent_inverse=Matrix.Translation(piv).inverted();r.append(o)
    return e,r
xc=lambda o:sum((o.matrix_world@Vector(c)).x for c in o.bound_box)/8
zc=lambda o:sum((o.matrix_world@Vector(c)).z for c in o.bound_box)/8
bpy.context.view_layer.update()
GR={'tv':grupo('tv',('tvb','tv'),(0,D-.2,1.66)),'movel':grupo('movel',('movel','fr','led0'),(0,D-.4,.32)),'sofa':grupo('sofa',('sofa','enc','br','alm','tap'),(0,.7,.13)),
'mesa':grupo('mesa',('mesa',),(0,1.55,.13)),'rack':grupo('rack',('rack','l'),(1.82,D-.4,.13)),'cama':grupo('cama',('cama','col','mt','cab','trav','cri','abj','abb'),(-.4,1.6,3.25)),
'pl0':grupo('pl0',('vaso','Sphere'),(-1.8,1.3,.13),lambda o:zc(o)<2.5),'pl1':grupo('pl1',('vaso','Sphere'),(1.85,.9,3.25),lambda o:zc(o)>2.5)}
# aparelho do rack que troca (3a gaveta) + novo
eqs=[o for o in bpy.data.objects if o.type=='MESH' and base(o)=='eq']
AMP=[];
for k in(0,1):
    e=vazio('amp%d'%k,(1.82,D-.63,.72));mm=mat('ampm%d'%k,(.09,.09,.1) if k==0 else (.75,.76,.78),.25,metal=.9);o=cube('ampc',(0,.13,0),(.275,.15,.075),mm,.01);o.parent=e
    for j in(-.15,-.03):c=cil('kn',(j,-.03,0),.035,.03,metal);c.parent=e
    q=cube('aled',(.14,-.022,.0),(.07,.004,.012),mat('aled%d'%k,(0,0,0),emis=(1,.1,.05) if k==0 else (.1,1,.5),es=6));q.parent=e;AMP.append(e)
for o in eqs:o.parent=GR['rack'][0];o.matrix_parent_inverse=GR['rack'][0].matrix_world.inverted()
# caixas do forro: antiga (sai) e nova (entra)
CX=[]
for o in list(bpy.data.objects):
    if o.type=='MESH' and base(o) in('aro','tl','corpo'):bpy.data.objects.remove(o)
for n in(0,1):
    for p in SP:
        e=vazio('cx',p);a=cil('aro',(0,0,-.006),.18,.016,branco if n==0 else metal,(0,0,0));t=cil('tl',(0,0,-.014),.155,.014,mat('tl2',(.2,.2,.21) if n==0 else (.03,.03,.03),.6),(0,0,0));c=cil('corpo',(0,0,.12),.13,.16,preto,(0,0,0))
        d=cil('cone',(0,0,-.024),.06,.012,mat('conec',(.55,.4,.12) if n else (.4,.4,.4),.3,metal=1),(0,0,0))
        for q in(a,t,c,d):q.parent=e
        CX.append((n,e))
# placas da parede
PL=[]
def placas(andar,z0,z1,nx,nz):
    dx=2*(W-.03)/nx;dz=(z1-z0)/nz
    for i in range(nx):
        for k in range(nz):
            x=-W+.03+dx*(i+.5);z=z0+dz*(k+.5);o=cube('pl',(0,0,0),(dx/2-.0008,.018,dz/2-.0008),gesso);bpy.ops.object.shade_flat()
            PL.append((o,andar,i,k,Vector((x,D-.13,z)),(random.uniform(-1.3,1.3),random.uniform(-.7,.7),random.uniform(-.9,.9)),random.random()))
placas(0,.13,2.6,7,4);placas(1,3.25,5.63,7,4)
# cacos: parede quebrada a marretada (coluna do rack)
CC=[];cx0,cx1,cz0,cz1=.95,2.2,1.3,2.58;n1,n2=9,9
for i in range(n1):
    for k in range(n2):
        a=(cx1-cx0)/n1;b=(cz1-cz0)/n2;o=cube('caco',(0,0,0),(a/2,.022,b/2),gesso);bpy.ops.object.shade_flat()
        CC.append((o,Vector((cx0+a*(i+.5),D-.135,cz0+b*(k+.5))),random.random(),(random.uniform(-7,7),random.uniform(-7,7),random.uniform(-7,7)),random.uniform(-.7,.7),random.uniform(-1.5,-.4)))
PO=[]
pom=mat('po',(.8,.77,.72),1)
for i in range(40):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.008,.028));o=bpy.context.object;o.data.materials.append(pom);PO.append((o,random.uniform(-1.6,1.6),random.uniform(-2.4,-.6),random.uniform(.5,3),random.random()))
# --- canos
YB=D-.045;YF=.12
AMAR=(1,.42,.02);VERDE=(.05,.9,.45);AZUL=(.04,.32,1);ROXO=(.62,.16,1);VERM=(1,.03,.02)
CN={}
def cano(n,pts,cor,r=.034):
    m=mat('d'+n,cor,.35,emis=cor,es=.5);cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=5;cu.use_fill_caps=True
    v=[Vector(p) for p in pts];q=[v[0]]
    for i in range(1,len(v)-1):
        a=(v[i-1]-v[i]);b=(v[i+1]-v[i]);k=min(.11,a.length/2,b.length/2);A=v[i]+a.normalized()*k;Bb=v[i]+b.normalized()*k
        for j in range(7):u=j/6;q.append((1-u)**2*A+2*u*(1-u)*v[i]+u*u*Bb)
    q.append(v[-1]);s=cu.splines.new('POLY');s.points.add(len(q)-1)
    for p,c in zip(s.points,q):p.co=(*c,1)
    o=bpy.data.objects.new(n,cu);bpy.context.collection.objects.link(o);cu.materials.append(m);cu.bevel_factor_mapping_end='SPLINE';CN[n]=(o,cu,m)
cano('e1b',[(-1.82,YB,.1),(-1.82,YB,1.4)],AMAR);cano('e2',[(-1.75,YB,1.95),(-1.75,YB,2.82),(-1.75,YF,2.82),(1.35,YF,2.82)],AMAR)
cano('e3',[(-1.95,YB,1.95),(-1.95,YB,5.85),(-1.95,YF,5.85),(1.0,YF,5.85)],AMAR);cano('e4',[(-1.6,YB,1.5),(-.35,YB,1.5)],AMAR)
cano('ex',[(1.74,YB,1.0),(1.74,YB,2.82),(1.74,YF,2.82),(1.3,YF,2.82)],AMAR)
cano('x1',[(1.815,YB,1.0),(1.815,YB,2.745),(1.815,YF,2.745),(-1.35,YF,2.745)],VERM,.031)
cano('s1',[(1.82,YB,1.0),(1.82,YB,2.94),(1.82,YF,2.94),(-1.35,YF,2.94),(-1.35,YF,2.8)],VERDE);cano('s2',[(1.35,YF,2.94),(1.35,YF,2.8)],VERDE)
cano('r1',[(2.04,YB,1.0),(2.04,YB,5.95),(2.04,YF,5.95),(1.3,YF,5.95),(1.3,YF,5.68)],AZUL);cano('r2',[(1.5,YB,.95),(.35,YB,.95),(.35,YB,1.5)],AZUL);cano('r3',[(1.94,YB,1.0),(1.94,YB,2.7),(1.94,YF,2.7),(0,YF,2.7),(0,YF,2.65)],AZUL,.022)
cano('a1',[(1.62,YB,1.0),(1.62,YB,1.6),(1.4,YB,1.6)],ROXO,.03);cano('a2',[(1.62,YB,1.6),(1.62,YB,5.75),(-2.0,YB,5.75),(-2.0,YB,5.6)],ROXO,.03)
# --- aneis (reserva) e faiscas
AN=[]
for i in range(16):
    bpy.ops.mesh.primitive_torus_add(major_radius=.16,minor_radius=.0065,major_segments=64,minor_segments=8);o=bpy.context.object;m=mat('an%d'%i,(0,0,0),emis=VERM,es=5);o.data.materials.append(m);o.visible_shadow=False;AN.append((o,m))
FA=[]
fm=mat('faisca',(0,0,0),emis=(1,.55,.08),es=22)
for i in range(26):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=.011);o=bpy.context.object;o.data.materials.append(fm);FA.append((o,random.random(),random.random()))
# TVs antigas (tecnologia muda)
tub=vazio('tub',(0,D-.4,.68));cx=cube('t0',(0,0,.32),(.38,.24,.3),mat('t0',(.12,.11,.1),.45),.05);sc0=cube('t1',(-.05,-.235,.34),(.27,.02,.21),mat('t1',(.05,.09,.09),.12,emis=(.3,.6,.6),es=.7),.018)
for q in(cx,sc0):q.parent=tub
for z in(.42,.3):c=cil('kn',(.29,-.245,z),.035,.03,metal);c.parent=tub
for s in(-1,1):c=cil('ant',(s*.13,0,.82),.007,.5,metal,(0,s*.5,0),10);c.parent=tub
lcd=vazio('lcd',(0,D-.25,1.0));q=cube('l0',(0,0,.4),(.5,.035,.3),preto,.015);q.parent=lcd;q=cube('l1',(0,-.037,.4),(.46,.003,.26),mat('l1',(0,0,0),emis=(.12,.35,.8),es=1.3));q.parent=lcd;q=cube('l2',(0,0,.05),(.18,.1,.05),preto,.01);q.parent=lcd
# --- pessoas
def esf(r,loc,m,sc=(1,1,1),pai=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=r,location=loc);o=bpy.context.object;o.scale=sc;bpy.ops.object.shade_smooth();o.data.materials.append(m);o.parent=pai;return o
def cap(r1,r2,L_,m,pai,z=0):
    bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=r2,radius2=r1,depth=L_,location=(0,0,z-L_/2));o=bpy.context.object;d=o.modifiers.new('b','BEVEL');d.width=min(r1,r2)*.6;d.segments=4;bpy.ops.object.shade_smooth();o.data.materials.append(m);o.parent=pai
    esf(r1,(0,0,z),m,pai=pai);return o
def bloco(loc,h,m,b,pai):o=cube('b',loc,h,m,b);o.parent=pai;return o
def pessoa(n,camisa,calca,sapato,pele,cabelo,cap_=False):
    sk=mat(n+'sk',pele,.55);ca=mat(n+'ca',camisa,.85);cl=mat(n+'cl',calca,.85);sh=mat(n+'sh',sapato,.5);hr=mat(n+'hr',cabelo,.7);wh=mat(n+'wh',(.9,.9,.9),.3);dk=mat(n+'dk',(.015,.01,.01),.25)
    J={};R=vazio(n);J['root']=R;pv=vazio('pv',(0,0,.9),R);J['pelvis']=pv;bloco((0,0,-.0),(.158,.1,.1),cl,.07,pv);t=vazio('t',(0,0,.05),pv);J['torso']=t
    bloco((0,0,.25),(.185,.112,.27),ca,.09,t);cil('cinto',(0,0,.0),.01,.01,dk);bpy.context.object.parent=t
    esf(.075,(0,-.0,.5),ca,(1.9,1.15,.7),t);cap(.05,.052,.12,sk,t,.62)
    h=vazio('h',(0,-.005,.6),t);J['head']=h;esf(.118,(0,0,.13),sk,(.9,.97,1.14),h)
    for s in(-1,1):
        esf(.024,(s*.042,-.1,.15),wh,(1,.5,1.1),h);esf(.0135,(s*.042,-.112,.15),dk,(1,.5,1.1),h);o=bloco((s*.043,-.112,.187),(.021,.006,.0055),hr,.004,h);o=esf(.024,(s*.106,.005,.13),sk,(.5,1,1.2),h)
    esf(.017,(0,-.122,.118),sk,(.9,1,1.1),h);bm=bloco((0,-.111,.075),(.027,.006,.006),mat(n+'bo',(.35,.09,.08),.5),.005,h);J['boca']=bm
    if cap_:
        km=mat(n+'k',(.93,.93,.9),.3,clearcoat=.5);esf(.137,(0,.02,.2),km,(.98,1.04,.8),h);c=cil('aba',(0,-.05,.212),.135,.012,km,(-.12,0,0),40);c.scale=(.9,1.02,1);c.parent=h
        bloco((0,.02,.31),(.016,.1,.012),km,.01,h);esf(.119,(0,.022,.1),hr,(.93,.95,.8),h)
    else:
        esf(.124,(0,.02,.158),hr,(.94,.98,1.06),h);esf(.06,(.035,-.06,.245),hr,(1.4,1,.62),h);esf(.055,(-.04,-.055,.24),hr,(1.2,1,.6),h)
    for s,l in((-1,'E'),(1,'D')):
        a=vazio('a',(s*.215,0,.46),t);J['om'+l]=a;cap(.068,.062,.19,ca,a);cap(.043,.041,.28,sk,a);e=vazio('e',(0,0,-.275),a);J['ct'+l]=e;cap(.041,.034,.23,sk,e);mo=esf(.046,(0,0,-.265),sk,(.85,.7,1.15),e);J['mao'+l]=vazio('m',(0,0,-.27),e)
        g=vazio('g',(s*.088,0,-.03),pv);J['cx'+l]=g;cap(.084,.066,.42,cl,g);k=vazio('k',(0,0,-.42),g);J['jo'+l]=k;cap(.065,.052,.38,cl,k);bloco((0,-.045,-.4),(.05,.12,.042),sh,.035,k)
    J['objs']=[o for o in bpy.data.objects if o.type=='MESH' and any(p==R for p in cadeia(o))];return J
def cadeia(o):
    while o.parent:o=o.parent;yield o
DN=pessoa('dono',(.16,.27,.42),(.36,.29,.2),(.5,.33,.2),(.62,.36,.23),(.05,.028,.018))
IN=pessoa('inst',(.08,.5,.32),(.13,.16,.2),(.28,.17,.08),(.5,.27,.16),(.03,.018,.012),True)
# ferramentas
fur=vazio('fur',(0,0,-.03),IN['maoD']);yl=mat('fy',(.95,.6,.04),.4)
bloco((0,-.0,0),(.022,.032,.075),preto,.012,fur);bloco((0,-.02,-.1),(.04,.055,.03),preto,.01,fur);c=cil('fc',(0,-.05,.1),.042,.2,yl);c.parent=fur;c=cil('fm',(0,-.17,.1),.022,.05,metal);c.parent=fur;c=cil('fb',(0,-.26,.1),.007,.16,metal);c.parent=fur;BR=c;fur.rotation_euler=(math.pi/2,0,0)
mar=vazio('mar',(0,0,-.02),IN['maoD']);c=cil('mc',(0,0,-.17),.016,.5,nog,(0,0,0));c.parent=mar;bloco((0,-.0,-.42),(.045,.1,.045),mat('mf',(.25,.25,.27),.3,metal=1),.01,mar)
ctl=vazio('ctl',(0,0,-.02),DN['maoD']);bloco((0,-.02,-.02),(.018,.012,.075),preto,.008,ctl)
def filhos(e):return [o for o in bpy.data.objects if o.type=='MESH' and any(p==e for p in cadeia(o))]
FF,FM,FC=filhos(fur),filhos(mar),filhos(ctl)
IN['objs']=[o for o in IN['objs'] if o not in FF+FM];DN['objs']=[o for o in DN['objs'] if o not in FC]
def ver(objs,v):
    for o in objs:
        if o.hide_render==v:o.hide_render=not v
Rr=lambda *a:tuple(math.radians(x) for x in a)
def pose(J,loc,rz,**k):
    J['root'].location=loc;J['root'].rotation_euler=(0,0,math.radians(rz))
    J['pelvis'].location=(0,0,.9+k.get('dz',0))
    for n in('torso','head','omE','omD','ctE','ctD','cxE','cxD','joE','joD'):J[n].rotation_euler=Rr(*k.get(n,(0,0,0)))
def parado(t,f=0):
    s=math.sin(t*2.1+f);return dict(torso=(1.2*s,0,0),head=(-1*s,0,3*math.sin(t*.9+f)),omE=(3*s,8,0),omD=(-3*s,-8,0),ctE=(-14,0,0),ctD=(-14,0,0))
def anda(t,v=1):
    a=math.sin(t*7.5)*28*v;b=math.cos(t*7.5);return dict(dz=-.012+.02*abs(b),torso=(-3,0,0),cxE=(a,0,0),cxD=(-a,0,0),joE=(max(0,20+30*b*v),0,0),joD=(max(0,20-30*b*v),0,0),omE=(-a*.9,7,0),omD=(a*.9,-7,0),ctE=(-25,0,0),ctD=(-25,0,0))
SENTA=dict(dz=-.32,cxE=(-88,0,0),cxD=(-88,0,0),joE=(88,0,0),joD=(88,0,0))
def mix(a,b,u):
    r={}
    for k in set(a)|set(b):
        x=a.get(k,0 if k=='dz' else (0,0,0));y=b.get(k,0 if k=='dz' else (0,0,0));r[k]=x+(y-x)*u if k=='dz' else tuple(p+(q-p)*u for p,q in zip(x,y))
    return r
def ss(a,b,t):u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
def pop(a,t,d=.4):
    u=min(1,max(0,(t-a)/d))
    return 0 if u<=0 else 1+2.2*(u-1)**3+1.2*(u-1)**2
# --- luz
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];LZ={}
def luz(n,tipo,loc,rot,cor,tam):
    l=bpy.data.lights.new(n,tipo);l.color=cor
    if tipo=='SUN':l.angle=tam
    else:l.size=tam
    o=bpy.data.objects.new(n,l);o.location=loc;o.rotation_euler=rot;bpy.context.collection.objects.link(o);LZ[n]=l
R=math.radians
luz('sol','SUN',(0,0,9),(R(52),0,R(28)),(1,.93,.82),.06);luz('fr','AREA',(-.5,-6,4.5),(R(78),0,0),(1,.96,.9),6)
for i,z in enumerate((2.52,5.55)):luz('in%d'%i,'AREA',(0,1.3,z),(0,0,0),(1,.7,.42),1.8)
luz('tvl','AREA',(0,D-.35,1.6),(R(-90),0,0),(.45,.75,1),1.4)
cd=bpy.data.cameras.new('cam');cd.lens=50;cd.sensor_fit='VERTICAL';cd.sensor_height=36;cam=bpy.data.objects.new('cam',cd);bpy.context.collection.objects.link(cam);sc.camera=cam
ini=lambda i:I[i][0];fim=lambda i:I[i][1]
# cortes: inicio, camera0, alvo0, camera1, alvo1
SH=[(0,(1.9,-4.9,1.75),(.95,1,1.6),(1.6,-4.3,1.75),(1.15,1,1.65)),
(ini(1)-.1,(-.6,-11.5,3.6),(0,.8,2.9),(.3,-8.3,2.6),(0,.8,1.9)),
(ini(2)-.15,(-2.0,-5.6,1.75),(-.1,1,1.35),(.3,-5.0,1.7),(0,1,1.45)),
(ini(5)-.12,(1.5,-4.2,1.9),(.2,1,1.75),(1.2,-3.6,1.95),(.2,1,1.8)),
(ini(6)-.1,(-.9,-3.9,1.5),(-.95,.6,2.05),(-.7,-3.5,1.5),(-.95,.6,2.1)),
(ini(7)-.12,(.6,-2.6,1.35),(1.7,2,.9),(.8,-2.2,1.35),(1.75,2,.92)),
(ini(8)-.12,(.4,-4.8,1.7),(0,1,1.55),(.1,-4.1,1.7),(0,1,1.6)),
(ini(9)-.12,(-1.5,-4.4,1.55),(.35,1.2,1.4),(-1.2,-4.0,1.5),(.4,1.2,1.45)),
(ini(10)+.35,(-.5,-7.6,2.5),(0,1,1.9),(.6,-8.8,2.8),(0,1,2.3)),
(ini(11)-.15,(1.0,-2.6,2.1),(1.55,2,2.0),(1.2,-1.5,2.2),(1.72,2.2,2.1)),
(ini(13)-.12,(.9,.35,1.75),(1.77,2.65,1.95),(1.15,.75,1.7),(1.78,2.65,2.0)),
(ini(14)-.12,(-.6,-4.3,1.6),(.9,1.6,1.45),(-.1,-3.7,1.6),(1.05,1.6,1.5)),
(ini(16)-.15,(-1.2,-9.6,3.2),(0,.8,2.3),(-.3,-8.2,2.6),(0,.8,1.9)),
(ini(17)-.12,(-1.5,-5.6,1.9),(-.7,1,1.75),(-.6,-5.6,2.0),(-.2,1,1.95)),
(ini(18)-.12,(1.7,-5.6,1.9),(.6,1,1.9),(.6,-5.2,2.2),(.1,1,2.1)),
(ini(20)-.12,(1.8,-8.2,3.4),(.4,.8,2.6),(.6,-12.2,3.9),(0,.8,3.0)),
(ini(22)-.12,(1.0,-4.4,1.9),(1.1,1.8,1.9),(.7,-3.9,1.9),(1.2,1.8,1.9)),
(ini(24)-.12,(-.5,-3.9,1.5),(0,2,1.35),(.3,-3.5,1.5),(0,2,1.4)),
(ini(26)-.2,(.8,-7.6,2.4),(0,1,1.9),(.1,-6.9,2.3),(0,1,1.8)),
(ini(28)-.15,(1.9,-.2,1.95),(1.22,2.5,1.55),(1.75,.35,1.85),(1.3,2.5,1.58)),
(ini(29)-.05,(-.7,-6.6,4.6),(-.5,1,4.45),(-.5,-6.1,4.6),(-.5,1,4.5)),
(ini(30)-.05,(1.1,-5.6,1.9),(0,1,1.6),(.2,-4.9,1.8),(0,1,1.6)),
(ini(33)-.15,(.6,-5.4,1.6),(0,.6,1.4),(.2,-4.7,1.6),(0,.6,1.42)),
(ini(37)-.15,(-.5,-7.2,2.3),(0,.7,1.9),(.6,-12.6,4.0),(0,.8,2.8)),(DUR+1,)]
def cor3(a,b,u):return tuple(x+(y-x)*u for x,y in zip(a,b))
def upd(t):
    k=max(i for i in range(len(SH)-1) if SH[i][0]<=t+1e-6);s=SH[k];t0,t1=s[0],SH[k+1][0];u=(t-t0)/(t1-t0);u=u*.75+.25*u*u*(3-2*u)
    p=Vector(s[1]).lerp(Vector(s[3]),u);a=Vector(s[2]).lerp(Vector(s[4]),u)
    # tremor nas pancadas
    HT=[fim(14)+.12,fim(14)+.62,fim(15)+.1,fim(15)+.62]
    for h in HT:
        if h<=t<h+.35:q=math.exp(-(t-h)*11)*.045;a+=Vector((math.sin(t*90)*q,0,math.cos(t*77)*q))
    cam.location=p;cam.rotation_euler=(a-p).to_track_quat('-Z','Y').to_euler()
    A,Bb,C,Dd=ini(2)-.15,ini(6)-.1,ini(9)-.12,ini(28)-.15
    noite=1 if A<=t<Bb else 0
    if t>=ini(29)-.05:noite=ss(ini(29),fim(29)+.1,t)
    esc=1 if (A<=t<Bb) else 0          # luz de sala baixa
    if t>=ini(30)-.05:cena=ss(ini(30)+.1,fim(30),t)
    else:cena=0
    final=t>=ini(33)-.15
    bg.inputs[0].default_value=(*cor3((.42,.66,1),(.035,.07,.2),noite),1);bg.inputs[1].default_value=.75-.2*noite
    LZ['sol'].energy=2.6-2.5*noite;LZ['fr'].energy=190-(158 if not final else 120)*noite
    li=14+38*noite
    if cena and not final:li=52-44*cena
    LZ['in0'].energy=li;LZ['in1'].energy=14+38*noite;LZ['tvl'].energy=0
    em(ceu,1.6-1.5*noite);em(sp,.4+(30 if noite else 0)*(1-cena*.9 if not final else 1));em(lum,6*noite);em(sanc,14*noite)
    film=1 if (A+.0<=t<Bb and t>ini(4)+.45) or cena>.5 else 0
    em(tv,2.3 if film else (.0 if A<=t<Bb else .8 if t<ini(26) else .05 if t<ini(31)-.1 else 2.3))
    if film:LZ['tvl'].energy=16+5*math.sin(t*9)+3*math.sin(t*23)
    em(kp,1+ (45*math.exp(-max(0,t-ini(28)-.55)*4) if t>ini(28)+.55 else 0)+(6 if t>ini(28)+.55 else 0))
    # cortina
    cw=.3+.85*ss(ini(29),fim(29)+.05,t)
    for o in bpy.data.objects:
        if o.name.startswith('cortina'):sg=1 if o.location.x<0 else -1;o.scale=(cw*sg,1,1)
    # placas
    obra=ini(16)-.15<=t<ini(26)-.2
    for o,an,i,kz,h,r,q in PL:
        op=0;fora=None
        if t<ini(1)-.1:   # gancho: abre so a coluna do erro
            if an==0 and i>=5:op=ss(.12+.05*(3-kz)+.04*(i-5),.62+.05*(3-kz)+.04*(i-5),t)
        elif t<ini(2)-.15:
            if an==0 and i>=5:op=1-ss(ini(1)+.15+.09*kz,ini(1)+.5+.09*kz,t)
        elif ini(10)+.35<=t<ini(14)-.12:
            a=fim(10)-.35+.07*i+.045*(3-kz)+.05*q+.2*an;op=ss(a,a+.55,t)
        elif ini(14)-.12<=t<ini(16)-.15:
            if an==0 and i>=5 and kz>=2:op=1
            if i==4 and an==0 and kz>=2:op=0
        elif obra:op=1
        elif ini(26)-.2<=t<ini(28)-.15:
            a=ini(26)+.0+.06*i+.09*kz+.15*an;op=1-ss(a,a+.42,t)
        ver([o],op<.985)
        o.location=h+Vector((r[1]*.35*op,-1.0*op,-.55*op*op));o.rotation_euler=tuple(x*op for x in r);o.scale=(max(.02,1-op**2.2),)*3
    # cacos
    qb=ini(14)-.12<=t<ini(16)-.15
    ht=[HT[0],HT[1],HT[2],HT[3]];ctr=[(1.5,2.0),(1.25,1.75),(1.75,2.3),(1.6,1.6)];rd=[.3,.42,.6,3]
    for o,h,q,rv,vx,vy in CC:
        ver([o],qb)
        if qb:
            t0=99
            for a,c_,r_ in zip(ht,ctr,rd):
                if math.hypot(h.x-c_[0],h.z-c_[1])<r_*(.8+.4*q):t0=min(t0,a+q*.07)
            d=max(0,t-t0);z=h.z-(-.6*q)*d*0+(.5*q)*d-4.9*d*d;y=h.y+vy*d;x=h.x+vx*d
            if z<.17:z=.17;dd=max(0,(math.sqrt((.5*q)**2+4*4.9*(h.z-.17))+.5*q)/9.8);x=h.x+vx*dd;y=max(1.15,h.y+vy*dd);d=dd
            o.location=(x,y,z);o.rotation_euler=tuple(v*d for v in rv);o.scale=(1,1,1)
    for i,(o,vx,vy,vz,q) in enumerate(PO):
        a=ht[i%4]+q*.05;d=t-a;v=qb and 0<d<1.2;ver([o],v)
        if v:c_=ctr[i%4];o.location=(c_[0]+vx*d,D-.2+vy*d,max(.16,c_[1]+vz*d-4.9*d*d))
    # canos
    pr={n:1. for n in CN};ver_={n:True for n in CN}
    erro=t<ini(16)-.15
    for n in('s1','s2','r1','r2','r3','a1','a2'):ver_[n]=not erro
    ver_['ex']=ver_['x1']=erro
    if obra or t>=ini(26)-.2:
        g=lambda a,b:ss(a,b,t)
        for n,a,b in(('e1b',ini(17),ini(17)+.4),('e2',ini(17)+.3,fim(17)+.1),('e3',ini(17)+.35,fim(17)+.25),('e4',ini(17)+.4,ini(17)+1),('s1',ini(18)-.05,fim(18)+.15),('s2',fim(18)-.3,fim(18)+.05),
          ('r1',ini(20),fim(20)-.1),('r2',ini(20),ini(20)+.7),('r3',ini(20)+.1,fim(20)-.3),('a1',ini(22)+.6,ini(22)+1.0),('a2',ini(22)+.05,fim(22)+.1)):pr[n]=g(a,b)
    for n,(o,cu,m) in CN.items():
        v=ver_[n] and pr[n]>.002;ver([o],v);cu.bevel_factor_end=pr[n]
        em(m,.5)
    pis=6 if int(t*5)%2 else 1.2
    em(CN['x1'][2],pis);em(CN['ex'][2],.7)
    if ini(18)<t<ini(20):em(CN['s1'][2],1.6);em(CN['s2'][2],1.6)
    if ini(22)<t<ini(24):em(CN['a2'][2],1.8);em(CN['a1'][2],1.8)
    # moveis: somem na obra e voltam pulando
    for i,(n,(e,ob)) in enumerate(GR.items()):
        v=1.
        if obra:v=1. if (n=='movel' and t>=ini(24)-.12) else 0.
        elif ini(26)-.2<=t<ini(28)-.15:v=pop({'rack':fim(27)-.45,'tv':fim(27)-.3,'movel':fim(27)-.4,'sofa':fim(27)-.12,'mesa':fim(27)-.02,'pl0':fim(27)+.05,'cama':fim(27)-.35,'pl1':fim(27)}[n],t)
        ver(ob,v>.01);e.scale=(max(v,.01),)*3
    rk=GR['rack'][1][0].hide_render;ver(eqs,not rk)
    ver([o for o in bpy.data.objects if base(o)=='led0'],not obra)
    # TVs da evolucao
    e0,e1,e2=ini(24)-.1,ini(24)+.62,ini(24)+1.2
    ev=e0<=t<ini(26)-.2;v0=ev and t<e1;v1=ev and e1<=t<e2;v2=ev and t>=e2
    ver(TUB,v0);ver(LCD,v1);tub.scale=(max(.01,pop(e0,t,.3)),)*3;lcd.scale=(max(.01,pop(e1,t,.28)),)*3
    if v2:ver(GR['tv'][1],True);GR['tv'][0].scale=(max(.01,pop(e2,t,.3)),)*3;em(tv,1.6)
    # troca da caixa / aparelho
    T1=ini(6)+.1;T2=ini(7)+.05
    for n,e in CX:
        b=e.location;p0=SP[0] if e.name in CXE else SP[1];dz=0;v=True
        if n==0:
            u=ss(T1,T1+.5,t);dz=-1.6*u*u;v=t<T1+.5
        else:
            u=ss(T1+.5,T1+1.0,t);dz=-1.2*(1-u);v=t>=T1+.5
        if obra and t<ini(18)+.7:v=False
        e.location=(p0[0],p0[1],p0[2]+dz);ver(CXO[e.name],v)
    u=ss(T2,T2+.45,t);AMP[0].location=(1.82,D-.63-1.1*u,.72+.0*u);ver(AMO[0],t<T2+.45 and not rk)
    u=ss(T2+.4,T2+.85,t);AMP[1].location=(1.82,D-.63-1.1*(1-u),.72);ver(AMO[1],t>=T2+.4 and not rk)
    # aneis
    AT=[]
    if ini(5)-.05<=t<ini(6)-.1 or (T1+1.0<t<ini(7)-.12) or (ini(8)-.12<=t<ini(9)-.12):
        for j in range(4):
            ph=((t*1.9+j/4)%1);AT+=[((p[0],p[1],p[2]-.05-1.1*ph),1+1.4*ph,VERM,9*(1-ph)+1,1-ph**2,(.28*math.sin(j*9+int(t*12)),.28*math.cos(j*5+int(t*12)),0)) for p in SP]
    elif fim(18)+.1<=t<ini(20)-.12:
        for j in range(3):
            ph=((t*.9+j/3)%1);AT+=[((p[0],p[1],p[2]-.05-1.5*ph),1+2.4*ph,VERDE,5,1-ph,(0,0,0)) for p in SP]
    elif ini(21)-.1<=t<ini(22)-.12:
        for j in range(4):
            ph=((t*.8+j/4)%1);AT+=[((p[0],p[1],p[2]-.05-1.7*ph),1+4.5*ph,AZUL,7,1-ph,(0,0,0)) for p in((0,.55,2.6),(1.3,.55,5.63))]
    elif t>=ini(31)-.1:
        for j in range(3):
            ph=((t*.8+j/3)%1);AT+=[((p[0],p[1],p[2]-.05-1.5*ph),1+2.2*ph,VERDE,4,1-ph,(0,0,0)) for p in SP]
    for i,(o,m) in enumerate(AN):
        v=i<len(AT);ver([o],v)
        if v:l_,s_,c_,e_,al,rt=AT[i];o.location=l_;o.scale=(s_,)*3;o.rotation_euler=rt;B(m).inputs['Emission Color'].default_value=(*c_,1);em(m,e_);B(m).inputs['Alpha'].default_value=max(0,al)
    # faiscas energia -> som
    fz=ini(12)+.9<=t<ini(14)-.12
    for o,q,r_ in FA:
        ver([o],fz)
        if fz:ph=((t*1.7+q)%1);zz=1.35+1.25*((r_+q*3.7)%1);o.location=(1.74+.085*ph,YB-.036-.06*math.sin(math.pi*ph)+.01*math.sin(40*t+q*9),zz+.02*math.sin(t*50+q*30));o.scale=(1+.8*math.sin(math.pi*ph),)*3
    # --- atuacao
    vd=vi=True;drill=ham=ct=False;CH=(0,0,.13)
    if t<ini(1)-.1:                     # dono aponta/estranha o buraco
        vd=True;vi=False;pose(DN,(.35,1.25,.13),-52+4*math.sin(t*3),**mix(parado(t),dict(omD=(-78,0,18),ctD=(-6,0,0),head=(-8,0,14),torso=(4,0,4)),ss(.35,.8,t)))
    elif t<ini(2)-.15:                  # orgulhoso na sala pronta
        vi=False;u=ss(ini(1)+.3,ini(1)+.9,t);pose(DN,(0,1.35,.13),0,**mix(parado(t),dict(omE=(18,42,0),omD=(18,-42,0),ctE=(-95,0,55),ctD=(-95,0,-55),head=(-6,0,8*math.sin(t*2))),u))
    elif t<ini(5)-.12:                  # anda, senta, liga
        vi=False;w0,w1=ini(2)-.15,ini(3)-.05
        if t<w1:u=(t-w0)/(w1-w0);pose(DN,(-1.75+1.75*u,1.28-.35*u,.13),90+ 20*u,**anda(t))
        else:
            u=ss(w1,w1+.55,t);g=ss(ini(4),ini(4)+.35,t);ct=True;pose(DN,(0,.93-.2*u,.13),110+70*u,**mix(mix(parado(t),SENTA,u),{**SENTA,'omD':(-62,0,0),'ctD':(-25,0,0)},g))
    elif t<ini(6)-.1:                   # susto: maos nos ouvidos
        vi=False;g=ss(ini(5)+.35,ini(5)+.75,t);tr=2.5*math.sin(t*38)*g;pose(DN,(0,.73,.13),180,**mix({**SENTA,'omD':(-62,0,0),'ctD':(-25,0,0)},{**SENTA,'omE':(0,140,0),'omD':(0,-140,0),'ctE':(0,118,0),'ctD':(0,-118,0),'head':(14+tr,0,tr),'torso':(-14,0,tr)},g))
    elif t<ini(7)-.12:                  # olha a caixa trocar
        vi=False;g=ss(T1+.45,T1+1.0,t);pose(DN,(-1.72,1.3,.13),-28,**mix(parado(t),dict(head=(-26,0,-10),omD=(-150,0,0),ctD=(-22,0,0),omE=(-8,8,0),ctE=(-20,0,0)),.35+.65*g))
    elif t<ini(8)-.12:                  # empurra o aparelho
        vi=False;g=ss(T2+.35,T2+.85,t);pose(DN,(.92,1.05,.13),-128,**mix(parado(t),dict(torso=(-20,0,0),omD=(-68,0,0),ctD=(-12,0,0),omE=(-68,0,0),ctE=(-12,0,0),head=(12,0,0)),.4+.6*g))
    elif t<ini(9)-.12:                  # desespero, de frente
        vi=False;tr=3*math.sin(t*34);pose(DN,(0,1.35,.13),0,**dict(omE=(0,140,0),omD=(0,-140,0),ctE=(0,118,0),ctD=(0,-118,0),head=(10,0,10*math.sin(t*9)),torso=(-6+tr*.3,0,4*math.sin(t*7))))
    elif t<ini(10)+.35:                 # instalador chega
        u=ss(ini(9)-.12,ini(9)+.95,t);drill=True;pose(DN,(-.75,1.35,.13),38,**mix(parado(t),dict(omE=(-10,28,0),omD=(-10,-28,0),ctE=(-85,0,0),ctD=(-85,0,0)),.8))
        m_=1-ss(ini(9)+.7,ini(9)+1,t);pose(IN,(2.0-1.3*u,1.3,.13),-90+62*(1-m_),**mix(mix(parado(t),dict(omD=(-30,-10,0),ctD=(-80,0,0)),1),{**anda(t),'omD':(-30,-10,0),'ctD':(-80,0,0)},m_))
    elif t<ini(11)-.15:                 # fura a parede
        drill=True;v=.6*math.sin(t*80);pose(IN,(.95,1.72,.13),180,**dict(torso=(-7,0,0),omD=(-84+v,0,0),ctD=(-6,0,0),omE=(-70,0,-25),ctE=(-38,0,0),cxE=(-14,0,0),cxD=(12,0,0)));pose(DN,(-1.0,1.25,.13),160,**mix(parado(t),dict(omE=(-60,40,0),omD=(-60,-40,0),ctE=(-120,0,20),ctD=(-120,0,-20)),ss(fim(10)-.3,fim(10),t)))
    elif t<ini(14)-.12:                 # close dos fios
        vd=False;drill=True;pose(IN,(.72,1.55,.13),-150,**dict(omD=(-20,-8,0),ctD=(-40,0,0),omE=(-92,0,-34),ctE=(-8,0,0),head=(-8,0,-10)))
        if t>=ini(13)-.12:vi=False
    elif t<ini(16)-.15:                 # marreta
        ham=True;ang=-60
        for h in HT:
            if h-.42<=t<h:u=(t-h+.42)/.42;ang=-60-105*math.sin(min(1,u*1.7)*math.pi/2) if u<.6 else -165+100*((u-.6)/.4)**2
            elif h<=t<h+.12:ang=-65+5*math.sin((t-h)*60)
        pose(IN,(1.28,1.38,.13),172,**dict(torso=(-8-(ang+60)*.06,0,8),omD=(ang,-4,0),ctD=(-16,0,0),omE=(-52,0,-20),ctE=(-60,0,0),cxE=(-20,0,0),cxD=(16,0,0),joE=(14,0,0)))
        pose(DN,(-.55,1.3,.13),-35,**dict(omE=(0,140,0),omD=(0,-140,0),ctE=(0,118,0),ctD=(0,-118,0),head=(8,0,8*math.sin(t*8)),torso=(-5,0,3*math.sin(t*6))))
    elif obra and t<ini(22)-.12:        # monta na obra
        drill=True;g=1 if t<ini(20)-.12 else 0
        if t<ini(18)-.12:pose(IN,(-.95,1.75,.13),180,**dict(torso=(-4,0,0),omD=(-118,0,0),ctD=(-18,0,0),omE=(-96,0,-14),ctE=(-20,0,0),head=(-18,0,0),cxE=(-10,0,0)))
        elif t<ini(20)-.12:pose(IN,(1.2,1.75,.13),195,**dict(torso=(-4,0,0),omD=(-122,0,0),ctD=(-14,0,0),omE=(-100,0,-14),ctE=(-20,0,0),head=(-20,0,0),cxE=(-10,0,0)))
        else:pose(IN,(.5,1.45,.13),15,**mix(parado(t),dict(omE=(-140,25,0),ctE=(-10,0,0),head=(-20,0,0)),ss(ini(21)-.2,ini(21)+.3,t)))
        pose(DN,(-1.55 if t>=ini(18)-.12 else 1.2,1.25,.13),-20 if t>=ini(18)-.12 else 60,**mix(parado(t),dict(omE=(15,38,0),omD=(15,-38,0),ctE=(-92,0,50),ctD=(-92,0,-50)),.9 if t<ini(20) else 0))
    elif t<ini(24)-.12:
        pose(IN,(.6,1.45,.13),-60,**dict(omE=(-95,0,-38),ctE=(-8,0,0),omD=(8,-10,0),ctD=(-20,0,0),head=(-4,0,20*math.sin(t*1.7))));pose(DN,(-.35,1.35,.13),-45,**mix(parado(t),dict(head=(8*math.sin(t*5),0,0)),1))
    elif t<ini(26)-.2:vd=vi=False
    elif t<ini(28)-.15:
        pose(IN,(1.0,1.2,.13),170,**dict(omD=(-105+22*math.sin(t*19),0,0),ctD=(-25,0,0),omE=(-95,0,-10),ctE=(-15,0,0)));ham=False;pose(DN,(-1.1,1.15,.13),150,**mix(parado(t),dict(omE=(0,150,0),omD=(0,-150,0),ctE=(0,14,0),ctD=(0,-14,0)),ss(fim(27)-.1,fim(27)+.25,t)))
    elif t<ini(29)-.05:                 # dedo no teclado
        vi=False;g=ss(ini(28)-.1,ini(28)+.5,t);pose(DN,(.89,2.05,.13),150,**dict(omE=(-60-33*g,0,0),ctE=(-28+25*g,0,0),head=(4,0,-6)))
    elif t<ini(33)-.15:
        vi=False;g=ss(ini(31)+.15,ini(31)+.55,t);h=.5+.5*math.sin(t*8);pose(DN,(0,.73,.13),180,**mix({**SENTA,'omE':(-20,10,0),'omD':(-20,-10,0),'ctE':(-50,0,0),'ctD':(-50,0,0)},{**SENTA,'omE':(0,148+8*h,0),'omD':(0,-148-8*h,0),'ctE':(0,14,0),'ctD':(0,-14,0),'head':(-8,0,6*math.sin(t*5))},g))
    else:                                # os dois falam com a camera
        a=math.sin(t*5);ap=ss(ini(36)-.1,ini(36)+.2,t)*(1-ss(ini(37)-.2,ini(37)+.1,t));ac=ss(ini(39),ini(39)+.3,t)
        pI=mix(mix(parado(t),dict(omD=(-55+10*a,-16,0),ctD=(-70+12*a,0,0),omE=(-28,12,0),ctE=(-62-8*a,0,0),head=(4*a,0,5*math.sin(t*2.3))),1),dict(omD=(-88,-10,0),ctD=(10,0,0),head=(6,0,0)),ap)
        pI=mix(pI,dict(omD=(0,-146-10*math.sin(t*12),0),ctD=(0,-16,0)),ac);pose(IN,(.42,.12+.1,.13),-6,**pI)
        pose(DN,(-.42,.24,.13),8,**mix(mix(parado(t,1),dict(omE=(18,42,0),omD=(18,-42,0),ctE=(-95,0,55),ctD=(-95,0,-55),head=(6*max(0,math.sin(t*4)),0,-10)),1),dict(omE=(0,146+10*math.sin(t*12),0),ctE=(0,16,0)),ac))
        ver(GR['sofa'][1],False)
    fala=(ini(33)-.1<t) and any(a_<=t<=b_ for a_,b_ in I[33:]);IN['boca'].scale=(1,1,1+(2.2*abs(math.sin(t*17)) if fala else 0))
    ver(DN['objs'],vd);ver(IN['objs'],vi);ver(FF,vi and drill);ver(FM,vi and ham);ver(FC,vd and ct);BR.rotation_euler=(math.pi/2,t*40,0)
CXE=[e.name for n,e in CX if abs(e.location.x-SP[0][0])<.01];CXO={e.name:filhos(e) for n,e in CX};AMO=[filhos(e) for e in AMP];TUB=filhos(tub);LCD=filhos(lcd)
for o in bpy.data.objects:
    if o.name in('motor',):pass
S_=int(os.environ.get('S',2))
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=S_;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=False;sc.cycles.denoising_quality='BALANCED';sc.cycles.denoising_prefilter='FAST'
sc.cycles.max_bounces=2;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=1;sc.cycles.transmission_bounces=0;sc.cycles.sample_clamp_indirect=3;sc.cycles.use_fast_gi=True;sc.cycles.fast_gi_method='ADD';w.light_settings.ao_factor=.35;w.light_settings.distance=1.5
for m in bpy.data.materials:m.cycles.emission_sampling='NONE'
CN['x1'][2].cycles.emission_sampling='AUTO'
sc.render.use_persistent_data=True;sc.cycles.seed=3;sc.render.resolution_x=int(os.environ.get('LG',612));sc.render.resolution_y=sc.render.resolution_x*16//9
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.25
sc.frame_set(1)
if __name__=='__main__':
    od=os.environ.get('OUT','g');os.makedirs(od,exist_ok=True);arg=sys.argv[1]
    if arg=='proj':
        from bpy_extras.object_utils import world_to_camera_view as wc
        P=json.load(open('setas.json'));out={}
        for f in range(int(DUR*30)):
            t=f/30;at=[(i,a) for i,a in enumerate(P) if a['t0']<=t<a['t1']]
            if at:
                upd(t);bpy.context.view_layer.update();out[f]=[(i,*[round(v,4) for v in wc(sc,cam,Vector(a['p']))[:2]]) for i,a in at]
        json.dump(out,open('proj.json','w'));sys.exit()
    fr=[round(float(x)*30) for x in arg[1:].split(',')] if arg[0]=='t' else [int(x) for x in open(arg).read().split()]
    for f in fr:
        p=f'{od}/{f:05d}.jpg'
        if os.path.exists(p):continue
        t0=time.time();upd(f/30);sc.render.filepath=p;bpy.ops.render.render(write_still=True);print('QUADRO',f,round(time.time()-t0,1),flush=True)
