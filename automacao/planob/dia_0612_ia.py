"""Fila 06/12 (domingo) 19h e 21h REFEITOS em 06/12 pela regra visual do João (sai o carrossel de quadros de vídeo)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-06/'
N = 5
slide(f('d07_c1'), None, 'SOM NO FORRO', ['4 detalhes que', 'o gesso esconde.'], 'Arrasta: o que faz a caixa|sumir e o som aparecer', O + 'carrossel_1.jpg', 1, N)
story3d(f('d07_c1'), 'NOVO CARROSSEL NO FEED', ['4 detalhes que', 'o gesso', 'esconde.'], 'Som que some no forro.', O + 'story_carrossel.jpg')
slide(f('d07_c3'), '01', 'CAIXA FECHADA', ['Fundo fechado', 'atrás da caixa.'], 'O grave não se perde no forro|e não vaza para o vizinho de cima.', O + 'carrossel_2.jpg', 2, N)
slide(f('d07_c4'), '02', 'RECORTE NO GABARITO', ['Furo redondo,', 'borda perfeita.'], 'Gabarito e serra copo do tamanho certo:|a moldura fecha sem massa nem remendo.', O + 'carrossel_3.jpg', 3, N)
slide(f('d07_c2'), '03', 'CABO CERTO', ['Bitola certa,', 'som sem perda.'], 'Cabo de caixa grosso o bastante para|a distância: o volume não cai no fim da linha.', O + 'carrossel_4.jpg', 4, N)
slide(f('d07_c5'), '04', 'RESULTADO', ['O som chega,', 'a caixa some.'], 'Tudo decidido com o forro aberto.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d07_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Domingo à noite:', 'filme ou série?'], 'Responde no direct: filme · série', O + 'story_21h_1.jpg')
print('ok 06')
