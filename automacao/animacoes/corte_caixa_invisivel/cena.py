# Reel 2 da serie em corte: caixa de som invisivel sob o gesso. Reaproveita materiais e pessoas dos episodios anteriores.
import os,sys,math,random,json,time
A=os.path.dirname(os.path.abspath(__file__));N1=os.path.join(A,'..','corte_erro_narrado')
exec(open(N1+'/cena.py').read().split('# --- estrutura')[0].replace("/home/claude/w/automacao/animacoes",os.path.join(A,'..')))
from tempo import I,DUR
R=math.radians;ini=lambda i:I[i][0];fim=lambda i:I[i][1]
c2=open(N1+'/cena2.py').read()
def B(m):return m.node_tree.nodes['Principled BSDF']
def em(m,e):B(m).inputs['Emission Strength'].default_value=e
def vazio(n,loc=(0,0,0),pai=None):
    e=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(e);e.location=loc;e.parent=pai;return e
def box(n,x0,x1,y0,y1,z0,z1,m,b=.006,pai=None):
    o=cube(n,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),m,b)
    if pai:o.parent=pai
    return o
def cl(n,loc,r,d,m,rot=(math.pi/2,0,0),v=48,pai=None):
    o=cil(n,loc,r,d,m,rot,v);o.parent=pai;return o
W,D,H,F=2.3,3.0,2.8,.1
Y0=D-.17;PX,PZ=1.42,1.52;PW,PH=.5,.66;HW,HH=.21,.33
tinta=mat('tinta',(.08,.19,.18),.6);massa=tex(mat('massa',(.85,.83,.78),.95),'noise',(.72,.7,.65),(.9,.88,.83),6,.35)
for m_ in(massa,):   # textura pela posicao no mundo: sem emenda entre as pecas
    nt=m_.node_tree;mp=[n for n in nt.nodes if n.type=='MAPPING'][0];ge=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(ge.outputs['Position'],mp.inputs[0]);mp.inputs['Scale'].default_value=(1,0,1)
asso=tex(mat('asso',(.4,.22,.1),.35,clearcoat=.25),'wood',(.23,.105,.045),(.38,.19,.085),2.2,.04);[n for n in asso.node_tree.nodes if n.type=='MAPPING'][0].inputs['Scale'].default_value=(9,.7,9)
placa=mat('placa',(.5,.53,.5),.85)
lado=mat('lado',(.62,.58,.5),.8);teto=mat('teto',(.85,.83,.8),.8);cobre=mat('cobre',(.9,.42,.18),.25,metal=1);graf=mat('graf',(.05,.055,.06),.4);painel=mat('painel',(.03,.033,.038),.32,clearcoat=.4)
couro=mat('couro',(.42,.17,.06),.5,clearcoat=.15);latao=mat('latao',(.8,.55,.22),.25,metal=1);bege=mat('bege',(.62,.55,.45),.95)
# estrutura
box('terra',-7,7,-.02,9,-4,-.2,terra);box('laje',-W-.2,W+.2,0,D+.2,-.2,.04,conc);box('piso',-W,W,.004,D,.04,F,asso)
for i in range(1,16):x=-W+i*2*W/16;box('jt',x-.003,x+.003,.003,D,F-.002,F+.0012,preto,0)
box('lajet',-W-.2,W+.2,0,D+.2,H+.3,H+.5,conc);box('forro',-W,W,0,D,H,H+.05,teto)
for s in(-1,1):
    a,b=sorted((s*W,s*(W+.15)));box('par',a,b,0,D+.2,.04,H+.3,br);a,b=sorted((s*(W+.15),s*(W+.2)));box('reb',a,b,0,D+.2,.04,H+.3,ext);a,b=sorted((s*(W-.03),s*W));box('ri',a,b,.003,D,F,H,lado)
box('fundo',-W,W,D,D+.2,.04,H+.3,br)
for i in range(9):x=-W+.12+i*(2*W-.24)/8;x=x if abs(abs(x)-PX)>.24 else (abs(PX)+.27)*(1 if x>0 else -1);box('mont',x-.025,x+.025,Y0+.05,D-.005,F,H,metal,.003)
# folhas da parede inteira com vao nos dois pontos
def folha(n,m,y0,y1,hw,hh):
    X=[-W+.03,-PX-hw,-PX+hw,PX-hw,PX+hw,W-.03];r=[box(n,X[0],X[5],y0,y1,PZ+hh,H,m,0),box(n,X[0],X[5],y0,y1,F,PZ-hh,m,0)]
    r+=[box(n,X[i],X[i+1],y0,y1,PZ-hh,PZ+hh,m,0) for i in(0,2,4)]
    for o in r:o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
    return r
DRY=folha('dry',placa,Y0+.014,Y0+.044,HW+.004,HH+.004);MAS=folha('mas',massa,Y0+.004,Y0+.014,PW,PH);TIN=folha('tin',tinta,Y0,Y0+.004,PW,PH)
def rem(n,m,k,y0,y1):
    e=vazio(n+str(k),(k*PX,(y0+y1)/2,PZ));o=cube(n,(0,0,0),(PW,(y1-y0)/2,PH),m,0);bpy.ops.object.shade_flat();o.parent=e;return e,o
PT={k:rem('ptin',tinta,k,Y0,Y0+.004) for k in(-1,1)};PM={k:rem('pmas',massa,k,Y0+.004,Y0+.014) for k in(-1,1)}
# painel da caixa invisivel: frente lisa, motorzinhos atras
exc=[]
def caixa_inv(k):
    e=vazio('pn%d'%k,(k*PX,Y0+.029,PZ));r=[cube('face',(0,0,0),(HW,.014,HH),painel,.006),cube('bord',(0,.03,0),(HW-.012,.016,HH-.012),graf,.006)]
    for x,z,rr in((.0,-.13,.1),(-.06,.17,.055),(.09,.12,.04)):
        r+=[cl('ex0',(x,.055,z),rr,.03,metal),cl('ex1',(x,.075,z),rr*.78,.035,cobre),cl('ex2',(x,.098,z),rr*.5,.03,preto)]
        exc.append((r[-1],r[-2]))
    for z in(-.27,.27):r.append(cube('rf',(0,.055,z),(HW-.02,.012,.014),metal,.003))
    r.append(cube('pcb',(.12,.055,-.02),(.045,.008,.05),mat('pcb',(.02,.22,.1),.4),.003))
    for x in(-.012,.012):r.append(cl('bn',(.12+x,.075,-.04),.008,.03,latao))
    for o in r:o.parent=e
    return e,r
PN={k:caixa_inv(k) for k in(-1,1)}
# caixa comum de comparacao
CC=vazio('cc',(0,1.6,1.5));CCo=[cube('cg',(0,.08,0),(.17,.13,.28),nog,.015),cl('ca',(0,-.055,-.09),.13,.02,metal),cl('cn',(0,-.068,-.09),.11,.02,preto),cl('cm',(0,-.08,-.09),.04,.02,metal),cl('ct',(0,-.055,.15),.05,.02,metal),cl('cu',(0,-.068,.15),.032,.02,latao)]
for o in CCo:o.parent=CC
xm=mat('xis',(.9,.02,.02),.4,emis=(1,.05,.03),es=1.6);XX=[]
for s in(-1,1):o=cube('x',(0,-.13,0),(.03,.012,.33),xm,.008);o.rotation_euler=(0,s*.62,0);o.parent=CC;XX.append(o)
# moveis (grupos p/ sumir e voltar)
G={}
def g(n,piv):G[n]=(vazio('g_'+n,piv),[]);return n
def pg(n,o):e,r=G[n];o.parent=e;o.matrix_parent_inverse=Matrix.Translation(e.location).inverted();r.append(o);return o
from mathutils import Matrix
tela=mat('tela',(.01,.01,.012),.15,emis=(1,.5,.2),es=1);nt=tela.node_tree;b=nt.nodes['Principled BSDF'];co=nt.nodes.new('ShaderNodeTexCoord');wv=nt.nodes.new('ShaderNodeTexNoise');wv.inputs['Scale'].default_value=1.5;r=nt.nodes.new('ShaderNodeValToRGB')
for p,c in((.33,(.02,.01,.05,1)),(.47,(.25,.03,.12,1)),(.58,(.95,.25,.06,1)),(.7,(1,.7,.3,1))):e=r.color_ramp.elements.new(p);e.color=c
r.color_ramp.elements.remove(r.color_ramp.elements[0]);nt.links.new(co.outputs['Object'],wv.inputs['Vector']);nt.links.new(wv.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Emission Color'])
g('tv',(0,Y0,1.6));pg('tv',box('tb',-.74,.74,Y0-.06,Y0,1.17,2.03,preto,.01));pg('tv',box('ts',-.72,.72,Y0-.064,Y0-.06,1.19,2.01,tela,0))
g('mov',(0,Y0-.25,.5));YM=Y0-.46
for a in((-1.05,1.05,YM+.02,Y0,.74,.78),(-1.05,1.05,YM+.02,Y0,.3,.34),(-1.05,-1.01,YM+.02,Y0,.34,.74),(1.01,1.05,YM+.02,Y0,.34,.74),(.29,.33,YM+.02,Y0,.34,.74),(-1.02,1.02,Y0-.03,Y0,.34,.74)):pg('mov',box('mv',*a,nog,.004))
for i in range(2):pg('mov',box('pt',-1.02+i*.665,-.36+i*.665,YM,YM+.02,.31,.77,nog,.004))
for x in(-.9,.9):pg('mov',cl('pe',(x,Y0-.23,.2),.02,.2,latao,(0,0,0),16))
POR=vazio('por',(.335,YM+.01,.54));o=cube('porta',(.355,0,0),(.352,.01,.23),nog,.004);o.parent=POR;PORo=[o]
sub=[box('sg',.42,.94,YM+.06,Y0-.05,.345,.73,graf,.02),cl('sa',(.68,YM+.055,.535),.175,.02,metal)];SUBC=vazio('sc',(.68,YM+.045,.535));q=[cl('s1',(0,0,0),.155,.02,mat('conec',(.02,.02,.022),.6),pai=SUBC),cl('s2',(0,-.014,0),.06,.02,cobre,pai=SUBC)];sub+=q
g('sofa',(0,.75,F))
for a,m,bv in(((-1.05,1.05,.5,1.15,.22,.5),couro,.07),((-1.05,1.05,.38,.6,.3,.88),couro,.08),((-1.2,-.98,.38,1.15,.22,.68),couro,.07),((.98,1.2,.38,1.15,.22,.68),couro,.07),((-.75,-.38,.58,.72,.5,.86),bege,.06)):pg('sofa',box('sf',*a,m,bv))
for x in(-.95,.95):
    for y in(.5,1.05):pg('sofa',cl('sp',(x,y,.16),.022,.13,latao,(0,0,0),16))
g('tap',(0,1.5,F));pg('tap',box('tp',-1.35,1.35,.3,2.15,F,F+.015,bege,.006));pg('tap',cl('ms',(0,1.62,.42),.34,.03,nog,(0,0,0)));pg('tap',cl('mp',(0,1.62,.27),.03,.3,latao,(0,0,0)));pg('tap',cl('mb',(0,1.62,.125),.2,.02,latao,(0,0,0)))
g('pl',(-1.85,1.75,F));vs=mat('vaso',(.75,.72,.66),.6);fm=mat('folha',(.04,.2,.06),.45);pg('pl',cl('vs',(-1.85,1.75,.3),.17,.4,vs,(0,0,0),40))
for i in range(34):
    a=random.random()*6.28;h=random.uniform(.55,1.45);rr=random.uniform(.05,.36)*(1.2-h*.35);bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=1,location=(-1.85+rr*math.cos(a),1.75+rr*math.sin(a),h));o=bpy.context.object;o.scale=(.075,.012,.17);o.rotation_euler=(random.uniform(-.9,.9),random.uniform(-.9,.9),a);bpy.ops.object.shade_smooth();o.data.materials.append(fm);pg('pl',o)
for i in range(6):a=i*1.05;pg('pl',cl('gl',(-1.85+.05*math.cos(a),1.75+.05*math.sin(a),.75),.008,.6,fm,(.12*math.sin(a),.12*math.cos(a),0),8))
g('lum',(2.0,1.0,F));abj=mat('abj',(.9,.75,.5),.8,emis=(1,.6,.28),es=5);pg('lum',cl('lb',(2.0,1.0,F+.015),.14,.03,latao,(0,0,0)));pg('lum',cl('lh',(2.0,1.0,.85),.012,1.5,latao,(0,0,0),12));pg('lum',cl('la',(2.0,1.0,1.68),.17,.26,abj,(0,0,0)))
sanc=mat('sanc',(0,0,0),emis=(1,.62,.3),es=12);spt=mat('spt',(0,0,0),emis=(1,.78,.5),es=20);box('ld',-W+.05,W-.05,Y0-.03,Y0-.01,H-.05,H-.03,sanc,0)
for x in(-1.42,0,1.42):cl('sp',(x,1.9,H-.002),.05,.008,spt,(0,0,0),32)
# cabos
AMAR=(1,.42,.02);VERDE=(.05,.9,.45);AZUL=(.04,.32,1);VERM=(1,.03,.02);YB=Y0+.09
CN={};exec('def cano'+c2.split('def cano',1)[1].split("cano('e1b'",1)[0])
for k in(-1,1):cano('c%d'%k,[(k*.5,YB,.5),(k*.5,YB,.95),(k*PX,YB,.95),(k*PX,YB,PZ-.06)],VERDE,.022)
# aneis, particulas, po
AN=[]
for i in range(20):
    bpy.ops.mesh.primitive_torus_add(major_radius=.16,minor_radius=.0065,major_segments=64,minor_segments=8,rotation=(math.pi/2,0,0));o=bpy.context.object;bpy.ops.object.transform_apply(rotation=True);m=mat('an%d'%i,(0,0,0),emis=VERDE,es=5);o.data.materials.append(m);o.visible_shadow=False;AN.append((o,m))
PO=[];pom=mat('po',(.85,.82,.76),1)
for i in range(34):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.006,.02));o=bpy.context.object;o.data.materials.append(pom);PO.append((o,random.uniform(-.8,.8),random.uniform(-1,-.2),random.uniform(-.2,.9),random.random()))
# corte da massa (bloco em perfil)
CT=vazio('ct',(0,1.4,1.45));c0=cube('t0',(0,.10,0),(.5,.03,.6),placa,0);c1=cube('t1',(0,.10,0),(HW,.045,HH),painel,.004);c2_=cube('t2',(0,0,0),(.5,1,.6),massa,0);c3=cube('t3',(0,0,0),(.5,.008,.6),tinta,0);ce=cl('te',(0,.18,0),.1,.07,cobre);CTo=[c0,c1,c2_,c3,ce]
for o in CTo:
    o.parent=CT
    if o not in(c1,ce):o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
# laser de nivel e ferramentas de acabamento
las=box('las',-W+.05,W-.05,Y0-.006,Y0-.002,PZ+HH+.0,PZ+HH+.008,mat('las',(0,0,0),emis=(.1,1,.3),es=14),0)
# pessoas
P=c2.split('# --- pessoas',1)[1].split('# --- luz',1)[0]
P=P.replace("DN=pessoa('dono',(.16,.27,.42),(.36,.29,.2),(.5,.33,.2),(.62,.36,.23),(.05,.028,.018))","DN=pessoa('dono',(.78,.47,.1),(.07,.1,.17),(.7,.66,.6),(.62,.36,.23),(.05,.028,.018))")
P=P.replace('(.035,-.06,.245),hr,(1.4,1,.62)','(.042,-.05,.222),hr,(1.2,.95,.9)').replace('(-.04,-.055,.24),hr,(1.2,1,.6)','(-.046,-.048,.22),hr,(1.15,.95,.9)')
exec('# '+P)
VI=pessoa('vis',(.72,.16,.13),(.72,.68,.6),(.12,.06,.04),(.7,.42,.28),(.13,.045,.02))
hr=mat('cabv',(.13,.045,.02),.45);h=VI['head']
for q in((.125,(0,.045,.1),(1.02,.85,1.25)),(.105,(0,.075,-.06),(1.05,.6,1.5)),(.05,(.1,.01,.02),(.6,.9,2.4)),(.05,(-.1,.01,.02),(.6,.9,2.4))):esf(q[0],q[1],hr,q[2],h)
for s in(-1,1):esf(.012,(s*.112,-.01,.07),latao,(1,1,1),h)
VI['objs']=[o for o in bpy.data.objects if o.type=='MESH' and any(p==VI['root'] for p in cadeia(o))]
# sorriso e gola
for J,nm in((DN,'dono'),(IN,'inst'),(VI,'vis')):
    cu=bpy.data.curves.new('sor','CURVE');cu.dimensions='3D';cu.bevel_depth=.0058;cu.bevel_resolution=3;cu.use_fill_caps=True;sp_=cu.splines.new('POLY');sp_.points.add(14)
    for q_,i_ in zip(sp_.points,range(15)):x_=-.043+.086*i_/14;q_.co=(x_,-.1115+4.2*x_*x_,.068+9.5*x_*x_,1)
    o=bpy.data.objects.new('sorriso',cu);bpy.context.collection.objects.link(o);cu.materials.append(J['boca'].data.materials[0]);o.parent=J['head'];J['sor']=o
    o=esf(.06,(0,-.005,.56),mat(nm+'gl',(.92,.9,.86),.8),(1.15,1.05,.4),J['torso']);J['objs'].append(o)
# desempenadeira, lixa, rolo na mao do instalador
def ferr(n,ps):
    e=vazio(n,(0,0,-.03),IN['maoD'])
    for o in ps:o.parent=e
    return e,ps
DE,DEo=ferr('des',[cube('d0',(0,-.02,-.05),(.15,.05,.006),metal,.002),cube('d1',(0,-.02,0),(.02,.02,.05),nog,.008)])
LX,LXo=ferr('lix',[cube('l0',(0,-.01,-.035),(.09,.045,.02),mat('lx',(.75,.35,.08),.9),.006)])
RO,ROo=ferr('rol',[cl('r0',(0,0,-.12),.012,.2,preto,(0,0,0),12),cl('r1',(0,0,-.25),.045,.24,tinta,(0,math.pi/2,0),28)])
IN['objs']=[o for o in IN['objs'] if o not in FF+FM];DN['objs']=[o for o in DN['objs'] if o not in FC]
# luz
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];LZ={}
exec('def luz'+c2.split('def luz',1)[1].split("R=math.radians",1)[0])
luz('sol','SUN',(0,0,9),(R(50),0,R(-28)),(1,.93,.82),.06);luz('fr','AREA',(.6,-5,3.6),(R(74),0,R(6)),(1,.93,.85),4.5);luz('in','AREA',(0,1.3,H-.06),(0,0,0),(1,.72,.45),2.2);luz('ld','AREA',(0,Y0-.35,H-.1),(R(25),0,0),(1,.62,.32),1.2);luz('rim','AREA',(-2.0,.4,2.3),(R(60),0,R(-120)),(.4,.6,1),1)
cd=bpy.data.cameras.new('cam');cd.lens=50;cd.sensor_fit='VERTICAL';cd.sensor_height=36;cam=bpy.data.objects.new('cam',cd);bpy.context.collection.objects.link(cam);sc.camera=cam
K=.13
SH=[(0,(.5,-3.3,1.65),(1.0,2.4,1.5),(.75,-2.3,1.6),(1.15,2.4,1.55)),
(ini(1)-.1,(.2,-5.2,1.9),(.15,1.4,1.5),(0,-5.9,2.0),(0,1.4,1.5)),
(ini(2)-K,(1.2,-5.0,1.8),(-.3,1.2,1.25),(.3,-4.6,1.7),(-.1,1.2,1.25)),
(ini(3)-K,(1.5,-3.6,1.7),(.35,.5,.75),(1.2,-3.1,1.6),(.35,.5,.75)),
(ini(4)-K,(-.4,-2.6,1.6),(-1.45,1.7,1.15),(-.7,-2.0,1.5),(-1.5,1.7,1.15)),
(ini(5)-K,(.9,-1.7,1.35),(.05,2.4,.75),(.7,-1.3,1.25),(.05,2.4,.75)),
(ini(6)-K,(.1,-2.9,1.6),(0,1.3,1.42),(0,-2.5,1.55),(0,1.3,1.45)),
(ini(7)-K,(-.9,-5.6,2.1),(0,1.6,1.5),(.5,-5.2,1.9),(.1,1.6,1.5)),
(ini(8)-K,(-.2,-1.9,1.75),(1.2,2.4,1.45),(.2,-1.2,1.7),(1.3,2.6,1.48)),
(ini(9)-K,(.35,1.0,1.75),(1.36,2.75,1.5),(.5,1.25,1.7),(1.4,2.78,1.52)),
(ini(10)-K,(1.3,-2.6,1.6),(.55,1.6,1.5),(1.0,-2.1,1.55),(.6,1.6,1.5)),
(ini(11)-K,(-1.3,-.9,1.85),(1.1,2.2,1.45),(-1.7,-.5,1.95),(1.0,2.05,1.45)),
(ini(16)-K,(.0,-1.5,1.55),(.55,1.6,1.5),(-.1,-1.25,1.55),(.52,1.6,1.5)),
(ini(17)-K,(.5,-.35,1.62),(.55,1.5,1.5),(.75,-.55,1.58),(.55,1.5,1.5)),
(ini(18)-K,(.2,-.7,1.7),(.55,1.5,1.5),(.65,-.35,1.55),(.55,1.5,1.48)),
(ini(19)-K,(-1.0,-2.0,1.75),(.95,2.4,1.5),(-.6,-4.4,1.9),(.2,2.0,1.5)),
(ini(20)-K,(.15,-1.9,1.68),(0,.9,1.55),(.05,-1.25,1.68),(0,.9,1.6)),
(ini(21)-K,(1.75,-.75,1.75),(.02,1.3,1.42),(2.0,-.45,1.7),(.02,1.2,1.42)),
(ini(22)-K,(-.5,-1.9,1.5),(.35,2.3,.8),(.1,-1.2,1.15),(.55,2.4,.65)),
(ini(23)+.15,(.2,-.3,.95),(.66,2.4,.55),(.75,.05,.8),(.68,2.4,.55)),
(ini(24)-K,(-1.0,-6.6,2.6),(0,1.4,1.6),(-.3,-5.4,2.1),(.1,1.6,1.5)),
(ini(25)-K,(-.1,-2.6,1.5),(.75,2.6,1.25),(.1,-2.2,1.5),(.85,2.6,1.3)),
(ini(26)-K,(.2,-1.7,1.75),(1.2,2.4,1.45),(.45,-1.2,1.65),(1.3,2.5,1.5)),
(ini(27)-K,(2.0,-1.2,1.7),(1.2,2.5,1.45),(1.75,-1.0,1.65),(1.25,2.5,1.5)),
(ini(28)-K,(.45,-.2,1.65),(1.3,2.6,1.5),(.6,.0,1.6),(1.35,2.6,1.5)),
(ini(29)-K,(-.1,-2.3,1.7),(1.0,2.5,1.45),(-.3,-3.0,1.8),(.8,2.4,1.45)),
(ini(30)-K,(-.4,-4.6,1.9),(.1,1.8,1.45),(.2,-5.0,1.9),(0,1.7,1.45)),
(ini(31)-K,(.5,-1.6,1.6),(1.42,2.8,1.5),(.7,-.9,1.58),(1.42,2.8,1.52)),
(ini(32)-K,(.9,-5.2,2.0),(0,1.4,1.45),(.5,-4.9,1.9),(0,1.4,1.45)),
(ini(33)-K,(.5,-5.3,1.65),(0,.4,1.35),(.1,-4.5,1.6),(0,.4,1.38)),
(ini(36)-K,(-.4,-5.4,1.9),(0,.5,1.6),(.4,-7.8,2.4),(0,.7,1.8)),(DUR+1,)]
filhos=lambda e:[o for o in bpy.data.objects if o.type=='MESH' and any(p==e for p in cadeia(o))]
SURP=dict(omE=(-20,150,0),omD=(-20,-150,0),ctE=(0,55,0),ctD=(0,-55,0),head=(-8,0,0))
AGACHA=dict(dz=-.5,cxE=(-100,8,0),cxD=(-100,-8,0),joE=(125,0,0),joD=(125,0,0),torso=(26,0,0))
OMBRO=dict(omE=(-18,34,0),omD=(-18,-34,0),ctE=(-62,0,38),ctD=(-62,0,-38),head=(0,12,0))
def upd(t):
    k=max(i for i in range(len(SH)-1) if SH[i][0]<=t+1e-6);s=SH[k];t0,t1=s[0],SH[k+1][0];u=(t-t0)/(t1-t0);u=u*.7+.3*u*u*(3-2*u)
    p=Vector(s[1]).lerp(Vector(s[3]),u);a=Vector(s[2]).lerp(Vector(s[4]),u);T_=lambda i:t>=ini(i)-K
    if T_(9) and not T_(10):q=.006;a+=Vector((math.sin(t*70)*q,0,math.cos(t*63)*q))
    cam.location=p;cam.rotation_euler=(a-p).to_track_quat('-Z','Y').to_euler()
    obra=T_(24) and not T_(30);corte=T_(21) and not T_(22);final=T_(33);flut=T_(16) and not T_(19)
    bg.inputs[0].default_value=(*((.42,.66,1) if obra else (.04,.07,.17)),1);bg.inputs[1].default_value=.8 if obra else .7
    LZ['sol'].energy=2.4 if obra else .05;LZ['fr'].energy=170 if obra else 105 if (final or flut or corte or (T_(20) and not T_(21))) else 78;LZ['in'].energy=8 if obra else 40;LZ['ld'].energy=0 if obra else 16;LZ['rim'].energy=0 if obra else 14
    em(sanc,0 if obra else 12);em(spt,.5 if obra else 20);em(abj,5);em(tela,1.5+.35*math.sin(t*6.5))
    # paredes
    nu=obra
    x27=ss(ini(27)-.05,fim(27)+.25,t);x29=ss(ini(29)-.05,fim(29)+.35,t)
    ver(DRY,not(T_(24) and not T_(26)))
    ver(MAS+[PM[-1][1]],not obra or x27>=.999);ver(TIN+[PT[-1][1]],not obra or x29>=.999)
    ver([PM[1][1]],not obra or x27>.01);ver([PT[1][1]],not obra or x29>.01)
    ym,yt=Y0+.009,Y0+.002
    e=PT[1][0];e.location=(PX,yt,PZ);e.rotation_euler=(0,0,0);e.scale=(1,1,1);m_=PM[1][0];m_.location=(PX,ym,PZ);m_.rotation_euler=(0,0,0);m_.scale=(1,1,1);n_=PN[1][0];n_.location=(PX,Y0+.029,PZ);n_.rotation_euler=(0,0,0);n_.scale=(1,1,1)
    if T_(9) and not T_(10):e.location.y+=.004*math.sin(t*95)
    if T_(11) and not T_(16):       # camadas saem uma a uma
        a_=ss(ini(12)-.05,ini(12)+.75,t);b_=ss(ini(13)+.15,ini(13)+1.1,t);c_=pop(ini(15)-.12,t,.5)
        e.location=(PX,yt-1.05*a_,PZ);m_.location=(PX,ym-.55*b_,PZ);n_.location=(PX,Y0+.029-.42*c_,PZ)
        q=ss(ini(14),ini(14)+.8,t);e.location.y-=2.6*q;m_.location.y-=2.6*q;ver([PT[1][1],PM[1][1]],q<.97)
    if flut:                        # painel flutua; compara com caixa comum e vira
        g_=ss(ini(16)-K,ini(16)+.5,t);v_=ss(ini(18)+.05,ini(18)+1.05,t);sw=.12*math.sin(t*1.3)
        n_.location=(.82-.27*ss(ini(17)-K,ini(17)+.3,t),1.5,1.5);n_.rotation_euler=(0,0,-.3+.45*ss(ini(17),ini(18),t)+math.pi*.93*v_+sw);n_.scale=(1.25,)*3
        if t>ini(18)+1.6:n_.location.x+=.004*math.sin(t*90);n_.location.y+=.006*math.sin(t*80)
        ver([PT[1][1],PM[1][1]],False)
    if T_(19) and not T_(20):       # volta para a parede
        u=ss(ini(19)-K,ini(19)+.45,t);n_.location=(PX-.3*(1-u),Y0+.029-.9*(1-u),PZ);u=ss(ini(19)+.2,ini(19)+.7,t);m_.location.y=ym-1.0*(1-u);u=ss(ini(19)+.4,ini(19)+.95,t);e.location.y=yt-1.4*(1-u)
    # exposicao da caixa comum
    v=flut and not T_(17);ver(CCo,v);cx=pop(ini(16)+.55,t,.35);CC.location=(.2,1.5,1.5);CC.rotation_euler=(0,0,.35);CC.scale=(max(.01,pop(ini(16)-.05,t,.4)),)*3;ver(XX,v and cx>0)
    for i,o in enumerate(XX):o.scale=(max(.01,cx),1,max(.01,cx))
    bt=.02*abs(math.sin(t*22))
    for c_,d_ in exc:c_.location.y=.098+(bt if (T_(18) and not T_(19)) else 0);d_.location.y=.075+(bt*.6 if (T_(18) and not T_(19)) else 0)
    # corte da massa
    ver(CTo,corte);g_=ss(ini(21)+.75,ini(21)+1.9,t);th=.012+.105*g_;c2_.scale=(1,th/1.0,1);c2_.location=(0,.055-th,0);c3.location=(0,.055-2*th-.008,0);CT.rotation_euler=(0,0,.0)
    if corte:ce.location.y=.18+.02*abs(math.sin(t*22))
    # obra
    ver([las],T_(26) and not T_(27))
    if obra:
        u=ss(ini(26),ini(26)+.8,t);v=t>=ini(26)-K;ver(PN[1][1]+PN[-1][1],v)
        for k_ in(-1,1):PN[k_][0].location=(k_*PX,Y0+.029-1.0*(1-u),PZ+.1*(1-u))
        m_.scale=(1,1,max(.01,x27));m_.location.z=PZ-PH*(1-x27);e.scale=(1,1,max(.01,x29));e.location.z=PZ-PH*(1-x29)
    else:ver(PN[1][1],True);ver(PN[-1][1],True);PN[-1][0].location=(-PX,Y0+.029,PZ)
    for n,(o,cu,m) in CN.items():
        pr=1 if not T_(24) else ss(ini(25)-.05,fim(25)+.25,t);ver([o],pr>.003);cu.bevel_factor_end=pr;em(m,1.4 if obra else .6)
    # moveis
    esc=corte or flut or (T_(20) and not T_(21))
    for i,(n,(e_,ob)) in enumerate(G.items()):
        v=1.
        if obra or corte or flut:v=0.
        if (flut or corte) and n in('lum','pl'):v=0
        if T_(30):v=pop(ini(30)-.05+.1*i,t,.42)
        if n=='tap' and False:v=0
        if n=='sofa' and (T_(22) and not T_(24) or final or (T_(11) and not T_(16)) or (T_(9) and not T_(10)) or (T_(20) and not T_(21)) or (T_(31) and not T_(32)) or (T_(5) and not T_(6)) or (T_(6) and not T_(7)) or (T_(10) and not T_(11))):v=0
        if n=='tap' and final:v=1
        ver(ob,v>.01);e_.scale=(max(v,.01),)*3
    mv=G['mov'][1][0].hide_render;ver(PORo+sub,not mv and (not T_(30) or t>ini(30)+.3))
    ab=ss(ini(23)-.1,ini(23)+.55,t)*(0 if T_(24) else 1);POR.rotation_euler=(0,0,-R(118)*ab);SUBC.location.y=YM+.045-(.018*abs(math.sin(t*11)) if T_(22) and not T_(24) else 0)
    # aneis
    AT=[]
    def onda(c,cor,n=5,v=.9,al=1.5,cr=2.6,f=1,e0=2.4,s0=1.):
        for j in range(n):ph=(t*v+j/n)%1;AT.append(((c[0],c[1]-.03-al*ph,c[2]),s0+cr*ph,cor,e0,(1-ph)*f))
    par=[(PX,Y0,PZ),(-PX,Y0,PZ)]
    if t<ini(1)-.1:onda(par[0],VERDE,6,.8,1.2,2.2)
    elif T_(7) and not T_(8) or T_(32) or (T_(19) and t>ini(19)+.95 and not T_(20)):
        for c in par:onda(c,VERDE,6 if T_(19) and not T_(32) else 4,.75,1.7,2.6,.8 if T_(32) else 1)
    elif T_(9) and not T_(10):onda(par[0],VERDE,5,1.1,.5,2.0)
    elif T_(8) and not T_(9):onda(par[0],VERDE,3,.8,.7,1.6,.5)
    elif T_(31) and not T_(32):onda(par[0],VERDE,4,.7,.8,2.0,.7)
    elif T_(18) and not T_(19) and t>ini(18)+1.2:
        for j in range(4):ph=(t*1.2+j/4)%1;AT.append(((.55,1.38-.75*ph,1.42),.9+1.6*ph,AMAR,3,1-ph))
    elif corte:
        c=(0,1.4+.055-2*th-.02,1.45)
        if g_<.5:onda(c,VERDE,6,.9,1.3,2.4)
        else:onda(c,VERM,3,.6,.28,.5,.8)
    elif T_(23) and not T_(24):onda((.68,YM,.535),AMAR,5,.8,1.2,2.2)
    for i,(o,m) in enumerate(AN):
        v=i<len(AT);ver([o],v)
        if v:l_,s_,c_,e1,al=AT[i];o.location=l_;o.scale=(s_,)*3;B(m).inputs['Emission Color'].default_value=(*c_,1);em(m,e1);B(m).inputs['Alpha'].default_value=max(0,al)
    # po da lixa
    v=T_(28) and t<ini(29)+.4
    for o,vx,vy,vz,q in PO:
        ver([o],v)
        if v:d=((t*1.3+q)%1);o.location=(PX-.1+.25*math.sin(t*14)+vx*d*.6,Y0-.02+vy*d*.5,PZ+.1+vz*d*.4-1.1*d*d)
    # atuacao
    vd=vi=vv=False;de=lx=ro=dr=False;beat=math.sin(t*6.5)
    senta={**SENTA,'omE':(-20,24,0),'omD':(-20,-24,0),'ctE':(-50,0,0),'ctD':(-50,0,0)}
    if t<ini(1)-.1:                 # gancho: ela procura olhando a parede
        vv=True;pose(VI,(.55,1.55,F),180-38,**mix(parado(t),dict(omD=(-30,-28,0),ctD=(-138,0,22),head=(-6,0,14*math.sin(t*1.8))),.95))
    elif not T_(2):
        vv=vd=True;pose(VI,(.75,1.75,F),10,**mix(parado(t),OMBRO,ss(ini(1)-.05,ini(1)+.3,t)));pose(DN,(-.45,.88,F),180,**{**senta,'head':(0,0,-35)})
    elif not T_(3):
        vv=vd=True;u=(t-ini(2)+K)/(ini(3)-ini(2));pose(VI,(-1.7+2.4*u,1.95,F),90,**{**anda(t),'head':(0,0,30*math.sin(t*4))});pose(DN,(-.45,.88,F),180,**{**senta,'head':(0,0,30-60*u)})
    elif not T_(4):                 # atras do sofa
        vv=vd=True;u=ss(ini(3)-K,ini(3)+.35,t);pose(VI,(.55,.0,F),160,**mix(parado(t),{**AGACHA,'omE':(-70,0,0),'omD':(-75,0,0),'ctE':(-20,0,0),'ctD':(-20,0,0),'head':(10,0,22*math.sin(t*6))},.35+.65*u));pose(DN,(-.45,.88,F),180,**{**senta,'head':(8,0,-60)})
    elif not T_(5):                 # atras da planta
        vv=True;q=8*math.sin(t*9);pose(VI,(-1.35,2.1,F),-60+q,**dict(torso=(22,0,0),omE=(-72+q,18,0),omD=(-72-q,-18,0),ctE=(-18,0,0),ctD=(-18,0,0),head=(4,0,q*2)));G['pl'][0].rotation_euler=(0,.05*math.sin(t*14),0)
    elif not T_(6):                 # embaixo da tv
        vv=True;pose(VI,(-.1,1.95,F),180,**{**AGACHA,'torso':(48,0,0),'head':(14,0,18*math.sin(t*6)),'omE':(-60,6,0),'omD':(-60,-6,0),'ctE':(-30,0,0),'ctD':(-30,0,0)})
    elif not T_(7):
        vv=True;u=pop(ini(6)-.05,t,.4);pose(VI,(0,1.3,F),0,**mix(parado(t),OMBRO,u))
    elif not T_(8):
        vv=vd=True;pose(VI,(.55,1.75,F),-15+10*beat,**mix(parado(t),{**OMBRO,'head':(-14,0,30*math.sin(t*2.2))},.9));pose(DN,(-.45,.88,F),180,**{**senta,'head':(6*beat,8*math.sin(t*3.25),-20)})
    elif not T_(10):                # mao na parede
        vv=True;u=ss(ini(8)-K,ini(8)+.75,t);g_=ss(ini(8)+.6,ini(8)+1.15,t);tr=(1.6*math.sin(t*60) if T_(9) else 0);o_=ss(ini(9),ini(9)+.3,t)
        A1={**anda(t)} if u<.98 else parado(t);pose(VI,(.75+.87*u,1.35+.93*u,F),130+50*u,**mix(A1,dict(omD=(-88+tr,0,0),ctD=(-3,0,0),torso=(3+tr*.5,0,0),omE=(-15,30*o_+6,0),ctE=(-30-70*o_,0,0),head=(-4+tr,0,-14)),g_))
    elif not T_(11):                # dono tranquiliza
        vv=vd=True;pose(DN,(.25,1.35,F),12,**mix(parado(t),dict(omE=(-55+5*beat,20,0),omD=(-55-5*beat,-20,0),ctE=(-58,0,0),ctD=(-58,0,0),head=(5*beat,0,16)),1));tr=2*math.sin(t*36);pose(VI,(.95,1.75,F),-22,**{**SURP,'torso':(-6,0,tr)})
    elif not T_(16):pass
    elif flut:pass
    elif not T_(20):vv=vd=t>ini(19)+.9
    if T_(19) and not T_(20) and vv:pose(VI,(.3,1.3,F),165,**mix(parado(t),{**SURP,'head':(-8,0,0)},1));pose(DN,(-.45,.88,F),180,**senta)
    if T_(20) and not T_(21):       # instalador conta o segredo
        vi=True;u=ss(ini(20)-K,ini(20)+.4,t);pose(IN,(0,.75,F),0,**mix(parado(t),dict(torso=(13,0,0),omD=(-62,14,0),ctD=(-122,0,-30),omE=(-10,14,0),ctE=(-40,0,0),head=(-4,8,16*math.sin(t*2.4))),u))
    if T_(24) and not T_(30):
        vi=True;a_=math.sin(t*15)
        if not T_(25):vd=True;pose(IN,(.5,1.5,F),-20,**mix(parado(t),dict(omE=(-85,24,0),ctE=(-10,0,0),head=(0,0,18)),1));pose(DN,(-.6,1.4,F),35,**mix(parado(t),dict(head=(6*beat,0,0)),1))
        elif not T_(26):dr=True;pose(IN,(.35,2.0,F),190,**dict(omD=(-70+a_*2,0,0),ctD=(-20,0,0),omE=(-88,0,-20),ctE=(-10,0,0),torso=(6,0,0),head=(4,0,-10)))
        elif not T_(27):u=ss(ini(26),ini(26)+.8,t);pose(IN,(PX,1.25+.95*u,F),180,**dict(omD=(-86,6,0),ctD=(-8,0,0),omE=(-86,-6,0),ctE=(-8,0,0),torso=(5,0,0),head=(0,0,8*math.sin(t*3))))
        else:
            z_=x27 if not T_(28) else .5 if not T_(29) else x29;de=not T_(28);lx=T_(28) and not T_(29);ro=T_(29);an=-55-70*z_+(9*a_ if lx else 0)
            pose(IN,(PX+(.22 if not T_(28) else .3),2.12-.08*z_-(.16 if ro else 0),F),188+(5*a_ if lx else 0),**dict(omD=(an,-4+(6*math.sin(t*11) if lx else 0),0),ctD=(-14,0,0),omE=(-22,10,0),ctE=(-55,0,0),torso=(5,0,0),head=(-6-18*z_+10,0,0)))
    if T_(30) and not T_(33):
        vv=vd=not (T_(31) and not T_(32));u=ss(ini(30)+.4,ini(30)+.8,t);pose(VI,(.55,1.7,F),-12+(14*beat if T_(32) else 0),**mix(mix(parado(t),SURP,u),dict(omE=(-40+22*beat,32,0),omD=(-40-22*beat,-32,0),ctE=(-85,0,0),ctD=(-85,0,0),torso=(0,7*beat,0),dz=-.03*abs(beat),head=(0,-8*beat,0)),1 if T_(32) else 0))
        pose(DN,(-.45,1.65,F),10+(12*beat if T_(32) else 0),**mix(parado(t,1),dict(omE=(18,42,0),omD=(18,-42,0),ctE=(-95,0,55),ctD=(-95,0,-55),torso=(0,-6*beat if T_(32) else 0,0),head=(7*abs(beat) if T_(32) else 0,0,-12)),1))
    if final:
        vi=vv=vd=True;a_=math.sin(t*5);ac=ss(ini(37),ini(37)+.3,t);cm=ss(ini(36)-.1,ini(36)+.25,t)*(1-ac);md=ss(ini(34)-.1,ini(34)+.2,t)*(1-ss(ini(35)-.1,ini(35)+.1,t))
        pI=mix(parado(t),dict(omD=(-55+10*a_,-16,0),ctD=(-70+12*a_,0,0),omE=(-28,12,0),ctE=(-62-8*a_,0,0),head=(4*a_,0,5*math.sin(t*2.3))),1);pI=mix(pI,dict(omD=(-88,-10,0),ctD=(8,0,0),head=(5,0,0)),max(cm,md*.9));pI=mix(pI,dict(omD=(0,-146-10*math.sin(t*12),0),ctD=(0,-16,0)),ac)
        pose(IN,(0,.28,F),0,**pI);pose(DN,(-.6,.55,F),14,**mix(mix(parado(t,1),dict(omE=(18,42,0),omD=(18,-42,0),ctE=(-95,0,55),ctD=(-95,0,-55),head=(5*max(0,math.sin(t*4)),0,-14)),1),dict(omE=(0,146+10*math.sin(t*12),0),ctE=(0,16,0)),ac))
        pose(VI,(.6,.55,F),-14,**mix(mix(parado(t,2),dict(omD=(-28,-12,0),ctD=(-120,0,30),head=(4*max(0,math.sin(t*3.4)),0,14)),1),dict(omD=(0,-146-10*math.sin(t*11),0),ctD=(0,-16,0)),ac))
    fala=(final or (T_(20) and not T_(21))) and any(a_<=t<=b_ for a_,b_ in I);IN['boca'].scale=(1,1,1+(2.4*abs(math.sin(t*17)) if fala else 0));VI['boca'].scale=(1,1,3.2) if (T_(9) and not T_(11)) else (1,1,1)
    ver(DN['objs'],vd);ver(IN['objs'],vi);sv=T_(9) and not T_(11);ver([DN['sor']],vd);ver([DN['boca']],False);ver([IN['sor']],vi and not fala);ver([IN['boca']],vi and fala);pass
    ver(VI['objs'],vv);ver([VI['sor']],vv and not sv);ver([VI['boca']],vv and sv);ver(FF,vi and dr);ver(FM+FC,False);ver(DEo,de);ver(LXo,lx);ver(ROo,ro);BR.rotation_euler=(math.pi/2,t*40,0)
    if not(T_(4) and not T_(5)):G['pl'][0].rotation_euler=(0,0,0)
S_=int(os.environ.get('S',2))
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=S_;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=False;sc.cycles.denoising_quality='BALANCED';sc.cycles.denoising_prefilter='FAST'
sc.cycles.max_bounces=2;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=1;sc.cycles.transmission_bounces=0;sc.cycles.sample_clamp_indirect=3;sc.cycles.use_fast_gi=True;sc.cycles.fast_gi_method='ADD';w.light_settings.ao_factor=.35;w.light_settings.distance=1.5
sc.cycles.transparent_max_bounces=24
for m in bpy.data.materials:m.cycles.emission_sampling='NONE'
sc.render.use_persistent_data=True;sc.cycles.seed=3;sc.render.resolution_x=int(os.environ.get('LG',612));sc.render.resolution_y=sc.render.resolution_x*16//9
sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35
sc.frame_set(1)
if __name__=='__main__':
    od=os.environ.get('OUT','g');os.makedirs(od,exist_ok=True);arg=sys.argv[1]
    if arg=='proj':
        from bpy_extras.object_utils import world_to_camera_view as wc
        P=json.load(open('setas.json'));out={}
        for f in range(int(DUR*30)):
            t=f/30;at=[(i,a) for i,a in enumerate(P) if a['t0']<=t<a['t1']]
            if at:upd(t);bpy.context.view_layer.update();out[f]=[(i,*[round(v,4) for v in wc(sc,cam,Vector(a['p']))[:2]]) for i,a in at]
        json.dump(out,open('proj.json','w'));sys.exit()
    fr=[round(float(x)*30) for x in arg[1:].split(',')] if arg[0]=='t' else [int(x) for x in open(arg).read().split()]
    for f in fr:
        p=f'{od}/{f:05d}.jpg'
        if os.path.exists(p):continue
        t0=time.time();upd(f/30);sc.render.filepath=p;bpy.ops.render.render(write_still=True);print('QUADRO',f,round(time.time()-t0,1),flush=True)
