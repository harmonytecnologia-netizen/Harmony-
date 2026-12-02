"""02/12 19h EMERGÊNCIA: carrossel HOME CINEMA × vizinho "Seu grave desce 1 andar?" + story.
Imagens ChatGPT de img_1122 (usadas em 22/11) e img_1118 (18/11) — ambientes conceito."""
import sys, os
R = os.path.abspath(os.path.dirname(__file__) + '/../..'); sys.path.insert(0, R + '/automacao/scripts')
from carrossel_3d import slide, story3d, VERM
from PIL import Image
def f(n): return Image.open(R + '/automacao/planob/' + n).convert('RGB')
O = R + '/fila/2026-12-02/'
slide(f('img_1122/c1.jpg'), None, 'HOME CINEMA · APARTAMENTO', ['Seu grave desce', '1 andar inteiro?'], 'Arrasta: 4 cuidados para o vizinho não ouvir', O + 'carrossel_1.jpg', 1, 6)
story3d(f('img_1122/c1.jpg'), 'NOVO CARROSSEL NO FEED', ['Seu grave', 'desce 1 andar', 'inteiro?'], '4 cuidados para o vizinho não ouvir.', O + 'story_carrossel.jpg')
slide(f('img_1122/c3.jpg'), '01', 'O ERRO MAIS COMUM', ['Sub preso', 'dentro do móvel.'], 'A madeira vibra junto e a laje leva|o grave para o apartamento de baixo.', O + 'carrossel_2.jpg', 2, 6, cor_num=VERM)
slide(f('img_1122/c2.jpg'), '02', 'SUBWOOFER NO CHÃO', ['No piso, sobre', 'tapete ou EVA.'], 'Uma base macia corta a vibração|que passaria direto para a estrutura.', O + 'carrossel_3.jpg', 3, 6)
slide(f('img_1118/st15_forro_caixa.jpg'), '03', 'CAIXA NO FORRO', ['Lã de rocha', 'sobre cada caixa.'], 'Cerca de 1 m² de manta densa em cima|segura o som que escapa pelo gesso.', O + 'carrossel_4.jpg', 4, 6)
slide(f('img_1118/tv_conforto.jpg'), '04', 'CALIBRAÇÃO E SEM TURBO', ['Microfone do', 'receiver primeiro.'], 'Calibra a sala, crossover em 80 Hz e|boost de grave desligado: menos estrondo.', O + 'carrossel_5.jpg', 5, 6)
slide(f('img_1122/c6.jpg'), None, 'O JEITO CERTO', ['Som bom em', 'qualquer volume.'], 'Projeto pensado antes do forro.|Fale com a MOVE pelo direct.', O + 'carrossel_6.jpg', 6, 6)
print('ok')
