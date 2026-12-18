# Tarefa para a sessão local: revisar e melhorar a página do jogo no itch.io

> **Concluída em 18/12.** O jogo agora se chama Fall With Honor e a página está só em inglês.
> As regras do dono abaixo continuam valendo. O estado atual está em `docs/CONTEXTO.md`.

Contexto (16/12): a conversa na nuvem não consegue abrir o itch (rede bloqueada) nem usar o Windows do dono.
Esta tarefa continua no computador dele.

## Regras do dono (valem sempre)
- Responder sempre em português.
- **Nunca pedir, digitar nem aceitar a senha do itch.** O login é sempre feito pelo dono, à mão.
- Nada de chaves de API no chat.
- O navegador dele é o Brave, que não tem suporte da extensão Claude in Chrome. Para editar no painel do itch,
  só com o Google Chrome + extensão (logado pelo dono). Sem isso: entregar o texto pronto e ele cola.
- Antes de salvar qualquer coisa no painel do itch, mostrar a mudança e esperar o "pode" do dono.
- Nomes e textos não podem lembrar LoL nem outros jogos.
- A música AlkaKrab nunca entra no jogo, nos repositórios nem na página.

## O que fazer
1. Abrir a página pública do jogo (o dono passa o link; o projeto foi criado como `arena-de-honra` no perfil dele)
   e comparar com o rascunho `itch/PAGINA.md` e com `itch/apresentacao/APRESENTACAO.md`.
2. Revisar título, tagline, descrição (pt e en), tags, gênero, capa, capturas, GIF, opções de embed
   (960×540, mobile friendly, landscape, botão de tela cheia) e o arquivo HTML5 jogável.
3. Atualizar a descrição com o que entrou na versão de 16/12:
   - 515 conquistas em 9 categorias (Combate, Bestiário, Chefes, Progressão, Classes, Raças, Loja, Online, Desafios);
   - balanceamento novo de todas as classes e das dificuldades (Fácil mais leve, Difícil de verdade, coop online um pouco mais fácil);
   - defesa contra chefe funciona (escudo segura metade do golpe);
   - Xamã corrigido (o raio agora ativa as passivas de magia);
   - visual novo dos menus ("Ferro e areia").
4. Melhorar o texto para vender o jogo: direto, sem cara de texto de IA (sem emoji em todo título,
   sem caixa alta em rótulos, sem frases genéricas). Mostrar o que o jogador faz: 14 classes, chefes, coop online, celular e PC.
5. Se a capa/capturas estiverem velhas, propor novas a partir do jogo atual (`index.html`).
6. Salvar a versão final do texto em `itch/PAGINA.md`, commitar e dar push no branch `ccr-16672f3a-8mk6ca`
   (nos dois repositórios: `Arena-de-honra-` e `arena-de-honra-meior`).
7. O zip do jogo é gerado com `python itch/montar-zip.py` (sai em `itch/fall-with-honor.zip`).
