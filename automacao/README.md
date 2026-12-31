# Automação de conteúdo — MOVE (@move.s.a)


## PADRÃO "CASA EM CORTE" NARRADO (João, 25/12/2026 — vale para a série; substitui aqui a proibição de voz de IA)
O João achou "muito básico" o Reel de 21 s sem fala. Nesta série: 60 a 80 s, VOZ contando uma história, texto persuasivo com chamada pra ação, igual ao @comoeconstruido.
- Estrutura: gancho com o erro no 1º segundo → morador vive o problema → tenta e falha → desmonta e mostra a causa → jeito certo montando peça por peça → resultado → CTA (salvar + comentar PROJETO). Cena nova a cada 2–4 s, setas amarelas, legenda palavra por palavra.
- Voz: "ler em voz alta" do ChatGPT do João (captura pelo SourceBuffer, ver corte_erro_narrado). Não copiar voz de pessoas do YouTube.
- Sons REAIS: aba Sound effects da Biblioteca de áudio do YouTube (martelo, marreta, furadeira, pedra, passos, estática de tweeter). Tocar a prévia dá o link direto, sem abrir janela de download.
- **APROVADO pelo João em 25/12/2026** (formato, voz e duração). Pediu para melhorar: desenvoltura da voz (mais emoção) e acabamento dos bonecos/objetos (pode usar a Tripo dele). Tema tem que dar "uau, eu não sabia, olha o segredo": tecnologia escondida, revelada em corte. Objetivo: curtidas, crescimento, renda e clientes.
- João (25/12): o tema pode sair um pouco da MOVE (tecnologia e construção curiosas), desde que gere público, conteúdo e dinheiro. Todo Reel é analisado depois de postado: automacao/analise_reels.md.
- Banco de pautas "uau" (propostas em 25/12): caixa de som invisível sob o gesso; sensor que percebe respiração (mmWave); vidro que fica fosco (PDLC); sala de cinema secreta; som que some em um ponto da sala; som atrás da tela; cinema que não vaza som; casa que finge ter gente; TV que some no móvel; um dia na casa que se liga sozinha.
- **COMO FAZER BONECO DA TRIPO (testado em 28/12/2026, na Metalize)**: Tripo Studio > Imagem (Nano Banana, 3:4, 40 créditos = 4 opções; pedir "strict T-pose", personagem original de filme animado, sem logo) > Gerar 3D (40) > Rig Mixamo (20) > Exportar GLB com esqueleto (a assinatura dele dá 45 exportações/mês). Poses com animacoes/bonecos/boneco.py. Exemplo completo de cena com esse nível: branch metalize, metalize/animacoes/vento_telhado. Para a MOVE, criar bonecos PRÓPRIOS (morador, visita, instalador de verde), não reaproveitar os da Metalize. Cenas com chuva/ondas: renderizar todos os quadros.
- **REFERÊNCIA DE QUALIDADE (João, 28/12/2026: "gostei do estilo, tem riqueza em detalhes, dá pra nós fazer melhor... e sobre automação, olha que top")**: https://www.instagram.com/reels/DhTeKOCPpCG/ (@fabiojaniolima, "Sua casa é distraída", 94 s, feito em Blender; em 28/12: 3.870 curtidas, 2.106 comentários, 1.713 envios). O que faz funcionar:
  1. Realismo: materiais com textura de verdade (madeira, concreto, grama, cobre), luz quente dentro x azul fora, fundo desfocado (profundidade de campo), oficina escura em volta.
  2. Maquete em cima de bancada: a casa inteira cabe na tela, o teto sai e mostra os cômodos; o "cérebro" fica numa gaveta embaixo.
  3. Gancho visual em 1 s: nuvem chovendo em cima da casa e o jardim regando ao mesmo tempo (contradição que se entende sem som).
  4. ~25 planos em 94 s: macro da peça, corta para o efeito na casa, volta. Problema mostrado no começo é resolvido depois ("Lembra do vazamento?").
  5. Legenda curta (2 palavras, a última em verde-limão), etiquetas finas com linha até a peça, no máximo 1 por plano.
  6. UM pedido só, no fim, com palavra-chave encenada na tela (comentário sendo digitado): foi o que puxou 2.106 comentários.
  COMO FAZER MELHOR NA MOVE (sem copiar casa, título, nuvem nem falas dele): casa brasileira de alto padrão do litoral, som e cinema além de automação, bonecos da Tripo com expressão (ele usa manequim cinza sem rosto), fala menos técnica (nada de placa/código: o que a pessoa ganha), sons reais. Técnica: texturas CC0 (Poly Haven/ambientCG), DOF na câmera, mais amostras nos planos parados, detalhes pequenos nos cômodos. Pautas de automação nesse padrão: casa que percebe vazamento e fecha a água; luz que sabe se tem alguém parado (sensor de presença); uma frase de boa-noite que apaga, tranca e fecha tudo; casa que recebe o dono sozinha.
- **BONECOS DA TRIPO (João, 27/12/2026)**: aprovou o Reel 2 ("ficou muito bom") e pediu: no PRÓXIMO Reel, usar bonecos da Tripo dele no lugar dos bonecos montados por código; se faltar boneco, pode criar (autorizado a gastar os créditos que já existem; NÃO comprar crédito nem plano). Tripo logada no navegador do app do PC (studio.tripo3d.ai/pt/assets), 1.760 créditos em 27/12. Os personagens que já estão lá são dos jogos (lutador, policial, soldado, aventureiro) e NÃO servem para a MOVE: criar morador, visita e instalador (uniforme verde da MOVE, nunca preto), estilo animação 3D simpática, corpo inteiro em T, com rigging, e salvar os .glb em automacao/animacoes/bonecos/ para reutilizar. Personagens originais, sem rosto de pessoa real. Testar em 1 cena antes de renderizar tudo; manter cenário, voz e ritmo do Reel 2.
- (26/12) Caixa invisível: FEITA (animacoes/corte_caixa_invisivel). Voz do ChatGPT: antes de clicar em "Ler em voz alta", interceptar SourceBuffer.prototype.appendBuffer e juntar os pedaços (AAC pronto); devolver em base64 de 230 mil. Tempos das palavras: faster-whisper small na nuvem. Música: tocar a prévia na Biblioteca e pegar o link no XHR de get_tracks. Cenas com ondas/tremor: renderizar TODOS os quadros (interpolar borra).
- **(30/12/2026, João) PRONÚNCIA: a marca se FALA "muve" e se ESCREVE "MOVE".** Na voz da nuvem (Supertonic 3) escrever "Muvi"; Zigbee = "Zigbí". Conferir toda narração palavra por palavra (corte_wifi_zigbee/voz.py regrava até 2 reconhecedores entenderem a frase inteira).
- **(30/12/2026, João) Bonecos montados por código estão REPROVADOS ("feios", boca errada ao falar).** Usar sempre os da Tripo. Para a MOVE: animacoes/bonecos/bonecos_move.py (instalador de verde, morador grisalho, vizinho), feitos a partir dos .glb da Tripo. Ninguém mexe a boca: a voz é narração; personagem fala fora da boca, com legenda amarela.
- **Sons:** só gravados e livres: automacao/sons_cc0 (CC0) e a biblioteca do YouTube. Nada de bip sintetizado.
- Base: animacoes/corte_erro_narrado (cena2.py; 2 amostras, ~3 s/quadro na nuvem). Mudar história, enquadramento e música a cada episódio.

## REGRA DE DIVERSIDADE (João, 24/12/2026 — PERMANENTE, acima das regras de formato)
O João reclamou: "faz uma coisa e continua fazendo a mesma coisa, não diversifica". Todo Reel novo tem que mudar o PROCESSO, não só o tema: comparar com os 5 últimos do historico.md e ser diferente em pelo menos 4 de 5 itens (formato, personagem, gancho, estrutura, música). Nunca o mesmo formato 2 vezes seguidas ("antes→depois da mesma sala" já saturou: máx. 1 por semana).
Formatos em rodízio: (1) personagem atravessa a casa (ex.: Papai Noel, 24/12: câmera → fechadura → luz → cinema → boa noite); (2) visão da câmera de segurança com alerta; (3) um dia da casa em 15 s; (4) duas casas lado a lado; (5) obra real com áudio real; (6) a casa narrando em 1ª pessoa por texto; (7) mistério "o que está errado aqui?"; (8) contagem regressiva; (9) antes→depois.
Sempre olhar a DATA (Natal até 25/12, virada, férias/temporada no litoral, Carnaval...). Foto com vida: usar `animacoes/reel_natal_noel/vivo.py` (luz que acende em caminho, telão que se mexe, câmera com detecção, luzinhas piscando), nunca foto parada com zoom.

Manual que a rotina diária segue. Tudo aqui foi definido com o João.

## Conta e publicação
- Instagram: **@move.s.a**. Publicar pelo conector Windsor.ai, conta `17841461939593135` (MOVE).
  Nunca publicar nas outras contas conectadas (metalize.metalurgica, harmony_computer).
- Hospedagem dos arquivos: este repositório, branch `reels-move`. Link público:
  `https://raw.githubusercontent.com/harmonytecnologia-netizen/Harmony-/reels-move/<caminho>`
- **Tudo que vai para o feed também vai para o story** (create_story com o mesmo vídeo ou com uma arte 1080x1920 de divulgação).
- Publicar direto, sem esperar aprovação (pedido do João).
- Post diário às **12h** (horário de Brasília).

## REGRA VISUAL DO JOÃO (06/12/2026 — PERMANENTE, vale ACIMA de qualquer outra regra de imagem, inclusive as de "obra real" no feed/carrossel)
O João achou horrível o padrão de 01–06/12 (quadro/print de vídeo de obra com texto por cima; uma das fotos tinha lixo e fios no chão).
- **PROIBIDO** no feed, carrossel e stories: quadro/print tirado de vídeo, foto de celular da obra com texto por cima, foto com bagunça, entulho, lixo, fio solto, plástico, ferramenta largada, gente cortada ou tela de configuração.
- **Toda imagem de feed, carrossel e story = imagem ULTRARREALISTA gerada no ChatGPT do João**, no padrão das que ele aprovou (close do cabo de som clipado/organizado no forro, perfil de LED na marcenaria): detalhe técnico bonito e limpo, luz de revista, materiais nobres, profundidade de campo, sem pessoas de rosto, sem texto e sem marca na imagem. Legenda sempre com "Ambiente conceito."
- Texto na arte: só o título curto em serif + kicker (premium.py / carrossel_3d.py). A imagem é a protagonista; nada de foto amadora "segurando" o texto.
- Cada imagem é nova (regra de nunca repetir continua). Prompts guardados em `automacao/prompts_chatgpt/AAAA-MM-DD.md`.
- Antes de publicar, olhar cada arte: se houver qualquer sujeira, defeito de IA (mão, letra, cabo derretido) ou cara de amador, gerar de novo.
- Vídeo de obra real continua valendo só para REEL, e só se o trecho estiver limpo e bonito (sem entulho, sem bagunça); se não estiver, não usa.
- **Reels:** o João achou os Reels atuais muito ruins. Reel fraco não vai ao ar — melhor dia sem Reel. Ver "REELS — PADRÃO 06/12" abaixo.

## REELS — PADRÃO 06/12/2026
- Proibido: foto parada com zoom, vídeo de obra com bagunça, voz sintética, texto pequeno, abertura lenta.
- Base visual: imagens ultrarrealistas do ChatGPT em sequência de CLOSES de detalhe (cabo clipado, caixa entrando no gesso, LED acendendo, cortina fechando), com cortes rápidos (1–1,5 s), movimento de câmera suave e transição "antes → depois" (aceso/apagado, bagunça → organizado) feita com 2 imagens do mesmo enquadramento gerado no ChatGPT (pedir a 2ª como edição da 1ª).
- Quando houver gerador de vídeo por imagem (decisão do João), animar as mesmas imagens.
- 12–18 s, gancho com número/dor no 1º segundo em letra grande, música real da Biblioteca do YouTube, sem repetir faixa.

## FREQUÊNCIA OBRIGATÓRIA (combinado com o João em 13/11/2026 — vale acima de qualquer outra regra)
TODOS OS DIAS, sem falhar nenhum dia:
- **1 post de feed** (imagem 1080x1350) — publica às 12h.
- **1 carrossel** (5 a 7 slides) — publica às 19h.
- **No mínimo 3 stories PRÓPRIOS** (de 3 a 8), feitos para story (1080x1920): bastidor de obra, dica rápida, pergunta/enquete em arte ("responde no direct"), antes/depois, detalhe de produto, agenda aberta, cena conceito. Reel repostado NÃO conta como story próprio. Horários: 09h, 15h e 21h (pode haver mais de um por horário).
- **Tudo que for publicado no feed (feed, carrossel, Reel) também vai para o story** — isso é ALÉM dos 3 stories próprios.
- **Reels: 4 a 5 POR SEMANA (desde 27/11/2026 — substitui os 2 por dia).** Ver "NOVA ESTRATÉGIA DE REELS" logo abaixo. Dia sem Reel NÃO é falha; Reel fraco é.
- A fila (fila/AAAA-MM-DD/plano.json) deve ter sempre hoje + 3 dias prontos. Chaves do plano: "09h", "12h", "15h", "19h", "21h".

## NOVA ESTRATÉGIA DE REELS (aprovada pelo João em 27/11/2026 — vale ACIMA de todas as seções de Reels abaixo)
Diagnóstico: até 18/11 os Explica 3D de som faziam 740–1.758 views (43–45% assistido). Desde 19/11 TODOS os Reels ficaram em 34–215 views, pulo nos 3 s de 60–65%, inclusive de som. A queda veio com o formato de 18–19/11: voz de IA robótica (Iamin), imagem parada do ChatGPT com zoom e excesso de volume. Os vídeos de obra quase não foram usados (1 de 12 pastas).
1. **PROIBIDO voz sintética/IA nos Reels** (Iamin, ttsmp3, Piper, edge-tts etc.). A narração é **a VOZ DO JOÃO** (gravada por ele; ver "Voz do João"). Sem gravação dele: Reel só com texto grande na tela + áudio real/música. Rosto do João NÃO aparece (ele não quer imagem dele).
2. **Frequência:** 4–5 Reels/semana, só os fortes. Mix semanal: **3 de OBRA REAL** + **1–2 MOVE Explica 3D no formato de 13–17/11** (estúdio 3D, 20–23 s, número/caso na 1ª frase, correção antes de 8 s) com a voz do João.
3. **Reel de OBRA REAL (pilar principal):** vídeo em movimento da pasta "MOVE para postar" (obras_fila.md). Nada de foto parada com zoom.
   - 0–1 s: o momento mais impressionante (tela descendo, luz acendendo, som ligando, ambiente cheio) + dor/pergunta em texto grande ("Dá pra ouvir a música e conversar?", "Onde estão as caixas?").
   - **ÁUDIO REAL da obra** (a música tocando no ambiente, o som do sistema) é a prova — manter. Música de biblioteca só baixinha ou quando o áudio original não presta.
   - Formatos: antes × depois (obra crua → pronto, mesmo ângulo), "POV: você chega e…", bastidor com a dor escrita, "Onde estão as caixas?" (achar as caixas no forro).
   - 15–25 s, cortes a cada 1–2 s, local na legenda e no texto (Balneário Camboriú, Itapema, Porto Belo).
4. **Collab:** obra em estabelecimento (hotel, bar, pousada, posto) → convidar o perfil do lugar como coautor (Collab) — se a publicação pela API não permitir, avisar o João para adicionar o colaborador pelo app.
5. **Primeira hora:** responder comentários de verdade (conversa, não emoji).
6. Medir cada Reel em 24–48 h (aprendizados.md) e comparar com 13–17/11. Se obra real com áudio real não passar de 250 views em 3 tentativas, avisar o João.
7. **Feed, carrossel e stories seguem como estão.** Imagens do ChatGPT continuam valendo para feed/carrossel/stories, não como base de Reel.

### Voz do João (como funciona)
- Toda vez que houver Reel com fala, Claude escreve o roteiro (frases curtas, jeito de falar) em `automacao/voz_joao/roteiros/AAAA-MM-DD_tema.md` e avisa o João no celular.
- O João grava no celular (gravador ou áudio de WhatsApp mandado para ele mesmo), num lugar silencioso, celular a um palmo da boca, e salva em `C:\Users\PC\Videos\MOVE voz` com o nome do roteiro.
- Claude puxa o arquivo, trata com `scripts/voz_humana.py` (sem acelerar, sem cortar respiro) e monta o Reel.
- Teste em paralelo (grátis): clonar a voz do João no PC dele (GPU) com modelo aberto (F5-TTS/XTTS pt-BR) a partir de 2–3 min de gravação; só usar se ele aprovar que soa igual a ele.


## VARIEDADE OBRIGATÓRIA (pedido do João, 16/11/2026 — vale acima das listas de pautas)
Problema: de 13 a 18/11 quase todos os Reels foram de SOM e no mesmo formato 3D de estúdio. A MOVE é som + AUTOMAÇÃO + SEGURANÇA + REDE.
- **Rodízio de assunto** (a cada 4 Reels seguidos, no mínimo): 1 som, 1 automação (luz, cortina, cenas, voz, app), 1 segurança (câmeras, fechadura digital, alarme, portão, interfone, sensor), 1 rede/infra (Wi-Fi, rack, nobreak). Nunca 2 Reels de som seguidos.
- **Rodízio de formato** (nunca 2 iguais seguidos):
  1. MOVE Explica 3D de estúdio (o atual).
  2. **Bonequinho 3D** (personagem estilo animação, tipo Pixar, gerado no ChatGPT): morador, ladrão atrapalhado, técnico MOVE, cachorro. Historinha: problema → automação/segurança resolve. Imagens do ChatGPT em sequência + movimento de câmera (scripts/reel_premium.py) + texto grande.
  3. **Cena ChatGPT ultrarrealista** "antes × depois com um toque" (casa às escuras → cena "Cheguei"; portão; câmera no celular).
  4. **Casos da MOVE** com a Iamin.
  5. Obra real (vídeos do João) quando houver.
- **Imagens sempre pelo ChatGPT** (já era regra): personagens, ambientes, ícones. Manter o MESMO personagem em vários episódios (guardar a imagem de referência em `automacao/personagens/` e mandar junto no prompt).
- **Vozes:** narração em todo Reel que tiver fala. Opções, em ordem: (1) Piper faber, se `pt_BR-faber-medium.onnx` estiver em Downloads; (2) gravar a voz de leitura do ChatGPT (botão "ler em voz alta") se der para capturar; (3) só texto + efeitos. Personagens podem ter vozes diferentes (Piper tem outras vozes pt_BR).
- **Não repetir (pedido do João, 16/11/2026):** usar criatividade; formato, gancho, música e efeitos só se repetem quando as métricas provaram que funcionou (aprendizados.md). Decidir pelo que o Instagram entrega (retenção nos 3 s, % assistida, envios e salvamentos), não pelo gosto.
- **REGRA DE MÚSICA E EFEITOS (pedido do João 18/11/2026 — PERMANENTE): Proibido trilha MOVE Original sintetizada e efeitos básicos (plim/clique/whoosh repetido) — pedido do João 18/11/2026.** Nunca mais usar `musicas/MOVE_original_*.mp3`. Cada Reel leva faixa REAL e chamativa da Biblioteca de áudio do YouTube, de gênero que combine com o tema: eletrônico/house moderno para automação, suspense/trap leve (Hip-Hop dramático) para segurança, cinematográfico/grave para som, lo-fi/chill premium para rede. Uma faixa por Reel, sem repetir o historico.md. Efeitos: poucos e com propósito — `impacto` (grave na virada), `riser` (antes da correção), `swoosh` (cinematográfico) em efeitos_sonoros.py; na dúvida, menos efeito e mais música. Mixagem: narração por cima, música −14 dB sob a voz, loudness final −14 LUFS (`scripts/remixar_trilha.py config.json` troca a trilha de um Reel pronto sem recodificar a imagem; o trecho mais forte da faixa é escolhido sozinho).
- **Música/som diferente a cada Reel:** as trilhas "MOVE Original" sintetizadas soam todas parecidas → parar de usar como padrão. Variar gênero conforme o clima do vídeo (comédia/suspense para segurança, eletrônico leve para automação, cinema/grave para som) com faixas da Biblioteca de áudio do YouTube, nunca repetindo faixa do historico.md. Efeitos sonoros também variam (não sempre whoosh+plim).
- **Personagem andando/falando:** ChatGPT não gera mais vídeo (Sora foi encerrado em 26/04/2026). Para movimento real é preciso um gerador de vídeo (Gemini/Veo, Kling…) — aguardando decisão do João. Até lá: imagens do ChatGPT + movimento de câmera + voz.
- Pautas de SEGURANÇA: câmera que só grava depois do roubo × câmera com alerta no celular; fechadura digital (senha, digital, app, acesso temporário para diarista); portão pelo app; interfone no celular; sensor de presença acendendo a luz ("casa parece ocupada" na viagem); simulação de presença ✔ (Reel 23/11); alarme integrado à luz; câmera sem Wi-Fi bom = câmera cega; nobreak no rack (cai a luz, câmera para).
- Pautas de AUTOMAÇÃO: cena "Cheguei", "Boa noite", "Cinema", "Saí de casa" (desliga tudo); cortina no horário do sol; luz que acompanha o dia; Alexa × automação de verdade; módulo sem neutro; ar-condicionado pelo app; irrigação automática; um botão que faz tudo.


## NOVO FORMATO DOS REELS (desde 18/11/2026 — pedido do João)
Todo Reel novo leva **narração feminina da Iamin** no estilo "Você sabia? Olha só por que isso acontece…" + **música diferente e chamativa** (nunca repetir faixa do historico.md). (A decisão de 18/11 de manter os Reels prontos até 20/11 foi ANULADA pelo João às 23h40 de 18/11: os Reels da fila de 20 e 21/11 tiveram trilha e efeitos trocados em 19/11.)
- **Voz (ATUALIZADO 25/11/2026 — o João achou a voz da Iamin "muito ruim", robótica):**
  - Ordem de fonte da voz: (1) **voz neural da Microsoft pt-BR — `pt-BR-ThalitaMultilingualNeural` (1ª) ou `pt-BR-FranciscaNeural`** (grátis): `edge-tts` onde houver rede para speech.platform.bing.com (a nuvem NÃO tem — testado 25/11), ou um site grátis de vozes neurais no navegador do app do PC (registrar aqui qual funcionou, sem captcha); (2) voz do ChatGPT (botão "ler em voz alta", voz feminina natural) se der para capturar; (3) **só em último caso** ttsmp3.com → Camila (voz antiga, robótica). NÃO usar ttsmaker (captcha). Usar a MESMA voz em todos os Reels da Iamin.
  - Tratamento: SEMPRE `python3 automacao/scripts/voz_humana.py voz_raw.mp3 voz.wav` (respiros de 0,3 s, EQ de locução, de-esser, compressor, ambiência leve, -16 LUFS). PROIBIDO o antigo `silenceremove` 0,22 s + `atempo=1.07`: cortava os respiros e acelerava, deixando a voz picotada.
  - Roteiro escrito como FALA, não como texto: frases curtas (até ~10 palavras), vírgulas e reticências onde a pessoa respiraria, palavras de conversa ("olha só", "sabe aquele…", "pois é", "aí que tá"), pergunta no começo com entonação de pergunta, nada de siglas lidas letra a letra sem necessidade (escrever "cabo de rede" em vez de "RJ quarenta e cinco"). ~18–20 s falados; a correção tem que ser falada antes de 7 s.
- **Música:** Biblioteca de áudio do YouTube Studio (navegador do app, logado): filtro Genre (clicar no campo "Search or filter library" → Genre) → passar o mouse na linha → rolar a tabela para a direita → botão Download.
  - **Desde 08/12/2026 (download do navegador não cai em Downloads):** na aba da Biblioteca, interceptar `fetch` no javascript_tool, clicar no botão Download da linha (`ytmus-library-row` → `ytcp-button` "Download"): a resposta de `creator_music/get_tracks` traz o link `redirector.googlevideo.com/videoplayback?...ext=mp3` (vale ~1 h). Esse link baixa direto na NUVEM com `curl -L` (testado: 200). Salvar em `automacao/musicas/Nome - Autor.mp3`.
  - Imagens do ChatGPT: o retorno do javascript_tool é cortado em ~250 mil caracteres em algumas abas → guardar o dataURL em `window.__d` e devolver em pedaços de 250 mil (`CK:nome:i:...:END`); o último pedaço, se pequeno, precisa de enchimento para ser salvo em arquivo. Em página nova do ChatGPT `eval` é bloqueado (CSP): escrever o código inteiro em cada chamada. Botão de envio: `[data-testid=send-button]` ou `button[aria-label=Enviar]`.
- **Imagens do ChatGPT em paralelo:** até 9 abas no navegador do app (cada aba = nova conversa, 1 imagem). Para baixar sem abrir a imagem: na aba, javascript que pega a última `img` com alt "…gerada" e dispara um `<a download="nome.png">` com o blob (cai em Downloads, às vezes como .tmp → trazer na hora com device_stage_files).
- **Montagem:** `scripts/kenburns.py cenas.json anim.mp4` (movimento de câmera + transições) → `scripts/iamin_selo_final.py` (selo "Iamin da MOVE explica" + tela final) → `kit_instagram/scripts/montar_explicativo.py` (cartões com contorno 5, narração, efeitos, música com ducking). Modelos: `animacoes/automacao_sai_de_casa` (cena ChatGPT ultrarrealista) e `animacoes/rede_tv_travando` (bonequinho 3D Pixar, mesmo morador de personagens/morador_45.jpg).
- Final com pergunta de 1 palavra ("comenta: sim ou não", "cabo ou Wi-Fi") — teste do aprendizado de 17/11 (CTA de direct não gera comentário).

## MOVE Explica 3D premium (padrão dos Reels desde 14/11/2026)
Origem: o Reel 3D da impedância (13/11) fez 1.758 views / 1.474 contas (os outros Reels: 17–48), 90 curtidas, 8 salvamentos, 3 envios; pulo nos 3 s = 40% (outros 71–92%); tempo médio 12,7 s de 31 s → a maioria saiu na metade da explicação.
Regras (melhorias a partir dessa análise):
- Visual 3D PROFISSIONAL, não cartoon: produtos realistas (caixas com gabinete de madeira, cone, tweeter, bornes, cabos com ponta dourada, amplificador, rack, teclado, módulo, motor de cortina...), estúdio escuro, piso com reflexo, luz de recorte verde da marca + quente, profundidade de campo, câmera sempre em movimento lento. Erro em VERMELHO, certo em VERDE (anéis de som, ondas, LEDs).
- 20 a 23 s no máximo. Gancho = pergunta-dor em 1 frase + close no produto (0–3 s). O "porquê" visual até 8 s. A correção até 13 s. Resultado + CTA "salva pra conferir" nos últimos 5 s.
- Narração (Piper faber, velocidade 0.88–0.92) + texto grande em 2 linhas por cena (montar_explicativo.py) + poucos efeitos cinematográficos (impacto, riser, swoosh — ver regra de música abaixo) + música real com ducking.
- Um tema por vídeo, prático, que a pessoa consegue conferir em casa. Precisão técnica conferida.
- Modelo: automacao/animacoes/explica_polaridade_3d (cena.py + montagem.json). Render: PC do João (GPU) quando ligado; plano B na nuvem a 12 qps (renderizar quadros pares, interpolar para 24) ~70 min por vídeo.
- Ferramentas (15/11/2026): `animacoes/lib3d.py` (materiais, caixa, amplificador, cabo, anéis, texto 3D, câmera, render) — cada cena nova fica curta; `animacoes/fila_render.sh pasta1 pasta2…` renderiza em sequência na nuvem (STEP=2, SAMPLES=8, ~15 s/quadro → ~65 min por Reel); `animacoes/montar_reel3d.sh pasta` interpola 12→24 qps e monta; `animacoes/por_na_fila.py pasta dia hora thumb_ms` copia para a fila com a legenda. Na nuvem o bpy vem do pip (`pip install bpy==5.3.0`). Voz Piper: o modelo NÃO vem no repositório (gitignore) e a nuvem não acessa o Hugging Face → precisa de Downloads conectada (pt_BR-faber-medium.onnx + .onnx.json); sem ele o Reel sai só com texto + efeitos + música.
- Retenção (16/11, 3 Reels 3D: impedância 31 s, polaridade 22,7 s, 60 W 22,8 s): pulo nos 3 s estável em 41–42% e % assistida em 38–44% nos três, mesmo encurtando. Duração não é mais a alavanca: manter 20–23 s e mexer na ORDEM — a correção/resultado certo tem que aparecer antes de 8 s (tempo médio fica em 8,7–12,6 s).
- Pautas (ir rodando): impedância ✔, polaridade ✔, sub dentro do móvel ✔, crossover 80 Hz ✔, altura e ângulo das caixas surround, distância do sofá x tamanho da tela, cabo de caixa fino demais ✔, ganho do amplificador saturando, tomada sem terra, fio solto no borne ✔, Wi-Fi sem cobertura x access point, cabo de rede mal crimpado ✔ (23/11), roteador fechado no rack ✔, módulo sem neutro, LED piscando com dimmer, Zigbee x Wi-Fi, cena "Cheguei", motor de cortina e sanca rasa, keypad x interruptor comum, som ambiente por zona, caixa de embutir no gesso (recorte e moldura), projetor x TV, tratamento acústico (eco), vizinho reclamando do grave.

## Série "Gato por lebre" (pedido do João, 14/11/2026)
Objetivo: mostrar que o cliente que compra sozinho muitas vezes leva "gato por lebre", valorizar o projeto técnico da MOVE e virar renda (ver "Plano de renda" abaixo).
- Origem real (14/11): cliente comprou um amplificador "60 W" e ligou 4 caixas achando que cada caixa teria 60 W. Os 60 W eram o total → 30 W por canal → com 2 caixas por canal, ~15 W para cada caixa. O João trocou por um amplificador digital (classe D) pequeno, de 100 W reais, e o som ficou bem mais forte e limpo.
- Formato: caso real contado como história ("o cliente comprou… achou que… na verdade…"), depois a conta simples na tela e a solução. Pode ser Reel MOVE Explica 3D, carrossel ou story. Pode usar formato de conversa (cliente pergunta × técnico MOVE explica).
- Regras: NUNCA expor o cliente (sem nome, rosto, endereço ou casa identificável); NÃO falar mal de marca nem citar o produto/marca comprado no começo da série — falar do TIPO de aparelho; nada de humilhar quem errou ("é muito comum, a embalagem engana").
- Precisão técnica (conferir sempre): diferenciar watts RMS × PMPO/"pico"; potência total × por canal; potência medida em qual impedância (4 Ω × 8 Ω) e com quanta distorção. Caixas em paralelo dividem a potência do canal e baixam a impedância (risco para o amplificador); em série, a potência cai. Classe D não é "sempre melhor": a vantagem é eficiência (esquenta pouco, potência real em tamanho pequeno). O ganho de som vem de potência REAL e folga sem distorcer. Para o som parecer "o dobro" de alto é preciso bem mais potência — não prometer "dobro" em números; dizer "muito mais forte e limpo".
- Pautas da série (ir rodando, intercalar com as outras): 60 W que viram 15 W por caixa (caso de 14/11) ✔ feito 15/11, RMS × PMPO na caixa do produto, amplificador digital pequeno × analógico grandão, potência total × por canal, ligar 4 caixas num amplificador de 2 canais, caixa "1000 W" de loja, caixa barata × caixa boa com o mesmo amplificador, receiver de home theater "7.1" que não aguenta as caixas, cabo de caixa fino demais, sub ativo × passivo, Alexa/smart speaker × som ambiente de verdade, kit automação de loja × projeto, lâmpada Wi-Fi × módulo no interruptor, roteador de operadora × rede bem feita.

## Série em partes com suspense (pedido do João, 14/11/2026)
- Alguns temas viram "Parte 1" e "Parte 2". A Parte 1 conta o problema e PARA no momento de maior tensão (ex.: "ele ia ligar esse fio no amplificador… o que acontece?"), com texto "PARTE 2 no perfil" e na legenda: "Parte 2 hoje às 19h no perfil — segue pra não perder".
- A Parte 2 sai NO MESMO DIA (Parte 1 às 12h, Parte 2 às 19h — usa os 2 Reels do dia), começa com 2 s de recapitulação ("Na parte 1…") e entrega a resposta + CTA. Story às 15h e às 19h avisando "Parte 2 saindo".
- Suspense honesto: a tensão tem que ser verdadeira. Nada de "vai explodir" se não explode; usar o risco real ("o amplificador entra em proteção", "pode queimar o canal", "o grave some").
- No máximo 1 série em partes por semana, para não cansar. Bons temas: os casos "Gato por lebre", ligar 4 caixas num amplificador de 2 canais, caixas em paralelo abaixo de 4 Ω, módulo sem neutro.

## Série "Casos da MOVE" (historinha, desde 14/11/2026)
- Formato: cliente com nome fictício tem um problema → tentativas que não resolvem → MOVE acha a causa → correção → resultado + "E você, o que faria? Comenta aí". 3D no padrão MOVE Explica, 20–23 s, cartões com série "CASOS DA MOVE" (marca_casos.json).
- Iamin aparece em selo com balão (iamin_ov.py) no gancho, na virada e no final. Ela não diz que instalou nem que o caso é dela; se o caso não for real, legenda diz "Nome fictício, problema real (e muito comum)".
- Modelo: animacoes/casos_rafael_chiado (cena.py, montagem.json, iamin_ov.py). 1º episódio: Rafael, som chiando (áudio junto da energia no eletroduto) — 14/11.
- Render: na nuvem leva ~17 s/quadro (2 CPUs) → ~75 min com STEP=2; deixar com setsid nohup. No PC (GPU): Downloads\MOVE_render3D\RENDER_CASOS.bat (precisa abrir pelo Explorer — só clique; se houver janela "Salvar" aberta do Chrome/app, ela bloqueia o controle).

## Destaques do Instagram (reorganizados em 14/11/2026)
Ordem no perfil: Casos da MOVE, clientes (do João), Obras, Orçamento, Automação, Aprendendo sobre (nome cortado em 16 letras), Lanchas som, Projetos (antigo, Harmony).
- Capas: automacao/destaques/capa_*.jpg (ícones do ChatGPT em destaques/icones_chatgpt.png). Para criar destaque pelo navegador: publicar a capa como story (Windsor), depois Perfil → Novo → marcar capa + stories → escolher a capa.
- Cada Reel novo vai para o destaque do tema (Casos da MOVE ou Aprendendo sobre som) depois de publicado o story.

## Ler as métricas de cada vídeo (pedido do João, 14/11/2026)
Todo Reel/post é estudado depois de 24–48 h e o aprendizado vale para o próximo:
- Ver: views, contas alcançadas, pulo nos 3 s, tempo médio assistido × duração, retenção, curtidas, salvamentos, envios, comentários e seguidores ganhos.
- Comparar com a média dos últimos Reels e anotar em `automacao/aprendizados.md` (criar se não existir): data | post | números | o que deu certo | o que deu errado | o que mudar no próximo.
- Duração, gancho, ritmo e formato NÃO são fixos: ajustar pelo que os números mostrarem (hoje 20–23 s porque a maioria saiu na metade do Reel de 31 s). Testar uma mudança por vez para saber o que funcionou.
- Antes de produzir qualquer Reel/carrossel novo, ler `automacao/aprendizados.md`.
- **Dado de 17–20/11 (3+ posts):** Reels 3D fora de SOM (Wi-Fi 215, segurança 127, neutro 181 views) ficam 7–10x abaixo dos de som (740–1.469) com a mesma duração, e a % assistida cai de 43–45% para 25–33%. O rodízio de assunto (regra do João) continua; o que muda nos Reels de automação/segurança/rede: 1ª frase com número ou caso real ("60 W para 4 caixas?" foi o melhor gancho) e o sintoma visível no 1º s, correção antes de 7 s. Se os próximos 3 fora de som continuarem <250 views, avisar o João para decidir a proporção som × outros. **Atualização 24/11:** nobreak 3D (20/11) fez 124 views, pulo 65%, tempo médio 3,6 s — 4º fora de som seguido abaixo de 250 (1 de 3 do teste). **Atualização 25/11 — teste concluído:** simulação de presença 24/11 (127 views, 30%) e RJ45 24/11 (188 views, 37%) também abaixo de 250 → 3 de 3 abaixo; João avisado para decidir a proporção som × outros. Até ele decidir, manter o rodízio e, nos fora de som, número na 1ª frase (RJ45 "500 mega… 94" teve a melhor % assistida fora de som). Obra real rende mais como FEED (Candeias 20/11: feed 89 views / 51 contas × Reel 49 views / 38 contas, pulo 60%): foto/vídeo de obra bonito sem dor vai para o feed das 12h, não para o Reel. **Atualização 26/11 (8 Reels):** desde 19/11 TODOS os Reels ficaram entre 34 e 215 views (segurança 127, neutro 181, nobreak 124, simulação 127, RJ45 192, **surround de SOM 117**, keypad 34), com 26–37% assistido; até 18/11 os Explica 3D de som faziam 740–1.469 views e 43–45%. Como o Reel de som de 25/11 também caiu, o tema não explica sozinho a queda; ela coincide com a troca de formato de 18–19/11 (narração da Iamin + música nova + cenas ChatGPT). Sugestão ao João (decisão dele): testar 1 Reel de som no formato de 13–17/11 (mesma duração e gancho com número) para separar formato × tema.

## Plano de renda do Instagram (visão do João, 14/11/2026)
1. Agora: conteúdo educativo + "Gato por lebre" para atrair cliente de obra (orçamento pelo direct). Ainda sem indicar produto específico.
2. Depois (perfil mais forte): indicar produtos/ferramentas que a MOVE usa (ex.: ferramenta utilitária de instalação), com link — avaliar afiliado ou venda própria.
3. Mais para frente: curso de automação e sonorização para quem segue o perfil. Para preparar desde já: guardar os melhores Reels/carrosséis por tema (viram módulos), marcar nos comentários/directs quem pergunta "como aprender", e registrar em `automacao/historico.md` quais pautas técnicas performam melhor.

## Fluxo diário
1. Verificar `C:\Users\PC\Videos\MOVE para postar` no computador do João.
   Comparar com `historico.md` para saber quais vídeos já foram usados.
2. **Se tiver vídeo novo:** fazer um Reel PRO (ver "Padrão de edição"), publicar como Reel e também como Story.
3. **Se não tiver vídeo:** fazer conteúdo educativo sobre instalação (lista de temas abaixo), em vídeo com a avatar **Iamin** quando ela estiver pronta (`iamin/`). Até lá, fazer Reel explicativo ilustrado (desenhos/ícones animados, textos) ou carrossel.
4. Registrar no `historico.md`: data, tipo, tema, vídeos usados, música usada, media id.

## Padrão de edição (Reel PRO)
- Formato 1080x1920, 30 fps, H.264 + AAC 48 kHz, até ~30 s.
- Começa com `assets/intro_som.mp4` (intro de Som escolhida pelo João) e termina com `assets/tela_final.mp4`.
- Estabilização (vidstabdetect/vidstabtransform), hqdn3d, cas (nitidez), cor vintage quente (ver `scripts/pro.py`).
- Cortes no tempo da música (librosa beat_track), transições xfade variadas (circleopen, smoothleft, hblur, zoomin, fadewhite, slideup, fadeblack), zoom lento alternado por cena.
- Legendas numeradas (01, 02…) em caixa alta, Inter SemiBold, com animação de subida.
- **Música diferente a cada post** — nunca repetir uma faixa do `historico.md`. Fonte: Biblioteca de áudio do YouTube Studio (já logado no navegador do app Claude), gêneros Jazz & Blues / vintage / soul. Baixa para `C:\Users\PC\Downloads`.

## PADRÃO PREMIUM (obrigatório desde 11/11/2026)
Público de ALTO PADRÃO. Nada de desenho simples/casinha. Visual realista, ultra fino, estilo revista de arquitetura:
- Foto em tela cheia (real da obra/projeto, ou gerada no ChatGPT), luz quente e baixa, materiais nobres, muito respiro.
- Título em serif elegante (automacao/fonts/Playfair-400-normal.ttf), texto curto; detalhes em Inter Light com espaçamento largo; kicker em verde-menta.
- Logo MOVE pequeno no topo, @move.s.a discreto embaixo. Ver automacao/scripts/premium.py (feed 1080x1350 e story 1080x1920).
- Marcas (JBL, Bose, Klipsch, Harman Kardon, etc.): podem ser citadas como referência no texto. NUNCA usar logos ou fotos oficiais das marcas.
- Imagens geradas por IA: sempre escrever "Ambiente conceito." na legenda. Nunca apresentar como obra real.

## REGRA: nunca repetir imagem (pedido do João, 17/11/2026 — PERMANENTE)
- Nunca repetir a mesma imagem/quadro dentro de um post (carrossel: cada slide com imagem própria) e nunca reutilizar imagem já publicada em post anterior (conferir historico.md e fila/ anteriores). Exceção única: o story de divulgação do próprio post do dia.
- Cada slide/post com imagem que combine com o texto daquele slide.
- Fontes de imagem: ChatGPT do João (uma imagem por mensagem; pode abrir várias abas/conversas em paralelo) + quadros reais tirados dos vídeos de obra em `C:\Users\PC\Videos\MOVE para postar` (escolher os momentos mais bonitos e nítidos; esconder marca de fabricante).
- PARAR de usar os quadros de `reels/move-reel-01.mp4` (`automacao/planob/obra_quadro_*.jpg`) e as fotos repetidas de `site/img/` (teclado/interruptor de vidro, r_sala, voz, hero, app etc.).
- Download do ChatGPT: o .tmp em Downloads some em poucos minutos (janela "Salvar" do app). Trazer com device_stage_files logo depois de baixar.

## REGRA: parte gráfica sempre pelo ChatGPT (pedido do João, 11/11/2026)
Toda arte visual (fundos, ambientes, texturas, capas, cartões, peças impressas, personagem) é gerada no ChatGPT do João com prompt bem escrito. O logo MOVE e os textos pequenos são aplicados por cima no script (o ChatGPT deforma letras de logotipo e textos miúdos). Nada de desenho feito só com código quando o ChatGPT puder gerar.

## Gerar imagens realistas (ChatGPT do João)
- No navegador do app Claude (aba chatgpt.com, já logada na conta Plus do João), escrever o prompt e pedir a imagem.
- Prompt base: "Crie uma imagem fotográfica ultrarrealista, formato vertical 4:5. [ambiente de alto padrão: home cinema, living com som embutido, área gourmet, suíte com automação de cortinas, adega...]. Luz quente e baixa, contraste cinematográfico, atmosfera de revista de arquitetura (Architectural Digest), lente 24mm, materiais nobres com textura real. Sem pessoas, sem textos, sem logotipos e sem marcas visíveis."
- Abrir a imagem e clicar no ícone de download (topo). O arquivo cai em C:\Users\PC\Downloads como .png ou .tmp (o .tmp já é o PNG completo). Trazer com device_stage_files LOGO após cada download: se o João cancelar a janela "Salvar", o .tmp some. Reel com imagens: scripts/reel_premium.py (zoom supersampling, sem tremido).
- **(10/12/2026) Envio de prompt:** o campo `.ProseMirror` guarda rascunho antigo entre abas → antes de `insertText`, fazer `selectAll`+`delete` e conferir `el.innerText.length` == tamanho do prompt antes de clicar em enviar (senão o rascunho vai junto e a imagem sai errada). Na Biblioteca do YouTube o link do `get_tracks` agora vem por XMLHttpRequest (interceptar XHR, não fetch).
- **(15/12/2026) Retorno do javascript_tool é cortado SEM aviso** (uma imagem de 1 MB voltou com 262 mil caracteres e o arquivo ficou corrompido): sempre `toDataURL('image/jpeg',0.88)` em `window.__d` e devolver em pedaços de 230 mil (`'CK:nome:i:'+pedaço+':END'+'#'.repeat(150000)`, o enchimento garante que o retorno vá para arquivo), conferindo cada imagem com PIL. `preview_start` reaproveita a aba aberta (a conversa anterior some da tela, mas continua gerando): para várias abas use `tabs_create` + `navigate`. O ChatGPT às vezes entrega 2 versões ("Qual imagem você prefere?"): pegar a 1ª.
- **(21/12/2026) Extração em 1 chamada por imagem:** `toDataURL('image/webp',0.8)` cabe inteiro num retorno (testado até 340 mil caracteres sem corte): `'CK:nome:0:'+d.length+':'+d+':END'+'#'.repeat(20000)`, conferindo o comprimento ao decodificar. Se a aba em segundo plano não mostrar a imagem pronta, rolar a conversa até o fim e tirar um screenshot da aba (ela só carrega assim).
- **Desde 07/12/2026 o download do navegador do app não chega em Downloads.** Método que funciona: no javascript_tool da aba, desenhar a última `img` "…gerada" num canvas e retornar `'IMGKEY:<nome> IMGB64:'+canvas.toDataURL('image/jpeg',0.95)` (uma imagem por chamada; o retorno grande é salvo em arquivo e decodificado). Mandar no máximo 3–4 imagens ao mesmo tempo (mais que isso = "limite temporário" de ~3 min). Na 1ª tentativa numa aba recém-aberta o `insertText` às vezes falha: repetir. Modelo de Reel no padrão 06/12: `animacoes/reel_cena_cinema/montar.py`.

## Identidade visual
- Cores: verde-menta `#54DFAE`, fundo `#0D1B17`, texto `#F2F5EF`, secundário `#A9BBB3`, contorno `#2C443A`.
- Fonte: Inter (títulos Bold/SemiBold). Logo sempre como imagem (`assets/logo_claro.png` em fundo escuro, `assets/logo_escuro.png` em fundo claro).
- Tom: moderno, profissional, sofisticado e próximo. Evitar promessas como "segurança total", "funciona com qualquer equipamento".
- Fim das legendas: convite para falar com a MOVE / enviar a planta. Hashtags: #AutomaçãoResidencial #Sonorização #CasaInteligente #HomeTheater #SmartHome #MOVE (variar).

## Temas para dias sem vídeo (rodar, sem repetir)
1. Como medir a posição das caixas de som de embutir no forro
2. Como recortar o gesso para a caixa de embutir (gabarito, serra copo, acabamento)
3. Como passar o cabo de som antes do forro (bitola, identificação)
4. Altura ideal da TV e distância do sofá
5. Projetor e telão: distância e tamanho de tela
6. Posição das caixas no home theater 5.1
7. Som ambiente por zonas (multiroom)
8. Onde colocar access points de Wi-Fi
9. Fio neutro no interruptor: por que importa na automação
10. Cenas de automação: "Cheguei", "Boa noite", "Cinema"
11. Cuidados com o rack: ventilação e organização
12. Antes e depois de uma obra

## Iamin (personagem ilustrada)
Ver automacao/iamin/FICHA.md. Estilo pintura digital aprovado. Story "Dica da Iamin" 1x por semana + capas de carrossel.

## Cronograma (fonte da verdade)
Planilha "Cronograma Instagram MOVE": https://claude.ai/artifact/U6qvqshwLh2DwVRFHhDJE8
- Aba "Cronograma": cada dia tem 09h (story próprio), 12h (feed + story; Reel + story às seg/qua/sex), 15h (story próprio), 19h (carrossel + story) e 21h (story próprio), com tema, título, status e música. Ver FREQUÊNCIA OBRIGATÓRIA.
- Ao produzir um lote, seguir os temas da planilha, na ordem, e atualizar a coluna Status ("Pronto (na fila)", depois "Publicado").
- Dias marcados "Aguardando vídeo": usar vídeos da pasta MOVE para postar; se não houver, fazer Reel conceito do mesmo tema.

## Dica da Iamin (Reel semanal)
- 1 Reel por semana com a Iamin ilustrada explicando um tema (ver lista de temas). Modelo: `fila`/reel `reels/iamin_dica_01_home_theater.mp4`.
- Estrutura: cena 1 Iamin de corpo inteiro (`iamin/iamin_full_pad.png`) com a pergunta-gancho; 4 cenas de ambiente com dica numerada e selo da Iamin (`"badge": "automacao/iamin/avatar.png"` no cfg do `scripts/reel_premium.py`); cena final Iamin mais próxima (`iamin/iamin_close_pad.png`) com "Salve para a sua obra"; tela final.
- Ela explica, não dá depoimento nem diz que instalou nada. Legenda termina com pergunta + "Salve" + "Ambientes conceito.".
- Versão GRÁTIS (decisão do João em 11/11): Iamin em imagem com movimento de câmera, sem voz. Vídeo com ela andando/falando (Veo/Kling) só mais para frente, se ele decidir assinar. Roteiros falados prontos em `iamin/roteiros.md`.
- Temas da série, em ordem (1 por semana, sem repetir):
  1. (feito 11/11) Home theater: posição das caixas
  2. Caixa de embutir × caixa aparente: o que muda no som e na decoração
  3. Qualidade de som: por que caixa boa sozinha não basta (amplificador, cabo, acústica)
  4. Cenas de automação: "Cheguei", "Boa noite", "Cinema" (uma por cena)
  5. Som por zonas: cada ambiente com sua música
  6. Níveis de projeto: de bom a referência (marcas só no texto, nunca logos)
  7. Telão × TV: quando cada um vale a pena
  8. Automação de cortinas e luz: o que pensar antes da obra

## Engajamento (todas as legendas)
- Primeira linha = gancho (pergunta ou afirmação forte), antes do "mais".
- Terminar com: uma pergunta simples para comentar ("Qual você escolheria: A ou B?"), um pedido de salvar/enviar, e o convite para o direct.
- Stories: usar enquete/pergunta no texto da arte ("Responda: sua sala já tem…?") e repostar o Reel do dia.
- Responder comentários 2x por dia (tarefa agendada). Registro em `automacao/comentarios.md`.

## Respostas a comentários (regras)
- Tom: educado, sofisticado e próximo, 1–2 frases, chamar pelo nome quando der, no máximo 1 emoji.
- Nunca falar preço, prazo ou prometer resultado; para orçamento: "Te chamamos no direct" / "Chama a gente no direct".
- Elogio → agradecer. Dúvida técnica simples → responder curto e convidar para o direct. Pergunta de preço → direct.
- Reclamação, crítica, spam, ofensa ou assunto delicado → NÃO responder, NÃO ocultar, NÃO apagar: só registrar e avisar o João.
- Nunca responder comentários da própria conta (move.s.a). Responder cada comentário uma única vez.
- Direct (DM) não é acessível pelo conector; esses o João responde no app.

## Aprendizados das métricas (11/11/2026)
- Reels com 71–100% de pulo nos 3 primeiros segundos: o gancho tem que aparecer no 1º segundo. A intro do logo NÃO abre mais o Reel: começar direto na imagem mais forte + frase-gancho; logo MOVE só na tela final.
- Público real: 56% homens, 35–54 anos (60%), litoral norte de SC (Balneário Camboriú, Itapema, Itajaí, Camboriú, Blumenau, Florianópolis, Brusque, Joinville). Citar essas cidades nas legendas/obras.
- Melhores posicionamentos no anúncio: Reels e Feed do Facebook (~R$ 15 por conversa).

## Aprendizados das métricas (14/11/2026 — 9 posts estáticos × Reels)
- Padrão em 9 posts estáticos (6 feeds + 3 carrosséis, 11–14/11): alcance de 5–18 contas (só a base) e ZERO curtida/salvo/envio em todos, com ambiente conceito ou tema técnico. Os 2 Reels MOVE Explica 3D (impedância 1.823 views/1.531 contas; polaridade 260 views em ~2 h, pulo 35%) são o que traz gente nova. Os Reels de ambiente conceito/obra ficaram em 17–48 views (pulo 71–92%).
- Regra: o esforço de produção vai primeiro para os Reels MOVE Explica 3D. Feed e carrossel continuam obrigatórios (frequência), mas com capa de dor técnica/pergunta em 1 frase grande (estilo do Reel, pode usar quadro do 3D) em vez de só ambiente bonito. Reel de "ambiente conceito" sem explicação não é mais usado como Reel do dia.

## Aprendizados das métricas (17/11/2026 — 3 Reels Explica 3D de 22–23 s)
- Padrão em 3 Reels Explica 3D de 22,7–22,8 s (polaridade 14/11, 60 W 15/11, subwoofer 15/11): 1.300–1.470 views / 1.080–1.170 contas cada, tempo médio 8,7–10,2 s. O público sai por volta de 9–10 s → a correção ("o jeito certo") tem que estar na tela ANTES de 9 s. Manter 22–23 s.
- Os 3 tiveram 0–3 comentários: o CTA "manda no direct" não gera comentário. Testar final com pergunta A/B curta que se responde com 1 palavra.
- Horário (12h × 19h) não mudou o resultado dos Reels (1.469 × 1.347 views no mesmo dia).
- Reel "Casos da MOVE" (historinha) teve 215 views (7x menos): abrir com o sintoma no 1º segundo, não com o personagem.

## Aprendizados das métricas (18/11/2026 — feeds projeto real × ambiente conceito)
- Padrão em 5 feeds de imagem (12–17/11): os 2 com foto de PROJETO/OBRA REAL (área gourmet 14/11, cozinha LED 15/11) fizeram 36–38 views / 21–25 contas; os 3 de AMBIENTE CONCEITO (suíte 12/11, boa noite 13/11, dia de instalação 17/11) fizeram 15–31 views / 11–12 contas. Todos com 0 interação.
- Regra: o feed das 12h usa foto de projeto/obra real da MOVE sempre que houver (quadros de vídeo real com mais de 7 dias servem); ambiente conceito só quando não houver nenhuma real disponível, e sempre com pergunta/dor grande na arte.
- **Atualização 01/12 (3+ posts):** os 3 melhores feeds do perfil são obra real: Candeias BC 89/51, posto BC 75/50, espelho LED A×B 64/45 — ~3x os de conceito (22–27 / 14–15). Negócio conhecido do litoral com a cidade no texto é o melhor tema de feed. Mas TODOS os 7 feeds de obra real tiveram 0 curtidas/comentários: o alcance veio, a conversa não. Próximo teste (1 mudança): pergunta de resposta em 1 toque na arte e na legenda ("Manda um 🔊 se quer assim").

## Aprendizados das métricas (19/11/2026 — 6 carrosséis 13–18/11)
- Padrão em 6 carrosséis (projetor×TV 13/11 21h, rack 14/11 19h, fio neutro 17/11 15h, TV na medida 18/11 19h e outros): 5–14 contas e ZERO curtida/salvo/envio em todos. Horário (15h, 19h, 21h) e tema prático não mudaram nada; a capa de "título + ambiente" não é mostrada além da base.
- Regra: a capa (slide 1) do carrossel passa a ser o quadro mais forte do Reel do dia (3D ou obra real) + 1 frase de dor com número grande ("3 erros que…", "5 cm que…"); slide 2 já com a resposta. Mudar só a capa no próximo teste para saber se foi ela.
- **Validado em 25/11 (3 posts):** carrosséis com capa de dor + número passaram da média antiga (≈30 views / 11 contas): Wi-Fi 19/11 36/21, nobreak 20/11 46/19, RJ45 24/11 53/23 (1º com 2 comentários e 1 envio). Regra fixa: toda capa de carrossel = dor em 1 frase + número grande.

## Aprendizados das métricas (02/12/2026 — Reels sem voz de IA e carrosséis conceito)
- Reels SEM voz de IA (só texto + música), 01–02/12: ganho/SOM 124 views, pulo 53%; câmera PoE 61 views, pulo 60%; videoporteiro 35 views em <24 h, pulo 56%. Pulo caiu um pouco (antes 60–65%), mas todos seguem <250 e com 19–24% assistido: tirar a voz de IA não basta, falta a voz do João / obra real em vídeo. Som segue o melhor tema.
- (03/12) Fechou o padrão em 3 Reels 3D sem voz (ganho 125, PoE 68, videoporteiro 49 views; pulo 53–64%; 4,4–5,3 s assistidos): **pausar MOVE Explica 3D sem voz** até existir gravação do João. Reel de emergência = obra real em vídeo com áudio real (boliche Itapema 03/12: 11,5 s de tempo médio nas primeiras horas, o maior desde 14/11).
- Carrosséis 100% imagem conceito de 29/11, 01/12 e 02/12: 15, 8 e 7 contas (com obra real, Wi-Fi 19/11: 21 contas; RJ45: 23). Regra: todo carrossel com pelo menos 2 slides de OBRA REAL da MOVE.

## Referências de concorrentes (estilo a seguir)
Pedido do João: acompanhar vídeos de concorrentes e fazer "engenharia inversa" (mesma estrutura, com cenários e pessoas diferentes, sempre no padrão MOVE de alto padrão). Nunca copiar vídeo, marca, música ou texto deles.

### Ref. 1 — Hometree (Reel FB, 13/10/2026, 56 s) — https://www.facebook.com/share/r/1KhfonjzeQ/
Formato "jornada da obra", filmado no celular, vertical, legenda curta em letras grandes:
1. Gancho: instalador parafusando caixa de som de embutir no forro de gesso (ação real nos 2 primeiros segundos).
2. Chegada: instalador de costas entrando no apartamento (porta com número) — sensação de bastidor.
3. Configuração: técnico e cliente sentados, celular na mão, palavra na tela ("COMANDO").
4. Demonstração: mão no celular, toca um botão e a cortina/luz responde na sala.
5. Resultado: plano aberto do living pronto (cortina, painel de TV, som no forro) + tela final "Fale conosco".
Legenda do post: benefício em 1 linha + "projeto personalizado, controle pelo app ou voz" + "Solicite seu orçamento".

### Como a MOVE replica (engenharia inversa)
- Mesma sequência gancho → bastidor → configuração → "um toque" → resultado, mas com cenários de alto padrão (BC, Itapema), luz âmbar e uniforme MOVE (verde/off-white).
- Cenas reais da obra (vídeos do João) sempre que houver; quando faltar, cenas do ChatGPT marcadas "Ambiente conceito", com pessoas diferentes a cada vídeo (casal, família, executiva, instalador).
- Momento "antes → depois" com um toque (luz/cortina/cinema) é obrigatório: é o que prende.
- Texto na tela: 2–4 palavras por cena, grande, sem logo de abertura.
- **Drone/tomadas aéreas** deixam mais profissional: abrir com plano aéreo do prédio/condomínio ou da orla (BC/Itapema). Se o João tiver filmagem de drone da obra, usar no 1º segundo; senão, imagem aérea do ChatGPT ("Ambiente conceito") com movimento lento de câmera (zoom/deslize).

### Hometree na Biblioteca de Anúncios (11/11/2026)
Rede de franquias com ~170 anúncios ativos no Brasil (inclui Hometree Joinville — concorrente perto de nós). Padrão: vídeos reais de 39–56 s, CTA "Enviar mensagem pelo WhatsApp", mesmo texto reaproveitado em várias unidades. Argumentos deles: "sem quebrar parede", "instalação em 1 dia", "sem mensalidade", "controle por app ou voz". MOVE se diferencia por PROJETO sob medida de alto padrão + som/cinema de referência + acabamento (não competir em "rápido e barato").
Para revisar de tempos em tempos: https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=BR&q=Hometree
