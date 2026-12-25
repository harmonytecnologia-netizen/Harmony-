from sfx import *
import numpy as np
D=21.5;N=int(D*SR);full=ler('m.mp3');mono=full.mean(1)
def ataque(a,b):  # maior entrada de grave no trecho
    y=np.abs(flt(mono[int(a*SR):int(b*SR)],140,k='low'));y=flt(y,12,k='low');d=np.diff(y[::480]);return a+max(0,(d.argmax()-3)*480/SR)
A=ataque(55,59);B=ataque(75,79);print('entradas',A,B)
def pega(s,d):return full[int(s*SR):int((s+d)*SR)].copy()
m=np.zeros((N,2));add(m,fade(pega(A,4.6),.005,.25),0,.62)
# erro: musica abafada, distorcida e com zumbido de 60 Hz + chiado
r=pega(A+4.35,2.35);r=np.tanh(flt(r,350,3200)*3.2)*.2
n=len(r);t=np.arange(n)/SR;zum=sum(a*np.sin(2*np.pi*f*t) for f,a in((60,.5),(120,.6),(180,.35),(300,.25),(420,.15)));zum=np.tanh(zum*1.5)*.17*(1+.25*np.sign(np.sin(2*np.pi*3.4*t)))
ch=flt(rng.normal(size=(n,2)),2500,9500)*.10;pip=(rng.random(n)>.9996).astype(float);pip=flt(pip,900,6000)*2.2
add(m,fade(r+zum[:,None]+ch+pip[:,None],.02,.06),4.4)
add(m,fade(pega(B,D-6.9+.05),.004,1.0),6.9,.66)
for k in range(9):add(m,vento(.16,900,7000),.72+k*.12,.35)
add(m,soco(.6),.74,.5);add(m,queda(),4.38,.75);add(m,sobe(.42),6.46,.45);add(m,queda(),6.9,.55)
for t0 in(9.7,12.5):add(m,vento(.45,400,5000),t0-.1,.5)
add(m,flt(tecla(),300,6000),13.62,1.6);add(m,queda(),13.95,.6)
for k in range(8):add(m,vento(.12,700,5000),16.0+k*.11,.3)
add(m,soco(.7),17.0,.75)
m/=np.abs(m).max()*1.02;w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32000).astype(np.int16).tobytes());w.close()
