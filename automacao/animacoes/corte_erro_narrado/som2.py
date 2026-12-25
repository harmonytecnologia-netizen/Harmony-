from sfx import *
from tempo import S as SG,I,DUR
import numpy as np
N=int(DUR*SR);ini=lambda i:I[i][0];fim=lambda i:I[i][1];FX='/home/claude/w/sfx/'
def norm(x,p=.8):return x/np.abs(x).max()*p
def clip(n,a,b,p=.8,fi=.01,fo=.08):x=ler(FX+n+'.mp3',a,b-a);return norm(fade(x,fi,min(fo,(b-a)*.4)),p)
def ataques(n,mi=.25):
    x=ler(FX+n+'.mp3').mean(1);e=np.sqrt(flt(x*x,40,k='low').clip(0));e/=e.max();r=[];l=-9
    for i in np.where((e[1:]>.25)&(e[:-1]<=.25))[0]:
        if i/SR-l>mi:r.append(round(i/SR,3));l=i/SR
    return r
for n in('Hammer_On_Cement','Sledgehammer_Handle_Cement','Rocks_On_Concrete_Series','Medium_Drill_Burst_Series','Footsteps_solid_wood'):print(n,ataques(n)[:14])
# voz
v=np.zeros((N,2),np.float32);raw=ler('/home/claude/w/voz/v.wav')
for (a,b,_,_),(t,_) in zip(SG,I):add(v,fade(raw[int((a-.02)*SR):int((b+.06)*SR)].copy(),.012,.05),t-.02)
m1=v.mean(1);m1=flt(m1,75,k='high');m1=m1+.22*flt(m1,2800,7000)+.18*flt(m1,110,230)
e=np.sqrt(flt(m1*m1,14,k='low').clip(1e-8));m1=m1*(np.maximum(e,.012)/.1)**-.38;m1=np.tanh(m1*1.2);m1=m1/np.abs(m1).max()*.8
v=np.repeat(m1[:,None],2,1)
# musica: suspense no comeco, cheia no final
f=ler('../corte/m.mp3');mu=np.zeros((N,2),np.float32)
def pega(s,d):return f[int(s*SR):int((s+d)*SR)].copy()
t1=ini(5)+.25;t2=ini(16)-.1
add(mu,fade(pega(0.2,t1+.2),.02,.12),0,1.5)                       # intro calma
add(mu,fade(pega(101,ini(16)-ini(9)),.6,.2),ini(9)-.1,1.6)          # tensao
add(mu,fade(pega(16.1,ini(28)-ini(16)),.02,.15),t2,.72)             # construcao
add(mu,fade(pega(77.91,DUR-ini(31)+.1),.01,1.1),ini(31)-.1,.95)      # virada: cinema
env=np.sqrt(flt(m1*m1,5,k='low').clip(1e-9));mu*=(1-.72*np.clip(env/.045,0,1))[:,None]*.3
x=np.zeros((N,2),np.float32)
st=norm(np.concatenate([ler(FX+'Tweeter_Electric_Static.mp3',1,7)]*2),.8);st=np.tanh(st*2.2)*.6
def chiado(a,b,g):add(x,fade(st[int(2*SR):int((2+b-a)*SR)].copy(),.03,.06),a,g)
chiado(.12,.95,.22);chiado(ini(5)-.05,ini(5)+.2,.35);chiado(ini(5)+.2,fim(5),.3);chiado(fim(5),ini(6)-.08,.75);chiado(ini(6)+1.1,ini(7)-.12,.3);chiado(ini(8)-.12,fim(8)-.05,.22);chiado(fim(8)-.05,ini(9)-.1,.5);chiado(ini(12)+.9,ini(14)-.15,.42)
z=T(ini(6)-.08-ini(5));hm=sum(a*np.sin(2*np.pi*f_*z) for f_,a in((60,.6),(120,.6),(180,.3),(300,.2)));g_=np.interp(z,[0,fim(5)-ini(5),fim(5)-ini(5)+.05],[.06,.06,.16]);add(x,np.tanh(hm)*g_,ini(5))
HC=ataques('Hammer_On_Cement');SL=ataques('Sledgehammer_Handle_Cement');RC=ataques('Rocks_On_Concrete_Series');FS=ataques('Footsteps_solid_wood')
def bate(l,n,i,d,p=.8):a=l[i%len(l)];return clip(n,max(0,a-.015),a+d,p,.002,.1)
def martelo(t,i,g=.5):add(x,bate(HC,'Hammer_On_Cement',i,.3),t,g)
def pedra(t,i,g=.6):add(x,bate(RC,'Rocks_On_Concrete_Series',i,.9),t,g)
for k in range(4):pedra(.2+k*.16,k,.35);martelo(ini(1)+.45+k*.09,k,.32)
for k in range(5):add(x,bate(FS,'Footsteps_solid_wood',k,.3),ini(2)-.05+k*.3,.55)
add(x,tecla(),ini(4)+.42,2.2);add(x,queda(),.12,.6)
for a in(ini(6)+.1,ini(7)+.05):martelo(a+.42,2,.4);martelo(a+.95,5,.6);add(x,vento(.35,500,4000),a,.6);add(x,vento(.35,500,4000),a+.5,.5)
DR=ler(FX+'Medium_Drill_Burst_Series.mp3');dr=np.sqrt(flt((DR**2).mean(1),6,k='low').clip(0));
DA=ataques('Medium_Drill_Burst_Series',.6)
def fura(t,d,g,i=0):
    a=DA[i%len(DA)];q=clip('Medium_Drill_Burst_Series',max(0,a-.05),a+d,.85,.02,.1);add(x,flt(q,120,k='high'),t,g)
fura(ini(10)+.4,1.2,.22);fura(fim(10)-.15,1.15,.6,1)
for k in range(12):pedra(fim(10)+.0+k*.085,k,.32)
HT=[fim(14)+.12,fim(14)+.62,fim(15)+.1,fim(15)+.62]
for k,h in enumerate(HT):add(x,bate(SL,'Sledgehammer_Handle_Cement',k,.6),h,.55);martelo(h,k+1,.8);add(x,queda(),h,.45 if k<2 else .8);pedra(h+.12,k,.7);pedra(h+.34,k+2,.5)
fura(ini(17)+.1,1.0,.3,2);fura(ini(18)+.1,1.0,.3,3);fura(ini(20)+.1,1.0,.24,4);fura(ini(22)+.1,1.0,.26,5)
for t in(fim(17)+.12,fim(19)+.05,fim(20)-.05,fim(22)+.12):martelo(t,3,.55)
for t in(fim(21)-.6,):add(x,gongo(),t,.12)
for t in(ini(24)-.1,ini(24)+.62,ini(24)+1.2):add(x,vento(.22,700,6000),t-.08,.6);martelo(t+.1,1,.45)
martelo(ini(25)+.35,2,.7);add(x,queda(),ini(25)+.35,.5)
for k in range(9):martelo(ini(26)+.4+k*.13,k,.34)
for k,t in enumerate((-.45,-.3,-.12,.05)):martelo(fim(27)+t+.12,k,.45)
add(x,tecla(),ini(28)+.55,3);add(x,queda(),ini(28)+.57,.4);add(x,vento(1.1,250,1800),ini(29)+.05,.7);add(x,sobe(.7),ini(31)-.8,.35);add(x,queda(),ini(31)-.1,.8)
add(x,queda(),ini(36)-.05,.4);add(x,queda(),ini(38)-.05,.45)
sd=1-.35*np.clip(env/.12,0,1)
m=v*.95+mu+x*sd[:,None]*.62;m=np.tanh(m*.9);m/=np.abs(m).max()*1.02
w=wave.open('a2.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32000).astype(np.int16).tobytes());w.close()
rms=lambda q,a,b:20*np.log10(np.sqrt((q[int(a*SR):int(b*SR)]**2).mean())+1e-9)
for a,b in((0,3),(5,6),(10.6,12),(12.1,13),(22.8,25.6),(33,34.2),(37.5,39),(45,46),(59,61),(64,68)):print(a,'voz %.0f mus %.0f fx %.0f'%(rms(v*.95,a,b),rms(mu,a,b),rms(x*sd[:,None]*.62,a,b)))
