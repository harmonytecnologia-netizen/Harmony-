import sys,os;sys.path.insert(0,'/home/claude/w/voz')
from tts import *;from asr import ouve;from asr2 import ouve2;import soundfile as sf,librosa,re,difflib,unicodedata,json
from roteiro import R,FALAS
def n(x):
    x=unicodedata.normalize('NFD',x.lower().replace('-',' ')).encode('ascii','ignore').decode();x=re.sub(r'[^a-z0-9 ]','',x);x=x.replace('wi fi','wifi')
    x=re.sub(r'\b(zigby|zigbi|zigbe|zig b|zig bi|zibi|zigbee|ziggby)\b','zigbee',x);x=re.sub(r'\b(movie|movi|move|muvi|muve)\b','muve',x);return re.sub(r'\bpara o\b','pro',x).replace(' ','')
def grava(x,sid,arq,vel,tk=12):
    best=None;f=x.replace('ZIGBEE','Zigbí').replace('Zigbee','Zigbí').replace('MOVE','Muvi')
    for k in range(tk):
        a,r=fala(f,sid,vel*[1,1.04,.97][k%3],32);a,_=librosa.effects.trim(a,top_db=40,frame_length=1024,hop_length=128);a=np.concatenate([np.zeros(int(.02*r)),a,np.zeros(int(.04*r))]);b=librosa.resample(a,orig_sr=r,target_sr=16000).astype(np.float32)
        t2=ouve2(b);q2=difflib.SequenceMatcher(None,n(x),n(t2)).ratio()
        if best and q2<best[1][1]-.02:continue
        t1=ouve(np.concatenate([np.zeros(4000,np.float32),b,np.zeros(8000,np.float32)]));q1=difflib.SequenceMatcher(None,n(x),n(t1)).ratio()
        f0,v,_=librosa.pyin(a,fmin=65,fmax=320,sr=r);f0=f0[v];s=np.ptp(np.percentile(12*np.log2(f0),[10,90])) if len(f0)>9 else 0;q=q1*20+q2*30+min(s,9)*.3
        if best is None or q>best[0]:best=(q,(q1,q2),s,a,t1,t2,r)
        if q1>.995 and q2>.995 and s>6:break
    sf.write(arq,best[3],best[6]);print(arq,round(len(best[3])/best[6],2),[round(z,2) for z in best[1]],k+1,'|',best[5],'|',best[4] if best[1][0]<.995 else '=',flush=True);return len(best[3])/best[6]
if __name__=='__main__':
    os.makedirs('v',exist_ok=True)
    d=[grava(x,8,f'v/{i:02d}.wav',1.03) for i,(x,p) in enumerate(R)];e={i:grava(x,s,f'v/f{i:02d}.wav',1.05) for i,(s,x) in FALAS.items()}
    json.dump(d,open('v/dur.json','w'));json.dump(e,open('v/falas.json','w'))
