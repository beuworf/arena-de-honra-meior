# Vídeos verticais para TikTok e YouTube Shorts

Grava cenas do próprio jogo em 1080×1920, sem HUD, e monta os vídeos com texto, música e sons.
Precisa de Node com Playwright, ffmpeg, e a pasta com o three.js usada pelos testes (`LAB_NM`).

```
export LAB_NM=<pasta node_modules com o three> NODE_PATH=$(npm root -g)
T=6 OUT=/tmp/prova node gravar.js b1        # prova: só 6 quadros da cena, em JPG
node gravar.js b1 b2 v1                      # grava em bruto/ (uns 20 s por cena; até 3 ao mesmo tempo)
python3 montar.py pt                         # monta todos em pronto/pt
python3 montar.py en 2-derruba-a-vila        # só um, em inglês
```

Narração (opcional; rode antes do `montar.py`, que usa a voz se o arquivo existir e abaixa a música embaixo dela):

```
python3 -m venv ve && ve/bin/pip install kokoro-onnx soundfile
# em $KOKORO: model.onnx e voices.bin, da página de versões do kokoro-onnx no GitHub (model-files-v1.0)
KOKORO=<pasta> ve/bin/python narrar.py pt pm_alex            # ou pf_dora, pm_santa
KOKORO=<pasta> ve/bin/python narrar.py en am_michael 3-classes
```

Com a voz do dono (ele autorizou em 27/12, para os vídeos do jogo; a gravação e as falas geradas nunca vão para o repositório):

```
# outro venv: pip install chatterbox-tts sherpa-onnx "setuptools<81"; modelos do Hugging Face (ResembleAI) em $CHATTER e o
# sherpa-onnx-whisper-small (GitHub do sherpa-onnx) em $OUVIDO; referência = 20 s de fala, sem chiado
CHATTER=<pasta> OUVIDO=<pasta> vc/bin/python clonar.py pt ref.wav <falas>   # ~50 s por fala; pula as já feitas; o limpa.py corta sobras de som no fim
FALAS=<falas> ve/bin/python narrar.py pt dono                               # depois, montar.py
```

Gravação de verdade do dono: corte cada fala e salve em `<falas>/pt_<md5 do texto>[:10].wav`; o `narrar.py` usa a fala que já existe. Só com fala gravada, o post não
leva a marca de IA; com fala copiada, leva. Com `dono`, o `narrar.py` passa o tratamento de estúdio (`EST`): menos chiado e som de caixa, mais corpo e brilho, volume igual.

- Falas em `FALA`, no `roteiro.py`. "Bersérk" está escrito assim para a voz falar certo. A voz (Kokoro, Apache 2.0) é de computador:
  marque `isAiGenerated` no post. ElevenLabs no plano grátis não serve: não permite uso comercial.
- `cenas.js`: as cenas. `k0` a `k13` classes, `v*` inimigos voando, `b1` a `b8` chefes, `x*` heróis do passado,
  `d*` casas e templo caindo, `a*` aliados do computador, `l_*` itens lendários (escritas, ainda não gravadas).
  Campos: `w` classe, `fase`, `f` quadros (30 por segundo), `d`/`h` distância e altura da câmera, `gira` giro.
- `roteiro.py`: a ordem dos cortes, o texto em português e inglês e a pergunta do final.
- `montar.py`: só usa sons CC0. Os que pedem crédito (`*_m*`, `vox*`, `vx*`, `ehit*`, `edie*`, `bdie*`) ficam de fora.
- Brunilda (`b1`), Jack (`b6`) e Nicolau (`b7`) usam `espera` (e `carga`) para o modelo 3D baixar antes; sem isso aparecem como boneco de blocos.
- `bruto/`, `pronto/` e `txt/` não vão para o repositório (são grandes e podem ser refeitos).
- Letras: Cinzel e Alegreya Sans, licença SIL Open Font License 1.1 (Google Fonts).
  Opções por corte: `bt` = botões do golpe com o nome (`{1:('oot','Estocada Letal','Lethal Thrust')}`), `nv` = linha do despertar no alto.
- Vídeo do navegador: `node nav.js pc ctl cel` grava o jogo com HUD e comandos de verdade (teclado, controle, toque) e
  `node moldura.js abre pc ctl cel nada` põe essas gravações na janela do navegador ou no celular, com as teclas acendendo (`nv_*.mp4`).
