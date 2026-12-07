"""Fila 10/12 (quinta) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-07_lote.json).
Feed/09h/15h: SEGURANÇA (fechadura digital, portão). Carrossel: AUTOMAÇÃO cena Cheguei. Reel 12h: cena Cinema (animacoes/reel_cena_cinema). 21h: cinema."""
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
slide(f('d10_k1'), None, 'CENA CHEGUEI', ['1 toque,', 'a casa acorda.'], 'Arrasta: o que acontece|quando você abre a porta', O + 'carrossel_1.jpg', 1, N)
story3d(f('d10_k1'), 'NOVO CARROSSEL NO FEED', ['1 toque,', 'a casa acorda.'], 'Cena "Cheguei" na automação.', O + 'story_carrossel.jpg')
slide(f('d10_k2'), '01', 'LUZ', ['As luzes acendem', 'na cena certa.'], 'Sanca, pendentes e abajur juntos:|nada de 6 interruptores.', O + 'carrossel_2.jpg', 2, N)
slide(f('d10_k3'), '02', 'MÚSICA', ['A playlist', 'começa baixinho.'], 'Som embutido no forro,|no volume que você escolheu.', O + 'carrossel_3.jpg', 3, N)
slide(f('d10_k4'), '03', 'CLIMA', ['O ar já está', 'na temperatura.'], 'Climatização no mesmo toque|(ou ligada no caminho, pelo app).', O + 'carrossel_4.jpg', 4, N)
slide(f('d10_k5'), None, 'RESULTADO', ['Chegar em casa', 'virou um momento.'], 'Cena pensada no projeto.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d10_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Pipoca ou vinho', 'no cinema?'], 'Responde no direct: pipoca · vinho', O + 'story_21h_1.jpg')
print('ok 10')
