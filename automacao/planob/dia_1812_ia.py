"""Fila 18/12 (sexta) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-15_lote.json).
09h SEGURANÇA/LUZ caminho com balizadores; feed SOM/CINEMA projetor que desce do forro; 15h enquete altura da TV; carrossel SOM home cinema
"4 detalhes"; 21h enquete filme ou show; Reel 12h AUTOMAÇÃO cena "Saí de casa" (animacoes/reel_sai_de_casa)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-18/'; os.makedirs(O, exist_ok=True)
st(f('d18_st09'), 'SEXTA · CHEGADA', ['Chegou tarde?', 'O caminho acende.'], 'Balizador com sensor, do portão à porta.', O + 'story_09h_1.jpg')
t = ['O projetor', 'some no forro.']; check(t, 'feed')
feed(f('d18_feed'), 'CINEMA EM CASA', t, 'Desce na hora do filme. Depois, só gesso liso.', O + 'feed.jpg')
story(f('d18_feed'), 'NO FEED AGORA', t, 'Elevador de projetor embutido no forro.', O + 'story_feed.jpg')
st(f('d18_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Sua TV está', 'na altura certa?'], 'Responde no direct: sim · acho que não', O + 'story_15h_1.jpg')
N = 5
slide(f('d18_c1'), None, 'SOM · HOME CINEMA', ['4 detalhes que', 'fazem a sala', 'virar cinema.'], 'Arrasta: o que ninguém vê|e todo mundo sente', O + 'carrossel_1.jpg', 1, N)
story3d(f('d18_c1'), 'NOVO CARROSSEL NO FEED', ['Sala ou', 'cinema?'], '4 detalhes que fazem a diferença.', O + 'story_carrossel.jpg')
slide(f('d18_c2'), '01', 'ESCURO DE VERDADE', ['Luz zero', 'na tela.'], 'Cortina blackout com trilho no forro:|sem fresta, o preto fica preto.', O + 'carrossel_2.jpg', 2, N)
slide(f('d18_c3'), '02', 'TRATAMENTO ACÚSTICO', ['O eco some,', 'a voz aparece.'], 'Painéis de tecido nas paredes certas|deixam o diálogo limpo sem subir o volume.', O + 'carrossel_3.jpg', 3, N)
slide(f('d18_c4'), '03', 'ISOLAMENTO', ['O som fica', 'na sala.'], 'Porta pesada com vedação no batente:|o filme não acorda a casa.', O + 'carrossel_4.jpg', 4, N)
slide(f('d18_c5'), '04', 'NA OBRA', ['Tudo pensado', 'antes do gesso.'], 'Cabos e caixas definidos no projeto.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d18_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Sexta à noite:', 'filme ou show?'], 'Responde no direct: filme · show', O + 'story_21h_1.jpg')
print('ok 18')
