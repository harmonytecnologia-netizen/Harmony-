import sys,os;sys.path.insert(0,'/home/claude/w/voz')
from tts import *;from asr import ouve;import soundfile as sf,librosa,re,difflib,unicodedata,json
from roteiro import R
n=lambda x:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',x.lower().replace('-',' ')).encode('ascii','ignore').decode()).replace('wi fi','wifi').split()
out=[]
for i,(x,p) in enumerate(R):
    if i<29 and os.path.exists(f'v/{i:02d}.wav'):
        a,r=sf.read(f'v/{i:02d}.wav');out.append(len(a)/r);continue
    best=None
    f=x.replace('ZIGBEE','Zigbee').replace('MOVE','Móve')
    for k in range(5):
        a,r=fala(f,8,[1.05,1.1,1.0,1.08,1.03][k],20)
        a,_=librosa.effects.trim(a,top_db=38,frame_length=1024,hop_length=128);a=np.concatenate([np.zeros(int(.02*r)),a,np.zeros(int(.03*r))])
        b=librosa.resample(a,orig_sr=r,target_sr=16000).astype(np.float32);t=ouve(np.concatenate([np.zeros(4000,np.float32),b,np.zeros(8000,np.float32)]))
        ok=difflib.SequenceMatcher(None,''.join(n(x)),''.join(n(t))).ratio()
        f0,v,_=librosa.pyin(a,fmin=70,fmax=300,sr=r);f0=f0[v];s=np.percentile(12*np.log2(f0),90)-np.percentile(12*np.log2(f0),10) if len(f0)>9 else 0
        q=ok*20+min(s,10)*.35
        if best is None or q>best[0]:best=(q,ok,s,a,t)
    sf.write(f'v/{i:02d}.wav',best[3],r);out.append(len(best[3])/r);print(i,round(out[-1],2),round(best[1],2),round(best[2],1),best[4],flush=True)
json.dump(out,open('v/dur.json','w'));print(sum(out)+sum(p for _,p in R))
