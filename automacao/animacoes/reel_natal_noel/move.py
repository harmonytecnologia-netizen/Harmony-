from vivo import *
R='/home/claude/harmony-/automacao/';SER=R+'fonts/Playfair-500-normal.ttf';MINT=(84,223,174);CR=(246,242,234)
LG=Image.open(R+'assets/logo_claro.png').convert('RGBA');LG=LG.crop(LG.getchannel('A').getbbox())
G=grad(.25,.8);I={n:load(n) for n in ['camera','porta','luzes','cinema','fachada']}
D=[3.0,2.6,3.0,3.0,2.7,3.4];T=[sum(D[:i]) for i in range(7)]
def tx(k,ls,fs=112):
    def f(d,L):
        y=1470-len(ls)*(fs+12);d.text((84,y-66),k,font=F(INB,36),fill=MINT)
        for l in ls:d.text((82,y),l,font=F(SER,fs),fill=CR);y+=fs+12
    return layer(f)
TX=[tx('CÂMERA NO CELULAR',['23h58. Quem é','no jardim?']),tx('FECHADURA DIGITAL',['Ele tinha senha.','Só por uma noite.']),tx('SENSOR DE PRESENÇA',['A luz abriu','o caminho.']),tx('CINEMA EM CASA',['E ele resolveu','ficar mais.']),tx('CENA BOA NOITE',['Saiu, e a casa','se fechou sozinha.'],100)]
def notif(d,L):
    d.rounded_rectangle((70,270,1010,430),36,fill=(20,30,27,225));d.rounded_rectangle((100,302,196,398),24,fill=MINT+(255,));d.ellipse((130,332,166,368),fill=(13,27,23));d.text((224,300),'Movimento no jardim',font=F(INB,42),fill=CR);d.text((224,360),'Pessoa detectada agora',font=F(INM,34),fill=(180,196,188))
NOT=layer(notif)
def endc(d,L):
    w=520;l=LG.resize((w,int(LG.height*w/LG.width)));L.paste(l,((W-w)//2,560),l)
    for s,f,y,c in [('Feliz Natal.',F(SER,130),860,CR),('Na sua casa, por onde',F(INM,46),1080,MINT),('o Papai Noel entraria?',F(INM,46),1140,MINT),('@move.s.a',F(INM,38),1660,(169,187,179))]:d.text(((W-d.textlength(s,font=f))/2,y),s,font=f,fill=c)
END=layer(endc)
def quadro(t):
    s=max(i for i in range(6) if t>=T[i]-1e-6);u=t-T[s];k=u/D[s]
    if s==5:
        f,_=view(I['fachada'],1.12);f=scale(cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//4,H//4)),(0,0),8),(W,H)),.28);return over(f,END,min(1,u/.45),0,False)
    n=['camera','porta','luzes','cinema','fachada'][s];im=I[n]
    z,px,py=[(1.0+.16*sm(k),.5,.5),(1.0+.14*sm(k),.75*sm(k)+.2,.45),(1.0+.13*k,.5,.6),(1.13-.13*sm(k),.5,.3),(1.0+.08*k,.6,.45)][s]
    f,M=view(im,z,px,py)
    if s==0:
        r=random.Random(int(t*30));f=scale(f,.97+.05*r.random());f[::4]=scale(f[::4],.88)
    if s==2: # as luzes acendem subindo
        e=sm((u-.1)/1.7);y=np.linspace(1,0,H)[:,None];m=np.clip((e*1.45-y)/.3,0,1).astype(np.float32);m=np.repeat(.2+.8*m,W,1);f=cv2.multiply(f,cv2.merge([m]*3),dtype=cv2.CV_8U)
    if s==3: # aurora se mexe no telao
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);x0,y0=pt(M,im,(.12,.215));x1,y1=pt(M,im,(.88,.36));mk=np.clip(np.minimum((yy-y0)/40,(y1-yy)/70),0,1)*np.clip(np.minimum((xx-x0)/40,(x1-xx)/40),0,1)
        f=cv2.remap(f,xx+mk*14*np.sin(yy/38+u*2.6)+mk*9*np.sin(xx/60-u*2),yy+mk*10*np.sin(xx/70+u*2.2),cv2.INTER_LINEAR)
    if s==4: f=scale(f,1.18-.42*sm((u-.5)/1.4))
    f=cv2.multiply(f,G,dtype=cv2.CV_8U)
    if s==0:
        a=pt(M,im,(.43,.415));b=pt(M,im,(.70,.70));q=sm(u/.35)
        for (x,y,dx,dy) in [(a[0],a[1],1,1),(b[0],a[1],-1,1),(a[0],b[1],1,-1),(b[0],b[1],-1,-1)]:
            o=(1-q)*160;x,y=int(x-dx*o),int(y-dy*o)
            cv2.line(f,(x,y),(x+dx*60,y),MINT[::-1],5,cv2.LINE_AA);cv2.line(f,(x,y),(x,y+dy*60),MINT[::-1],5,cv2.LINE_AA)
        if u>1.0:f=over(f,NOT,1,-int(420*(1-sm((u-1.0)/.3))) if u<1.3 else 0,False) if u>1.12 else f
    q=min(1,u/.25);f=over(f,TX[s],q,int(36*(1-q)))
    if s and u<.1:f=cv2.addWeighted(f,1-(.1-u)*3,np.full_like(f,235),(.1-u)*3,0)
    return f
if __name__=='__main__':
    if sys.argv[1]=='t':
        L=[cv2.resize(quadro(float(x)),(330,586)) for x in sys.argv[2:]];cv2.imwrite('pm.jpg',np.hstack(L))
    else:
        o=Out(sys.argv[1]);[o.w(quadro(n/30)) for n in range(int(T[6]*30))];o.end()
