"""Fila 12/12 (sábado) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-10_lote.json).
09h SOM café de sábado; feed/15h AUTOMAÇÃO luz que acompanha o dia; carrossel SOM subwoofer "3 erros que matam o grave"; 21h adega. Sem Reel (regra 4–5/semana)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-12/'; os.makedirs(O, exist_ok=True)
st(f('d12_st09'), 'SÁBADO · COZINHA', ['Sábado: café com', 'a sua playlist.'], 'Som embutido no forro, nada no balcão.', O + 'story_09h_1.jpg')
t = ['A luz muda', 'com o dia.']; check(t, 'feed')
feed(f('d12_feed'), 'AUTOMAÇÃO · ILUMINAÇÃO', t, 'Branca e suave de manhã, quente à noite. Sozinha.', O + 'feed.jpg')
story(f('d12_feed'), 'NO FEED AGORA', t, 'Luz que acompanha o dia.', O + 'story_feed.jpg')
st(f('d12_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['À noite: luz', 'quente ou branca?'], 'Responde no direct: quente · branca', O + 'story_15h_1.jpg')
N = 5
slide(f('d12_c1'), None, 'SUBWOOFER', ['3 erros que', 'matam o grave.'], 'Arrasta: o sub certo|no lugar certo', O + 'carrossel_1.jpg', 1, N)
story3d(f('d12_c1'), 'NOVO CARROSSEL NO FEED', ['3 erros que', 'matam o grave.'], 'Subwoofer no lugar certo.', O + 'story_carrossel.jpg')
slide(f('d12_c2'), '01', 'NO CANTO, SEM TESTE', ['Canto não', 'é regra.'], 'O canto reforça, mas pode|embolar o grave. Teste a posição.', O + 'carrossel_2.jpg', 2, N)
slide(f('d12_c3'), '02', 'PRESO NO MÓVEL', ['Sub precisa', 'respirar.'], 'Nicho aberto e com folga,|nunca fechado na porta.', O + 'carrossel_3.jpg', 3, N)
slide(f('d12_c4'), '03', 'SEM AJUSTE', ['Corte e fase', 'no receiver.'], 'Crossover perto de 80 Hz|e fase conferida no ouvido.', O + 'carrossel_4.jpg', 4, N)
slide(f('d12_c5'), '04', 'RESULTADO', ['Grave que', 'se sente.'], 'Firme, sem embolar.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d12_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Sábado à noite:', 'vinho em casa?'], 'Responde no direct: em casa · fora', O + 'story_21h_1.jpg')
print('ok 12')
