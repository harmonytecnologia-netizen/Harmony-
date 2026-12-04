"""Reel OBRA REAL: som ambiente no posto/conveniência em Balneário Camboriú (posto/20260409_200812 e 200854).
Sem voz de IA e sem música de biblioteca: o som é o ÁUDIO REAL da obra."""
import subprocess, os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
R=os.path.abspath(os.path.dirname(__file__)+'/../../..')
SRCDIR=sys.argv[1]; OUT=sys.argv[2]
F=R+'/kit_instagram/fontes/'; W,H=1080,1920
V={'a':f'{SRCDIR}/20260409_200812.mp4','b':f'{SRCDIR}/20260409_200854.mp4'}
segs=[('a',0.3,1.8,1.0),('a',2.0,3.5,1.06),('a',4.0,5.5,1.0),('a',5.8,7.3,1.08),('a',7.5,9.0,1.0),
      ('b',0.0,1.6,1.06),('b',2.0,3.6,1.0),('a',13.2,14.8,1.08),('a',15.2,17.3,1.0)]
dur=[b-a for _,a,b,_ in segs]; T=np.cumsum([0]+dur)
cards=[(0.0,T[2],['Música do posto','até a bomba?'],'ÁUDIO REAL DA OBRA'),
 (T[2],T[4],['Som ambiente','da conveniência…'],'POSTO EM BALNEÁRIO CAMBORIÚ'),
 (T[4],T[6],['…até a pista,','no volume certo.'],None),
 (T[6],T[8],['Sem caixinha','improvisada.'],'PROJETO MOVE'),
 (T[8],T[9],['Comenta:','SIM ou NÃO?'],'MÚSICA NO POSTO')]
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
      '-af',f'aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={b-a-0.05:.2f}:d=0.05','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','pcm_s16le',o.replace('.mp4','.mov')],check=True)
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
