from PIL import Image, ImageOps
import os, json
from playwright.sync_api import sync_playwright
B='/tmp/claude-tool-results/46ee460f-85c5-5238-8972-a6f3c8294f56/mcp-remote-browser-blob-'
W='/home/claude/w/d/'; os.makedirs(W,exist_ok=True)
W='/home/claude/w/d2/'; os.makedirs(W,exist_ok=True)
from PIL import ImageFilter
SALA=max((p for p in __import__('glob').glob(B+'*.jpg') if Image.open(p).size==(1200,992)),key=os.path.getmtime)
P={'fach':'1798885299802-t7hf9t-3e8ba9b0','entr':'1798885299803-zet83b-5e2f1c74','jard':'1798885299803-rbyeaw-b3500b0f','pisc':'1798885299802-3s3hup-4c2e11b9','noite':'1798885299803-szunl3-ff690009','coz':'1798885304349-ps7648-23691f31','bomdia':'1798885330702-lqi8fs-0e3863f7','cort':'1798885304349-1k65uw-7f06114b','ar':'1798885304350-174qpf-128e20a6','agua':'1798885304350-80ecot-975c146c','rgb':'1798885330703-hspw78-399c01ec','gado':'1798885308338-ga0w9o-4863fffe','viga':'1798885308340-u72ikc-cdcbc746','telha':'1798885308339-v58vxf-99bded65','trena':'1798885308340-eu7w0o-dadc0a53'}
def bl(im,*bx):
    for b in bx: im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(9)),b[:2])
    return im
for n,v in P.items():
    im=Image.open(B+v+'.jpg').convert('RGB').crop((60,0,1140,992))
    if n=='agua': im=bl(im,(0,440,200,660))
    if n=='rgb': im=bl(im,(770,360,830,560))
    if n=='viga': im=bl(im,(445,390,510,432),(515,497,555,522))
    if n=='noite': im=im.crop((170,0,1080,836))
    im.save(W+n+'.jpg',quality=94)
Image.open(SALA).convert('RGB').crop((60,0,1140,992)).save(W+'sala.jpg',quality=94)
m=ImageOps.exif_transpose(Image.open('/home/claude/wt_jpc/jpc/biblioteca/reais/20260530_113330.jpg')).convert('RGB'); m.crop((0,230,1080,1180)).save(W+'macro.jpg',quality=94)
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
M='/home/claude/harmony-/fila/2027-01-02/'; Q='/home/claude/wt_jpc/jpc/posts/2027-01-02-ar-ou-agua/'
def duelo(h):
    t=150 if h==1350 else 330; y=330 if h==1350 else 560; a=430 if h==1350 else 500
    b=lambda f,yy,tx,c,pos:f'<div style="position:absolute;left:0;top:{yy}px;width:1080px;height:{a}px;background:url({W}{f}.jpg) {pos}/cover"></div><div style="position:absolute;left:0;top:{yy+a-110}px;background:{c};color:#07040f;font:76px A;padding:8px 34px 12px 70px">{tx}</div>'
    return CJ,f'<div class=at style="top:{50 if h==1350 else 220}px">@harmony_computer</div><div class=t style="top:{t-40}px"><h1 style="font-size:150px">Ar ou <span class=c>água?</span></h1></div>'+b('ar',y,'AIR COOLER','#ffe14f','50% 40%')+b('agua',y+a+20,'WATER COOLER','#22d3ee','50% 22%')+(f'<div class=t style="top:{y+2*a+60}px"><p class=c style="margin:0">Vota no post novo do perfil</p></div>' if h==1920 else f'<div class=t style="top:{y+2*a+42}px"><p style="margin:0;font-size:42px">Comenta: time AR ou time ÁGUA</p></div>'),h
S={M+'story_09h_1':mv('bomdia','Sábado','A cortina abre<br>sem você levantar.','Na hora que você escolher, no toque ou por voz.',1920),
M+'feed':mv('coz','Som na cozinha','A música vem do teto.','Caixa embutida no forro, bancada livre.',1350),
M+'story_feed':mv('coz','Post novo','Som na cozinha,<br>bancada livre.','A caixa some no forro. Veja no perfil.',1920),
M+'story_15h_1':mv('cort','Responde aqui','Cortina: no braço<br>ou no toque?','Conta como é na sua casa hoje.',1920),
M+'carrossel_1':mv('fach','Luz externa','A fachada também<br>tem cena.','4 momentos da noite, sem apertar interruptor.',1350),
M+'carrossel_2':mv('entr','1. Chegada','A entrada acende<br>quando você chega.','O sensor percebe e a luz recebe.',1350),
M+'carrossel_3':mv('jard','2. Anoiteceu','O jardim segue<br>o pôr do sol.','Liga na hora certa o ano inteiro.',1350),
M+'carrossel_4':mv('pisc','3. Visita','Piscina e varanda<br>numa cena só.','Um toque ajusta a área externa toda.',1350),
M+'carrossel_5':mv('noite','4. Madrugada','Fica só<br>o essencial.','O resto apaga sozinho no horário.',1350),
M+'story_carrossel':mv('fach','Post novo','A fachada também<br>tem cena.','4 momentos da noite. Veja no perfil.',1920),
M+'story_21h_1':mv('sala','Sábado à noite','Luz baixa,<br>som no ponto.','A sala entra no clima com um toque.',1920),
Q+'feed':duelo(1350),Q+'s1':duelo(1920),
Q+'s2':jp('macro',260,900,'<h1 style="font-size:104px">Visto bem de perto<br><span class=y>O que é isto?</span></h1><p>Foto real da nossa bancada.</p><p class=c>Manda teu palpite</p>',1090,1920),
Q+'s3':jp('rgb',260,900,'<h1 style="font-size:104px">RGB dá mais FPS?</h1><span class=o>Claro que sim</span><span class=o>Não, mas fica lindo</span><p class=c>Responde aqui</p>',1120,1920)}
os.makedirs(M,exist_ok=True); os.makedirs(Q,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for o,(c,x,h) in S.items():
        f=W+'t.html'; open(f,'w').write(f'<meta charset=utf8><style>{c}body{{height:{h}px}}</style>{x}'); g=b.new_page(viewport={'width':1080,'height':h}); g.goto('file://'+f); g.wait_for_timeout(300); g.screenshot(path=o+'.jpg',type='jpeg',quality=93); g.close()
    b.close()
s=Image.new('RGB',(8*245,2*440)); 
for i,o in enumerate(S): im=Image.open(o+'.jpg'); s.paste(im.resize((240,int(240*im.height/1080))),((i%8)*245,(i//8)*440))
s.save('/home/claude/w/d3.jpg')
