import sys,subprocess,glob,os
from tempo import I
from PIL import Image
ts=sys.argv[1];out=sys.argv[2];n=int(os.environ.get('N',8))
T=[I[i][0]+(I[i][1]-I[i][0])*.7 for i in range(len(I))] if ts=='todos' else [float(x) for x in ts.split(',')]
od='/tmp/p_'+out;subprocess.run(['rm','-rf',od])
r=subprocess.run([sys.executable,'cena.py','t'+','.join(f'{x:.2f}' for x in T)],env={**os.environ,'OUT':od,'LG':os.environ.get('LG','306')},capture_output=True,text=True)
print('\n'.join(l for l in r.stdout.splitlines() if 'QUADRO' in l)[-400:],r.stderr[-1500:])
fs=sorted(glob.glob(od+'/*.jpg'));W=1728//n;H=W*16//9;L=Image.new('RGB',(W*n,H*(-(-len(fs)//n))))
for i,f in enumerate(fs):L.paste(Image.open(f).resize((W,H)),(i%n*W,i//n*H))
L.save('/home/claude/w/'+out+'.jpg',quality=90)
