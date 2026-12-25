import json,subprocess,cv2,numpy as np,os,sys
from legenda import compor,W,H,NF,txt,COR,cola,AR
st=json.load(open('st.json'));fr=sorted(int(x) for x in open('fr.txt').read().split());have=set(fr);cort=set(st)
le=lambda f:cv2.cvtColor(cv2.imread(f'G/{f:05d}.jpg'),cv2.COLOR_BGR2RGB)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def meio(a,b):
    ga,gb=[cv2.cvtColor(x,cv2.COLOR_RGB2GRAY) for x in(a,b)];f=dis.calc(ga,gb,None);g=dis.calc(gb,ga,None);h,w=ga.shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    p=cv2.remap(a,X-.5*f[...,0],Y-.5*f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);q=cv2.remap(b,X-.5*g[...,0],Y-.5*g[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return cv2.addWeighted(p,.5,q,.5,0)
def up(x):
    x=cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(x,1.45,cv2.GaussianBlur(x,(0,0),1.3),-.45,0)
c=up(le(990));cola(c,txt('O ERRO ESCONDIDO',112,COR['vm']),W/2,300);cola(c,txt('NA SUA PAREDE',112,(255,206,46)),W/2,430);cv2.imwrite('capa2.jpg',cv2.cvtColor(c,cv2.COLOR_RGB2BGR),[1,94])
o=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i a2.wav -t {NF/30} -vf scale=out_color_matrix=bt709:out_range=tv -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 -c:v libx264 -crf 19 -maxrate 12M -bufsize 24M -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart reel2.mp4'.split(),stdin=subprocess.PIPE)
C={}
def pg(f):
    if f not in C:
        C[f]=le(f)
        for k in list(C):
            if k<f-4:del C[k]
    return C[f]
for f in range(NF):
    if f in have:x=pg(f)
    else:x=meio(pg(f-1),pg(f+1))
    o.stdin.write(compor(up(x),f).tobytes())
o.stdin.close();o.wait()
