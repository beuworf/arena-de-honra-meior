# Guia do código: Fall With Honor

Este guia explica como o jogo está organizado. Serve para quando você abrir o `index.html` e quiser
entender ou mudar alguma coisa. Ele não substitui o código; mostra **onde procurar**.

> **Dica principal:** o script do jogo está dividido em **64 seções numeradas (§01 … §64)**.
> No começo do script tem um índice com todas elas. Para pular para uma seção, procure (Ctrl+F) por `§34`,
> por exemplo. Cada função também tem um comentário de uma linha logo acima dizendo o que ela faz.

---

## 1. Os arquivos do projeto

| Arquivo / pasta | O que é |
|---|---|
| `index.html` | **O jogo inteiro**: HTML das telas, CSS e todo o JavaScript |
| `idiomas/*.json` | Traduções (en, es, ja, zh, ru). O jogo é escrito em português e troca o texto na tela |
| `modelos/` | Modelos 3D compactados em JSON (heróis, inimigos, chefes, animais, armas, torretas, golem, natureza) |
| `sons/` | Efeitos sonoros e músicas (CC0) |
| `efeitos/` | Texturas dos efeitos (Kenney Particle Pack) |
| `previas/w0..w13.webp` | Vídeos curtos de cada build que aparecem ao passar o mouse na seleção (PC) |
| `sw.js` | Cache offline (service worker): guarda os arquivos para abrir mais rápido |
| `save.html` | Página fixa no GitHub que guarda uma cópia das conquistas (o itch.io muda de endereço a cada upload) |
| `manifest.webmanifest`, `icon*` | Ícone e dados para "Adicionar à Tela de Início" |
| `itch/` | Kit do itch.io: `montar-zip.py` gera o `fall-with-honor.zip`; capa, capturas, trailer e texto da página |
| `ferramentas/`, `tools/` | Scripts usados para converter modelos, animações e para o balanceamento |
| `docs/` | Imagens e relatórios de balanceamento |
| `README.md` | O que o jogo tem (classes, fases, chefes, modos) e histórico das mudanças |
| `AGENTS.md` | Anotações técnicas mais detalhadas de cada sistema |

---

## 2. Como o `index.html` é dividido

Do começo para o fim:

1. **HEAD**: título, ícones e fontes.
2. **STYLE #1**: todo o visual das telas. As cores ficam em `:root` (`--gold`, `--stone-card`...).
   `html.frot` é o modo "celular em pé com a imagem girada".
3. **STYLE #2**: botões de idioma.
4. **SCRIPT "Saves num endereço fixo"**: junta as conquistas salvas no itch.io com a cópia do GitHub antes do jogo começar.
5. **SCRIPT "Idiomas"**: o tradutor. Ele olha todo texto que aparece na tela e troca pelo do idioma escolhido.
6. **BODY**: as telas em HTML (abertura, HUD, botões de toque, seleção de classe, menu, configurações,
   créditos, bestiário, lobby, ranking, pausa). Quase tudo é preenchido depois pelo JavaScript.
7. **SCRIPT "Tela deitada à força"**: gira a imagem quando o celular está em pé.
8. **three.js r128** (o motor 3D) e o **SCRIPT PRINCIPAL**, com as seções §01…§64.

---

## 3. Um quadro do jogo (o que acontece 60 vezes por segundo)

Tudo começa em `loop()` → `loopBody()` (§59). A ordem é:

1. `pad()`: lê o controle.
2. HUD: `bars()` (barras dos inimigos), `xTick()` (painel de nível), `thTick()` (fogueiras), `ambTick()` (animais).
3. **Hitstop**: se `hs > 0`, o tempo do jogo para por um instante (impacto de golpe forte).
4. `netTick()`: recebe o que chegou da rede (só no online).
5. **`upd(dt)`** (§09): o coração do jogo. Atualiza o jogador, os botões de cada classe, os inimigos
   (nascimento, IA, golpes), os chefes, as missões, a mecânica da fase, as construções e os projéteis.
6. `netPost()`: manda o seu estado para os outros jogadores.
7. Câmera (`camUpd`), paredes transparentes (`occUpd`), sombra (`shUpd`).
8. Visuais: herói 3D, rastro da arma, partículas, projéteis de outros jogadores, animações de morte.
9. Clima (`wxTick`), números de dano (`dnUpd`) e, por fim, `renderFrame()` desenha a tela.

Se der erro dentro de `upd`, o jogo **não trava**: aparece um aviso "Erro: …" e ele é guardado em `errLog`.

---

## 4. As variáveis que você mais vai ver

| Nome | O que guarda |
|---|---|
| `p` | **O jogador local**: `x`, `z` (chão), `y` (altura), `f` (para onde olha), `hp` (vida), `c` (golpe atual), `dg` (esquivando), `blk` (defendendo)... |
| `E` | Lista dos inimigos vivos. Cada um tem `k` (tipo), `hp`, `mx` (vida máxima), `x`, `z`, `g` (modelo 3D) |
| `EK` | Tabela dos tipos de inimigo (vida, dano, velocidade, tamanho, cor) |
| `W` | As 14 builds e seus golpes/combos (§11) |
| `wi` | Build atual (0 a 13) · `cls` = classe (0 a 7) · `clsOf(w)` converte build → classe |
| `LV` | Fase atual (1, 2, 3...) · `NPH` = 8 fases no ciclo · `(LV-1)%NPH` = qual cenário (0 Vila … 7 Cemitério) |
| `XL` | Nível e melhorias da run |
| `NET` | Tudo do online (`NET.on`, `NET.h` = sou o host, `NET.c` = sou convidado, `NET.rp` = outros jogadores) |
| `S`, `C` | A cena 3D e a câmera |
| `t`, `dt` | Tempo total do jogo e tempo deste quadro (em segundos) |
| `K`, `G` | Teclas apertadas e controle (gamepad) |
| `$('id')` | Atalho para `document.getElementById` |

**Builds (`wi`)**: 0 Guardião · 1 Disciplinado · 2 Berserk · 3 Arqueiro · 4 Selvagem · 5 Assassino ·
6 Mago · 7 Paladino · 8 Monge · 9 Necromante · 10 Corrompido · 11 Xamã · 12 Maquinista · 13 Armadilheiro.

**Fases**: 1 Vila (Brunilda) · 2 Caminho (Cavaleiro Sombrio) · 3 Deserto (Faraó) · 4 Entrada do Castelo
(Sentinelas do Portão) · 5 Castelo (Demônio) · 6 Muralha do Norte (Nicolau) · 7 Pico (Jack Geisel) · 8 Cemitério (Sepúlvia).

**Padrões de nome**:
- `xxxUpd(dt)` / `xxxTick(dt)`: roda a cada quadro.
- `xxxAI(dt)`: inteligência de um inimigo ou chefe (no online só o host roda).
- `xxxUI()`: desenha um painel ou uma tela.
- `xxxClear()`: apaga tudo de um sistema (ao trocar de fase ou reiniciar).
- `mk...` / `...Build`: monta um modelo 3D.

---

## 5. Como o online funciona (§34)

- As salas usam servidores **MQTT públicos** (por WebSocket), com um código de 4 dígitos.
- **O host manda**: o anfitrião simula os inimigos e os chefes e envia "fotos" do estado (`netSnap`)
  várias vezes por segundo. Os convidados só mostram e suavizam (`cliEnemies`).
- Cada jogador calcula **o próprio dano**: o host avisa "o inimigo X te acertou" (`ehit`) e o convidado
  aplica no próprio jogador. O dano que o convidado dá nos inimigos vai para o host (`onDmg`).
- `nemit(tipo, dados)` envia uma mensagem; `npres({...})` atualiza a presença (nome, classe, aparência, montaria...).
- Efeitos especiais dos chefes usam `secFx({a:'...'})`: roda no host e em todos via `secOn` (§44).
- Eventos dos jogadores chegam em `onEv`; comandos do host (trocar de fase, sair) em `onCmd`.

---

## 6. Receitas rápidas: "quero mudar…"

| Quero mudar… | Onde mexer |
|---|---|
| Dano, alcance ou velocidade de um golpe | `W[build]` (§11): `L` leve, `H` forte, `C` combos, `AC` combos aéreos. `m` = multiplicador de dano, `r` = alcance, `d` = duração; `mf` = dano fixo que o medidor de combo não multiplica (Corte Triplo); `st` = atordoamento e `scd` = folga mínima antes de atordoar o mesmo inimigo de novo (escudo do Guardião) |
| Combos no ar | Nomes em `ACN`, números no laço logo abaixo dele (monta `W[i].AC`) |
| Combo com pausa | Chave com hífen em `C`, ex.: `'LL-L'`; o tempo da pausa é `RTP` |
| A animação de um golpe novo (`cS1`, `cGU`…) | `ferramentas/animacoes/combate/golpes.py` (roda no Blender) |
| Vida/dano/velocidade de um inimigo | `EK` (§07) |
| Balanceamento geral de uma classe | `SB0` (§14). **Cuidado:** foi calibrado com simulações (`tools/balanceamento.js`) |
| Um chefe final | A função AI dele (§36): `brAI`, `dkAI`, `phAI`, `twAI`, `dmAI`, `oAI`, `vrAI`/`vuAI`, `sepAI` |
| A missão de uma fase | `MSD` (§39) |
| A mecânica exclusiva de uma fase | `phmBuild` e `phmUpd` (§43) |
| Uma conquista nova | Acrescente uma linha em `ACH` (§25) |
| Itens do mercador, preços e passivas | `ITL`, `itP`, `PSV` (§11); no PvP as melhorias de nível continuam em `XUP` |
| Conquista que libera cada cor/traje/arma | `LKA` (§41) |
| Roupa principal de cada classe e armaduras extras | `ROUP` (perto do `heroClsAcc`), nomes em `LKO` |
| Quanto as placas ficam afastadas do corpo | `RTRIM` (por tipo de peça: C peito, S ombreira, G manopla, B cinto, L perna, F bota, H elmo), aplicado por `rouTrim` com a pele de `rouSkin` no `rouFit` (roupas) e no `armFit` (armaduras); o 4º número do peito é a faixa abaixo do pescoço onde o aperto some (a gola fica como no pacote; `rouSkin` devolve a altura do pescoço em `yn`); `rouPad` encolhe as ombreiras em volta da junta (não tapam o rosto nos golpes) |
| Largura das raças por baixo das placas | `RPLF` (uma fração por raça: quanto da largura de quadril, tronco e ombros fica com peitoral/ombreiras de placa; Anão .35, Meio-orc e Minotauro .4, as outras .3), aplicado por `heroTorso` (que agora também faz quadril e coxas) (chamado no `heroRace` e pelo `rouPlate` no começo do `rouWear`; marca `v.plC`/`v.plS`) |
| Raças | `RACES` (§19) e `RBD` (proporções, §21); orelhas, narizes, chifres, barba e gorro 3D em `RKP` (§57: arquivo, faixa de cor da pele e opções) e ajuste por sexo em `RKO` |
| Cores e luz de um cenário | `PAL` (céu, chão, folhas, §02) e `PHL` (sol e céu, §03); a vila também tem as cores iniciais em `SKY`, `GM`, `LM1..3`, `HL` |
| Anel de área no chão | `ring` (§16): anel fino que abre e some em 0,3 s; `fxUpd` anima |
| Armadilhas do Armadilheiro | `TRPN`, `trPlant`, `trTrig` (§51); roleta, faixa do HUD e ícones: `trWheel`, `trHud`, `TRIS` (§51) |
| Armadilha que emenda no combo do Armadilheiro | presa `trPrey` (`e.prT`, `PRW`); golpe de caçada `trHunt` (no `atk`) e `trHuntHit` (no fim do `strike`), golpes em `TRHE` (Estopim, acende o que `trLit` devolve) e `TRHK` (Chute na Arapuca), bônus da armadilha acesa `TREB`; fumaça `TRSM`/`trSmUpd`; rede `TRNT`; Faraó preso `trPhH` (`e.phH` no `phAI`); anel da presa no chão `trPyUpd`/`trPyM` (lista `TRPY`, só local, chamado no começo do `trUpd`); pavio do Estopim `trFuse`/`trFuUpd` (lista `TRV.f`, animada no `trRemoteUpd`; vai aos outros pelo 'rp' com `fu`) (§51) | Som do Estopim: `sfxFuse(du)` (§23, chiado sintetizado com estalinhos, também no convidado).
| Poção e bomba que caem dos inimigos | `potMesh` e `bombMesh` (§33, perto de `dropLoot`) |
| Torretas e golens do Maquinista | `MQK` (§50) |
| Cores de roupa travadas por conquista | `LKCK` (§41) |
| Botões de toque de cada classe | `MB` (§10) |
| Aceleração ao andar e parar | `upd` (§09), bloco "partida e parada com aceleração curta" |
| Textos e traduções | Escreva o texto em português no código e acrescente a tradução em `idiomas/*.json`, chave `t` |
| A versão que aparece no menu | `<div id="ver">` no HTML (e a tradução dele nos `idiomas/*.json`) |

---

## 7. O que o jogo salva no navegador (localStorage)

| Chave | Conteúdo |
|---|---|
| `arena_set` | Configurações (qualidade, sons, câmera, sexo do herói...) |
| `arena_ach` | Conquistas e contadores |
| `arena_rec` | Recordes (abates, fase) |
| `arena_look` | Aparência escolhida em cada classe |
| `arena_lay` | Posição dos botões de toque (editor de layout) |
| `arena_dif` | Dificuldade do solo |
| `arena_botn`, `arena_botiq` | Quantidade e inteligência dos BOTs |
| `arena_nm` | Nome no online |
| `arena_rj` | Sala para reconectar se a conexão cair |
| `arena_premio_dif` | Prêmio do Difícil (destrava a raça Urso-trovão) |
| `arena_errs`, `arena_bc` | Registro de erros (para investigar problemas) |

---

## 8. Mapa das seções do script principal

| § | Seção | Funções e tabelas principais |
|---|---|---|
| 01 | Renderizador, visual PS1, recorte na frente da câmera, texturas geradas | `R`, `PSU`, `OCU`/`ocMat` (furo pontilhado no cenário entre a câmera e o herói; `ocMat(m,1)` = copa de árvore, que abre um cone largo de `OCU.uOcR` m em volta do herói: palmeiras e pinheiros `THVF`/`N2.mtF`, folhas do kit `NAT`), `TX` |
| 02 | Cena, câmera, luzes, chão, obstáculos, paletas | `S`, `C`, `add`, `OB`, `PAL`, `pal` |
| 03 | Clima | `WX`, `wxApply`, `wxTick` |
| 04 | Cenários das fases e kit de natureza | `thBuild`, `thCena` (cenas fixas de cada mapa e os portões entre uma fase e outra), `setTheme`, `NAT`, `natFull` (kit completo, Alta), `natCI`/`natCull` (kit leve da Média: só o que está na frente da câmera), `natPend` (natureza que chega no meio da luta só troca na pausa ou na troca de fase), `N2.rk` (pedras do mapa base), `N2.lv`/`N2.lo`/`n2Low` (kit leve da Baixa); kits de cenário do Blender (`modelos/kit_*.json`): `kc` no `thBuild` (a peça simples vai para `g.userData.kf[kit]` e a troca para `g.userData.kp`, sem mudar sorteio nem colisão), `KIT`, `kitLoad`, `kitNeed` (só os kits da fase; `KLO` = os que a Baixa pula), `kitBuild`/`kitMerge`/`kitMesh` (peças juntadas por pedaço de `KTC` m; pás do moinho em `KAX`), `kitTheme`, `kitPlace` (margens dos lagos, juncos, nenúfares), `kitObj` (portal, obeliscos, coração, chave e relíquias); montados por `ferramentas/kits/pack.py` |
| 05 | Boneco do jogador, armas e aparência | `pg`, `WG`, `LK`, `lkSet`, `APV`, `apGo` |
| 06 | Estado do jogo | `p`, `E`, `K`, `bound`, `pushB` (colisão + borda; na borda, quem ficaria dentro de um obstáculo volta para onde estava: não escorrega para trás de muros), `PK`/`pkCalc`/`pkOut` (grade que acha os bolsões fechados de cada fase; o `bound` devolve quem cair neles e o `msPt` não põe missão lá), `hud` |
| 07 | Inimigos: criação e nascimento | `EK`, `mkE`, `spawn`, `ENP` |
| 08 | Ações do jogador | `atk`, `strike`, `dodge` (`dgFace`: rosto no inimigo na esquiva para trás/lado), `jump`, `foe`, `hurt` (empurrão em `p.kbx/kbz`, lado do golpe em `p.hdr`), `restart` |
| 09 | Atualização do jogador | `upd` |
| 10 | Controles de toque | `MB`, `mbDown`, `mbUp` |
| 11 | Classes, combos, nível, pontos e mercador/itens | `W`, `XL`, `XUP` (PvP), `ITL`/`ITM` (itens), `PSV` (passivas), `vdOpen`/`vdUI`/`vdBuy`, `xGain`, `crit`, `toast` |
| 12 | Efeitos visuais | `PROJ_FX`, `fxBurst`, `mkProjRig` |
| 13 | Projéteis e mira | `PR`, `shot`, `projUpd`, `aim`, `ptarget`, `AIMFREE`, `pvAs` |
| 14 | Balanceamento e Caçador | `SB0`, `DIFS`, `boom`, `arch` |
| 15 | Animal do Selvagem | `an`, `anUpd` |
| 16 | HUD e Mago | `bars`, `SP`, `mage`, `dmg`, `area`; brilho do cristal do cajado `orbGl`; clones da Ilusão com o herói 3D `clMk`/`clAnim`/`clCast`/`clRm` |
| 17 | Tela de seleção | `CLS`, `BLD`, `pickUI`, `start`, `cpvShow` |
| 18 | Paladino, Arqueiro, Monge, Necromante, Urso-trovão | `pala`, `volley`, `pugil`, `necro`, `mnUpd` |
| 19 | Raças e perfis de animação | `RACES`, `heroPickAnim` |
| 20 | Movimento dos inimigos | `eTurnStep`, `eSteerVec`, `eHit` |
| 21 | Proporções das raças | `RBD`, `setRace`, `setSex` |
| 22 | Configurações e qualidade gráfica | `QL`, `qlApply`, `loadSet`, `saveSet` |
| 23 | Áudio | `SFX_M`, `sfx`, `musTick` |
| 24 | Teclado e tela de configurações | `kt`, `setUI` |
| 25 | Conquistas | `ACH`, `achCheck`, `achOn*` |
| 26 | Combo | `CMB_RANKS`, `cmbStep` (regra: golpe diferente +1; combo de 3 repetido vale 1/3, até `CMB_REP`), `cmbMul` (no Fácil, em classes com combos, nunca abaixo de 1), `cmbHit`, `cmbBreak`; máquinas do Maquinista em `mqCmb` (cada tipo de torreta/golem é um golpe, 1 por tipo a cada `MQCT` s, até `CMB_REP`) e `mqMul` (bônus no dano delas, `MQCM`); armadilhas do Armadilheiro com `trCm` + `trCmbOk` (cada tipo é um golpe, 1 por tipo a cada `TRCT` s, todas 1 a cada `TRCG` s, sozinhas até `CMB_REP`) |
| 27 | Menu inicial | `MENU0/1/2`, `menuPick`, `showScr` |
| 28 | Bestiário | `BST`, `bstUI` |
| 29 | Projéteis dos inimigos | `EP`, `fireE`, `epUpd` |
| 30 | Inimigos de fase e BOTs | `VXT`, `BOT`, `botTick` |
| 31 | PvP | `PV`, `pvHit`, `pvDie`, `pvTick`, `WBN` |
| 32 | Armas amaldiçoadas | `cwRise`, `vxAI` |
| 33 | Modelos extras e itens no chão | `DR`, `dropLoot`, `drUpd`, `hrtMesh` (coração do `kit_itens`; sem o kit, o de esferas) |
| 34 | Online | `NET`, `nemit`, `npres`, `netTick`, `onEv`, `onCmd`, `netSnap` |
| 35 | Fases e portal | `LV`, `portOpen` (portal do `kit_portal`: anel que gira e runas na cor da fase, animados no `portUpd`; sem o kit, os blocos), `lvlUp` |
| 36 | Controle e chefes finais | `pad`, `FBS`, `brAI` … `sepAI`, `bossAI`; avisos de mecânica do chefe num lugar fixo, um por vez (`bmsg`/`bcall`/`bcDraw`, caixa `#phh`; o guia do Faraó `phHint` divide o mesmo lugar e o Sol de Rá tem prioridade; no celular `#phh` fica no alto e `phhPos` o põe logo abaixo da missão `#msn`, e o tutorial some enquanto isso via `phhUp`; no PC a missão e o tutorial descem quando a barra do chefe `#bb` aparece; conquistas esperam o fim da luta em `achPopNext`); clipes do Demônio `DMC`/`dmClips` (baixa `dm_clipes`), `DMCL` (golpe `e.fmv` → clipe e quadro do impacto), `dmDrive`/`dmShot`/`dmOw`/`dmSide`/`dmDie`; toucado e gola do Faraó `KFA`/`kfaLoad`/`kfaWear`; pilares do Faraó `phObSet` (obeliscos do `kit_obeliscos`, colisão 0,95 igual; sem o kit, os blocos) |
| 37 | Recorde, pausa, números de dano | `setPause`, `dmgNum` |
| 38 | Chefes secretos (modelos) | `SEC`, `cerbBuild` |
| 39 | Missões | `MSD`, `msStart`, `msUpd`, `msVis` (chave e relíquias do `kit_itens`) |
| 40 | Baú e Mímico | `bauOpen`, `mimGrab`, `mimAI`; baú 3D `KBU`/`kbuLoad`/`bauKit`/`bauKitUpd` (abre com o clipe e some em 2,4 s, lista `BAUO`); Mímico 3D `mimKit`/`mimAnim`/`mimDie` (chamados do `oAnim`, §46) |
| 41 | Parry, trava suave, sinergia, cores travadas | `prwd`, `softLock`, `trSyn`, `LKCK` |
| 42 | Montarias | `MNTD`, `mntUpd`, `mntOn`, `mntOff`, `mntDash` (investida no R1) |
| 43 | Mecânica de cada fase | `PHM`, `phmBuild`, `phmUpd` |
| 44 | Efeitos em rede e chefes secretos (IA) | `secFx`, `secOn`, `bossCard`, `secAI` |
| 45 | Esqueletos campeões | `zSpawn`, `zAI` |
| 46 | Outros inimigos (ninja, online) | `nDeco`, `ninAI`, `onAI` |
| 47 | Chefes de fase e animação dos inimigos | `infAI`, `horAI`, `eAnim`, `dieAnim` |
| 48 | IK dos braços | `armIK`, `armPose` |
| 49 | Corrompido e Xamã | `corr`, `corrUpd`, `corrDash`, `crRisk`, `TOT`, `zCast`, `mkWolf` |
| 50 | Maquinista | `MQK`, `MCS`, `mqBuild`, `mqUpd`, `mqGhost` (holograma da montagem), `csBar` (barra e anel de alcance só quando importam), `glAnim`/`glTurn` (passo e giro dos golens), `mqGear`/`mqGearGeo` (peças no chão = engrenagem instanciada), `csPop`/`csFlash`/`csAura`/`csUpFx`/`csMeFx` (efeitos de melhoria e do Mecha, também nas máquinas dos outros jogadores) |
| 51 | Armadilheiro | `TRPN`, `trPlant`, `trTrig`, `trUpd`, `trCombo`, `trLogHit` (tora rolante), `trEmit`/`trRemote` (efeitos no online), `trBomb` (bomba 3D do KayKit por tipo), `trLog`/`trLogG` (tronco 3D da natureza 2; cilindro na qualidade Baixa); kit na tela: `trIcon` (ícones desenhados, `TRIS`), roleta `trWheel`/`trWUI` (segurar E/R2), faixa do HUD `trHud` e ícone no □ `trBtn`, mira da isca `trBaitAim`, rede enrolada `trNetOn`/`trNetUpd` (campo `e.netT`), aviso do Faraó `trFlyHint` |
| 52 | Óleo, alvo dos inimigos, Xamã | `ccTick`, `csTarget`, `sham` |
| 53 | Animação simples, rastro, partículas | `poseUpd`, `trailUpd`, `puff` (manchas viradas para a câmera; as rápidas esticam), `hitFx`, `HITC` (cor da faísca por build) |
| 54 | Câmera | `camUpd`, `occUpd` (recorte e chefe grande transparente, `ocFade`), `menuFrame` (herói fora de trás dos botões do menu) |
| 55 | Tela cheia, sombras, contorno, desenho | `fsGo`, `shApply`, `POST`, `renderFrame` |
| 56 | Editor de layout | `LAY`, `ledOpen` |
| 57 | Modelos 3D | `VRMS`, `HERO`, `outfit`, `EMD`, `emAttach`, `emAnim`, `MGLB`, `SWV`; animação do herói em `heroDrive` (`HWV`: andar e trote misturados pela velocidade; `hFlinch`/`hNearDir`: reação ao dano pelo lado do golpe; `HVAR`: variação dos golpes de abertura; `hHammer`/`HMP`: Maquinista montando ajoelhado e martelando com a chave, faísca e som baixo no impacto); peças 3D das raças `KRA`/`RKP`/`RKO`, `kraLoad`/`kraAcc`/`kraGeo`/`kraVis`/`kraRe` (dentro do `heroAcc`) |
| 58 | Empunhadura das armas | `HGS`, `hGrip` |
| 59 | Laço principal | `loop`, `loopBody`, `errLog` |
| 60 | Lacaios 3D e avatares online | `minion3d`, `avHero`, `avWait` (sem boneco de blocos enquanto o modelo baixa) |
| 61 | Animais 3D | `QDM`, `qdLoad` |
| 62 | Jogador caído no online | `ghDie`, `posStart` |
| 63 | Animais do cenário e aquecimento | `AMB`, `ambBuild`, `preWarm` |
| 64 | Despertares das classes (níveis 10/17/24/30/40/50/60/70/80/90) e Lenda do nível 99; no arquivo fica antes da §63 | `AWL`, `AWT`, `AWT2`, `AWK`, `awCheck`, `awStrike`, `awStrike2`, `awTick`, `awTick2`, `awFoe`, `awHurt`, `awSave`, `awDK`, `awLegend`, `awDrone` (drone do Maquinista, modelo do pacote de torretas) |

---

## 9. Antes de publicar uma mudança

1. Abra o jogo com `#dbg` no fim do endereço: a abertura é pulada e aparece `window.__dbg` no console,
   com atalhos para testar (`spawn`, `hurt`, `E`, `p`...).
2. Teste no celular e no PC (a tela em pé gira a imagem; confira os dois jeitos).
3. Atualize a versão (`<div id="ver">`) e as traduções.
4. Gere o zip do itch com `python3 itch/montar-zip.py` (ele troca `MGLB=0` por `MGLB=1` e põe os modelos em `.glb`).

**Por que o código é tão compacto?** O jogo inteiro é um arquivo só e roda no celular.
Por isso os nomes são curtos e várias instruções ficam na mesma linha. Os comentários e este guia
existem para compensar isso sem mudar nada no funcionamento.
