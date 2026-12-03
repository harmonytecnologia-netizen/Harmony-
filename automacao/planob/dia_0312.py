"""Fila 03/12 (produção diária, PC ligado): obra real cliente em Mariscal (Bombinhas)."""
import sys
from arte import img, feed, story, check, REPO
O = REPO + '/fila/2026-12-03/'
k = sys.argv[1] if len(sys.argv) > 1 else '12h'
if k == '12h':
    T = ['O plástico sai', 'no último dia.']
    check(T, 'feed'); check(T, 'story')
    ph = img('automacao/planob/img_1203/mariscal_keypad.jpg')
    feed(ph, 'OBRA REAL · MARISCAL, BOMBINHAS', T, 'Teclado touch recortado no mármore verde, pronto para as cenas.', O + 'feed.jpg')
    story(ph, 'OBRA REAL · NO FEED AGORA', T, 'Teclado touch no mármore. Toca no post.', O + 'story_feed.jpg')
