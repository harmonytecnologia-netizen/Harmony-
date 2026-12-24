from vivo import *
R='/home/claude/metalize/metalize/';Y=(251,207,14)
LG=Image.open(R+'logo.png').convert('RGBA');LG=LG.crop(LG.getchannel('A').getbbox() or None)
G=grad(.72,.45);N=['caminhao','solda','estrela','calha','arvore'];I={n:load(n) for n in N}
D=[3.1,3.0,3.3,3.5,3.5,3.4];T=[sum(D[:i]) for i in range(7)]
S=[(['No Mato Grosso,','o trenó é AMARELO.'],1),(['A árvore de Natal?','Feita na SOLDA.'],1),(['A estrela sobe','é no MUNCK.'],1),(['Choveu na ceia?','A CALHA dá conta.'],1),(['E cabe todo mundo','embaixo do BARRACÃO.'],1)]
CPS=24;LW=430
def typ(i,n):
    ls,_=S[i]
    def f(d,L):
        l=LG.resize((190,int(LG.height*190/LG.width)));L.paste(l,(84,250),l);y=250+l.height+50;c=n
        for j,s in enumerate(ls):
            f_=F(INB,86);
            while d.textlength(s,font=f_)>920:f_=F(INB,f_.size-2)
            d.text((82,y),s[:max(0,c)],font=f_,fill=(255,255,255) if j==0 else Y);
            if 0<=c<=len(s):
                x=82+d.textlength(s[:c],font=f_);d.rectangle((x+8,y+12,x+14,y+92),fill=Y)
            c-=len(s);y+=108
    return layer(f)
C={}
def endc(d,L):
    w=LW;l=LG.resize((w,int(LG.height*w/LG.width)));L.paste(l,((W-w)//2,480),l);y=480+l.height+90
    for s,f,dy,c in [('Feliz Natal!',F(INB,128),0,Y),('Que nunca falte teto firme',F(INM,48),190,(255,255,255)),('e mesa cheia.',F(INM,48),252,(255,255,255)),('Marca quem vai reunir a família hoje',F(INB,42),390,Y),('WhatsApp (66) 99632-0774',F(INM,40),470,(210,210,210))]:d.text(((W-d.textlength(s,font=f))/2,y+dy),s,font=f,fill=c)
END=layer(endc)
def quadro(t):
    s=max(i for i in range(6) if t>=T[i]-1e-6);u=t-T[s];k=u/D[s]
    if s==5:
        f,M=view(I['arvore'],1.1);f=twinkle(f,t,M,'arvore',I['arvore']);f=scale(cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//4,H//4)),(0,0),6),(W,H)),.25);return over(f,END,min(1,u/.4),0,False)
    im=I[N[s]];z,px,py=[(1+.15*sm(k),.45,.95),(1+.14*k,.35,.8),(1.16-.16*sm(k),.7,.7),(1+.1*k,.4,.35),(1.02+.12*sm(k),.5,.2+.25*k)][s]
    f,M=view(im,z,px,py)
    if s==1:f=sparks(f,t,pt(M,im,(.435,.655)))
    if s==3:
        xx=np.arange(W)[None,:];x0=pt(M,im,(.30,0))[0];mk=np.repeat((np.clip((x0+90-xx)/90,0,1)*255).astype(np.uint8),H,0);f=rain(f,t,mk,.75)
    if s==4: # a arvore acende
        e=sm((u-.75)/.25);h=twinkle(f,t,M,'arvore',im) if e>0 else f;f=cv2.addWeighted(scale(f,.17),1-e,glow(h,.5),e,0)
    elif s!=1:f=twinkle(f,t,M,N[s],im)
    f=cv2.multiply(f,G,dtype=cv2.CV_8U)
    n=min(int(max(0,u-.1)*CPS),sum(map(len,S[s][0])));
    if (s,n) not in C:C[(s,n)]=typ(s,n)
    f=over(f,C[(s,n)])
    if s in(2,3) and u>1.3: # ponto amarelo pulsando na peca
        x,y=pt(M,im,[0,0,(.735,.525),(.52,.47)][s]);p=(u*1.4)%1;cv2.circle(f,(int(x),int(y)),13,Y[::-1],-1,cv2.LINE_AA);o=f.copy();cv2.circle(o,(int(x),int(y)),int(16+46*p),Y[::-1],5,cv2.LINE_AA);f=cv2.addWeighted(o,1-p,f,p,0)
    return f
if __name__=='__main__':
    if sys.argv[1]=='t':
        L=[cv2.resize(quadro(float(x)),(330,586)) for x in sys.argv[2:]];cv2.imwrite('pt.jpg',np.hstack(L))
    else:
        o=Out(sys.argv[1]);[o.w(quadro(n/30)) for n in range(int(T[6]*30))];o.end()
