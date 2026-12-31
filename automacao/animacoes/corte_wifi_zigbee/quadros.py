import json,re
from tempo import DUR,I
import subprocess
st=json.load(open('st.json'));NF=int(DUR*30);st2=st+[NF];tot={1,9,13,17}
fr=set()
for k,(a,b) in enumerate(zip(st2,st2[1:])):
    fr|={a,b-1}|(set(range(a,b)) if k in tot else set(range(a+(a%2),b,2)))
    fr|={a}
fr=sorted(f for f in fr if f<NF);h=set(fr)
fr=sorted(h|{f for f in range(NF) if f not in h and not(f-1 in h and f+1 in h)}|{0,NF-1})
print(*fr,file=open('fr.txt','w'));print(len(fr),NF)
