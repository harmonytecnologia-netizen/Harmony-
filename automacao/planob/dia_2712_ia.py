"""Fila 27/12 (domingo) — imagens ultrarrealistas do ChatGPT (prompts_chatgpt/2026-12-24_lote.json).
09h SOM piscina com caixa externa; feed SEGURANÇA "Viajou na virada? A casa parece ocupada." (simulação de presença);
15h enquete domingo de chuva; carrossel AUTOMAÇÃO "3 rotinas que a casa faz sozinha em 2027."; 21h enquete 2027.
Sem Reel (semana 21–27/12 com 5 na fila)."""
import os
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_ia/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
O = REPO + '/fila/2026-12-27/'; os.makedirs(O, exist_ok=True)
st(f('d27_st09'), 'DOMINGO · SOM', ['Domingo de piscina', 'com trilha.'], 'Caixa no jardim: som em volta da piscina.', O + 'story_09h_1.jpg')
t = ['Viajou na virada?', 'A casa fica acesa.']; check(t, 'feed')
feed(f('d27_feed'), 'SEGURANÇA · SIMULAÇÃO DE PRESENÇA', t, 'Luz e cortina em horários diferentes: a casa parece ocupada.', O + 'feed.jpg')
story(f('d27_feed'), 'NO FEED AGORA', t, 'Viaje tranquilo: a casa parece ocupada.', O + 'story_feed.jpg')
st(f('d27_st15'), 'ENQUETE · DOMINGO', ['Chuva no domingo:', 'filme ou soneca?'], 'Responde no direct: filme · soneca', O + 'story_15h_1.jpg')
N = 5
slide(f('d27_c1'), None, 'AUTOMAÇÃO · 2027', ['3 rotinas que', 'a casa faz', 'sozinha.'], 'Arrasta: programa uma vez,|funciona o ano inteiro', O + 'carrossel_1.jpg', 1, N)
story3d(f('d27_c1'), 'NOVO CARROSSEL NO FEED', ['3 rotinas que a', 'casa faz sozinha.'], 'Jardim, ar e persiana: programa uma vez e esquece.', O + 'story_carrossel.jpg')
slide(f('d27_c2'), '01', 'IRRIGAÇÃO NO HORÁRIO', ['Jardim regado', 'antes do sol.'], 'Rega às 5h, pula os dias de chuva|e ninguém precisa lembrar.', O + 'carrossel_2.jpg', 2, N)
slide(f('d27_c3'), '02', 'AR NO PONTO', ['Quarto fresco', 'quando você chega.'], 'O ar liga 20 minutos antes pelo app|ou pela cena de chegada.', O + 'carrossel_3.jpg', 3, N)
slide(f('d27_c4'), '03', 'PERSIANA COM O SOL', ['O sol bate,', 'a persiana desce.'], 'Tela solar no horário do sol:|móveis e tela protegidos.', O + 'carrossel_4.jpg', 4, N)
slide(f('d27_c5'), None, 'PARA COMEÇAR 2027', ['Tudo no', 'mesmo app.'], 'Uma central, cenas sob medida.|Mande a planta no direct.', O + 'carrossel_5.jpg', 5, N)
st(f('d27_st21'), 'ENQUETE · 2027', ['Em 2027:', 'som ou automação?'], 'Responde no direct: som · automação', O + 'story_21h_1.jpg')
print('ok 27')
