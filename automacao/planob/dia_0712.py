"""Fila 07/12 (segunda) — quadros REAIS nunca publicados (planob/img_1207): Clube Candeias BC (vídeos 08.38.16, 08.38.45, 08.39.56),
posto BC (20260409_200854) e sala de reunião (clientes/VID-20250417-WA0098, tela desfocada)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n, crop=None): return img('automacao/planob/img_1207/' + n + '.jpg', crop)
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-07/'; os.makedirs(O, exist_ok=True)
st(f('c_teto'), 'OBRA REAL · BALNEÁRIO CAMBORIÚ', ['Segunda começa', 'com música.'], 'Caixa no forro, alinhada com a luz.', O + 'story_09h_1.jpg')
t = ['Tela, som e luz', 'na mesma sala.']; check(t, 'feed')
feed(f('reuniao', (0.22, 0.0, 1.0, 0.72)), 'OBRA REAL · SALA DE REUNIÃO', t, 'Sala de reunião: tudo no mesmo projeto.', O + 'feed.jpg')
story(f('reuniao', (0.22, 0.0, 1.0, 0.72)), 'NO FEED AGORA', t, 'Sala de reunião: tudo no mesmo projeto.', O + 'story_feed.jpg')
st(f('p_noite'), 'ENQUETE · RESPONDE NO DIRECT', ['Música no posto:', 'ajuda ou atrapalha?'], 'Responde no direct: ajuda · atrapalha', O + 'story_15h_1.jpg')
N = 5
slide(f('c_lounge'), None, 'CLUBE CANDEIAS · BC', ['2 níveis,', '1 volume certo.'], 'Arrasta: 4 cuidados de som|neste clube em Balneário', O + 'carrossel_1.jpg', 1, N)
story3d(f('c_lounge'), 'NOVO CARROSSEL NO FEED', ['2 níveis,', '1 volume', 'certo.'], 'Obra real: Clube Candeias, BC.', O + 'story_carrossel.jpg')
slide(f('c_mid'), '01', 'CAIXA NO FORRO', ['A caixa some', 'no teto.'], 'Caixa de embutir no eixo dos trilhos|de luz: o som chega, o aparelho não.', O + 'carrossel_2.jpg', 2, N)
slide(f('c_mesas'), '02', 'VOLUME POR ZONA', ['Mesa conversa,', 'lounge anima.'], 'Cada ambiente com o seu volume:|música sem brigar com a conversa.', O + 'carrossel_3.jpg', 3, N)
slide(f('c_escada'), '03', 'VÁRIAS CAIXAS', ['Da escada', 'ao mezanino.'], 'Várias caixas em volume moderado, não|uma só no máximo: som igual em todo canto.', O + 'carrossel_4.jpg', 4, N)
slide(f('c_rest'), '04', 'PROJETO ANTES', ['Pensado antes', 'da inauguração.'], 'Cabo e caixa entram com o forro aberto.|Mande a planta do seu espaço pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('c_pilar'), 'ENQUETE · RESPONDE NO DIRECT', ['Segunda à noite:', 'música ou silêncio?'], 'Responde no direct: música · silêncio', O + 'story_21h_1.jpg')
print('ok 07')
