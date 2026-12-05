"""Fila 08/12 (terça) — quadros REAIS nunca publicados (planob/img_1208): Florianópolis (floripa/VID-20250317-WA0135),
home theater Bombinhas (cliente mariscal/VID_20250801_160226), painel/tela na parede (clientes/VID-20240802-WA0024 e WA0025, tela com marca desfocada),
interruptor no porcelanato (clientes/VID-20250707-WA0019), Clube Candeias (08.38.23), game center Itapema (15.40.43)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n, crop=None): return img('automacao/planob/img_1208/' + n + '.jpg', crop)
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-08/'; os.makedirs(O, exist_ok=True)
st(f('flo'), 'BASTIDOR · A CAMINHO DA OBRA', ['Terça de obra', 'em Florianópolis.'], 'Ponte, estrada e ferramenta no carro.', O + 'story_09h_1.jpg')
t = ['Cinema na sala,', 'testado caixa a caixa.']; check(t, 'feed')
feed(f('mar_tv_b', (0.0, 0.08, 1.0, 0.86)), 'OBRA REAL · BOMBINHAS', t, 'Painel acústico, rack e som: tudo no projeto.', O + 'feed.jpg')
story(f('mar_tv_b'), 'NO FEED AGORA', t, 'Painel acústico, rack e som: tudo no projeto.', O + 'story_feed.jpg')
st(f('lounge_azul'), 'ENQUETE · RESPONDE NO DIRECT', ['À noite: luz azul', 'ou luz quente?'], 'Responde no direct: azul · quente', O + 'story_15h_1.jpg')
N = 5
slide(f('tela_b', (0.0, 0.0, 0.78, 1.0)), None, 'OBRA REAL · TELA NA PAREDE', ['4 cuidados antes', 'de pendurar a tela.'], 'Arrasta: o que a gente resolve|antes de furar a parede', O + 'carrossel_1.jpg', 1, N)
story3d(f('tela_b', (0.0, 0.0, 0.78, 1.0)), 'NOVO CARROSSEL NO FEED', ['4 cuidados', 'antes de', 'pendurar a tela.'], 'Obra real: o que vem antes do furo.', O + 'story_carrossel.jpg')
slide(f('painel_c_b', (0.0, 0.0, 0.62, 1.0)), '01', 'PONTO ATRÁS DA TELA', ['Caixa e cabo', 'antes do reboco.'], 'Energia e sinal chegam por dentro da|parede: nada de fio descendo à mostra.', O + 'carrossel_2.jpg', 2, N)
slide(f('tela_a'), '02', 'REDE NO CABO', ['Cabo de rede', 'chega por dentro.'], 'Tela com cabo não depende do Wi-Fi:|imagem e controle sem travar.', O + 'carrossel_3.jpg', 3, N)
slide(f('painel_a_b'), '03', 'ALTURA E NÍVEL', ['Na linha', 'do olho.'], 'Painel de controle na altura de quem usa|e no nível: medido antes de fixar.', O + 'carrossel_4.jpg', 4, N)
slide(f('marmore'), '04', 'ACABAMENTO', ['Recorte certo', 'no porcelanato.'], 'Furo marcado com gabarito: o acabamento|fecha sem lasca. Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('game'), 'OBRA REAL · ITAPEMA', ['Terça à noite:', 'sinuca ou fliperama?'], 'Responde no direct: sinuca · fliperama', O + 'story_21h_1.jpg')
print('ok 08')
