"""Fila 25/12 (sexta, Natal) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-22_lote.json).
09h AUTOMAÇÃO manhã de Natal; feed SEGURANÇA fechadura com senha para visitas; 15h enquete tarde de Natal; carrossel
REDE/CINEMA "4 detalhes antes de pendurar a TV nova."; 21h enquete filme ou música. 12h Reel SOM "Diálogo do filme some na
sala?" (animacoes/reel_eco_cinema)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-25/'; os.makedirs(O, exist_ok=True)
st(f('d25_st09'), 'FELIZ NATAL · AUTOMAÇÃO', ['A casa acordou', 'antes de você.'], 'A cortina abre com o sol e a árvore segue acesa.', O + 'story_09h_1.jpg')
t = ['Casa cheia,', 'porta sem chave.']; check(t, 'feed')
feed(f('d25_feed'), 'SEGURANÇA · NATAL', t, 'Senha temporária para cada visita, aviso no celular.', O + 'feed.jpg')
story(f('d25_feed'), 'NO FEED AGORA', t, 'Cada visita com sua senha. Acabou a festa, a senha expira.', O + 'story_feed.jpg')
st(f('d25_st15'), 'ENQUETE · TARDE DE NATAL', ['Piscina ou', 'cochilo no ar?'], 'Responde no direct: piscina · cochilo', O + 'story_15h_1.jpg')
N = 5
slide(f('d25_c1'), None, 'GANHOU TV NOVA?', ['4 detalhes antes', 'de pendurar', 'a TV nova.'], 'Arrasta: o que quase|ninguém confere', O + 'carrossel_1.jpg', 1, N)
story3d(f('d25_c1'), 'NOVO CARROSSEL NO FEED', ['4 detalhes antes', 'de pendurar a TV.'], 'Altura, ponto, rack e som: confira antes do furo.', O + 'story_carrossel.jpg')
slide(f('d25_c2'), '01', 'ALTURA', ['Centro da tela', 'na altura do olho.'], 'Sentado no sofá, sem erguer|o queixo. O pescoço agradece.', O + 'carrossel_2.jpg', 2, N)
slide(f('d25_c3'), '02', 'PONTO ATRÁS DO PAINEL', ['Tomada e rede', 'escondidas.'], 'Caixa de passagem atrás da TV:|nenhum fio pendurado à vista.', O + 'carrossel_3.jpg', 3, N)
slide(f('d25_c4'), '03', 'RACK VENTILADO', ['Aparelho fechado', 'esquenta e trava.'], 'Porta ripada ou com frestas:|receiver e roteador respiram.', O + 'carrossel_4.jpg', 4, N)
slide(f('d25_c5'), '04', 'SOM À ALTURA', ['TV fina,', 'som de cinema.'], 'Caixas no forro ou soundbar com sub.|Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d25_st21'), 'ENQUETE · NOITE DE NATAL', ['Sobrou ceia.', 'Filme ou música?'], 'Responde no direct: filme · música', O + 'story_21h_1.jpg')
print('ok 25')
