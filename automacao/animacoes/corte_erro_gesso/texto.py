import numpy as np,cv2,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
F='/home/claude/w/kit_instagram/fontes/Inter-';W,H=1080,1920;FPS=30;NF=645
B=(255,255,255)
AM=(255,176,60);VD=(70,240,165);AZ=(96,170,255);RX=(205,130,255);VM=(255,72,62)
C=[(0,1.95,['Esse erro só aparece','DEPOIS DO GESSO'],AM,None),
(2.05,3.4,['Primeiro passa a','ENERGIA'],AM,None),
(3.5,4.75,['Aí jogam o som no','MESMO CAMINHO'],VM,None),
(4.85,6.75,['Resultado:','CHIADO NA CAIXA'],VM,None),
(6.9,9.5,['O certo: um cano','SÓ PARA O SOM'],VD,None),
(9.7,12.3,['Rede por cabo:','WI-FI NA CASA TODA'],AZ,None),
(12.5,13.75,['E um cano para a','AUTOMAÇÃO'],RX,None),
(13.9,15.85,['Um toque:','LUZ, CORTINA E SOM'],VD,None),
(16.05,18.35,['Fechou a parede?','AGORA, SÓ QUEBRANDO'],AM,None),
(18.5,21.5,['Manda pra quem','ESTÁ CONSTRUINDO'],VD,'logo')]
logo=Image.open('/home/claude/w/automacao/assets/logo_claro.png');logo=logo.crop(logo.getbbox());logo=logo.resize((400,int(400*logo.height/logo.width)),Image.LANCZOS)
def cart(l,cor,ex):
    L=Image.new('RGBA',(W,H));d=ImageDraw.Draw(L);y=1275
    f1=ImageFont.truetype(F+'Bold.otf',60);s=112
    while ImageFont.truetype(F+'Black.otf',s).getlength(l[1])>930:s-=2
    f2=ImageFont.truetype(F+'Black.otf',s)
    for tx,f,c,yy in((l[0],f1,B,y),(l[1],f2,cor,y+78)):d.text((W/2,yy),tx,font=f,fill=c+(255,),anchor='ma',stroke_width=7,stroke_fill=(6,10,10,255))
    if ex:L.alpha_composite(logo,((W-400)//2,115))
    a=np.array(L).astype(np.uint8);return a
CA=[cart(c[2],c[3],c[4]) for c in C]
g=np.zeros((H,W),np.float32);yy=np.arange(H);g[:]=(np.exp(-((yy-1385)/190.)**2)*.5)[:,None]
def compor(fr,t):
    for (a,b,_,_,ex),L in zip(C,CA):
        if a<=t<b:
            k=1 if a==0 else min(1,(t-a)/.16);o=k*min(1,(b-t)/.1 if b<21.5 else 1)
            sc=1+.12*(1-k)**2;M=cv2.getRotationMatrix2D((540,1385),0,sc);X=cv2.warpAffine(L,M,(W,H)) if sc>1.001 else L
            al=X[...,3].astype(np.float32)/255*o;e=1-g*o
            if ex:e=e*(1-np.exp(-((yy-170)/110.)**2)[:,None]*.35*o).astype(np.float32)
            ys=slice(0,1800);q=fr[ys].astype(np.float32)*e[ys][...,None];A=al[ys][...,None];fr[ys]=(q*(1-A)+X[ys][...,:3]*A).astype(np.uint8)
    return fr
if __name__=='__main__':
    c=cv2.cvtColor(cv2.imread('fr/0131.jpg'),cv2.COLOR_BGR2RGB);cv2.imwrite('capa.jpg',cv2.cvtColor(compor(cv2.resize(c,(W,H),interpolation=cv2.INTER_LANCZOS4),.5),cv2.COLOR_RGB2BGR),[1,95])
    if sys.argv[1]=='p':
        o=[]
        for q in sys.argv[2:]:
            q=int(q);i=cv2.cvtColor(cv2.imread(f'fr/{q:04d}.jpg' if __import__('os').path.exists(f'fr/{q:04d}.jpg') else f't2/{q:04d}.jpg'),cv2.COLOR_BGR2RGB);i=cv2.resize(i,(W,H),interpolation=cv2.INTER_LANCZOS4);o.append(cv2.resize(compor(i,(q-1)/30),(432,768),interpolation=cv2.INTER_AREA))
        cv2.imwrite('p.jpg',cv2.cvtColor(np.hstack(o),cv2.COLOR_RGB2BGR))
    else:
        i=subprocess.Popen('ffmpeg -v error -i base.mp4 -f rawvideo -pix_fmt rgb24 -'.split(),stdout=subprocess.PIPE)
        o=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -i a.wav -t 21.5 -vf scale=out_color_matrix=bt709:out_range=tv -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 48000 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart reel.mp4'.split(),stdin=subprocess.PIPE)
        ul=None
        for n in range(NF):
            b=i.stdout.read(W*H*3)
            if len(b)==W*H*3:ul=b
            fr=np.frombuffer(ul,np.uint8).reshape(H,W,3).copy();r=cv2.imread(f'fr2/{n+1:04d}.jpg')
            if r is not None:
                r=cv2.resize(cv2.cvtColor(r,cv2.COLOR_BGR2RGB),(W,H),interpolation=cv2.INTER_LANCZOS4);fr=cv2.addWeighted(r,1.5,cv2.GaussianBlur(r,(5,5),0),-.5,0)
            o.stdin.write(compor(fr,n/30).tobytes())
        o.stdin.close();o.wait()
