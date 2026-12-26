# Oto Andarilho (chefe final da fase 6, Muralha do Norte)

> Desde a 1226a o jogo não usa mais estes modelos: Nicolau foi refeito no corpo padrão (`ferramentas/esculturas/`). Esta pasta fica como referência.

Brutamontes do gelo. No jogo (desde 20/12/2026, ver "No jogo"): sem chifres, juba e barba carvão, ombreiras de ferro azulado, braço esquerdo de gelo, couro escuro e pele pálida.
O `oto_andarilho.glb` desta pasta ainda é a versão antiga (juba branca, ombreiras em forma de chifre azul, gola dourada), usada como base.

## Créditos
- Base: arte de **～ 轩 (Xuan)**, artista chinês. Modelo 3D gerado pelo autor do jogo num app de IA a partir da arte; o crédito ao Xuan fica nos créditos do jogo e da página.
- Para o chefe ser um personagem nosso, mudamos o nome, as cores, a lava (agora gelo), a barba e os chifres.

## Arquivos
- `oto_andarilho.glb`: modelo para o jogo, **com o esqueleto dos heróis** (mesmas animações). 50 mil triângulos, textura 1024, 2,2 m de altura, de frente para -z como os heróis. Traz `userData.altura` e `userData.rq` (repouso do herói) como o urso do Valrei.
- `oto_sem_ossos.glb`: o mesmo modelo sem esqueleto (frente para +z), base para refazer o rigging.
- `textura_oto.jpg`: textura com as cores novas (2048).
- `rig.html` + `juntas.js`: refazem o `oto_andarilho.glb` (posição de cada articulação em `juntas.js`).
- `recolor.py`: a troca de cores. Usa um mapa de posição (cada pixel da textura com a posição 3D do ponto do modelo) para mexer só onde precisa: braço de lava → gelo, juba/barba/pelos rosados → brancos, chifres e vermelhos → azul, pele lilás → pálida, calça roxa → azul-ardósia, botas → couro escuro. As bordas dos pedaços da textura recebem a cor nova do vizinho (sem linhas da cor antiga).
- `previa_cores.png`, `previa_animacoes.png` (parado, andar, golpes A/B, esmagar, soco, golpe com as duas mãos e magia) e `previa_jogo.png` (no Pico Esquecido, em tamanho de chefe).

## Como as animações entram
Como no urso do Valrei: animação como diferença em relação ao repouso do herói, com o tronco só em parte e os braços seguindo a animação direto
(`EMDMP.oto={Hips:.6,Spine:.35,Chest:.35,UpperChest:.35,Neck:.6,Head:.6, ombros/braços/mãos: -1}`). Assim ele mantém as pernas abertas e o corpo curvado e os golpes aparecem.

## No jogo
- Entra como `modelos/oto.json`, inimigo `F7`, chefe final da fase 6 (Muralha do Norte). Golpes e agarrão descritos no README.
- Desde 20/12/2026 o `oto.json` **não** é mais o `oto_andarilho.glb` direto: é a saída de `estilo_gelo.py` ("andarilho do gelo", com visual próprio).
  O script tira os chifres (os vértices do chifre viram uma membrana presa na ombreira, que fica como um pano escuro) e repinta a textura:
  juba e barba carvão, ombreiras de ferro azulado sem as espirais, ouro da gola em aço frio, pano vermelho em azul-ardósia e couro mais frio e escuro.
  Esqueleto, pesos, UV, número de triângulos, `userData` e altura continuam iguais. Para refazer:
  `python3 -I estilo_gelo.py oto_andarilho.glb /tmp/oto.glb ../../modelos/oto.json` (só numpy e PIL). Se o `oto_andarilho.glb` for refeito,
  confira as sementes das ombreiras (índices de triângulo) no script.
