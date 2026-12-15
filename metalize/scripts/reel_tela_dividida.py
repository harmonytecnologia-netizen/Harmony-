import cv2, numpy as np, subprocess, wave
from PIL import Image, ImageDraw, ImageFont
R = '/home/claude/repo/'
W, H, FPS, TOP = 1080, 1920, 30, 1180
Y = (251, 207, 14); WH = (255, 255, 255); K = (11, 12, 13)
F = lambda n, s: ImageFont.truetype(R + 'kit_instagram/fontes/Inter-' + n + '.otf', s)
logo = Image.open(R + 'metalize/logo.png').convert('RGBA')
CPS = 32
FALAS = [  # (inicio s, titulo, texto)
    (0.3, 'VOCÊ SABIA?', 'O encontro do telhado com a parede é onde mais entra água.'),
    (8.5, 'O RUFO', 'Ele cobre essa junção e manda a água pra fora, não pra dentro da parede.'),
    (17.0, 'O SEGREDO', 'Cada dobra e cada encaixe certinhos, sem fresta e bem vedados.'),
    (25.5, 'RESULTADO', 'Rufo bem feito é parede seca e sem mancha por muitos anos.'),
]
DUR_V = 34.0; CARD = 3.2

def wrap(t, f, mw, d):
    out, cur = [], ''
    for w in t.split(' '):
        s = (cur + ' ' + w).strip()
        if d.textlength(s, font=f) > mw and cur: out.append(cur); cur = w
        else: cur = s
    out.append(cur); return out

base = Image.new('RGB', (W, H - TOP), K); bd = ImageDraw.Draw(base)
l = logo.resize((200, int(logo.height * 200 / logo.width))); base.paste(l, (W - 70 - 200, 40), l)
bd.rectangle([0, 0, W, 6], fill=Y)
bd.text((70, H - TOP - 70), '@metalize.metalurgica', font=F('Medium', 34), fill=(140, 138, 134))

def painel(i, n):
    im = base.copy(); d = ImageDraw.Draw(im)
    _, tt, tx = FALAS[i]
    d.text((70, 70), tt, font=F('Black', 48), fill=Y)
    f = F('Bold', 62); y = 170; vis = tx[:n]
    for ln in wrap(tx, f, W - 140, d):
        if not vis: break
        seg = vis[:len(ln)]; d.text((70, y), seg, font=f, fill=WH); vis = vis[len(ln):].lstrip(); y += 80
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

def card():
    c = Image.new('RGB', (W, H), K); d = ImageDraw.Draw(c)
    lw = 640; lg = logo.resize((lw, int(logo.height * lw / logo.width))); c.paste(lg, ((W - lw) // 2, 470), lg)
    d.text((W / 2, 960), 'Calhas e rufos sob medida', font=F('Bold', 66), fill=WH, anchor='mm')
    d.text((W / 2, 1045), 'para cidade e fazenda', font=F('Light', 56), fill=WH, anchor='mm')
    d.line([(390, 1130), (690, 1130)], fill=Y, width=4)
    d.text((W / 2, 1200), 'Pintura e galvanizado  •  Garantia', font=F('Medium', 42), fill=(167, 162, 154), anchor='mm')
    d.rounded_rectangle([150, 1330, 930, 1460], 65, fill=Y)
    d.text((W / 2, 1395), 'Manda RUFO no direct', font=F('Black', 52), fill=K, anchor='mm')
    d.text((W / 2, 1550), 'WhatsApp (66) 99632-0774', font=F('SemiBold', 46), fill=WH, anchor='mm')
    return cv2.cvtColor(np.array(c), cv2.COLOR_RGB2BGR)

cap = cv2.VideoCapture('top.mp4')
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', 'v.mp4'], stdin=subprocess.PIPE)
keys = []; cache = {}; fr = np.zeros((H, W, 3), np.uint8); n = 0; last = None
while True:
    ok, top = cap.read()
    if not ok: break
    t = n / FPS
    i = max(k for k, (s, _, _) in enumerate(FALAS) if s <= t) if t >= FALAS[0][0] else 0
    s0, _, tx = FALAS[i]
    nc = min(len(tx), max(0, int((t - s0) * CPS)))
    key = (i, nc)
    if key not in cache: cache = {key: painel(i, nc)}
    if t >= s0 and nc < len(tx):
        prev = min(len(tx), max(0, int((t - 1 / FPS - s0) * CPS)))
        for c in range(prev, nc):
            if tx[c] != ' ': keys.append(s0 + c / CPS)
    fr[:TOP] = top; fr[TOP:] = cache[key]
    ff.stdin.write(fr.tobytes()); last = fr.copy(); n += 1
cd = card()
for k in range(12): ff.stdin.write(cv2.addWeighted(last, 1 - k / 12, cd, k / 12, 0).tobytes()); n += 1
for k in range(int(CARD * FPS)): ff.stdin.write(cd.tobytes()); n += 1
ff.stdin.close(); ff.wait()
dur = n / FPS
sr = 48000; aud = np.zeros(int(sr * (dur + 1)), np.float32); rng = np.random.default_rng(5)
for kt in keys:
    L = int(sr * 0.03); nse = rng.standard_normal(L).astype(np.float32)
    env = np.exp(-np.linspace(0, 1, L) * 16); clk = np.diff(np.concatenate([[0], nse])) * env * 0.3
    s = int(kt * sr); aud[s:s + L] += clk[:len(aud) - s]
aud = np.clip(aud / (np.abs(aud).max() + 1e-6) * 0.6, -1, 1)
with wave.open('tec.wav', 'w') as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes((aud * 32767).astype(np.int16).tobytes())
print(round(dur, 2))
