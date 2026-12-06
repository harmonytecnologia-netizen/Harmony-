"""Fila 08/12 (terça) REFEITA em 06/12 pela regra visual do João: só imagens ultrarrealistas do ChatGPT.
Tema AUTOMAÇÃO + LED: cena "Boa noite" e LED sem pontinho."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-08/'; os.makedirs(O, exist_ok=True)
st(f('d08_st09'), 'TERÇA · LUZ NA MARCENARIA', ['O café já sai', 'com luz certa.'], 'LED embutido sob o armário.', O + 'story_09h_1.jpg')
t = ['LED sem pontinho', 'aparente.']; check(t, 'feed')
feed(f('d08_feed'), 'DETALHE · PERFIL DE LED', t, 'Perfil embutido + difusor: só a linha de luz.', O + 'feed.jpg')
story(f('d08_feed'), 'NO FEED AGORA', t, 'Perfil embutido + difusor: só a linha de luz.', O + 'story_feed.jpg')
st(f('d08_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Interruptor comum', 'ou teclado de cenas?'], 'Responde no direct: comum · cenas', O + 'story_15h_1.jpg')
N = 5
slide(f('d08_c1'), None, 'CENA BOA NOITE', ['9 luzes,', '1 toque.'], 'Arrasta: o que a casa faz|quando você vai dormir', O + 'carrossel_1.jpg', 1, N)
story3d(f('d08_c1'), 'NOVO CARROSSEL NO FEED', ['9 luzes,', '1 toque.'], 'Cena "Boa noite" na automação.', O + 'story_carrossel.jpg')
slide(f('d08_c2'), '01', 'CAMINHO ACESO', ['Luz baixa', 'no corredor.'], 'Balizador no rodapé fica aceso:|ninguém tropeça e ninguém acorda.', O + 'carrossel_2.jpg', 2, N)
slide(f('d08_c3'), '02', 'CORTINA', ['A cortina fecha', 'sozinha.'], 'Motor no trilho embutido na sanca:|sem puxar, sem luz da rua no quarto.', O + 'carrossel_3.jpg', 3, N)
slide(f('d08_c4'), '03', 'QUADRO ORGANIZADO', ['Tudo no quadro,', 'nada na parede.'], 'Módulos no trilho, cabos identificados:|manutenção sem quebrar nada.', O + 'carrossel_4.jpg', 4, N)
slide(f('d08_c5'), '04', 'RESULTADO', ['Boa noite,', 'casa.'], 'Tudo pensado antes do gesso.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d08_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Terça à noite:', 'jantar em casa?'], 'Responde no direct: em casa · fora', O + 'story_21h_1.jpg')
print('ok 08')
