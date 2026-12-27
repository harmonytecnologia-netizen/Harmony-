import sys;sys.path.append('../corte_erro_narrado')
from sfx import *
from tempo import S as SG,I,DUR
import numpy as np
N=int(DUR*SR);ini=lambda i:I[i][0];fim=lambda i:I[i][1];FX='../corte_erro_narrado/sfx/'
def norm(x,p=.8):return x/np.abs(x).max()*p
def clip(n,a,b,p=.8,fi=.01,fo=.08):x=ler(FX+n+'.mp3',a,b-a);return norm(fade(x,fi,min(fo,(b-a)*.4)),p)
def ataques(n,mi=.25):
    x=ler(FX+n+'.mp3').mean(1);e=np.sqrt(flt(x*x,40,k='low').clip(0));e/=e.max();r=[];l=-9
    for i in np.where((e[1:]>.25)&(e[:-1]<=.25))[0]:
        if i/SR-l>mi:r.append(round(i/SR,3));l=i/SR
    return r
# voz
v=np.zeros((N,2),np.float32);raw=ler('/home/claude/w/inv/voz/v105.wav')
for (a,b,_,_),(t,_) in zip(SG,I):add(v,fade(raw[int((a-.02)*SR):int((b+.06)*SR)].copy(),.012,.05),t-.02)
m1=v.mean(1);m1=flt(m1,75,k='high');m1=m1+.22*flt(m1,2800,7000)+.18*flt(m1,110,230)
e=np.sqrt(flt(m1*m1,14,k='low').clip(1e-8));m1=m1*(np.maximum(e,.012)/.1)**-.38;m1=np.tanh(m1*1.2);m1=m1/np.abs(m1).max()*.8
v=np.repeat(m1[:,None],2,1)
# musica: misterio, montagem, virada junto com a parede que vira alto-falante
f=ler('/home/claude/w/automacao/musicas/Radar - The Grey Room, Density & Time.mp3');mu=np.zeros((N,2),np.float32)
e=np.sqrt(flt(f.mean(1)**2,30,k='low').clip(0));j=np.arange(int(97*SR),int(102*SR));VIR=j[np.argmax(e[j+int(.12*SR)]-e[j-int(.05*SR)])]/SR;print('virada',VIR)
def pega(s,d):return f[int(s*SR):int((s+d)*SR)].copy()
A=ini(10)-.15;V1=ini(19)+.95;C=ini(20)-.15;D_=ini(24)-.15;V2=ini(32)-.1
g0=np.interp(np.arange(int((A+.3)*SR))/SR,[0,ini(7)-.2,ini(7),fim(7)+.2,ini(8),ini(9)-.05,ini(9)+.1,A+.3],[.9,.9,1.7,1.7,.8,.8,1.8,1.8])
add(mu,fade(pega(36,A+.3),.02,.3)*g0[:,None],0,1)
add(mu,fade(pega(VIR-(V1-A),C-A+.1),.3,.12),A,1.1)
q=fade(pega(44,D_-C+.2),.05,.2);ab=flt(q,330,k='low',o=4)*1.5;w=np.interp(np.arange(len(q))/SR+C,[ini(21)+.8,ini(21)+1.2,ini(22)-.2,ini(22)],[0,1,1,0])[:,None];add(mu,q*(1-w)+ab*w,C,1.1)
add(mu,fade(pega(VIR-(V2-D_),DUR-D_),.05,1.2),D_,1.0)
env=np.sqrt(flt(m1*m1,5,k='low').clip(1e-9));mu*=(1-.68*np.clip(env/.045,0,1))[:,None]*.36
x=np.zeros((N,2),np.float32)
HC=ataques('Hammer_On_Cement');RC=ataques('Rocks_On_Concrete_Series');FS=ataques('Footsteps_solid_wood')
def bate(l,n,i,d,p=.8):a=l[i%len(l)];return clip(n,max(0,a-.015),a+d,p,.002,.1)
def martelo(t,i,g=.5):add(x,bate(HC,'Hammer_On_Cement',i,.3),t,g)
def pedra(t,i,g=.6):add(x,bate(RC,'Rocks_On_Concrete_Series',i,.9),t,g)
def passo(t,i,g=.5):add(x,bate(FS,'Footsteps_solid_wood',i,.3),t,g)
def raspa(d,a=700,b=5200,r=9):
    z=T(d);return flt(rng.normal(size=len(z)),a,b)*(.35+.65*np.abs(np.sin(np.pi*r*z/2)))*np.minimum(1,np.minimum(z/.06,(d-z)/.08))*.35
def pulso(t,g=.5):z=T(.5);add(x,np.sin(2*np.pi*(46*z+30*(1-np.exp(-z*30))/30))*np.exp(-z*9),t,g)
for k in range(4):pulso(.15+k*.85,.45)
for k in range(5):passo(ini(2)-.05+k*.3,k,.5)
martelo(ini(3)+.1,2,.25);add(x,raspa(.7,900,7000,14),ini(4)-.05,.7);add(x,raspa(.4,900,7000,16),ini(4)+.7,.6);martelo(ini(5)+.15,1,.3);add(x,vento(.3,500,3000),ini(6)-.1,.5)
for k in range(3):passo(ini(8)-.1+k*.3,k+2,.5)
martelo(ini(8)+1.05,4,.25);add(x,queda(),ini(9)-.05,.45)
z=T(fim(9)-ini(9)+.3);add(x,np.sin(2*np.pi*55*z)*(.6+.4*np.sin(2*np.pi*7*z))*np.minimum(1,np.minimum(z/.1,(z[-1]-z)/.2))*.3,ini(9),1)
add(x,vento(.8,300,3800),ini(12)-.05,.9);add(x,vento(.95,250,2600),ini(13)+.1,.9);pedra(ini(13)+.25,2,.25);add(x,vento(.7,400,4000),ini(14),.7);add(x,sobe(.6),ini(15)-.72,.3);add(x,queda(),ini(15)-.08,.8);martelo(ini(15)-.05,3,.5)
martelo(ini(16),1,.35);add(x,queda(),ini(16)+.58,.4);martelo(ini(16)+.58,5,.55);add(x,vento(1,300,3000),ini(18)+.02,.8)
z=T(ini(19)-ini(18)-1.4);add(x,np.tanh(2*np.sin(2*np.pi*62*z))*(.5+.5*np.sin(2*np.pi*8*z))*np.minimum(1,np.minimum(z/.15,(z[-1]-z)/.15))*.22,ini(18)+1.25,1)
add(x,vento(.45,400,4000),ini(19)-.1,.8)
for d,k in((.42,1),(.68,3),(.93,5)):martelo(ini(19)+d,k,.5)
add(x,queda(),V1,.8);add(x,queda(),ini(21)+1.0,.5);add(x,raspa(1.0,300,2500,6),ini(21)+.75,.6)
add(x,vento(.55,300,2500),ini(23)-.08,.7);martelo(ini(23)+.45,2,.35)
for k in range(6):pulso(ini(23)+.6+k*.35,.6)
DR=ler(FX+'Medium_Drill_Burst_Series.mp3');DA=ataques('Medium_Drill_Burst_Series',.6)
def fura(t,d,g,i=0):a=DA[i%len(DA)];add(x,flt(clip('Medium_Drill_Burst_Series',max(0,a-.05),a+d,.85,.02,.1),120,k='high'),t,g)
martelo(ini(24)+.3,1,.35);martelo(ini(24)+.75,3,.35);martelo(ini(24)+1.2,4,.35)
fura(ini(25)-.05,1.0,.3,1);add(x,vento(.7,500,4500),ini(25),.4);add(x,vento(.7,300,2600),ini(26)-.05,.6);martelo(ini(26)+.78,5,.8);add(x,queda(),ini(26)+.78,.4);fura(ini(26)+1.1,.8,.22,3);add(x,tecla(),ini(26)+1.9,2)
add(x,raspa(1.25,600,4200,3),ini(27)-.05,1.1);add(x,raspa(.95,1800,9000,10),ini(28)-.05,1.1);add(x,raspa(1.0,250,1900,4),ini(29)-.05,1.2)
for k in range(6):martelo(ini(30)+.1+k*.1,k,.4)
add(x,queda(),ini(30)-.03,.6);add(x,sobe(.8),V2-.85,.32);add(x,queda(),V2,.85);add(x,queda(),ini(36)-.05,.5)
sd=1-.35*np.clip(env/.12,0,1)
m=v*.95+mu+x*sd[:,None]*.55;m=np.tanh(m*.9);m/=np.abs(m).max()*1.02
w=wave.open('a2.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32000).astype(np.int16).tobytes());w.close()
rms=lambda q,a,b:20*np.log10(np.sqrt((q[int(a*SR):int(b*SR)]**2).mean())+1e-9)
for i in range(38):a,b=I[i];print(i,round(a,1),'voz %.0f mus %.0f fx %.0f'%(rms(v*.95,a,b),rms(mu,a,b),rms(x*sd[:,None]*.55,a,b)))
