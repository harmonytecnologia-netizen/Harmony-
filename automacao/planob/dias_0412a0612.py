"""Fila 04, 05 e 06/12 — quadros REAIS de obras da pasta "MOVE para postar" nunca publicados (planob/img_1204)."""
import sys
from arte import img, feed, story, check, REPO
from carrossel_3d import slide, story3d
def f(n): return img('automacao/planob/img_1204/' + n + '.jpg')
def st(ph, k, t, b, out): check(t, 'story'); story(ph, k, t, b, out)
def fd(ph, k, t, b, d):
    check(t, 'feed'); feed(ph, k, t, b, d + 'feed.jpg'); story(ph, 'NO FEED AGORA', t, b, d + 'story_feed.jpg')
dia = sys.argv[1]
O = REPO + f'/fila/2026-12-{dia}/'
import os; os.makedirs(O, exist_ok=True)
if dia == '04':
    st(f('itajai_lustre'), 'OBRA REAL · ITAJAÍ', ['Sexta começa', 'com luz baixa.'], 'Lustre e LED em cenas: dia e noite.', O + 'story_09h_1.jpg')
    fd(f('sala_linhas_led'), 'OBRA REAL · SALA DE TV', ['Linhas de luz', 'no forro.'], 'LED no gesso: desenha a sala à noite.', O)
    st(f('caixa_amarela'), 'ENQUETE · RESPONDE NO DIRECT', ['Caixa aparente', 'ou embutida?'], 'Responde no direct: aparente · embutida', O + 'story_15h_1.jpg')
    N = 6
    slide(f('romanza_forro_aberto'), None, 'OBRA REAL · SOM DE EMBUTIR', ['5 passos para o', 'som sumir no forro.'], 'Arrasta: da obra aberta|até só a música aparecer', O + 'carrossel_1.jpg', 1, N)
    story3d(f('romanza_forro_aberto'), 'NOVO CARROSSEL NO FEED', ['5 passos para', 'o som sumir', 'no forro.'], 'Obra real, do forro aberto ao pronto.', O + 'story_carrossel.jpg')
    slide(f('romanza_cabos2'), '01', 'CABO ANTES DO GESSO', ['O cabo passa com', 'o forro aberto.'], 'Bitola certa e cada ponta identificada:|depois de fechado, não tem volta.', O + 'carrossel_2.jpg', 2, N)
    slide(f('caixa_mao_forro'), '02', 'CAIXA CERTA', ['Caixa de embutir,', 'feita para forro.'], 'Fixação por garras e grelha fina:|nada de caixa de prateleira no gesso.', O + 'carrossel_3.jpg', 3, N)
    slide(f('katia_forro_caixa'), '03', 'RECORTE NO LUGAR', ['Recorte medido', 'pela planta.'], 'Distância da parede e do sofá|definida antes de abrir o gesso.', O + 'carrossel_4.jpg', 4, N)
    slide(f('katia_sala_spots'), '04', 'ALINHADA COM A LUZ', ['No mesmo eixo', 'dos spots.'], 'Caixa e luz no mesmo alinhamento:|o forro fica limpo, sem remendo.', O + 'carrossel_5.jpg', 5, N)
    slide(f('sala_led_cortina'), '05', 'O RESULTADO', ['Ninguém vê.', 'Todo mundo ouve.'], 'Mande a planta pelo direct|antes do forro fechar.', O + 'carrossel_6.jpg', 6, N)
    st(f('gourmet_bancos'), 'ENQUETE · RESPONDE NO DIRECT', ['Música em cada', 'ambiente?'], 'Responde no direct: já tenho · quero ter', O + 'story_21h_1.jpg')
if dia == '05':
    st(f('floripa_sala'), 'OBRA REAL · FLORIANÓPOLIS', ['Sábado em casa,', 'tudo no lugar.'], 'Som, luz e rede prontos antes da mudança.', O + 'story_09h_1.jpg')
    fd(f('escritorio_pronto'), 'OBRA REAL · ESCRITÓRIO', ['Cada mesa com', 'o seu cabo.'], 'Rede cabeada em cada estação de trabalho.', O)
    st(f('festa_luz2'), 'HOJE ÀS 19H · OBRA REAL', ['A área de lazer', 'que vira festa.'], 'Reel novo hoje à noite. Aumenta o som.', O + 'story_15h_1.jpg')
    N = 5
    slide(f('escritorio_obra'), None, 'OBRA REAL · REDE DE ESCRITÓRIO', ['1 cabo por mesa:', 'a rede não cai.'], 'Arrasta: 4 cuidados antes|de ligar o primeiro computador', O + 'carrossel_1.jpg', 1, N)
    story3d(f('escritorio_obra'), 'NOVO CARROSSEL NO FEED', ['1 cabo por', 'mesa: a rede', 'não cai.'], '4 cuidados de rede de escritório.', O + 'story_carrossel.jpg')
    slide(f('escritorio_estacao'), '01', 'PONTO EM CADA ESTAÇÃO', ['Computador fixo', 'no cabo, sempre.'], 'Wi-Fi fica para celular e notebook:|quem trabalha parado vai no cabo.', O + 'carrossel_2.jpg', 2, N)
    slide(f('escritorio_cabine'), '02', 'CABO TESTADO', ['Cada ponto', 'testado e etiquetado.'], 'Ponta crimpada na ordem e teste|de cada cabo antes da entrega.', O + 'carrossel_3.jpg', 3, N)
    slide(f('sala_verde_tv'), '03', 'SALA DE REUNIÃO', ['Tela e som', 'no cabo também.'], 'Videochamada não congela quando|a tela da sala está na rede cabeada.', O + 'carrossel_4.jpg', 4, N)
    slide(f('corredor_led'), '04', 'ANTES DO FORRO', ['Rede entra no', 'projeto da obra.'], 'Eletroduto próprio, longe da elétrica.|Planta pelo direct.', O + 'carrossel_5.jpg', 5, N)
    st(f('sala_ripado_tv'), 'ENQUETE · RESPONDE NO DIRECT', ['Sábado à noite:', 'filme ou jogo?'], 'Responde no direct: filme · jogo', O + 'story_21h_1.jpg')
if dia == '06':
    st(f('housebeer_interno'), 'OBRA REAL · HOUSE BEER, BC', ['Bar cheio: música', 'ou conversa?'], 'Responde no direct: as duas, no volume certo', O + 'story_09h_1.jpg')
    fd(f('escritorio_led2'), 'OBRA REAL · RECEPÇÃO', ['Luz que desenha', 'a recepção.'], 'LED em arco e no forro, cenas por horário.', O)
    st(f('floripa_porta'), 'ENQUETE · SEGURANÇA', ['Na sua porta:', 'chave ou digital?'], 'Responde no direct: chave · digital', O + 'story_15h_1.jpg')
    N = 5
    slide(f('corredor_led_b'), None, 'OBRA REAL · ANTES DO GESSO', ['3 decisões que', 'o gesso esconde.'], 'Arrasta: luz, som e cortina|definidos antes de fechar o forro', O + 'carrossel_1.jpg', 1, N)
    story3d(f('corredor_led_b'), 'NOVO CARROSSEL NO FEED', ['3 decisões', 'que o gesso', 'esconde.'], 'Obra real: luz, som e cortina.', O + 'story_carrossel.jpg')
    slide(f('itajai_lustre2'), '01', 'LUZ EM CENAS', ['Lustre e LED em', 'circuitos separados.'], 'Cada circuito com o seu módulo:|é isso que permite criar as cenas.', O + 'carrossel_2.jpg', 2, N)
    slide(f('sala_led_cortina2'), '02', 'CAIXA DE SOM', ['A caixa entra', 'antes da pintura.'], 'Recorte e fiação no forro aberto;|a grelha pintada some no teto.', O + 'carrossel_3.jpg', 3, N)
    slide(f('sala_linhas_led2'), '03', 'CORTINA MOTORIZADA', ['Energia no forro,', 'motor na sanca.'], 'Ponto de energia e sanca com fundo|suficiente para o trilho do motor.', O + 'carrossel_4.jpg', 4, N)
    slide(f('katia_sala2'), None, 'O JEITO CERTO', ['Decide antes,', 'fecha uma vez só.'], 'Mande a planta pelo direct|antes do gesso.', O + 'carrossel_5.jpg', 5, N)
    st(f('quarto_tv'), 'ENQUETE · RESPONDE NO DIRECT', ['Domingo: filme', 'na sala ou no quarto?'], 'Responde no direct: sala · quarto', O + 'story_21h_1.jpg')
print('ok', dia)
