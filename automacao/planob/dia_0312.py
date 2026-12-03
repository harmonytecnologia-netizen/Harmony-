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
if k == 'resto':
    from carrossel_3d import slide, story3d, VERM
    def f(n): return img('automacao/planob/img_1203/' + n)
    # 15h: teaser do Reel das 19h (obra real boliche Itapema)
    T = ['Achou a caixa', 'de som?']; check(T, 'story')
    story(f('boliche_b6_3.jpg'), 'BASTIDOR REAL · ITAPEMA', T, 'Obra nova no Reel das 19h. Fica de olho.', O + 'story_15h_1.jpg')
    # 19h: carrossel obra real Mariscal
    N = 6
    slide(f('mar_bancada.jpg'), None, 'OBRA REAL · MARISCAL, BOMBINHAS', ['4 furos que a', 'pedra não perdoa.'], 'Arrasta: o que entra no projeto antes|da marmoraria cortar a bancada', O + 'carrossel_1.jpg', 1, N)
    story3d(f('mar_bancada.jpg'), 'NOVO CARROSSEL NO FEED', ['4 furos que', 'a pedra não', 'perdoa.'], 'Obra real em Mariscal, Bombinhas.', O + 'story_carrossel.jpg')
    slide(f('mar_pontos.jpg'), '01', 'ANTES DO REVESTIMENTO', ['Cada ponto', 'marcado na parede.'], 'Caixa, altura e eixo definidos antes:|depois do mármore, não tem volta.', O + 'carrossel_2.jpg', 2, N)
    slide(f('mar_branco_touch.jpg'), '02', 'INTERRUPTOR NA PEDRA', ['Recorte no eixo', 'do veio, não no olho.'], 'A marmoraria corta pela planta da MOVE|e o espelho fecha rente, sem sobra.', O + 'carrossel_3.jpg', 3, N)
    slide(f('mar_popup.jpg'), '03', 'TOMADA NA BANCADA', ['Some quando', 'não está em uso.'], 'Tomada embutida com tampa: furo redondo|exato, medido com o modelo em mãos.', O + 'carrossel_4.jpg', 4, N)
    slide(f('mar_touch_tomada.jpg'), '04', 'TOMADA + TECLADO', ['Tudo no mesmo', 'vidro preto.'], 'Uma caixa só, um recorte só:|menos furo, menos risco de trincar.', O + 'carrossel_5.jpg', 5, N)
    slide(f('mar_keypad_longe.jpg'), None, 'O RESULTADO', ['Pedra limpa,', 'casa inteligente.'], 'Mande a planta da sua obra|pelo direct antes da pedra chegar.', O + 'carrossel_6.jpg', 6, N)
    # 21h: enquete
    T = ['Quinta à noite:', 'boliche ou cinema?']; check(T, 'story')
    story(f('boliche_b6_10.jpg'), 'ENQUETE · OBRA REAL ITAPEMA', T, 'Responde no direct: boliche · cinema em casa', O + 'story_21h_1.jpg')
