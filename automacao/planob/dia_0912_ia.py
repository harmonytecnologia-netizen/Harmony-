"""Fila 09/12 (quarta) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-07_lote.json).
Feed/09h/15h: REDE (Wi-Fi, rack). Carrossel: SOM (surround no home theater). 21h: som no terraço."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n, crop=None): return img('automacao/planob/img_ia/' + n + '.jpg', crop)
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-09/'; os.makedirs(O, exist_ok=True)
st(f('d09_st09'), 'QUARTA · BASTIDOR', ['Rede organizada', 'é rede rápida.'], 'Cada cabo identificado no rack.', O + 'story_09h_1.jpg')
t = ['Wi-Fi que chega', 'na varanda.']; check(t, 'feed')
feed(f('d09_feed', (0, 0, 1, 0.8)), 'REDE · ACCESS POINT', t, 'Ponto no forro: sinal em toda a área.', O + 'feed.jpg')
story(f('d09_feed'), 'NO FEED AGORA', t, 'Ponto no forro: sinal em toda a área.', O + 'story_feed.jpg')
st(f('d09_st15', (0, 0.05, 0.58, 1)), 'ENQUETE · RESPONDE NO DIRECT', ['Sua chamada de vídeo', 'trava em casa?'], 'Responde no direct: trava · não trava', O + 'story_15h_1.jpg')
N = 5
slide(f('d09_c1'), None, 'HOME THEATER', ['Surround: 60 cm', 'acima do ouvido.'], 'Arrasta: 3 regras de posição|que mudam o filme', O + 'carrossel_1.jpg', 1, N)
story3d(f('d09_c1'), 'NOVO CARROSSEL NO FEED', ['Surround: 60 cm', 'acima do ouvido.'], 'Posição certa muda o filme.', O + 'story_carrossel.jpg')
slide(f('d09_c2'), '01', 'ALTURA', ['Acima da cabeça,', 'não na altura dela.'], 'De 60 cm a 1 m acima do ouvido|de quem está sentado.', O + 'carrossel_2.jpg', 2, N)
slide(f('d09_c3'), '02', 'POSIÇÃO', ['Ao lado,', 'um pouco atrás.'], 'Nas laterais, levemente atrás do sofá:|o som envolve, não aponta.', O + 'carrossel_3.jpg', 3, N)
slide(f('d09_c4'), '03', 'SUBWOOFER', ['O grave', 'não tem lado.'], 'Canto ou ao lado do rack:|o ajuste final é feito na medição.', O + 'carrossel_4.jpg', 4, N)
slide(f('d09_c5'), None, 'RESULTADO', ['O filme acontece', 'em volta de você.'], 'Posição definida antes do gesso.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d09_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Cobertura à noite:', 'música ou silêncio?'], 'Responde no direct: música · silêncio', O + 'story_21h_1.jpg')
print('ok 09')
