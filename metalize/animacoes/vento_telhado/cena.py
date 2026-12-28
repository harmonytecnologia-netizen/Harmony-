# Reel "O vento nao empurra o telhado, ele puxa" (Metalize). Blender/Cycles + bonecos da Tripo.
import bpy,sys,os,math,random,json,time
import numpy as np
from mathutils import Vector,Matrix,Euler,noise
A=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[A,A+'/../bonecos']
from tempo import I,DUR
from boneco import Boneco
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;random.seed(7);R=math.radians;CO=bpy.context.collection
ini=lambda i:I[i][0];fim=lambda i:I[i][1]
def ss(a,b,t):u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
def pop(a,t,d=.4):
    u=min(1,max(0,(t-a)/d));return 0 if u<=0 else 1+2.2*(u-1)**3+1.2*(u-1)**2
# --- materiais
def mat(n,cor,rough=.5,metal=0,emis=None,es=0,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*cor,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat
    if emis:b.inputs['Emission Color'].default_value=(*emis,1);b.inputs['Emission Strength'].default_value=es
    return m
P=lambda m:m.node_tree.nodes['Principled BSDF']
def suja(m,c1,c2,esc=2,r1=None,r2=None,bump=0,bs=None,dist=.03,p=(.35,.65),mundo=True):
    nt=m.node_tree;b=P(m);g=nt.nodes.new('ShaderNodeNewGeometry') if mundo else nt.nodes.new('ShaderNodeTexCoord');v=g.outputs['Position'] if mundo else g.outputs['Object']
    t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=esc;t.inputs['Detail'].default_value=9;t.inputs['Roughness'].default_value=.62;nt.links.new(v,t.inputs['Vector'])
    r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=p[0];r.color_ramp.elements[1].position=p[1];r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);nt.links.new(t.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
    if r1 is not None:
        q=nt.nodes.new('ShaderNodeMapRange');q.inputs[1].default_value=p[0];q.inputs[2].default_value=p[1];q.inputs[3].default_value=r1;q.inputs[4].default_value=r2;nt.links.new(t.outputs[0],q.inputs[0]);nt.links.new(q.outputs[0],b.inputs['Roughness'])
    if bump:
        t2=nt.nodes.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=bs or esc*4;t2.inputs['Detail'].default_value=8;nt.links.new(v,t2.inputs['Vector']);bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=dist;nt.links.new(t2.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
terra=suja(mat('terra',(.3,.1,.04)),(.13,.036,.014),(.33,.115,.045),.7,.25,.95,.9,5,.09)
zinco=suja(mat('zinco',(.6,.62,.64),metal=.9),(.36,.38,.4),(.66,.68,.7),1.3,.28,.5,mundo=False);velho=suja(mat('velho',(.5,.45,.4),metal=.55),(.3,.13,.055),(.5,.5,.5),1.1,.75,.4,p=(.36,.52),mundo=False)
paredeB=suja(mat('paredeB',(.6,.62,.63),.45),(.33,.34,.35),(.46,.47,.475),.6,.35,.55);paredeA=suja(mat('paredeA',(.4,.38,.35),.6,.3),(.3,.17,.1),(.42,.41,.39),.9,.8,.5,p=(.3,.5))
grafite=suja(mat('grafite',(.05,.052,.058),.42,.3),(.035,.037,.042),(.075,.078,.085),3,.3,.55);ferr=suja(mat('ferr',(.25,.1,.05),.8,.2),(.16,.055,.025),(.3,.14,.075),4,.9,.6)
amar=mat('amar',(.98,.6,.015),.35,coat=.4);conc=suja(mat('conc',(.45,.44,.42),.9),(.3,.29,.275),(.52,.5,.47),3,.95,.75,.4,30,.01);aco=suja(mat('aco',(.6,.6,.62),.28,1),(.42,.42,.44),(.7,.7,.72),14,.2,.42,mundo=False);aco2=mat('aco2',(.35,.34,.33),.35,1)
borr=mat('borr',(.015,.015,.015),.6);feno=suja(mat('feno',(.6,.42,.14),.95),(.34,.2,.05),(.72,.5,.18),16,bump=.9,bs=40);saco=suja(mat('saco',(.75,.68,.52),.9),(.6,.53,.38),(.8,.74,.6),6);mad=suja(mat('mad',(.3,.17,.08),.8),(.16,.08,.035),(.36,.2,.1),7);tronco=suja(mat('tronco',(.16,.09,.05),.95),(.08,.045,.025),(.2,.12,.07),9,bump=.8)
folha=mat('folha',(.05,.13,.025),.55);folha2=mat('folha2',(.11,.2,.035),.6);capim=mat('capim',(.2,.22,.05),.8);soja=mat('soja',(.05,.17,.03),.6)
AM=(1,.55,.02);LA=(1,.16,.02);AZ=(.35,.75,1);seta_p=mat('seta_p',(.95,.42,.0),.45,emis=(1,.4,0),es=.35);seta_v=mat('seta_v',(.75,.01,.005),.45,emis=(1,.01,.0),es=.4);seta_l=mat('seta_l',(.9,.12,.0),.45,emis=(1,.1,0),es=.45)
# --- geometria
def malha(n,v,f,m,liso=False,uvs=None):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new(n,me);CO.objects.link(o)
    if liso:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def vz(n,loc=(0,0,0),pai=None):o=bpy.data.objects.new(n,None);CO.objects.link(o);o.location=loc;o.parent=pai;return o
def cx(n,c,h,m,b=.006,pai=None,rot=None):
    x,y,z=h;v=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)];o=malha(n,v,f,m);o.location=c;o.parent=pai
    if b:d=o.modifiers.new('b','BEVEL');d.width=b;d.segments=2;d.harden_normals=True;o.data.polygons.foreach_set('use_smooth',[True]*6)
    if rot:o.rotation_euler=rot
    return o
def tubo(n,a,b,r,m,pai=None,v=12):
    a,b=Vector(a),Vector(b);d=b-a;bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d.length,location=(a+b)/2);o=bpy.context.object;o.name=n;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(m);bpy.ops.object.shade_auto_smooth(angle=.6) if hasattr(bpy.ops.object,'shade_auto_smooth') else None;o.parent=pai;return o
def viga(n,a,b,h,l,m,pai=None):   # perfil I entre dois pontos
    a,b=Vector(a),Vector(b);d=b-a;e=vz(n,(a+b)/2,pai);e.rotation_euler=d.to_track_quat('Y','Z').to_euler();L_=d.length/2
    return [cx(n,(0,0,s*(h/2-.008)),(l/2,L_,.008),m,.003,e) for s in(-1,1)]+[cx(n,(0,0,0),(.005,L_,h/2),m,0,e)]
def telha(n,larg,comp,m,passo=.25,alt=.04):   # trapezoidal; nervuras ao longo de +X, largura em Y
    v=[];f=[];ys=[];k=int(round(larg/passo))
    for i in range(k):
        y=-larg/2+i*passo;ys+=[(y,0),(y+passo*.5,0),(y+passo*.62,alt),(y+passo*.88,alt)]
    ys.append((larg/2,0));nx=7
    for i in range(nx):
        for y,z in ys:v.append((comp*i/(nx-1),y,z))
    w=len(ys)
    for i in range(nx-1):
        for j in range(w-1):a=i*w+j;f.append((a,a+w,a+w+1,a+1))
    return malha(n,v,f,m)
BW,BL,BH,BR=4.0,10.0,4.2,5.35;INC=math.atan2(BR-BH,BW);CS=math.hypot(BW,BR-BH)
def barracao(xc,mt,mp,me,bom):
    q=vz('bar',(xc,0,0));g=dict(raiz=q,telhas=[],est=[],par=[],terc=[],x=[],tes=[],col=[],port=[])
    ys=[0.05,2.5,5,7.5,9.95]
    for y in ys:
        for s in(-1,1):
            g['col']+=viga('col',(s*(BW-.1),y,.02),(s*(BW-.1),y,BH-.1),.2,.12,me,q)+[cx('pb',(s*(BW-.1),y,.02),(.16,.13,.012),me,.003,q)]
            g['tes']+=[tubo('ts',(s*(BW-.1),y,BH-.02),(0,y,BR-.02),.045,me,q),tubo('ti',(s*(BW-.1),y,BH-.42),(0,y,BH-.42),.045,me,q)]
            for i in range(5):
                x0=(BW-.1)*(1-i/5);x1=(BW-.1)*(1-(i+1)/5);z0=BH-.02+(BR-BH)*i/5;z1=BH-.02+(BR-BH)*(i+1)/5;g['tes']+=[tubo('td',(s*x0,y,BH-.42),(s*x1,y,z1),.022,me,q,8),tubo('tm',(s*x1,y,BH-.42),(s*x1,y,z1),.022,me,q,8)]
    for s in(-1,1):
        for i in range(5):
            u=.04+i*.225;x=s*BW*(1-u);z=BH+(BR-BH)*u+.05;o=cx('terca',(x,BL/2,z),(.035,BL/2,.05),me,.004,q);o.rotation_euler=(0,s*INC,0);g['terc'].append(o)
        for i in range(5):
            e=vz('tl',(0,i*2+1,BR+.12),q);e.rotation_euler=(0,(INC if s>0 else math.pi-INC),0)
            o=telha('telha',2.0,CS+.25,mt);o.parent=e;o.rotation_euler=(0 if s>0 else math.pi,0,0);o.location=(0,0,0);g['telhas'].append((e,o,s,i))
        if bom:
            for a,b in((0,1),(3,4)):
                for w1,w2 in((0,1),(1,0)):
                    g['x'].append(tubo('xp',(s*(BW-.1),ys[a],[.5,BH-.6][w1]),(s*(BW-.1),ys[b],[.5,BH-.6][w2]),.022,amar,q));z=lambda u:BH+(BR-BH)*u-.02;U=[.06,.94];g['x'].append(tubo('xt',(s*BW*(1-U[w1]),ys[a],z(U[w1])),(s*BW*(1-U[w2]),ys[b],z(U[w2])),.022,amar,q))
        o=telha('pl',BL,BH-.05,mp,.25,.035);o.parent=q;o.rotation_euler=(0,-math.pi/2,0) if s>0 else (0,-math.pi/2,math.pi);o.location=(s*(BW+.03),BL/2,0) ;g['par'].append((o,'lado'))
    # oitoes: tiras de telha
    for y,rz in((-.05,0),(BL+.05,0)):
        for i in range(16):
            x0=-BW+i*.5;x=x0+.25;h=BH+(BR-BH)*(1-abs(x)/BW)-.02
            if y<0 and abs(x)<2.0:z0=3.5
            else:z0=0
            o=telha('oi',.5,h-z0,mp,.25,.035);o.parent=q;o.rotation_euler=(0,-math.pi/2,-math.pi/2);o.location=(x,y,z0);g['par'].append((o,'frente' if y<0 else 'fundo'))
    pt=vz('pt',(0,-.13,0),q);g['ptE']=pt
    for i in range(8):o=telha('ptt',.5,3.45,mp,.25,.03);o.parent=pt;o.rotation_euler=(0,-math.pi/2,-math.pi/2);o.location=(-1.75+i*.5,0,.05);g['port'].append(o)
    for a in((0,-.04,3.45),(0,-.04,.1),(0,-.04,1.75)):g['port'].append(cx('pq',a,(2.0,.03,.05),me,.006,pt))
    for x in(-1.97,1.97):g['port'].append(cx('pq',(x,-.04,1.75),(.04,.03,1.72),me,.006,pt))
    g['par'].append((cx('tri',(1.0,-.12,3.62),(4.0,.05,.05),me,.006,q),'frente'))
    for s in(-1,1):
        o=cx('be',(s*(BW+.13),BL/2,BH-.02),(.09,BL/2+.1,.08),me if not bom else amar,.01,q);g['par'].append((o,'calha'))
    for s in(-1,1):
        for y,kk in((-.1,'frente'),(BL+.1,'fundo')):
            e=vz('rf',(s*BW*.5,y,(BH+BR)/2+.06),q);e.rotation_euler=(0,s*INC,0);g['par'].append((cx('rf',(0,0,0),(CS/2+.12,.06,.11),amar if bom else me,.008,e),kk))
    cu=cx('cum',(0,BL/2,BR+.17),(.17,BL/2+.05,.018),mt,.008,q);g['cum']=cu
    g['piso']=cx('ps',(0,BL/2,-.02),(BW+.15,BL/2+.15,.05),conc,.01,q);return g
BA=barracao(-6.4,velho,paredeA,ferr,False);BB=barracao(6.4,zinco,paredeB,grafite,True)
# interior
def interior(xc,s):
    r=[]
    for x,y,z in((-2.6,7.4,.62),(-1.3,7.6,.62),(-1.95,7.5,1.72),(2.5,8.0,.62)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.6,depth=1.15,location=(xc+x*s,y,z),rotation=(0,math.pi/2,.1));o=bpy.context.object;o.data.materials.append(feno);bpy.ops.object.shade_smooth_by_angle(angle=.6);r.append(o)
    for i in range(3):
        for j in range(3):r.append(cx('sc',(xc+(2.2+.0*j)*s,3.4+i*.62,.24+j*.2),(.42,.28,.1),saco,.08))
    return r
INT=interior(-6.4,1)+interior(6.4,1)
# terreno
n=90;xs=np.linspace(-45,45,n);yy=np.linspace(-22,70,n);v=[]
for y in yy:
    for x in xs:
        d=max(0,abs(x)-13,-(y+9) if y<-9 else 0,y-13);v.append((x,y,-.03+min(1,d/6)*(.5*noise.noise((x*.13,y*.13,0))+.12*noise.noise((x*.7,y*.7,3)))-.0))
CH=malha('chao',v,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)],terra,True)
bpy.ops.mesh.primitive_plane_add(size=900,location=(0,300,-1.0));bpy.context.object.data.materials.append(terra)
def tufo(nm,m,q,h,esp):
    v=[];f=[]
    for i in range(q):
        a=random.random()*6.28;r=random.random()*esp;x,y=r*math.cos(a),r*math.sin(a);hh=h*random.uniform(.5,1);b=random.random()*6.28;dx,dy=.018*math.cos(b),.018*math.sin(b);lx,ly=random.uniform(-.4,.4)*hh,random.uniform(-.4,.4)*hh;k=len(v)
        v+=[(x-dx,y-dy,0),(x+dx,y+dy,0),(x+lx*.4+dx*.7,y+ly*.4+dy*.7,hh*.6),(x+lx*.4-dx*.7,y+ly*.4-dy*.7,hh*.6),(x+lx,y+ly,hh)];f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    o=malha(nm,v,f,m);o.hide_render=True;return o.data
CAP=[tufo('t%d'%i,capim,46,.42,.3) for i in range(3)];SO=[]
for i in range(3):
    v=[];f=[]
    for j in range(60):
        a=random.random()*6.28;r=random.random()*.3;z=random.uniform(.12,.6);c=Vector((r*math.cos(a),r*math.sin(a),z));u=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,.4))).normalized()*.075;w=u.cross(Vector((0,.3,1))).normalized()*.05;k=len(v);v+=[tuple(c-u),tuple(c+w),tuple(c+u),tuple(c-w)];f.append((k,k+1,k+2,k+3))
    o=malha('sj%d'%i,v,f,soja);o.hide_render=True;SO.append(o.data)
def inst(me,loc,rz,s):o=bpy.data.objects.new('i',me);CO.objects.link(o);o.location=loc;o.rotation_euler=(0,0,rz);o.scale=(s,)*3;return o
MATO=[]
for i in range(420):
    x=random.uniform(-26,26);y=random.uniform(-12,16)
    if (abs(abs(x)-6.4)<4.9 and -1<y<11) or (abs(x)<9.5 and y<0 and random.random()<.93) or (abs(x)<1.5):continue
    MATO.append(inst(random.choice(CAP),(x,y,-.05),random.random()*6,random.uniform(.6,1.5)))
for j in range(16):
    for i in range(60):MATO.append(inst(random.choice(SO),(-34+i*1.15+random.uniform(-.15,.15),14.5+j*1.25,-.1),random.random()*6,random.uniform(1,1.35)))
# arvores
v=[];f=[]
for j in range(1500):
    c=random.choice([(0,0,0,1.5),(1.1,.3,-.3,1.1),(-1.1,.2,-.2,1.15),(.2,-.9,-.35,1.0),(.1,.4,.9,1.0)]);d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*c[3]*random.uniform(.75,1.05);p=Vector(c[:3])+Vector((d.x,d.y,d.z*.75));u=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*.17;w=u.cross(d).normalized()*.09;k=len(v);v+=[tuple(p-u),tuple(p+w),tuple(p+u),tuple(p-w)];f.append((k,k+1,k+2,k+3))
cop=malha('copa',v,f,folha);cop.hide_render=True;cop2=cop.data.copy();cop2.materials[0]=folha2;ARV=[]
for x,y,s in((-13.5,6,1.25),(-15.5,13,1.5),(13.8,3.5,1.1),(15.5,11,1.6),(0,15.5,1.5),(-20,2,1.3),(20.5,6,1.4),(-4,19,1.6),(6,20,1.5)):
    e=vz('arv',(x,y,-.1));tr=tubo('tr',(0,0,0),(0,0,2.6*s),.16*s,tronco,e);c=bpy.data.objects.new('cp',random.choice([cop.data,cop2]));CO.objects.link(c);c.parent=e;c.location=(0,0,3.5*s);c.scale=(s*1.15,s*1.15,s);c.rotation_euler=(0,0,random.random()*6);ARV.append((e,c,random.random()*6))
# cerca
CER=[]
for i in range(18):
    x=-24+i*2.8;CER.append(cx('mo',(x,13,.55),(.06,.06,.62),mad,.01))
for z in(.45,.8,1.1):CER.append(tubo('ar',(-24,12.93,z),(24,12.93,z),.008,aco2,v=6))
# chuva
def chuvam():
    v=[];f=[]
    for i in range(1500):
        x,y,z=random.uniform(-9,9),random.uniform(-6,8),random.uniform(0,9);l=random.uniform(.25,.5);w=.0035;k=len(v);sl=.35*l;v+=[(x-w,y,z),(x+w,y,z),(x+w+sl,y,z+l),(x-w+sl,y,z+l)];f.append((k,k+1,k+2,k+3))
    return v,f
agua=mat('agua',(.7,.8,.9),.2,emis=(.6,.75,1),es=.35);P(agua).inputs['Alpha'].default_value=.4;v,f=chuvam();CV=[malha('ch%d'%i,v,f,agua) for i in range(2)]
for o in CV:o.visible_shadow=False
# folhas voando
VO=[]
for i in range(26):
    u=.06;o=malha('fv',[(-u,0,0),(0,u*.6,0),(u,0,.01),(0,-u*.6,0)],[(0,1,2,3)],random.choice([folha,folha2,feno]));VO.append((o,random.uniform(-7,7),random.uniform(-6,3),random.uniform(.3,4.5),random.random(),random.uniform(6,11)))
# setas 3D e correntes de vento
def seta(nm,m):
    e=vz(nm);a=tubo(nm,(0,0,0),(0,0,.62),.085,m,e,20);bpy.ops.mesh.primitive_cone_add(vertices=28,radius1=.21,depth=.4,location=(0,0,.8));c=bpy.context.object;c.data.materials.append(m);c.parent=e
    for o in(a,c):o.visible_shadow=False
    return e,[a,c]
SP=[seta('sp',seta_p) for i in range(10)];SV=[seta('sv',seta_v) for i in range(8)];SL=[seta('sl',seta_l) for i in range(6)]
FL=[]
def fluxo(pts,m,r=.035):
    c=bpy.data.curves.new('fl','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;c.use_fill_caps=True;sp=c.splines.new('NURBS');sp.points.add(len(pts)-1);sp.order_u=4;sp.use_endpoint_u=True;sp.resolution_u=10
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    o=bpy.data.objects.new('fl',c);CO.objects.link(o);c.materials.append(m);o.visible_shadow=False;return o,c
vm=mat('vento',(.5,.8,1),.4,emis=(.12,.5,1),es=1.1);P(vm).inputs['Alpha'].default_value=.8;vm2=mat('vento2',(1,.4,.05),.4,emis=(1,.14,.0),es=1.0)
for i in range(7):
    y=.6+i*1.45;w=lambda:random.uniform(-.08,.08);h=.35+.18*(i%2);FL.append(fluxo([(-2.5,y,3.1+w()),(0,y,3.3+w()),(1.4,y,4.0+h),(2.9,y,4.9+h),(6.4,y,6.05+h),(9.6,y,5.6+h),(12,y,4.9+h),(15.5,y,4.7+h)],vm))
FD=[]
for i in range(6):
    x=6.4-1.3+i*.52;s=-1 if i<3 else 1;FD.append(fluxo([(x,-7.5,1.2+.2*i%.6),(x,-3.5,1.3),(x,0,1.5),(x+s*.2,3,1.9),(x+s*.6,5,2.9),(x+s*.9,5.8,3.9),(x+s*1.0,6,4.4)],vm2,.045))
# aviao agricola
AV=vz('av');AVo=[]
bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=1);o=bpy.context.object;o.scale=(1.9,.32,.36);o.data.materials.append(amar);bpy.ops.object.shade_smooth();o.parent=AV;AVo.append(o)
for c,h,m in(((.35,0,-.2),(.36,2.9,.045),amar),((-1.65,0,.12),(.22,.9,.03),amar),((-1.7,0,.42),(.2,.025,.36),amar),((.35,2.6,-.2),(.365,.16,.05),grafite),((.35,-2.6,-.2),(.365,.16,.05),grafite)):AVo.append(cx('as',c,h,m,.03,AV))
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.32,location=(.1,0,.3));o=bpy.context.object;o.scale=(1.5,.8,.85);o.data.materials.append(mat('vidro',(.03,.06,.09),.08,coat=1));bpy.ops.object.shade_smooth();o.parent=AV;AVo.append(o)
HE=cx('he',(1.93,0,0),(.015,.07,.75),grafite,.01,AV);AVo.append(HE)
# --- macros (cada um num canto distante do mundo)
def parafuso(e):   # telheiro: cabeca sextavada, arruela, borracha, rosca
    r=[tubo('pf',(0,0,.0),(0,0,-.34),.028,aco,e,24),tubo('ph',(0,0,.03),(0,0,.1),.075,aco,e,6),tubo('pa',(0,0,.012),(0,0,.032),.12,aco,e,40),tubo('pb',(0,0,-.012),(0,0,.012),.112,borr,e,40)]
    for i in range(13):
        bpy.ops.mesh.primitive_torus_add(major_radius=.03,minor_radius=.007,major_segments=24,minor_segments=6,location=(0,0,-.06-i*.021),rotation=(.12,0,0));o=bpy.context.object;o.data.materials.append(aco);bpy.ops.object.shade_smooth();o.parent=e;r.append(o)
    bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=.028,radius2=0,depth=.08,location=(0,0,-.38),rotation=(math.pi,0,0));o=bpy.context.object;o.data.materials.append(aco);o.parent=e;r.append(o);return r
M1=vz('m1',(60,0,0));m1=[]
def telhao(m,y0,y1):  # telha ampliada em corte
    pr=[];p=1.0;a=.2
    for i in range(-2,3):pr+=[(i*p-.5,a),(i*p-.26,a),(i*p-.12,0),(i*p+.36,0)]
    v=[];f=[];k=len(pr)
    for y in(y0,y1):
        for x,z in pr:v.append((x,y,z))
        for x,z in pr:v.append((x,y,z-.022))
    for i in range(k-1):f+=[(i,i+1,2*k+i+1,2*k+i),(k+i,3*k+i,3*k+i+1,k+i+1),(i,k+i,k+i+1,i+1)]
    return malha('tg',v,f,m)
TG=telhao(zinco,-.06,1.6);TG.parent=M1;m1.append(TG);TV=telhao(velho,-.35,1.6);TV.parent=M1
tc=[cx('c1',(0,.3,-.045),(2.4,.3,.02),amar,.008,M1),cx('c2',(0,.6,-.42),(2.4,.02,.38),amar,.01,M1),cx('c3',(0,.35,-.8),(2.4,.25,.02),amar,.01,M1)];m1+=tc
PF=[vz('pfe',(x,.1,.21),M1) for x in(-1.38,-.38,.62)];PFo=[parafuso(e) for e in PF];FU=[tubo('fu',(x,.1,.2),(x,.1,.206),.062,borr,M1,24) for x in(-1.38,-.38,.62)]
M2=vz('m2',(80,0,0));m2=[]   # terca na tesoura
m2+=viga('v2',(-2,.0,0),(2,.0,0),.5,.36,grafite,M2)+[cx('c',(0,.0,.49),(.1,1.6,.2),amar,.02,M2),cx('c',(.1,0,.66),(.1,1.6,.02),amar,.01,M2),cx('c',(.1,0,.28),(.1,1.6,.02),amar,.01,M2),cx('ch',(-.17,0,.42),(.06,.17,.16),grafite,.01,M2)]
B2=[];
for y in(-.09,.09):
    for z in(.4,.52):e=vz('b2',(-.24,y,z),M2);B2.append(e);m2+=[tubo('b',(0,0,0),(.5,0,0),.02,aco,e,16),tubo('b',(-.05,0,0),(0,0,0),.045,aco,e,6)]
M3=vz('m3',(100,0,0));m3=viga('v3',(0,0,-2.2),(0,0,0),.5,.4,grafite,M3)   # tesoura na coluna
m3+=[cx('p',(0,0,.02),(.34,.34,.025),grafite,.008,M3)];T3=vz('t3',(0,0,.07),M3);m3+=[cx('p',(0,0,0),(.34,.34,.025),grafite,.008,T3),tubo('t',(0,0,.0),(0,0,1.5),.13,grafite,T3,32),tubo('t',(.0,0,.35),(2.4,0,.95),.11,grafite,T3,32),tubo('t',(-.0,0,1.2),(2.4,0,2.0),.12,grafite,T3,32),cx('g',(.3,0,.35),(.32,.014,.3),grafite,.006,T3)]
B3=[]
for x in(-.25,.25):
    for y in(-.25,.25):e=vz('b3',(x,y,.1),M3);B3.append(e);m3+=[tubo('b',(0,0,-.16),(0,0,.04),.026,aco,e,16),tubo('b',(0,0,.0),(0,0,.05),.05,aco,e,6),tubo('b',(0,0,-.008),(0,0,.004),.066,aco,e,32)]
M4=vz('m4',(120,0,0));m4=viga('v4',(0,.2,.05),(0,.2,3),.5,.4,grafite,M4)   # chumbador em corte
m4+=[cx('p',(0,.2,.03),(.45,.42,.03),grafite,.008,M4),cx('bl',(0,.75,-.95),(.95,.55,.93),conc,.01,M4),cx('tr',(-2.6,.75,-1.05),(1.65,.55,1.0),terra,0,M4),cx('tr',(2.6,.75,-1.05),(1.65,.55,1.0),terra,0,M4),cx('tr',(0,.75,-2.6),(4.25,.55,.7),terra,0,M4),cx('tf',(0,3.3,-1.1),(4.25,2,1.03),terra,0,M4)]
B4=[]
for x in(-.33,.33):
    e=vz('b4',(x,.12,.06),M4);B4.append(e);m4+=[tubo('b',(0,0,.14),(0,0,-1.25),.04,amar,e,20),tubo('b',(0,0,-1.25),(-.3 if x>0 else .3,0,-1.25),.04,amar,e,20),tubo('b',(0,0,.0),(0,0,.07),.075,aco,e,6),tubo('b',(0,0,-.01),(0,0,.006),.1,aco,e,32)]
m4+=[tubo('ve',(s*.75,.19,-.2),(s*.75,.19,-1.7),.022,ferr,M4,10) for s in(-1,1)]+[tubo('ve',(-.78,.18,-z),(.78,.18,-z),.018,ferr,M4,10) for z in(.35,.8,1.6)]
M5=vz('m5',(140,0,0));m5=[];EL=[]   # corrente
bpy.ops.mesh.primitive_torus_add(major_radius=.3,minor_radius=.075,major_segments=56,minor_segments=18);to=bpy.context.object;co=np.array([w.co for w in to.data.vertices]);co[:,1]+=np.sign(co[:,1])*.17*np.clip(abs(co[:,1])/.12,0,1);to.data.vertices.foreach_set('co',co.ravel());to.data.materials.append(aco);bpy.ops.object.shade_smooth();fraco=suja(mat('fraco',(.4,.1,.03),.8,.3),(.22,.05,.015),(.62,.2,.06),9,.9,.6,bump=.6,bs=30,mundo=False)
for i in range(9):
    e=vz('el',(0,0,(4-i)*.72),M5);o=bpy.data.objects.new('elo',to.data.copy());CO.objects.link(o);o.parent=e;o.rotation_euler=(math.pi/2,0,(math.pi/2)*(i%2)+.12);o.data.materials[0]=fraco if i==4 else aco;EL.append(e);m5.append(o)
to.hide_render=True
M6=vz('m6',(160,0,0));m6=[]   # quadro que entorta
def quadro(xc,comx):
    e=vz('q',(xc,0,0),M6);r=[];sk=vz('sk',(0,0,0),e)
    for x in(-1.3,1.3):r+=viga('q',(x,0,0),(x,0,2.6),.18,.14,grafite,sk)
    r+=viga('q',(-1.3,0,2.6),(1.3,0,2.6),.2,.14,grafite,sk);xx=[tubo('qx',(-1.25,0,.12),(1.25,0,2.5),.035,amar,sk),tubo('qx',(1.25,0,.12),(-1.25,0,2.5),.035,amar,sk)] if comx else []
    return sk,r+xx+[cx('b',(0,0,-.08),(1.7,.5,.08),conc,.02,e)],xx
Q1=quadro(0,True);m6+=Q1[1];m6.append(cx('ch',(0,2,-.2),(14,6,.05),terra,0,M6))
MAC={1:m1,2:m2,3:m3,4:m4,5:m5,6:m6}
# bonecos
FZ=Boneco('fazendeiro.glb',1.78);MT=Boneco('metalurgico.glb',1.8)
# --- ceu
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;N=nt.nodes;Lk=nt.links;bg=N['Background'];tc_=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,3.2);Lk.new(tc_.outputs['Generated'],mp.inputs[0])
nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.3;nz.inputs['Detail'].default_value=10;nz.inputs['Roughness'].default_value=.6;nz.inputs['Distortion'].default_value=.35;Lk.new(mp.outputs[0],nz.inputs['Vector']);sp=N.new('ShaderNodeSeparateXYZ');Lk.new(tc_.outputs['Generated'],sp.inputs[0])
def rampa(fonte,els):
    r=N.new('ShaderNodeValToRGB');Lk.new(fonte,r.inputs[0]);e=r.color_ramp.elements
    while len(e)<len(els):e.new(.5)
    for a,(p,c) in zip(e,els):a.position=p;a.color=(*c,1)
    return r
def mixc(a,b,f=None,v=None):
    m=N.new('ShaderNodeMix');m.data_type='RGBA';Lk.new(a,m.inputs[6]);Lk.new(b,m.inputs[7])
    if f:Lk.new(f,m.inputs[0])
    else:m.inputs[0].default_value=v
    return m
g1=rampa(sp.outputs[2],[(0,(.2,.17,.15)),(.06,(.17,.18,.2)),(.35,(.05,.065,.09)),(1,(.02,.03,.045))]);n1=rampa(nz.outputs[0],[(.32,(.012,.016,.024)),(.5,(.08,.095,.12)),(.7,(.24,.26,.29))]);tp=mixc(g1.outputs[0],n1.outputs[0],v=.72)
g2=rampa(sp.outputs[2],[(0,(1,.62,.3)),(.07,(.95,.68,.42)),(.28,(.36,.55,.8)),(1,(.1,.25,.55))]);n2=rampa(nz.outputs[0],[(.46,(0,0,0)),(.66,(1,1,1))]);cl=N.new('ShaderNodeRGB');cl.outputs[0].default_value=(1,.86,.72,1);ds=mixc(g2.outputs[0],cl.outputs[0],f=n2.outputs[0]);CEU=mixc(tp.outputs[2],ds.outputs[2],v=0);Lk.new(CEU.outputs[2],bg.inputs[0])
LZ={}
def luz(n,t,loc,rot,cor,e,s=2):
    d=bpy.data.lights.new(n,t);d.color=cor;d.energy=e
    if t=='AREA':d.size=s
    if t=='SUN':d.angle=R(s)
    o=bpy.data.objects.new(n,d);CO.objects.link(o);o.location=loc;o.rotation_euler=rot;LZ[n]=o;return o
luz('sol','SUN',(0,0,20),(R(58),0,R(-42)),(1,.8,.58),3,2);luz('raio','SUN',(0,0,20),(R(50),0,R(140)),(.65,.8,1),0,3);luz('chave','AREA',(0,-6,4),(R(60),0,0),(1,.9,.78),0,3);luz('rec','AREA',(3,4,3),(R(-70),0,R(20)),(.6,.8,1),0,2);luz('dentro','AREA',(6.4,5,4.0),(0,0,0),(1,.72,.42),0,3);luz('dentroA','AREA',(-6.4,4,3.4),(0,0,0),(1,.7,.4),0,3)
cd=bpy.data.cameras.new('cam');cd.sensor_fit='VERTICAL';cd.sensor_height=36;cam=bpy.data.objects.new('cam',cd);CO.objects.link(cam);sc.camera=cam;cd.dof.use_dof=True
K=.12
# (t, camera0, alvo0, camera1, alvo1, lente, foco(None=alvo), abertura f, ambiente)
SH=[(0,(-5.2,-7.4,1.5),(-6.3,1,4.3),(-5.0,-9.2,1.6),(-6.2,0,4.7),28,None,9,'t'),
(ini(2)-K,(-1,-19,3.0),(-1.0,2,4.0),(0,-16.5,2.7),(-.6,2,3.9),38,None,16,'t'),
(ini(3)-K,(-10.2,-5.2,1.1),(-6.6,2.5,4.9),(-9.6,-6.4,1.3),(-7.2,1,5.6),30,None,16,'t'),
(ini(4)-K,(0,-11,2.2),(1.5,2,3.4),(3.2,-10,2.4),(5.8,2,3.3),34,None,16,'t'),
(ini(6)-K,(.6,-15.5,2.2),(0,0,3.6),(-.4,-14,2.1),(0,0,3.5),36,None,16,'t'),
(ini(8)-K,(.5,-8.3,1.6),(-.1,-4.4,1.6),(.2,-7.4,1.6),(-.1,-4.4,1.62),50,(-.1,-4.5,1.5),2.2,'t'),
(ini(9)-K,(-3.6,-13.0,4.0),(4.6,1,3.3),(-2.4,-13.0,3.8),(4.9,1,3.4),38,None,16,'d'),
(ini(11)-K,(-2.4,-8.6,4.6),(6.2,3,4.8),(-.6,-9.6,4.6),(6.4,3,4.9),38,None,16,'d'),
(ini(13)-K,(-4.0,-9.0,2.2),(5.5,3,6.8),(-2.5,-9.6,2.4),(7.0,3,6.6),34,None,16,'d'),
(ini(14)-K,(4.0,-12.5,1.9),(6.3,0,2.8),(5.2,-10.8,1.9),(6.4,0,2.8),36,None,16,'t'),
(ini(15)-K,(6.0,-4.2,1.9),(6.4,5,3.3),(6.3,-2.6,1.8),(6.4,5,3.5),26,None,11,'t'),
(ini(16)-K,(1.2,-9.6,3.6),(6.4,3,4.1),(2.6,-10.2,3.5),(6.4,3,4.2),38,None,16,'d'),
(ini(17)-K,(1.5,-6.4,1.7),(2.0,-3,1.62),(1.7,-5.6,1.65),(2.0,-3,1.62),55,(2.0,-3.1,1.6),2,'d'),
(ini(18)-K,(-1.5,-8.5,3.6),(6.0,3.5,2.9),(1.0,-9.8,4.2),(6.3,3.5,2.9),36,None,16,'d'),
(ini(19)-K,(61.0,-3.5,1.0),(60.1,.2,-.02),(60.4,-3.0,.6),(60.1,.2,.0),50,(60,.1,.1),2.4,'m'),
(ini(20)-K,(78.2,-2.6,1.35),(79.95,0,.38),(78.0,-2.0,1.05),(79.95,0,.42),50,(79.8,-.1,.42),2.8,'m'),
(ini(21)-K,(98.8,-3.6,.9),(100.35,0,.25),(98.3,-3.1,.75),(100.3,0,.3),48,(100,-.2,.1),3,'m'),
(ini(22)-K,(121.2,-4.6,1.0),(120,.4,.05),(120.7,-4.3,.2),(120,.4,-.6),42,(120,.15,-.3),4,'m'),
(ini(23)-K,(141.4,-4.6,.5),(140,0,.1),(140.8,-3.6,.25),(140,0,.0),50,(140,-.1,0),2.2,'m'),
(ini(25)-K,(-4.2,-1.6,1.7),(2.4,1.2,2.2),(-3.4,-1.2,1.7),(2.4,1.2,2.2),34,None,9,'d'),
(ini(26)-K,(2.0,-4.6,1.65),(3.2,-1,1.6),(2.2,-4.2,1.6),(3.2,-1,1.62),50,(3.1,-1.2,1.5),2.4,'d'),
(ini(27)-K,(160.8,-7.6,2.0),(160,0,1.45),(160.2,-7.0,1.8),(160,0,1.45),44,None,8,'d'),
(ini(28)-K,(58.7,-3.3,1.9),(60.0,.2,.05),(59.3,-2.9,1.6),(60.1,.2,.08),50,(60.0,.1,.2),3,'m'),
(ini(29)-K,(-14.0,-6.8,2.4),(-6.6,4,2.7),(-12.8,-7.8,2.5),(-6.4,4,2.7),34,None,16,'d'),
(ini(30)-K,(-2.6,-10.5,1.4),(5.9,2,3.3),(.9,-9.6,1.7),(4.4,0,2.7),36,None,16,'d'),
(ini(32)-K,(6.4,-1.3,1.5),(6.2,3.2,3.9),(6.4,.4,1.4),(6.0,3.8,4.6),24,None,11,'i'),
(ini(33)-K,(6.2,.6,2.2),(7.9,1.4,4.8),(6.3,.8,2.5),(8.0,1.4,4.8),30,None,8,'i'),
(ini(34)-K,(2.9,-10.2,1.75),(3.6,-4,1.6),(3.3,-9.4,1.7),(3.6,-4,1.62),44,(3.6,-4.6,1.4),3.5,'d'),
(ini(36)-K,(3.0,-9.6,1.75),(3.7,-4,1.75),(3.6,-13.5,2.6),(4.2,-2,2.6),38,(3.7,-4.5,1.5),6,'d'),(DUR+1,)]
def ver(obs,v):
    for o in obs:
        if o.hide_render==v:o.hide_render=not v
FRENTE=lambda g:[o for o,k in g['par'] if k=='frente'];TODASP=lambda g:[o for o,k in g['par']];TL=lambda g:[o for _,o,_,_ in g['telhas']]
OUT_=[o for o in bpy.data.objects if o.type=='MESH' and abs(o.matrix_world.translation.x)<50]
def voa(g,t0,t,ordem,vel=1.):
    for e,o,s,i in g['telhas']:
        k=ordem.index((s,i));tau=max(0,t-t0-k*.27);b=e['b'] if 'b' in e else None
        if b is None:e['b']=b=[*e.location,*e.rotation_euler]
        tr=.035*math.sin(t*38+k)*(1 if tau<=0 else 0);h=k*1.7
        e.location=(b[0]+vel*(.5+1.1*math.sin(h))*tau**1.3,b[1]-vel*(1.9+1.3*math.cos(h*1.3))*tau**1.25,b[2]+vel*(2.5*tau-.3*tau*tau)+abs(tr))
        e.rotation_euler=(b[3]+1.7*math.sin(h)*tau,b[4]-(1.5+.6*math.cos(h))*tau*(1 if s>0 else -1)+tr*.6,b[5]+1.1*math.cos(h)*tau)
ORD=[(-1,0),(-1,1),(1,0),(-1,2),(1,1),(-1,3),(1,2),(-1,4),(1,3),(1,4)]
def restaura(g):
    for e,o,s,i in g['telhas']:
        if 'b' in e:b=e['b'];e.location=b[:3];e.rotation_euler=b[3:]
def corre(L_,t,v=.55,seg=.34):
    for i,(o,c) in enumerate(L_):
        u=(t*v+i*.37)%1*(1+seg);c.bevel_factor_start=max(0,min(1,u-seg));c.bevel_factor_end=max(0,min(1,u))
def parado(t,f=0):s=math.sin(t*2.1+f);return dict(torso=(1.2*s,0,0),head=(-1*s,0,3*math.sin(t*.9+f)),omE=(3*s,9,0),omD=(-3*s,-9,0),ctE=(-16,0,0),ctD=(-16,0,0))
def mix(a,b,u):
    r={}
    for k in set(a)|set(b):
        if k in('aponta',):r[k]=b.get(k,a.get(k)) if u>.4 else a.get(k);continue
        z=0 if k=='dz' else .35 if k.startswith('mao') else (0,0,0);x=a.get(k,z);y=b.get(k,z);r[k]=x+(y-x)*u if not isinstance(z,tuple) else tuple(p+(q-p)*u for p,q in zip(x,y))
    return r
CINT=dict(omE=(18,42,0),ctE=(-95,0,55),maoE=.8);CINT2=dict(**CINT,omD=(18,-42,0),ctD=(-95,0,-55),maoD=.8);CAB=dict(omE=(-20,150,0),omD=(-20,-150,0),ctE=(0,55,0),ctD=(0,-55,0),maoE=.1,maoD=.1)
QUEIXO=dict(omD=(-30,-10,0),ctD=(-112,0,-25),maoD=.7,omE=(-28,6,0),ctE=(-80,0,-40),head=(4,0,-6));OMB=dict(omE=(-18,36,0),omD=(-18,-36,0),ctE=(-66,0,40),ctD=(-66,0,-40),maoE=.05,maoD=.05,head=(0,13,0))
def upd(t):
    k=max(i for i in range(len(SH)-1) if SH[i][0]<=t+1e-6);s=SH[k];t0,t1=s[0],SH[k+1][0];u=(t-t0)/(t1-t0);u=u*.6+.4*u*u*(3-2*u);amb=s[8];q=lambda i:t>=ini(i)-K;ent=lambda a,b:q(a) and not q(b)
    p=Vector(s[1]).lerp(Vector(s[3]),u);a=Vector(s[2]).lerp(Vector(s[4]),u);tem=amb=='t'
    if tem:a+=Vector((.03*math.sin(t*9),0,.03*math.sin(t*11.3)));p+=Vector((.012*math.sin(t*8),0,.012*math.sin(t*10)))
    cam.location=p;cam.rotation_euler=(a-p).to_track_quat('-Z','Y').to_euler();cd.lens=s[5];cd.dof.focus_distance=(Vector(s[6] or a)-p).length;cd.dof.aperture_fstop=s[7]*(.3 if amb=='m' or (p.x>50 and p.x<150) else 1)
    mac=1 if p.x>50 and p.x<70 else 2 if 70<p.x<90 else 3 if 90<p.x<110 else 4 if 110<p.x<130 else 5 if 130<p.x<150 else 6 if p.x>150 else 0
    for n_,ob in MAC.items():ver(ob,mac==n_)
    if mac==1:
        ruim=q(28);ver(m1,True);ver([TG],not ruim);ver([TV],ruim)
        for i,(e,ob) in enumerate(zip(PF,PFo)):
            ver(ob,not ruim or i==0);r_=ss(ini(19)+.05+i*.55,ini(19)+.6+i*.55,t) if not ruim else .55;e.location.z=.215+.62*(1-r_);e.rotation_euler=((0,.28,0) if ruim else (0,0,-14*r_))
        for i,o in enumerate(FU):ver([o],ruim and i>0)
        P(tc[0].data.materials[0])
    else:
        for ob in PFo:ver(ob,False)
        ver([TV]+FU,False)
    if mac==2:
        for i,e in enumerate(B2):e.location.x=-.24-.7*(1-ss(ini(20)+.1+i*.22,ini(20)+.45+i*.22,t));e.rotation_euler=(9*ss(ini(20)+.1+i*.22,ini(20)+.7+i*.22,t),0,0)
    if mac==3:
        T3.location.z=.07+.9*(1-ss(ini(21)-.1,ini(21)+.45,t))
        for i,e in enumerate(B3):r_=ss(ini(21)+.4+i*.14,ini(21)+.75+i*.14,t);e.location.z=.1+.6*(1-r_);e.rotation_euler=(0,0,8*r_)
    if mac==5:
        q_=ini(24)+.12;tau=max(0,t-q_);es=ss(ini(23),q_,t);treme=.012*es*math.sin(t*70)
        for i,e in enumerate(EL):
            b=(4-i)*.72*(1+.02*es);e.location=(treme,0,b+(0 if i<4 else -3.2*tau*tau-.6*tau if i>4 else -.9*tau*tau));e.rotation_euler=(0,(1.4*tau if i==4 else .0),(2.6*tau if i==4 else 0))
            if i<4:e.location.z+=.12*math.exp(-tau*5)*math.sin(tau*26) if tau>0 else 0
        m5[4].scale=(1,1,1) if tau<=0 else (1.12,1,1)
    if mac==6:
        x_=ss(ini(27)+1.35,ini(27)+1.75,t);a_=.34*math.sin((t-ini(27))*4.2)*(1-x_)*ss(ini(27),ini(27)+.3,t)+.012*math.sin(t*30)*x_;Q1[0].matrix_basis=Matrix(((1,0,a_,0),(0,1,0,0),(0,0,1-abs(a_)*.12,0),(0,0,0,1)))
        ver(Q1[2],x_>.02)
        for o in Q1[2]:o['z']=0
    # mundo externo so quando aparece
    fora=mac in(0,)
    if fora!=upd.fora:
        for o in OUT_:o.hide_viewport=not fora
        upd.fora=fora
    osso=q(18) and not q(30) and fora;semA=(q(3) or q(29)) 
    if fora:
        # telhado A
        if q(29):ver(TL(BA)+[BA['cum']],False)
        elif not q(2):ver(TL(BA),True);ver([BA['cum']],False);voa(BA,-.75,t,ORD)
        elif ent(2,3):ver(TL(BA),True);ver([BA['cum']],True);restaura(BA);voa(BA,ini(3)+5,t,ORD)
        elif ent(3,4):ver(TL(BA),True);ver([BA['cum']],t<ini(3)+.3);voa(BA,ini(3)-.05,t,ORD,1.15)
        else:ver(TL(BA)+[BA['cum']],False)
        ver(TODASP(BA),not q(29));ver(BA['port'],False);ver(FRENTE(BA),not q(29))
        # telhado B
        vt=[];X29=ent(18,19)
        some=ss(ini(18)-.05,ini(18)+.7,t) if X29 else 0
        restaura(BB) if 'b' in BB['telhas'][0][0] else None
        for e,o,s_,i in BB['telhas']:
            if 'b' not in e:e['b']=[*e.location,*e.rotation_euler]
            if ent(11,14) or ent(16,17):e.location.z=e['b'][2]+(.03+.03*math.sin(t*24+i*2))*ss(ini(12),ini(12)+.4,t)
            if X29:e.location.z=e['b'][2]+7*ss(ini(18)-.05+i*.06,ini(18)+.65+i*.06,t)
        ver(TL(BB)+[BB['cum']],not ent(18,30) or (X29 and t<ini(18)+.95));ver([BB['cum']],not ent(18,30))
        ver(TODASP(BB),not ent(16,17) and not ent(18,30));ver([o for o,k_ in BB['par'] if k_=='fundo'],not ent(18,30))
        ab=1 if ent(15,17) or ent(32,34) else ss(ini(14)-.05,ini(14)+1.2,t) if ent(14,15) else 0;BB['ptE'].location.x=3.75*ab*-1
        ver(BB['port'],not ent(16,17) and not ent(18,30) and not ent(15,16) and not ent(32,34))
        ver(TL(BB),(not ent(18,30) or (X29 and t<ini(18)+.95)));ver(INT,True)
        # terreno distante so em plano aberto
        chuva=tem;ver(CV,chuva)
        if chuva:
            z=(t*11)%9
            for i,o in enumerate(CV):o.location=(p.x-2+.35*(z-4),p.y+7.5,-z+9*i-1)
        ver([o for o,*_ in VO],tem)
        if tem:
            for o,x,y,z_,f_,v_ in VO:
                u_=((t*v_/16+f_)%1);o.location=(p.x-9+18*u_,p.y+7+y*.6,z_+.5*math.sin(u_*14+f_*9));o.rotation_euler=(t*7+f_*6,t*5,f_*9)
        for e,c_,f_ in ARV:
            g_=(.13+.05*math.sin(t*5+f_)+.03*math.sin(t*11+f_)) if tem else .012*math.sin(t*1.4+f_);e.rotation_euler=(0,g_*.5,0);c_.rotation_euler=(.04*math.sin(t*9+f_) if tem else 0,g_*1.1,c_.rotation_euler.z)
        # setas e fluxos
        def poe(L_,n_,f):
            for i,(e,ob) in enumerate(L_):
                v=i<n_;d=f(i) if v else None;v=v and d and d[2]>.02;ver(ob,bool(v))
                if v:e.location=d[0];e.rotation_euler=d[1];e.scale=(d[2],)*3
        def noteto(i):s_=-1 if i%2 else 1;y=1.0+(i//2)*2.0;u_=.5;x=s_*BW*u_;return 6.4+x,y,BH+(BR-BH)*(1-u_)+.3,s_
        def cima(i):x,y,z_,s_=noteto(i);b_=.22*abs(math.sin(t*4+i*.5));return (x,y,z_+b_),(0,s_*INC*1.0,0),1.45*pop(ini(12)-.02+i*.05 if ent(11,14) else ini(16)-.1+i*.03,t)
        def baixo(i):x,y,z_,s_=noteto(i);b_=.25*abs(math.sin(t*4+i*.5));vira=1-ss(ini(10)-.02,ini(10)+.25,t);return (x,y,z_+1.45+b_),(math.pi,0,0),1.45*pop(ini(9)+1.2+i*.05,t)*(vira if q(10) else 1)
        poe(SV,8,baixo) if ent(9,11) else poe(SV,0,None)
        if ent(10,11):poe(SP,8,lambda i:((lambda c_:(c_[0],c_[1],1.45*pop(ini(10)+.12+i*.03,t)))(cima(i))))
        elif ent(12,13) or ent(16,17):poe(SP,10,cima)
        else:poe(SP,0,None)
        if ent(15,16):poe(SL,6,lambda i:((6.4+(-1 if i%2 else 1)*1.5,2.6+(i//2)*2,3.0+.3*abs(math.sin(t*5+i))),(0,0,0),1.05*pop(ini(15)+.8+i*.06,t)))
        elif ent(16,17):poe(SL,6,lambda i:((6.4+(-1 if i%2 else 1)*1.7,1.0+(i//2)*2.4,2.5+.3*abs(math.sin(t*5+i))),(0,0,0),1.35*pop(ini(16)+.75+i*.05,t)))
        else:poe(SL,0,None)
        v=ent(11,14);ver([o for o,_ in FL],v);corre(FL,t-ini(11)+.35) if v else None;v=ent(14,17);ver([o for o,_ in FD],v and t>ini(14)+.9);corre(FD,t-ini(14)-.9,.75,.4) if v else None
        v=ent(13,14);ver(AVo,v)
        if v:u_=(t-ini(13)+K)/(ini(14)-ini(13));AV.location=(-6+21*u_,1.5+2*u_,8.1+.5*math.sin(u_*3));AV.rotation_euler=(R(-14+10*u_),R(-4),R(6));HE.rotation_euler=(t*60,0,0)
        gl=ent(25,27);P(amar).inputs['Emission Color'].default_value=(*AM,1);P(amar).inputs['Emission Strength'].default_value=(.35+.45*abs(math.sin(t*5))) if gl or ent(32,34) else 0
        gr=ss(ini(18)+.9,ini(18)+2.4,t) if X29 else 0
        for g_ in(grafite,):P(g_).inputs['Emission Color'].default_value=(*AM,1);P(g_).inputs['Emission Strength'].default_value=(.07*gr)*abs(math.sin(t*4.5)) if X29 else 0
        ver(BB['x'],True)
    else:ver(FL_:=[o for o,_ in FL+FD],False);ver(CV+AVo+[o for o,*_ in VO],False);P(amar).inputs['Emission Strength'].default_value=0;P(grafite).inputs['Emission Strength'].default_value=0;[ver(ob,False) for _,ob in SP+SV+SL]
    # luz
    flash=0
    for a_,f_ in((.0,1),(.95,.8),(ini(2)+.5,.7),(ini(3)+.35,1),(ini(5)+.1,.8),(ini(7)+.1,.6),(ini(14)+.7,.7)):
        d=t-a_
        if 0<=d<.42:flash=max(flash,f_*math.exp(-d*8)*(1 if d<.07 or d>.12 else .3))
    dia=0 if tem else 1;CEU.inputs[0].default_value=dia;bg.inputs[1].default_value=(1.55+4*flash) if tem else .75 if amb=='m' else .95
    LZ['sol'].data.energy=0 if tem else 3.6 if amb!='m' else .6;LZ['raio'].data.energy=.25+7*flash if tem else 0;LZ['dentro'].data.energy=(260 if tem else 700 if amb=='i' else 60) if mac==0 else 0;LZ['dentroA'].data.energy=170 if tem and not q(3) else 60 if tem else 0
    lc=LZ['chave'];rc=LZ['rec']
    if mac:
        c0=Vector((mac*20+40,0,0));lc.location=c0+Vector((-2.4,-2.6,3.2));lc.rotation_euler=(c0-lc.location).to_track_quat('-Z','Y').to_euler();lc.data.energy=230 if amb=='m' else 90;lc.data.size=1.6;rc.location=c0+Vector((3,2.4,1.8));rc.rotation_euler=(c0-rc.location).to_track_quat('-Z','Y').to_euler();rc.data.energy=170 if amb=='m' else 40;bg.inputs[1].default_value=.16 if amb=='m' else .9
    else:
        lc.location=p+Vector((-1.8,.3,1.6));lc.rotation_euler=(a-lc.location).to_track_quat('-Z','Y').to_euler();lc.data.size=2;lc.data.energy=(190 if tem else 90) if (ent(8,9) or ent(17,18) or ent(26,27) or q(34) or not q(2)) else 0;rc.data.energy=0
    for o_ in LZ.values():o_.hide_render=o_.data.energy<=0
    # atuacao
    vf=vm_=False;b_=math.sin(t*6.2)
    if not fora:pass
    elif not q(2):vf=True;FZ.pose((-5.1,-4.6,0),170+4*math.sin(t*5),**mix(parado(t),{**CAB,'torso':(-7+2*math.sin(t*9),0,0),'head':(-16,0,6*math.sin(t*4))},pop(-.2,t,.3)))
    elif ent(2,3):vf=True;FZ.pose((-2.2,-6.0,0),165,torso=(16,0,-4),omE=(-60,30,0),ctE=(-95,0,0),omD=(-20,-20,0),ctD=(-70,0,0),head=(8,0,14*math.sin(t*3)),cxE=(-14,0,0),joE=(14,0,0))
    elif ent(3,4):pass
    elif ent(4,6):vf=True;FZ.pose((1.2,-4.2,0),205-55*ss(ini(4)-.1,ini(4)+.5,t),**mix(parado(t),dict(omD=(-86,-8,0),ctD=(-6,0,0),aponta='D',maoD=.9,torso=(3,0,0)),pop(ini(4)+.2,t)))
    elif ent(6,8):vf=True;FZ.pose((0,-5.4,0),180,**mix(parado(t),dict(head=(-4,0,-40+80*ss(ini(7)-.2,ini(7)+.25,t)),torso=(0,0,-12+24*ss(ini(7)-.2,ini(7)+.25,t)),**CINT2),1))
    elif ent(8,9):vf=True;FZ.pose((-.1,-4.5,0),8,**mix(parado(t),{**QUEIXO,'head':(3,9*math.sin(t*3.2),-10)},pop(ini(8)-.1,t)))
    elif ent(9,11):vm_=vf=True;MT.pose((1.9,-3.4,0),10,**mix(mix(parado(t),{**CINT,'omD':(-40,-22,0),'ctD':(-55-10*b_,0,0),'maoD':.1},1),dict(omD=(0,-158-7*math.sin(t*14),0),ctD=(0,-6,0),maoD=.95,aponta='D',head=(-4,0,0)),ss(ini(10)-.05,ini(10)+.2,t)));FZ.pose((.6,-3.1,0),-8,**mix(parado(t,1),{**QUEIXO,'head':(4*b_,0,-22)},1))
    elif ent(11,14):vf=vm_=False
    elif ent(14,15):vm_=True;MT.pose((3.2,-3.4,0),25,**mix(parado(t),dict(omD=(-70,-52,0),ctD=(-10,0,0),aponta='D',maoD=.9,head=(0,0,24),**CINT),1))
    elif ent(17,18):vf=True;FZ.pose((2.0,-3.1,0),6,**mix(parado(t),OMB,pop(ini(17)-.1,t)))
    elif ent(18,19):vm_=True;MT.pose((1.75,-2.6,0),-34,**mix(parado(t),dict(omE=(-84,34+8*b_,0),ctE=(-12,0,0),maoE=.05,head=(0,0,-20),omD=(18,-42,0),ctD=(-95,0,-55),maoD=.8),pop(ini(18)-.05,t)))
    elif ent(25,26):vm_=True;MT.pose((-.1,-.1,0),-62,**mix(parado(t),dict(omE=(10,104+4*b_,0),ctE=(0,8,0),aponta='E',maoE=.9,omD=(18,-42,0),ctD=(-95,0,-55),maoD=.8,head=(-5,0,-30+36*ss(ini(25)+.7,ini(25)+1.0,t))),1))
    elif ent(26,27):vm_=True;MT.pose((3.1,-1.3,0),14,**mix(parado(t),dict(omD=(-62,-8,0),ctD=(-88,0,22*math.sin(t*13)),aponta='D',maoD=.9,head=(4,0,14*math.sin(t*9)),**CINT),1))
    elif ent(29,30):vf=vm_=True;FZ.pose((-9.8,-2.4,0),165,**mix(parado(t),{**CAB,'head':(-4,8*math.sin(t*3),0)},pop(ini(29)+.35,t)));MT.pose((-11.2,-2.2,0),185,**mix(parado(t,2),{**CINT2,'head':(0,0,12*math.sin(t*5))},1))
    elif ent(30,32):
        vf=vm_=True;u_=pop(ini(31)-.05,t);MT.pose((1.6,-3.6,0),-2,**mix({**parado(t),**CINT2},dict(omD=(-46,-24,0),ctD=(-70,0,0),maoD=.95,omE=(18,42,0),ctE=(-95,0,55),maoE=.8,head=(4*b_,0,0)),u_));FZ.pose((3.1,-3.3,0),-14,**mix(parado(t,1),dict(omE=(-44,24,0),ctE=(-66,0,0),maoE=.95,head=(3*b_,0,-8)),u_))
    elif ent(32,34):vf=q(32) and not q(33);FZ.pose((5.0,2.3,.03),200,**mix(parado(t),dict(head=(-34,0,-6),torso=(-7,0,0),omD=(-150,-14,0),ctD=(-20,0,0),aponta='D',maoD=.9),pop(ini(32)+.3,t)))
    elif q(34):
        vf=vm_=True;ac=ss(ini(36)+.1,ini(36)+.5,t);cm=ss(ini(35)-.1,ini(35)+.2,t)*(1-ac)
        a1=mix(parado(t),dict(omD=(-46+8*b_,-18,0),ctD=(-72+10*b_,0,0),maoD=.1,omE=(-26,12,0),ctE=(-62-8*b_,0,0),maoE=.2,head=(3*b_,0,4*math.sin(t*2.3))),1);a1=mix(a1,dict(omD=(-62,-6,0),ctD=(-34,0,0),aponta='D',maoD=.95,head=(6,0,0),**CINT),cm);a1=mix(a1,dict(omD=(-14,-118-6*math.sin(t*12),0),ctD=(0,-42-14*math.sin(t*12),0),maoD=.02,head=(-3,0,0)),ac);MT.pose((2.95,-4.5,0),8,**a1)
        FZ.pose((4.2,-4.4,0),-12,**mix(mix(parado(t,1),{**CINT2,'head':(5*max(0,math.sin(t*4)),0,-20)},1),dict(omE=(-14,116+6*math.sin(t*11),0),ctE=(0,40+14*math.sin(t*11),0),maoE=.02,omD=(18,-42,0),ctD=(-95,0,-55),maoD=.8,head=(-3,0,0)),ac))
    FZ.ver(vf);MT.ver(vm_)
upd.fora=None
S_=int(os.environ.get('S',3));sc.render.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=S_;c.use_denoising=True;c.use_adaptive_sampling=False;c.denoising_quality='BALANCED';c.denoising_prefilter='FAST';c.max_bounces=2;c.diffuse_bounces=1;c.glossy_bounces=1;c.transmission_bounces=0;c.transparent_max_bounces=10;c.sample_clamp_indirect=3;c.sample_clamp_direct=12;c.use_fast_gi=False;c.use_light_tree=False;w.light_settings.ao_factor=.25;w.light_settings.distance=2.5;w.cycles.sampling_method='MANUAL';w.cycles.sample_map_resolution=256
for m in bpy.data.materials:m.cycles.emission_sampling='NONE'
sc.render.use_persistent_data=True;c.seed=3;sc.render.resolution_x=int(os.environ.get('LG',612));sc.render.resolution_y=sc.render.resolution_x*16//9;sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.3
if __name__=='__main__':
    od=os.environ.get('OUT','g');os.makedirs(od,exist_ok=True);arg=sys.argv[1]
    if arg=='proj':
        from bpy_extras.object_utils import world_to_camera_view as wc
        SE=json.load(open('setas.json'));out={}
        for f in range(int(DUR*30)):
            t=f/30;at=[(i,a) for i,a in enumerate(SE) if a['t0']<=t<a['t1']]
            if at:upd(t);bpy.context.view_layer.update();out[f]=[(i,*[round(v,4) for v in wc(sc,cam,Vector(a['p']))[:2]]) for i,a in at]
        json.dump(out,open('proj.json','w'));sys.exit()
    fr=[round(float(x)*30) for x in arg[1:].split(',')] if arg[0]=='t' else [int(x) for x in open(arg).read().split()]
    for f in fr:
        pth=f'{od}/{f:05d}.jpg'
        if os.path.exists(pth):continue
        t0=time.time();upd(f/30);sc.render.filepath=os.path.abspath(pth);bpy.ops.render.render(write_still=True);print('QUADRO',f,round(time.time()-t0,1),flush=True)
