# Tres personagens da MOVE feitos a partir dos bonecos da Tripo do Joao (uniforme, cabelo e roupa novos).
import bpy,os,math,numpy as np,cv2
from boneco import Boneco
AQ=os.path.dirname(os.path.abspath(__file__));rng=np.random.default_rng(2)
def _tex(o):return [n for s in o.material_slots for n in s.material.node_tree.nodes if n.type=='TEX_IMAGE' and 'base' in n.image.name.lower()][0]
def _ler(im):
    w,h=im.size;a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);return a.reshape(h,w,4)
def _mask(o,faces,n):
    me=o.data;uv=np.empty(len(me.loops)*2,np.float32);me.uv_layers.active.data.foreach_get('uv',uv);uv=uv.reshape(-1,2);M=np.zeros((n,n),np.uint8)
    for p in me.polygons:
        if faces[p.index]:cv2.fillPoly(M,[np.round(uv[list(p.loop_indices)]*n).astype(np.int32)],255)
    return cv2.dilate(M,np.ones((3,3),np.uint8))>0
def _info(b):
    o=b.objs[0];me=o.data;co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);gn={g.index:g.name.split(':')[-1] for g in o.vertex_groups}
    dom=[gn[max(v.groups,key=lambda g:g.weight).group] if v.groups else '' for v in me.vertices];return o,me,co,dom
def _cor(o,a):   # cor media de cada face
    me=o.data;n=a.shape[0];uv=np.empty(len(me.loops)*2,np.float32);me.uv_layers.active.data.foreach_get('uv',uv);uv=uv.reshape(-1,2);r=np.zeros((len(me.polygons),3))
    for p in me.polygons:
        q=uv[list(p.loop_indices)].mean(0);r[p.index]=a[min(n-1,int(q[1]*n)),min(n-1,int(q[0]*n)),:3]
    return r
def _grava(o,a,nome):
    n=_tex(o);im=bpy.data.images.new(nome,a.shape[1],a.shape[0]);im.pixels.foreach_set(a.astype(np.float32).ravel());im.update();n.image=im;im.pack()
def tinge(a,m,cor,ganho=1.,base=None):   # mantem as dobras do tecido
    l=a[...,:3].max(-1);ref=np.median(l[m]) if base is None else base;f=np.clip(l/max(ref,1e-3),.35,1.6)[...,None]*ganho;a[m,:3]=np.clip(np.array(cor)*f,0,1)[m]
def cabelo(o,me,co,fh,eixo,cent,raio,topete):
    vs=set(v for p in me.polygons if fh[p.index] for v in p.vertices);c=np.array(cent);vs={i for i in vs if not(co[i][1]<-.08 and co[i][2]<.874)}
    for i in vs:
        d=co[i]-c;d=d/np.array(raio);d[2]=max(d[2],.12);d[2]+=.55*max(0,1-np.hypot(d[0],d[1])*.55);n=np.linalg.norm(d)+1e-6;q=c+d/n*np.array(raio);u=d/n;f=max(0,-u[eixo[0]]*eixo[1]);
        q=c+(q-c)*(1+topete*max(0,u[eixo[2]])*(.35+f)+.02*math.sin(q[0]*90+q[1]*60));me.vertices[i].co=q
    me.update()
def fios(a,m,cor):
    n=a.shape[0];r=cv2.GaussianBlur(rng.random((n,n)).astype(np.float32),(0,0),sigmaX=1.1,sigmaY=9);r=(r-r.mean())/r.std();a[m,:3]=np.clip(np.array(cor)*(1+.22*r[...,None]),0,1)[m]
VM=(.10,.52,.36);CR=(.93,.92,.86)
def _dados(b):
    o,me,co,dom=_info(b);n=_tex(o);a=_ler(n.image);c=_cor(o,a);cen=np.array([co[list(p.vertices)].mean(0) for p in me.polygons]);cab=(np.array([dom[p.vertices[0]] in('Head','HeadTop_End','Neck') for p in me.polygons])&(cen[:,2]>.62))|((cen[:,2]>.74)&(np.abs(cen[:,0])<.25));return o,me,co,a,c,cen,cab
def _hsv(a):return cv2.cvtColor(np.clip(a[...,:3],0,1).astype(np.float32),cv2.COLOR_RGB2HSV)
def _tira_chapeu(o,me,co,a,fh,corh,cent,raio,topete):
    m=_mask(o,fh,a.shape[0]);cabelo(o,me,co,fh,(1,1,2),cent,raio,topete);return m
def instalador(alt=1.75):
    b=Boneco('metalurgico.glb',alt);o,me,co,a,c,cen,cab=_dados(b);n=a.shape[0];h=_hsv(a);corpo=_mask(o,~cab,n);cb=_mask(o,cab,n)
    am=(h[...,0]>38)&(h[...,0]<62)&(h[...,1]>.6)&(h[...,2]>.35)
    cz=~am&(h[...,1]<.30)&_mask(o,(cen[:,2]>.345)&(cen[:,2]<.70),n)
    tinge(a,cz,VM,1.0);tinge(a,am,CR);_grava(o,a,'tx_inst');return b
def morador(alt=1.72):   # senhor de cabelo grisalho, camisa xadrez azul
    b=Boneco('fazendeiro.glb',alt);o,me,co,a,c,cen,cab=_dados(b);n=a.shape[0];r,g,bl=c[:,0],c[:,1],c[:,2]
    fh=cab&(((cen[:,2]>.77)&(g/r>.66)&(bl/r<.78)&(cen[:,1]>-.085))|(cen[:,2]>.866)|((cen[:,2]>.84)&(cen[:,1]>-.05)));m=_tira_chapeu(o,me,co,a,fh,None,(0,.014,.815),(.119,.131,.125),.10)
    fios(a,m,(.50,.51,.53));x=_mask(o,(~cab)&(cen[:,2]>.40),n);h=_hsv(a);red=x&((h[...,0]<22)|(h[...,0]>338))&(h[...,1]>.12);sk=_mask(o,(~cab)&(np.abs(cen[:,0])>.33),n);red&=~sk
    p=a[...,:3].copy();a[red,0]=p[red,2]*.62;a[red,1]=p[red,1]*.55+p[red,0]*.18;a[red,2]=p[red,0]*.78;_grava(o,a,'tx_mor');return b
def vizinho(alt=1.75):   # sem capacete, moletom mostarda, barba castanha
    b=Boneco('metalurgico.glb',alt);o,me,co,a,c,cen,cab=_dados(b);n=a.shape[0];r,g,bl=c[:,0],c[:,1],c[:,2];h=_hsv(a);corpo=_mask(o,~cab,n);cb=_mask(o,cab,n)
    am=(h[...,0]>38)&(h[...,0]<62)&(h[...,1]>.6)&(h[...,2]>.35);cz=(am|(h[...,1]<.30))&_mask(o,(cen[:,2]>.345)&(cen[:,2]<.70),n)
    fh=cab&(((cen[:,2]>.80)&(bl/r<.35)&(r>.4))|(cen[:,2]>.865));m=_tira_chapeu(o,me,co,a,fh,None,(0,.010,.81),(.121,.134,.122),.34)
    tinge(a,cz&am,(.93,.92,.86));tinge(a,cz&~am,(.85,.50,.10));dk=cb&~m&(h[...,2]<.30);a[dk,:3]=np.clip(a[dk,:3]*np.array([2.1,1.6,1.25]),0,1);fios(a,m,(.23,.125,.07));_grava(o,a,'tx_viz');return b
