import json
from tempo import I
ini=lambda i:I[i][0];fim=lambda i:I[i][1];S=[]
def s(p,l,c,a,b,d=None):S.append(dict(p=p,l=l,c=c,t0=round(a,2),t1=round(b,2),**({'d':d} if d else {})))
s((-5.5,2.2,7.85),'MOTOR PARADO','vm',ini(11)+.5,ini(12)-.18,'c')
s((.28,2.2,1.05),'CENTRAL ZIGBEE','vd',ini(14)+.1,ini(15)-.2)
s((.95,2.0,1.45),'SEM INTERNET','vm',ini(19)+.35,ini(20)-.2)
s((5.35,0,1.2),'QUADRO','am',ini(22)+.1,ini(22)+1.2)
for x,l,c,k in((-4,'WI-FI','az',0),(0,'ZIGBEE','vd',.55),(4,'CABEADA','am',1.1)):s((x,0,8.5),l,c,ini(26)-.03+k,ini(27)-.15)
json.dump(S,open('setas.json','w'),ensure_ascii=False)
