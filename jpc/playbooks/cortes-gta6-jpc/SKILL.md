---
name: cortes-gta6-jpc
description: Usar ao escolher, pedir autorização, editar ou publicar cortes de streamers jogando GTA 6 (ou outros jogos) nos canais da JPC — YouTube Shorts, TikTok e Reels.
---

# Cortes de GTA 6 — JPC (@harmony_computer)

Objetivo: usar a onda do GTA 6 (lançou 19/11/2026, só PS5/Xbox; PC sai depois) para trazer público gamer
para a JPC. O corte é a isca; a JPC aparece como "o canal que comenta e entende de PC".
Regras gerais da JPC: ver `jpc/README.md` e a skill `jpc-gamer`. Nada de MOVE aqui.

## 1. Regra nº 1 — só com autorização (sem exceção)
- Lei 9.610: corte de vídeo alheio precisa de autorização prévia e expressa. Canal com cortes sem
  autorização leva strike/derrubada e pode perder a conta inteira (inclusive o Instagram da JPC).
- Antes de cortar alguém, conferir nesta ordem:
  1. Streamer tem **programa de cortes aberto** (Discord "clipadores/cortes", regra na bio da Twitch/YouTube,
     painel "cortes liberados")? → seguir a regra dele (tag, nome no título, link, forma de envio).
  2. Não tem? → pedir por e-mail comercial → Discord (moderador) → DM, nesta ordem. Modelo no fim.
  3. Sem resposta = NÃO pode. Nunca cortar "e ver se reclama".
- Registrar cada autorização em `jpc/cortes/autorizacoes/<streamer>.md`: print/link da regra ou da resposta,
  data, condições (crédito, link, monetização permitida?, plataformas permitidas).
- Política do streamer muda (ex.: alguns revogaram cortes livres a partir de 01/01/2026): reconferir a cada
  30 dias e antes de cada lote.
- Preferir streamers médios (10 a 200 mil) em português, que jogam GTA 6 ao vivo e topam divulgação.
  Gigantes já têm exército de clipadores; os pequenos demais não têm material.

## 2. Regra nº 2 — transformar (senão não monetiza nem é entregue)
YouTube (conteúdo reutilizado), TikTok e Instagram derrubam alcance e monetização de repost sem nada novo,
**mesmo com autorização**. Todo corte da JPC precisa de, no mínimo, 3 destes:
- Gancho próprio em texto (0–2 s) escrito pela JPC.
- Legenda palavra por palavra (estilo karaokê, Anton/Bangers, amarelo #ffe14f no destaque).
- Comentário da JPC: narração (Piper pt_BR-faber) ou "balão" do mascote JPC reagindo/explicando.
- Contexto/explicação: o que aconteceu, segredo do jogo, curiosidade de Leonida/Vice City.
- Ângulo de PC (o diferencial da JPC): "Que PC roda isso quando sair no PC?", FPS, gráfico, peça.
- Edição que conta história: setup → tensão → virada, zooms, sons, cortes secos.
- Final com pergunta ("você faria o quê?") — nunca "curte e compartilha".
Nunca: marca d'água de outra plataforma, vídeo espelhado/acelerado para "enganar" o Content ID,
música com direitos (só Biblioteca de áudio do YouTube ou trilha própria).

## 3. Achar o momento certo
- Fonte: VOD da Twitch/YouTube do streamer autorizado, clipes oficiais da Twitch dele ou o arquivo bruto que o
  programa de cortes fornece.
- Bons momentos de GTA: fuga da polícia que dá errado, crash/bug engraçado, reação a um gráfico absurdo,
  descoberta de segredo/easter egg, roubo com virada, fala engraçada no chat, primeira vez em lugar famoso.
- Duração: 20–45 s (Shorts/Reels/TikTok). O pico tem que aparecer até o segundo 3 (começar no meio da ação).
- Uma ideia por corte. Se precisar explicar muito, vira vídeo longo de YouTube (compilado comentado, 6–10 min).

## 3b. OpenClip (plugin instalado em 18/11/2026)
- Conta OpenClip criada com Google harmonytecnologia@gmail.com; conector "openclip" conectado no Claude.
- Plano grátis: 0 créditos de corte (achar clipes em vídeo longo exige teste de 3 dias com cartão ou plano pago — NÃO ativar sem o João mandar) e só 2 vídeos legendados por mês.
- Uso: legenda animada em corte já pronto (≤3 min) quando valer a pena; o corte em si continua pelo corte.py (grátis, sem limite).

## 4. Edição (no workspace, com ffmpeg)
- Twitch (preferido): baixar direto no workspace, só o trecho, com
  `yt-dlp -f "best[height<=1080]" --download-sections "*HH:MM:SS-HH:MM:SS" -o bruto.mp4 <url do VOD>`
  (domínios liberados em 18/11: *.twitch.tv, *.ttvnw.net, *.cloudfront.net, kick.com, *.kick.com). Kick: `yt-dlp ... "https://kick.com/<canal>/videos"` funciona (Paulinho o LOKO faz live no Kick: kick.com/paulinholokobr; perfil oficial de cortes @paulinholokocortes — SEM autorização pública, pedido enviado pelo João).
- YouTube bloqueia download vindo de servidor (pede login): NUNCA usar cookies/conta do João. Material do YouTube só se
  o streamer mandar o arquivo ou o João salvar em `Documentos\JPC para postar\GTA6\` (device_stage_files).
- YouTube PELO PC DO JOÃO (testado 20/11/2026, funciona; pedido do João: sem conta nem cookies):
  1. Achar os momentos: navegador do app Claude (mcp__remote-devices__Claude_Browser__*) na página watch?v=<id>, pausar o vídeo,
     abrir "Mostrar transcrição" e ler os segmentos (`ytd-transcript-segment-renderer, transcript-segment-view-model`) via JS.
  2. Gravar o trecho SEM conta: abrir https://example.com e de lá `location.href='https://www.youtube-nocookie.com/embed/<id>?start=<s>&autoplay=1'`
     (abrir o embed direto dá "Erro 153" = falta referrer). No embed: `#movie_player`.setPlaybackQualityRange('hd1080','hd1080'), unMute(), seekTo(s);
     depois `video.captureStream()` + MediaRecorder (video/webm;codecs=vp9,opus, 12 Mbps, start(1000)) por 40–70 s em tempo real.
  3. Baixar: Blob dos pedaços -> `<a download>`.click(); cai em C:\Users\PC\Downloads como <uuid>.tmp do mesmo tamanho do blob.
     device_list_dir (pasta Downloads já liberada) -> device_stage_files -> ffmpeg para mp4 30 fps antes do corte.py.
     SE O DOWNLOAD NÃO SALVAR (quebrado desde 03/12): Blob -> base64 em window.__b64 (btoa em blocos de 32768 bytes) e devolver em
     pedaços de 900.000 caracteres pelo javascript_tool: `'@@W<i>@@'+window.__b64.slice(i*900000,(i+1)*900000)+'@@FIM@@'`
     (último pedaço com padEnd p/ ficar >300 mil). Cada resultado vai para arquivo em ~/.claude/projects/<proj>/<sessão>/tool-results/;
     juntar em Python (regex @@W(\d+)@@ ... @@FIM@@, base64 decode) e conferir o tamanho com b.size. Acima de ~950 mil caracteres
     o resultado é truncado (262 mil). ~10 chamadas em paralelo por vez. Para ver a cena antes: canvas.drawImage(video)->toDataURL jpeg.
  4. No PC não há yt-dlp/4K Video Downloader e o terminal não aceita digitação pelo computer use; sites tipo cobalt travam na verificação anti-robô.
- Legenda: `--corrigir "ERRADA:CERTA" "NO@EXPLODE?:NÃO"` no corte.py corrige palavras do Whisper (uma por regra; @PROXIMA = só antes dessa palavra).
- Webcam do Paulinho (layout das lives do YouTube 1920x1080): canto superior esquerdo, `--layout cam-cima --cam 10,15,495,270`.
- Achar momentos: transcrever o VOD (Whisper local, grátis) e procurar risadas/gritos/palavras ("mano", "não acredito",
  "polícia"); conferir picos de volume com ffmpeg (astats/silencedetect).
- Script: `python3 jpc/scripts/corte.py --entrada bruto.mp4 --inicio 00:12:31 --fim 00:13:05 \
  --gancho "ELE NÃO ESPERAVA ISSO" --credito "@streamer" --layout cam-cima --cam x,y,w,h`
  - layouts: `cam-cima` (webcam em cima 1/3, jogo embaixo 2/3), `jogo-cheio` (jogo cortado no centro, fundo borrado).
  - gera 1080x1920, 30 fps, texto fora dos 250 px de cima e 400 px de baixo, crédito fixo
    "Corte autorizado • @streamer" e cartão final JPC (2 s).
- Legenda: `--legenda` no corte.py (Whisper local `small`, grátis, 3 palavras por vez, palavra falada em amarelo).
  Conferir nomes/gírias errados antes de publicar.
- Comentário da JPC: roteiro de 1–3 frases, narração Piper, áudio do streamer abaixado (-12 dB) enquanto a JPC fala.
- Conferir antes de publicar: assistir 1 vez inteiro, sem cortes de áudio, nome do streamer certo, sem palavrão
  pesado no gancho, sem conteúdo +18 na capa.

## 5. Publicar
- Canais: YouTube "JPC | PC Gamer" (conta Google joaoeinha@gmail.com, canal de marca separado da MOVE),
  TikTok da JPC, Instagram @harmony_computer (Windsor conta 17841445277894628). NUNCA na MOVE.
- Título/legenda: "[gancho] | GTA 6 com @streamer" + 3–5 hashtags (#gta6 #gtavi #gta6brasil #pcgamer #cortes).
- Descrição: crédito + link da live do streamer + "Corte autorizado pelo criador." + chamada da JPC
  ("Quer um PC pronto para o GTA 6 no PC? Manda ORÇAMENTO no Direct do @harmony_computer").
- Ritmo inicial: 1–2 cortes por dia por canal, mesmo corte nas 3 plataformas (é nosso: editado pela JPC).
- No Instagram da JPC, cortes não substituem a grade fixa (feed 12h, carrossel 19h, Reels seg/qua/sex):
  entram como Reel extra, no máximo 1 por dia, para o perfil não virar "canal de cortes".
- Tudo publicado vai para `jpc/historico.md` (plataforma, streamer, link, id).

## 6. Dinheiro (honesto)
- Monetizar o canal com cortes é o caminho mais difícil: só com autorização que permita monetização +
  transformação real. Rotas melhores: campanhas pagas por view do próprio streamer/programa de cortes,
  e levar o público para a JPC (orçamento de PC).
- YouTube: Shorts só conta views de conteúdo original; não criar canal que vive só de cortes sem comentário.

## 7. Modelo de pedido de autorização
> Oi, [nome]! Sou o João, da JPC (@harmony_computer), loja de PC gamer. Curto muito suas lives de GTA 6 e
> queria fazer cortes seus para YouTube Shorts, TikTok e Instagram, sempre com seu nome e o link da sua
> live na descrição e no vídeo. Separei 3 exemplos prontos (link privado): [link]. Posso seguir? Se tiver
> regras (tag, título, monetização), me fala que eu sigo à risca. Valeu!
