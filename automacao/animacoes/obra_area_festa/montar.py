"""Reel OBRA REAL: área de lazer com piscina e cena Festa (clientes/VID-20250228-WA0200 e WA0202).
Sem voz de IA e sem música de biblioteca: o som é o ÁUDIO REAL da obra."""
import subprocess, os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
R=os.path.abspath(os.path.dirname(__file__)+'/../../..')
SRCDIR=sys.argv[1]; OUT=sys.argv[2]
F=R+'/kit_instagram/fontes/'; W,H=1080,1920
V={'p':f'{SRCDIR}/VID-20250228-WA0200.mp4','f':f'{SRCDIR}/VID-20250228-WA0202.mp4'}
segs=[('p',0.0,2.0,1.0),('f',0.0,1.6,1.06),('f',3.5,5.1,1.0),('f',6.2,7.8,1.08),('f',12.5,14.0,1.0),
      ('f',18.0,19.6,1.06),('p',4.5,6.2,1.0),('p',7.0,8.7,1.08),('p',11.0,13.0,1.0)]
dur=[b-a for _,a,b,_ in segs]; T=np.cumsum([0]+dur)
cards=[(0.0,T[1],['Sua área de lazer','vira balada?'],'ÁUDIO REAL DA OBRA'),
 (T[1],T[3],['Luz de festa','e som juntos.'],'PROJETO MOVE'),
 (T[3],T[6],['Até o telão','entra no clima.'],None),
 (T[6],T[8],['Até a piscina','entra na cena.'],None),
 (T[8],T[9],['Comenta:','SIM ou NÃO?'],'FESTA EM CASA')]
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
    vf=f"scale={int(W*z)}:{int(H*z)}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},eq=contrast=1.06:saturation=1.12,unsharp=5:5:0.7,fps=30,setsar=1"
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
L=float(T[-1])+3.6
TF=R+'/automacao/assets/tela_final.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i','corpo.mov','-i',TF,
 '-filter_complex',"[0:v]fps=30,setsar=1[a];[1:v]scale=1080:1920,fps=30,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];"
 f"[0:a]highpass=f=35,afade=t=in:d=0.1,afade=t=out:st={float(T[-1])-0.6:.2f}:d=1.6,apad=pad_dur=3.6,loudnorm=I=-14:TP=-1.5:LRA=11[au]",
 '-map','[v]','-map','[au]','-t',f'{L:.2f}','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',OUT],check=True)
print('ok',OUT,'dur',L)
