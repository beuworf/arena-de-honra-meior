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

- `cenas.js`: as cenas. `k0` a `k13` classes, `v*` inimigos voando, `b1` a `b8` chefes, `x*` heróis do passado,
  `d*` casas e templo caindo, `a*` aliados do computador, `l_*` itens lendários (escritas, ainda não gravadas).
  Campos: `w` classe, `fase`, `f` quadros (30 por segundo), `d`/`h` distância e altura da câmera, `gira` giro.
- `roteiro.py`: a ordem dos cortes, o texto em português e inglês e a pergunta do final.
- `montar.py`: só usa sons CC0. Os que pedem crédito (`*_m*`, `vox*`, `vx*`, `ehit*`, `edie*`, `bdie*`) ficam de fora.
- Brunilda (`b1`), Jack (`b6`) e Nicolau (`b7`) usam `espera` (e `carga`) para o modelo 3D baixar antes; sem isso aparecem como boneco de blocos.
- `bruto/`, `pronto/` e `txt/` não vão para o repositório (são grandes e podem ser refeitos).
- Letras: Cinzel e Alegreya Sans, licença SIL Open Font License 1.1 (Google Fonts).
