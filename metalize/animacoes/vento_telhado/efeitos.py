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
def jpc():
    J=json.load(open('tempos.json'));I=J['ini'];tot=J['tot'];N=int(tot*SR);m=np.zeros((N,2),np.float32);v=np.zeros((N,2),np.float32)
    ir=rng.normal(size=int(.5*SR))*np.exp(-T(.5)*11);ir=flt(ir,300,4000);ir/=np.sqrt((ir**2).sum())
    for i,t in enumerate(I):
        a=ler(f'voz/n{i+1}.wav')[:,0];a=flt(a,90,k='high');a=a+.35*flt(a,2200,6000);e=np.sqrt(flt(a*a,12,k='low').clip(1e-7));a=a*(np.maximum(e,.02)/.12)**-.45;a=np.tanh(a*1.6)*.62
