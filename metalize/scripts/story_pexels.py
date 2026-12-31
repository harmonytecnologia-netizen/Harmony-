"""Stories/feed da Metalize com foto REAL do Pexels (PC desligado). Foto 1080x992 + painel preto com texto no padrão da marca.
Uso: python3 story_pexels.py cfg.json saida/   cfg: {"nome.jpg":{foto,titulo,texto,layout:topo|base,lista,cta,botao,feed}}"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
Y=(251,207,14); WH=(255,255,255); K=(11,12,13)
F=lambda n,s: ImageFont.truetype(R+'kit_instagram/fontes/Inter-'+n+'.otf',s)
logo=Image.open(R+'metalize/logo.png').convert('RGBA')
def wrap(t,f,mw,d):
    o,c=[],''
    for w in t.split():
        s=(c+' '+w).strip()
        if d.textlength(s,font=f)>mw and c: o.append(c); c=w
        else: c=s
    return o+[c]
def faz(c,out):
    H=1350 if c.get('feed') else 1920
    im=Image.new('RGB',(1080,H),K); ft=Image.open(c['foto']).convert('RGB'); ft=ft.crop((60,0,1140,992)) if ft.width==1200 else ft
    base=c.get('layout')=='base'; y0=H-992-(0 if c.get('feed') else 0) if base else 0
    m=Image.new('L',(1080,992),255); d=ImageDraw.Draw(m)
    for i in range(330): d.line([(0,i if base else 991-i),(1080,i if base else 991-i)],fill=int(255*i/330))
    if not base:
        for i in range(330): d.line([(0,i),(1080,i)],fill=int(130+125*i/330))
    im.paste(ft,(0,y0),m); d=ImageDraw.Draw(im)
    l=logo.resize((230,int(logo.height*230/logo.width))); im.paste(l,(425,60 if c.get('feed') else 150),l)
    y=(230 if c.get('feed') else 350) if base else (905 if c.get('feed') else 960)
    for ln in wrap(c['titulo'],F('Black',84),940,d): d.text((70,y),ln,font=F('Black',84),fill=Y); y+=96
    y+=16
    for ln in wrap(c['texto'],F('SemiBold',50),940,d): d.text((70,y),ln,font=F('SemiBold',50),fill=WH); y+=66
    y+=20
    for it in c.get('lista',[]): d.ellipse([74,y+20,92,y+38],fill=Y); d.text((114,y),it,font=F('SemiBold',50),fill=WH); y+=74
    if c.get('cta'): d.text((70,y+16),c['cta'],font=F('Bold',52),fill=Y); y+=90
    if c.get('botao'):
        d.rounded_rectangle([70,y+10,1010,y+140],64,fill=Y); d.text((540,y+75),c['botao'],font=F('Black',48),fill=K,anchor='mm'); d.text((540,y+190),'WhatsApp (66) 99632-0774',font=F('SemiBold',44),fill=WH,anchor='mm'); y+=220
    print(out,'fim do texto',y); im.save(out,quality=93)
if __name__=='__main__':
    for n,c in json.load(open(sys.argv[1])).items(): faz(c,os.path.join(sys.argv[2],n))
