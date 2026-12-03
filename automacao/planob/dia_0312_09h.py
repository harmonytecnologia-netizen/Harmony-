"""Emergência 03/12 rodada 09h: 1 story próprio com quadro real de obra nunca publicado."""
from arte import img, story, check, REPO
from PIL import Image
def escurece(im, ini=0.3, forca=0.95):
    w,h=im.size; m=Image.new('L',(1,h))
    for y in range(h): m.putpixel((0,y), int(255*forca*min(1,max(0,(y/h-ini)/0.3))))
    return Image.composite(Image.new('RGB',im.size,(8,14,12)), im, m.resize((w,h)))
O = REPO + '/fila/2026-12-03/'
import os; os.makedirs(O, exist_ok=True)
T = ['Som e energia', 'nunca no mesmo', 'eletroduto.']
check(T, 'story')
story(escurece(img('automacao/planob/obra_quadro_15.jpg')), 'BASTIDOR REAL · DICA RÁPIDA', T,
      'Junto da energia, o som chia.', O + 'story_09h_1.jpg')
