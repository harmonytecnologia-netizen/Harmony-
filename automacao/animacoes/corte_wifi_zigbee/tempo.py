import json,os
from roteiro import R
d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'v','dur.json')))
I=[];t=.1
for x,(s,p) in zip(d,R):I.append((round(t,3),round(t+x,3)));t+=x+p
DUR=round(t*30)/30
if __name__=='__main__':
    for i,(k,s) in enumerate(zip(I,R)):print(i,k,s[0])
    print(DUR)
