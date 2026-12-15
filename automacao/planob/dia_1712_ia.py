"""Fila 17/12 (quinta; conteúdo pronto de 14/12 que não foi ao ar) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-11_lote.json).
09h REDE home office; feed SOM/CINEMA tela que desce do forro; 15h enquete projetor × TV; carrossel AUTOMAÇÃO ar-condicionado pelo app;
21h enquete série ou música; Reel 12h REDE "Seu Wi-Fi mora em cima do rack?" (animacoes/reel_onde_wifi)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-17/'; os.makedirs(O, exist_ok=True)
st(f('d14_st09'), 'QUINTA · HOME OFFICE', ['Chamada de vídeo', 'sem travar.'], 'Wi-Fi vindo do forro, firme na mesa.', O + 'story_09h_1.jpg')
t = ['A tela desce', 'do forro.']; check(t, 'feed')
feed(f('d14_feed'), 'CINEMA EM CASA · TELA MOTORIZADA', t, 'Some quando não é sessão de cinema.', O + 'feed.jpg')
story(f('d14_feed'), 'NO FEED AGORA', t, 'Tela motorizada embutida no forro.', O + 'story_feed.jpg')
st(f('d14_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Cinema em casa:', 'projetor ou TV?'], 'Responde no direct: projetor · TV', O + 'story_15h_1.jpg')
N = 5
slide(f('d14_c1'), None, 'AR-CONDICIONADO NO APP', ['O quarto já está', 'fresco quando', 'você deita.'], 'Arrasta: 3 jeitos de|o ar pensar sozinho', O + 'carrossel_1.jpg', 1, N)
story3d(f('d14_c1'), 'NOVO CARROSSEL NO FEED', ['O quarto já está', 'fresco.'], 'Ar-condicionado que pensa sozinho.', O + 'story_carrossel.jpg')
slide(f('d14_c2'), '01', 'LIGA NO CAMINHO', ['Saiu do trabalho,', 'o ar já liga.'], 'Um toque no app, de onde estiver.|Chega com a casa na temperatura.', O + 'carrossel_2.jpg', 2, N)
slide(f('d14_c3'), '02', 'PORTA ABERTA, AR DESLIGA', ['Abriu a varanda,', 'o ar para.'], 'Sensor na porta de vidro corta o ar|e evita gastar energia à toa.', O + 'carrossel_3.jpg', 3, N)
slide(f('d14_c4'), '03', 'MODO MADRUGADA', ['De madrugada,', 'ele se ajusta.'], 'Sobe 1 ou 2 graus sozinho e|desliga no horário programado.', O + 'carrossel_4.jpg', 4, N)
slide(f('d14_c5'), '04', 'NO PROJETO', ['Pensado antes', 'do gesso.'], 'Integração, sensores e cabo no lugar.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d14_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Quinta à noite:', 'série ou música?'], 'Responde no direct: série · música', O + 'story_21h_1.jpg')
print('ok 14')
