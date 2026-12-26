"""Fila 29/12 (terça, temporada) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-26_lote.json).
09h AUTOMAÇÃO ar ligado antes de chegar da praia; feed AUTOMAÇÃO cena "Bom dia" (cortina abre com o mar);
15h enquete ar no 23 ou no 20; carrossel SEGURANÇA/REDE "4 checagens antes de viajar na virada."; 21h enquete virada em casa ou no mar.
Sem Reel (vídeo pela API segue com erro interno na MOVE; Reels da série em corte saem pelo app do João)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n, crop=None): return img('automacao/planob/img_ia/' + n + '.jpg', crop)
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-29/'; os.makedirs(O, exist_ok=True)
st(f('d29_st09'), 'TEMPORADA · AUTOMAÇÃO', ['Saiu da praia?', 'O ar já ligou.'], 'Pelo app, no caminho: chega e a sala está fresca.', O + 'story_09h_1.jpg')
t = ['Bom dia', 'com vista.']; check(t, 'feed')
feed(f('d29_feed'), 'AUTOMAÇÃO · CENA BOM DIA', t, 'No horário certo, a cortina abre devagar e o mar entra.', O + 'feed.jpg')
story(f('d29_feed'), 'NO FEED AGORA', t, 'A cortina que abre sozinha para o mar.', O + 'story_feed.jpg')
st(f('d29_st15'), 'ENQUETE · VERÃO', ['Calor de 35 °C:', 'ar no 23 ou no 20?'], 'Responde no direct: 23 · 20', O + 'story_15h_1.jpg')
N = 5
slide(f('d29_c1'), None, 'VIAGEM DE VIRADA', ['4 checagens', 'antes de', 'fechar a porta.'], 'Arrasta: a casa cuida de si|enquanto você brinda longe', O + 'carrossel_1.jpg', 1, N)
story3d(f('d29_c1'), 'NOVO CARROSSEL NO FEED', ['4 checagens antes', 'de viajar na virada.'], 'Fechadura, câmera, nobreak e água: tudo no celular.', O + 'story_carrossel.jpg')
slide(f('d29_c2'), '01', 'FECHADURA DIGITAL', ['Senha só', 'para o caseiro.'], 'Senha temporária que vale nos|dias combinados e depois expira.', O + 'carrossel_2.jpg', 2, N)
slide(f('d29_c3'), '02', 'CÂMERA COM ALERTA', ['Aviso na hora,', 'não depois.'], 'Movimento à noite? O celular|avisa e mostra a imagem ao vivo.', O + 'carrossel_3.jpg', 3, N)
slide(f('d29_c4'), '03', 'NOBREAK NO RACK', ['Caiu a luz,', 'a câmera segue.'], 'Internet, gravador e câmeras|ligados mesmo sem energia.', O + 'carrossel_4.jpg', 4, N)
slide(f('d29_c5', (0, 0.42, 1, 1)), '04', 'SENSOR DE VAZAMENTO', ['Pingou?', 'O celular sabe.'], 'Sensor no piso avisa vazamento|antes de virar estrago.', O + 'carrossel_5.jpg', 5, N)
st(f('d29_st21'), 'ENQUETE · VIRADA', ['Ano-novo:', 'em casa ou no mar?'], 'Responde no direct: casa · lancha', O + 'story_21h_1.jpg')
print('ok 29')
