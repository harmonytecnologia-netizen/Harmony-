import numpy as np,subprocess,json,wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(3)
def ler(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'];return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def flt(x,a,b=None,k='bandpass',o=2):
    s=butter(o,[a,b] if b else a,k if b or k!='bandpass' else 'low',fs=SR,output='sos');return sosfilt(s,x,axis=0)
def add(m,x,t,g=1):
    i=int(t*SR);x=x if x.ndim==2 else np.repeat(x[:,None],2,1);n=min(len(x),len(m)-i)
    if n>0:m[i:i+n]+=x[:n]*g
def T(d):return np.arange(int(d*SR))/SR
def soco(f=1):
    t=T(.45);n=rng.normal(size=len(t));b=np.sin(2*np.pi*(48*t+95*(1-np.exp(-t*28))/28*1.0))*np.exp(-t*11);s=flt(n,900*f,5200*f)*np.exp(-t*55)*1.1;c=flt(n,180,900)*np.exp(-t*24)*.9;return np.tanh((b*1.2+s+c)*1.5)*.8
def queda():
    t=T(.9);n=rng.normal(size=len(t));return np.tanh((np.sin(2*np.pi*(38*t+4*(1-np.exp(-t*20))))*np.exp(-t*6)*1.4+flt(n,300,k='low')*np.exp(-t*9)*3)*1.3)*.8
def vento(d=.28,a=500,b=3500):
    t=T(d);return flt(rng.normal(size=len(t)),a,b)*np.sin(np.pi*t/d)**2*.5
def gongo():
    t=T(1.8);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in[(622,.5,2.4),(1490,.25,4),(2210,.12,6),(934,.2,3)])*.5
def sobe(d=.6):
    t=T(d);return np.tanh((np.sin(2*np.pi*(180*t+700*t*t/d))+.5*np.sin(2*np.pi*(270*t+1050*t*t/d)))*(t/d)**1.5)*.35
def tecla():
    t=T(.05);return flt(rng.normal(size=len(t)),1800,6500)*np.exp(-t*130)*.5+np.sin(2*np.pi*210*t)*np.exp(-t*90)*.25
def torcida(N):
    n=rng.normal(size=(N,2));x=flt(n,350,1500)+.5*flt(n,1500,3200);m=np.interp(np.arange(N),np.arange(0,N,SR//7),1+.35*rng.normal(size=len(range(0,N,SR//7))));return x*m[:,None]*.12
def fim(m,v,o,a):
    m=m/max(1,np.abs(m).max());p=o+'.wav';w=wave.open(p,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(m,-1,1)*32000).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-v','error','-i',v,'-i',p,'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',o],check=True)
    pass
def fade(x,a=.05,b=.8):
    A,B=int(a*SR),int(b*SR);x[:A]*=np.linspace(0,1,A)[:,None];x[-B:]*=np.linspace(1,0,B)[:,None];return x
MU='/home/claude/harmony-/automacao/musicas/'
def jpc():
    J=json.load(open('tempos.json'));I=J['ini'];tot=J['tot'];N=int(tot*SR);m=np.zeros((N,2),np.float32);v=np.zeros((N,2),np.float32)
    ir=rng.normal(size=int(.5*SR))*np.exp(-T(.5)*11);ir=flt(ir,300,4000);ir/=np.sqrt((ir**2).sum())
    for i,t in enumerate(I):
        a=ler(f'voz/n{i+1}.wav')[:,0];a=flt(a,90,k='high');a=a+.35*flt(a,2200,6000);e=np.sqrt(flt(a*a,12,k='low').clip(1e-7));a=a*(np.maximum(e,.02)/.12)**-.45;a=np.tanh(a*1.6)*.62
        if i>=2 and i<8:
            w=np.pad(a,(0,len(ir)));w=w+.22*fftconvolve(a,ir,'full')[:len(w)] if len(fftconvolve(a,ir))>=len(w) else w[:len(a)+len(ir)-1]+.22*fftconvolve(a,ir);a=w
        add(v,a,t)
    mu=ler(MU+'Circuit Rush - The Mini Vandals.mp3',11.5,tot+.1)[:N];mu=np.pad(mu,((0,N-len(mu)),(0,0)))
    en=np.sqrt(flt((v**2).mean(1),6,k='low').clip(1e-9));d=1-.62*np.clip(en/.08,0,1);g=np.interp(np.arange(N)/SR,[0,I[2]-.3,I[2],I[4]+.3,I[4]+.33,I[4]+1.5,I[4]+1.53,I[5]+.2,I[5]+.8,I[6]+1.3,I[6]+1.75,tot],[.45,.45,1,1,.0,.0,1,1,.35,.35,1.1,1]);m+=mu*(d*g)[:,None]*.5
    c=torcida(N);cg=np.interp(np.arange(N)/SR,[0,I[2]-.1,I[2]+.3,I[3]+3.2,I[3]+3.6,I[4]+1,I[4]+3,I[5]+.6,I[6]+1.6,I[6]+2.2,I[7]+2.6,I[7]+2.9,I[8]-.1,I[8],I[9],I[9]+.4,tot],[0,0,.9,.6,1.4,.4,1.2,.4,.6,1.5,1,2.4,1.6,.8,.6,1.1,.5]);m+=c*cg[:,None]
    p=0
    for k in range(7):add(m,flt(soco(),120,900)*.25,.4+k*.49,.35) # passos
    add(m,vento(.4),I[2]-.25,.7);add(m,queda(),I[2],.7);add(m,vento(),I[3]+.7,.6);add(m,gongo(),I[3]+3.25,.5)
    t5,t8=I[4],I[7]
    b=T(1.15);add(m,np.sign(np.sin(2*np.pi*110*b))*(np.sin(2*np.pi*13*b)>0)*.10,t5+.34)  # som da travada
    for q in(1.76,2.28,2.82):add(m,vento(.18),t5+q-.16,.6);add(m,soco(.9),t5+q,.85)
    add(m,queda(),I[5]+.25,.9);add(m,sobe(.55),I[6]+1.2,.8);add(m,queda(),I[6]+1.72,.8);add(m,vento(.5,1500,8000),I[6]+1.7,.7)
    for q in(1.14,1.8,2.74):add(m,vento(.2),t8+q-.17,.7);add(m,soco(1.1),t8+q,1)
    add(m,queda(),t8+2.76,1);add(m,queda(),t8+3.35,.8);add(m,gongo(),t8+3.0,.45);add(m,vento(.5,800,6000),I[8]-.2,.7);add(m,sobe(.4),I[8]+.02,.5);add(m,queda(),I[9]+.25,.35)
    fim(fade(m+v*1.35,.03,.7),'jpc_v.mp4','jpc_reel.mp4',0)
def move():
    d=17.7;fim(fade(ler(MU+'Stake Out - Alex Jones, Xander Jones.mp3',MV,d),.03,1.2),'move_v.mp4','move_reel.mp4',0)
def metal():
    d=19.8;m=ler(MU+'Free Advice - Chris von Sneidern.mp3',MT,d)*.8;Ti=[0,3.1,6.1,9.4,12.9];L=[33,31,30,32,37]
    for t,n in zip(Ti,L):
        for k in range(n):add(m,tecla()*rng.uniform(.7,1.1),t+.1+k/24,.5)
    n=int(3*SR);s=flt(rng.normal(size=(n,2)),2500,9000)*(rng.random((n//200+1)).repeat(200)[:n]**2)[:,None]*.09;add(m,s,3.1)
    r=flt(rng.normal(size=(int(3.5*SR),2)),700,9000)*.05;add(m,fade(r,.1,.3),9.4);add(m,queda(),13.65,.35)
    fim(fade(m,.03,1.2),'metal_v.mp4','metal_reel.mp4',0)
def corte(n,a,b,D):
    # inicio em batida forte
    x=ler(MU+n)[:,0];h=1024;e=np.array([np.abs(x[i:i+h]).mean() for i in range(0,len(x)-h,h)]);o=np.maximum(0,np.diff(e));A,B=int(a*SR/h),int(b*SR/h);return (A+int(np.argmax(o[A:B])))*h/SR-.02
MV=corte('Stake Out - Alex Jones, Xander Jones.mp3',36,42,0);MT=corte('Free Advice - Chris von Sneidern.mp3',34,42,0);print(MV,MT)
import sys
for k in sys.argv[1:]:globals()[k]()
