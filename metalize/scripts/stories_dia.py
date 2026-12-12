"""Stories do dia da Metalize no padrão aprovado (foto realista, ponto amarelo, texto com sombra, sem selo)."""
import json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/claude/harmony-/'; U = '/mnt/user-data/uploads/Downloads/'
W, H = 1080, 1920; Y = (251, 207, 14); WH = (255, 255, 255); K = (11, 12, 13)
F = lambda n, s: ImageFont.truetype(R + 'kit_instagram/fontes/Inter-' + n + '.otf', s)
logo = Image.open(R + 'metalize/logo.png').convert('RGBA')

def bg(nome, zoom=1.0, baixo=1400):
    im = Image.open(U + nome).convert('RGB'); s = max(W / im.width, H / im.height) * zoom
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x = (im.width - W) // 2; y = (im.height - H) // 2; im = im.crop((x, y, x + W, y + H))
    g = Image.new('L', (W, H)); d = ImageDraw.Draw(g)
    for yy in range(H):
        a = 0
        if yy < 950: a = int(165 * (1 - yy / 950) ** 1.3)
        if yy > baixo: a = max(a, int(205 * min(1, (yy - baixo) / 380)))
        d.line([(0, yy), (W, yy)], fill=a)
    im.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), g); return im, s, x, y

def wrap(t, f, mw, d):
    out, cur = [], ''
    for w in t.split(' '):
        s = (cur + ' ' + w).strip()
        if d.textlength(s, font=f) > mw and cur: out.append(cur); cur = w
        else: cur = s
    out.append(cur); return out

def camada(draw_fn):
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); r = draw_fn(d)
    sh = o.split()[3].filter(ImageFilter.GaussianBlur(8)); s = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    s.putalpha(sh.point(lambda v: min(255, int(v * 1.0))))
    return Image.alpha_composite(s, o), r

def story(cfg, saida):
    ty0 = cfg.get('txt_y', 330)
    im, s, x0, y0 = bg(cfg['img'], cfg.get('zoom', 1.0), (ty0 - 260) if ty0 > 900 else 1400)
    def txt(d):
        y = cfg.get('txt_y', 330)
        lay = cfg.get('layout', 'topo'); size = cfg.get('size', 64)
        if lay == 'centro':
            y = cfg.get('txt_y', 760)
            d.text((W // 2, y), cfg['titulo'], font=F('Black', 44), fill=Y + (255,), anchor='mt'); y += 80
            for ln in wrap(cfg['texto'], F('Black', size + 14), W - 160, d):
                d.text((W // 2, y), ln, font=F('Black', size + 14), fill=WH + (255,), anchor='mt'); y += int((size + 14) * 1.2)
            return y
        x = 70
        if lay == 'faixa':
            x = 104
        y0 = y
        d.text((x, y), cfg['titulo'], font=F('Black', 46), fill=Y + (255,)); y += 86
        for ln in wrap(cfg['texto'], F('Bold', size), W - 70 - x, d):
            d.text((x, y), ln, font=F('Bold', size), fill=WH + (255,)); y += int(size * 1.28)
        if lay == 'faixa':
            d.rectangle([70, y0 + 6, 80, y - 18], fill=Y + (255,))
        if cfg.get('lista'):
            yy = 1250
            for t in cfg['lista']:
                d.ellipse([74, yy + 20, 92, yy + 38], fill=Y + (255,)); d.text((114, yy), t, font=F('SemiBold', 50), fill=WH + (255,)); yy += 74
        if cfg.get('cta_txt'):
            d.text((70, cfg.get('cta_y', 1580)), cfg['cta_txt'], font=F('Bold', 54), fill=Y + (255,))
        return y
    c, ybot = camada(txt); im.paste(c, (0, 0), c)
    d = ImageDraw.Draw(im)
    if cfg.get('ponto'):
        u, v = cfg['ponto']; src = Image.open(U + cfg['img'])
        px = int(u * src.width * s - x0); py = int(v * src.height * s - y0)
        ty = cfg.get('txt_y', 330)
        if ty > py: d.line([(px, py + 24), (px, ty - 30)], fill=Y, width=4)
        else: d.line([(px, py - 24), (px, ybot + 30)], fill=Y, width=4)
        for r, a in ((62, 90), (42, 170)):
            o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse([px - r, py - r, px + r, py + r], outline=Y + (a,), width=4); im.paste(o, (0, 0), o)
        d.ellipse([px - 21, py - 21, px + 21, py + 21], fill=WH); d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=Y)
    if cfg.get('botao'):
        d.rounded_rectangle([110, 1500, 970, 1640], 70, fill=Y); d.text((540, 1570), cfg['botao'], font=F('Black', 52), fill=K, anchor='mm')
        d.text((540, 1700), 'WhatsApp (66) 99632-0774', font=F('SemiBold', 44), fill=WH, anchor='mm')
    if cfg.get('logo', True):
        l = logo.resize((230, int(logo.height * 230 / logo.width))); im.paste(l, ((W - 230) // 2, 120), l)
    im.save(saida, quality=92)

if __name__ == '__main__':
    cfgs = json.load(open(sys.argv[1]))
    for nome, cfg in cfgs.items(): story(cfg, sys.argv[2] + '/' + nome)
