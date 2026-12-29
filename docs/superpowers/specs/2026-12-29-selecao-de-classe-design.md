# Tela nova de seleção de classe (online e solo)

**Por quê:** um amigo do dono não entendeu o que cada personagem faz. Na sala online a classe é só ícone e nome, o clipe só aparece no PC com o mouse em cima, Maestria fica escondida dentro de "Arma, traje e cor", e o código da sala, o campo de nome e o modo ocupam o maior destaque.

**Meta:** quem nunca jogou entende a classe antes de escolher. A mesma tela serve para a sala online e para o solo.

## O que o dono aprovou
- Lista das 14 classes juntas (sem passar por "Guerreiro"), clipe da classe lutando no meio, e ao lado nome, descrição curta e golpes com os botões. Tocar num golpe mostra o que ele faz.
- Abas Golpes, Aparência, Maestria e Raça. "Pronto" (solo: "Começar") sempre visível.
- Botão "Sala" guarda código, copiar convite, modo, nome e sair. Sozinho na sala o convite fica grande; quando entra o primeiro amigo ele encolhe. O nome só aparece grande para quem ainda não escolheu um.
- O texto "Se você cair, vira espírito" sai da sala e aparece quando a pessoa cai.
- Quem está na sala, a classe de cada um e quem está pronto ficam na frente. No 2 contra 2, a escolha de time também.
- Celular: só a lista rola.
- Clipes das 14 classes regravados.

## Caminhos considerados
1. **Uma tela só, reaproveitada nos dois modos (escolhido).** Um painel único, montado dentro de `#cls` no solo e de `#lob` na sala.
2. Só arrumar a sala. Mais rápido, mas deixa duas telas diferentes para aprender.
3. Mostrar o herói lutando ao vivo em vez de clipe. Bonito, mas pesa no celular e atrasa a abertura.

## Regras
- Nada do save muda de nome (`arena_*`), e a presença da rede (`rc,sx,w,a,rd,lk,tm,nm`) continua igual, para salas com versões diferentes não quebrarem.
- Toque, mouse, teclado e controle PlayStation. Textos novos nos 5 idiomas.
- Aparência e Raça mostram o herói 3D de verdade no lugar do clipe.
- Visual próprio (tema Ferro e areia), sem copiar outro jogo.

## Fora desta etapa
Golpes alternativos liberados por conquista (segunda etapa; a lista passa pelo dono antes).
