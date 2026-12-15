"""Fila 16/12 (quarta; conteúdo pronto de 13/12 que não foi ao ar) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-10_lote.json).
09h AUTOMAÇÃO irrigação; feed AUTOMAÇÃO LED da escada; 15h SEGURANÇA casa habitada; carrossel REDE "3 sinais"; 21h lareira; Reel 12h SEGURANÇA fechadura (animacoes/reel_fechadura)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-16/'; os.makedirs(O, exist_ok=True)
st(f('d13_st09'), 'QUARTA · JARDIM', ['O jardim se rega', 'sozinho.'], 'Irrigação no horário certo, sem mangueira.', O + 'story_09h_1.jpg')
t = ['A luz te acompanha', 'na escada.']; check(t, 'feed')
feed(f('d13_feed'), 'AUTOMAÇÃO · SENSOR DE PRESENÇA', t, 'Degrau por degrau, só quando alguém passa.', O + 'feed.jpg')
story(f('d13_feed'), 'NO FEED AGORA', t, 'LED no degrau com sensor.', O + 'story_feed.jpg')
st(f('d13_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Na viagem, a casa', 'parece vazia?'], 'Responde no direct: sim · não', O + 'story_15h_1.jpg')
N = 5
slide(f('d13_c1'), None, 'REDE DA CASA', ['3 sinais de que', 'a rede não aguenta.'], 'Arrasta: o problema|quase nunca é a internet', O + 'carrossel_1.jpg', 1, N)
story3d(f('d13_c1'), 'NOVO CARROSSEL NO FEED', ['3 sinais de que', 'a rede não aguenta.'], 'A culpa é da rede da casa.', O + 'story_carrossel.jpg')
slide(f('d13_c2'), '01', 'TV TRAVANDO', ['O filme para', 'no meio.'], 'TV no Wi-Fi longe do roteador.|TV boa merece cabo de rede.', O + 'carrossel_2.jpg', 2, N)
slide(f('d13_c3'), '02', 'CÂMERA OFFLINE', ['A câmera some', 'do celular.'], 'Câmera sem sinal firme não grava|quando mais precisa.', O + 'carrossel_3.jpg', 3, N)
slide(f('d13_c4'), '03', 'WI-FI QUE NÃO CHEGA', ['Cai na varanda', 'e na suíte.'], 'Access point no forro, ligado|por cabo, cobre a casa toda.', O + 'carrossel_4.jpg', 4, N)
slide(f('d13_c5'), '04', 'A SOLUÇÃO', ['Rack organizado,', 'rede que aguenta.'], 'Cabo, switch e nobreak no lugar.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d13_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Quarta à noite:', 'lareira ou cinema?'], 'Responde no direct: lareira · cinema', O + 'story_21h_1.jpg')
print('ok 13')
