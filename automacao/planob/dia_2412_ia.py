"""Fila 24/12 (quinta, véspera) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-21_lote.json).
09h AUTOMAÇÃO adega; feed REDE/CINEMA videochamada na TV; 15h enquete luz da árvore; carrossel CINEMA "4 jeitos de
sumir com a TV."; 21h enquete presentes. 12h Reel AUTOMAÇÃO "Sol na TV às 4 da tarde?" (animacoes/reel_cortina_sol)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-24/'; os.makedirs(O, exist_ok=True)
st(f('d24_st09'), 'VÉSPERA · AUTOMAÇÃO', ['O espumante já', 'está no ponto.'], 'Adega com sensor: esquentou, o celular avisa.', O + 'story_09h_1.jpg')
t = ['Quem está longe', 'brinda junto.']; check(t, 'feed')
feed(f('d24_feed'), 'REDE · CINEMA', t, 'Videochamada na TV grande, com câmera e cabo de rede.', O + 'feed.jpg')
story(f('d24_feed'), 'NO FEED AGORA', t, 'A família inteira na tela grande, sem travar.', O + 'story_feed.jpg')
st(f('d24_st15'), 'ENQUETE · VÉSPERA', ['Luz da árvore:', 'piscando ou fixa?'], 'Responde no direct: piscando · fixa', O + 'story_15h_1.jpg')
N = 5
slide(f('d24_c1'), None, 'TV QUE SOME', ['4 jeitos de', 'sumir com', 'a TV.'], 'Arrasta: tem uma TV|escondida em cada sala', O + 'carrossel_1.jpg', 1, N)
story3d(f('d24_c1'), 'NOVO CARROSSEL NO FEED', ['4 jeitos de', 'sumir com a TV.'], 'A sala fica limpa, o cinema aparece na hora.', O + 'story_carrossel.jpg')
slide(f('d24_c2'), '01', 'ATRÁS DO ESPELHO', ['Desligou,', 'virou espelho.'], 'Espelho próprio para TV: a imagem|passa, a tela apagada some.', O + 'carrossel_2.jpg', 2, N)
slide(f('d24_c3'), '02', 'DENTRO DO MÓVEL', ['Sobe na hora', 'do filme.'], 'Elevador motorizado no móvel:|um toque sobe, outro guarda.', O + 'carrossel_3.jpg', 3, N)
slide(f('d24_c4'), '03', 'PAINEL DE CORRER', ['O ripado desliza', 'e revela a tela.'], 'Trilho embutido na marcenaria,|manual ou motorizado.', O + 'carrossel_4.jpg', 4, N)
slide(f('d24_c5'), '04', 'NO FORRO', ['Desce do gesso', 'e volta.'], 'Pede reforço na laje antes do forro.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d24_st21'), 'ENQUETE · É HOJE', ['Presentes: hoje', 'ou amanhã cedo?'], 'Responde no direct: hoje · amanhã', O + 'story_21h_1.jpg')
print('ok 24')
