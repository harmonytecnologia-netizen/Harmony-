"""Fila 11/12 (sexta) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-08_lote.json).
09h SOM área gourmet; feed/15h AUTOMAÇÃO cortina; carrossel SOM por zonas; Reel 12h SOM "Onde estão as caixas?" (animacoes/reel_onde_caixas); 21h vinil."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-11/'; os.makedirs(O, exist_ok=True)
st(f('d11_st09'), 'SEXTA · ÁREA GOURMET', ['Sexta: a música', 'já está no forro.'], 'Som embutido, volume na parede.', O + 'story_09h_1.jpg')
t = ['A cortina fecha', 'com o sol.']; check(t, 'feed')
feed(f('d11_feed'), 'AUTOMAÇÃO · CORTINA MOTORIZADA', t, 'No horário certo, sem ninguém apertar nada.', O + 'feed.jpg')
story(f('d11_feed'), 'NO FEED AGORA', t, 'Cortina no horário do sol.', O + 'story_feed.jpg')
st(f('d11_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Cortina: no horário', 'ou no botão?'], 'Responde no direct: horário · botão', O + 'story_15h_1.jpg')
N = 5
slide(f('d11_c1'), None, 'SOM POR ZONAS', ['4 ambientes,', '1 música só?'], 'Arrasta: cada ambiente|com a sua música', O + 'carrossel_1.jpg', 1, N)
story3d(f('d11_c1'), 'NOVO CARROSSEL NO FEED', ['4 ambientes,', '1 música só?'], 'Som por zonas na sua casa.', O + 'story_carrossel.jpg')
slide(f('d11_c2'), '01', 'GOURMET', ['Churrasco com', 'som animado.'], 'Volume mais alto onde|a festa acontece.', O + 'carrossel_2.jpg', 2, N)
slide(f('d11_c3'), '02', 'SUÍTE', ['No quarto,', 'baixinho.'], 'Outra música, outro volume,|sem atrapalhar ninguém.', O + 'carrossel_3.jpg', 3, N)
slide(f('d11_c4'), '03', 'PISCINA', ['Lá fora,', 'som de jardim.'], 'Caixa externa própria|para sol e chuva.', O + 'carrossel_4.jpg', 4, N)
slide(f('d11_c5'), '04', 'CONTROLE', ['Cada zona', 'no seu teclado.'], 'Na parede ou no app.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d11_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Sexta à noite:', 'vinil ou streaming?'], 'Responde no direct: vinil · streaming', O + 'story_21h_1.jpg')
print('ok 11')
