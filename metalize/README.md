# METALIZE — Instagram @metalize.metalurgica (automação)

# ⛔ REGRA MÁXIMA (João, 15/12/2026): NADA 3D NA METALIZE
NUNCA publicar story, feed, carrossel ou Reel com fundo 3D/render (fundos/3d_*.jpg, animacoes/fundos3d.py, Blender) nem gerado pelo `scripts/produzir.py`. Só fotos ULTRARREALISTAS do ChatGPT do João (ou fotos reais) no padrão aprovado de 12/12. Se não der para gerar as fotos (PC desligado, ChatGPT fora), NÃO publique nada da fila antiga: deixe sem post e avise o João no celular. Em 15/12 a automação caiu na fila 3D e o João mandou apagar.

# SEM O PC (João, 31/12/2026): nenhum dia pode ficar sem post
"Não pode ficar um dia sem postar; se não der de um jeito, dá de outro." PC do João desligado até depois de 08/01/2027.
- ChatGPT fora: use foto REAL do Pexels (licença livre, https://www.pexels.com/license/), nunca 3D, nunca dizer que a obra da foto é da Metalize. Foto usada uma vez (banco/fotos_usadas.json).
- Arte: `scripts/story_pexels.py` (foto 1080x992 + painel) ou `overlay_story.py` (foto cheia). Fila sempre pelo menos 1 dia à frente.
- Sem plano para hoje: publique o próximo dia já pronto da fila (data futura, sem "publicado_09h") e marque o plano dele como publicado.

# GRADE DE DIVERSIDADE (João, 28/12/2026 — PERMANENTE; VENCE qualquer regra antiga daqui ou do prompt da tarefa que peça barracão, calha ou solda todo dia)
O João reclamou: "só fica em barracão, eletrodo, solda". O cliente enjoa.
- Use primeiro `banco/calendario.json` (ids do dia -> `banco/pautas.json`). Não refaça a pauta se o dia já está lá.
- 4 stories por dia = 4 categorias DIFERENTES. Categorias: telha isotérmica (venda), postes, barracão, calha/rufo, portão, cobertura, escada/corrimão, viga, munck, caixa d'água, lixeira, novidade de MT, aprendiz.
- Limites: barracão no máximo 1 por dia e 4 por semana; calha/rufo no máximo 4 por semana; SOLDA/ELETRODO/EPI no máximo 1 por SEMANA; telha isotérmica 3 a 5 por semana; postes 2 a 3 por semana.
- Feed: 3 por semana, 3 categorias diferentes, nunca a mesma do feed anterior.
- NOVIDADES: a tarefa de pautas pesquisa (WebSearch) o que se usa e se vende em Mato Grosso (Sinop, Sorriso, Lucas, Cuiabá/Várzea Grande) e põe pelo menos 2 pautas novas por semana, com a fonte no campo "fonte". Só fato conferido; nunca citar concorrente; nunca dizer que a Metalize faz algo fora da lista de serviços confirmados.

## CALHA CERTA = CALHA AMERICANA (João, 28/12/2026: é a mais usada em MT; o modelo que vinha saindo estava errado)
Em toda foto de calha de beiral, peça ao ChatGPT exatamente: CALHA AMERICANA galvanizada (fundo reto, costas retas em pé, frente lisa que sobe inclinada para fora em UMA dobra só e termina em aba curta vertical com a borda virada; SEM degraus, SEM curva, SEM meia-cana).
Referência de perfil: https://www.aecweb.com.br/produto/calhas-colonial-escadinha-e-americana/57941 (desenho "americana"). Colonial tem um degrau antes da inclinação; escadinha tem degraus: NÃO usar. Confira o perfil no screenshot; errado = gere de novo. Calha central de barracão geminado é outra peça (calha larga em U).

## POSTES: cuidado com o que afirmar
- Pode: postes de concreto até 8 m, para coluna de barracão, base de caixa d'água e apoio de cobertura.
- Poste para PADRÃO DE ENERGIA: a norma ETU-180.1 da Energisa trata de concreto duplo T, com gravação de comprimento, carga, fabricante e data, e exige fornecedor homologado e selo ABNT PE-425. Até o Ricardo confirmar que os dele têm isso, só conteúdo informativo ("confira o que a Energisa aceita"); NUNCA "vendemos poste para padrão" nem "aprovado pela Energisa".

# REGRA DE DIVERSIDADE (João, 24/12/2026 — PERMANENTE; continua valendo NADA 3D)
Nunca repetir o mesmo processo. Reel novo diferente dos 5 últimos em formato, gancho, estrutura e música; nunca o mesmo formato 2 vezes seguidas (o modelo "barracão em etapas" passa a ser UM dos formatos, não o único). Rodízio: (1) historinha com o caminhão amarelo (ex.: Natal 24/12); (2) etapas com ponto e texto digitado; (3) erro x certo; (4) tela dividida serviço/solda; (5) clima do dia (chuva, sol, colheita) testando a peça; (6) quiz "qual peça falta?"; (7) obra real. Sempre olhar a DATA (Natal até 25/12, virada, chuva de janeiro, colheita). Fotos com vida (chuva, faísca, luz piscando): `reels/natal_fontes/vivo.py`.

## Pipeline SEM DOWNLOAD (15/12/2026) — o download do navegador do app trava num diálogo "Salvar"
1. Gere o overlay (degradê + logo + texto + ponto/botão/lista) aqui: `python3 metalize/scripts/overlay_story.py cfg.json metalize/fila/<data>/v2` (ponto = fração [u,v] da foto) e faça push (links raw 200).
2. No navegador do app (aba do chatgpt.com), gere as fotos e guarde os blobs no IndexedDB do chatgpt.com: `fetch(img.src).then(r=>r.blob())` -> `indexedDB.open('mtz',1)` store 'f'. (A página do ChatGPT bloqueia fetch para fora por CSP.)
3. Abra OUTRA aba em https://chatgpt.com/robots.txt (mesma origem, sem CSP): leia os blobs do IndexedDB, desenhe a foto em canvas 1080x1920 (cobrir) + overlay do raw do GitHub, `toBlob('image/jpeg',0.92)`, mostre uma prévia e confira.
4. Windsor `instagram_upload_image` (conta 17841449079341071) devolve um link de upload: na aba robots.txt faça `fetch(link,{method:'POST',body:FormData com 'file' x4, headers:{Accept:'application/json'}})` -> devolve image_url (vale 30 min) -> `instagram_create_story`.
5. Registre no historico.md e no plano.json (publicado_09h true).


Branch `metalize`, pasta `metalize/`. Conta no Windsor.ai: **17841449079341071**. NUNCA publicar conteúdo da Metalize na MOVE (17841461939593135) nem na JPC (17841445277894628), e nunca o contrário.

## Empresa (só fatos confirmados pelo João)
- Metalize Metalúrgica, Marcelândia (MT). Atende também Cláudia, União do Sul, Atlântica e Itaúba (confirmado pelo João em 24/11/2026). Residencial, comercial e industrial. Orçamento: WhatsApp (66) 99632-0774.
- Serviços (confirmados pelo João 12/12/2026, além dos abaixo): manutenção de portão, configuração de controle de portão, postes de concreto até 8 metros (usados como base/colunas de barracões e colunas para caixa d'água), aluguel de munck, telha isotérmica (sanduíche).
- Serviços: calhas e rufos; portões residenciais e comerciais; galpões e estruturas metálicas; coberturas metálicas; escadas metálicas; corrimãos; pilares e outras estruturas sob medida.
- Confirmado pelo João em 12/12/2026: dono **Ricardo** (aceita aparecer em vídeo); NÃO trabalha com inox; trabalha com pintura e galvanizado; dá garantia; faz visita técnica (não confirmado se é grátis — não dizer "grátis"); atende cidades e fazendas; tem vários clientes que topam depoimento; **foco de venda: BARRACÕES**. Vídeos de obra dependem da equipe do Ricardo (João cuida a distância).
- Métricas dos Reels (views, 12/12/2026): obra real terminada vista de baixo e máquina trabalhando vencem (cobertura 1.240, cobertura curral 968, perfuratriz 791, cobertura 735, portão automático 732); arte/3D perde (calha 3D 194, fachada 104). **Prioridade: Reels de obra real.** Reels de obra real com música em alta: Claude deixa pronto e o João publica pelo app (API não põe música do Instagram).
- **A confirmar com o João** (não afirmar até ele confirmar): anos de mercado, obras feitas, equipe, se faz pintura eletrostática, se trabalha com inox/vidro/cobre, garantia, se faz visita técnica gratuita.
- **Nunca inventar** avaliações, certificações, números, obras ou depoimentos. (Antigo: 3D proibido desde 15/12; "Imagem ilustrativa" nunca na arte.)

## Dois públicos
1. Alto padrão (proprietários, empresários, fazendeiros, construtores, arquitetos, engenheiros): valor, acabamento, durabilidade, segurança, design. Nunca falar de preço baixo.
2. Quem está aprendendo metalurgia (soldadores, serralheiros, estudantes): dicas práticas que dão vontade de salvar e compartilhar.

## Identidade visual
Preto, **amarelo da logomarca #FBCF0E**, branco, cinza grafite, metal discreto. Premium e minimalista: título Inter Bold, texto Inter Light, muito espaço, nada de panfleto. Feed 4:5 (1080x1350), stories e Reels 9:16.
- `logo.png` = logo original (MTZ amarelo + METALIZE branco), recortado da imagem enviada pelo João em 24/11/2026. Amarelo da marca #FBCF0E. Títulos em Inter Bold (combina com o logo).
- Fundos 3D: `fundos/3d_*.jpg`, gerados por `animacoes/fundos3d.py <cena> <saida>` (calha, portao, escada, guarda_corpo, pergolado, galpao, cobertura, chapa). Criar cenas novas aos poucos (rufo, corrimão, pilar) para não repetir fundo.
- Fotos reais do João têm prioridade sobre 3D: Google Drive, pasta **"Metalize para postar"** (e, com o PC ligado, `Documentos\Metalize para postar`). Foto real nova → usar em feed/stories com o mesmo layout e registrar em `banco/reais.json`.

## FREQUÊNCIA OBRIGATÓRIA (pedido do João, 24/11/2026)
- **09h:** 3 stories próprios.
- **15h:** 3 stories próprios.
- **20h:** 1 story (pergunta ou convite) + nos dias de post, o post e o story dele.
- **3 posts por semana, às 20h:** segunda = Reel "Metalize Explica 3D" (se não houver Reel pronto, feed); quarta = carrossel; sexta = feed.

## Produção
- `python3 metalize/scripts/produzir.py [--dias 4] [--data AAAA-MM-DD] [--forcar]` gera `fila/AAAA-MM-DD/plano.json` + artes, a partir de `banco/pautas.json` (ids usados em `banco/usados.json`). A fila deve ter sempre hoje + 3 dias.
- Banco: ao acrescentar pautas, conferir fatos técnicos (WebSearch) e citar norma só com certeza. Tipos de story: curiosidade, aprendiz, detalhe, pergunta, cta. Manter pelo menos 14 dias de stories de cada tipo.
- plano.json: chaves "09h", "15h", "20h"; itens {acao: create_story | create_image_post | create_carousel_post (arquivos) | create_video_post (thumb_offset), arquivo (link raw completo), legenda, pauta}.
- Links raw: `https://raw.githubusercontent.com/harmonytecnologia-netizen/Harmony-/metalize/metalize/fila/<data>/<arquivo>` (conferir 200 antes de publicar).

## Reels "Metalize Explica 3D" — ⛔ CANCELADO (João 15/12/2026: "ficou horrível, não queremos"). Reels só no modelo do barracão em etapas (fotos ChatGPT) ou obra real. Seção abaixo só como histórico.
- Formato vencedor da MOVE: 20–23 s, gancho-pergunta em 0–3 s, o porquê visual até 8 s, o erro até 13 s, a correção até 18 s, resultado + "salva pra conferir" no fim. Visual 3D realista (Blender/bpy, `pip install bpy==5.3.0`), sem cartoon.
- Primeiro: `animacoes/explica_calha_3d/cena.py` (calha sem caimento transborda × caimento mínimo de 0,5% = 5 mm por metro levando a água até o condutor, com trilha luminosa do caminho da água).
- Render na nuvem: `cd animacoes/<pasta> && SAMPLES=10 LARG=540 ALT=960 STEP=2 python3 cena.py 1:540` em partes de até 9 min (pula quadros já feitos), depois interpolar 12→24 qps (ffmpeg minterpolate) e montar com `kit_instagram/scripts/montar_explicativo.py` usando `MARCA=metalize/marca.json`.
- Música: faixa real de `automacao/musicas` (nunca MOVE_original_*), diferente a cada Reel. Efeitos poucos e com propósito.
- Pronto → `metalize/reels/prontos/<data>_<tema>.mp4` + `.json` {video_url raw, legenda, thumb_offset, tema}. O produzir.py coloca na próxima segunda.
- Próximos temas: rufo e pingadeira (por que a parede mancha), portão que arria (diagonal), solda bem feita × mal feita, galpão (contraventamento), escada confortável (conta de Blondel), calha × condutor (quantos tubos).

## Legendas
Tom elegante e próximo, 3–5 linhas, uma pergunta ou "salve para conferir", CTA leve (direct ou WhatsApp), 5–7 hashtags (#metalurgia #serralheria #altopadrao #arquitetura #marcelandia + tema).

## Registro
`metalize/historico.md` (data | hora | ação | pauta | media id). Commits com user.name "Metalize", user.email metalize@users.noreply.github.com; push com `git -c push.negotiate=true push origin metalize`.

## Referências virais do nicho (análise de 12/12/2026, Instagram)
- Calha: @engenhariapordentro 55,1 mil curtidas (animação: chuva sem calha cava o chão/mancha parede + 3 erros: calha reta, baixa, sem tela); @uvs.calhas 24,6 mil (instalação de calha cocho, real) e 5,9 mil ("Aprenda a instalar calha de beiral sem suporte"); @bmcalhasrufos 21 mil (calha de beiral tradicional, real, benefício).
- Solda/eletrodo: @soldador.zero.emcasa 2,2 mil ("o segredo do cordão é o RITMO" + 3 dicas: 15°, arco = grossura do eletrodo, velocidade constante + "salva pra treinar").
- Galpão: @engemagis 1 mil ("a ordem certa pra montar um galpão" em etapas); @steelhub.eng 964 ("qual a primeira peça que sobe? responde antes do final").
- Padrão: ENSINA (erro x certo, passo a passo, "aprenda", "o segredo") + mãos/processo real + pergunta para comentar ou "salva". Post só de venda ("qualidade e compromisso") fica em 10–100 curtidas.
- Nunca repostar vídeo de terceiros sem autorização; recriar o formato com obras da Metalize.

## PADRÃO APROVADO de Reel explicativo (João, 12/12/2026)
- Fotos ultrarrealistas geradas no ChatGPT do João (mesma cena e mesmo enquadramento em todas as etapas; Mato Grosso: terra vermelha, cerrado, luz de fim de tarde), com o **caminhão amarelo antigo da Metalize com munck vermelho e faixa METALIZE** sempre que houver caminhão. Nada de 3D de blocos (João reprovou).
- Uma foto por etapa; em cada uma, **ponto amarelo pulsando em cima da peça** + linha subindo até o texto; **texto digitado letra por letra com som de teclado**, SEM caixa atrás (só sombra); título amarelo no alto à esquerda, explicação em branco embaixo; tudo no mesmo lado e no mesmo ritmo.
- Abertura "METALIZE EXPLICA", fechamento com a foto pronta e cartão final (barracões sob medida, pintura e galvanizado, garantia, visita técnica, "Manda BARRACÃO no direct", WhatsApp). SEM "Imagem ilustrativa" na arte (pedido do João 12/12).
- Música: faixa sem direitos (ex.: Atch – All The Same, Liberty Sounds), começando na parte forte (sem introdução). Script: modelo em metalize/scripts/ (montagem2.py).
- Primeiro publicado: barracão em 5 etapas (12/12/2026).
- Stories de pergunta: NÃO usar botões de enquete desenhados (não são clicáveis e o João não vai pôr figurinha). Fazer pergunta + opções como lista simples embaixo + "Comenta aqui embaixo" (comentários de story). Música sempre sem direitos autorais (estilo Atch – All The Same / Liberty Sounds).

- João (12/12/2026): NÃO colocar "Imagem ilustrativa" escrito na arte (story, feed, Reel). Manter só "Imagens ilustrativas." na legenda dos posts do feed/Reels e ativar o rótulo de IA do Instagram quando possível.


## REELS — padrão do João (15/12/2026)
- SEMPRE no modelo do barracão em etapas (fotos ultrarrealistas do ChatGPT, ponto amarelo pulsando na peça, texto digitado com som de teclado, sem caixa, abertura "METALIZE EXPLICA", cartão final), ou obra real quando a equipe mandar vídeo.
- DIVERSIFICAR: todos os serviços em rodízio, mas sempre puxando os principais (BARRACÕES e CALHAS) e o que dá mais views (obra terminada vista de baixo, máquina/munck trabalhando, passo a passo "aprenda", erro x certo).
- NUNCA repetir foto nem vídeo (banco/fotos_usadas.json), nem a mesma música seguida.
- Temas na fila: calha em etapas (medir, dobrar, caimento, condutor), barracão para gado/maquinário, portão que arria (diagonal), telha isotérmica x comum, poste de concreto como coluna, munck içando tesoura, solda com eletrodo (3 dicas), cobertura de posto, torre de caixa d'água, escada.

## STORIES DO DIA — padrão do João (12/12/2026)
- Grade diversificada TODO DIA, girando os temas: **barracões**, **calhas**, telha isotérmica, postes (limites na GRADE DE DIVERSIDADE), solda (máx. 1 por semana), dobra de calha (dobradeira), e os outros serviços (portões, coberturas, escadas, corrimãos, pilares, vigas, lixeiras, cobertura de posto, torre de caixa d'água, bebedouro).
- Fotos NOVAS e ultrarrealistas do ChatGPT do João para cada story (nunca reaproveitar a imagem do Reel/vídeo), cenário de Mato Grosso, sem rosto. Script: metalize/scripts/stories_dia.py (config JSON: img, titulo, texto, ponto, txt_y, lista, botao). Logo oficial da Metalize sempre no topo. Sem "imagem ilustrativa" na arte.
- Formato: título amarelo, texto branco com sombra (sem caixa), ponto amarelo na peça quando for dica, botão "Manda BARRACÃO no direct" + WhatsApp nos de venda; pergunta = lista simples + "Comenta aqui embaixo".
- Cada item do plano.json leva "destaque": Barracões / Calhas / Dicas (solda e aprendiz) / Portões / Coberturas / Escadas / Vigas / Lixeiras / Nossos serviços. Depois de publicado, adicionar o story ao destaque certo pelo Instagram no navegador do PC (perfil > destaque > ... > Editar > Avançar > aba Stories > marcar > Avançar > Concluir). Se o destaque não existir (ex.: Dicas), criar com capa no padrão amarelo.

- VARIEDADE (João 12/12/2026): não deixar saturado do mesmo jeito. Girar os layouts do stories_dia.py ("layout": topo | faixa | centro, txt_y alto ou baixo, com/sem ponto, com/sem botão, pergunta com lista) e nunca repetir o mesmo layout em 2 stories seguidos nem o mesmo tema/foto na semana. Variar ângulos das fotos (close de mão/peça, obra aberta, oficina, fachada pronta, caminhão/munck, dentro do barracão, de cima).
- Temas extras na rotação: manutenção de portão (motor, roldana, trilho), controle de portão (cadastrar/configurar), postes de concreto até 8 m, aluguel de munck (caminhão amarelo), telha isotérmica (conforto térmico no calor de MT). (Limites na GRADE DE DIVERSIDADE.)

- HORÁRIO DOS STORIES (João 12/12/2026): **4 stories por dia, todos às 07h** (chave "09h" do plano.json com 4 itens; chaves "15h" e "20h" sem stories próprios — a 20h só publica o post do dia seg/qua/sex e o story dele).
- FOTO TEM QUE MOSTRAR EXATAMENTE O ASSUNTO (João 12/12/2026): telha isotérmica = telha sanduíche (duas chapas com miolo de espuma/EPS/PU aparecendo no corte); poste = poste de concreto servindo de coluna de barracão ou de base de caixa d'água; etc. NUNCA reaproveitar foto de outro post/story/Reel para outro assunto. Uma foto nova e específica por story.

- **FOTO USADA UMA VEZ, NUNCA MAIS (João 12/12/2026, regra máxima):** cada foto (ChatGPT ou real) aparece em UM único story/post/Reel. Antes de usar, conferir metalize/banco/fotos_usadas.json; depois de usar, registrar lá (arquivo, data, onde). Nada de recortar, dar zoom ou trocar o texto de uma foto já usada para parecer outra. Precisou de foto → gerar uma nova.

## Vídeos de terceiros liberados (João, 15/12/2026)
- João disse que conversou com as páginas e que elas liberam o uso, sem crédito, desde que a Metalize NÃO diga que o vídeo/obra é dela.
- @j.m_funilariaa (JM Funilaria — Calheiro, 103 mil seguidores). NÃO usar trechos com rosto de frente. Estilo que o João gostou: voz/narração do próprio vídeo, meme com caixa branca de texto ("Eu às 6:59 da manhã no primeiro serviço do dia:"), frase de efeito na legenda, áudio em alta. Mais vistos (15/12): Dgn9coph_bm 98 mil (animação manta asfáltica x rufo), C2M8oCOAJI5 77 mil, Df-eMIYTtkW 66 mil (mãos fazendo rufo), DgDvncsB4Ll 37 mil (meme 6:59).
- Texto da Metalize fala do SERVIÇO ("calha precisa de caimento"), nunca "nossa obra".


## REEL 3D DE CINEMA COM BONECOS DA TRIPO — pedido do João no chat (28/12/2026)
- O João pediu um Reel da Metalize "desse estilo" (o da MOVE em corte, com bonecos da Tripo). É uma EXCEÇÃO à regra "NADA 3D", que continua valendo para stories, feed e para todas as tarefas automáticas. O primeiro (animacoes/vento_telhado) foi publicado em 30/12/2026; ainda NÃO é formato fixo, depende do João e dos números dele. Nenhuma tarefa automática deve produzir ou publicar esse formato.
- Base: animacoes/vento_telhado (cena.py, tempo.py, som.py, legenda.py, final.py) e animacoes/bonecos (fazendeiro.glb, metalurgico.glb, boneco.py com as poses).
- Qualidade: textura procedural, desfoque de fundo, macros das peças, clima (temporal x dia), sons reais. Um pedido só, encenado no fim (comentário BARRACÃO sendo digitado).
