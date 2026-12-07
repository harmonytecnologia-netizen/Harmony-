"""Fila 08/12 (terça) REFEITA em 07/12 pela regra visual do João: só imagens ultrarrealistas do ChatGPT
(prompts em automacao/prompts_chatgpt/2026-12-07_lote.json). Feed/09h: LED na marcenaria. 15h e carrossel: SEGURANÇA (câmera). 21h: som no jantar."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-08/'; os.makedirs(O, exist_ok=True)
for x in os.listdir(O):
    if x.endswith('.jpg'): os.remove(O + x)
st(f('d08_st09'), 'TERÇA · LUZ NA MARCENARIA', ['O café já sai', 'com luz certa.'], 'LED embutido sob o armário.', O + 'story_09h_1.jpg')
t = ['LED sem pontinho', 'aparente.']; check(t, 'feed')
feed(f('d08_feed'), 'DETALHE · PERFIL DE LED', t, 'Perfil embutido + difusor: só a linha de luz.', O + 'feed.jpg')
story(f('d08_feed'), 'NO FEED AGORA', t, 'Perfil embutido + difusor: só a linha de luz.', O + 'story_feed.jpg')
st(f('d08_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Câmera na fachada:', 'grava ou avisa?'], 'Responde no direct: grava · avisa', O + 'story_15h_1.jpg')
N = 5
slide(f('d08_c1'), None, 'SEGURANÇA', ['3 erros que deixam', 'a câmera cega.'], 'Arrasta: o que conferimos|antes de entregar', O + 'carrossel_1.jpg', 1, N)
story3d(f('d08_c1'), 'NOVO CARROSSEL NO FEED', ['3 erros que deixam', 'a câmera cega.'], 'Segurança que funciona de verdade.', O + 'story_carrossel.jpg')
slide(f('d08_c2'), '01', 'CABO, NÃO WI-FI', ['Câmera no cabo,', 'não no Wi-Fi.'], 'Cabo de rede por dentro da parede:|imagem estável e energia no mesmo fio.', O + 'carrossel_2.jpg', 2, N)
slide(f('d08_c3'), '02', 'NOBREAK NO RACK', ['Caiu a luz?', 'Continua gravando.'], 'Nobreak segura gravador, switch|e câmeras durante a queda.', O + 'carrossel_3.jpg', 3, N)
slide(f('d08_c4'), '03', 'LUZ NA ENTRADA', ['Escuro demais,', 'imagem de menos.'], 'Luz com sensor de presença:|a câmera enxerga o detalhe.', O + 'carrossel_4.jpg', 4, N)
slide(f('d08_c5'), None, 'RESULTADO', ['Casa vigiada,', 'noite tranquila.'], 'Alerta no celular e gravação contínua.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d08_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Jantar em casa:', 'com música ou sem?'], 'Responde no direct: com · sem', O + 'story_21h_1.jpg')
print('ok 08')
