from efeitos import *
from tempo import S as SG,I,DUR
import numpy as np
N=int(DUR*SR);ini=lambda i:I[i][0];fim=lambda i:I[i][1];FX='sfx/'
def norm(x,p=.8):return x/np.abs(x).max()*p
def clip(n,a,b,p=.8,fi=.01,fo=.08):x=ler(FX+n+'.mp3',a,b-a);return norm(fade(x,fi,min(fo,(b-a)*.4)),p)
def ataques(n,mi=.25):
    x=ler(FX+n+'.mp3').mean(1);e=np.sqrt(flt(x*x,40,k='low').clip(0));e/=e.max();r=[];l=-9
    for i in np.where((e[1:]>.25)&(e[:-1]<=.25))[0]:
        if i/SR-l>mi:r.append(round(i/SR,3));l=i/SR
    return r
# voz
v=np.zeros((N,2),np.float32);raw=ler('/home/claude/w/vento/v105.wav')
for (a,b,_,_),(t,_) in zip(SG,I):add(v,fade(raw[max(0,int((a-.02)*SR)):int((b+.06)*SR)].copy(),.012,.05),t-.02)
m1=v.mean(1);m1=flt(m1,75,k='high');m1=m1+.22*flt(m1,2800,7000)+.18*flt(m1,110,230)
e=np.sqrt(flt(m1*m1,14,k='low').clip(1e-8));m1=m1*(np.maximum(e,.012)/.1)**-.38;m1=np.tanh(m1*1.2);m1=m1/np.abs(m1).max()*.8
v=np.repeat(m1[:,None],2,1)
# musica: comeca forte no temporal, calma na explicacao, silencio no elo que quebra, virada no "bem amarrado"
f=ler('Sagas - The Grey Room, Density & Time.mp3');mu=np.zeros((N,2),np.float32);e=np.sqrt(flt(f.mean(1)**2,30,k='low').clip(0))
def virada(a,b):j=np.arange(int(a*SR),int(b*SR));return j[np.argmax(e[j+int(.12*SR)]-e[j-int(.05*SR)])]/SR
V1=virada(7.5,11);V2=virada(97,101.5);print('viradas',V1,V2)
def pega(s,d):return f[int(s*SR):int((s+d)*SR)].copy()
def bloco(src,a,b,g,i=.08,o=.25):add(mu,fade(pega(src,b-a+o),i,o),a,g)
q=ini(24)+.12
bloco(V1-(ini(1)-.03),0,ini(9)-.15,.95,.02);bloco(45,ini(9)-.15,ini(18)-.1,1.05);bloco(63,ini(18)-.1,ini(23)-.1,1.0);bloco(91,ini(23)-.1,q,1.1,.05,.03)
bloco(48,ini(25)-.25,ini(30)-.1,1.05);x0=ini(30)-.1;bloco(V2-(ini(31)-.05-x0),x0,DUR-.9,1.05,.1,.9)
env=np.sqrt(flt(m1*m1,5,k='low').clip(1e-9));mu*=(1-.66*np.clip(env/.045,0,1))[:,None]*.36
x=np.zeros((N,2),np.float32);F=lambda n:'sfx/'+n+'.mp3'
def clima(n,a,b,db,ss=0,ia=.05,ob=.3):
    y=ler(F(n),ss,b-a+ob);y*=10**(db/20);add(x,fade(y,ia,ob),a)
for a,b in((0,ini(9)-.12),(ini(14)-.12,ini(16)-.12)):clima('Summer_Thunder_and_Rain',a,b,30,20+a);clima('Desert_Howling_Wind',a,b,19,12+a)
TC=ler(F('Thunder_Crack'));RT=ler(F('Rolling_Thunder'))
for a,g_,o in((0,1.1,TC),(.95,.5,RT),(ini(2)+.5,.8,RT),(ini(3)+.35,1.0,TC),(ini(5)+.1,.7,RT),(ini(7)+.1,.6,RT),(ini(14)+.7,.7,TC)):add(x,o*.45,a,g_)
RM=ler(F('Rock_Hits_Metal_Debris'));WM=ler(F('Wood_Hit_Metal_Crash'))*3;HM=ler(F('Walking_on_Hollow_Metal'))*3;OG=ler(F('Object_Grating_Metal'))*1.6;DM=ler(F('Small_Drill_Motor_On_Metal'),.55,1.9);HC=ataques('Hammer_On_Cement')
def lata(t,k,g):
    y=HM[int((.0+[0,.6,1.2,2.2,3.0,3.6][k%6])*SR):][:int(.55*SR)].copy();add(x,fade(y,.004,.2),t,g);add(x,fade(WM[:int(.6*SR)].copy(),.002,.2),t,g*.6)
def ferro(t,g=.5):add(x,fade(RM[:int(.75*SR)].copy(),.002,.4),t,g)
def tine(t,fq=1,g=.5):
    z=T(1.1);add(x,sum(a*np.sin(2*np.pi*fr*fq*z)*np.exp(-z*k) for fr,a,k in((1240,.5,7),(2790,.35,10),(4420,.22,14),(6100,.12,20)))*.35,t,g)
for k in range(8):lata(.05+k*.27,k,.8);
add(x,OG[:int(1.6*SR)]*1.0,.4,.6);ferro(ini(1)-.05,.5);add(x,queda(),ini(1)-.04,.6)
for k in range(6):lata(ini(3)-.05+k*.27,k+2,.8)
ferro(ini(3)+.02,.5);add(x,vento(.8,200,2200),ini(3)-.05,1);add(x,vento(.4,300,3000),ini(4)-.1,.6)
add(x,queda(),ini(9)-.12,.35)
for k in range(8):add(x,tecla(),ini(9)+1.2+k*.05,1.6)
add(x,sobe(.35),ini(10)-.37,.3);add(x,queda(),ini(10)-.02,.85);add(x,vento(1.3,300,4200),ini(11)-.05,1.1);add(x,sobe(.5),ini(12)-.1,.3);add(x,vento(.6,250,2600),ini(12)+.35,.7)
z=T(ini(14)-ini(13)+.1);u=z/z[-1];fr=np.interp(u,[0,.45,1],[118,104,78]);ph=2*np.pi*np.cumsum(fr)/SR;mot=np.tanh(sum(np.sin(ph*k)/k for k in range(1,9))*1.4)*(.75+.25*np.sin(ph*.5));add(x,flt(mot,90,2600)*np.exp(-((u-.42)/.26)**2)*.42,ini(13)-.12,1)
add(x,flt(OG[:int(1.3*SR)],250,k='high'),ini(14)-.02,.9);lata(ini(14)+1.15,1,.7);add(x,vento(2.2,180,2400),ini(15)-.1,1.6);add(x,sobe(.5),ini(15)+.65,.25)
add(x,queda(),ini(16)-.05,.7);add(x,queda(),ini(16)+.75,.8);add(x,vento(.9,300,4000),ini(18)-.05,.9)
for k in range(3):t=ini(19)+.05+k*.55;add(x,DM[:int(.55*SR)].copy()*.8,t,.42);ferro(t+.52,.22)
for k in range(4):t=ini(20)+.12+k*.22;tine(t+.33,.8+.06*k,.55);ferro(t+.33,.2)
add(x,queda(),ini(21)+.38,.6);ferro(ini(21)+.42,.55)
for k in range(4):tine(ini(21)+.72+k*.14,1.05+.05*k,.45)
a=HC[1%len(HC)]
add(x,queda(),ini(22)-.08,.7);ferro(ini(22)+.55,.35);tine(ini(22)+1.05,.55,.6)
z=T(q-ini(23));add(x,flt(np.random.default_rng(1).normal(size=len(z)),180,900)*np.sin(np.pi*9*z*(1+z))**8*(z/z[-1])*1.2,ini(23),.8);add(x,OG[int(.7*SR):int(1.9*SR)].copy(),q-1.0,.7)
add(x,queda(),q,1.0);ferro(q,1.1);tine(q,.7,1.0);tine(q+.03,1.13,.7);ferro(q+.75,.45)
add(x,queda(),ini(25)-.05,.4);add(x,OG[:int(1.4*SR)].copy(),ini(27)-.05,.6);ferro(ini(27)+1.62,.6);add(x,queda(),ini(27)+1.62,.7);tine(ini(27)+1.64,.9,.6)
add(x,queda(),ini(28)-.05,.45);add(x,vento(.6,200,2000),ini(29)-.05,.7);add(x,sobe(.8),ini(31)-.85,.32);add(x,queda(),ini(31)-.05,.9);ferro(ini(31)-.02,.3);add(x,vento(.4,400,4000),ini(32)-.1,.6);add(x,queda(),ini(33)-.05,.4);tine(ini(33),1,.4)
for k in range(8):add(x,tecla(),ini(35)+.07+k*.1,3)
tine(ini(35)+.98,1.5,.5);add(x,queda(),ini(36)-.05,.4)
sd=1-.5*np.clip(env/.1,0,1)
m=v*.95+mu+x*sd[:,None]*.6;m=np.tanh(m*.9);m/=np.abs(m).max()*1.02
w=wave.open('a2.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32000).astype(np.int16).tobytes());w.close()
rms=lambda q,a,b:20*np.log10(np.sqrt((q[int(a*SR):int(b*SR)]**2).mean())+1e-9)
print(' '.join(f"{i}:{rms(v*.95,*I[i]):.0f}/{rms(mu,*I[i]):.0f}/{rms(x*sd[:,None]*.6,*I[i]):.0f}" for i in range(len(I))))
