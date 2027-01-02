# Contexto das conversas com o dono

Resumo para qualquer sessão do Claude continuar de onde paramos. Não é a conversa palavra por palavra.
Última atualização: 23/12/2026.

## O jogo e os nomes

- **Nome atual: Fall With Honor.** Antes: "arena de heróis", depois "Arena de Honra".
- O dono escolheu o nome em 18/12, ao passar o jogo para o público de fora. Descartados: *Honorfall*
  (soa como "queda da honra"), *Arena of Honor* e *Glorious Death* (já existem jogos com esses nomes).
- Página: https://beuworf.itch.io/fall-with-honor, **só em inglês**. O jogo continua com 6 idiomas.
- O jogo abre no idioma do navegador (pt, en, es, ru, ja, zh); qualquer outro cai no inglês.

## O que NÃO renomear

Estes nomes antigos ficaram de propósito. Trocar quebra saves, salas online ou pacotes de idioma:

- chaves `arena_*` do `localStorage` e o nome do IndexedDB;
- tópicos MQTT `arenahonra/...`;
- endereço `https://beuworf.github.io/arena-de-honra-meior/save.html` (e o nome do repositório, que faz parte dele);
- texto de formato `Arena de Honra · pacote de idioma 1`.

## Regras do dono

- Responder sempre em português.
- Nunca pedir, digitar nem aceitar a senha do itch; o login é sempre feito por ele. Nada de chaves de API no chat.
- Antes de salvar qualquer coisa no painel do itch, mostrar a mudança e esperar o "pode".
- Nomes e textos não podem lembrar LoL nem outros jogos.
- A música AlkaKrab nunca entra no jogo, nos repositórios nem na página.
- Manter os créditos completos na página, com o "Oculus Audio Pack 01" (CC BY 4.0) e o link.

## Feito na página (16 a 18/12)

- Metadados: controles, idiomas, 1 a 5 jogadores, multiplayer com anfitrião (não é "server-based"), Three.js, link do GitHub.
- Tema "Ferro e areia", com banner, fundo de pedra e fonte Cinzel.
- 18/12: nome, endereço, tagline, descrição, capa, banner, logo, imagem de redes sociais e as 10 capturas, tudo em inglês.
- O endereço antigo redireciona para o novo (testado).
- 27/12: capa, banner, imagens da descrição, fundo do jogo, redes sociais, capa larga e as 11 capturas refeitos com o jogo 1227a; tagline, descrição e "New in December" atualizados; devlog "Enemies that react to every hit, and safer progress" publicado (`itch/divulgacao/devlog-27-12/`).

## Falta

- [x] Subir o zip: em 23/12 a página já roda a versão 1223l (combate novo).
- [ ] Testar o online e o celular com a versão renomeada. Só foram testados o menu (pt e en) e uma luta solo.
- [x] Post no devlog: "Every class fights differently now", publicado em 23/12 (`itch/divulgacao/devlog-23-12/`). A lista "New in December" da página também ganhou a linha do combate.
- [ ] Doação sugerida: está em R$ 2; a ideia é US$ 2 quando a conta passar para dólar. O dono cuida do pagamento.
- [ ] Gravar um trailer novo. Roteiro em `itch/divulgacao/trailer-roteiro.md`.
- [ ] Seguir o plano de divulgação de 19/12 a 18/01 (`itch/divulgacao/calendario.md`). Decisões do líder em `docs/decisoes.md`.

- [ ] Jogar os combos novos de 23/12 no celular, no controle e no online com dois jogadores (só foram testados no navegador do PC, com teclado e robô).

- [ ] Conferir no celular e no online com dois jogadores os chefes, armaduras e roupas novos de 23/12 e a opção "sem elmo" (só foram testados no navegador do PC).
## Dicas técnicas

- As artes são feitas com o jogo aberto no Playwright e o robô `tools/lab-bot.js` (`LAB.begin(classe, dif, modo, fase, nível, pontos)`).
- O editor do itch aceita até 3 MB por imagem na descrição. Enviar as capturas uma a uma mantém a ordem.
- O fundo do jogo na página aparece em tamanho natural: usar a versão de 960×540.
- Desligar a tradução do Chrome antes de salvar no painel do itch.

## Onde parou (02/01/2027, versão 0102, no teste e no principal)
- Prontos e testados: os 9 itens da revisão, combo base simples do Monge, os 14 heróis refeitos, os 271 clipes regravados e o `itch/fall-with-honor.zip` da 0102.
- Zip com 99,99 MB: o GitHub recusa acima de 104,86 MB (100 MiB). Sobra pouco; antes de pôr mais modelos ou clipes, ver o que dá para encolher.
- O dono liberou a 0102 para o principal; a próxima versão precisa de um novo "pode".
- Depois: lista de 14 golpes alternativos por conquista, para ele aprovar antes de programar.
