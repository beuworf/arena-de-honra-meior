# Conversor de animações para o esqueleto dos heróis

Converte animações de outros esqueletos para o formato de `modelos/animacoes2.json`
(rotações de cada osso a 30 quadros por segundo, deslocamento do quadril e instante de impacto).

## Fontes usadas

- **Mesh2Motion – biblioteca humana** (CC0): `static/assets/human/animations/*.glb` do repositório
  `Mesh2Motion/mesh2motion-app` no GitHub. Esqueleto em pose T, de frente para +Z, proporção humana.
- **KayKit Adventurers / Skeletons** (CC0, Kay Lousberg): o conversor também lê o esqueleto deles
  (clipe `T-Pose` como referência). Os personagens do KayKit têm cabeça grande e braços curtos, então os
  golpes ficam contidos num herói de proporção humana: no jogo eles só entram como golpes de abertura
  (variação a cada 3º golpe básico), nos inimigos e em movimentos que não são golpe (esquivas, defesa,
  magia, provocação, comemoração), e rodam mais rápido depois do impacto. Lista em `kaykit.json`.
- **Universal Animation Library 1 e 2** (Quaternius, CC0): convertidas com os scripts em `ual/`
  (`python3 bake_v3.py <pasta com ual1.glb, ual2.glb, hero_m.glb e animacoes.bak.json> saida.json`).
  `bake_v3.py` também monta os clipes derivados (deslize, construção em laço, poses de apontar),
  guarda só os ossos do corpo e tira o deslocamento horizontal do quadril dos clipes do KayKit.

## Como funciona

1. Para cada osso mapeado, a rotação do quadro é comparada com a pose T da origem (diferença em espaço do mundo).
2. A diferença é girada 180° (a origem olha para +Z; os heróis, para −Z) e espelhada: as armas do jogo
   ficam na mão esquerda, então o braço direito da origem move o braço esquerdo do herói.
3. A diferença é aplicada sobre a pose T do herói e convertida para rotação local de cada osso.
4. O quadril segue a mesma diferença de posição, escalada pela altura do quadril.
5. O impacto (`i[1]`) é o quadro de maior velocidade da mão da arma (ou do pé, nos chutes) e pode ser
   corrigido à mão em `lista.json` (`ti`, `t0`, `cut` para cortar o fim).

## Uso

Sirva uma pasta com `converter.html`, `three.min.js`, `GLTFLoader.js`, `meshopt_decoder.js`
(three r128), `herois_m.glb` (o `.glb` de `modelos/herois_m.json`), `heroinfo.json`
(lista de ossos e pegada dos dedos) e os `.glb` de origem em `m2m/`. Depois rode:

```
node converter.js lista.json saida.json
```

e junte os clipes de `saida.json` em `modelos/animacoes2.json` (chave `c`).

## Golpes de combate feitos no Blender (`combate/`)

Os 272 clipes `cS*`, `cG*`, `cV*`, `cH*`, `cE*`, `cM*`, `cP*`, `cB*`, `cC*`, `cL*`, `cT*`, `cA*`, `cQ*`, `cX*`, `cN*`, `cZ*`, `cK*` e `n*` não vêm de biblioteca: foram posados por script no Blender (mão, arma,
quadril e pés em cada instante; o resto do braço e das pernas é calculado). Para refazer ou criar um golpe, edite as
poses em `combate/golpes.py` e rode, dentro da pasta `combate`:

```
blender -b --factory-startup -P golpes.py
```

Ele grava direto em `modelos/animacoes2.json` (depois suba a `SWV` no `index.html`). Letra do meio = arma: `S` uma mão,
`G` duas mãos, `V` Berserk no ar e na esquiva, `H` Berserk com um machado só (duas mãos no cabo), `E` Corrompido no ar e na esquiva, `M` mãos livres, `P` martelo do Paladino, `B` dois machados do Berserk, `C` duas lâminas do Corrompido, `L` lança do Selvagem, `X` cajado do Mago, `N` do Necromante, `Z` do Xamã, `K` chave e manopla do Maquinista, `nZ/nM/nS` lacaios (zumbi, mago, escudeiro), `T` faca do Armadilheiro (pegada invertida: `inv=1`), `A` adagas do Assassino (escritas em relação ao chão: `nivela()` desconta a inclinação do tronco) e `Q` arco do Arqueiro (`arma2='bow'`: `o`/`e` = arco, `m`/`d` = mão da corda; o tiro sai no tempo 0 do clipe) (têm também golpes de chão, carga, defesa e gestos: veja os comentários em `golpes.py`). Final: `1` e `2` golpes no ar, `3` final no ar, `H` mergulho,
`U` lançador, `D` golpe depois da esquiva, `R` final de ritmo (com pausa).
Os golpes dos animais do Selvagem (boi, burro e lobo) ficam em `combate/bichos.py` (mesma forma de rodar) e saem em
`modelos/ani_golpes.json`: `aPawL`/`aPawR` (chifre, casco ou garra de cada lado), `aBite`, `aPounce`, `aSlam` (só o boi),
`aCall` (chamado) e `aRun` (investida). O instante do acerto de cada um tem de bater com o do `anUpd` no jogo.
Na pose, `dm`/`em` dão a direção da arma em relação ao CHÃO (cajado fincado, por exemplo); `d`/`e` são em relação ao tronco.
O cão e o demônio do Necromante também estão em `bichos.py` (`husky` e `demonio`). `filmaL(k,o)` do `banco.js` filma um lacaio (`z`, `m`, `s`, `d`, `v`, `zz`).

Os clipes `w…` do mesmo arquivo são do lobo do Xamã; o instante do impacto deles fica em `WFT`, no `index.html`.
Nos mortais use `mort()` com `junto=1`: o joelho acompanha o quadril mesmo de cabeça para baixo.
Nos chutes use `chute=1` (já vem no `M`): sem isso a perna alta e aberta pode virar de um quadro para o outro.
`combate/banco.js` é a bancada de testes (filma o combo quadro a quadro, mostra as poses e mede o dano por segundo).
