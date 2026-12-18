"""Fila 21/12 (segunda) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-18_lote.json).
09h REDE home office; feed SEGURANÇA videoporteiro no celular; 15h enquete praia × serra;
carrossel REDE/SEGURANÇA "4 checagens antes da temporada."; 21h enquete música na ceia.
12h Reel SOM "Sua TV de 85\" com som de celular?" (animacoes/reel_tv_som)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-21/'; os.makedirs(O, exist_ok=True)
st(f('d21_st09'), 'SEGUNDA · REDE', ['Home office sem', 'cair a chamada.'], 'Ponto de Wi-Fi no forro: sinal forte onde você trabalha.', O + 'story_09h_1.jpg')
t = ['Tocou o portão?', 'Atende da praia.']; check(t, 'feed')
feed(f('d21_feed'), 'SEGURANÇA · VIDEOPORTEIRO', t, 'O interfone chama no celular: você vê, fala e abre de onde estiver.', O + 'feed.jpg')
story(f('d21_feed'), 'NO FEED AGORA', t, 'Entrega, diarista, visita: tudo pelo celular.', O + 'story_feed.jpg')
st(f('d21_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Férias:', 'praia ou serra?'], 'Responde no direct: praia · serra', O + 'story_15h_1.jpg')
N = 5
slide(f('d21_c1'), None, 'CASA DE PRAIA · TEMPORADA', ['4 checagens', 'antes da', 'temporada.'], 'Arrasta: o que conferir antes|de a casa encher', O + 'carrossel_1.jpg', 1, N)
story3d(f('d21_c1'), 'NOVO CARROSSEL NO FEED', ['4 checagens', 'antes da temporada.'], 'Wi-Fi, rack, câmeras e ar.', O + 'story_carrossel.jpg')
slide(f('d21_c2'), '01', 'WI-FI ATÉ A PISCINA', ['O sinal chega', 'no deck?'], 'Ponto de acesso externo no beiral:|música e celular sem cair lá fora.', O + 'carrossel_2.jpg', 2, N)
slide(f('d21_c3'), '02', 'RACK COM NOBREAK', ['Caiu a luz,', 'a rede segue.'], 'Nobreak no rack segura internet,|câmeras e portão nos picos de verão.', O + 'carrossel_3.jpg', 3, N)
slide(f('d21_c4'), '03', 'CÂMERAS NO CELULAR', ['Você vê a casa', 'de longe.'], 'Teste o alerta no celular e veja se|nenhuma câmera ficou sem sinal.', O + 'carrossel_4.jpg', 4, N)
slide(f('d21_c5'), '04', 'AR PELO APP', ['O quarto fresco', 'antes de chegar.'], 'Ligue o ar da estrada e chegue com|a casa pronta. Mande a planta.', O + 'carrossel_5.jpg', 5, N)
st(f('d21_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Na ceia:', 'música ambiente?'], 'Responde no direct: ambiente · playlist da família', O + 'story_21h_1.jpg')
print('ok 21')
