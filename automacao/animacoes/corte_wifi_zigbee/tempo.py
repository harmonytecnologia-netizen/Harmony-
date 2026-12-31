import json,os
from roteiro import R,FALAS
A=os.path.dirname(os.path.abspath(__file__));d=json.load(open(A+'/v/dur.json'));e={int(k):x for k,x in json.load(open(A+'/v/falas.json')).items()}
I=[];FI={};t=.1
for i,(x,(s,p)) in enumerate(zip(d,R)):
    I.append((round(t,3),round(t+x,3)));t+=x
    if i in e:FI[i]=(round(t+.12,3),round(t+.12+e[i],3));t+=.12+e[i]+.1
    t+=p
DUR=round(t*30)/30
if __name__=='__main__':
    for i,(k,s) in enumerate(zip(I,R)):print(i,k,s[0],FI.get(i,''))
    print(DUR)
