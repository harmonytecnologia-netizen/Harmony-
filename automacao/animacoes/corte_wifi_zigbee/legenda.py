import os,re,json,math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from tempo import I,DUR
from roteiro import R
s=open('../corte_caixa_invisivel/legenda.py').read().replace('/home/claude/w/kit_instagram','../../../kit_instagram').replace('/home/claude/w/automacao','../..').replace('from tempo import S,I,DUR','S=[(0,0,p,x) for x,p in R]')
s=re.sub(r"DEST=\{.*?\}\n","DEST={'trava':'vm','iguais.':'am','preço':'am','tudo':'am','Wi-Fi.':'az','roteador.':'am','conta.':'vm','nada.':'vm','para':'vm','sofre':'vm','junto.':'vm','vizinho.':'vd','Zigbee.':'vd','Zigbee':'vd','ZIGBEE,':'vd','separada':'vd','segredo:':'am','sinal':'vd','próximo!':'vd','mais':'vd','internet?':'vm','obedecendo!':'vd','cabeada?':'am','firme':'vd','cabo.':'am','dobro...':'vm','obra.':'vm','pena.':'vd','orçamento,':'am','Wi-Fi,':'az','desconfia!':'vm'}\n",s,flags=re.S)
i=s.index('TI=[');j=s.index('lg=Image.open')
s=s[:i]+'''TI=[(-1,ini(1)-.13,txt('MESMA CASA',122,(255,255,255)),300),(-1,ini(1)-.13,txt('UMA TRAVA',128,COR['vm']),437),(ini(1)-.13,ini(2)-.13,txt('MESMO PREÇO',126,COR['am']),330),(ini(2)-.13,ini(3)-.13,txt('TRAVOU!',140,COR['vm']),330),(ini(4)-.05,ini(5)-.13,txt('NÃO É IGUAL!',118,COR['vd']),330),
(ini(5)+.1,ini(6)-.13,txt('TUDO NO WI-FI',108,COR['az']),300),(ini(9)-.05,ini(10)-.13,txt('LOTADO!',140,COR['vm']),330),(fim(10)-.45,ini(11)-.13,txt('NADA...',130,COR['vm']),330),(ini(15)+.1,ini(16)-.13,txt('REDE PRÓPRIA',112,COR['vd']),300),(ini(20)+1.3,ini(21)-.13,txt('FUNCIONA!',126,COR['vd']),330),(ini(23)+.75,ini(24)-.13,txt('ATÉ 2x O PREÇO',108,COR['vm']),330),(fim(27)-.62,ini(28)-.13,txt('DESCONFIA!',128,COR['vm']),300)]
'''+s[j:]
s=s.replace("if t>=ini(37)-.1:cola(fr,LG,W/2,185,1,min(1,(t-ini(37)+.1)/.3))","""if t>=ini(28)-.1:
        cola(fr,LG,W/2,205,1,min(1,(t-ini(28)+.1)/.3));n=min(6,max(0,int((t-ini(28)-.02)/.11)));cola(fr,CX_[n if n<6 or int(t*2)%2 else 6],W/2,400,sal(t-ini(28)+.1))""")
s=s.replace("cola(fr,L,W/2,1235,sal(t-a))","cola(fr,L,W/2,1290,sal(t-a))")
s=s.replace("def compor(fr,f):","""def coment(p,cur):
    L=Image.new('RGBA',(900,170));d=ImageDraw.Draw(L);d.rounded_rectangle((6,10,893,163),76,fill=(0,0,0,150));d.rounded_rectangle((6,4,893,155),75,fill=(24,28,27,255),outline=(70,240,165,255),width=5);d.ellipse((30,28,132,130),fill=(70,240,165,255));d.ellipse((63,44,99,80),fill=(24,28,27,255));d.pieslice((48,84,114,150),180,360,fill=(24,28,27,255))
    f=fonte(70);d.text((165,80),p+('|' if cur else ''),font=f,fill=(255,255,255,255),anchor='lm');d.rounded_rectangle((640,34,868,126),46,fill=(70,240,165,255));d.text((754,80),'Enviar',font=fonte(50,'Bold') if os.path.exists(F+'Bold.otf') else fonte(50),fill=(12,20,16,255),anchor='mm');return np.array(L)
CX_=[coment('ZIGBEE'[:n],True) for n in range(7)];CX_=CX_[:6]+[CX_[6]]+[];CX_[6]=coment('ZIGBEE',True);CX_.insert(6,coment('ZIGBEE',False));CX_=CX_[:6]+[CX_[6],CX_[7]]
def compor(fr,f):""").replace("CX_[n if n<6 or int(t*2)%2 else 6]","CX_[n if n<6 else 6+int(t*2)%2]")
s=s.replace("for i in range(len(PA)-1):","from tempo import FI\nfrom roteiro import FALAS\nfor i_,(a,b) in FI.items():\n    g=FALAS[i_][1].split();g=[' '.join(g[:2]),' '.join(g[2:])] if len(g)>2 else [' '.join(g)];m=sum(map(len,g));u=a\n    for w in g:PA.append([u,u+(b-a)*len(w)/m,w,'fa']);u+=(b-a)*len(w)/m\nPA.sort(key=lambda p:p[0])\nCOR['fa']=(255,236,150)\nfor i in range(len(PA)-1):",1)
exec(s)
