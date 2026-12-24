# Estúdio 3D da JPC — bonecos do Jaula Hexa em Reel narrado
Pasta de trabalho: `/home/claude/w` (lab/, img/, voz/). Passo a passo (testado 24/12/2026):
1. Clonar também a branch `jaula-hexa` em /home/claude/jaula-hexa (lutador.js + index.html = motor e animações).
2. three.min.js r128: `npm pack three@0.128.0` → lab/three.min.js. Fontes de jpc/fonts em lab/. filme.js, prep.py e render.py em lab/.
3. Voz: `pip install --break-system-packages piper-tts`; modelo em github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-pt_BR-faber-medium.tar.bz2 (funciona na nuvem, sem PC) → voz/. Escrever falas.json e rodar `python3 tts.py`.
4. Cenários: ChatGPT do João no navegador do app (editor `.ProseMirror`, botão aria-label "Enviar"), imagem 9:16 com o terço de baixo vazio; trazer por canvas→webp (CK:nome...). Sempre cenários NOVOS por episódio.
5. `python3 prep.py` (gera estudio.html) → `python3 render.py teste 1.6 6.6 ...` (OLHAR os quadros) → em paralelo `render.py film 0 540 ../jpc_a.mp4` e `render.py film 540 9999 ../jpc_b.mp4` (~8 min) → concat → `python3 som.py jpc`.
Animações: box_01/02/03, hook, front_kick_01/02, hit_*, fall, cheer, idle, defeat_02 e andar (procedural, variável WALK). Seis lutadores no ROSTER; vilão novo = cor de pele/short/nome diferentes.
Cuidados: legenda em y≈440–500 (área segura), pés em FEET 1560–1640, câmera d≥5 na luta para não cortar a cabeça.
