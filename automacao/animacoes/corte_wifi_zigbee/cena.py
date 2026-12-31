# Reel 3 da serie em corte: Wi-Fi x Zigbee x cabeada. Tres sobrados iguais, em corte, sobre a bancada da oficina.
import os,sys,math,random,json,time
A=os.path.dirname(os.path.abspath(__file__));N1=os.path.join(A,'..','corte_erro_narrado');sys.path.insert(0,A)
exec(open(N1+'/cena.py').read().split('# --- estrutura')[0].replace("/home/claude/w/automacao/animacoes",os.path.join(A,'..')))
from tempo import I,DUR
R=math.radians;ini=lambda i:I[i][0];fim=lambda i:I[i][1]
c2=open(N1+'/cena2.py').read()
def B(m):return m.node_tree.nodes['Principled BSDF']
def em(m,e):B(m).inputs['Emission Strength'].default_value=e
def ec(m,c):B(m).inputs['Emission Color'].default_value=(*c,1)
def vazio(n,loc=(0,0,0),pai=None):
    e=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(e);e.location=loc;e.parent=pai;return e
def box(n,x0,x1,y0,y1,z0,z1,m,b=.006):return cube(n,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),m,b)
def cl(n,loc,r,d,m,rot=(0,0,0),v=32):return cil(n,loc,r,d,m,rot,v)
W,D=1.7,2.6;FZ=[.25,2.95,5.65];HI=2.4;CX=[-4.0,0,4.0]
LAR=(1,.25,.01);VERDE=(.0,.85,.3);AZ=(.015,.25,1);VERM=(1,.02,.012);QT=(1,.66,.34)
asso=tex(mat('asso',(.4,.22,.1),.35,clearcoat=.25),'wood',(.23,.105,.045),(.38,.19,.085),2.2,.04);[n for n in asso.node_tree.nodes if n.type=='MAPPING'][0].inputs['Scale'].default_value=(9,.7,9)
banc=tex(mat('banc',(.3,.17,.08),.5,clearcoat=.15),'wood',(.13,.062,.028),(.3,.155,.07),1.1,.12);[n for n in banc.node_tree.nodes if n.type=='MAPPING'][0].inputs['Scale'].default_value=(.35,6,6)
marm=tex(mat('marm',(.8,.8,.8),.12,clearcoat=.4),'noise',(.45,.45,.46),(.86,.85,.83),2.2,0)
verdep=mat('verdep',(.055,.15,.13),.6);areia=mat('areia',(.6,.53,.44),.8);cinza=mat('cinzap',(.3,.32,.34),.7);latao=mat('latao',(.8,.55,.22),.25,metal=1);couro=mat('couro',(.42,.17,.06),.5,clearcoat=.15);bege=mat('bege',(.62,.55,.45),.95);graf=mat('graf',(.05,.055,.06),.4);forro=mat('forrob',(.85,.83,.8),.8);inox=mat('inox',(.55,.56,.58),.28,metal=1);ouro=mat('ouro',(1,.66,.16),.24,metal=1);bra2=mat('bra2',(.85,.85,.85),.35,clearcoat=.3);folh=mat('folhag',(.05,.22,.07),.5);laranja=mat('laranja',(.95,.3,.03),.5)
ceu=mat('ceuN',(0,0,0),emis=(.05,.12,.3),es=1);jan=mat('jl',(0,0,0),emis=(1,.7,.35),es=3)
# bancada e oficina ao fundo
box('banc',-16,16,-4.5,7.5,-.5,0,banc,.05)
for x in(-1.7,2.0):box('fr_',x-.012,x+.012,-4.52,7.5,-.02,.002,preto,0) if False else None
box('parO',-40,40,17,17.3,-12,30,mat('pf',(.03,.032,.036),.9),0)
for z in(4.5,9.0,13.5):box('prat',-12,12,14.5,16.8,z,z+.25,mat('pr%d'%z,(.1,.055,.03),.7),.02)
for i in range(46):
    z=random.choice((4.75,9.25,13.75));h=random.uniform(.6,2.6);x=random.uniform(-11.5,11.5);r=random.uniform(.25,.7);c=random.choice(((.12,.07,.04),(.05,.09,.08),(.16,.14,.11),(.03,.035,.04)));m=mat('ob',c,.6)
    (cl('ob',(x,15.6,z+h/2),r,h,m) if random.random()<.5 else box('ob',x-r,x+r,15,16.2,z,z+h,m,.03))
for i in range(30):   # luzes desfocadas
    x=random.uniform(-13,13);z=random.uniform(1.5,17);r=random.uniform(.16,.5);c=random.choice((QT,QT,(1,.5,.18),(.25,.85,.6)));o=cl('bk',(x,14.2-random.random(),z),r,.01,mat('bk',(0,0,0),emis=c,es=random.uniform(.35,1.0)),(math.pi/2,0,0),40);o.visible_shadow=False;o.visible_diffuse=False
# objetos de bancada
o=cl('planta',(-6.6,-1.6,.22),.22,4.2,bra2,(math.pi/2,0,.35));cl('lap',(6.7,-2.0,.09),.09,3,mat('lapis',(.95,.6,.05),.5),(math.pi/2,0,-.5),6)
o=cl('tr',(7.4,-.6,.28),.6,.5,mat('trena',(.95,.62,.03),.4))
box('desenho',-7.9,7.9,-3.0,4.6,.0,.012,mat('papel',(.05,.12,.2),.8),0)
lin=mat('lin',(.35,.5,.6),.9)
for i in range(33):x=-7.7+i*.48;box('l',x-.007,x+.007,-2.9,4.5,.012,.016,lin,0)
for i in range(16):y=-2.8+i*.48;box('l',-7.8,7.8,y-.007,y+.007,.012,.016,lin,0)
# casas
LM={};SL={};AL={};CO={};SW={};G={};RT={};HB={};TV={};SPN={}
def tela_mat(n):
    m=mat(n,(.01,.01,.012),.15,emis=(1,.5,.2),es=1);nt=m.node_tree;b=nt.nodes['Principled BSDF'];co=nt.nodes.new('ShaderNodeTexCoord');wv=nt.nodes.new('ShaderNodeTexNoise');wv.inputs['Scale'].default_value=1.3;r=nt.nodes.new('ShaderNodeValToRGB')
    for p,c in((.33,(.01,.03,.08,1)),(.47,(.03,.25,.3,1)),(.6,(.9,.35,.1,1)),(.72,(1,.75,.4,1))):e=r.color_ramp.elements.new(p);e.color=c
    r.color_ramp.elements.remove(r.color_ramp.elements[0]);nt.links.new(co.outputs['Object'],wv.inputs['Vector']);nt.links.new(wv.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Emission Color']);return m
import bmesh
def cortina(n,m,z0,z1,y):
    me=bpy.data.meshes.new(n);bm=bmesh.new();N=70;rows=[]
    for z in(z0,z1):rows.append([bm.verts.new((i/N,.035*math.sin(i*.8),z)) for i in range(N+1)])
    for i in range(N):bm.faces.new((rows[0][i],rows[0][i+1],rows[1][i+1],rows[1][i]))
    bm.to_mesh(me);bm.free();o=bpy.data.objects.new(n,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    o.location.y=y;return o
cort=mat('cort',(.72,.64,.52),.95)
def casa(h):
    c=CX[h];ant=set(bpy.data.objects);b=lambda n,x0,x1,*a:box(n,c+x0,c+x1,*a);k=lambda n,x,y,z,*a,**q:cl(n,(c+x,y,z),*a,**q)
    b('emb',-W-.32,W+.32,-.14,D+.32,.0,.12,nog,.02);b('l0',-W-.18,W+.18,0,D+.18,.12,.2,conc)
    for f,z in enumerate(FZ):
        b('pi',-W,W,.004,D,z-.05,z,(asso,marm,asso)[f],0);b('fo',-W,W,.02,D,z+HI,z+HI+.04,forro,0);b('la',-W-.18,W+.18,0,D+.18,z+HI+.08,z+HI+.25,conc)
        b('fu',-W,W,D,D+.18,z-.05,z+HI+.08,(verdep,areia,cinza)[f],0)
        for s in(-1,1):
            p,q=sorted((s*W,s*(W+.18)));b('pa',p,q,0,D+.18,z-.05,z+HI+.08,ext,.004);p,q=sorted((s*(W-.02),s*W));b('ri',p,q,.004,D,z,z+HI,(areia,bra2,areia)[f],0)
        LM[h,f]=mat('lm%d%d'%(h,f),(.9,.75,.5),.8,emis=QT,es=8);SL[h,f]=mat('sl%d%d'%(h,f),(0,0,0),emis=(1,.6,.28),es=8)
        b('sa',-W+.05,W-.05,D-.06,D-.03,z+HI-.05,z+HI-.02,SL[h,f],0)
        l=bpy.data.lights.new('al','AREA');l.size=1.6;l.color=(1,.74,.48);o=bpy.data.objects.new('al',l);o.location=(c,1.1,z+HI-.08);bpy.context.collection.objects.link(o);AL[h,f]=l
        SW[h,f]=mat('sw%d%d'%(h,f),(0,0,0),emis=VERDE,es=4);b('sp',1.12,1.42,D-.05,D-.005,z+1.12,z+1.56,bra2,.02)
        for i in range(2):b('st',1.17,1.37,D-.062,D-.05,z+1.17+i*.18,z+1.32+i*.18,preto,.01);b('sl',1.24,1.30,D-.068,D-.06,z+1.235+i*.18,z+1.255+i*.18,SW[h,f],0)
    # terraco
    zt=FZ[2]+HI+.25;b('pt',-W-.24,W+.24,-.06,D+.24,zt,zt+.1,ext,.01);b('dk',-W+.1,W-.1,.1,D-.1,zt+.1,zt+.14,asso,0)
    for x in(-1.2,1.2):
        b('ja',x-.35,x+.35,.35,.75,zt+.14,zt+.5,graf,.02)
        for i in range(16):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=1,location=(c+x+random.uniform(-.3,.3),.55+random.uniform(-.15,.15),zt+random.uniform(.5,.95)));o=bpy.context.object;o.scale=(.04,.015,.16);o.rotation_euler=(random.uniform(-.8,.8),random.uniform(-.8,.8),random.random()*6);o.data.materials.append(folh)
    # sala
    z=FZ[0];TV[h]=tela_mat('tl%d'%h);b('tb',-1.35,.55,D-.09,D-.02,z+.95,z+1.98,preto,.01);b('ts',-1.32,.52,D-.095,D-.09,z+.98,z+1.95,TV[h],0)
    b('mv',-1.5,1.55,D-.55,D-.05,z+.14,z+.56,nog,.012)
    for x in(-.75,0,.78):b('mf',x-.004,x+.004,D-.555,D-.55,z+.16,z+.54,preto,0)
    b('tap',-1.45,.9,.25,1.7,z,z+.015,bege,.005)
    for a,m,bv in(((-1.3,.55,.42,1.0,.18,.44),couro,.06),((-1.3,.55,.3,.5,.26,.8),couro,.07),((-1.45,-1.22,.3,1.0,.18,.6),couro,.06),((.47,.7,.3,1.0,.18,.6),couro,.06)):b('sf',a[0],a[1],a[2],a[3],z+a[4],z+a[5],m,bv)
    k('lb',1.4,.7,z+.02,.14,.03,latao);k('lh',1.4,.7,z+.8,.012,1.55,latao,v=10);k('la',1.4,.7,z+1.62,.17,.26,LM[h,0])
    k('pd',-.35,1.1,z+HI-.2,.008,.4,preto,v=8);k('pe',-.35,1.1,z+HI-.45,.2,.13,LM[h,0])
    # cozinha
    z=FZ[1];b('ar',-1.65,.9,D-.5,D,z,z+.85,nog,.01);b('ta',-1.67,.92,D-.53,D,z+.85,z+.9,marm,.005);b('ac',-1.65,.9,D-.3,D,z+1.55,z+2.2,nog,.01)
    for x in(-1.02,-.38,.26):b('fg',x-.004,x+.004,D-.505,D-.5,z+.05,z+.83,preto,0);b('fh',x-.004,x+.004,D-.305,D-.3,z+1.57,z+2.18,preto,0)
    b('le',-1.6,.85,D-.29,D-.27,z+1.53,z+1.55,SL[h,1],0)
    b('ilh',-1.15,.65,.75,1.3,z,z+.86,bra2,.01);b('ilt',-1.25,.75,.68,1.37,z+.86,z+.92,marm,.008)
    for x in(-.8,-.25,.3):
        k('bq',x,.45,z+.55,.15,.06,couro);k('bh',x,.45,z+.28,.02,.55,latao,v=10);k('bb',x,.45,z+.015,.13,.03,latao);k('pc',x,1.02,z+HI-.3,.006,.6,preto,v=8)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14,radius=.115,location=(c+x,1.02,z+HI-.68));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(LM[h,1])
    k('fr',.45,1.02,z+.98,.13,.1,mat('tig',(.75,.3,.1),.4))
    # quarto
    z=FZ[2];b('jn',-1.35,.55,D-.03,D-.02,z+.55,z+2.1,ceu,0)
    rr=random.Random(5)
    for i in range(26):x=rr.uniform(-1.3,.5);q=z+rr.uniform(.58,1.25);b('jp',x,x+.035,D-.035,D-.03,q,q+.05,jan,0)
    for a in((-1.4,.6,.5,.55),(-1.4,.6,2.1,2.15),(-1.4,-1.35,.5,2.15),(.55,.6,.5,2.15),(-.42,-.38,.55,2.1)):b('cx',a[0],a[1],D-.06,D-.01,z+a[2],z+a[3],preto,.004)
    b('tri',-1.6,.8,D-.26,D-.2,z+2.2,z+2.27,inox,.006);b('mot',-1.68,-1.5,D-.29,D-.17,z+2.1,z+2.3,bra2,.02)
    CO[h]=(cortina('cE',cort,z+.08,z+2.2,D-.23),cortina('cD',cort,z+.08,z+2.2,D-.23))
    b('ca',-1.45,.3,.55,1.55,z+.08,z+.3,nog,.02);b('co',-1.4,.25,.55,1.5,z+.3,z+.52,lencol,.07);b('mt',-1.42,-.3,.5,1.54,z+.44,z+.56,mant,.05);b('cb',.3,.4,.5,1.6,z,z+1.05,tec2,.04)
    for y in(.8,1.25):b('tv_',-.02,.26,y-.2,y+.2,z+.52,z+.66,lencol,.06)
    b('cr',.55,.95,.85,1.25,z,z+.42,nog,.01);k('ab',.75,1.05,z+.68,.13,.2,LM[h,2]);k('aq',.75,1.05,z+.5,.02,.18,latao,v=10)
    # roteador (sobre o movel)
    r=vazio('rt',(c+.95,D-.34,FZ[0]+.56));ps=[cube('rb',(0,0,.075),(.27,.13,.055),preto,.03)]
    led=mat('rl%d'%h,(0,0,0),emis=AZ,es=8)
    for x in(-.24,-.08,.08,.24):q=cl('an',(x,.09,.3),.018,.42,preto,(0,x*.7,0),12);ps.append(q)
    for i in range(6):ps.append(cube('ld',(-.15+i*.06,-.132,.08),(.013,.004,.009),led,0))
    for q in ps:q.parent=r
    RT[h]=(r,led,ps);r.scale=(1.25,)*3
    if h==1:                       # central Zigbee
        e=vazio('hb',(c+.28,D-.4,FZ[0]+.56));an=mat('hbl',(0,0,0),emis=VERDE,es=8);q=[cl('h0',(0,0,.06),.17,.11,bra2,v=48),cl('h1',(0,0,.118),.13,.012,an,v=48),cl('h2',(0,0,.124),.105,.012,bra2,v=48)]
        bpy.ops.object.select_all(action='DESELECT')
        for o in q:o.parent=e
        HB['o'],HB['l'],HB['p']=e,an,q;e.scale=(1.2,)*3
    G[h]=[o for o in bpy.data.objects if o not in ant and o.type in('MESH','LIGHT','CURVE')]
for h in range(3):casa(h)
# rodinha de carregando na tela da casa 1
SP=[]
for i in range(10):
    a=i*2*math.pi/10;m=mat('sp%d'%i,(0,0,0),emis=(1,1,1),es=1);SP.append((cl('spn',(CX[0]-.4+.19*math.sin(a),D-.11,FZ[0]+1.46+.19*math.cos(a)),.028,.008,m,(math.pi/2,0,0),16),m))
TX=box('txe',CX[0]-1.32,CX[0]+.52,D-.1,D-.097,FZ[0]+.98,FZ[0]+1.95,mat('txe',(.01,.012,.016),.2),0)
# pontos da rede (locais)
PT=[(1.27,D-.12,FZ[0]+1.34),(-.35,1.0,FZ[0]+1.95),(-1.45,D-.15,FZ[0]+.95),(1.27,D-.12,FZ[1]+1.34),(-.25,.95,FZ[1]+1.75),(-1.45,D-.35,FZ[1]+1.25),(1.27,D-.12,FZ[2]+1.34),(.75,.95,FZ[2]+.8),(-1.5,D-.3,FZ[2]+2.15)]
CN={};YB=YF=0
def fio(n,pts,cor,r,es,lado=1):
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;cu.use_fill_caps=True;s=cu.splines.new('POLY');s.points.add(len(pts)-1)
    for p,c in zip(s.points,pts):p.co=(*c,1)
    m=mat('f'+n,(0,0,0),.5,emis=cor,es=es);o=bpy.data.objects.new(n,cu);bpy.context.collection.objects.link(o);cu.materials.append(m);cu.bevel_factor_mapping_end='SPLINE';o.visible_shadow=False;CN[n]=(o,cu,m,[Vector(p) for p in pts]);return n
def arco(a,b,fr=.9,up=.0,n=24):   # sai do aparelho, passa na frente do corte e volta
    a,b=Vector(a),Vector(b);r=[]
    for i in range(n+1):u=i/n;p=a.lerp(b,u);w=math.sin(math.pi*u);p.y-=fr*w*(1.6+abs(a.z-b.z)*.12);p.z+=up*w;p.x+=0;r.append(p)
    return r
off=lambda h,p:(CX[h]+p[0],p[1],p[2])
rot=(.95,D-.5,FZ[0]+.85);hub=(.28,D-.5,FZ[0]+.72)
WF=[fio('w%d'%i,arco(off(0,rot),off(0,p),1.05 if i>2 else .5,.1*((i%3)-1)),AZ,.026,1.1) for i,p in enumerate(PT)]
ED=[(-1,0),(-1,1),(0,1),(1,2),(0,3),(1,4),(2,5),(3,4),(4,5),(3,6),(4,7),(5,8),(6,7),(7,8)]
P_=lambda h,i:off(h,hub if i<0 else PT[i])
ZG=[fio('z%d'%i,arco(P_(1,a),P_(1,b_),.75 if abs(P_(1,a)[2]-P_(1,b_)[2])>1.2 else .3),VERDE,.026,1.0) for i,(a,b_) in enumerate(ED)]
q=(CX[2]+1.45,D-.03,FZ[0]+.9);CB=[]
for i,p in enumerate(PT):
    x,y,z=off(2,p);xs=CX[2]+W-.08-.05*(i%3);yy=.1+.07*(i//3);zc=FZ[i//3]+HI-.12-.05*(i%3)
    CB.append(fio('c%d'%i,[Vector(q_) for q_ in((xs,yy,.9),(xs,yy,zc),(xs,y,zc),(x,y,zc),(x,y,z))],LAR,.026,.75))
QD=[box('qd',CX[2]+1.02,CX[2]+1.68,.02,.16,FZ[0]+.25,FZ[0]+.95,bra2,.02)]+[box('dj',CX[2]+1.09+i*.09,CX[2]+1.16+i*.09,.0,.03,FZ[0]+.5,FZ[0]+.72,preto,.005) for i in range(6)]
# marcadores nos pontos
MK={}
for h,cor in((0,AZ),(1,VERDE),(2,LAR)):
    m=mat('mk%d'%h,(0,0,0),emis=cor,es=1.6);L_=[]
    for p in PT:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=18,ring_count=10,radius=.062,location=off(h,(p[0],p[1]-.03,p[2])));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(m);o.visible_shadow=False;L_.append(o)
    MK[h]=(L_,m)
pk=mat('pk',(0,0,0),emis=(.25,1,.5),es=5);pw=mat('pw',(0,0,0),emis=(.25,.6,1),es=5);PK=[]
for i in range(26):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=.05,location=(0,0,-9));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(pk);o.visible_shadow=False;PK.append(o)
AN=[]
for i in range(8):
    bpy.ops.mesh.primitive_torus_add(major_radius=.2,minor_radius=.009,major_segments=56,minor_segments=8,rotation=(math.pi/2,0,0));o=bpy.context.object;bpy.ops.object.transform_apply(rotation=True);m=mat('an%d'%i,(0,0,0),emis=VERDE,es=5);o.data.materials.append(m);o.visible_shadow=False;AN.append((o,m))
# aparelhos que chegam
EX=[];sc_=lambda n,c:mat(n,(0,0,0),emis=c,es=.55)
def ap(n,loc,rz,ps):
    e=vazio(n,loc);e.rotation_euler=(0,0,rz)
    for o in ps:o.parent=e
    EX.append((e,ps,fio('x'+n,arco(off(0,rot),loc,.25,.12),VERM,.022,1.1)))
x0,z0=CX[0],FZ[0]
ap('cel',(x0-.0,.55,z0+1.05),.15,[cube('a',(0,0,0),(.13,.014,.26),preto,.025),cube('a',(0,-.016,0),(.118,.002,.235),sc_('s1',(.15,.5,1)),0)])
ap('note',(x0-.75,.55,z0+.62),-.2,[cube('a',(0,0,0),(.3,.2,.014),inox,.01),cube('a',(0,.2,.2),(.3,.012,.2),inox,.01),cube('a',(0,.186,.2),(.28,.002,.18),sc_('s2',(.9,.55,.25)),0)])
ap('game',(x0+.2,.45,z0+.42),.2,[cube('a',(0,0,0),(.24,.07,.05),bra2,.045),cl('a',(-.13,-.075,.0),.035,.03,preto,(math.pi/2,0,0)),cl('a',(.13,-.075,.0),.035,.03,graf,(math.pi/2,0,0)),cube('a',(-.2,-.01,-.09),(.05,.055,.08),bra2,.045),cube('a',(.2,-.01,-.09),(.05,.055,.08),bra2,.045)])
ap('tab',(x0-.75,.6,z0+1.45),-.25,[cube('a',(0,0,0),(.27,.014,.19),graf,.02),cube('a',(0,-.016,0),(.25,.002,.17),sc_('s3',(.3,.9,.6)),0)])
ap('cel2',(x0+.55,.5,z0+1.62),-.2,[cube('a',(0,0,0),(.12,.014,.24),mat('rs',(.5,.1,.12),.3),.025),cube('a',(0,-.016,0),(.108,.002,.215),sc_('s4',(1,.35,.6)),0)])
# moedas
MO=[]
def pilha(x,n,y=-1.0,r=.34):
    L_=[]
    for i in range(n):a=random.uniform(-.03,.03);L_.append((cl('mo',(x+a,y+random.uniform(-.03,.03),.075+i*.115),r,.1,ouro,v=40),.075+i*.115))
    MO.append(L_)
pilha(CX[0],7);pilha(CX[1],7);pilha(CX[2]-.42,7);pilha(CX[2]+.42,7)
# obra na casa 3
OB=[]
for i in range(34):
    r=random.uniform(.05,.15);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=r,location=(CX[2]+random.uniform(-1.2,1.2)*random.random(),-.35-random.random()*.5+.0,.02+r*.6));o=bpy.context.object;o.rotation_euler=(random.random()*3,random.random()*3,0);o.data.materials.append(random.choice((br,conc,gesso)));OB.append(o)
bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=.24,radius2=.04,depth=.62,location=(CX[2]+1.55,-.6,.35));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(laranja);OB+=[o,cl('cf',(CX[2]+1.55,-.6,.42),.135,.1,bra2),box('cb',CX[2]+1.27,CX[2]+1.83,-.88,-.32,.0,.05,laranja,.02)]
for z in FZ:
    for i in range(3):x=CX[2]+(-1.0,.3,.95)[i];OB.append(box('rg',x-.09,x+.09,D-.02,D-.004,z+.3,z+2.2,br,.004))
X1=mat('xis',(.9,.02,.02),.4,emis=(1,.02,.01),es=.9);XE=vazio('xe',(CX[1]+.95,D-.75,FZ[0]+.95));XX=[]
for s in(-1,1):o=cube('x',(0,0,0),(.045,.03,.3),X1,.01);o.rotation_euler=(0,s*.78,0);o.parent=XE;XX.append(o)
# pessoas
P=c2.split('# --- pessoas',1)[1].split('# --- luz',1)[0]
P=P.replace("DN=pessoa('dono',(.16,.27,.42),(.36,.29,.2),(.5,.33,.2),(.62,.36,.23),(.05,.028,.018))","DN=pessoa('dono',(.1,.2,.42),(.45,.38,.28),(.7,.66,.6),(.62,.36,.23),(.05,.028,.018))")
P=P.replace('(.035,-.06,.245),hr,(1.4,1,.62)','(.042,-.05,.222),hr,(1.2,.95,.9)').replace('(-.04,-.055,.24),hr,(1.2,1,.6)','(-.046,-.048,.22),hr,(1.15,.95,.9)')
exec('# '+P)
VI=pessoa('vis',(.85,.42,.08),(.1,.12,.18),(.12,.06,.04),(.42,.22,.13),(.02,.012,.01))
hr=mat('cabv',(.02,.012,.01),.6);h_=VI['head']
for i in range(26):a=random.random()*6.28;b_=random.uniform(-.2,1.35);esf(.052,(.125*math.cos(a)*math.cos(b_),.045+.11*math.sin(a)*math.cos(b_)*(1 if math.sin(a)>0 else .15),.15+.14*math.sin(b_)),hr,(1,1,1),h_)
for s in(-1,1):esf(.012,(s*.112,-.01,.07),latao,(1,1,1),h_)
VI['objs']=[o for o in bpy.data.objects if o.type=='MESH' and any(p==VI['root'] for p in cadeia(o))]
def boca(J,nm,tr):
    cu=bpy.data.curves.new('sor','CURVE');cu.dimensions='3D';cu.bevel_depth=.0058;cu.bevel_resolution=3;cu.use_fill_caps=True;sp_=cu.splines.new('POLY');sp_.points.add(14)
    for q_,i_ in zip(sp_.points,range(15)):x_=-.043+.086*i_/14;q_.co=(x_,-.1115+4.2*x_*x_,(.068+9.5*x_*x_) if not tr else (.084-7.5*x_*x_),1)
    o=bpy.data.objects.new('sorriso',cu);bpy.context.collection.objects.link(o);cu.materials.append(J['boca'].data.materials[0]);o.parent=J['head'];return o
for J,nm in((DN,'dono'),(IN,'inst'),(VI,'vis')):
    J['sor']=boca(J,nm,0);J['tri']=boca(J,nm,1);J['objs'].append(esf(.06,(0,-.005,.56),mat(nm+'gl',(.92,.9,.86),.8),(1.15,1.05,.4),J['torso']))
IN['objs']=[o for o in IN['objs'] if o not in FF+FM];DN['objs']=[o for o in DN['objs'] if o not in FC]
IN['bz0']=IN['boca'].location.z;GE=5.6;IN['root'].scale=(GE,)*3
# logo no peito do instalador: faixa clara
# luz
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];LZ={}
exec('def luz'+c2.split('def luz',1)[1].split("R=math.radians",1)[0])
luz('fr','AREA',(-5,-15,13),(R(55),0,R(-18)),(1,.9,.78),7);luz('fr2','AREA',(8,-12,6),(R(72),0,R(33)),(.7,.85,1),6);luz('rim','AREA',(9,9,13),(R(-50),0,R(40)),(.35,.95,.7),5);luz('rim2','AREA',(-10,9,12),(R(-50),0,R(-40)),(1,.6,.3),5)
bg.inputs[0].default_value=(.05,.07,.1,1);bg.inputs[1].default_value=.7
cd=bpy.data.cameras.new('cam');cd.lens=50;cd.sensor_fit='VERTICAL';cd.sensor_height=36;cam=bpy.data.objects.new('cam',cd);bpy.context.collection.objects.link(cam);sc.camera=cam
K=.13;a_,b_,c_=CX;Z0,Z1,Z2=FZ;m_=(a_+b_)/2
SH=[(0,(m_+.6,-21,6.6),(m_,1,4.6),(m_+.2,-19.6,6.2),(m_,1,4.5)),
(ini(1)-K,(m_-1.2,-13.5,3.2),(m_,0,1.75),(m_+.3,-12.4,2.9),(m_,0,1.7)),
(ini(2)-K,(a_+.9,-9.4,2.6),(a_+.1,1.2,2.15),(a_+.4,-8.0,2.3),(a_+.15,1.2,1.9)),
(ini(3)-K,(a_+.1,-4.4,1.9),(a_+.3,1.6,1.55),(a_+.2,-3.9,1.85),(a_+.32,1.6,1.6)),
(ini(4)-K,(m_+1.6,-23,8.6),(m_,2.5,7.5),(m_-.6,-21,8.2),(m_,2.5,8.0)),
(ini(5)-K,(a_-1.6,-14.6,5.4),(a_,1,4.5),(a_+.8,-13.6,5.0),(a_,1,4.45)),
(ini(6)-K,(a_+.9,-6.2,7.2),(a_-.1,1.4,6.75),(a_+.5,-5.6,4.4),(a_-.1,1.4,4.1)),
(ini(7)-K,(a_+.2,-2.6,2.0),(a_+.85,2.2,1.25),(a_+.65,-1.5,1.65),(a_+.95,2.2,1.05)),
(ini(8)-K,(a_-.7,-5.6,2.1),(a_+.05,1.2,1.35),(a_+.4,-4.8,1.8),(a_+.1,1.2,1.35)),
(ini(9)-K,(a_+.65,-1.6,1.6),(a_+.95,2.2,1.05),(a_+.85,-.7,1.45),(a_+.95,2.2,1.05)),
(ini(10)-K,(a_-.7,-3.8,Z1+1.75),(a_+.55,1.6,Z1+1.15),(a_-.2,-3.0,Z1+1.6),(a_+.75,1.8,Z1+1.2)),
(ini(11)-K,(a_+.3,-4.6,Z2+1.6),(a_-.75,2.2,Z2+1.3),(a_+.0,-4.0,Z2+1.5),(a_-.8,2.2,Z2+1.35)),
(ini(12)-K,(a_+.6,-4.6,2.0),(a_-.25,1.9,1.45),(a_+.2,-3.9,1.8),(a_-.2,1.9,1.45)),
(ini(13)-K,(a_+.4,-13.6,5.0),(a_,1,4.5),(b_+.5,-13.0,4.9),(b_,1,4.45)),
(ini(14)-K,(b_-.5,-.8,2.15),(b_+.35,2.1,.98),(b_+.05,.75,1.6),(b_+.32,2.1,.95)),
(ini(15)-K,(b_+1.5,-14.2,5.6),(b_,1,4.5),(b_-.8,-13.2,5.0),(b_,1,4.45)),
(ini(16)-K,(b_+.3,-1.6,1.8),(b_+1.2,2.5,1.55),(b_+.75,-.4,1.7),(b_+1.25,2.5,1.58)),
(ini(17)-K,(b_+.6,-7.6,1.9),(b_,1.2,1.7),(b_-.4,-7.6,7.1),(b_,1.2,6.9)),
(ini(18)-K,(b_-1.8,-13.0,6.4),(b_,1,4.6),(b_+.6,-13.8,5.2),(b_,1,4.5)),
(ini(19)-K,(b_+.5,-2.6,1.9),(b_+.85,2.1,1.2),(b_+.7,-1.9,1.75),(b_+.9,2.1,1.15)),
(ini(20)-K,(b_-.8,-6.6,2.3),(b_+.2,1.5,1.4),(b_-.5,-12.5,4.6),(b_,1.2,4.2)),
(ini(21)-K,(c_+.9,-15.5,5.6),(c_,1,4.5),(c_+.5,-14.4,5.2),(c_,1,4.45)),
(ini(22)-K,(c_-.9,-8.2,2.3),(c_+.15,1,2.1),(c_+.7,-8.0,6.6),(c_,1,6.2)),
(ini(23)-K,(c_-1.3,-8.6,2.3),(c_+.1,-.4,1.05),(c_+.2,-7.6,2.0),(c_+.1,-.4,.95)),
(ini(24)-K,(b_-1.3,-7.2,2.5),(b_-.1,1.4,1.6),(b_+.5,-13.6,4.9),(b_,1.2,4.4)),
(ini(25)-K,(1.8,-30,10.0),(0,1.5,7.0),(.3,-29,9.4),(0,1.5,6.9)),
(ini(26)-.05,(.3,-28,8.6),(0,1.5,6.3),(-.3,-27.5,8.3),(0,1.5,6.2)),
(ini(27)-K,(-1.5,-7.5,13.3),(0,4.6,11.6),(.4,-5.2,12.7),(0,4.6,11.9)),
(ini(28)-K,(.6,-29.5,9.2),(0,1.5,7.6),(-.3,-28.3,8.9),(0,1.5,7.5)),(DUR+1,)]
rnd=[random.random() for _ in range(4000)]
def cint(t,s=0):i=int(t*5)+s*97;return rnd[i%4000]
BR_=dict(omE=(-22,30,0),omD=(-22,-30,0),ctE=(-70,0,48),ctD=(-70,0,-48))   # maos na cintura / bracos fechados
def anel(L_,c,cor,n,v,al,cr,t,s0=1,e=4,fr=.0):
    for j in range(n):ph=(t*v+j/n)%1;L_.append(((c[0],c[1]-fr-al*ph,c[2]),s0+cr*ph,cor,e,1-ph))
def upd(t):
    k=max(i for i in range(len(SH)-1) if SH[i][0]<=t+1e-6);s=SH[k];t0,t1=s[0],SH[k+1][0];u=(t-t0)/(t1-t0)
    if k==13:u=ss(.12,.8,u)
    elif k==17:u=ss(-.05,1.0,u)
    elif k in(20,24):u=ss(.15,1.0,u)
    else:u=u*.7+.3*u*u*(3-2*u)
    p=Vector(s[1]).lerp(Vector(s[3]),u);a=Vector(s[2]).lerp(Vector(s[4]),u);T_=lambda i:t>=ini(i)-K;E=lambda i,j=None:T_(i) and not T_(j if j else i+1)
    if E(9):q=.012;a+=Vector((math.sin(t*70)*q,0,math.cos(t*63)*q))
    cam.location=p;cam.rotation_euler=(a-p).to_track_quat('-Z','Y').to_euler()
    v3=T_(21) and not E(24);LZ['fr'].energy=900 if not E(4) and not T_(25) else 2300;LZ['fr2'].energy=330 if not T_(25) else 900;LZ['rim'].energy=700;LZ['rim2'].energy=700
    vis=[k in(0,1,2,3,4,5,6,7,8,9,10,11,12,13) or T_(25),k in(0,1,4) or T_(13) and not E(21,24) or T_(25),v3]
    for h in range(3):ver(G[h],vis[h])
    # luzes de cada comodo
    lv={(h,f):1. for h in range(3) for f in range(3)}
    if t<ini(3)-K:
        for f in range(3):lv[0,f]=(0 if cint(t,f)<.42 else 1.) if (t>.2) else 1
    if E(4):
        for f in range(3):lv[0,f]=(.05 if cint(t,f)<.3 else .8)
    if E(3):lv[0,0]=.75
    if E(9):lv[0,0]=.35+.5*(cint(t,1)>.5)
    if E(10):lv[0,1]=.0
    if E(12):lv[0,0]=.5+.4*(cint(t,1)>.6)
    if E(13):lv[0,1]=0;lv[0,0]=.4;lv[0,2]=.3
    if E(19):lv[1,0]=.85
    if E(20):
        tp=ini(20)+.55
        for f in range(3):d=t-tp-.12*f;lv[1,f]=1-ss(0,.1,d)+ss(.62,.75,d-.1*f)
    if E(24):
        for f in range(3):lv[1,f]=1-.0*f
    if T_(25):lv[0,0]=lv[0,1]=lv[0,2]=.6 if not T_(27) else .4
    pane=t<ini(3)-K or E(4)
    for (h,f),x in lv.items():
        pn=pane and h==0;ec(LM[h,f],(1,.12,.05) if pn else QT);ec(SL[h,f],(1,.03,.02) if pn else (1,.6,.28));AL[h,f].color=(1,.16,.1) if pn else (1,.74,.48)
        em(LM[h,f],.15+(1.6 if pn else 7.5)*x);em(SL[h,f],(1.6 if pn else 7)*x);AL[h,f].energy=.4+(95 if pn else 46)*x
    red=(h_:=(t<ini(5)-K or E(9,13)));cl_=VERM if red else AZ;ec(RT[0][1],cl_);em(RT[0][1],3 if not E(9,13) or cint(t)>.4 else 1);ec(MK[0][1],cl_)
    for f in range(3):ec(SW[0,f],VERM if red else VERDE)
    # moedas
    for i,L_ in enumerate(MO):
        on=(E(1) or (i<2 and E(0) and False)) if i<2 else (T_(23) and not T_(24))
        for j,(o,z) in enumerate(L_):
            tt=(ini(1)+.15+.07*j+.0*i) if i<2 else (ini(23)-.05+.05*j if i==2 else ini(23)+.55+.07*j)
            v=on and t>=tt-.01;ver([o],v)
            if v:u=min(1,(t-tt)/.22);o.location.z=z+(1-u*u)*2.2
    # rede Wi-Fi
    vw=E(5,10) or E(13);gw=ss(ini(5)-.05,fim(5)+.1,t)
    for i,n in enumerate(WF):
        o,cu,m,_=CN[n];x=min(1,max(0,(gw*1.6-i*.07))) if E(5) else 1;ver([o],vw and x>.01);cu.bevel_factor_end=x;ec(m,VERM if E(9) or E(13) else AZ);em(m,(1.1 if not E(9) else .35+1.0*(cint(t,i)>.4)))
    ver(MK[0][0],E(5,10) or E(10,13))
    if E(5,7):
        for i,o in enumerate(MK[0][0]):o.scale=(1+.35*max(0,math.sin(t*6-i*.7)),)*3
    for i,(e,ps,n) in enumerate(EX):
        x=pop(ini(8)+.05+(.0,.95,1.55,2.0,2.45)[i] if i else ini(8)-.05,t,.35);x=x if E(8,10) else 0;ver(ps,x>.01 and not E(9));e.scale=(max(.01,x)*1.15,)*3;e.location.z=e.get('z0',e.location.z) if 'z0' in e else e.location.z
        if 'z0' not in e:e['z0']=e.location.z
        e.location.z=e['z0']+.03*math.sin(t*3+i*1.3);e.rotation_euler.y=.06*math.sin(t*2.3+i)
        o,cu,m,_=CN[n];ver([o],x>.3);cu.bevel_factor_end=min(1,max(.02,x));em(m,1.1)
    r=RT[0][0];q=1 if E(9) else .25 if E(8) and t>ini(8)+1.6 else 0;r.rotation_euler=(0,q*.09*math.sin(t*46),q*.05*math.sin(t*39));r.location.z=FZ[0]+.56+q*.02*abs(math.sin(t*31))
    # rede Zigbee
    vz=E(15) or E(17,19) or E(20) or E(24) or E(13) and t>ini(13)+.9;gz=ss(ini(15)-.05,ini(15)+1.9,t) if T_(15) else (1 if vz else 0)
    for i,n in enumerate(ZG):
        o,cu,m,_=CN[n];x=min(1,max(0,gz*2.0-i*.075)) if E(15) else gz;ver([o],vz and x>.01);cu.bevel_factor_end=x;em(m,(.7+1.3*max(0,math.sin(t*7-i*.8)) if E(18) else .5 if E(24) else .5 if E(17) else 1.05))
    ver(MK[1][0],vz or E(16) or E(14) and False);em(HB['l'],1.8+.8*math.sin(t*6))
    for i,o in enumerate(MK[1][0]):o.scale=(1,)*3
    # caminho do sinal
    SEQ=[-1,0,3,4,7,8];cam_=[]
    if E(17):
        u=ss(ini(17)-.05,fim(17)+.1,t)*(len(SEQ)-1);i=min(int(u),len(SEQ)-2)
        for j in range(len(SEQ)):
            if SEQ[j]>=0:o=MK[1][0][SEQ[j]];o.scale=(1+1.6*max(0,1-abs(u-j)*2.2)+(.6 if u>j else 0),)*3
    # pacotes
    pt=[]
    def anda_(n,u,rev=False):
        L_=CN[n][3];u=(1-u if rev else u)*(len(L_)-1);i=min(int(u),len(L_)-2);return L_[i].lerp(L_[i+1],u-i)
    if E(17):
        for g_ in range(6):
            q=u-g_*.05
            if q>0:
                i=min(int(q),len(SEQ)-2);A_,B_=SEQ[i],SEQ[i+1];j=next(z for z,e in enumerate(ED) if set(e)=={A_,B_});pt.append((anda_(ZG[j],q-i,ED[j][0]!=A_),pk,2.0-.25*g_))
    elif E(15) and t>ini(15)+1.4 or E(18) or E(24) or E(20):
        for i in range(len(ZG)):pt.append((anda_(ZG[i],(t*.8+i*.37)%1),pk,1.15))
    elif E(6,8):
        for i in range(9):
            for z in(0,.5):pt.append((anda_(WF[i],(t*1.0+i*.31+z)%1,True),pw,1.1))
    elif E(8):
        for i in range(9):pt.append((anda_(WF[i],(t*1.5+i*.31)%1,True),pw,1.1))
        for i,(e,ps,n) in enumerate(EX):
            if not ps[0].hide_render:
                for z in(0,.33,.66):pt.append((anda_(n,(t*1.7+z)%1,True),pw,1.0))
    for i,o in enumerate(PK):
        v=i<len(pt);ver([o],v)
        if v:o.location=pt[i][0];o.scale=(pt[i][2],)*3;o.data.materials[0]=pt[i][1]
    # aneis
    AT=[]
    if E(14):anel(AT,(CX[1]+.28,D-.62,FZ[0]+.72),VERDE,5,.8,.9,3.0,t,.9,1.1)
    if E(16):anel(AT,(CX[1]+1.27,D-.1,FZ[0]+1.34),VERDE,4,.9,.35,1.8,t,1.0,1.1)
    if E(9):anel(AT,(CX[0]+.95,D-.55,FZ[0]+.75),VERM,3,1.3,.5,2.0,t,1.2,1.2)
    for i,(o,m) in enumerate(AN):
        v=i<len(AT);ver([o],v)
        if v:l_,s_,c0,e1,al=AT[i];o.location=l_;o.scale=(s_,)*3;ec(m,c0);em(m,e1);B(m).inputs['Alpha'].default_value=max(0,al)
    # internet cai na casa 2
    of=E(19,21) or False;xx=pop(ini(19)+.25,t,.3) if E(19) else 1;ver(XX,of and xx>.02);XE.scale=(max(.01,xx),)*3;em(RT[1][1],0 if of else 8);ec(RT[1][1],AZ)
    # cabeada
    vc=T_(22) and not E(24);gc=ss(ini(22)-.1,fim(22),t)
    for i,n in enumerate(CB):
        o,cu,m,_=CN[n];x=min(1,max(0,gc*1.7-i*.08)) if E(22) else 1;ver([o],vc and x>.01);cu.bevel_factor_end=x
    ver(MK[2][0],vc and (gc>.9 or T_(23)));ver(QD,vis[2]);ver(OB,E(23))
    # cortinas
    for h in range(3):
        z=.22
        if h==0:
            if E(11):x=ss(ini(11)-.1,ini(11)+.55,t);z=.22+.42*x+(.012*math.sin(t*50) if x>=1 else 0)
            elif t<ini(5)-K:z=.45+.12*math.sin(t*9)
            elif T_(12):z=.64
        if h==1 and E(24):z=.22+.93*ss(ini(24)+1.4,ini(24)+2.8,t)
        e,d=CO[h];e.location.x=CX[h]-1.6;e.scale=(z,1,1);d.location.x=CX[h]+.8;d.scale=(-(z if h or not E(11) else .22+.25*ss(ini(11)-.1,ini(11)+.4,t)),1,1)
    vt=E(12);ver([TX],vt);
    for i,(o,m) in enumerate(SP):ver([o],vt);em(m,.05+2.2*max(0,1-((t*1.1*10-i)%10)/7))
    for h in range(3):em(TV[h],(1.0+.2*math.sin(t*5+h))*(.12 if h==0 and pane and lv[0,0]<.5 else 1))
    # atuacao
    vd=vv=vi=False;beat=math.sin(t*6.5);tri=False;abre=False
    if k in(0,1):vd=vv=True;pose(DN,(CX[0]+.85,1.5,FZ[0]),180-25,**mix(parado(t),dict(omD=(-80-12*max(0,math.sin(t*14)),-8,0),ctD=(-12,0,0),head=(-6,0,20*math.sin(t*3))),1));pose(VI,(CX[1]-.45,.62,FZ[0]),180,**{**SENTA,'omE':(-20,24,0),'omD':(-20,-24,0),'ctE':(-50,0,0),'ctD':(-50,0,0)});tri=True
    elif k==2:vd=True;tri=True;q=max(0,math.sin(t*16));pose(DN,(CX[0]+1.1,1.75,FZ[0]),180-14,**mix(parado(t),dict(omD=(-86-10*q,-4,0),ctD=(-6+18*q,0,0),torso=(4+3*q,0,0),head=(-4,0,14*math.sin(t*5)),omE=(-10,34,0),ctE=(-80,0,45)),1))
    elif k==3:vd=True;tri=True;q=ss(ini(3)-K,ini(3)+.25,t);pose(DN,(CX[0]+.3,1.3,FZ[0]),180*(1-q)+4,**mix(parado(t),dict(omE=(-18,32,0),omD=(-18,-32,0),ctE=(-82,-28,0),ctD=(-82,28,0),head=(-3,10*math.sin(t*3),0),torso=(-3,0,0)),q))
    elif k==4:vi=vd=vv=True;tri=True;pose(DN,(CX[0]+.3,1.3,FZ[0]),4,**parado(t));pose(VI,(CX[1]-.45,.62,FZ[0]),180,**SENTA)
    elif k==5:vd=True;pose(DN,(CX[0]+.3,1.3,FZ[1]),170,**parado(t));pose(DN,(CX[0]+1.0,1.1,FZ[0]),10,**parado(t))
    elif k==8:pass
    elif k==10:
        vd=True;tri=True;q=max(0,math.sin((t-ini(10))*9)) if t<fim(10)-.3 else 0;z=ss(fim(10)-.45,fim(10)-.1,t);pose(DN,(CX[0]+1.1,1.75,FZ[1]),180-14+110*z*.6,**mix(dict(omD=(-86-9*q,-4,0),ctD=(-6+16*q,0,0),torso=(4,0,0),head=(-4,0,-8),omE=(-10,14,0),ctE=(-20,0,0)),dict(omE=(-18,32,0),omD=(-18,-32,0),ctE=(-82,-28,0),ctD=(-82,28,0),head=(-3,8,-20)),z))
    elif k==12:vd=True;tri=True;q=ss(ini(12),ini(12)+.4,t);pose(DN,(CX[0]+.62,1.35,FZ[0]),165-130*q,**mix(parado(t),dict(omE=(-20,142,0),omD=(-20,-142,0),ctE=(0,78,0),ctD=(0,-78,0),head=(6,9*math.sin(t*5),0)),q))
    elif k==13:vv=vd=True;tri=True;pose(DN,(CX[0]+.62,1.35,FZ[0]),20,**mix(parado(t),BR_,1));pose(VI,(CX[1]-.45,.62,FZ[0]),180,**{**SENTA,'head':(0,0,20)})
    elif k in(15,18,17):vv=True;pose(VI,(CX[1]+.2,1.45,FZ[1]),14,**mix(parado(t),dict(omD=(-50,-16,0),ctD=(-95,0,0),omE=(-14,10,0),ctE=(-30,0,0),head=(3,0,8*math.sin(t*1.6))),1))
    elif k==20:
        vv=True;tp=ini(20)+.55;q=ss(ini(20)-.1,tp-.05,t);z=ss(tp+1.1,tp+1.5,t);pose(VI,(CX[1]+1.1,1.72,FZ[0]),180-14+150*z,**mix(mix(parado(t),dict(omD=(-86,-4,0),ctD=(-4,0,0),torso=(4,0,0)),q),dict(omE=(-20,150+8*beat,0),omD=(-20,-150-8*beat,0),ctE=(0,14,0),ctD=(0,-14,0),head=(-6,0,0)),z))
    elif k==24:vv=True;pose(VI,(CX[1]-.45,.62,FZ[0]),180,**{**SENTA,'omE':(0,72,0),'omD':(-30,-20,0),'ctE':(0,22,0),'ctD':(-60,0,0),'head':(-6,0,12*math.sin(t*1.4)),'torso':(-8,0,0)})
    elif k>=25:
        vi=vd=vv=True;tri=T_(27) and t>fim(27)-.9 and False;pose(DN,(CX[0]+.2,1.1,FZ[0]),0,**mix(parado(t),BR_,.8));pose(VI,(CX[1]-.1,1.4,FZ[0]),0,**parado(t,1))
    zi=2.9;yi=5.0
    if vi:
        g=dict(omE=(-14,16,0),omD=(-14,-16,0),ctE=(-40,0,0),ctD=(-40,0,0),torso=(6,0,0),head=(10,0,0))
        if k==4:nao=22*math.sin(t*7);g=mix(g,dict(omD=(-58,-18,0),ctD=(-98,10*math.sin(t*9),0),head=(8,0,nao)),1);xi=m_
        elif k in(25,):xi=0;g=mix(g,dict(omE=(-46+6*beat,20,0),omD=(-46-6*beat,-20,0),ctE=(-62,0,0),ctD=(-62,0,0),head=(10,0,12*math.sin(t*2))),1)
        elif k==26:xi=0;j=0 if t<ini(26)+.55 else 1 if t<ini(26)+1.1 else 2;g=mix(g,dict(head=(16,0,(-26,0,26)[j]),omE=(-52 if j==0 else -14,26,0),omD=(-52 if j==2 else -14 if j==0 else -40,-26 if j==2 else -6,0)),1)
        elif k==27:xi=0;z=ss(fim(27)-1.0,fim(27)-.75,t);g=mix(dict(omE=(-20,30,0),omD=(-20,-30,0),ctE=(-60,0,38),ctD=(-60,0,-38),torso=(3,0,0),head=(2,0,8*math.sin(t*3))),dict(omE=(-20,30,0),ctE=(-60,0,38),omD=(-50,-22,0),ctD=(-112,6*math.sin(t*11),0),torso=(9,0,0),head=(3,0,12*math.sin(t*9))),z)
        else:xi=0;z=ss(ini(29)-.1,ini(29)+.25,t);g=mix(dict(omE=(-30,16,0),omD=(-74,-22,0),ctE=(-50,0,0),ctD=(-60+18*beat,0,0),torso=(4,0,0),head=(8,0,0)),dict(omE=(-44+5*beat,38,0),omD=(-44-5*beat,-38,0),ctE=(-55,0,0),ctD=(-55,0,0),torso=(6,0,0),head=(9,0,8*math.sin(t*2.2))),z)
        pose(IN,(xi,yi,zi),0,**g)
    fala=vi and any(x<=t<=y for x,y in I);bz=1+(2.6*abs(math.sin(t*17)) if fala else 0);IN['boca'].scale=(1,1,bz);IN['boca'].location.z=IN['bz0']+.075*(1-bz)
    ver(DN['objs'],vd);ver(VI['objs'],vv);ver(IN['objs'],vi);ver([DN['boca'],VI['boca'],IN['tri'],VI['tri']],False);ver([DN['sor']],vd and not tri);ver([DN['tri']],vd and tri);ver([VI['sor']],vv);ver([IN['sor']],vi and not fala);ver([IN['boca']],vi and fala);ver(FF+FM+FC,False)
S_=int(os.environ.get('S',3))
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=S_;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=False;sc.cycles.denoising_quality='BALANCED';sc.cycles.denoising_prefilter='FAST'
sc.cycles.max_bounces=2;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=1;sc.cycles.transmission_bounces=0;sc.cycles.sample_clamp_indirect=3;sc.cycles.use_fast_gi=True;sc.cycles.fast_gi_method='ADD';w.light_settings.ao_factor=.35;w.light_settings.distance=1.5
sc.cycles.transparent_max_bounces=16
for m in bpy.data.materials:m.cycles.emission_sampling='NONE'
sc.render.use_persistent_data=True;sc.cycles.seed=3;sc.render.resolution_x=int(os.environ.get('LG',648));sc.render.resolution_y=sc.render.resolution_x*16//9
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35
sc.frame_set(1)
if __name__=='__main__':
    od=os.environ.get('OUT','G');os.makedirs(od,exist_ok=True);arg=sys.argv[1]
    if arg=='proj':
        from bpy_extras.object_utils import world_to_camera_view as wc
        P=json.load(open('setas.json'));out={}
        for f in range(int(DUR*30)):
            t=f/30;at=[(i,a) for i,a in enumerate(P) if a['t0']<=t<a['t1']]
            if at:upd(t);bpy.context.view_layer.update();out[f]=[(i,*[round(v,4) for v in wc(sc,cam,Vector(a['p']))[:2]]) for i,a in at]
        json.dump(out,open('proj.json','w'));json.dump([round(s[0]*30) for s in SH[:-1]],open('st.json','w'));sys.exit()
    fr=[round(float(x)*30) for x in arg[1:].split(',')] if arg[0]=='t' else [int(x) for x in open(arg).read().split()]
    for f in fr:
        p=f'{od}/{f:05d}.jpg'
        if os.path.exists(p):continue
        t0=time.time();upd(f/30);sc.render.filepath=p;bpy.ops.render.render(write_still=True);print('QUADRO',f,round(time.time()-t0,1),flush=True)
