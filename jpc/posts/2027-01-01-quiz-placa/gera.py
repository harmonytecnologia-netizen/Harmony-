from PIL import Image, ImageOps
import os, json
from playwright.sync_api import sync_playwright
B='/tmp/claude-tool-results/46ee460f-85c5-5238-8972-a6f3c8294f56/mcp-remote-browser-blob-'
W='/home/claude/w/d/'; os.makedirs(W,exist_ok=True)
P={'cine':'1798798944024-rnsdcu-0a5fd40c','piscina':'1798798944024-9d11bi-c11baed6','tv':'1798798944025-f5qgoa-b32e4de1','cortina':'1798798944025-s5r9tg-7e135e7d','forro':'1798798944025-zvbceg-c19b8c4a','neutro':'1798798932640-tglisu-8a488e18','casa':'1798798932640-cgif17-1e3d7c39','sala':'1798798932641-0ltoup-d3b458a6','quarto':'1798798932641-g6of20-58f1dfaf'}
for k,v in P.items(): Image.open(B+v+'.jpg').convert('RGB').crop((60,0,1140,992)).save(W+k+'.jpg',quality=94)
RJ='/home/claude/wt_jpc/jpc/biblioteca/reais/'
for k,f in {'placa':'20260526_120255','ryzen':'20260526_104832','ssd':'20260526_105318'}.items(): ImageOps.exif_transpose(Image.open(RJ+f+'.jpg')).convert('RGB').save(W+k+'.jpg',quality=94)
r=Image.open(W+'ryzen.jpg'); r.crop((0,int(r.height*.36),r.width,int(r.height*.36)+820)).save(W+'ryzen_c.jpg',quality=94)
from PIL import ImageFilter
c=Image.open(W+'ryzen_c.jpg'); bx=(290,640,770,820); c.paste(c.crop(bx).filter(ImageFilter.GaussianBlur(16)),bx[:2]); c.save(W+'ryzen_c.jpg',quality=94)
Image.open(W+'sala.jpg').crop((110,200,970,992)).save(W+'sala.jpg',quality=94)
H='file:///home/claude/harmony-/automacao/'; J='file:///home/claude/wt_jpc/jpc/fonts/'; KF='file:///home/claude/harmony-/kit_instagram/fontes/Inter-'
CM=f"""@font-face{{font-family:S;src:url({H}fonts/Playfair-400-normal.ttf)}}@font-face{{font-family:I;src:url({KF}Medium.otf)}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;background:#080a09;color:#f4f0e8;position:relative;overflow:hidden}}
.f{{position:absolute;left:0;top:0;width:1080px;height:992px;background-size:cover}}.f:after{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,10,9,.88) 0,rgba(8,10,9,.55) 20%,rgba(8,10,9,0) 38%,rgba(8,10,9,0) 55%,#080a09 100%)}}
.l{{position:absolute;left:50%;transform:translateX(-50%);width:190px}}.t{{position:absolute;left:86px;right:80px}}.k{{font:26px I;letter-spacing:7px;color:#6eebbe;text-transform:uppercase;margin-bottom:22px}}h1{{font:400 82px/1.14 S}}p{{font:36px/1.45 I;color:#cdc6ba;margin-top:24px}}.a{{position:absolute;left:0;right:0;text-align:center;font:24px I;letter-spacing:6px;color:#a8a090}}"""
def mv(ft,k,t,p,h): 
    top=930 if h==1350 else 1000
    return CM,f'<div class=f style="background-image:url({W}{ft}.jpg)"></div><img class=l style="top:{60 if h==1350 else 150}px" src="{H}assets/logo_claro.png"><div class=t style="top:{top}px"><div class=k>{k}</div><h1>{t}</h1><p>{p}</p></div>'+(f'<div class=a style="top:1560px">@move.s.a</div>' if h==1920 else ''),h
CJ=f"""@font-face{{font-family:A;src:url({J}Anton-Regular.ttf)}}@font-face{{font-family:P;src:url({J}Poppins-Bold.ttf)}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;background:#07040f;color:#fff;position:relative;overflow:hidden;font-family:P}}
.f{{position:absolute;left:0;width:1080px;background-size:cover;background-position:center}}.at{{position:absolute;left:70px;font:34px P;text-shadow:0 2px 10px #000}}h1{{font:400 110px/1.12 A;text-transform:uppercase}}.y{{color:#ffe14f}}.c{{color:#22d3ee}}p{{font:45px/1.4 P;margin-top:22px}}.t{{position:absolute;left:70px;right:70px}}.o{{display:block;border:4px solid #8b5cff;border-radius:22px;padding:22px 34px;font:44px P;margin-top:20px}}"""
def jp(ft,y,fh,html,ty,h): return CJ,f'<div class=f style="top:{y}px;height:{fh}px;background-image:linear-gradient(180deg,#07040f 0,rgba(7,4,15,0) 18%,rgba(7,4,15,0) 82%,#07040f 100%),url({W}{ft}.jpg)"></div><div class=at style="top:{50 if h==1350 else 200}px">@harmony_computer</div><div class=t style="top:{ty}px">{html}</div>',h
M='/home/claude/harmony-/fila/2027-01-01/'; Q='/home/claude/wt_jpc/jpc/posts/2027-01-01-quiz-placa/'
S={M+'story_09h_1':mv('casa','Feliz 2027','Que a sua casa<br>te receba melhor.','Luz, som e clima prontos quando você chega.',1920),
M+'feed':mv('cine','Cinema em casa','Feriado sem sair do sofá.','Um toque: cortina fecha, luz baixa, filme começa.',1350),
M+'story_feed':mv('cine','Post novo','Feriado sem sair<br>do sofá.','Um toque e a sala vira cinema. Veja no perfil.',1920),
M+'story_15h_1':mv('sala','Pergunta','Qual ambiente muda primeiro em 2027?','Sala, suíte ou área externa? Comenta aqui embaixo.',1920),
M+'carrossel_1':mv('piscina','Projeto 2027','Vai construir?<br>4 pontos antes do gesso.','Arrasta e salva para mostrar na obra.',1350),
M+'carrossel_2':mv('forro','1. Som','O cabo passa antes<br>do forro fechar.','Depois do gesso pronto, só quebrando.',1350),
M+'carrossel_3':mv('tv','2. TV','Ponto e eletroduto<br>atrás do painel.','Tela limpa, sem fio descendo pela parede.',1350),
M+'carrossel_4':mv('neutro','3. Interruptor','Peça o fio neutro<br>na caixa.','Boa parte dos interruptores inteligentes precisa dele.',1350),
M+'carrossel_5':mv('cortina','4. Cortina','Deixe um ponto de<br>energia no cortineiro.','A cortina motorizada nasce no projeto.',1350),
M+'story_carrossel':mv('piscina','Projeto 2027','4 pontos antes<br>do gesso.','Vai construir este ano? Veja no perfil.',1920),
M+'story_21h_1':mv('quarto','Cena Boa noite','Um toque e a casa<br>inteira dorme.','Luzes apagam e as cortinas fecham.',1920),
Q+'feed':jp('placa',300,1050,'<h1>O que falta aqui<br><span class=y>pra virar um PC?</span></h1>',100,1350),
Q+'s1':jp('placa',560,1050,'<h1 style="font-size:112px">O que falta aqui<br><span class=y>pra virar um PC?</span></h1><p class=c>Responde no post novo do perfil</p>',270,1920),
Q+'s2':jp('ryzen_c',260,820,'<h1 style="font-size:100px">Ryzen 3 5300<span class=y>G</span><br>Pra que serve o G?</h1><span class=o>Vídeo integrado</span><span class=o>É a geração</span><span class=o>Só enfeite</span><p class=c>Comenta aqui embaixo</p>',1040,1920),
Q+'s3':jp('ssd',260,900,'<h1 style="font-size:104px">Seu PC ainda<br><span class=y>liga pelo HD?</span></h1><p>O SSD é o upgrade que mais se sente no dia a dia.</p><p class=c>Manda ORÇAMENTO no Direct</p>',1090,1920)}
os.makedirs(M,exist_ok=True); os.makedirs(Q,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for o,(c,x,h) in S.items():
        f=W+'t.html'; open(f,'w').write(f'<meta charset=utf8><style>{c}body{{height:{h}px}}</style>{x}'); g=b.new_page(viewport={'width':1080,'height':h}); g.goto('file://'+f); g.wait_for_timeout(300); g.screenshot(path=o+'.jpg',type='jpeg',quality=93); g.close()
    b.close()
s=Image.new('RGB',(8*245,2*440)); 
for i,o in enumerate(S): im=Image.open(o+'.jpg'); s.paste(im.resize((240,int(240*im.height/1080))),((i%8)*245,(i//8)*440))
s.save('/home/claude/w/d1.jpg')
