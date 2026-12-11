# Balanceamento das fases — plano (rodada 11)

Este arquivo é o combinado com o dono do jogo. Qualquer sessão que for continuar o balanceamento
**lê este plano primeiro**, depois o diário no fim do arquivo, e segue da última etapa marcada.
O balanceamento anterior (rodadas 1–10, meta "chegar à fase 5") fica de lado: os números novos
são achados do zero para a meta abaixo.

## 1. Meta

| Dificuldade | Chance de passar cada fase |
|---|---|
| Fácil | **80%** |
| Normal (Médio) | **50%** |
| Difícil | **40%** |

- **Definição:** de quem *começa* a fase N, essa porcentagem passa dela (vence o chefe final do
  cenário e abre o portal). Vale para as fases 1 a 8 (os 8 cenários); da 9 em diante a curva
  continua no mesmo ritmo.
  - Consequência, para ficar registrada: no Difícil só ~16% das runs chegam à fase 3 e ~2,5% à
    fase 5; no Fácil ~21% chegam à fase 8.
  - Se o dono preferir medir pela run inteira (ex.: "40% das runs chegam à fase 8"), só a tabela da
    seção 3 muda; o resto do plano vale igual.
- **Folga aceita:** a média de todas as classes fica a ±5 pontos da meta em cada fase; cada classe
  fica a ±10 pontos da meta (no Normal: entre 40% e 60%).
- **Regra das classes:** nenhuma classe pode sobrar de força, e todas têm que ser jogáveis. Classe
  fora da faixa de ±10 é ajustada antes de mexer na curva das fases.
- Corações (vidas extras) contam como parte do jogo: perder um coração e seguir na fase não é derrota.

### Classes diretas × classes de estratégia (pedido do dono)

Classe direta se joga bem só batendo, esquivando e usando as habilidades; classe de estratégia
precisa de preparo (posicionar, montar, combinar). O robô simples joga uma classe direta quase como
uma pessoa, mas joga uma de estratégia bem pior que quem a domina. Por isso elas são medidas de
jeitos diferentes:

| Tipo | Classes | Como mede | Faixa aceita |
|---|---|---|---|
| **Direta** | Guardião, Disciplinado, Berserk, Caçador Arqueiro, Caçador Selvagem, Paladino, Monge, Corrompido | robô simples | meta ±10 |
| **Estratégia** | Caçador Assassino, Mago, Necromante, Xamã, Maquinista, Armadilheiro | robô **estratégico** (usa o kit direito: torretas e armadilhas antes da onda, totens em triângulo, troca de elemento, lacaios na frente, golpe pelas costas) **e** robô simples | estratégico: meta ±10 · simples: no mínimo meta −20 |

- A classe de estratégia bem jogada fica na mesma faixa das diretas (não sobra de força), e jogada
  de forma direta ainda é jogável (iniciante não fica travado), só que um pouco abaixo da meta.
- O ajuste de força (`SBS0`/`LVK`) dessas classes é calibrado pelo robô **estratégico**.
- A divisão da tabela pode ser trocada pelo dono; mudar uma classe de coluna só muda qual robô
  manda no ajuste dela.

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
inimigos, ondas, corações, itens e preços da loja, online e PvP. Se uma classe só ficar jogável
mexendo no kit, **pergunte ao dono antes**.

## 3. Como medir (laboratório `tools/lab-fases.js`)

- Robô em Playwright que joga pelo jogador de verdade (andar, golpes, habilidades da classe,
  esquiva quando o inimigo avisa o golpe, poção com pouca vida), sem desenhar a tela, com o tempo
  do jogo acelerado (`__T.step`).
- **Uma partida = uma fase.** O robô começa direto na fase N com o **estado típico de chegada**
  (nível, itens, corações, despertares) e joga até vencer o chefe final do cenário (vitória) ou
  morrer sem coração (derrota). Limite de 15 min de jogo por fase (acabou o tempo = derrota).
- **Estado típico de chegada:** medido uma vez na etapa 1: runs completas no Fácil, guardando o
  estado ao entrar em cada fase; usa-se a mediana. Fica em `docs/bal11-chegada.json`.
- Tabelas injetadas sem editar o jogo: `window.ARENA_FASEK`, `window.ARENA_SBS`,
  `window.ARENA_LVK` (o jogo lê essas variáveis se existirem).
- Resultados de cada partida vão linha a linha para `docs/bal11-partidas.jsonl`
  (classe, fase, dificuldade, tabelas usadas, vitória, tempo, nível, causa da morte). Nada se perde
  se a sessão cair; a próxima continua lendo o arquivo.
- Estimativa: modelo logístico juntando todas as partidas,
  `logit(vitória) = força da classe + dificuldade da fase + efeito do ajuste`, para não precisar
  de 100 partidas por casela. Mostra a taxa estimada e o intervalo de confiança.
- Máquina com 4 núcleos: 3 navegadores em paralelo. Rodar em segundo plano e **não matar jobs de
  balanceamento em andamento**.
- O robô é uma referência: joga pior que uma pessoa boa. Depois do balanceamento, o dono testa e,
  se estiver fácil ou difícil demais, mexe-se só num fator geral por dificuldade.

## 4. Etapas (marcar no diário ao terminar cada uma)

1. **Laboratório:** escrever `tools/lab-fases.js` (robô simples para todas e robô estratégico
   para as 6 classes de estratégia), ligar no jogo as tabelas `FASEK`/`LVK` (com os
   valores de hoje, sem mudar o jogo) e conferir que o robô vence e perde de verdade (taxa entre
   10% e 90% em alguma fase). Medir o estado típico de chegada.
2. **Retrato de hoje:** Normal, 14 classes × 8 fases, ~6 partidas por casela (~670 partidas).
   Sai a força de cada classe e a dificuldade de cada fase do jeito que está.
3. **Classes na faixa:** ajustar `SBS0` (e `LVK` se a classe cai só no fim) até toda classe ficar a
   ±10 pontos da média, no Normal. Refazer a medição só das classes mexidas.
4. **Curva das fases no Normal:** ajustar `FASEK[Normal]` fase a fase até cada fase dar 50% ±5.
5. **Fácil e Difícil:** achar `FASEK[Fácil]` (80%) e `FASEK[Difícil]` (40%) com 4 classes de
   referência (uma de cada tipo: Guardião, Arqueiro, Mago, Necromante), depois conferir as 14 com
   poucas partidas.
6. **Verificação final:** rodada completa nas 3 dificuldades, relatório
   `docs/balanceamento-rodada11.md` (tabela por classe e fase), README ("Novidades"), AGENTS,
   publicação e zip.

## 5. Como continuar numa sessão nova

1. Ler este arquivo inteiro e o diário abaixo.
2. `docs/bal11-partidas.jsonl` tem todas as partidas já jogadas; o lab soma em cima delas.
3. Os valores em teste ficam em `docs/bal11-tabelas.json`; só vão para o `index.html` quando a
   etapa fecha.
4. Commit e push a cada etapa (repositório de teste e principal), com o diário atualizado.

## 6. Diário

- **11/12** — Plano combinado. Ajustes liberados pelo dono: inimigos por fase, força de cada
  classe e crescimento por nível. Meta e folga das classes anotadas como padrão (o dono não
  respondeu essas duas perguntas; dá para trocar). Próximo: etapa 1.
- **11/12** — Dono pediu que classes diretas e de estratégia sejam medidas diferente: entrou a
  tabela "Classes diretas × classes de estratégia" (seção 1) e o robô estratégico na etapa 1.
