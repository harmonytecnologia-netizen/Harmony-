import cv2, numpy as np, os, subprocess, sys, wave, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/claude/harmony-/'
UP = '/mnt/user-data/uploads/Downloads/'
OUT = '/home/claude/amostra/'
W, H, FPS = 1080, 1920, 30
Y = (251, 207, 14); WH = (255, 255, 255); K = (11, 12, 13)
F = lambda n, s: ImageFont.truetype(R + 'kit_instagram/fontes/Inter-' + n + '.otf', s)
CPS = 30  # caracteres por segundo

def pick(*ns):
    for n in ns:
        if os.path.exists(UP + n): return n
    raise SystemExit('falta ' + str(ns))

# imagem, ponto (x,y normalizado na foto), titulo, texto
ETAPAS = [
    (pick('mtz_etapa1_sapatas_amarelo.png', 'mtz_etapa1_sapatas.png'), (0.315, 0.598), '1 · SAPATAS E CHUMBADORES',
     'Recebem todo o peso do barracão e passam para o chão. Chumbador fora do lugar = pilar torto.'),
    (pick('mtz_e2y.png', 'mtz_etapa2_pilares_amarelo2.png', 'mtz_etapa2_pilares_amarelo.png', 'mtz_etapa2_pilares.png'), (0.318, 0.49), '2 · PILARES',
     'Levam o peso do telhado até as sapatas. Têm que estar no prumo e no esquadro.'),
    (pick('mtz_etapa3_tesouras.png'), (0.50, 0.402), '3 · TESOURAS',
     'Vencem o vão de ponta a ponta, sem precisar de pilar no meio do barracão.'),
    (pick('mtz_etapa4_tercas.png'), (0.47, 0.412), '4 · TERÇAS E TRAVAMENTO',
     'As terças seguram as telhas. O travamento em X segura a estrutura contra o vento.'),
    (pick('mtz_etapa5_telhas.png'), (0.56, 0.40), '5 · TELHAS E CALHAS',
     'A telha protege a obra. A calha leva a água da chuva para o lugar certo.'),
]
FINAL = pick('mtz_etapa6_final_amarelo.png')
musica = sys.argv[1] if len(sys.argv) > 1 else R + 'automacao/musicas/Survival Mode - Blue Deer Studio.mp3'
MSS = sys.argv[2] if len(sys.argv) > 2 else '8'

def load(nome):
    im = Image.open(UP + nome).convert('RGB')
    s = max(W / im.width, H / im.height) * 1.10
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

def kbM(img, z):
    h, w = img.shape[:2]
    sc = min(w / W, h / H) / z
    cw, ch = W * sc, H * sc
    x0, y0 = (w - cw) / 2, (h - ch) / 2
    return np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])

def frame_bg(img, z):
    return cv2.warpAffine(img, kbM(img, z), (W, H), flags=cv2.INTER_LINEAR)

def map_pt(img, z, p):
    h, w = img.shape[:2]; M = kbM(img, z)
    return (M[0, 0] * p[0] * w + M[0, 2], M[1, 1] * p[1] * h + M[1, 2])

# gradiente escuro no topo (para ler sem caixa) e no rodapé
grad = np.zeros((H, W, 1), np.float32)
for yy in range(H):
    a = 0.0
    if yy < 900: a = 0.62 * (1 - yy / 900) ** 1.3
    if yy > 1500: a = max(a, 0.5 * (yy - 1500) / 420)
    grad[yy] = a

def wrap(txt, font, maxw, d):
    out, cur = [], ''
    for w_ in txt.split(' '):
        t = (cur + ' ' + w_).strip()
        if d.textlength(t, font=font) > maxw and cur: out.append(cur); cur = w_
        else: cur = t
    out.append(cur); return out

FT, FB = F('Black', 46), F('Bold', 62)
dummy = ImageDraw.Draw(Image.new('RGB', (10, 10)))

def text_layer(title, body, n_t, n_b, cursor):
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    x, y = 70, 300
    d.text((x, y), title[:n_t], font=FT, fill=Y + (255,))
    y += 84
    lines = wrap(body, FB, W - 140, dummy); left = n_b; endpos = None
    for ln in lines:
        part = ln[:max(0, left)]
        if part: d.text((x, y), part, font=FB, fill=WH + (255,)); endpos = (x + d.textlength(part, font=FB), y)
        left -= len(ln) + 1
        if left < 0: break
        y += 80
    if cursor:
        if endpos is None: endpos = (x + d.textlength(title[:n_t], font=FT), 300) if n_b == 0 else (x, y)
        cx, cy = endpos; h_ = 46 if n_b == 0 else 64
        d.rectangle([cx + 6, cy + 8, cx + 12, cy + 8 + h_], fill=Y + (255,))
    sh = o.split()[3].filter(ImageFilter.GaussianBlur(6))
    shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); shadow.putalpha(sh.point(lambda v: int(v * 0.85)))
    base = Image.alpha_composite(shadow, o)
    a = np.array(base); return cv2.cvtColor(a[:, :, :3], cv2.COLOR_RGB2BGR), a[:, :, 3:4].astype(np.float32) / 255

def text_bottom(body):
    return 300 + 84 + 80 * len(wrap(body, FB, W - 140, dummy))

def draw_dot(fr, p, t, ytop):
    """ponto amarelo pulsando + linha subindo até o texto"""
    x, y = int(p[0]), int(p[1])
    ov = fr.copy()
    pop = min(1, t / 0.35)
    r = int(16 * (0.4 + 0.6 * pop) * (1 + 0.12 * np.sin(t * 9)))
    for k in range(2):  # anéis pulsando
        ph = ((t * 1.3 + k * 0.5) % 1.0)
        rr = int(18 + 60 * ph); al = 1 - ph
        cv2.circle(ov, (x, y), rr, (14, 207, 251), 3, cv2.LINE_AA)
        fr[:] = cv2.addWeighted(ov, al * 0.9 * pop, fr, 1 - al * 0.9 * pop, 0); ov = fr.copy()
    # linha
    lt = min(1, max(0, (t - 0.3) / 0.45))
    if lt > 0:
        y2 = int(y - (y - (ytop + 40)) * lt)
        cv2.line(fr, (x, y - r - 4), (x, y2), (14, 207, 251), 4, cv2.LINE_AA)
    cv2.circle(fr, (x, y), r + 5, (255, 255, 255), -1, cv2.LINE_AA)
    cv2.circle(fr, (x, y), r, (14, 207, 251), -1, cv2.LINE_AA)

def comp(fr, layer):
    bgr, al = layer
    return (fr * (1 - al) + bgr * al).astype(np.uint8)

def darken(fr):
    return (fr * (1 - grad)).astype(np.uint8)

def wm(fr):
    cv2.putText(fr, '', (0, 0), 0, 1, (0, 0, 0))
    return fr

ILU = None
def ilustr_layer():
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
    d.text((W - 70, H - 120), 'Imagem ilustrativa', font=F('Medium', 26), fill=(235, 235, 235, 170), anchor='rs')
    a = np.array(o); return cv2.cvtColor(a[:, :, :3], cv2.COLOR_RGB2BGR), a[:, :, 3:4].astype(np.float32) / 255
ILU = ilustr_layer()

def card():
    c = Image.new('RGB', (W, H), K); d = ImageDraw.Draw(c)
    logo = Image.open(R + 'metalize/logo.png').convert('RGBA')
    lw = 640; logo = logo.resize((lw, int(logo.height * lw / logo.width))); c.paste(logo, ((W - lw) // 2, 470), logo)
    d.text((W / 2, 960), 'Barracões sob medida', font=F('Bold', 70), fill=WH, anchor='mm')
    d.text((W / 2, 1045), 'para cidade e fazenda', font=F('Light', 58), fill=WH, anchor='mm')
    d.line([(390, 1130), (690, 1130)], fill=Y, width=4)
    d.text((W / 2, 1200), 'Pintura e galvanizado  •  Garantia', font=F('Medium', 42), fill=(167, 162, 154), anchor='mm')
    d.text((W / 2, 1262), 'Visita técnica na região', font=F('Medium', 42), fill=(167, 162, 154), anchor='mm')
    d.rounded_rectangle([150, 1380, 930, 1510], 65, fill=Y)
    d.text((W / 2, 1445), 'Manda BARRACÃO no direct', font=F('Black', 50), fill=K, anchor='mm')
    d.text((W / 2, 1600), 'WhatsApp (66) 99632-0774', font=F('SemiBold', 46), fill=WH, anchor='mm')
    return cv2.cvtColor(np.array(c), cv2.COLOR_RGB2BGR)

# ---------- cenas ----------
# cada cena: (img, ponto|None, titulo, texto, dur, t_inicio_digitacao)
cenas = [(load(FINAL), None, 'METALIZE EXPLICA', 'Cada peça de um barracão tem uma função. Olha só:', 3.2, 0.25)]
for nome, p, tt, tx in ETAPAS:
    cenas.append((load(nome), p, tt, tx, 0, 0.95))
cenas.append((load(FINAL), None, 'PRONTO', 'Do chão vermelho ao barracão pronto.', 2.8, 0.25))
# duração automática das etapas: digitação + 1,3 s de leitura
cen2 = []
for c in cenas:
    img, p, tt, tx, dur, t0 = c
    if dur == 0: dur = t0 + (len(tt) + len(tx)) / CPS + 1.4
    cen2.append((img, p, tt, tx, dur, t0))
cenas = cen2
XF = 0.35
keys = []  # tempos das teclas (s)

os.makedirs(OUT + 'fr2', exist_ok=True)
for f_ in os.listdir(OUT + 'fr2'): os.remove(OUT + 'fr2/' + f_)
n = 0
def write(fr):
    global n
    cv2.imwrite(OUT + 'fr2/%05d.jpg' % n, fr, [cv2.IMWRITE_JPEG_QUALITY, 92]); n += 1

cache = {}
def render(i, t, record=False, t_abs=0):
    img, p, tt, tx, dur, t0 = cenas[i]
    z = 1.0 + 0.06 * (t / dur)
    fr = darken(frame_bg(img, z))
    if p is not None:
        draw_dot(fr, map_pt(img, z, p), t, text_bottom(tx))
    nch = int(max(0, t - t0) * CPS)
    n_t = min(len(tt), nch); n_b = max(0, min(len(tx), nch - len(tt)))
    key = (i, n_t, n_b, int(t * 2) % 2 == 0 or nch < len(tt) + len(tx))
    if key not in cache: cache.clear(); cache[key] = text_layer(tt, tx, n_t, n_b, key[3])
    fr = comp(fr, cache[key])
    fr = comp(fr, ILU)
    return fr

t_abs = 0.0
for i, c in enumerate(cenas):
    dur, t0 = c[4], c[5]; tt, tx = c[2], c[3]
    total_ch = len(tt) + len(tx)
    for k in range(total_ch):
        ch = (tt + tx)[k]
        if ch != ' ' or random.random() < 0.6: keys.append(t_abs + t0 + k / CPS)
    nf = int(dur * FPS)
    for k in range(nf):
        t = k / FPS
        fr = render(i, t)
        if i + 1 < len(cenas) and t > dur - XF:
            a = (t - (dur - XF)) / XF
            fr = cv2.addWeighted(fr, 1 - a, render(i + 1, 0), a, 0)
        write(fr)
    t_abs += nf / FPS
cardimg = card(); last = render(len(cenas) - 1, cenas[-1][4])
for k in range(int(0.4 * FPS)):
    write(cv2.addWeighted(last, 1 - k / 12, cardimg, k / 12, 0))
for k in range(int(3.0 * FPS)): write(cardimg)
dur_total = n / FPS

# ---------- som de teclado ----------
sr = 48000; aud = np.zeros(int(sr * (dur_total + 1)), np.float32)
rng = np.random.default_rng(3)
for kt in keys:
    L = int(sr * 0.035); nse = rng.standard_normal(L).astype(np.float32)
    env = np.exp(-np.linspace(0, 1, L) * (14 + rng.random() * 8))
    click = np.diff(np.concatenate([[0], nse])) * env * (0.25 + 0.12 * rng.random())
    # "corpo" grave da tecla
    tt_ = np.arange(L) / sr; click += 0.18 * np.sin(2 * np.pi * (180 + 60 * rng.random()) * tt_) * np.exp(-tt_ * 90)
    s = int(kt * sr); aud[s:s + L] += click[:len(aud) - s]
aud = np.clip(aud / (np.abs(aud).max() + 1e-6) * 0.7, -1, 1)
with wave.open(OUT + 'teclado.wav', 'w') as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes((aud * 32767).astype(np.int16).tobytes())

saida = OUT + 'metalize_reel_barracao_etapas_v2.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', OUT + 'fr2/%05d.jpg', '-ss', MSS, '-i', musica, '-i', OUT + 'teclado.wav',
                '-filter_complex',
                f'[1:a]atrim=0:{dur_total},volume=0.45,afade=t=in:d=0.6,afade=t=out:st={dur_total-1.5}:d=1.5[m];[2:a]atrim=0:{dur_total},volume=0.9[k];[m][k]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[a]',
                '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', saida], check=True)
print(saida, round(dur_total, 1), 's')
