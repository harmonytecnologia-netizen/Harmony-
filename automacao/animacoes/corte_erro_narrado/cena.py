import sys,os,math,random,time
sys.path.insert(0,'/home/claude/w/automacao/animacoes')
import lib3d as L, bpy
from lib3d import cube,cil,mat,cabo,emis_k,cor_k
from mathutils import Vector
L.FPS=30; T=L.T; DUR=21.5
sc=L.iniciar(DUR); random.seed(4)
def tex(m,kind,c1,c2,scale,bump=.25,rough=None):
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];co=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping')
    nt.links.new(co.outputs['Object'],mp.inputs[0])
    if kind=='brick':
        mp.inputs['Rotation'].default_value=(math.pi/2,0,0)
        t=nt.nodes.new('ShaderNodeTexBrick');t.inputs['Color1'].default_value=(*c1,1);t.inputs['Color2'].default_value=(*c2,1);t.inputs['Mortar'].default_value=(.42,.38,.34,1)
        t.inputs['Scale'].default_value=scale;t.inputs['Mortar Size'].default_value=.025;out=t.outputs['Color'];fac=t.outputs['Fac'];inv=-1
    else:
        t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=8
        if kind=='wood': mp.inputs['Scale'].default_value=(9,9,.7)
        r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.68
        r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);nt.links.new(t.outputs[0],r.inputs[0]);out=r.outputs[0];fac=t.outputs[0];inv=1
    nt.links.new(mp.outputs[0],t.inputs['Vector']);nt.links.new(out,b.inputs['Base Color'])
    bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.05*inv
    nt.links.new(fac,bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal']);return m
br=tex(mat('tijolo',(.5,.2,.1),.85),'brick',(.62,.23,.11),(.48,.16,.08),4.2,.5)
conc=tex(mat('concreto',(.5,.5,.5),.85),'noise',(.33,.33,.32),(.5,.49,.47),7,.15)
terra=tex(mat('terra',(.3,.15,.07),.95),'noise',(.1,.04,.018),(.36,.16,.07),5.5,1)
pedra=tex(mat('pedra',(.2,.15,.1),.9),'noise',(.14,.09,.055),(.3,.21,.14),9,.6)
grama=tex(mat('grama',(.1,.3,.05),.9),'noise',(.035,.13,.02),(.12,.3,.05),14,.9)
piso=tex(mat('pisom',(.4,.25,.13),.35),'noise',(.36,.2,.1),(.55,.34,.18),3,.03)
nog=tex(mat('nog',(.2,.1,.05),.35,clearcoat=.3),'wood',(.12,.05,.022),(.3,.14,.06),3,.05)
branco=mat('branco',(.8,.78,.74),.7); gesso=mat('gessoP',(.72,.68,.62),.75); ext=mat('ext',(.62,.6,.56),.8)
preto=mat('pretoo',(.02,.02,.022),.35); metal=mat('metal',(.6,.6,.62),.3,metal=1); tecido=mat('tec',(.45,.41,.36),.95); tec2=mat('tec2',(.07,.2,.17),.95)
lencol=mat('lencol',(.8,.8,.8),.9); mant=mat('manta',(.12,.24,.21),.95)
# --- estrutura
D=2.7
def box(n,x0,x1,y0,y1,z0,z1,m,b=.006): return cube(n,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),m,b)
W=2.25
box('terra',-7,7,-.02,9,-4,-.12,terra); box('grama',-7,-W-.2,-.0,9,-.13,0,grama); box('grama2',W+.2,7,0,9,-.13,0,grama); box('grama3',-W-.2,W+.2,D+.25,9,-.13,0,grama)
box('laje0',-W-.2,W+.2,0,D+.2,-.22,.08,conc); box('piso0',-W,W,.004,D,.08,.13,piso)
box('laje1',-W-.2,W+.2,0,D+.2,3.02,3.2,conc); box('piso1',-W,W,.004,D,3.2,3.25,piso)
box('laje2',-W-.2,W+.2,0,D+.2,6.05,6.23,conc); box('plat',-W-.32,W+.32,-.0,D+.3,6.23,6.33,ext)
box('f0',-W-.2,-W-.0,0,.2,-.7,-.22,conc); box('f1',W,W+.2,0,.2,-.7,-.22,conc)
for z0,z1 in((.08,3.02),(3.2,6.05)):
    for s in(-1,1):
        a,b=sorted((s*W,s*(W+.14))); box('par',a,b,0,D+.2,z0,z1,br); a,b=sorted((s*(W+.14),s*(W+.2))); box('reb',a,b,0,D+.2,z0,z1,ext)
        a,b=sorted((s*(W-.03),s*W)); box('rebi',a,b,.003,D,z0+.05,z1,gesso)
    box('fundo',-W,W,D+.02,D+.2,z0,z1,br)
# forro de gesso (vao tecnico visivel no corte)
box('forro0',-W+.03,W-.03,0,D,2.6,2.65,branco); box('forro1',-W+.03,W-.03,0,D,5.63,5.68,branco)
for x in(-1.8,-.9,0,.9,1.8):
    for z0,z1 in((2.65,3.02),(5.68,6.05)): cil('tir',(x,.5,(z0+z1)/2),.008,z1-z0,metal,(0,0,0),12)
# --- placas de acabamento da parede do fundo: saem e voltam
P=[]
def placas(z0,z1,nx,nz,atr):
    dx=2*(W-.03)/nx;dz=(z1-z0)/nz
    for i in range(nx):
        for k in range(nz):
            x=-W+.03+dx*(i+.5);z=z0+dz*(k+.5)
            o=cube('pl',(0,0,0),(dx/2-.0008,.018,dz/2-.0008),gesso); bpy.ops.object.shade_flat()
            a=.75+atr+.085*i+.05*(nz-k)+random.random()*.05; v=16.0+atr*.6+.07*i+.05*k
            def key(t,loc,rot,s):
                o.location=loc;o.rotation_euler=rot;o.scale=(s,)*3
                for p in('location','rotation_euler','scale'): o.keyframe_insert(p,frame=T(t))
            h=Vector((x,D-.13,z)); f=h+Vector((random.uniform(-.25,.25),-1.0,-.5)); r=(random.uniform(-1.2,1.2),random.uniform(-.6,.6),random.uniform(-.8,.8))
            key(0,h,(0,0,0),1);key(a,h,(0,0,0),1);key(a+.55,f,r,0)
            f2=h+Vector((0,-.9,.3)); key(v-.02,f2,(r[1],r[0],0),0);key(v+.5,h,(0,0,0),1)
placas(.13,2.6,7,4,0); placas(3.25,5.63,7,4,.35)
# --- sala
yw=D-.18
tv=mat('tela',(.01,.01,.012),.15,emis=(.2,.55,.75),es=.25)
box('tvb',-.95,.95,yw-.08,yw-.03,1.12,2.2,preto,.01); t=box('tv',-.92,.92,yw-.085,yw-.08,1.15,2.17,tv,0)
nt=tv.node_tree;b=nt.nodes['Principled BSDF'];co=nt.nodes.new('ShaderNodeTexCoord');n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.7;r=nt.nodes.new('ShaderNodeValToRGB')
for p,c in((.35,(.01,.05,.12,1)),(.5,(.03,.4,.45,1)),(.62,(1,.45,.15,1)),(.75,(1,.85,.6,1))):
    e=r.color_ramp.elements.new(p);e.color=c
r.color_ramp.elements.remove(r.color_ramp.elements[0])
nt.links.new(co.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Emission Color'])
emis_k(tv,[(0,.9),(1,.9),(14.2,.9),(14.5,2.2),(21,2.2)])
box('movel',-1.35,1.2,yw-.5,yw-.06,.32,.68,nog,.012)
for x in(-.72,-.08,.56): box('fr',x-.002,x+.002,yw-.503,yw-.5,.34,.66,preto,0)
box('tap',-1.2,1.2,.5,1.75,.13,.15,tecido,.008)
# sofa de costas/lado
box('sofa',-1.0,1.0,.42,1.05,.2,.5,tecido,.06);box('enc',-1.0,1.0,.3,.5,.3,.86,tecido,.07)
for s in(-1,1): box('br',min(s*.95,s*1.15),max(s*.95,s*1.15),.32,1.05,.2,.66,tecido,.06)
for x,m in((-.6,tec2),(.62,tec2)): box('alm',x-.2,x+.2,.5,.62,.5,.84,m,.06)
box('mesa',-.42,.42,1.35,1.75,.38,.43,nog,.012)
# rack (dir) e quadro (esq)
box('rack',1.5,2.15,yw-.45,yw-.05,.13,1.25,preto,.015)
leds=[]
for i,z in enumerate((.32,.52,.72,.92,1.08)):
    box('eq',1.55,2.1,yw-.462,yw-.44,z-.07,z+.07,mat('eq',(.09,.09,.1),.3,metal=.8),.006)
    m=mat('ld',(0,0,0),emis=(.1,1,.55) if i%2 else (.1,.5,1),es=5)
    for j in range(4): box('l',1.62+j*.07,1.645+j*.07,yw-.468,yw-.46,z-.008,z+.008,m,0)
box('qd',-2.05,-1.6,yw-.05,yw+.02,1.35,1.95,mat('qd',(.75,.75,.75),.4),.012)
for i in range(5): box('dj',-1.98+i*.065,-1.93+i*.065,yw-.065,yw-.05,1.55,1.72,preto,.003)
# teclado de cenas
kp=mat('kp',(.02,.02,.02),.2,emis=(.27,.95,.7),es=0)
box('kpb',1.28,1.42,yw-.05,yw-.01,1.5,1.72,preto,.01); box('kpl',1.31,1.39,yw-.056,yw-.05,1.6,1.62,kp,0); box('kpl2',1.31,1.39,yw-.056,yw-.05,1.55,1.565,kp,0)
emis_k(kp,[(0,1),(13.6,1),(13.8,40),(14.3,8),(21,8)])
# planta
def planta(x,y,z,s=1):
    cil('vaso',(x,y,z+.16*s),.13*s,.32*s,branco,(0,0,0),32); fm=mat('folha',(.05,.2,.06),.6)
    for i in range(26):
        a=random.random()*6.28;h=random.uniform(.35,.95)*s;rr=random.uniform(.05,.3)*s
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=6,radius=1,location=(x+rr*math.cos(a),y+rr*math.sin(a),z+h));o=bpy.context.object
        o.scale=(.035*s,.012*s,.15*s);o.rotation_euler=(random.uniform(-.8,.8),random.uniform(-.8,.8),a);o.data.materials.append(fm)
planta(-1.8,1.3,.13); planta(1.85,.9,3.25,.8)
# --- quarto
box('cama',-1.55,.35,1.0,2.35,3.33,3.55,nog,.02);box('col',-1.5,.3,.98,2.3,3.55,3.8,lencol,.07);box('mt',-1.5,-.35,.95,2.33,3.72,3.84,mant,.05)
box('cab',.36,.46,.95,2.4,3.25,4.35,tec2,.04)
for y in(1.35,1.95): box('trav',.0,.32,y-.25,y+.25,3.8,3.95,lencol,.06)
box('cri',.55,.95,1.6,2.0,3.25,3.65,nog,.012); lum=mat('abj',(.9,.8,.6),.8,emis=(1,.62,.28),es=0); cil('abj',(.75,1.8,3.95),.13,.22,lum,(0,0,0),40); cil('abb',(.75,1.8,3.74),.02,.2,metal,(0,0,0),16)
# janela no fundo do quarto + cortina que fecha
ceu=mat('ceu',(0,0,0),emis=(.45,.72,1),es=1.6)
box('jan',-1.55,.15,D-.165,D-.158,4.0,5.3,ceu,0)
for a in((-1.6,.2,3.95,4.0),(-1.6,.2,5.3,5.35),(-1.6,-1.55,4,5.3),(.15,.2,4,5.3),(-.72,-.68,4,5.3)): box('cx',a[0],a[1],D-.2,D-.15,a[2],a[3],preto,.004)
cort=mat('cort',(.62,.55,.46),.95); trilho=box('tri',-1.85,.5,D-.36,D-.3,5.52,5.6,metal,.006)
import bmesh
for s in(-1,1):
    me=bpy.data.meshes.new('c');bm=bmesh.new();N=90;rows=[]
    for z in(3.3,5.52): rows.append([bm.verts.new((i/N,.035*math.sin(i*.75),z)) for i in range(N+1)])
    for i in range(N): bm.faces.new((rows[0][i],rows[0][i+1],rows[1][i+1],rows[1][i]))
    bm.to_mesh(me);bm.free();o=bpy.data.objects.new('cortina',me);bpy.context.collection.objects.link(o);me.materials.append(cort)
    for p in me.polygons:p.use_smooth=True
    ox=-1.82 if s<0 else .47; o.location=(ox,D-.33,0)
    for t_,w in((0,.3),(14.1,.3),(15.6,1.15)): o.scale=(w*-s,1,1);o.keyframe_insert('scale',frame=T(t_))
motor=box('motor',-2.1,-1.86,D-.38,D-.28,5.48,5.62,metal,.012)
# --- caixas de embutir no forro, access points, spots
def falante(x,y,z):
    cil('aro',(x,y,z-.006),.17,.014,branco,(0,0,0));cil('tl',(x,y,z-.012),.15,.012,mat('tl',(.25,.25,.26),.6),(0,0,0));cil('corpo',(x,y,z+.13),.13,.16,preto,(0,0,0))
SP=[(-1.35,.55,2.6),(1.35,.55,2.6)]
for p in SP: falante(*p)
def ap(x,y,z):
    cil('ap',(x,y,z-.025),.13,.045,branco,(0,0,0)); m=mat('apl',(0,0,0),emis=(.15,.5,1),es=6);cil('apl',(x,y,z-.05),.035,.006,m,(0,0,0))
ap(.0,.55,2.6);ap(1.3,.55,5.63)
sp=mat('spot',(0,0,0),emis=(1,.75,.45),es=.4); sanc=mat('sanc',(0,0,0),emis=(1,.62,.3),es=0)
for x in(-.7,.7): cil('spot',(x,1.2,2.597),.055,.008,sp,(0,0,0))
for x in(-1.2,0): cil('spot',(x,1.2,5.627),.055,.008,sp,(0,0,0))
box('led0',-1.3,1.15,yw-.1,yw-.08,.29,.31,sanc,0);box('led1',-W+.05,W-.05,yw-.04,yw-.02,2.56,2.58,sanc,0);box('led2',-1.9,.6,D-.27,D-.25,5.6,5.62,sanc,0)
emis_k(sp,[(0,.4),(14,.4),(14.3,40),(21,40)]);emis_k(sanc,[(0,0),(14.1,0),(14.6,14),(21,14)]);emis_k(lum,[(0,0),(14.3,0),(14.7,6),(21,6)])
# --- cabos/eletrodutos (crescem)
YB=D-.045; YF=.12
AMAR=(1,.42,.02);VERDE=(.05,.9,.45);AZUL=(.04,.32,1);ROXO=(.62,.16,1);VERM=(1,.03,.02)
def duto(n,pts,cor,t0,t1,r=.034,es=.5,some=None):
    m=mat('d'+n,cor,.35,emis=cor,es=es);cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=5;cu.use_fill_caps=True
    # cantos arredondados
    v=[Vector(p) for p in pts];q=[v[0]]
    for i in range(1,len(v)-1):
        a=(v[i-1]-v[i]);b=(v[i+1]-v[i]);k=min(.11,a.length/2,b.length/2);A=v[i]+a.normalized()*k;B=v[i]+b.normalized()*k
        for j in range(7):
            u=j/6;q.append((1-u)**2*A+2*u*(1-u)*v[i]+u*u*B)
    q.append(v[-1]);s=cu.splines.new('POLY');s.points.add(len(q)-1)
    for p,c in zip(s.points,q):p.co=(*c,1)
    o=bpy.data.objects.new(n,cu);bpy.context.collection.objects.link(o);cu.materials.append(m)
    cu.bevel_factor_mapping_end='SPLINE';cu.bevel_factor_end=0;cu.keyframe_insert('bevel_factor_end',frame=1);cu.keyframe_insert('bevel_factor_end',frame=T(t0));cu.bevel_factor_end=1;cu.keyframe_insert('bevel_factor_end',frame=T(t1))
    if some: cu.bevel_factor_end=1;cu.keyframe_insert('bevel_factor_end',frame=T(some));cu.bevel_factor_end=0;cu.keyframe_insert('bevel_factor_end',frame=T(some+.7))
    o.hide_render=True;o.keyframe_insert('hide_render',frame=1);o.hide_render=False;o.keyframe_insert('hide_render',frame=T(t0));return o,m
# energia: rua -> quadro -> forro -> spots, tomada tv, andar de cima
duto('e1',[(-3.6,.06,-.75),(-1.82,.06,-.75),(-1.82,.06,-.3)],AMAR,1.7,2.4)
duto('e1b',[(-1.82,YB,.1),(-1.82,YB,1.4)],AMAR,2.3,2.7)
duto('e2',[(-1.75,YB,1.95),(-1.75,YB,2.82),(-1.75,YF,2.82),(1.35,YF,2.82)],AMAR,2.6,3.6)
duto('e3',[(-1.95,YB,1.95),(-1.95,YB,3.3),(-1.95,YB,5.85),(-1.95,YF,5.85),(1.0,YF,5.85)],AMAR,2.8,4.2)
duto('e4',[(-1.6,YB,1.5),(-.35,YB,1.5)],AMAR,3.0,3.6)
# erro: som no mesmo caminho da energia (vermelho piscando)
o,mx=duto('x1',[(1.82,YB,1.25),(1.82,YB,2.75),(1.82,YF,2.745),(-1.35,YF,2.745)],VERM,3.5,4.4,.03,2,some=6.5)
emis_k(mx,[(t/10,1 if (t//3)%2 else 7) for t in range(44,66,3)])
# certo: som em cano proprio, afastado
duto('s1',[(1.82,YB,1.25),(1.82,YB,2.94),(1.82,YF,2.94),(-1.35,YF,2.94),(-1.35,YF,2.8)],VERDE,6.9,8.1)
duto('s2',[(1.35,YF,2.94),(1.35,YF,2.8)],VERDE,7.3,7.6)
# rede
duto('r1',[(2.04,YB,1.25),(2.04,YB,5.95),(2.04,YF,5.95),(1.3,YF,5.95),(1.3,YF,5.68)],AZUL,9.7,11.0)
duto('r2',[(1.5,YB,.95),(.35,YB,.95),(.35,YB,1.5)],AZUL,9.7,10.3)
duto('r3',[(1.94,YB,1.25),(1.94,YB,2.7),(1.94,YF,2.7),(0.0,YF,2.7),(0,YF,2.65)],AZUL,9.9,11.0,.022)
# automacao
duto('a1',[(1.62,YB,1.25),(1.62,YB,1.6),(1.4,YB,1.6)],ROXO,12.5,12.9,.026)
duto('a2',[(1.62,YB,1.6),(1.62,YB,5.75),(-2.0,YB,5.75),(-2.0,YB,5.6)],ROXO,12.6,13.7,.026)
# --- ondas
def onda(loc,t0,cor,big,es,rot=(0,0,0),dur=1.2,r=.16):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=.006,major_segments=64,minor_segments=8,location=loc,rotation=rot);o=bpy.context.object
    m=mat('on',(0,0,0),emis=cor,es=0);o.data.materials.append(m);o.visible_shadow=False
    x,y,z=loc
    for t,s,e,dz in((max(0,t0-.04),0,0,0),(t0,1,es,0),(t0+dur,big,0,-1.3)):
        o.scale=(s,)*3;o.keyframe_insert('scale',frame=T(t));o.location=(x,y,z+dz);o.keyframe_insert('location',frame=T(t))
    emis_k(m,[(max(0,t0-.04),0),(t0,es),(t0+dur,es*.5)])
    al_=m.node_tree.nodes['Principled BSDF'].inputs['Alpha']
    for t,v in((t0,1),(t0+dur*.45,.8),(t0+dur,0)): al_.default_value=v;al_.keyframe_insert('default_value',frame=T(t))
    o.hide_render=False;o.keyframe_insert('hide_render',frame=T(t0+dur));o.hide_render=True;o.keyframe_insert('hide_render',frame=T(t0+dur)+1)
for p in SP:
    q=(p[0],p[1],p[2]-.05)
    for i in range(5): onda(q,4.3+i*.42,VERM,2.2,9,(random.uniform(-.25,.25),random.uniform(-.25,.25),0),.7)
    for i in range(4): onda(q,7.9+i*.42,VERDE,3.6,5)
    for i in range(9): onda(q,14.6+i*.72,VERDE,3.4,3.5,dur=1.4)
for p in((0,.55,2.54),(1.3,.55,5.57)):
    for i in range(4): onda(p,10.9+i*.4,AZUL,6,6)
# --- exterior
for x,y,s in((-4.3,5.5,1.5),(4.6,6,1.7),(-3.2,7.5,1.2),(3.4,8,1.1)):
    cil('tr',(x,y,1.1*s),.12*s,2.2*s,mat('tr',(.12,.07,.04),.9),(0,0,0),16)
    fm=tex(mat('cop',(.08,.22,.05),.9),'noise',(.02,.09,.015),(.1,.27,.05),6,1)
    for i in range(16):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=random.uniform(.45,.75)*s,location=(x+random.uniform(-.8,.8)*s,y+random.uniform(-.6,.6)*s,2.6*s+random.uniform(-.5,.9)*s));o=bpy.context.object;o.data.materials.append(fm)
        d=o.modifiers.new('d','DISPLACE');tx=bpy.data.textures.get('nz') or bpy.data.textures.new('nz','CLOUDS');tx.noise_scale=.18;d.texture=tx;d.strength=.3
box('muro',-7,7,8.6,8.8,0,1.9,ext)
for i in range(110):
    s=random.choice((-1,1));bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=random.uniform(.03,.13),location=(s*random.uniform(0,3.4),-.02,random.uniform(-3.6,-.45)));o=bpy.context.object;o.data.materials.append(pedra);o.scale=(random.uniform(.8,1.5),.35,random.uniform(.5,.9));o.rotation_euler=(0,random.random()*3,0)
# --- luz: dia -> anoitece em 13.6-15
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background']
def wk(t,c,s): bg.inputs[0].default_value=(*c,1);bg.inputs[1].default_value=s;[bg.inputs[i].keyframe_insert('default_value',frame=T(t)) for i in(0,1)]
wk(0,(.42,.66,1),.75);wk(13.4,(.42,.66,1),.75);wk(15,(.035,.07,.2),.55)
emis_k(ceu,[(0,1.6),(13.4,1.6),(15,.1)])
def luz(tipo,loc,rot,cor,tam,ks):
    l=bpy.data.lights.new('l',tipo);l.color=cor
    if tipo=='SUN':l.angle=tam
    else:l.size=tam
    o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=rot;bpy.context.collection.objects.link(o)
    for t,e in ks:l.energy=e;l.keyframe_insert('energy',frame=T(t))
R=math.radians
luz('SUN',(0,0,9),(R(52),0,R(28)),(1,.93,.82),.06,[(0,2.6),(13.4,2.6),(15,.12)])
luz('AREA',(-.5,-6,4.5),(R(78),0,0),(1,.96,.9),6,[(0,190),(13.4,190),(15,28)])
for z in(2.52,5.55): luz('AREA',(0,1.3,z),(0,0,0),(1,.7,.42),1.8,[(0,14),(13.9,14),(14.4,52),(21,52)])
# --- camera
cd=bpy.data.cameras.new('cam');cd.lens=50;cd.sensor_fit='VERTICAL';cd.sensor_height=36;cam=bpy.data.objects.new('cam',cd);bpy.context.collection.objects.link(cam);sc.camera=cam
al=bpy.data.objects.new('al',None);bpy.context.collection.objects.link(al);c=cam.constraints.new('TRACK_TO');c.target=al;c.track_axis='TRACK_NEGATIVE_Z';c.up_axis='UP_Y'
for t,p,a in((0,(1.1,-7.4,2.1),(0,1,1.6)),(1.8,(.5,-9.3,2.7),(0,1,1.75)),(3.9,(-.6,-7.7,2.7),(0,.6,1.95)),(6.4,(-.7,-6.5,2.8),(0,.4,2.15)),(8.9,(.7,-6.9,2.9),(0,.4,2.1)),(10.8,(1.3,-12.2,3.9),(0,.8,2.9)),(12.6,(.8,-12.4,4),(0,.8,2.95)),(15.8,(-.9,-11.8,3.9),(0,.8,2.95)),(21.5,(.5,-13.3,4.1),(0,.8,2.75))):
    cam.location=p;cam.keyframe_insert('location',frame=T(t));al.location=a;al.keyframe_insert('location',frame=T(t))
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=int(os.environ.get('S',12));sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=False
sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2;sc.cycles.transmission_bounces=0;sc.cycles.sample_clamp_indirect=3
sc.cycles.denoising_quality=os.environ.get('Q','HIGH');sc.cycles.denoising_prefilter=os.environ.get('PF','ACCURATE');sc.render.use_persistent_data=True;sc.cycles.seed=3
sc.render.resolution_x=int(os.environ.get('LG',720));sc.render.resolution_y=sc.render.resolution_x*16//9
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.25
od=os.environ.get('OUT','fr');os.makedirs(od,exist_ok=True)
for f in [int(x) for x in sys.argv[1].split(',')] if ',' in sys.argv[1] else range(*map(int,sys.argv[1].split(':')),2):
    p=f'{od}/{f:04d}.jpg'
    if os.path.exists(p):continue
    t0=time.time();sc.frame_set(f);sc.render.filepath=p;bpy.ops.render.render(write_still=True);print('QUADRO',f,round(time.time()-t0,1),flush=True)
