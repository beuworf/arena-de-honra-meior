# Balanceamento das fases — plano (rodada 11)

Este arquivo é o combinado com o dono do jogo. Qualquer sessão que for continuar o balanceamento
**lê este plano primeiro**, depois o diário no fim do arquivo, e segue da última etapa marcada.
O balanceamento anterior (rodadas 1–10, meta "chegar à fase 5") fica de lado: os números novos
são achados do zero para o objetivo abaixo.

## 1. Objetivo (nas palavras do dono)

> Jogando bem, qualquer classe chega à **fase 9** com um pouco de dificuldade. Sem esforço,
> morre em qualquer fase. O jogo tem que ser justo e recompensar habilidade: o jogador sente que
> tem poder, mas precisa pensar um pouco. Fácil demais é entediante, difícil demais é injusto.

Não há uma porcentagem cravada. Para o robô conseguir medir, usamos a **régua** abaixo (é
interna, pode ser mexida se o dono sentir diferente jogando). "Fase 9" = vencer os 8 cenários e
entrar no primeiro de novo.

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
   para ajudar classe que fica fraca no fim sem mexer no começo.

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
  despertares), medido nas runs completas e guardado em `docs/bal11-chegada.json`. A verificação
  final é sempre com runs completas.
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
