# transforma o jogo em estudio: tira o laco e exporta o motor
s=open('/home/claude/jaula-hexa/index.html').read()
s=s.replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js','three.min.js').replace('<script src="peerjs.min.js"></script>','')
import re
s=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>','',s)
s=s.replace("antialias:true,powerPreference:'high-performance'","antialias:true,alpha:true,preserveDrawingBuffer:true")
a=s.index("requestAnimationFrame(loop);",s.index("$('load').remove()"))
s=s[:a]+"window.E={THREE,scene,cam,ren,F,ROSTER,X,BN,NB,LIMB,key,rim,rim2,panels,crowd,fx,strike,step,pose,impact,clipPose,newPose,fk,reach,toGuard,V,C,sm,lerp,clamp,GUARD,get G(){return G},set G(v){G=v},fresh,crowd,set slow(v){slow=v},get slow(){return slow},get stop(){return stop},set stop(v){stop=v},get shake(){return shake},set shake(v){shake=v},set time(v){time=v},get time(){return time},source,solverPose,IDLE,STANCE,setSrc(f){source=f},setCam(f){camera=f},build};"+s[a+len("requestAnimationFrame(loop);"):]
s=s.replace("function source(f){","let source=function(f){",1)
# fecha a expressao
open('estudio.html','w').write(s)
