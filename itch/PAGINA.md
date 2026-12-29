# Página do Fall With Honor no itch.io

Atualizado em 27/12 (jogo 1227a, imagens e textos novos). Endereço: https://beuworf.itch.io/fall-with-honor (o antigo, `arena-de-honra`, redireciona para ele).
O texto publicado, com a ordem das imagens, está em `apresentacao/APRESENTACAO.md`.

## Arquivos desta pasta

- `fall-with-honor.zip`: o jogo pronto para subir (HTML5), gerado com `python3 itch/montar-zip.py`.
- `capa.png`: capa, 1260×1000.
- `capturas/`: as 11 imagens da galeria (1920×1080), na ordem em que aparecem. O itch não aceita muitas de uma vez: se recusar, apague as antigas antes de enviar o resto.
- `apresentacao/`: as 4 imagens e o GIF da descrição, mais o texto.
- `promo/`: logo (PNG e SVG), banner da página, imagem para redes sociais, capa larga, favicon e fundos do tema. Banner e fundo atrás do jogo são trocados em **Edit theme**; redes sociais, capa larga (sem logo, o itch põe o logo por cima), logo e favicon, em **Metadata → Promo images**.
- `trailer.mp4`: trailer antigo, com o nome e o visual velhos. Não usar; vale gravar outro.

## Configuração da página

- **Title:** Fall With Honor · **Project URL:** fall-with-honor
- **Kind of project:** HTML · **Genre:** Action · **Embed:** 960 × 540, Mobile friendly, Landscape, Fullscreen button
- **Tagline:** Browser horde action RPG. 14 ways to fight, 87 weapons, 8 final bosses and online co-op, on PC and mobile.
- **Languages:** English, Portuguese, Spanish, Russian, Japanese, Chinese
- **Inputs:** Keyboard, Mouse, Touchscreen, Gamepad (any), Xbox controller, Playstation controller
- **Multiplayer:** ad-hoc (um jogador é o anfitrião; não há servidor central do jogo), 1 a 5 jogadores
- **Tema "Ferro e areia":** BG #1a1613, BG2 #2e2924, texto #eee3cc, link #d8b06a, títulos #ecca85 (Cinzel), botões #a3301f

## Como trocar o jogo

1. Rode `python3 itch/montar-zip.py`.
2. Em **Edit game → Uploads**, apague o zip antigo, envie o novo e marque "This file will be played in the browser".
3. Desligue a tradução automática do navegador antes de salvar, para ela não mudar os textos da página.
4. Salve, abra **View page** e jogue um pouco pela própria página.
