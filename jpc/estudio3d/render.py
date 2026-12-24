import sys,json,wave,subprocess,base64,os,http.server,threading,functools
from playwright.sync_api import sync_playwright
W='/home/claude/w'
F=json.load(open(W+'/falas.json'));K=list(F)
D=[(lambda w:w.getnframes()/w.getframerate())(wave.open(f'{W}/voz/{k}.wav')) for k in K]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=W));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':600});pg.on('pageerror',lambda e:print('ERR',e));
    pg.goto(f'http://127.0.0.1:{sv.server_port}/lab/estudio.html');pg.wait_for_function('window.E',timeout=60000)
    pg.evaluate(f'window.DUR={json.dumps(D)};window.FALAS={json.dumps([F[k] for k in K])}');pg.add_script_tag(url='filme.js')
    pg.wait_for_function('window.PRONTO||window.ERRO',timeout=60000)
    if pg.evaluate('window.ERRO||""'):print(pg.evaluate('ERRO'));sys.exit(1)
    tot=pg.evaluate('TOTAL');ini=pg.evaluate('INI');json.dump({'ini':ini,'tot':tot,'dur':D},open(W+'/tempos.json','w'));N=int(tot*30);print('total',tot,N,pg.evaluate('HOFF'))
    if sys.argv[1]=='teste':
        ts=[float(x) for x in sys.argv[2:]];al={int(x*30) for x in ts}
        for n in range(max(al)+1):
            # so desenha de verdade nos quadros pedidos
            if n in al: 
                pg.evaluate(f'E.ren.render=E.ren.__r||E.ren.render;quadro({n})');open(f'{W}/t_{n:04d}.jpg','wb').write(base64.b64decode(pg.evaluate("CV.toDataURL('image/jpeg',.9)").split(',')[1]))
            else: pg.evaluate(f'E.ren.__r=E.ren.__r||E.ren.render;E.ren.render=()=>{{}};quadro({n})')
    else:
        a,z=int(sys.argv[2]),min(N,int(sys.argv[3]));out=sys.argv[4]
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        if a:pg.evaluate(f'()=>{{E.ren.__r=E.ren.render;E.ren.render=()=>{{}};for(let n=0;n<{a};n++)quadro(n);E.ren.render=E.ren.__r}}')
        for n in range(a,z):
            ff.stdin.write(base64.b64decode(pg.evaluate(f"(quadro({n}),CV.toDataURL('image/jpeg',.93))").split(',')[1]))
            if n%100==0:print(n,flush=True)
        ff.stdin.close();ff.wait();json.dump(pg.evaluate('EV'),open(W+'/ev.json','w'))
    b.close()
