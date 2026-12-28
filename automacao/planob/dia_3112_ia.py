"""Fila 31/12 (quinta, Réveillon) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-28_lote.json).
09h REDE access point no forro (casa cheia); feed SEGURANÇA portão + videoporteiro pelo celular;
15h enquete ceia dentro × varanda; carrossel SOM "Festa em 3 ambientes. 4 regras do som por zonas."; 21h Feliz 2027.
Sem Reel (vídeo pela API segue com erro na MOVE; 03/01 reservado ao teste 'casa em corte')."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n, crop=None): return img('automacao/planob/img_ia/' + n + '.jpg', crop)
def esc(im, a=0.85):
    from PIL import Image
    w, h = im.size; g = Image.linear_gradient('L').resize((w, h)).point(lambda v: int(max(0, v - 70) * 255 / 185 * a))
    return Image.composite(Image.new('RGB', im.size, (8, 14, 12)), im, g)
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-31/'; os.makedirs(O, exist_ok=True)
st(esc(f('d31_st09')), 'RÉVEILLON · REDE', ['Casa cheia hoje.', 'O Wi-Fi aguenta?'], 'Access point no forro: sinal forte em cada ambiente.', O + 'story_09h_1.jpg')
t = ['Visita chegando?', 'Abre pelo celular.']; check(t, 'feed')
feed(esc(f('d31_feed'), 0.7), 'SEGURANÇA · VIRADA', t, 'Você vê quem chegou e abre sem sair da festa.', O + 'feed.jpg')
story(esc(f('d31_feed'), 0.7), 'NO FEED AGORA', t, 'Portão e videoporteiro na palma da mão.', O + 'story_feed.jpg')
st(esc(f('d31_st15'), 0.7), 'ENQUETE · CEIA', ['Ceia de hoje:', 'dentro ou na varanda?'], 'Responde no direct: dentro · varanda', O + 'story_15h_1.jpg')
N = 5
slide(f('d31_c1'), None, 'RÉVEILLON EM CASA', ['Festa em 3 ambientes.', '4 regras', 'do som.'], 'Arrasta: cada espaço com o som|na medida certa, sem briga de volume', O + 'carrossel_1.jpg', 1, N)
story3d(f('d31_c1'), 'NOVO CARROSSEL NO FEED', ['Festa em 3 ambientes.', '4 regras do som.'], 'Uma zona por ambiente, jardim, controle e silêncio.', O + 'story_carrossel.jpg')
slide(f('d31_c2'), '01', 'UMA ZONA POR AMBIENTE', ['Cada espaço,', 'seu volume.'], 'Living, varanda e piscina em zonas|separadas: ninguém precisa gritar.', O + 'carrossel_2.jpg', 2, N)
slide(f('d31_c3'), '02', 'JARDIM E PISCINA', ['Caixa externa', 'de verdade.'], 'Feita para sol, chuva e maresia,|escondida entre as plantas.', O + 'carrossel_3.jpg', 3, N)
slide(f('d31_c4'), '03', 'CONTROLE NA MÃO', ['Um toque', 'por zona.'], 'Teclado na parede ou app:|cada ambiente com sua música.', O + 'carrossel_4.jpg', 4, N)
slide(f('d31_c5'), '04', 'ZONA DO SILÊNCIO', ['Criança dormindo,', 'festa seguindo.'], 'Quarto fora da zona da festa|e porta maciça: o som não entra.', O + 'carrossel_5.jpg', 5, N)
st(esc(f('d31_st21'), 0.7), 'FELIZ 2027', ['Que 2027 comece', 'bem acompanhado.'], 'Obrigado por estar com a MOVE em 2026.', O + 'story_21h_1.jpg')
print('ok 31')
