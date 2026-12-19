# Equipe, rodada 1 (19/12): plano consolidado

Rodada só de diagnóstico, sem mudar o jogo. Relatórios do lider-de-design, do animador-de-combate e do jogador-teste, ordenados pelas regras do lider-do-projeto.

## A. Consertos rápidos (o líder decide, entram na próxima versão)
1. Brunilda espera até 45 s com a arena vazia: `fbTick` conta barris adormecidos. Ignorar `o.k=='bx'` e `o.dorm`. Acontece também no cooperativo.
2. "Fúria da arena" liga depois do chefe morto: `arTick` não olha o chefe. Zerar quando o portal existe (`PGT`) ou `FBS.ph==3`.
3. Golpes encadeados falham no ritmo natural (△○, △△△): a fila de comando dura 0,2 s. Não gastar a fila durante a recuperação do golpe. Não muda o balanceamento.
4. O gesto de resposta do bloqueio perfeito é cortado: incluir `parryClip(w)` nas exceções do `heroDrive`.
5. 12 a 15 avisos no primeiro minuto, e a janela de conquista cobre o tutorial: segurar avisos de prioridade 1 durante o tutorial e baixar a janela de conquista.
6. Placa "FALL WITH HONOR" espelhada no cartão de fase.
7. Missão fala "mercador" mas o personagem se chama "Aldeão". O NPC de escolta parece um segundo herói.
8. Nomes de chefes em inglês padronizados (ex.: "Nicolau · Victory" contra "Nicholas the Wanderer").
9. Laboratório passa a gravar o rastro do erro (`arena_errs.s`), para achar o erro "reading 'has'" do Mago.

## B. Rodada visual (lider-de-design)
1. Câmera tapada por pedras, postes, árvores e pela Brunilda no cooperativo: `occUpd` só olha a lista `OCC`.
2. Celular na qualidade 1 mostra árvores de cone e pedras de bola (`NATV=0`). O kit inteiro derruba o FPS de ~14 para 8,6, então precisa de um kit reduzido, medido no celular.
3. Vila verde-limão com luz chapada, e tom diferente do menu.
4. Efeito de golpe em cubos, gosma verde e disco grande no chão: trocar por sprites do atlas e um anel fino que some.
5. Herói do menu escondido atrás dos botões, e árvores trocando na frente do jogador.
6. Enquanto o modelo 3D baixa, esconder o boneco de blocos em vez de mostrar.

## C. Rodada de combate (animador-de-combate)
1. Golpe final ○○○ "Corte Triplo" usa a mesma animação de uma variação do △: trocar a variação para `mSwB` e ajustar o tempo (.3 para .5).
2. Esquiva para trás ou para o lado vira as costas para o inimigo: manter o rosto no inimigo até 6 m e usar `kDodgeB/L/R`.
3. Depois: andar devagar deslizando, sem aceleração, reação ao golpe igual de qualquer lado, empurrão em 1 quadro, pés deslizando no avanço do golpe, espada reta como lança.

## D. Precisa do dono
1. △○ domina (98% de atordoamento, 46,7 de dano por segundo) e o medidor pune ○○○ ("Varie o golpe!"). No Fácil, só ○ morre no primeiro chefe 4 de 4 vezes. Mexer nisso muda o balanceamento além de 5%.
2. Maquinista morre na fase 1 em 8 de 8 partidas do robô, mas o robô joga mal com ele. O dono precisa jogar.
3. Fases 2 e 3 longas para Guardião, Paladino e Arqueiro (11 a 15 min contra 4). Próxima medição: tempo para matar cada chefe por classe.
4. Nicolau: dar crédito a Xuan, mudar o estilo ou manter.
5. Subir e testar o zip 1218b antes de qualquer divulgação.

## O que já está bom
- Curva das fases 1 a 3 no Normal: novato cuidadoso vence a Brunilda, descuidado morre.
- Cooperativo: sem erros, missão e troca de fase sincronizadas, chefes aparecem para todos.
- Nenhum personagem fica de blocos para sempre.

Capturas e dados ficam fora do repositório, no scratchpad da sessão (`equipe/design1`, `equipe/anim1`, `equipe/teste1`).
