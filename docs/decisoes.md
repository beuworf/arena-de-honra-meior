# Diário de decisões do lider-do-projeto

Só se acrescentam linhas; nada é apagado. Faixas: [sozinho] o líder decide e anota; [avisado] o líder
decide e conta ao dono no relatório; [dono] espera o "pode" do dono.

## 2026-12-19
- [sozinho] Nenhuma divulgação sai antes de o zip SWV 1218b estar no itch e testado no PC, no celular e no online. Motivo: quem chegar por um post e achar o jogo antigo, com o nome velho, não volta. Desfazer: liberar os posts sem esperar o zip.
- [sozinho] O plano de divulgação de 19/12 a 18/01 fica em `itch/divulgacao/calendario.md`, com um lugar por vez e pelo menos 2 dias entre posts. Motivo: postar o mesmo texto em vários lugares ao mesmo tempo parece spam e quebra regra de comunidade. Desfazer: mudar as datas no calendário.
- [sozinho] Os rascunhos não falam em doação até a conta de recebimento do dono estar pronta. Motivo: pedir doação que não pode ser paga gera reclamação. Desfazer: acrescentar uma linha sobre doação nos rascunhos.
- [sozinho] O trailer antigo (`itch/trailer.mp4`) não entra em nenhum post; o roteiro do novo está em `itch/divulgacao/trailer-roteiro.md`, para gravar entre 12 e 16/01. Motivo: ele mostra o nome e o visual antigos. Desfazer: usar o trailer antigo.
- [sozinho] O post de Natal tem duas versões: com o Nicholas the Wanderer (só se o dono mantiver o modelo) e com o Jack Geisel. Motivo: o visual do Nicolau estava para o dono decidir. Desfazer: usar só a versão A.
- [sozinho] Jams do itch ficam fora deste mês e vão para "Ideias guardadas" em `docs/design.md`. Motivo: a maioria pede jogo feito durante a jam. Desfazer: o dono indica uma jam que aceite jogo pronto.
- [sozinho] Ordem das tarefas da equipe: 1) lider-de-design verifica os bonecos de caixas e faz o diagnóstico da primeira impressão; 2) jogador-teste testa os primeiros 10 minutos e o cooperativo; 3) animador-de-combate faz o diagnóstico do Guardião; 4) lider-de-design corrige os bonecos de caixas, se achar algum; 5) sessão principal padroniza os nomes dos chefes em inglês e grava as imagens. Motivo: os GIFs da divulgação dependem de não aparecer boneco de caixas, e quem chega pelos posts vê primeiro a fase 1 e o Guardião. Desfazer: reordenar a lista.
- [sozinho] Nomes dos chefes em inglês padronizados: "Brunilda, the Barbarian Giantess", "Nicholas the Wanderer" (e "Nicholas · Victory" etc.) e "Sepulvia" sem acento. Hoje `idiomas/en.json` mistura "Brunhilda"/"Brunilda", "Nicolau"/"Nicholas" e "Sepúlvia"/"Sepulvia". Motivo: nome trocado no meio do jogo parece descuido. Desfazer: voltar as frases no `en.json`.
- [avisado] A próxima versão depois da 1218b só leva correções e melhorias já provadas com antes e depois (bonecos de caixas, traduções, o que a equipe provar); nada de classe, fase ou sistema novo até 18/01. Motivo: é o mês em que gente nova vai chegar, e um sistema novo arrisca quebrar o online, que ainda não foi testado com o nome novo. Desfazer: o dono pede o sistema e vale a vontade dele.
- [dono] Subir o zip 1218b no itch; publicar o devlog e cada post do calendário. Motivo: publicar é sempre do dono. Desfazer: não se aplica.
- [dono] Nicolau (20/12): o dono escolheu mudar o estilo. O lider-de-design fez o "andarilho do gelo" (sem chifres, juba e barba cor de carvão, ombreiras de ferro, aço no lugar do ouro, panos azul-ardósia). Crédito ao ～ 轩 (Xuan) nos créditos do jogo e da página, sem citar nenhum personagem de outro jogo. Desfazer: voltar o oto.json pela cópia em ferramentas/oto-andarilho/oto_andarilho.glb.
- [dono] Dificuldades (20/12): Fácil = o jogador sozinho que não sabe jogar passa bem das fases, sem BOTs no mestre; Normal = curva de habilidade mais exigente, ainda focada na diversão; Difícil = desafiador para quem busca desafio, mas possível de passar. Está no `docs/balanceamento-plano.md` §1. Desfazer: o dono muda a definição.

## 2026-12-27
- [dono] Criado o agente `redes-sociais` para o TikTok @beuworf5 e o YouTube @Beuworf. YouTube com acesso total; no TikTok ele pode apagar os vídeos que não são do jogo. Motivo: pedido do dono. Desfazer: apagar `.claude/agents/redes-sociais.md`.
- [dono] Primeira semana: 7 vídeos verticais, português no TikTok e inglês no YouTube (`itch/divulgacao/redes/semana-1.md`).

## Ideias recusadas

| Ideia | Motivo | Data |
| --- | --- | --- |
| Usar o trailer antigo na divulgação | Mostra o nome e o visual antigos | 2026-12-19 |
| Postar o mesmo texto em várias comunidades no mesmo dia | Parece spam e quebra regra de comunidade | 2026-12-19 |
| Anúncios pagos neste mês | Sem conta de recebimento pronta e sem números de base para saber se funciona; dinheiro é do dono de qualquer jeito | 2026-12-19 |

## Esperando o dono

- Subir `itch/fall-with-honor.zip` (SWV 1218b) e testar na página (PC, celular, online, progresso antigo).
- Anotar e colar os números do painel do itch no dia do upload (visitas, jogadas, seguidores, comentários).
- Dizer quais redes sociais tem (X, Bluesky, TikTok, YouTube, Instagram).
- "Pode" para o devlog de dezembro (`itch/divulgacao/devlog-dezembro.md`).
- "Pode" para cada post do calendário (`itch/divulgacao/calendario.md`).
- Conta de recebimento (Payoneer) e a troca da doação sugerida de R$ 2 para US$ 2.
