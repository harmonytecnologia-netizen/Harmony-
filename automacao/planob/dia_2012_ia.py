"""Fila 20/12 (domingo) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-17_lote.json).
09h AUTOMAÇÃO cortina do quarto; feed AUTOMAÇÃO luz de Natal do jardim; 15h enquete churrasco samba × rock;
carrossel SOM área gourmet "Churrasco com som que não grita."; 21h enquete filme de Natal. Sem Reel (semana 14–20/12 já tem 4)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-20/'; os.makedirs(O, exist_ok=True)
st(f('d20_st09'), 'DOMINGO · AUTOMAÇÃO', ['Domingo sem', 'despertador.'], 'A cortina abre devagar, na hora que você escolheu.', O + 'story_09h_1.jpg')
t = ['O Natal acende', 'sozinho.']; check(t, 'feed')
feed(f('d20_feed'), 'AUTOMAÇÃO · NATAL', t, 'A luz do jardim liga no pôr do sol e desliga à meia-noite.', O + 'feed.jpg')
story(f('d20_feed'), 'NO FEED AGORA', t, 'Sem tomada, sem timer, sem esquecer ligado.', O + 'story_feed.jpg')
st(f('d20_st15'), 'DOMINGO · ENQUETE', ['Churrasco:', 'samba ou rock?'], 'Responde no direct: samba · rock', O + 'story_15h_1.jpg')
N = 5
slide(f('d20_c1'), None, 'SOM · ÁREA GOURMET', ['Churrasco com', 'som que', 'não grita.'], 'Arrasta: 4 cuidados para a música|e a conversa caberem juntas', O + 'carrossel_1.jpg', 1, N)
story3d(f('d20_c1'), 'NOVO CARROSSEL NO FEED', ['Som que', 'não grita.'], '4 cuidados para a área gourmet.', O + 'story_carrossel.jpg')
slide(f('d20_c2'), '01', 'VÁRIAS CAIXAS, VOLUME BAIXO', ['O som se espalha,', 'ninguém grita.'], 'Caixas distribuídas no forro, cada uma|baixinha, em vez de uma alta no canto.', O + 'carrossel_2.jpg', 2, N)
slide(f('d20_c3'), '02', 'CAIXA PRÓPRIA PARA FORA', ['Feita para sol,', 'chuva e maresia.'], 'No jardim e na piscina, só caixa externa|de verdade. A comum estraga no litoral.', O + 'carrossel_3.jpg', 3, N)
slide(f('d20_c4'), '03', 'VOLUME POR ZONA', ['Gourmet alto,', 'sala baixinha.'], 'Cada ambiente com o seu volume,|tudo no app do celular.', O + 'carrossel_4.jpg', 4, N)
slide(f('d20_c5'), '04', 'GRAVE ESCONDIDO', ['O grave vem', 'do banco.'], 'Subwoofer embutido no mobiliário: grave|cheio sem caixa à vista. Mande a planta.', O + 'carrossel_5.jpg', 5, N)
st(f('d20_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Domingo à noite:', 'filme de Natal?'], 'Responde no direct: já começou · ainda não', O + 'story_21h_1.jpg')
print('ok 20')
