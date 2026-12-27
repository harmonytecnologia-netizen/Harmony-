"""Fila 30/12 (quarta, véspera da virada) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-27_lote.json).
09h SOM área gourmet pronta para a festa; feed AUTOMAÇÃO piscina e jardim acendem na virada;
15h enquete fogos × playlist; carrossel CINEMA "Dia 1º é dia de cinema. 4 ajustes."; 21h enquete 1ª música de 2027.
Sem Reel (30/12 reservado ao teste 'casa em corte', postado pelo João no app; vídeo pela API com erro na MOVE)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n, crop=None): return img('automacao/planob/img_ia/' + n + '.jpg', crop)
def esc(im, a=0.85):  # escurece a metade de baixo (toalha branca atrás do texto)
    from PIL import Image
    w, h = im.size; g = Image.linear_gradient('L').resize((w, h)).point(lambda v: int(max(0, v - 70) * 255 / 185 * a))
    return Image.composite(Image.new('RGB', im.size, (8, 14, 12)), im, g)
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-30/'; os.makedirs(O, exist_ok=True)
st(esc(f('d30_st09')), 'VÉSPERA · SOM', ['Amanhã é festa.', 'O som já foi testado?'], 'Testa hoje cada ambiente: volume, playlist e caixa por caixa.', O + 'story_09h_1.jpg')
t = ['Meia-noite:', 'a piscina acende.']; check(t, 'feed')
feed(f('d30_feed'), 'AUTOMAÇÃO · CENA VIRADA', t, 'Piscina, deck e jardim entram juntos, num toque ou no horário.', O + 'feed.jpg')
story(f('d30_feed'), 'NO FEED AGORA', t, 'Uma cena de luz para a virada do ano.', O + 'story_feed.jpg')
st(f('d30_st15'), 'ENQUETE · VIRADA', ['Meia-noite:', 'fogos ou playlist?'], 'Responde no direct: fogos · playlist', O + 'story_15h_1.jpg')
N = 5
slide(f('d30_c1'), None, 'DIA 1º DE JANEIRO', ['Dia de cinema.', '4 ajustes', 'antes do play.'], 'Arrasta: a sessão do feriado|fica com cara de cinema de verdade', O + 'carrossel_1.jpg', 1, N)
story3d(f('d30_c1'), 'NOVO CARROSSEL NO FEED', ['Dia 1º é dia de cinema.', '4 ajustes antes do play.'], 'Blackout, altura da tela, subwoofer e luz de degrau.', O + 'story_carrossel.jpg')
slide(f('d30_c2'), '01', 'BLACKOUT DE VERDADE', ['Filme de dia', 'pede escuro.'], 'Cortina blackout motorizada fecha|junto com a cena "Cinema".', O + 'carrossel_2.jpg', 2, N)
slide(f('d30_c3'), '02', 'ALTURA DA TELA', ['Tela na altura', 'dos olhos.'], 'O centro da tela perto dos olhos|de quem está sentado: sem dor no pescoço.', O + 'carrossel_3.jpg', 3, N)
slide(f('d30_c4'), '03', 'SUBWOOFER', ['Fora do canto,', 'grave limpo.'], 'No canto o grave embola. Testar|posições até o grave ficar firme.', O + 'carrossel_4.jpg', 4, N)
slide(f('d30_c5'), '04', 'LUZ DE DEGRAU', ['Escuro, mas', 'sem tropeço.'], 'LED baixo no degrau: dá pra levantar|sem acender a sala inteira.', O + 'carrossel_5.jpg', 5, N)
st(f('d30_st21'), 'ENQUETE · 2027', ['1ª música de 2027:', 'animada ou calma?'], 'Responde no direct: animada · calma', O + 'story_21h_1.jpg')
print('ok 30')
