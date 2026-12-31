import sys;sys.path.append('../corte_erro_narrado')
from sfx import *
from tempo import I,DUR
import numpy as np,soundfile as sf,librosa
N=int(DUR*SR);ini=lambda i:I[i][0];fim=lambda i:I[i][1];FX='../corte_erro_narrado/sfx/'
def clip(n,a,d,p=.8):x=ler(FX+n+'.mp3',a,d);return fade(x/np.abs(x).max()*p,.002,min(.1,d*.4))
def ataques(n,mi=.25):
    x=ler(FX+n+'.mp3').mean(1);e=np.sqrt(flt(x*x,40,k='low').clip(0));e/=e.max();r=[];l=-9
    for i in np.where((e[1:]>.25)&(e[:-1]<=.25))[0]:
        if i/SR-l>mi:r.append(i/SR);l=i/SR
    return r
# voz: locucao com corpo, brilho, compressao e um fio de sala
v=np.zeros(N,np.float32)
for i,(a,b) in enumerate(I):
    x,r=sf.read(f'v/{i:02d}.wav');x=librosa.resample(x,orig_sr=r,target_sr=SR);x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.12;k=int(a*SR);n=min(len(x),N-k);v[k:k+n]+=x[:n]
v=flt(v,72,k='high');v=v+.18*flt(v,3000,7500)+.16*flt(v,110,220);e=np.sqrt(flt(v*v,12,k='low').clip(1e-8));v=v*(np.maximum(e,.012)/.1)**-.35
ir=rng.normal(size=int(.22*SR))*np.exp(-T(.22)*26);ir=flt(ir,350,5000);ir/=np.sqrt((ir**2).sum());v=v+.055*fftconvolve(v,ir)[:N];v=np.tanh(v*1.2);v/=np.abs(v).max();v*=.82
# musica: abafada na casa que trava, corta no "e nada", abre inteira no vizinho
f=ler('../../musicas/On The Eve - The Grey Room, Density & Time.mp3');m1=f.mean(1);bt=librosa.frames_to_time(librosa.beat.beat_track(y=librosa.resample(m1,orig_sr=SR,target_sr=22050),sr=22050)[1],sr=22050)
B0=min(bt,key=lambda x:abs(x-64));VIR=ini(13)-.13
mu=np.zeros((N,2),np.float32);pega=lambda s,d:f[int(s*SR):int((s+d)*SR)].copy()
C=fim(10)-.45
x=pega(26,C+.05);ab=flt(x,520,k='low',o=4)*1.35;g=np.interp(np.arange(len(x))/SR,[0,ini(4)-.2,ini(5)-.1,ini(8),ini(9)],[.55,.55,.2,.3,.6])[:,None];add(mu,fade(x*g+ab*(1-g),.01,.03),0,.95)
x=pega(40,VIR-ini(11)+.15);add(mu,fade(flt(x,420,k='low',o=4)*1.3,.15,.05),ini(11)-.1,.95)
add(mu,fade(pega(B0,DUR-VIR),.005,1.3),VIR,1.0)
q=int((ini(27)-.1)*SR);z=int((ini(28)-.1)*SR);mu[q:z]*=.55
env=np.sqrt(flt(v*v,5,k='low').clip(1e-9));mu*=(1-.66*np.clip(env/.05,0,1))[:,None]*.36
s=np.zeros((N,2),np.float32)
HC=ataques('Hammer_On_Cement');RC=ataques('Rocks_On_Concrete_Series')
mart=lambda t,i,g=.5:add(s,clip('Hammer_On_Cement',max(0,HC[i%len(HC)]-.015),.3),t,g);ped=lambda t,i,g=.5:add(s,clip('Rocks_On_Concrete_Series',max(0,RC[i%len(RC)]-.015),.9),t,g)
def inter(t,g=.8):   # tecla do interruptor: dois cliques secos
    z=T(.03);c=flt(rng.normal(size=len(z)),1500,8000)*np.exp(-z*260);c2=flt(rng.normal(size=len(z)),700,4500)*np.exp(-z*200);add(s,c,t,g);add(s,c2,t+.045,g*.8)
def moeda(t,i,g=.3):
    z=T(.5);f0=[3120,3480,3300,3710,3560,3900,4150][i%7];add(s,sum(a*np.sin(2*np.pi*f0*k*z)*np.exp(-z*d) for k,a,d in((1,.5,13),(1.52,.35,17),(2.31,.2,24)))+flt(rng.normal(size=len(z)),2500,9000)*np.exp(-z*160)*.5,t,g)
def pane(d,g=.3):    # zumbido eletrico falhando
    z=T(d);c=np.tanh(3*np.sin(2*np.pi*60*z)+1.2*np.sin(2*np.pi*180*z));gt=(np.random.default_rng(int(d*99)).random(int(d*5)+2)>.4)[(z*5).astype(int)];return flt(c*flt(gt.astype(float),60,k='low'),90,2600)*g
def ping(t,i=0,g=.25):
    z=T(.35);f0=660*2**([0,4,7,12,16,19][i%6]/12);add(s,(np.sin(2*np.pi*f0*z)+.3*np.sin(4*np.pi*f0*z))*np.exp(-z*14)*np.minimum(1,z/.004),t,g)
def erro(t,g=.4):z=T(.34);add(s,np.tanh(2*np.sin(2*np.pi*(150-60*z)*z))*np.exp(-z*5)*np.minimum(1,z/.006),t,g)
add(s,queda(),0,.75);add(s,pane(ini(1)-.15),.05,.9)
add(s,vento(.4),ini(1)-.2,.6)
for j in range(7):moeda(ini(1)+.36+.07*j,j)
add(s,vento(.4),ini(2)-.2,.6);add(s,pane(ini(3)-ini(2)),ini(2)-.1,.8)
for j in range(5):inter(ini(2)+.1+j*.393,.55)
add(s,vento(.4),ini(4)-.25,.7);add(s,queda(),ini(4)+.02,.75)
add(s,vento(.7,300,2600),ini(5)-.1,.6)
for j in range(9):ping(ini(5)+.15+j*.14,j%4,.12)
add(s,vento(.9,300,3000),ini(6)-.1,.6);add(s,vento(.4),ini(7)-.2,.6)
for j,d in enumerate((-.05,.95,1.55,2.0,2.45)):add(s,vento(.18,900,5000),ini(8)+d-.03,.6);mart(ini(8)+d+.08,j,.16)
add(s,sobe(.8),ini(9)-.85,.35);add(s,queda(),ini(9)-.1,.9);add(s,pane(fim(9)-ini(9)+.2),ini(9)-.1,1.3)
for j in range(3):inter(ini(10)+.15+j*.35,.95)
erro(fim(10)-.35,.5)
z=T(.75);add(s,flt(rng.normal(size=len(z)),500,2600)*(.5+.5*np.sin(2*np.pi*31*z))*np.minimum(1,np.minimum(z/.08,(.75-z)/.03))*.35,ini(11)-.1,.9);mart(ini(11)+.6,3,.5);erro(ini(11)+.68,.4)
for j in range(6):add(s,tecla(),ini(12)+j*.27,.5)
add(s,sobe(.55),VIR-.5,.35);add(s,vento(1.0,300,4000),VIR,.9);add(s,queda(),VIR+.05,.6)
add(s,queda(),ini(14)-.1,.4);[ping(ini(14)+.05+j*.09,j,.22) for j in range(4)]
add(s,vento(.5),ini(15)-.2,.5);[ping(ini(15)+.1+j*.13,j%6,.13) for j in range(14)]
add(s,vento(.35),ini(16)-.2,.5);[ping(ini(16)+.15+j*.4,2,.2) for j in range(3)]
d=(fim(17)-ini(17)+.15)/5;[(ping(ini(17)-.05+(j+1)*d,j,.34),add(s,vento(.3,500,4200),ini(17)-.05+j*d+.1,.45)) for j in range(5)]
add(s,vento(.4),ini(18)-.2,.5);[ping(ini(18)+j*.28,(j*2)%6,.12) for j in range(8)]
add(s,vento(.35),ini(19)-.2,.5);erro(ini(19)+.27,.55);add(s,queda(),ini(19)+.25,.6)
inter(ini(20)+.52,1.0);[mart(ini(20)+1.17+j*.1,j,.14) for j in range(3)];[ping(ini(20)+1.17+j*.1,j+2,.26) for j in range(3)]
add(s,vento(.4),ini(21)-.2,.6);add(s,queda(),ini(21)-.1,.45)
add(s,flt(rng.normal(size=int(2.4*SR)),700,3800)*.10*np.interp(np.arange(int(2.4*SR))/SR,[0,.2,2.1,2.4],[0,1,1,0]),ini(22)-.05,.9);[mart(ini(22)+.2+j*.36,j,.2) for j in range(7)]
for j in range(7):moeda(ini(23)+.17+.05*j,j,.22);moeda(ini(23)+.77+.07*j,j+2,.3)
DR=ataques('Medium_Drill_Burst_Series',.6);add(s,clip('Medium_Drill_Burst_Series',max(0,DR[1]-.05),.8),ini(23)+1.65,.28);ped(ini(23)+1.4,1,.5);mart(ini(23)+1.35,2,.5)
add(s,vento(.6,300,3000),ini(24)-.2,.6);z=T(1.4);add(s,flt(rng.normal(size=len(z)),400,1800)*(.6+.4*np.sin(2*np.pi*27*z))*np.minimum(1,np.minimum(z/.1,(1.4-z)/.1))*.16,ini(24)+1.4,.9)
add(s,vento(.6,250,2600),ini(25)-.25,.7);[add(s,queda(),ini(26)-.03+j*.55,.4) for j in range(3)]
add(s,vento(.4),ini(27)-.2,.6);add(s,queda(),fim(27)-.95,.85);add(s,vento(.5),ini(28)-.2,.6)
[add(s,tecla(),ini(28)+.05+j*.11,.75) for j in range(6)];ping(ini(29)+.1,3,.35);ping(ini(29)+.2,5,.3)
sd=1-.35*np.clip(env/.12,0,1);m=v[:,None]*.95+mu+s*sd[:,None]*.5;m=np.tanh(m*.9);m/=np.abs(m).max()*1.02
sf.write('a2.wav',m,SR,subtype='PCM_16')
rms=lambda q,a,b:20*np.log10(np.sqrt((q[int(a*SR):int(b*SR)]**2).mean())+1e-9)
for i,(a,b) in enumerate(I):print(i,round(a,1),'voz %.0f mus %.0f fx %.0f'%(rms(v*.95,a,b),rms(mu,a,b),rms(s*sd[:,None]*.5,a,b)))
