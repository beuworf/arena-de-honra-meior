# Balanceamento das fases — plano (rodada 11)

Este arquivo é o combinado com o dono do jogo. Qualquer sessão que for continuar o balanceamento
**lê este plano primeiro**, depois o diário no fim do arquivo, e segue da última etapa marcada.
O balanceamento anterior (rodadas 1–10, meta "chegar à fase 5") fica de lado: os números novos
são achados do zero para o objetivo abaixo.

## 1. Objetivo (nas palavras do dono)

> Jogando bem, qualquer classe chega à **fase 9** com um pouco de dificuldade. Sem esforço,
> morre em qualquer fase. O jogo tem que ser justo e recompensar habilidade: o jogador sente que
> tem poder, mas precisa pensar um pouco. Fácil demais é entediante, difícil demais é injusto.

**Atualização de 15/12 (dono):**

> Não vamos cravar meta fixa nem um nível X. Curva justa e natural de dificuldade, focada
> principalmente na diversão, com o desafio bem justo só para não ficar entediante. Quem quiser
> desafio joga no Difícil — e com BOTs ainda dá a opção "meio difícil". Para os níveis das fases
> de cima, vale supor pela média das fases anteriores: pode não ser preciso, o que vale é a diversão.

**Atualização de 20/12 (dono): o que cada dificuldade é**

> - **Fácil:** o jogador sozinho, sem saber jogar (só ataca, quase não esquiva), tem que conseguir
>   desempenhar bem e passar das fases, sem precisar de BOTs no nível mestre.
> - **Normal (Médio):** curva de habilidade mais exigente, mas ainda focada na diversão.
> - **Difícil:** desafiador, para quem busca desafio no jogo, mas possível de passar.

Na prática: no Fácil o robô **descuidado** (só ○, sem esquiva) sozinho precisa passar com folga das
primeiras fases; no Normal o robô bom passa com algum esforço e o descuidado fica para trás; no
Difícil o robô bom passa às vezes, nunca é impossível.

Por isso a régua abaixo deixou de ser meta: é só um **termômetro** para o robô achar problemas
(fase-muro, fase entediante, classe muito acima ou abaixo das outras). O que manda é:
1. **Curva suave:** cada fase um pouco mais difícil que a anterior, sem picos nem vales.
2. **Diversão:** inimigo comum cai rápido, o perigo vem dos golpes avisados, elites e chefes.
3. **Habilidade conta:** o robô bom vai claramente mais longe que o descuidado.
4. **Classes parecidas:** nenhuma muito acima ou muito abaixo das outras.
5. **Dificuldades em degraus:** Fácil tranquilo, Normal com desafio justo, Difícil para quem quer
   desafio (com BOTs, o Difícil vira um meio-termo).

"Fase 9" = vencer os 8 cenários e entrar no primeiro de novo. Régua antiga (só referência):

| Dificuldade | Robô **bom** chega à fase 9 | Robô **descuidado** |
|---|---|---|
| Fácil | quase sempre (≥ 80% das runs) | morre em média entre as fases 3 e 4 |
| Normal | com esforço (40–70% das runs) | morre em média entre as fases 1 e 3, quase nunca chega à 9 (< 5%) |
| Difícil | às vezes (15–35% das runs) | morre na fase 1 ou 2 |

- **Robô bom:** esquiva quando o inimigo avisa o golpe, mantém distância certa, usa o kit da
  classe, bebe poção na hora. **Robô descuidado:** anda até o inimigo e aperta golpes, não esquiva,
  não usa poção. A diferença entre os dois é a "recompensa da habilidade": ela tem que ser grande.
- **Toda classe** precisa caber na régua do robô bom no Normal (nenhuma abaixo de 30% nem acima de
  80% de chegar à fase 9): nenhuma sobra de força e todas são jogáveis.
- **Sensação de poder:** inimigo comum morre rápido (poucos golpes); o perigo vem dos golpes
  avisados, dos elites e dos chefes, que punem quem não presta atenção. Na dúvida entre "inimigo
  com mais vida" e "inimigo que bate mais forte", prefira bater mais forte e ter menos vida.
- **Justo:** nenhuma fase pode ser um muro. Se o robô bom morre muito mais numa fase do que nas
  vizinhas, aquela fase é aliviada (curva suave, sem picos).
- Corações (vidas extras) contam como parte do jogo.

### Cooperativo online (pedido do dono)

Hoje o coop é sempre Normal, usa a mesma curva base do solo e escala só a **vida** (+25% por
jogador a mais) e o **tamanho das ondas** (+50% por jogador a mais) — o dano dos inimigos não
cresce com mais gente, e quem cai é revivido pelos aliados ou na troca de fase. Ele não é medido
desde a rodada 5 (`docs/bal3-2p.json`…`bal5-2p.json`).

Régua do coop (decisão do dono): **só um pouquinho mais fácil que o solo Normal, quase
imperceptível**, para priorizar a diversão. Na prática: um grupo de robôs bons chega à fase 9 de 5 a
10 pontos percentuais mais vezes que o robô bom sozinho no Normal (nunca mais que isso); grupo descuidado continua morrendo cedo; passar
de 2 para 3 jogadores não pode deixar nem mais fácil nem mais difícil. Ajustes só do lado dos
inimigos: vida e quantidade por jogador e, se precisar, dano por jogador a mais (tabela
`COOPK[n] = [vida, dano, ondas]`).

### Classes diretas × classes de estratégia (pedido do dono)

Classe direta se joga bem só batendo, esquivando e usando as habilidades; classe de estratégia
precisa de preparo (posicionar, montar, combinar). O robô simples joga uma classe direta quase como
uma pessoa, mas joga uma de estratégia bem pior que quem a domina. Por isso:

| Tipo | Classes | "Robô bom" dessa classe |
|---|---|---|
| **Direta** | Guardião, Disciplinado, Berserk, Caçador Arqueiro, Caçador Selvagem, Paladino, Monge, Corrompido | robô bom comum |
| **Estratégia** | Caçador Assassino, Mago, Necromante, Xamã, Maquinista, Armadilheiro | robô **estratégico**: usa o kit direito (torretas e armadilhas antes da onda, totens em triângulo, troca de elemento, lacaios na frente, golpe pelas costas) |

- O ajuste de força das classes de estratégia é calibrado pelo robô estratégico (bem jogada, fica
  igual às diretas). Jogada do jeito simples ela fica abaixo, mas o robô bom comum ainda tem que
  chegar pelo menos à fase 5 em média com ela (iniciante não fica travado).
- O dono pode trocar uma classe de coluna; só muda qual robô manda no ajuste dela.

## 2. O que pode e o que não pode mudar

**Pode mexer (combinado com o dono):**
1. **Inimigos por fase:** vida e dano dos inimigos e chefes em cada fase e dificuldade. É o ajuste
   principal. Fica numa tabela só, `FASEK[dif][fase] = [vida, dano]`, que substitui as rampas
   antigas (`DLT`, `EZG` e as rampas dentro de `SBS0`).
2. **Força de cada classe:** `SBS0[w] = [dano causado, dano recebido]`, sem rampas.
3. **Crescimento da classe por nível:** hoje todas ganham +3% de dano e +4 de vida por nível
   (`xApply`). Passa a ser uma tabela por classe, `LVK[w] = [% de dano por nível, vida por nível]`,
   para ajudar classe que fica fraca no fim sem mexer no começo. **Criada em 22/12** (rodada A2) com
   um 3º campo, só do Armadilheiro: quanto o dano das armadilhas cresce por nível além do dano normal.
   Hoje todas as classes [0,03; 4] (igual a antes) e o Armadilheiro [0,03; 4; 0,04].

**Não mexe:** kit das classes (recargas, danos das habilidades, despertares), quantidade de
inimigos, ondas, corações, itens e preços da loja, online e PvP.
**Exceção combinada:** se uma classe só ficar jogável mexendo no kit, pode mexer até ±20% no dano ou
na recarga de habilidades dessa classe, anotando no diário e contando ao dono. Mais que isso: perguntar.

## 3. Como medir (laboratório `tools/lab-fases.js`)

- O robô joga sempre com a raça **Humano** (neutra), decisão do dono.
- Robô em Playwright que joga pelo jogador de verdade, sem desenhar a tela, com o tempo do jogo
  acelerado (`__T.step`). Três jeitos de jogar: **bom**, **estratégico** (só classes de
  estratégia) e **descuidado**.
- **Run completa:** começa na fase 1 e vai até morrer ou entrar na fase 9 (para aí). Compra na loja
  com a mesma lógica dos BOTs aliados (`botWant`/`botBuy`). Grava a fase alcançada, o tempo, o
  nível, a causa de cada morte e o tempo médio para matar um inimigo comum.
- **Atalho para as fases do fim:** para ajustar as fases 6–8 sem jogar a run toda, o robô pode
  começar direto na fase N com o **estado típico de chegada** (nível, itens, corações,
  despertares), medido nas runs completas e guardado em `docs/bal11-chegada.json`. Nas fases que
  o robô quase não alcança, o nível de chegada é **estimado pela média de níveis ganhos nas fases
  anteriores** (decisão do dono de 15/12: não precisa ser preciso). A verificação final é com runs
  completas.
- Tabelas injetadas sem editar o jogo: `window.ARENA_FASEK`, `window.ARENA_SBS`,
  `window.ARENA_LVK` (o jogo lê essas variáveis se existirem).
- Cada run vai, linha a linha, para `docs/bal11-runs.jsonl` (classe, robô, dificuldade, tabelas
  usadas, fase alcançada, mortes por fase, tempos). Nada se perde se a sessão cair.
- Máquina com 4 núcleos: 3 navegadores em paralelo. Rodar em segundo plano e **não matar jobs de
  balanceamento em andamento**.
- O robô é uma referência. No fim, o dono testa; se sentir fácil ou difícil demais, mexe-se num
  fator geral por dificuldade e anota aqui.

## 4. Etapas (marcar no diário ao terminar cada uma)

1. **Laboratório:** escrever `tools/lab-fases.js` (robôs bom, estratégico e descuidado), ligar no
   jogo as tabelas `FASEK`/`LVK` com os valores de hoje (sem mudar o jogo) e conferir que o robô
   bom joga de verdade (passa da fase 1 quase sempre) e o descuidado morre cedo.
2. **Retrato de hoje (Normal):** 14 classes × robô bom/estratégico, ~8 runs cada, mais o
   descuidado em 4 classes. Sai: fase média, % que chega à 9, em que fases cada classe morre,
   tempo para matar inimigo comum. Guardar o estado típico de chegada.
3. **Curva das fases no Normal:** ajustar `FASEK[Normal]` até o robô bom de uma classe média ficar
   na régua, sem fase-muro e com o descuidado morrendo cedo (inimigos com pouca vida e dano alto
   nos golpes avisados).
4. **Classes na faixa:** ajustar `SBS0` (e `LVK` se a classe cai só no fim) até toda classe ficar
   entre 30% e 80% de chegar à fase 9 com o robô bom/estratégico.
5. **Fácil e Difícil:** achar `FASEK[Fácil]` e `FASEK[Difícil]` com 4 classes de referência
   (Guardião, Arqueiro, Mago, Necromante), depois conferir as 14 com poucas runs.
6. **Cooperativo:** com o Normal pronto, runs reais de 2 e 3 jogadores (vários navegadores na mesma
   sala pelo servidor MQTT local, robô bom em cada um, classes sorteadas). Ajustar `COOPK` até
   bater a régua do coop.
7. **Verificação final:** rodada completa nas 3 dificuldades, relatório
   `docs/balanceamento-rodada11.md`, README ("Novidades"), AGENTS, publicação e zip. Pedir ao dono
   para jogar e dizer se a sensação bate.

**Publicação:** só no fim (etapa 7). Até lá os valores ficam em `docs/bal11-tabelas.json` e no
repositório de teste; o artefato, o zip do itch e o repositório principal só recebem o balanceamento
pronto (decisão do dono).

## 5. Como continuar numa sessão nova

1. Ler este arquivo inteiro e o diário abaixo.
2. `docs/bal11-runs.jsonl` tem todas as runs já jogadas; o lab soma em cima delas.
3. Os valores em teste ficam em `docs/bal11-tabelas.json`; só vão para o `index.html` quando a
   etapa fecha.
4. Commit e push a cada etapa (repositório de teste e principal), com o diário atualizado.

## 6. Diário

- **11/12** — Plano combinado. Ajustes liberados pelo dono: inimigos por fase, força de cada
  classe e crescimento por nível.
- **11/12** — Dono pediu que classes diretas e de estratégia sejam medidas diferente (robô
  estratégico para as 6 de estratégia).
- **11/12** — Dono trocou a meta de porcentagem por fase pelo objetivo "jogando bem, qualquer
  classe chega à fase 9 com um pouco de dificuldade; sem esforço, morre em qualquer fase". O plano
  passou a medir runs completas com robô bom × descuidado (régua na seção 1).
- **11/12** — Dono pediu para olhar o cooperativo também: entrou a seção "Cooperativo online" e a
  etapa 6.
- **11/12** — Dono aprovou o plano e decidiu: online só um pouquinho mais fácil que o solo Normal
  (+5 a +10 pontos de chegar à fase 9), quase imperceptível.
- **11/12** — Decisões do dono: robô joga de Humano; kit pode mudar até ±20% se a classe ficar
  injogável (anotar aqui); publicar só no fim. Começo agendado para sábado 12/12 às 17h (Brasília),
  quando o limite de uso reinicia. Próximo: etapa 1.
- **15/12** — O agendamento de sábado não chegou a rodar (nada da etapa 1 foi feito). Antes do
  balanceamento, o dono pediu e entraram os **despertares dos níveis 40 a 90** (6 por classe) e o
  **nível máximo 99** (Lenda, sem poder). O balanceamento mede o jogo já com eles. Próximo: etapa 1.
- **15/12** — Dono afrouxou o objetivo: sem meta fixa nem nível cravado; curva justa e natural,
  focada na diversão, desafio só para não entediar (Difícil para quem quer desafio; com BOTs vira
  meio-termo). A régua virou termômetro (seção 1). Nível de chegada das fases altas estimado pela
  média das anteriores. Etapa 1 começada.
- **15/12** — Dono reforçou: **classes de estratégia continuam medidas separado das diretas**
  (robô estratégico para Assassino, Mago, Necromante, Xamã, Maquinista e Armadilheiro; as diretas
  com o robô bom). Também pediu um resumo curto a cada 1 hora enquanto o balanceamento roda
  (tarefa agendada de hora em hora nesta sessão).
- **15/12** — Laboratório escrito: `tools/lab-fases.js` (abre o jogo direto da pasta, sem servidor,
  acelera o laço e não desenha a tela) + `tools/lab-bot.js` (o robô, avaliado dentro do jogo; só
  mexe nas mesmas entradas do jogador). Perfis `bom`, `estrategico` e `descuidado`. O robô faz a
  missão da fase, abre o baú, pega poção com pouca vida, foge das áreas marcadas, esquiva de golpe
  carregado e de projétil, foca o chefe, compra na loja pelo plano da classe (`IREC` +
  `botWant` + `vdBuy`) e entra no portal. Uma run de 3 fases leva ~30 s reais. `FASEK`/`LVK` ainda
  não existem no jogo: por enquanto o lab mexe só no que já lê de fora (`LAB_SBS`, `LAB_DIFK`,
  `LAB_DLT`); as tabelas novas entram na etapa 3, quando forem usadas.
- **15/12** — Robô melhorado antes de medir: esquiva no fim da carga do golpe (janela de
  invencibilidade), defesa/parry nas classes de escudo, foco no chefe, sombra dos obeliscos no Sol de
  Rá do Faraó, esquiva de bola de fogo de chefe, Maquinista desmonta e remonta construções. Atalho
  `LAB_FASE`/`LAB_NV`/`LAB_PTS` para começar na fase N. **Etapa 1 concluída.**
- **15/12** — **Etapa 2 (retrato de hoje, Normal, 64 runs):** Necromante 100% chega ao fim,
  Arqueiro e Assassino 75%; Xamã ~fase 5 mas luta de 10+ min contra o chefe do castelo (entedia);
  corpo a corpo morre nas fases 1–3 (Guardião e Paladino matam chefe devagar demais: o multiplicador
  efetivo de dano deles é ~0,55–0,6 contra ~1,9 do Berserk/Necromante, e os chefes de "janela"
  — Brunilda cansada, Faraó no chão — limitam o dano por janela). Maquinista e Corrompido morrem na
  fase 1, mas parte disso é o robô (classes difíceis de jogar por robô): o dono deve testar essas
  duas no fim. Descuidado morre na fase 1 em todas as classes (bom).
  Nível médio de chegada: F2 13 · F3 22 · F4 29 · F5 36 · F6 40 · F7 46 · F8 50 · F9 55.
- **15/12** — Dono: a run até o castelo sem morrer (quase nível 40) foi provavelmente de
  **Berserk**, numa versão antiga. O robô Berserk hoje morre na fase 3 → o robô joga pior que um
  jogador bom e/ou o corpo a corpo ficou pesado. Decisão: aliviar o corpo a corpo, não endurecer o
  resto; alvo do robô = fase média ~5,5 por classe (jogador bom vai mais longe).
- **15/12** — Teste de sensibilidade (só no lab): Normal com +25% de dano e −20% de dano recebido →
  Berserk chegou ao fim numa run, Selvagem à fase 7, Disciplinado à 4; Guardião e Paladino empacam
  (dano baixo). **Etapa 4 adiantada** (as classes antes da curva das fases, porque a diferença entre
  classes domina): `tools/lab-classes.js` roda rodadas de 4 runs por classe e corrige um fator
  [dano causado, dano recebido] por classe sobre o `SBS0`; estado em `docs/bal11-tabelas.json`.
- **15/12** — Rodadas 1–4 (224 runs): o que mais pesava era a **curva das fases**, não as classes.
  Faraó (F3) era um muro (~30% das mortes e 14 lutas sem fim); o Nicolau (F6) dava golpes de
  320+; nas fases 8–9 ninguém morria. Mudanças no jogo: Faraó leva 12% do dano enquanto flutua (era
  5%) e a bola de fogo tira 9% (era 12%); `FBDMM` do Nicolau 2,6 → 2,2; `PHK0` das fases 7–8
  1,45 → 1,55 / 1,70. Fatores das classes suavizados (média geométrica das rodadas 2–5, porque com
  4 runs a fase alcançada oscila demais); Corrompido e Maquinista congelados em [1,35, 0,811] e fora
  do ajuste automático (o robô não sabe jogar essas duas; o dono testa no fim).
- **15–16/12** — Rodadas 5–7 (216 runs) com a curva nova: mortes espalhadas pelas fases 3–7, sem
  muro único; 10–20 runs por rodada zeram o jogo. Sobraram as **lutas que não acabam** (13 presas
  na rodada 7: Guardião, Paladino, Xamã). O ajuste automático só subia o dano dessas classes (Paladino
  chegou a ×3,08), o que não resolve. Causa real: o **robô não usava as habilidades** dessas classes.
  Corrigido no robô: Paladino usa Onda de Fogo Sagrado, Martelos em Espiral e arremessa o martelo no
  Faraó flutuando (das 6 runs de teste, 3 zeraram o jogo, contra quase nenhuma antes); Guardião usa a
  escudada; Xamã **segura o raio para canalizar** (cerca de 5× o dano do toque; ele era 2–3× mais
  lento em todas as fases); Monge usa voadora e rajada no ar (Faraó em ~165 s em vez de ~520 s).
  No jogo: Faraó com 20% menos vida (`FBHPM` F3 1,25 → 1,0) contra a luta-maratona. Testado e
  descartado: janela corpo a corpo do Faraó de 9 → 11 s (não mudou nada). Fatores do Paladino,
  Guardião, Xamã e Monge recomeçam de valores razoáveis, porque estavam compensando o robô fraco.
  Rodada 8 interrompida (o container reiniciou) e com robô trocado no meio: runs marcadas `cls8x`,
  fora do ajuste.

### 16/12 — rodadas 8 a 12 e fatores finais das classes
- Faraó: golpe de khopesh mais leve (-11% da vida máx., a cada 1,6 s em vez de -16% a cada 1,25 s), porque escudo não bloqueia golpe de chefe e Paladino/Guardião travavam ali. HP do Faraó F3 1.25 → 1.0.
- Sentinelas: cansam depois de 22 s de guarda (antes 30 s).
- Rodadas 8–10 oscilaram muito (6 runs por classe); k suavizado pela média geométrica e ganho baixado para .2.
- Rodadas 11–12: fase média ~6 em quase todas as classes. Presas raras: Sentinelas (fase 4) em classes corpo a corpo e Sepúlvia (fase 5) no Xamã.
- k final (média geométrica de r11, r12 e saída da r12) assado no SBS0. Ver `docs/bal11-tabelas.json` → `k_assado`.
- Para o dono testar: o Necromante ficou com o dano bem baixo, porque o robô joga bem com os lacaios; pode ficar fraco nas mãos de gente. Corrompido e Maquinista não foram ajustados (o robô não joga bem com eles).

### 16/12 (madrugada) — fechamento
- Xamã: o raio não ativava as passivas de magia nem a postura dos chefes; consertado (e -15% de dano para compensar).
- Defender de frente para o chefe agora segura parte do golpe (escudo: metade; quem defende sem escudo: 1/4), aplicado depois do teto de dano por golpe de chefe (antes o teto engolia qualquer redução). O Guardião morria sempre no Nicolau (fase 6) em qualquer dificuldade.
- Robô: pula as ondas marcadas com "pule!" (antes tentava sair andando de áreas de 8 m); Guardião/Monge defendem golpe de chefe quando não dá para esquivar.
- Dificuldade: Fácil [1.3, .7] (antes [1.1, .9]) e Difícil [.92, 1.12] (antes igual ao Normal). Medição: Fácil ≈ Normal + 0,5 fase; Difícil ≈ Normal − 1 a 2 fases nas classes de estratégia. O robô descuidado (só um botão, nunca desvia) morre na fase 1 em qualquer dificuldade — é um piso, pior que qualquer pessoa.
- Cooperativo online: curva de vida/dano dos inimigos ~6% mais suave por fase (na fase 9, ~5% abaixo do solo).
- Rodada 13 com o robô melhorado: fase média ~6,6; ajuste final assado no SBS0.
- Para o dono testar: Necromante (o robô joga muito bem com lacaios), Corrompido e Maquinista (não calibrados pelo robô).
- Corrompido: o robô agora joga a classe como o dono descreveu — briga de perto (golpe cura e dá esquiva), raio dos olhos no chefe/fila (concentrado no chefe), salto + teleporte, onda no fim do combo ○, forma gigante com a barra cheia, busca os fragmentos de alma, e solta a onda antes da hora para guardar a esquiva (logo depois do combo ○ a esquiva vira onda). Antes: morria na fase 1 (Brunilda) em todas as runs. Agora (Normal, 5 runs): fases 4/6/6/6/6, média 5,6 — na faixa das outras classes, sem mexer na força.

### 17/12 — aparências liberadas por conquista
- As 48 aparências (15 cores, 9 trajes, 4 armas alternativas, 6 escudos, 10 armaduras) foram espalhadas entre conquistas antigas e novas, do fácil ao lendário: 11 do começo, 13 das primeiras fases e chefes, 9 do meio, 7 difíceis e 3 lendárias. Antes, quase todas vinham das conquistas fáceis.
- Quem já tinha liberado alguma aparência pela regra antiga continua com ela (vale a conquista antiga liberada antes desta versão, pela hora guardada na conquista).

### 20/12 — rodada E2: dificuldades pelas definições do dono (robôs noob, mediano e pro)
Medido na versão `SWV` 1220a (o `SWV` não mudou), com o jogo de hoje (Faraó 14 s no chão, Cavaleiro 12 s a pé, guarda mais fraca e
avisos da Brunilda 40% mais longos no Fácil, esquiva do Corrompido consertada). ~600 partidas: retrato de antes (175), testes C1–C7
com `LAB_*` e cópias do jogo, conferência no `index.html` final. Dados no scratchpad da sessão (`equipe/teste4/*.jsonl`), não em `bal11-runs.jsonl`.
  O laboratório ganhou `LAB_SBM`, `LAB_EGR` e `LAB_BCAP`; o robô grava o tempo de luta com o chefe final (`fbs`) e a vida máxima em cada golpe (`mx`).
- **O que se descobriu:** o dano dos chefes é decidido pelo **teto por golpe** (`bossCap`), não pelo `FBDMM`: os chefes batem 3 a 6 vezes
  acima do teto, então todo golpe de chefe tirava 1/5 da vida (1/3 nas classes de longe) no Fácil e no Normal. Por isso mexer no `FBDMM`
  ou no `DIFK` quase não mudava nada contra os chefes. O teto virou tabela por dificuldade.
- **Muro da Brunilda:** o noob morria nela em ~100% das partidas no Fácil, e o mediano do Arqueiro, Mago e Paladino em 100% no Normal.
  Ela precisava de 3 janelas de cansaço (15 golpes dela) e o iniciante leva quase todos.
- **Mudanças (antigo → novo):**
  - `BCAPK` (novo, teto do golpe de chefe, [corpo a corpo, longe]): Fácil 1/5, 1/3 → **1/14, 1/11**; Normal 1/5, 1/3 → **1/7, 1/5**; Difícil igual (1/3, 1/2).
  - `ZWD` (novo, tempo de aviso das áreas dos chefes; era `ZW=.75` fixo): **Fácil 1, Normal .85, Difícil .75**. O anfitrião manda o tempo pronto, o online usa o do Normal.
  - `DIFK` Fácil [1.3, .7] → **[1.5, .45]**. `EZG` Fácil [.45,.25,.12] → **[1.2,.6,.3]**; Normal [.35,.2,.1] → **[.5,.3,.15]**.
  - Brunilda: cansada perde até **50%** da vida por janela (era 36%: 2 janelas em vez de 3); `FBHPM.F1` 2.2 → **1.2**; `FBDMM.F1` 4.2 → 3.6.
  - Cavaleiro Sombrio montado leva **15% do dano** (antes nada); `FBHPM.F2` 2.2 → **1.5**. Textos do aviso e do bestiário nos 6 idiomas.
  - Demônio (fase 5): fora da janela leva 8% do dano (era 4%); `FBHPM.F5` 1.4 → **1.2**.
  - Paladino: `SBS0[7]` dano .57 → **.66**; `SBM[7]` .37 → **.52** (fase 5 em diante o dano fica igual ao de .6 e o dano recebido um pouco maior).
  - Xamã: `SBS0[11]` [.298, 3.49, .12, 0, .7, .1] → **[.55, 4.0, .12, 0, .6, .1]** (bate ~1,8× mais e recebe 15% mais: as lutas com chefe eram 2× mais longas que as das outras classes).
  - Mago: `SBS0[6]` [1.668, 1.026, 0, 0, .32, .2] → **[1.668, .85, 0, .08, .5, .2]** (recebe 17% menos; bate +32% na fase 1, que some até a fase 5; o reforço final compensa).
- **Resultado (passar cada fase, de quem chegou nela):** Fácil noob F1 10% → ~85% (Mago 16/22 = 72%, as outras 80–100%; Maquinista 0/7), F2–F4 70–95%;
  Fácil mediano 84% → 100% até a fase 5. Normal noob F1 0% → ~25%; Normal mediano F1 36% → ~85% (Paladino 3/4, Arqueiro 2/4 a 4/4);
  Normal pro F1–F6 ~95%; Difícil pro 70–95% nas fases 1–5, 45% na 6; Difícil mediano F1 20% → 44%, morre até a fase 3.
- **Lutas com chefe:** Cavaleiro do Arqueiro 356 s → ~155 s; Faraó do Paladino 262 s → ~190 s; Demônio do Xamã 508 s → ~260–290 s (ainda a luta mais longa).
- **Para o dono decidir:** o Normal ficou fácil para o robô pro (passa ~95% das fases 1–6, a régua pedia 70–90%); se jogando ele achar
  fácil, o ajuste é o teto do Normal em `BCAPK` (1/7 → 1/6) ou um fator geral do Normal. O Guardião morre sempre no Nicolau (fase 6)
  no Difícil (16 de 16 partidas): os golpes dele são em % da vida e batem no teto de 1/3. O Maquinista com robô morre na fase 1 (robô).

### 21/12 — rodada D2: Maquinista (robôs noob, mediano e pro)
Medido na versão `SWV` 1220a (o `SWV` não mudou), no `index.html` de verdade (já com o visual novo do Maquinista), fases 1–5, ~270 partidas
(retrato de antes 72, testes com `LAB_SBS`/`LAB_SBM` 70, conferência final 72 + 16). Dados no scratchpad da sessão (`equipe/maq2/*.jsonl`), não em `bal11-runs.jsonl`.
- **Aprovado pelo dono e aplicado:** chave ○/△ do Maquinista +20% (`W[12]` m 1,2 → **1,44**, dentro da exceção de ±20% do kit); vida das torretas
  cresce com a vida do herói (`mqPlace`: `TRT[ty][2]×PMX/100`; conserto, melhoria, barra e online usam porcentagem e continuam certos); o Maquinista
  saiu de `BCAPR` (golpe de chefe tira no máximo 1/14 no Fácil e 1/7 no Normal, como o corpo a corpo); texto "Torreta quebrada!" (5 idiomas).
- **Força da classe (aprovado [0,25; 2,2] e afinado depois):** `SBS0[12]` [.205, 2.949, .3, 0, .45] → **[.75, 2.2, .2, 0, .45]**; `SBM[12]` .39 → **.75**.
  Com o dano aprovado (.25) o pro no Normal só passava da fase 1 em 2 de 8 partidas (morria antes do chefe, cercado, com as torretas quebradas).
  No boneco (Normal, 60 s), o pro com o kit faz 16,6 de dano/s na fase 1 (Necromante 8,1; Armadilheiro 49) e 14 na fase 5 (Necromante 5,3; Armadilheiro 45,5).
  `SBM` .6 deixava a fase 5 longa (434 s, chefe 260 s) e com 4 de 7 passando; .75 → 218 s.
- **Robô:** o Maquinista parava a 2,6–3,2 m dos inimigos grandes (Brunilda, Bruto) e a chave só alcança 2,3 m; agora para dentro do alcance (`tools/lab-bot.js`, só a classe 12).
- **Resultado (pro, Normal, passa cada fase):** F1 2/8 → 8/8 e 7/8; F2–F4 ~100%; F5 4/7 (SBM .6) e 4/5 (.75). Mediano Normal F1 5/8 → 7/8 (e 3/8 numa repetição: o sorteio pesa).
  Fácil pro e mediano ~100% até a fase 4. Difícil pro passa 80–100% das fases 1–5 (como as outras classes depois da E2).
- **Não resolvido:** o noob no Fácil continua morrendo na Brunilda (1 de 8 passa), mesmo com 4× o dano. O dano nela vem da janela de cansaço
  (4 s depois de quebrar a guarda), e a chave do noob tira ~5% da vida por janela (as outras classes tiram até 36%): o medidor de combo do Maquinista
  fica em ×0,75 (não tem combos) e a chave é fraca. Precisa de decisão do dono (mexer no kit além de ±20%, ou o medidor não tirar dano no Fácil
  também no Maquinista, ou aceitar que o iniciante precisa montar torretas). Fases 6–9 não foram medidas nesta rodada.

### 22/12 — rodada A2: Armadilheiro (números aprovados pelo dono, conferência rápida)
Medido na versão `SWV` 1220a (o `SWV` não mudou), robô antigo do Armadilheiro (o mesmo da rodada A1), fases 1–6, 116 partidas em cópias fixas
do jogo (`LAB_HTML`). Dados no scratchpad da sessão (`equipe/arm2/teste/*.jsonl`), não em `bal11-runs.jsonl`.
- **Aplicado (antigo → novo):** `BCAPR` [3,6,9,13] → **[3,6,9]** (o Armadilheiro luta de faca a 3 m: golpe de chefe tira no máximo 1/14 no Fácil,
  1/7 no Normal e 1/3 no Difícil, como o corpo a corpo); `SBS0[13]` [1,162; 2,196; 0; 0; 0,02] → **[1,05; 1,6; 0; 0; 0,02]**; armadilha de urso
  4,2 → **5,0** × o dano da armadilha (o golpe pesado de um alvo dava menos que os pregos).
- **`LVK` criada** (seção 2, item 3): `[dano por nível, vida por nível, dano extra das armadilhas por nível]`. Todas as classes [0,03; 4] (igual a antes).
  Armadilheiro: armadilhas +8% → **+4%** por nível além do dano normal (no nível 40 as armadilhas davam ~9× o do nível 1, a faca 2,2×; agora ~5,6×).
  Com isso o `SBM[13]` (que compensava o crescimento e deixava a classe frágil no meio da run) foi de 0,63 → **0,88**: da fase 5 em diante ela
  recebia ×1,59 de dano e agora ×1,14; a faca bate +26% na fase 5 e as armadilhas −20% (o total quase não muda, a classe continua a que mais rápido mata).
  Testado também +5%/nível com `SBM` 0,8: resultado igual dentro da sorte; ficou o +4% porque deixa a classe menos de vidro.
- **Resultado (fase média; antes = rodada A1, 7 partidas por linha / depois = 8 partidas, 5 no noob Normal e Difícil):**
  Normal pro 5,7 → 7,0 (passa as 6 fases em 8 de 8); Normal mediano 2,7 → 4,4 (Faraó F3: 0 de 5 → 4 de 8 passam); Difícil pro 2,9 → 5,3
  (F3 0 de 6 → 6 de 8); Fácil noob 3,4 → 5,9 (F1–F4 7 de 7); Normal noob 1,1 → 1,0 (morre na Brunilda: habilidade conta); Difícil mediano 2,2,
  Difícil noob 1,0. Tempo por fase igual (~200 s; Guardião 240–380, Necromante 200–350, Maquinista 185–320).
- Só com os números aprovados (sem `LVK`): Normal pro 7,0, mediano 3,4, Difícil pro 4,2, Fácil noob 5,8 (35 partidas).
- **Depois (feito, ver abaixo):** medir de novo com as mecânicas novas do animador (presa e golpe de caçada, armadilhas no medidor de combo, fumaça que fragiliza,
  rede de 3,5 s, Faraó preso no chão) e a roleta do design, nas 3 dificuldades, comparando com Guardião, Necromante e Maquinista.
- **Medição final (mesmo dia, com as mecânicas novas do combate e a roleta do design, 147 partidas):** o robô pro do Armadilheiro
  passou a jogar de emboscada (`trAmb` no `tools/lab-bot.js`: rede/estacas/urso no pé de quem vai pisar, combo de faca na presa, bate em quem
  está na fumaça, não planta com o Faraó no ar). Fase média (fases 1–6): Fácil pro 7,0, mediano 7,0, noob 6,4; Normal pro 7,0, mediano 4,6
  (Faraó: 5 de 7 passam), noob 1,6; Difícil pro 5,0 (3 de 7 passam as 6 fases), mediano 2,4, noob 1,0. No mesmo arquivo: pro Difícil
  Guardião 5,7, Necromante 4,8, Maquinista 4,5; pro Normal 6,5 / 7,0 / 6,3. Continua a que mais rápido mata (172–238 s por fase).
  Sem corte de dano: a classe ficou no meio das outras. O golpe de caçada quase não sai no robô (~1 a cada 2 fases); o teto dele
  (+3 a +8% de dano no boneco, medido pelo animador) fica para o dono sentir jogando.

### 22/12 — rodada T1: partidas presas (travamentos), sem mudar números de jogo
Medido na versão `SWV` 1220a (o `SWV` não mudou), no `index.html` de verdade, ~470 partidas (Guardião pro Difícil fases 1–4: 103 antes e 126 depois;
Maquinista mediano Normal fases 1–2: 113 antes e 80 depois; conferência pro Normal fases 1–6 de 4 classes: 8). Dados no scratchpad da sessão (`equipe/trav1/`).
Nenhum número de balanceamento mudou.
- **Jogo (corrigido):** na Entrada do Castelo (fase 4) as torres do muro encostam na borda da arena e a colisão "escorregava" pela borda
  por cima delas: herói e inimigos (até as Sentinelas) entravam em dois bolsões fechados atrás do muro (x 12–19, z 58,7–61), e de lá o caminho
  normal não volta. Correção: `pushB` (na borda, quem ficaria dentro de um obstáculo volta para onde estava; vale para o herói e os inimigos) e
  `cwOut` (quem ainda cair no bolsão por investida ou teleporte volta para a frente do muro). Teste de física: andando pela borda a partir do portão
  o herói chegava a x 20,7 atrás do muro; agora para em x 7,5 na torre. Robô começando dentro do bolsão: antes 7 de 45 não saíam em 120 s
  (e outras levavam 74–116 s); agora 36 de 36 chegam ao portal em até 4 s.
- **Robô (corrigido no `tools/lab-bot.js`):** (1) o Capitão Marcado (missão da fase 4) com curandeiro perto volta à vida cheia; o robô batia só
  nele e a missão durou 660 s numa partida: agora derruba o curandeiro a até 8 m do Capitão antes. (2) Maquinista mediano: ficava 10+ min batendo
  de chave num chefe com as torretas longe (no limite de torretas e sem desmontar). Agora, depois de 90 s de chefe sem torreta a 14 m dele, desmonta
  a mais longe e monta perto (`mqPac` na tabela HU; `LAB_HU='{"mediano":{"mqPac":0}}'` volta ao antigo). Com 30 s o mediano melhorava demais
  (passa a Brunilda 71% → 85%); com 90 s fica igual (70%) e só some o "preso".
- **Resultado:** Guardião pro Difícil presas 2 de 103 → 0 de 57 com tudo corrigido (1 de 69 só com o jogo corrigido, era a missão);
  Maquinista mediano Normal presas 7 de 113 → 0 de 40 (fase média 1,91 → 2,05 nas fases 1–3). Nenhum erro no console depois.
