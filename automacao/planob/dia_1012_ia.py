"""Fila 10/12 (quinta) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-07_lote.json).
Feed/09h/15h: SEGURANÇA (fechadura digital, portão). Carrossel: AUTOMAÇÃO cena Cinema. 21h: cinema."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-10/'; os.makedirs(O, exist_ok=True)
st(f('d10_st09'), 'QUINTA · ENTRADA', ['Chegou a diarista?', 'A senha é só dela.'], 'Acesso temporário na fechadura digital.', O + 'story_09h_1.jpg')
t = ['A porta abre', 'sem chave.']; check(t, 'feed')
feed(f('d10_feed'), 'SEGURANÇA · FECHADURA DIGITAL', t, 'Senha, digital ou app — e o histórico de quem entrou.', O + 'feed.jpg')
story(f('d10_feed'), 'NO FEED AGORA', t, 'Senha, digital ou app.', O + 'story_feed.jpg')
st(f('d10_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Portão pelo celular', 'ou no controle?'], 'Responde no direct: celular · controle', O + 'story_15h_1.jpg')
N = 5
slide(f('d10_c1'), None, 'CENA CINEMA', ['1 toque,', 'a sala vira cinema.'], 'Arrasta: o que a casa faz|quando o filme começa', O + 'carrossel_1.jpg', 1, N)
story3d(f('d10_c2'), 'NOVO CARROSSEL NO FEED', ['1 toque,', 'a sala vira cinema.'], 'Cena "Cinema" na automação.', O + 'story_carrossel.jpg')
slide(f('d10_c2'), '01', 'LUZ', ['A luz desce', 'para 10%.'], 'Só degrau e sanca acesos:|ninguém tropeça, nada reflete na tela.', O + 'carrossel_2.jpg', 2, N)
slide(f('d10_c3'), '02', 'CORTINA', ['O blackout', 'fecha sozinho.'], 'Motor no trilho embutido na sanca:|nenhuma luz da rua na tela.', O + 'carrossel_3.jpg', 3, N)
slide(f('d10_c4'), '03', 'UM BOTÃO', ['Tudo num', 'botão só.'], 'Teclado de cenas na porta da sala:|sem procurar 3 controles.', O + 'carrossel_4.jpg', 4, N)
slide(f('d10_c5'), None, 'RESULTADO', ['Agora é', 'só o filme.'], 'Cena pensada no projeto.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d10_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Pipoca ou vinho', 'no cinema?'], 'Responde no direct: pipoca · vinho', O + 'story_21h_1.jpg')
print('ok 10')
