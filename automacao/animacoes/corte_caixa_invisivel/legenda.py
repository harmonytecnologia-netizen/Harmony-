import numpy as np,cv2,json,os,subprocess,sys,re,math
from PIL import Image,ImageDraw,ImageFont
from tempo import S,I,DUR
F='/home/claude/w/kit_instagram/fontes/Inter-';W,H=1080,1920;NF=int(DUR*30)
AM=(255,206,46);COR=dict(vm=(255,74,62),am=(255,176,60),vd=(70,240,165),az=(110,180,255),rx=(214,140,255))
ini=lambda i:I[i][0];fim=lambda i:I[i][1]
def fonte(s,n='Black'):return ImageFont.truetype(F+n+'.otf',s)
def txt(l,sz,cor,larg=960,st=9,n='Black'):
    while fonte(sz,n).getlength(l)>larg:sz-=2
    f=fonte(sz,n);w=int(f.getlength(l))+st*2+30;h=int(sz*1.35)+st*2;L=Image.new('RGBA',(w,h));d=ImageDraw.Draw(L)
    d.text((w/2,h/2+5),l,font=f,fill=(0,0,0,130),anchor='mm',stroke_width=st+2,stroke_fill=(0,0,0,130));d.text((w/2,h/2),l,font=f,fill=cor+(255,),anchor='mm',stroke_width=st,stroke_fill=(10,12,14,255));return np.array(L)
# palavra por palavra
PA=[];DEST={'escondida':'am','nada!':'vm','música':'vd','música.':'vd','vibrando!':'vd','fantasma.':'am','tinta.':'vd','massa':'am','massa...':'am','caixa!':'vd','tela,':'vm','cone':'vm','liso.':'vd','motorzinho':'am','tremer.':'am','alto-falante!':'vd','segredo':'am','grossa':'vm','demais,':'vm','abafado.':'vm','grave':'am','subwoofer,':'am','obra.':'am','cabo.':'vd','painel,':'vd','some!':'vd','INVISÍVEL,':'vd','Manda':'am'}
for (a,b),(_,_,_,x) in zip(I,S):
    ws=x.split();g=[]
    for w in ws:
        if g and len(re.sub(r'\W','',g[-1][-1]))<=2 and len(' '.join(g[-1]+[w]))<13:g[-1].append(w)
        else:g.append([w])
    p=[sum(len(re.sub(r'\W','',w))+1.2 for w in q) for q in g];c=np.cumsum([0]+p)/sum(p)
    for q,u,v in zip(g,c,c[1:]):
        k=next((DEST[w] for w in q if w in DEST),None)
        if x.startswith('O fio do som') and 'som' in q:k='vm'
        PA.append([a+(b-a)*u,a+(b-a)*v,' '.join(q).strip('.,?:').replace('...',''),k])
for i in range(len(PA)-1):
    if PA[i+1][0]-PA[i][1]<.35:PA[i][1]=PA[i+1][0]
    else:PA[i][1]+=.15
PI=[txt(p[2],104,COR[p[3]] if p[3] else (255,255,255)) for p in PA]
SE=json.load(open('setas.json'));PJ=json.load(open('proj.json'));SI=[txt(a['l'],62,COR[a['c']],st=8) for a in SE]
def seta():
    s=4;L=Image.new('RGBA',(110*s,130*s));d=ImageDraw.Draw(L);P=[(38,8),(72,8),(72,66),(102,66),(55,122),(8,66),(38,66)];d.polygon([(x*s,y*s) for x,y in P],fill=AM+(255,));d.line([(x*s,y*s) for x,y in P+P[:2]],fill=(20,16,4,255),width=7*s,joint='curve');return np.array(L.resize((110,130),Image.LANCZOS))
AR=seta()
def caixa(l,cor,fc=(12,14,12)):
    f=fonte(78);w=int(f.getlength(l))+90;L=Image.new('RGBA',(w,150));d=ImageDraw.Draw(L);d.rounded_rectangle((4,8,w-5,145),30,fill=(0,0,0,150));d.rounded_rectangle((4,2,w-5,138),30,fill=cor+(255,));d.text((w/2,70),l,font=f,fill=fc+(255,),anchor='mm');return np.array(L)
TI=[(-1,ini(1)-.1,txt('CADÊ A CAIXA',122,COR['am']),300),(-1,ini(1)-.1,txt('DE SOM?',122,(255,255,255)),435),(ini(9)+.05,ini(10)-.15,txt('A PAREDE VIBRA!',98,COR['vd']),330),(ini(21)-.05,ini(21)+.8,txt('2 mm: SOM LIMPO',100,COR['vd']),330),(ini(21)+1.0,ini(22)-.15,txt('GROSSA DEMAIS',112,COR['vm']),330),(ini(30)-.05,ini(31)-.15,txt('SUMIU!',140,COR['vd']),330),(ini(34)-.03,ini(35)-.1,caixa('MANDA PRA ALGUÉM',AM),330),(ini(36)-.05,DUR,caixa('COMENTA: INVISÍVEL',(70,240,165)),330)]
lg=Image.open('/home/claude/w/automacao/assets/logo_claro.png');lg=lg.crop(lg.getbbox());LG=np.array(lg.resize((420,int(420*lg.height/lg.width)),Image.LANCZOS))
def cola(fr,L,cx,cy,sc=1,o=1):
    if sc!=1:L=cv2.resize(L,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
    h,w=L.shape[:2];x=int(round(cx-w/2));y=int(round(cy-h/2));x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    q=L[y0-y:y1-y,x0-x:x1-x].astype(np.float32);a=q[...,3:]/255*o;fr[y0:y1,x0:x1]=(fr[y0:y1,x0:x1]*(1-a)+q[...,:3]*a).astype(np.uint8)
def sal(u):return 1+.28*(1-min(1,u/.13))**2 if u>=0 else 1
def compor(fr,f):
    t=f/30
    for i,x,y in PJ.get(str(f),[]):
        a=SE[i];u=t-a['t0'];b=12*math.sin(t*8);o=min(1,u/.12);X,Y=x*W,(1-y)*H;d=a.get('d')
        if d in('e','d'):
            s=1 if d=='e' else -1;A=np.rot90(AR,1 if s>0 else 3).copy();w=SI[i].shape[1];cola(fr,A,X-s*(95+b),Y,1,o);lx=X-s*(170+w/2+b);lx=min(max(lx,w/2+20),W-w/2-20);cola(fr,SI[i],lx,Y if abs(lx-(X-s*(170+w/2+b)))<5 else Y-95,1,o)
        elif d=='c':cola(fr,AR[::-1].copy(),X,Y+85-b,1,o);w=SI[i].shape[1];cola(fr,SI[i],min(max(X,w/2+20),W-w/2-20),Y+195-b,1,o)
        else:cola(fr,AR,X,Y-85+b,1,o);w=SI[i].shape[1];cola(fr,SI[i],min(max(X,w/2+20),W-w/2-20),Y-195+b,1,o)
    for a,b,L,y in TI:
        if a<=t<b:cola(fr,L,W/2,y,sal(t-a)*(1+.02*math.sin(t*7)),1)
    if t>=ini(37)-.1:cola(fr,LG,W/2,185,1,min(1,(t-ini(37)+.1)/.3))
    for (a,b,_,_),L in zip(PA,PI):
        if a<=t<b:cola(fr,L,W/2,1235,sal(t-a));break
    return fr
