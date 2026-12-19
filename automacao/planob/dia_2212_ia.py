"""Fila 22/12 (terça) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-19_lote.json).
09h AUTOMAÇÃO portão pelo app; feed AUTOMAÇÃO teclado de cenas; 15h enquete alarme × câmera;
carrossel SOM "3 ambientes, 3 músicas, 1 app." (som por zonas); 21h enquete fim de ano.
12h Reel SEGURANÇA "3h da manhã. Alguém no jardim?" (animacoes/reel_alarme_luz)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-22/'; os.makedirs(O, exist_ok=True)
st(f('d22_st09'), 'TERÇA · AUTOMAÇÃO', ['O portão abre', 'antes de você parar.'], 'Pelo app ou pelo controle do carro, sem descer na chuva.', O + 'story_09h_1.jpg')
t = ['6 interruptores', 'viram 1 teclado.']; check(t, 'feed')
feed(f('d22_feed'), 'AUTOMAÇÃO · CENAS', t, 'Cada tecla é uma cena: chegar, jantar, cinema, dormir.', O + 'feed.jpg')
story(f('d22_feed'), 'NO FEED AGORA', t, 'Um toque e a casa inteira muda de clima.', O + 'story_feed.jpg')
st(f('d22_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Casa de praia:', 'alarme ou câmera?'], 'Responde no direct: alarme · câmera · os dois', O + 'story_15h_1.jpg')
N = 5
slide(f('d22_c1'), None, 'SOM POR ZONAS', ['3 ambientes,', '3 músicas,', '1 app.'], 'Arrasta: cada cômodo|com o seu som', O + 'carrossel_1.jpg', 1, N)
story3d(f('d22_c1'), 'NOVO CARROSSEL NO FEED', ['3 ambientes,', '3 músicas, 1 app.'], 'Som por zonas, sem caixa à vista.', O + 'story_carrossel.jpg')
slide(f('d22_c2'), '01', 'COZINHA', ['Podcast no café', 'da manhã.'], 'Volume baixo na cozinha|sem acordar quem dorme.', O + 'carrossel_2.jpg', 2, N)
slide(f('d22_c3'), '02', 'VARANDA', ['Playlist alta', 'no churrasco.'], 'Caixas no forro de madeira:|som espalhado, sem gritar.', O + 'carrossel_3.jpg', 3, N)
slide(f('d22_c4'), '03', 'SUÍTE', ['Silêncio ou', 'som para dormir.'], 'Cada zona liga, desliga e muda|de volume sem mexer nas outras.', O + 'carrossel_4.jpg', 4, N)
slide(f('d22_c5'), '04', 'NO RACK', ['Um amplificador,', 'várias zonas.'], 'Tudo pelo celular. Mande a planta|pelo direct e a gente projeta.', O + 'carrossel_5.jpg', 5, N)
st(f('d22_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Fim de ano:', 'viaja ou recebe?'], 'Responde no direct: viajo · recebo em casa', O + 'story_21h_1.jpg')
print('ok 22')
