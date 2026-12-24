"""Fotos do ChatGPT com vida: camera, chuva, faiscas, luzinhas piscando, luz acendendo. Reels de Natal MOVE e Metalize."""
import cv2,numpy as np,subprocess,sys,math,random
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
sm=lambda t:(lambda x:x*x*(3-2*x))(max(0,min(1,t)))
def load(n,s=1.16):
    im=cv2.imread(f'img/{n}.jpg');k=max(W/im.shape[1],H/im.shape[0])*s
    im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(im,(0,0),2.2);return cv2.addWeighted(im,1.35,b,-.35,0)
def view(im,z,px=.5,py=.5):
    h,w=im.shape[:2];cw,ch=W/z,H/z;k=min(1,w/cw,h/ch);cw*=k;ch*=k;x=(w-cw)*px;y=(h-ch)*py
    M=np.float32([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR),M
def pt(M,im,p):return (M[0,0]*p[0]*im.shape[1]+M[0,2],M[1,1]*p[1]*im.shape[0]+M[1,2])
def scale(im,a):return cv2.convertScaleAbs(im,alpha=a)
def glow(im,k):
    q=cv2.resize(im,(W//4,H//4));m=cv2.inRange(cv2.cvtColor(q,cv2.COLOR_BGR2HSV),(8,60,190),(40,255,255));q=cv2.bitwise_and(q,q,mask=m);q=cv2.GaussianBlur(q,(0,0),9);return cv2.add(im,scale(cv2.resize(q,(W,H)),k))
def twinkle(im,t,seed=1):
    """luzinhas quentes piscam em grupos"""
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);m=cv2.inRange(hsv,(8,60,190),(38,255,255));g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);th=cv2.subtract(g,cv2.blur(g,(31,31)));m=cv2.bitwise_and(m,cv2.inRange(th,38,255));m=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)),(0,0),3)
    r=np.random.RandomState(seed);ph=cv2.resize(r.rand(48,27).astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST)
    w=(np.sin((t*1.1+ph)*2*np.pi)*.5+.5);k=cv2.multiply(m.astype(np.float32),w.astype(np.float32),scale=1/255)
    k3=cv2.merge([k,k,k]);d=cv2.multiply(im.astype(np.float32),k3,scale=.55);return cv2.subtract(im,cv2.convertScaleAbs(d))
drops=[(random.Random(i).random()*1500-200,random.Random(i+999).random()*H,1500+random.Random(i+5).random()*900,30+random.Random(i+7).random()*60) for i in range(260)]
def rain(im,t,mask=None,a=.42):
    o=np.zeros_like(im)
    for x,y,v,l in drops:
        yy=(y+t*v)%(H+200)-100;xx=x-yy*.06;cv2.line(o,(int(xx),int(yy)),(int(xx-l*.06),int(yy+l)),(210,200,190),2 if v>2000 else 1,cv2.LINE_AA)
    if mask is not None:o=cv2.bitwise_and(o,o,mask=mask)
    return cv2.add(im,scale(o,a))
def sparks(im,t,c,n=70):
    o=np.zeros_like(im)
    for i in range(n):
        r=random.Random(i);life=.35+r.random()*.6;p=((t+r.random()*life)%life);k=int((t+r.random())/life);r=random.Random(i*31+k);a=-math.pi/2+(r.random()-.5)*3.6;v=250+r.random()*650
        f=lambda q:(int(c[0]+math.cos(a)*v*q),int(c[1]+math.sin(a)*v*q+900*q*q));b=1-p/life;cv2.line(o,f(p),f(max(0,p-.03)),(int(90*b),int(180*b),int(255*b)),3,cv2.LINE_AA)
    fl=.75+.25*math.sin(t*71)*math.sin(t*47);g=np.zeros((H//8,W//8,3),np.uint8);cv2.circle(g,(int(c[0]/8),int(c[1]/8)),int(20+8*fl),(255,215,190),-1);g=cv2.resize(cv2.GaussianBlur(g,(0,0),14),(W,H))
    return cv2.add(cv2.add(im,o),scale(g,.8*fl))
F=lambda p,s:ImageFont.truetype(p,s)
INB='/usr/share/fonts/opentype/inter/Inter-Bold.otf';INM='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
def layer(fn):
    L=Image.new('RGBA',(W,H),(0,0,0,0));fn(ImageDraw.Draw(L),L);return L
def over(im,L,a=1,dy=0,shadow=True):
    A=np.asarray(L);x0,y0,x1,y1=L.getbbox() or (0,0,1,1);p=40;x0,y0,x1,y1=max(0,x0-p),max(0,y0-p),min(W,x1+p),min(H,y1+p)
    R=A[y0:y1,x0:x1];al=R[...,3].astype(np.float32)/255*a;Y0=int(y0+dy);Y1=Y0+y1-y0
    if Y0<0 or Y1>H:return im
    reg=im[Y0:Y1,x0:x1].astype(np.float32)
    if shadow:
        s=np.clip(cv2.GaussianBlur(al,(0,0),11)*1.5,0,.8);reg*=(1-s)[...,None]
    reg=reg*(1-al[...,None])+R[...,2::-1].astype(np.float32)*al[...,None];im[Y0:Y1,x0:x1]=reg.astype(np.uint8);return im
def grad(top,bot):
    y=np.linspace(0,1,H);a=1-top*np.clip(1-y/.42,0,1)**1.2-bot*np.clip((y-.5)/.5,0,1)**1.2;return cv2.merge([np.repeat(np.clip(a,0,1)[:,None].astype(np.float32),W,1)]*3)
class Out:
    def __init__(s,p):s.p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    def w(s,f):s.p.stdin.write(f.tobytes())
    def end(s):s.p.stdin.close();s.p.wait()
