"""Reel OBRA REAL antes × depois: boliche/game center em Itapema (pasta "boliche itapema", vídeos de 23 e 27/11/2026).
Sem voz de IA. Texto grande + áudio real do lugar por baixo + música real (Its Been Sold — Chris von Sneidern)."""
import subprocess, os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
R=os.path.abspath(os.path.dirname(__file__)+'/../../..')
SRCDIR=sys.argv[1]; OUT=sys.argv[2]
V={k:f'{SRCDIR}/{n}' for k,n in {'v3':'WhatsApp Video 2026-11-23 at 19.49.44.mp4','v5':'WhatsApp Video 2026-11-23 at 19.52.37.mp4',
   'v7':'WhatsApp Video 2026-11-27 at 22.45.40 (1).mp4'}.items()}
MUS=R+'/automacao/musicas/Its Been Sold - Chris von Sneidern.mp3'
F=R+'/kit_instagram/fontes/'; W,H=1080,1920
# (vídeo, início, fim, zoom)
segs=[('v5',0.2,1.8,1.06),   # teto de LED + fliperama (gancho)
      ('v3',0.0,1.7,1.0),('v3',6.0,7.8,1.08),   # ANTES: salão cru, forro aberto
      ('v7',19.0,20.8,1.0),  # forro aberto, cabos
      ('v7',25.2,27.0,1.0),  # entrada → revelação
      ('v7',29.0,30.8,1.08),('v7',39.0,40.8,1.0),
      ('v5',9.2,11.0,1.06),  # pistas
      ('v5',2.0,3.4,1.12),   # caixa no forro
      ('v7',67.0,69.6,1.0)]  # lounge com LED
dur=[b-a for _,a,b,_ in segs]; T=np.cumsum([0]+dur)
cards=[ # (ini, fim, linhas, selo)
 (0.0,T[1],['Isso aqui era','um salão vazio.'],'ITAPEMA · SC'),
 (T[1],T[4],['Laje crua.','Forro aberto.'],'ANTES'),
 (T[4],T[7],['Som, luz e','telas no projeto.'],'DEPOIS'),
 (T[7],T[8],['Pistas prontas','pra noite.'],None),
 (T[8],T[9],['Achou as','caixas de som?'],'NO FORRO'),
 (T[9],T[10],['Comenta: você','jogaria aqui? 🎳'.replace(' 🎳','')],'BOLICHE EM ITAPEMA'),
]
os.makedirs('ov',exist_ok=True)
fb=ImageFont.truetype(F+'Inter-Black.otf',96); fk=ImageFont.truetype(F+'Inter-Bold.otf',40)
for i,(a,b,ls,k) in enumerate(cards):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    y=520 if i==0 else 1200
    if k:
        tw=d.textlength(k,font=fk); d.rounded_rectangle([(W-tw)/2-26,y-90,(W+tw)/2+26,y-20],18,fill=(84,223,174,255))
        d.text(((W-tw)/2,y-82),k,font=fk,fill=(13,27,23,255))
    for j,l in enumerate(ls):
        tw=d.textlength(l,font=fb); assert tw<W-80,l
        d.text(((W-tw)/2,y+j*116),l,font=fb,fill=(242,245,239,255),stroke_width=8,stroke_fill=(13,27,23,255))
    im.save(f'ov/c{i}.png')
parts=[]
for i,(v,a,b,z) in enumerate(segs):
    vf=f"scale={int(W*z)}:-2:flags=lanczos,crop={W}:{H},eq=contrast=1.06:saturation=1.12,unsharp=5:5:0.7,fps=30,setsar=1"
    o=f'seg{i}.mp4'; parts.append(o)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-to',str(b),'-i',V[v],'-vf',vf,
      '-af','aresample=48000,aformat=channel_layouts=stereo','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','pcm_s16le',o.replace('.mp4','.mov')],check=True)
    parts[-1]=o.replace('.mp4','.mov')
n=len(parts)
fc=''.join(f'[{i}:v][{i}:a]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]'
subprocess.run(['ffmpeg','-v','error','-y',*sum([['-i',p] for p in parts],[]),'-filter_complex',fc,'-map','[v]','-map','[a]',
  '-c:v','libx264','-preset','veryfast','-crf','17','-c:a','pcm_s16le','base.mov'],check=True)
chain=[]; last='[0:v]'
for i,(a,b,_,_) in enumerate(cards):
    chain.append(f"{last}[{i+1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{i}]"); last=f'[o{i}]'
subprocess.run(['ffmpeg','-v','error','-y','-i','base.mov',*sum([['-i',f'ov/c{i}.png'] for i in range(len(cards))],[]),
  '-filter_complex',';'.join(chain),'-map',last,'-map','0:a','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','copy','corpo.mov'],check=True)
# trecho mais forte da música (janela de corpo+tela final)
L=float(T[-1])+3.6
raw=subprocess.run(['ffmpeg','-v','error','-i',MUS,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(float); e=np.sqrt(np.convolve(x**2,np.ones(8000)/8000,'valid')[::8000])
win=int(L); best=max(range(10,len(e)-win-10),key=lambda s:e[s:s+win].mean())
TF=R+'/automacao/assets/tela_final.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i','corpo.mov','-i',TF,'-ss',str(best),'-t',str(L),'-i',MUS,
 '-filter_complex',"[0:v]fps=30,setsar=1[a];[1:v]scale=1080:1920,fps=30,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];"
 f"[0:a]highpass=f=60,volume=0.45,apad=pad_dur=3.6[amb];[2:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.3,afade=t=out:st={L-1.5:.2f}:d=1.5[mu];"
 "[mu][amb]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[au]",
 '-map','[v]','-map','[au]','-t',f'{L:.2f}','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',OUT],check=True)
print('ok',OUT,'dur',L,'musica a partir de',best,'s')
