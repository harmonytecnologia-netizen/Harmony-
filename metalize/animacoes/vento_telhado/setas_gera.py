import json
from tempo import I
ini=lambda i:round(I[i][0],3)
Y=.1
S=[dict(t0=ini(9)+1.5,t1=ini(10)-.16,p=[6.4,-.1,5.9],l='ERRADO',c='vm'),dict(t0=ini(19)+.9,t1=ini(20)-.16,p=[59.62,.1,.38],l='PARAFUSO',c='br'),dict(t0=ini(19)+1.5,t1=ini(20)-.16,p=[60.35,.5,-.3],l='TERÇA',c='am',d='c'),
dict(t0=ini(20)+.7,t1=ini(21)-.16,p=[79.45,-.1,.25],l='TESOURA',c='br'),dict(t0=ini(21)+.8,t1=ini(22)-.16,p=[99.8,-.25,-.55],l='COLUNA',c='br',d='e'),dict(t0=ini(22)+1.1,t1=ini(23)-.16,p=[120.36,.12,-.7],l='CHUMBADOR',c='am',d='d'),
dict(t0=ini(23)+.45,t1=ini(24),p=[140,0,.42],l='ELO FRACO',c='vm'),dict(t0=ini(28)+.8,t1=ini(29)-.16,p=[60.62,.1,.24],l='SEM PARAFUSO',c='vm')]
json.dump(S,open('setas.json','w'))
