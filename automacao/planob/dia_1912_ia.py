"""Fila 19/12 (sábado) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-16_lote.json).
09h AUTOMAÇÃO piscina aquecida pelo app; feed SOM caixa de embutir no banheiro-spa; 15h enquete piscina ou praia;
carrossel SEGURANÇA/AUTOMAÇÃO "Viajou? 4 coisas que a casa faz sozinha"; 21h enquete casa cheia ou a dois. Sem Reel (semana 14–20/12 já tem 4)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-19/'; os.makedirs(O, exist_ok=True)
st(f('d19_st09'), 'SÁBADO · PISCINA', ['A água já', 'está no ponto.'], 'Aquecimento ligado pelo app, antes de você descer.', O + 'story_09h_1.jpg')
t = ['Som no spa,', 'sem caixinha.']; check(t, 'feed')
feed(f('d19_feed'), 'SOM AMBIENTE', t, 'Caixa de embutir própria para umidade, no forro.', O + 'feed.jpg')
story(f('d19_feed'), 'NO FEED AGORA', t, 'A música entra no banho sem nada à vista.', O + 'story_feed.jpg')
st(f('d19_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Sábado de sol:', 'piscina ou praia?'], 'Responde no direct: piscina · praia', O + 'story_15h_1.jpg')
N = 5
slide(f('d19_c1'), None, 'SEGURANÇA · VIAGEM', ['Viajou?', 'A casa se cuida', 'sozinha.'], 'Arrasta: 4 coisas que ela faz|enquanto você está fora', O + 'carrossel_1.jpg', 1, N)
story3d(f('d19_c1'), 'NOVO CARROSSEL NO FEED', ['Viajar', 'tranquilo.'], '4 coisas que a casa faz sozinha.', O + 'story_carrossel.jpg')
slide(f('d19_c2'), '01', 'CÂMERA COM ALERTA', ['Viu alguém,', 'você fica sabendo.'], 'Alerta no celular só quando importa,|com a imagem na hora.', O + 'carrossel_2.jpg', 2, N)
slide(f('d19_c3'), '02', 'SENHA TEMPORÁRIA', ['A porta abre', 'só para quem deve.'], 'Senha com dia e hora para quem rega|as plantas ou limpa a piscina.', O + 'carrossel_3.jpg', 3, N)
slide(f('d19_c4'), '03', 'SENSOR DE VAZAMENTO', ['Vazou, a água', 'se fecha.'], 'O sensor no piso fecha o registro|motorizado e avisa no app.', O + 'carrossel_4.jpg', 4, N)
slide(img('automacao/planob/img_ia/d19_c5.jpg', crop=(0, 0.09, 1, 0.98)), '04', 'SIMULAÇÃO DE PRESENÇA', ['A luz acende', 'como se você', 'estivesse lá.'], 'Tudo no app, de onde você estiver.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d19_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Sábado à noite:', 'casa cheia ou a dois?'], 'Responde no direct: casa cheia · a dois', O + 'story_21h_1.jpg')
print('ok 19')
