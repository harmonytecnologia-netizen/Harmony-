from PIL import Image
import os
from playwright.sync_api import sync_playwright
D='/home/claude/wt_jpc/jpc/posts/2026-12-31-virada/'; FN='file:///home/claude/wt_jpc/jpc/fonts/'
B='/tmp/claude-tool-results/46ee460f-85c5-5238-8972-a6f3c8294f56/mcp-remote-browser-blob-'
P={'mesa':'1798716781606-mlkwh5-be59ca48','fan':'1798716781607-x8y3a7-071f2a85','tela':'1798716781607-xwl1ri-f127be71','pc':'1798716781607-m43lac-320155bb','roxo':'1798716781608-nufhtw-4c24e8e7','quarto':'1798716785962-asi680-5b403cee','agua':'1798716785963-ho47ep-ee7de013','rosa':'1798716785963-j1960s-64ecbfd5','ram':'1798716785963-vx2rp4-95da1f6d','gpu':'1798716785964-f89s6b-bbe8a3ec'}
for k,v in P.items():
    im=Image.open(B+v+'.jpg').convert('RGB'); 
    box={'gpu':(60,0,1040,992),'agua':(275,0,1140,992)}.get(k,(60,0,1140,992))
    im.crop(box).save(D+f'f/{k}.jpg',quality=93)
CSS=f"""@font-face{{font-family:A;src:url({FN}Anton-Regular.ttf)}}@font-face{{font-family:P;src:url({FN}Poppins-Bold.ttf)}}@font-face{{font-family:R;src:url({FN}Poppins-Regular.ttf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;background:#07040f;color:#fff;font-family:P;position:relative;overflow:hidden}}
.ft{{position:absolute;left:0;top:0;width:1080px;background-size:cover}}.ft:after{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,4,15,.35) 0,rgba(7,4,15,0) 22%,rgba(7,4,15,0) 45%,#07040f 100%)}}
.at{{position:absolute;left:70px;font:34px P;color:#fff;text-shadow:0 2px 10px #000}}h1{{font-family:A;font-weight:400;text-transform:uppercase;line-height:1.12}}
.c{{color:#22d3ee}}.y{{color:#ffe14f}}p{{font:45px/1.4 P}}.m{{font:33px/1.4 P;color:#07040f;background:#22d3ee;display:inline-block;padding:14px 26px;border-radius:14px;margin-top:26px}}
.n{{font-family:A;font-size:250px;line-height:1;color:#ffe14f;position:absolute;left:62px;text-shadow:0 8px 30px #000}}.tx{{position:absolute;left:70px;right:70px}}
.b{{display:inline-block;background:#ffe14f;color:#07040f;font:46px P;padding:22px 44px;border-radius:18px}}.o{{display:block;border:4px solid #8b5cff;border-radius:22px;padding:24px 34px;font:46px P;margin-top:22px}}"""
def slide(ft,n,t,p,m): return f'<div class=ft style="height:800px;background-image:url(f/{ft}.jpg);background-position:center"></div><div class=at style="top:50px">@harmony_computer</div><div class=n style="top:560px">{n}</div><div class=tx style="top:835px"><h1 style="font-size:90px">{t}</h1><p style="margin-top:20px">{p}</p><div class=m>{m}</div></div>'
def story(ft,h): return f'<div class=ft style="height:1000px;background-image:url(f/{ft}.jpg);background-position:center"></div><div class=at style="top:260px">@harmony_computer</div><div class=tx style="top:850px">{h}</div>'
S={
'c1':(1350,'<div class=ft style="height:992px;background-image:url(f/mesa.jpg)"></div><div class=at style="top:50px">@harmony_computer</div><div class=tx style="top:735px"><h1 style="font-size:112px"><span class=y>5 coisas de graça</span><br>pro seu PC começar<br><span class=c>2027 voando</span></h1></div><div class=at style="top:1190px;font-size:40px">Arrasta e salva pra fazer no feriado</div>'),
'c2':(1350,slide('fan',1,'Tira a poeira','Pó entope o cooler, o PC esquenta e pode perder desempenho no jogo.','Desligue da tomada antes de abrir')),
'c3':(1350,slide('tela',2,'Confere os Hz do monitor','Tem monitor de 144 Hz rodando em 60 e o dono nem sabe.','Configurações &gt; Sistema &gt; Tela &gt; Tela avançada')),
'c4':(1350,slide('pc',3,'Corta o que abre sozinho','Muito programa ligando junto com o Windows deixa o PC mais lento.','Ctrl + Shift + Esc &gt; Inicialização')),
'c5':(1350,slide('gpu',4,'Atualiza o driver de vídeo','Baixe só no site oficial da marca da sua placa. Nunca em site de download.','NVIDIA, AMD ou Intel')),
'c6':(1350,slide('quarto',5,'Faz um backup','Fotos, trabalhos e saves em outro lugar. SSD e HD podem parar sem avisar.','HD externo ou nuvem')),
'c7':(1350,'<div class=ft style="height:900px;background-image:url(f/agua.jpg);background-position:center"></div><div class=at style="top:50px">@harmony_computer</div><div class=tx style="top:760px"><h1 style="font-size:112px">Fez tudo e ele<br><span class=y>ainda trava?</span></h1><p style="margin:22px 0 34px">Pode ser peça. A gente monta, faz upgrade e envia para todo o Brasil.</p><div class=b>Manda ORÇAMENTO no Direct</div></div>'),
's1':(1920,story('rosa','<h1 style="font-size:104px">Qual upgrade sai<br><span class=y>primeiro em 2027?</span></h1><span class=o>Placa de vídeo</span><span class=o>Processador</span><span class=o>Mais memória RAM</span><p class=c style="margin-top:28px">Comenta aqui embaixo</p>')),
's2':(1920,story('mesa','<h1 style="font-size:112px"><span class=y>5 coisas de graça</span><br>pro seu PC começar<br><span class=c>2027 voando</span></h1><p style="margin-top:34px">Post novo no perfil. Dá pra fazer tudo no feriado.</p>')),
's3':(1920,story('roxo','<h1 style="font-size:190px"><span class=y>Feliz 2027!</span></h1><p style="margin-top:26px;font-size:50px">Mais FPS, menos tela azul e o PC dos seus sonhos na mesa.</p><p class=c style="margin-top:34px">Sonhou com ele? Manda ORÇAMENTO no Direct.</p>')),
}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); 
    for k,(h,x) in S.items():
        f=D+k+'.html'; open(f,'w').write(f'<meta charset=utf8><style>{CSS}body{{height:{h}px}}</style>'+x)
        g=b.new_page(viewport={'width':1080,'height':h}); g.goto('file://'+f); g.wait_for_timeout(300); g.screenshot(path=D+k+'.jpg',type='jpeg',quality=93); g.close(); os.remove(f)
    b.close()
a=Image.new('RGB',(7*400,500)); 
for i in range(7): a.paste(Image.open(D+f'c{i+1}.jpg').resize((400,500)),(i*400,0))
a.crop((0,0,1600,500)).save('/home/claude/w/j1.jpg')
c=Image.new('RGB',(1200+3*400,711)); c.paste(a.crop((1600,0,2800,500)),(0,0))
for i in range(3): c.paste(Image.open(D+f's{i+1}.jpg').resize((400,711)),(1200+i*400,0))
c.save('/home/claude/w/j2.jpg')
