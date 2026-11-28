# Trailer do itch.io

`itch/trailer.mp4` (36 s, 1280×720, 30 qps) foi gravado dentro do próprio jogo, quadro a quadro:

1. `trailer.js <cena>` abre o jogo no navegador sem janela (Playwright), monta a cena (classe, fase,
   inimigos ou chefe final), joga sozinho e salva um PNG por quadro. A câmera de cinema, o cartão do
   chefe e as legendas seguem o relógio do jogo, não o relógio real (cada quadro leva uns 3 s para
   renderizar sem placa de vídeo). Também guarda os sons tocados em cada quadro (`sfx.json`).
   Cenas: `vila`, `brunilda`, `deserto`, `farao`, `castelo`, `demonio`, `valrei`.
2. `trcards.js` renderiza o logo de abertura e o cartão final (`tr_title.html`, `tr_end.html`).
3. `assemble.py` junta tudo com ffmpeg: abertura, cenas com fade, cartão final, a trilha
   "Epic Boss Battle" (CC0, já usada no jogo) e os sons dos golpes nos quadros em que aconteceram.

Precisa do harness de testes (`h.js`, `t3.html` gerado do `index.html`) e do ffmpeg.
O itch.io só aceita trailer como link do YouTube ou Vimeo: envie o `.mp4` para lá e cole o link no
campo "Gameplay video or trailer" da página do jogo.
