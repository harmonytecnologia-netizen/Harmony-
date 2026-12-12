"""Fila 15/12 (terça) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-12_lote.json).
09h SEGURANÇA portão pelo app; feed AUTOMAÇÃO toldo que recolhe com o vento; 15h enquete interfone no celular; carrossel SEGURANÇA câmera que avisa;
21h enquete jantar jazz ou bossa; Reel 12h SOM "Som na piscina é caixinha na mesa?" (animacoes/reel_piscina)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-15/'; os.makedirs(O, exist_ok=True)
st(f('d15_st09'), 'TERÇA · PORTÃO PELO APP', ['Saiu e ficou', 'na dúvida?'], 'O portão fecha e avisa no celular.', O + 'story_09h_1.jpg')
t = ['Ventou,', 'o toldo recolhe.']; check(t, 'feed')
feed(f('d15_feed'), 'AUTOMAÇÃO · VARANDA', t, 'Sensor de vento faz o trabalho sozinho.', O + 'feed.jpg')
story(f('d15_feed'), 'NO FEED AGORA', t, 'Toldo automatizado com sensor de vento.', O + 'story_feed.jpg')
st(f('d15_st15'), 'ENQUETE · RESPONDE NO DIRECT', ['Tocou o interfone:', 'atende no celular?'], 'Responde no direct: sim · ainda não', O + 'story_15h_1.jpg')
N = 5
slide(f('d15_c1'), None, 'SEGURANÇA · CÂMERAS', ['Câmera que só', 'grava não', 'protege.'], 'Arrasta: 4 jeitos de|a câmera agir antes', O + 'carrossel_1.jpg', 1, N)
story3d(f('d15_c1'), 'NOVO CARROSSEL NO FEED', ['Câmera que', 'avisa antes.'], 'Não só grava: age na hora.', O + 'story_carrossel.jpg')
slide(f('d15_c2'), '01', 'ALERTA NO CELULAR', ['Movimento no', 'jardim? Aviso.'], 'Notificação com imagem na hora,|não só gravação para ver depois.', O + 'carrossel_2.jpg', 2, N)
slide(f('d15_c3'), '02', 'LUZ QUE ACENDE', ['Detectou,', 'a luz acende.'], 'Câmera integrada à iluminação:|quem chega percebe que foi visto.', O + 'carrossel_3.jpg', 3, N)
slide(f('d15_c4'), '03', 'NÃO PARA NA QUEDA', ['Caiu a energia,', 'segue gravando.'], 'Gravador, switch e câmeras no|nobreak, dentro do armário técnico.', O + 'carrossel_4.jpg', 4, N)
slide(f('d15_c5'), '04', 'NO PROJETO', ['Pontos definidos', 'na planta.'], 'Ângulo, cabo e energia certos antes|da obra. Mande a planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d15_st21'), 'ENQUETE · RESPONDE NO DIRECT', ['Jantar a dois:', 'jazz ou bossa?'], 'Responde no direct: jazz · bossa nova', O + 'story_21h_1.jpg')
print('ok 15')
