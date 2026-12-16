"""Overlay transparente (degradê + logo + texto + ponto + botão) no padrão aprovado dos stories da Metalize.
O navegador junta o overlay com a foto do ChatGPT (cobre 1080x1920) e envia direto, sem precisar baixar a foto.
Uso: python3 overlay_story.py config.json pasta_saida
config: {"nome.png": {titulo, texto, txt_y, layout(topo|faixa), ponto:[u,v] (fração da foto), botao, lista, cta_txt}}"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
W, H = int(os.environ.get('OV_W', 1080)), int(os.environ.get('OV_H', 1920)); Y = (251, 207, 14); WH = (255, 255, 255); K = (11, 12, 13)
F = lambda n, s: ImageFont.truetype(R + 'kit_instagram/fontes/Inter-' + n + '.otf', s)
logo = Image.open(R + 'metalize/logo.png').convert('RGBA')

def wrap(t, f, mw, d):
    out, cur = [], ''
    for w in t.split(' '):
        s = (cur + ' ' + w).strip()
        if d.textlength(s, font=f) > mw and cur: out.append(cur); cur = w
        else: cur = s
    out.append(cur); return out

def overlay(cfg, saida):
    ty0 = cfg.get('txt_y', 330); baixo = (ty0 - 260) if ty0 > 900 else 1400
    if cfg.get('botao') or cfg.get('lista'): baixo = min(baixo, 1150)
    baixo = cfg.get('baixo', baixo)
    a = Image.new('L', (W, H)); d = ImageDraw.Draw(a)
    for yy in range(H):
        v = 0
        if yy < 950 * H // 1920: v = int(165 * (1 - yy / (950 * H / 1920)) ** 1.3)
        if yy > baixo: v = max(v, int(205 * min(1, (yy - baixo) / 380)))
        d.line([(0, yy), (W, yy)], fill=v)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); im.putalpha(a)
    t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    lay = cfg.get('layout', 'topo'); size = cfg.get('size', 64); x = 104 if lay == 'faixa' else 70
    y = ty0; y0 = y
    d.text((x, y), cfg['titulo'], font=F('Black', 46), fill=Y + (255,)); y += 86
    for ln in wrap(cfg['texto'], F('Bold', size), W - 70 - x, d):
        d.text((x, y), ln, font=F('Bold', size), fill=WH + (255,)); y += int(size * 1.28)
    if lay == 'faixa': d.rectangle([70, y0 + 6, 80, y - 18], fill=Y + (255,))
    if cfg.get('lista'):
        yy = cfg.get('lista_y', 1250)
        for it in cfg['lista']:
            d.ellipse([74, yy + 20, 92, yy + 38], fill=Y + (255,)); d.text((114, yy), it, font=F('SemiBold', 50), fill=WH + (255,)); yy += 74
    if cfg.get('cta_txt'): d.text((70, cfg.get('cta_y', 1580)), cfg['cta_txt'], font=F('Bold', 54), fill=Y + (255,))
    sh = t.split()[3].filter(ImageFilter.GaussianBlur(8)); s = Image.new('RGBA', (W, H), (0, 0, 0, 0)); s.putalpha(sh)
    im = Image.alpha_composite(im, s); im = Image.alpha_composite(im, t); d = ImageDraw.Draw(im)
    if cfg.get('ponto'):
        px = int(cfg['ponto'][0] * W); py = int(cfg['ponto'][1] * H)
        if ty0 > py: d.line([(px, py + 24), (px, ty0 - 30)], fill=Y + (255,), width=4)
        else: d.line([(px, py - 24), (px, y + 30)], fill=Y + (255,), width=4)
        for r, al in ((62, 90), (42, 170)):
            o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse([px - r, py - r, px + r, py + r], outline=Y + (al,), width=4); im = Image.alpha_composite(im, o)
        d = ImageDraw.Draw(im); d.ellipse([px - 21, py - 21, px + 21, py + 21], fill=WH + (255,)); d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=Y + (255,))
    if cfg.get('botao'):
        by = cfg.get('botao_y', 1500); d.rounded_rectangle([110, by, 970, by + 140], 70, fill=Y + (255,)); d.text((540, by + 70), cfg['botao'], font=F('Black', 52), fill=K + (255,), anchor='mm')
        d.text((540, by + 200), 'WhatsApp (66) 99632-0774', font=F('SemiBold', 44), fill=WH + (255,), anchor='mm')
    l = logo.resize((230, int(logo.height * 230 / logo.width))); im.alpha_composite(l, ((W - 230) // 2, cfg.get('logo_y', 120)))
    im.save(saida)

if __name__ == '__main__':
    for nome, cfg in json.load(open(sys.argv[1])).items(): overlay(cfg, sys.argv[2] + '/' + nome)
