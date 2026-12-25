"""Fila 28/12 (segunda, temporada) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-25_lote.json).
09h SEGURANÇA sensor de abertura na porta de vidro; feed CINEMA telão retrátil na área da piscina;
15h enquete praia de manhã × fim de tarde; carrossel SOM "4 cuidados com o som na maresia."; 21h enquete pôr do sol.
Sem Reel (semana 28/12–03/01: 30/12 e 03/01 reservados ao teste "casa em corte"; vídeo pela API segue com erro)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-28/'; os.makedirs(O, exist_ok=True)
st(f('d28_st09'), 'TEMPORADA · SEGURANÇA', ['Foi pra praia?', 'A porta avisa.'], 'Sensor na porta de vidro: abriu, o celular sabe.', O + 'story_09h_1.jpg')
t = ['Cinema na beira', 'da piscina.']; check(t, 'feed')
feed(f('d28_feed'), 'CINEMA EXTERNO · TEMPORADA', t, 'Telão retrátil no beiral: desce no filme, some no dia.', O + 'feed.jpg')
story(f('d28_feed'), 'NO FEED AGORA', t, 'Telão que desce no beiral e some de dia.', O + 'story_feed.jpg')
st(f('d28_st15'), 'ENQUETE · TEMPORADA', ['Praia de manhã', 'ou fim de tarde?'], 'Responde no direct: manhã · fim de tarde', O + 'story_15h_1.jpg')
N = 5
slide(f('d28_c1'), None, 'SOM NO LITORAL', ['4 cuidados', 'com o som', 'na maresia.'], 'Arrasta: o sal não perdoa|caixa, cabo nem borne', O + 'carrossel_1.jpg', 1, N)
story3d(f('d28_c1'), 'NOVO CARROSSEL NO FEED', ['4 cuidados com o', 'som na maresia.'], 'Caixa, conexão, amplificador e cabo: o que o sal estraga.', O + 'story_carrossel.jpg')
slide(f('d28_c2'), '01', 'CAIXA DE ÁREA EXTERNA', ['Caixa feita', 'para o tempo.'], 'Gabinete vedado, grade que não|enferruja e proteção contra sol.', O + 'carrossel_2.jpg', 2, N)
slide(f('d28_c3'), '02', 'CONEXÃO PROTEGIDA', ['Emenda seca', 'não oxida.'], 'Conexões em caixa de passagem|vedada, nada exposto ao sereno.', O + 'carrossel_3.jpg', 3, N)
slide(f('d28_c4'), '03', 'AMPLIFICADOR DENTRO', ['Eletrônica', 'longe do sal.'], 'Amplificador no rack ventilado,|dentro de casa, não na varanda.', O + 'carrossel_4.jpg', 4, N)
slide(f('d28_c5'), '04', 'CABO NO ELETRODUTO', ['Cabo certo,', 'caminho fechado.'], 'Cabo de bitola certa dentro de|eletroduto até cada caixa.', O + 'carrossel_5.jpg', 5, N)
st(f('d28_st21'), 'ENQUETE · VERÃO', ['Pôr do sol:', 'na areia ou no alto?'], 'Responde no direct: areia · cobertura', O + 'story_21h_1.jpg')
print('ok 28')
