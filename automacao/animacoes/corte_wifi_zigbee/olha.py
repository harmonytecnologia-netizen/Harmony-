import cv2,numpy as np,sys,os,glob
D=os.environ.get('D','G')
from legenda import compor,W,H
hv=sorted(int(p[-9:-4]) for p in glob.glob(D+'/*.jpg'));L=[]
for t in sys.argv[2].split(','):
    f=min(hv,key=lambda q:abs(q-float(t)*30));x=cv2.resize(cv2.cvtColor(cv2.imread(f'{D}/{f:05d}.jpg'),cv2.COLOR_BGR2RGB),(W,H),interpolation=cv2.INTER_LANCZOS4);L.append(cv2.resize(compor(x,f),(288,512),interpolation=cv2.INTER_AREA))
while len(L)%6:L.append(L[0]*0)
cv2.imwrite(sys.argv[1],cv2.cvtColor(np.vstack([np.hstack(L[i:i+6]) for i in range(0,len(L),6)]),cv2.COLOR_RGB2BGR))
