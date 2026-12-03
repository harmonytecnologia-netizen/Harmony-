"""Emergência 02/12 rodada 21h: 2 stories próprios (15h e 21h) com quadros reais nunca publicados."""
from arte import img, story, check, REPO
from PIL import Image
def escurece(im, ini=0.3, forca=0.95):
    w,h=im.size; m=Image.new('L',(1,h))
    for y in range(h): m.putpixel((0,y), int(255*forca*min(1,max(0,(y/h-ini)/0.3))))
    return Image.composite(Image.new('RGB',im.size,(8,14,12)), im, m.resize((w,h)))
O = REPO + '/fila/2026-12-02/'
A = (['Cortina', 'motorizada', 'nasce na obra.'], ['Noite de filme:', 'telão ou TV?'])
for t in A: check(t, 'story')
story(escurece(img('automacao/planob/img_1129/hb_obra.jpg')), 'BASTIDOR REAL · DICA RÁPIDA', A[0],
      'Ponto de energia no forro, antes de fechar.', O + 'story_15h_1.jpg')
story(img('automacao/planob/img_1129/telao.jpg'), 'ENQUETE · RESPONDE NO DIRECT', A[1],
      'Responde no direct: telão · TV', O + 'story_21h_1.jpg')
