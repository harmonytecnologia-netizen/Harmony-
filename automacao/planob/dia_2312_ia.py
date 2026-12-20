"""Fila 23/12 (quarta) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-20_lote.json).
09h REDE Wi-Fi de convidados; feed AUTOMAÇÃO cena "Ceia"; 15h enquete TV maior × som melhor;
carrossel AUTOMAÇÃO "3 luzes que não cegam de madrugada."; 21h enquete ceia cedo × meia-noite.
12h Reel REDE "A internet cai e ninguém sabe por quê?" (animacoes/reel_rack_rede)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-23/'; os.makedirs(O, exist_ok=True)
st(f('d23_st09'), 'QUARTA · REDE', ['Visita chegou?', 'Wi-Fi sem dar a senha.'], 'Rede de convidados separada: a da casa fica protegida.', O + 'story_09h_1.jpg')
t = ['A ceia tem', 'uma cena.']; check(t, 'feed')
feed(f('d23_feed'), 'AUTOMAÇÃO · CENAS', t, 'Luz baixa, cortina fechada e música no ponto, num toque.', O + 'feed.jpg')
story(f('d23_feed'), 'NO FEED AGORA', t, 'Um toque e a sala de jantar entra no clima.', O + 'story_feed.jpg')
st(f('d23_st15'), 'ENQUETE · PRESENTE DE NATAL', ['TV maior ou', 'som melhor?'], 'Responde no direct: TV · som · os dois', O + 'story_15h_1.jpg')
N = 5
slide(f('d23_c1'), None, 'LUZ DE MADRUGADA', ['3 luzes que', 'não cegam de', 'madrugada.'], 'Arrasta: levantar à noite|sem acender o teto', O + 'carrossel_1.jpg', 1, N)
story3d(f('d23_c1'), 'NOVO CARROSSEL NO FEED', ['3 luzes que não', 'cegam de madrugada.'], 'Levantar à noite sem acordar ninguém.', O + 'story_carrossel.jpg')
slide(f('d23_c2'), '01', 'SOB A CAMA', ['Pisou no chão,', 'a luz acende.'], 'Sensor liga o LED a 10%|e apaga sozinho depois.', O + 'carrossel_2.jpg', 2, N)
slide(f('d23_c3'), '02', 'NO CORREDOR', ['Balizador baixo', 'marca o caminho.'], 'Luz perto do chão guia|sem bater no olho.', O + 'carrossel_3.jpg', 3, N)
slide(f('d23_c4'), '03', 'NO BANHEIRO', ['Espelho a 10%,', 'luz quente.'], 'De madrugada a cena entra|fraca: nada de luz branca.', O + 'carrossel_4.jpg', 4, N)
slide(f('d23_c5'), '04', 'NA CABECEIRA', ['Uma tecla', 'faz tudo isso.'], 'Cena "Madrugada" no teclado.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d23_st21'), 'ENQUETE · AMANHÃ É VÉSPERA', ['Ceia cedo ou', 'à meia-noite?'], 'Responde no direct: cedo · meia-noite', O + 'story_21h_1.jpg')
print('ok 23')
