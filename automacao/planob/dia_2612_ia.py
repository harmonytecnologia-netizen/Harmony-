"""Fila 26/12 (sábado) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-23_lote.json).
09h AUTOMAÇÃO cena "Preguiça"; feed REDE "Mais presentes, mesmo Wi-Fi?" (access point no forro); 15h enquete Réveillon;
carrossel AUTOMAÇÃO/SOM "4 cenas para a virada do ano."; 21h enquete música da virada. Sem Reel (semana 21–27/12 com 5 na fila)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-26/'; os.makedirs(O, exist_ok=True)
st(f('d26_st09'), 'SÁBADO · AUTOMAÇÃO', ['Hoje a cena', 'é preguiça.'], 'Um toque: cortina fechada, luz baixa e o ar no ponto.', O + 'story_09h_1.jpg')
t = ['Mais presentes,', 'mesmo Wi-Fi?']; check(t, 'feed')
feed(f('d26_feed'), 'REDE · DEPOIS DO NATAL', t, 'Access point no forro: sinal forte em cada ambiente.', O + 'feed.jpg')
story(f('d26_feed'), 'NO FEED AGORA', t, 'Aparelho novo pede rede de verdade.', O + 'story_feed.jpg')
st(f('d26_st15'), 'ENQUETE · RÉVEILLON', ['Virada na praia', 'ou em casa?'], 'Responde no direct: praia · casa', O + 'story_15h_1.jpg')
N = 5
slide(f('d26_c1'), None, 'RÉVEILLON EM CASA', ['4 cenas para', 'a virada', 'do ano.'], 'Arrasta: a casa conduz|a festa sozinha', O + 'carrossel_1.jpg', 1, N)
story3d(f('d26_c1'), 'NOVO CARROSSEL NO FEED', ['4 cenas para', 'a virada do ano.'], 'Recepção, jantar, fogos e fim de festa: um toque cada.', O + 'story_carrossel.jpg')
slide(f('d26_c2'), '01', 'CENA RECEPÇÃO', ['Hall aceso,', 'música baixinha.'], 'Quem chega já encontra a casa|pronta, sem caçar interruptor.', O + 'carrossel_2.jpg', 2, N)
slide(f('d26_c3'), '02', 'CENA JANTAR', ['Pendente a 40%,', 'som ambiente.'], 'Luz quente sobre a mesa e a música|no volume da conversa.', O + 'carrossel_3.jpg', 3, N)
slide(f('d26_c4'), '03', 'CENA FOGOS', ['Luz apaga,', 'a cortina abre.'], 'Faltando 1 minuto, a sala escurece|e a vista para o mar aparece.', O + 'carrossel_4.jpg', 4, N)
slide(f('d26_c5'), '04', 'CENA FIM DE FESTA', ['Tudo apaga,', 'portão fecha.'], 'Um toque desliga a casa e arma|o alarme. Mande a planta no direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d26_st21'), 'ENQUETE · MÚSICA DA VIRADA', ['Samba ou', 'eletrônica?'], 'Responde no direct: samba · eletrônica', O + 'story_21h_1.jpg')
print('ok 26')
