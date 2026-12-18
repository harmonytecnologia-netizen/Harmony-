"""Reel 21/12 SOM "Sua TV de 85\" soa como celular?" — padrão 06/12: closes ultrarrealistas do ChatGPT, antes→depois da MESMA sala
(gerado como edição), sem voz, sem efeitos. Música Deified — The Grey Room / Density & Time (YouTube Audio Library, Cinematic),
grave volta no corte para o "depois" (3,4 s). Uso: python3 montar.py saida.mp4"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.abspath(os.path.dirname(__file__) + '/../../..')
IA = R + '/automacao/planob/img_ia/'
W, H, FPS = 1080, 1920, 30
SERIF = R + '/automacao/fonts/Playfair-500-normal.ttf'
BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
LIGHT = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
MINT = (84, 223, 174); CREAM = (246, 242, 234)
LOGO = Image.open(R + '/automacao/assets/logo_claro.png').convert('RGBA')
LOGO = LOGO.crop(LOGO.getchannel('A').getbbox())
# (imagem, duração, movimento, kicker, linhas, fade de entrada a partir da imagem anterior)
CENAS = [
    ('r21_antes', 2.0, 'in',      None,           ['Sua TV de 85"', 'com som', 'de celular?'], 0, ('fit', 0.94, 0.98)),
    ('r21_antes', 1.4, 'hold',    'O PROBLEMA',   ['O som sai de', 'alto-falantes', 'minúsculos.'], 0, ('fit', 0.98, 0.99)),
    ('r21_depois', 2.0, 'out',    'DEPOIS',       ['3 caixas escondidas', 'no próprio painel.'], 0.35, ('fit', 0.99, 1.0)),
    ('r21_painel', 1.6, 'in',     'ATRÁS DO TECIDO', ['Some no ripado.', 'Só o som aparece.'], 0),
    ('r21_sub', 1.6, 'left',      'O GRAVE',      ['Subwoofer dentro', 'do rack.'], 0),
    ('r21_final', 2.1, 'in',      'RESULTADO',    ['Diálogo claro.', 'Cinema de verdade.'], 0),
]
END = 2.5

def font(p, s): return ImageFont.truetype(p, s)

def cover(im, z, px, py):
    S = 1.18; r = max(W * S / im.width, H * S / im.height)
    BW, BH = im.width * r, im.height * r
    ww = W * S / z; wh = H * S / z
    x0 = (BW - ww) * px; y0 = (BH - wh) * py
    return im.resize((W, H), Image.BICUBIC, box=(x0 / r, y0 / r, (x0 + ww) / r, (y0 + wh) / r))

def grad(im):
    g = Image.new('L', (1, H))
    for y in range(H):
        t = max(0, (y - H * 0.32) / (H * 0.5)); g.putpixel((0, y), int(215 * t ** 1.3))
    g = g.resize((W, H)); return Image.composite(Image.new('RGB', (W, H), (8, 12, 10)), im, g)

def texto(im, kick, lines, t_in, hook=False):
    d = ImageDraw.Draw(im)
    a = min(1, t_in / 0.22)  # entrada rápida
    dy = int((1 - a) * 40)
    fs = 128 if hook else 104
    f = font(SERIF, fs); y = H - 540 - len(lines) * (fs + 14) + dy
    if kick:
        fk = font(BOLD, 36); d.text((86, y - 70), ' '.join(kick), font=fk, fill=MINT + (int(255 * a),))
    sh = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(sh)
    yy = y
    for ln in lines:
        ds.text((86, yy + 4), ln, font=f, fill=int(160 * a)); yy += fs + 14
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    im.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), sh)
    d = ImageDraw.Draw(im); yy = y
    for i, ln in enumerate(lines):
        col = MINT if (hook and i == len(lines) - 1) else CREAM
        d.text((86, yy), ln, font=f, fill=col); yy += fs + 14
    return im

def frame_cena(c, t):
    img, dur, mov, kick, lines, fade = c[:6]
    im = Image.open(IA + img + '.jpg').convert('RGB')
    e = t / dur; e = e * e * (3 - 2 * e)
    if len(c) > 6 and c[6][0] == 'fit':
        # parede inteira visível (as caixas laterais ficam no quadro): imagem na largura toda sobre fundo desfocado
        z = c[6][1] + (c[6][2] - c[6][1]) * e
        bg = cover(im, 1.0, 0.5, 0.5).filter(ImageFilter.GaussianBlur(40))
        w = int(W * z); h = int(im.height * w / im.width)
        fg = im.resize((w, h), Image.LANCZOS)
        bg.paste(fg, ((W - w) // 2, (H - h) // 2 - 120))
        return bg
    if len(c) > 6:
        z0, z1, px, py = c[6]
        return cover(im, z0 + (z1 - z0) * e, px, py)
    z = {'in': 1 + 0.10 * e, 'out': 1.10 - 0.10 * e}.get(mov, 1.05)
    px = {'left': 1 - e, 'right': e}.get(mov, 0.5); py = {'up': 1 - e, 'down': e}.get(mov, 0.5)
    return cover(im, z, px, py)

def end_card(t):
    im = Image.new('RGB', (W, H), (13, 27, 23)); d = ImageDraw.Draw(im)
    a = min(1, t / 0.3)
    lw = 520; lg = LOGO.resize((lw, int(LOGO.height * lw / LOGO.width)))
    im.paste(lg, ((W - lw) // 2, 620), lg)
    f = font(SERIF, 76); f2 = font(LIGHT, 40)
    for i, ln in enumerate(['Salva pro projeto', 'da sua casa.']):
        tw = d.textlength(ln, font=f); d.text(((W - tw) / 2, 900 + i * 96), ln, font=f, fill=CREAM)
    ln = 'Comenta: TV ou cinema?'; tw = d.textlength(ln, font=f2); d.text(((W - tw) / 2, 1140), ln, font=f2, fill=MINT)
    ln = '@move.s.a'; tw = d.textlength(ln, font=f2); d.text(((W - tw) / 2, 1700), ln, font=f2, fill=(169, 187, 179))
    return im

def main(out):
    tmp = out + '.v.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    prev = None
    for i, c in enumerate(CENAS):
        n = int(round(c[1] * FPS)); fade = c[5]
        for k in range(n):
            t = k / FPS
            fr = frame_cena(c, t)
            if fade and t < fade and prev is not None:
                fr = Image.blend(prev, fr, (t / fade) ** 1.2)
            last_raw = fr
            fr = grad(fr.copy())
            fr = texto(fr, c[3], c[4], t, hook=(i == 0))
            p.stdin.write(fr.tobytes())
        prev = frame_cena(c, (n - 1) / FPS)
    for k in range(int(END * FPS)):
        p.stdin.write(end_card(k / FPS).tobytes())
    p.stdin.close(); p.wait()
    dur = sum(c[1] for c in CENAS) + END
    mus = R + '/automacao/musicas/Deified - The Grey Room, Density & Time.mp3'
    # Deified: breakdown sem grave 77–80,3 s (tensão no "antes") e o grave volta em 80,35 s = 3,4 s do vídeo, no corte para o "depois"
    T0 = 76.95
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', mus, '-filter_complex',
                    f'[1:a]atrim={T0}:{T0+dur},asetpts=N/SR/TB,afade=t=in:d=0.08,afade=t=out:st={dur-1.3}:d=1.3,loudnorm=I=-14:TP=-1.5:LRA=11[a]',
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(tmp); print('ok', out, round(dur, 1), 's')

if __name__ == '__main__':
    main(sys.argv[1])
