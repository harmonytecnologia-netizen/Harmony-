"""Reel OBRA REAL: home theater em Bombinhas (cliente mariscal) — rack com fios → cabos ligados → teste caixa por caixa → pronto.
Vídeos: VID_20250731_162050, VID_20250731_162134 (só mãos), VID_20250801_160226 (sem pessoa, sem logo).
Sem voz de IA. Música real (YouTube Audio Library) + áudio real da obra baixinho por baixo.
uso: python3 montar.py PASTA_cliente_mariscal MUSICA.mp3 saida.mp4"""
import subprocess, os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
R=os.path.abspath(os.path.dirname(__file__)+'/../../..')
SRCDIR,MUS,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
F=R+'/kit_instagram/fontes/'; W,H=1080,1920
V={'a':f'{SRCDIR}/VID_20250731_162050.mp4','b':f'{SRCDIR}/VID_20250731_162134.mp4','c':f'{SRCDIR}/VID_20250801_160226.mp4'}
# (video, inicio, fim, zoom, desloc_y)  desloc_y: 0=centro
segs=[('a',3.0,5.0,1.0,0),('a',10.0,11.8,1.12,0),('b',21.5,23.1,1.0,0),('b',23.1,24.6,1.15,0),('a',16.0,17.7,1.25,0),
      ('c',5.6,7.3,1.0,0),('c',0.2,2.2,1.0,0),('c',2.2,2.4,1.06,1.8)]  # último: congela o quadro final (sem pessoa) por 1,8 s
dur=[b-a+h for _,a,b,_,h in segs]; T=np.cumsum([0]+dur)
cards=[(0.0,T[2],['Quanto fio cabe','atrás de um cinema?'],'OBRA REAL · BOMBINHAS'),
 (T[2],T[5],['Cada caixa,','um cabo marcado.'],'LIGAÇÃO NO RECEIVER'),
 (T[5],T[6],['Teste caixa','por caixa.'],'CONFIGURAÇÃO'),
 (T[6],T[7],['Tudo testado','antes da entrega.'],'PROJETO MOVE'),
 (T[7],T[8],['Comenta:','SIM ou NÃO?'],'SUA SALA ASSIM?')]
os.makedirs('ov',exist_ok=True)
fb=ImageFont.truetype(F+'Inter-Black.otf',92); fk=ImageFont.truetype(F+'Inter-Bold.otf',40)
for i,(a,b,ls,k) in enumerate(cards):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    y=470 if i==0 else 1240
    if k:
        tw=d.textlength(k,font=fk); d.rounded_rectangle([(W-tw)/2-26,y-90,(W+tw)/2+26,y-20],18,fill=(84,223,174,255))
        d.text(((W-tw)/2,y-82),k,font=fk,fill=(13,27,23,255))
    for j,l in enumerate(ls):
        tw=d.textlength(l,font=fb); assert tw<W-80,l
        d.text(((W-tw)/2,y+j*112),l,font=fb,fill=(242,245,239,255),stroke_width=8,stroke_fill=(13,27,23,255))
    im.save(f'ov/c{i}.png')
parts=[]
for i,(v,a,b,z,h) in enumerate(segs):
    n=int((b-a+h)*30)
    zf=f"zoompan=z='{z}+0.04*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30"
    vf=f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase:flags=lanczos,crop={W*2}:{H*2},{zf},eq=contrast=1.06:saturation=1.10,unsharp=5:5:0.6,setsar=1"+(f',tpad=stop_mode=clone:stop_duration={h}' if h else '')
    o=f'seg{i}.mov'; parts.append(o)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a),'-to',str(b),'-i',V[v],'-vf',vf,
      '-af',f'aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{b-a+h:.3f},afade=t=in:d=0.04,afade=t=out:st={b-a+h-0.05:.2f}:d=0.05','-t',f'{b-a+h:.3f}','-c:v','libx264','-preset','veryfast','-crf','17','-c:a','pcm_s16le',o],check=True)
n=len(parts)
fc=''.join(f'[{i}:v][{i}:a]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]'
subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*sum([['-i',p] for p in parts],[]),'-filter_complex',fc,'-map','[v]','-map','[a]',
  '-c:v','libx264','-preset','veryfast','-crf','17','-c:a','pcm_s16le','base.mov'],check=True)
chain=[]; last='[0:v]'
for i,(a,b,_,_) in enumerate(cards):
    chain.append(f"{last}[{i+1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{i}]"); last=f'[o{i}]'
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','base.mov',*sum([['-i',f'ov/c{i}.png'] for i in range(len(cards))],[]),
  '-filter_complex',';'.join(chain),'-map',last,'-map','0:a','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','copy','corpo.mov'],check=True)
L=float(T[-1])+3.6
# trecho mais forte da música (janela de L s com maior energia, depois dos 10 s iniciais)
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',MUS,'-ac','1','-ar','8000','-f','s16le','mus.raw'],check=True)
x=np.fromfile('mus.raw',np.int16).astype(float); e=np.convolve(x**2,np.ones(8000),'valid')[::8000]
w=int(L); best=max(range(8,max(9,len(e)-w)),key=lambda s:e[s:s+w].sum()); ST=float(best)
TF=R+'/automacao/assets/tela_final.mp4'
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','corpo.mov','-i',TF,'-ss',str(ST),'-i',MUS,
 '-filter_complex',"[0:v]fps=30,setsar=1[a];[1:v]scale=1080:1920,fps=30,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];"
 f"[0:a]highpass=f=60,volume=0.35,apad=pad_dur=3.6[ob];"
 f"[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{L:.2f},afade=t=in:d=0.3,afade=t=out:st={L-1.8:.2f}:d=1.8[mu];"
 f"[mu][ob]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[au]",
 '-map','[v]','-map','[au]','-t',f'{L:.2f}','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',OUT],check=True)
print('ok',OUT,'dur',L,'musica_inicio',ST)
