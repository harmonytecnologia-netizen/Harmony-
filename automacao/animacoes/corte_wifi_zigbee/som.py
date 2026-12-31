import sys;sys.path.append('../corte_erro_narrado')
from sfx import *
from tempo import I,DUR,FI
from roteiro import FALAS
import numpy as np,soundfile as sf,librosa
N=int(DUR*SR);ini=lambda i:I[i][0];fim=lambda i:I[i][1];FX='../corte_erro_narrado/sfx/'
def clip(n,a,d,p=.8):x=ler(FX+n+'.mp3',a,d);return fade(x/np.abs(x).max()*p,.002,min(.1,d*.4))
def ataques(n,mi=.25):
    x=ler(FX+n+'.mp3').mean(1);e=np.sqrt(flt(x*x,40,k='low').clip(0));e/=e.max();r=[];l=-9
    for i in np.where((e[1:]>.25)&(e[:-1]<=.25))[0]:
        if i/SR-l>mi:r.append(i/SR);l=i/SR
    return r
# voz: narrador limpo; personagens com um pouco mais de sala
CC='../../sons_cc0/'
def pega_voz(arq):
    x,r=sf.read(arq);x=librosa.resample(x.astype(np.float32),orig_sr=r,target_sr=SR);return x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.12
def poe(d,arq,a,g=1):
    x=pega_voz(arq)*g;k=int(a*SR);n=min(len(x),N-k);d[k:k+n]+=x[:n]
def trata(v,sala):
    v=flt(v,75,k='high');v=v+.14*flt(v,3000,7500)+.14*flt(v,110,220);e=np.sqrt(flt(v*v,10,k='low').clip(1e-8));v=v*(np.maximum(e,.014)/.1)**-.28
    ir=rng.normal(size=int(.25*SR))*np.exp(-T(.25)*22);ir=flt(ir,350,5000);ir/=np.sqrt((ir**2).sum());return v+sala*fftconvolve(v,ir)[:N]
v=np.zeros(N,np.float32);p_=np.zeros(N,np.float32)
for i,(a,b) in enumerate(I):poe(v,f'v/{i:02d}.wav',a)
for i,(a,b) in FI.items():poe(p_,f'v/f{i:02d}.wav',a,.95)
v=trata(v,.035)+trata(p_,.16);v=np.tanh(v*1.05);v/=np.abs(v).max();v*=.82
# musica: abafada na casa que trava, corta no "e nada", abre inteira no vizinho
f=ler('../../musicas/On The Eve - The Grey Room, Density & Time.mp3');m1=f.mean(1);bt=librosa.frames_to_time(librosa.beat.beat_track(y=librosa.resample(m1,orig_sr=SR,target_sr=22050),sr=22050)[1],sr=22050)
B0=min(bt,key=lambda x:abs(x-64));VIR=ini(13)-.13
mu=np.zeros((N,2),np.float32);pega=lambda s,d:f[int(s*SR):int((s+d)*SR)].copy()
C=fim(10)-.42
x=pega(26,C+.05);ab=flt(x,520,k='low',o=4)*1.35;g=np.interp(np.arange(len(x))/SR,[0,ini(4)-.2,ini(5)-.1,ini(8),ini(9)],[.55,.55,.2,.3,.6])[:,None];add(mu,fade(x*g+ab*(1-g),.01,.03),0,.95)
x=pega(40,VIR-ini(11)+.15);add(mu,fade(flt(x,420,k='low',o=4)*1.3,.15,.05),ini(11)-.1,.95)
add(mu,fade(pega(B0,DUR-VIR),.005,1.3),VIR,1.0)
q=int((ini(27)-.1)*SR);z=int((ini(28)-.1)*SR);mu[q:z]*=.55
env=np.sqrt(flt(v*v,5,k='low').clip(1e-9));mu*=(1-.68*np.clip(env/.05,0,1))[:,None]*.36
s=np.zeros((N,2),np.float32)
# sons gravados (sons_cc0 e biblioteca de audio do YouTube)
def som(n,t,g=.5,a=0,d=None,lo=None,hi=None,vel=1,fi=.004,fo=.06):
    x=ler(CC+n+'.mp3',a,d) if d else ler(CC+n+'.mp3',a);k=np.where(np.abs(x).max(1)>.02*np.abs(x).max())[0]
    if a==0:x=x[max(0,k[0]-60):]
    if vel!=1:x=np.stack([np.interp(np.arange(0,len(x)-1,vel),np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    if hi:x=flt(x,hi,k='high')
    if lo:x=flt(x,lo,k='low')
    x=x/np.abs(x).max()*.8;x=fade(x.copy(),fi,min(fo,len(x)/SR*.4));add(s,x,max(0,t),g)
HC=ataques('Hammer_On_Cement');RC=ataques('Rocks_On_Concrete_Series')
mart=lambda t,i,g=.5:add(s,clip('Hammer_On_Cement',max(0,HC[i%len(HC)]-.015),.3),t,g);ped=lambda t,i,g=.5:add(s,clip('Rocks_On_Concrete_Series',max(0,RC[i%len(RC)]-.015),.9),t,g)
W=lambda t,i,g=.4:som('whoosh-%d'%(2+i%4),t-.12,g,d=.55,fo=.25)
botao=lambda t,g=.7,i=0:som(('lever-1','lever-2','switch10')[i%3],t,g)
som('electric-1',0,.4,2.2,1.4);som('128-power-down',.02,.5)
W(ini(1),0);[som(('108-coins-pour','109-coins-pour')[j%2],ini(1)+.36+.07*j,.32,vel=[1,1.06,.95,1.1][j%4]) for j in range(7)];som('102-cash-register',ini(1)+.95,.28)
W(ini(2),1);som('electric-1',ini(2)-.1,.3,0,ini(3)-ini(2),fo=.2);[botao(ini(2)+.1+j*.393,.6,j) for j in range(8)]
W(ini(4),2,.45);mart(ini(4),2,.35)
W(ini(5),3);[som('switch14',ini(5)+.15+j*.14,.2,vel=1+.04*j) for j in range(9)]
W(ini(6),0,.35);[botao(ini(6)+t_,.3,k) for k,t_ in enumerate((.35,1.0,1.75))];W(ini(7),1,.3)
som('crowd-1',ini(8)-.1,.16,1,fim(9)-ini(8)+.3,fi=.4,fo=.3);som('phone_ring-1',ini(8)+.75,.22,.55,1.0,fo=.3);som('062-message',ini(8)+1.55,.45);som('080-vibrate',ini(8)+2.0,.5);som('typing-1',ini(8)+2.3,.28,0,1.1)
som('electric-1',ini(9)-.1,.38,2.2,fim(9)-ini(9)+.3);som('080-vibrate',ini(9)+.1,.6);som('080-vibrate',ini(9)+.6,.6);mart(ini(9)-.1,4,.5)
[botao(ini(10)+.15+j*.38,.95,j) for j in range(int((fim(10)-.4-ini(10))/.38))];som('128-power-down',fim(10)-.42,.65);som('gasp-1',FI[10][0]-.22,.22)
som('134-servo',ini(11)-.12,.0) ;som('drill-1',ini(11)-.12,.30,.1,.72,lo=1500,vel=.62,fo=.05);som('zipper-1',ini(11)-.1,.18,.1,.62,lo=5000);som('wrench-1',ini(11)+.58,.5,0,.2);som('plastic-1',ini(11)+.62,.35)
som('typing-1',ini(12)-.05,.16,1,.9);som('128-power-down',fim(12)-.1,.4,vel=1.2)
W(VIR+.1,3,.7);som('chime-1',VIR+.15,.14,d=1.6,fo=.8)
som('171-cup-clink',ini(14)+.0,.22);som('ding-1',ini(14)+.05,.22,d=1.2,fo=.6)
W(ini(15),0,.35);[som('switch14',ini(15)+.1+j*.13,.16,vel=1+.03*j) for j in range(14)]
W(ini(16),1,.3);botao(ini(16)+.15,.6)
d=(fim(17)-ini(17)+.15)/5;[(botao(ini(17)-.05+(j+1)*d,.55,j),som('ding-1',ini(17)-.05+(j+1)*d,.13,vel=1+.12*j,d=.7,fo=.4)) for j in range(5)]
W(ini(18),2,.3);W(ini(19),3,.3);som('128-power-down',ini(19)+.25,.65);som('electric-1',ini(19)+.25,.4,2.25,.35)
botao(ini(20)+.52,1.0);[botao(ini(20)+1.17+j*.1,.5,j+1) for j in range(3)];som('ding-1',ini(20)+1.3,.16,d=1.2,fo=.6)
W(ini(21),0);mart(ini(21)-.1,1,.3)
som('zipper-1',ini(22)-.05,.17,.05,2.6,lo=6000,fo=.4);[som('casing-1' if j%2 else 'hammer-1',ini(22)+.3+j*.45,.22) for j in range(7)]
[som(('108-coins-pour','109-coins-pour')[j%2],ini(23)+.17+.05*j,.25,vel=1+.03*j) for j in range(7)];[som(('108-coins-pour','109-coins-pour')[j%2],ini(23)+.77+.07*j,.34,vel=.95+.03*j) for j in range(7)];som('100-cash-register',ini(23)+1.35,.25)
som('drill-2',fim(23)-.75,.30);ped(fim(23)-.35,1,.45);mart(fim(23)-.9,2,.45);mart(fim(23)-.65,3,.4)
W(ini(24),1,.4);som('drill-1',ini(24)+1.4,.14,.1,1.5,lo=1300,vel=.6,fi=.1,fo=.2);som('zipper-1',ini(24)+1.4,.09,.1,1.4,lo=5000)
W(ini(25),2,.4);[mart(ini(26)-.03+j*.55,j,.3) for j in range(3)]
W(ini(27),3,.35);mart(fim(27)-.95,4,.45);W(ini(28),0,.35)
som('typing-1',ini(28)+.05,.4,0,.75);som('041-correct',ini(28)+.85,.16)
sd=1-.3*np.clip(env/.12,0,1);m=v[:,None]*.95+mu+s*sd[:,None]*.95;m=np.tanh(m*.9);m/=np.abs(m).max()*1.02
sf.write('a2.wav',m,SR,subtype='PCM_16')
rms=lambda q,a,b:20*np.log10(np.sqrt((q[int(a*SR):int(b*SR)]**2).mean())+1e-9)
for i,(a,b) in enumerate(I):print(i,round(a,1),'voz %.0f mus %.0f fx %.0f'%(rms(v*.95,a,b),rms(mu,a,b),rms(s*sd[:,None]*.95,a,b)))
