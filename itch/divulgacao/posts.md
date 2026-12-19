# Posts em inglês (rascunhos)

Cada peça é para um lugar só. Não colar o mesmo texto em dois lugares. Antes de postar, conferir as
regras atuais da comunidade (o líder não consegue abrir essas páginas daqui). Link do jogo em todas:
https://beuworf.itch.io/fall-with-honor

---

## Peça 1: clipe de Natal (rede social do dono, qua 23/12)

Usar o Nicholas the Wanderer só se o dono decidir manter o modelo como está (ver o relatório do líder
de 19/12). Se não, usar a versão B.

Vídeo: clipe 2 de `pedidos-de-imagem.md` (luta contra o Nicholas, 15 a 20 s).

**Versão A (Nicholas):**

> He's named after Saint Nicholas. He does not bring presents.
>
> Nicholas the Wanderer, final boss of the Northern Wall in Fall With Honor, a browser action RPG I'm
> making on my own. Free, runs on PC and phones.
>
> https://beuworf.itch.io/fall-with-honor

**Versão B (Jack Geisel, sem o Nicholas):**

Vídeo: clipe 5 de `pedidos-de-imagem.md` (Jack Geisel virando urso, 15 a 20 s).

> On the Forgotten Peak, Jack Geisel fights you as a man first. When he falls to his knees, the sky answers.
>
> Fall With Honor is a browser action RPG I'm making on my own. Free, PC and phones.
>
> https://beuworf.itch.io/fall-with-honor

Hashtags (no máximo três): #indiedev #gamedev #threejs

---

## Peça 2: #screenshotsaturday (X / Bluesky, sábados 26/12, 02/01, 09/01)

Uma imagem por sábado, cada uma com um texto diferente. Imagens de `itch/capturas/` ou dos pedidos novos.

**26/12** (imagem: `01-horde-in-the-castle.png` ou o GIF do clipe 1):

> One hero, one castle courtyard, too many orcs. Fall With Honor runs in the browser, solo or online
> co-op. #screenshotsaturday #indiedev

**02/01** (imagem: captura do cooperativo, pedido 3):

> Three players, one boss. Online co-op in Fall With Honor needs no account: one player makes a room,
> the others type a 4-digit code. #screenshotsaturday #indiedev

**09/01** (imagem: `09-classes.png`):

> 14 classes, from shield-and-sword to a Machinist who builds turrets and a Trapper who rolls logs at
> enemies. #screenshotsaturday #indiedev

---

## Peça 3: r/WebGames (seg 28/12)

Conferir antes: se pedem o nome do jogo entre colchetes no título, se aceitam link do itch e se pedem
marcação de "developer".

**Title:** [Fall With Honor] 3D horde action RPG, solo or online co-op, runs on PC and phones

**Body:**

> I'm the solo developer. It's a horde action RPG in 3D: you pick a race and one of 14 classes, survive
> the waves and fight the boss of each stage. There are 8 stages, each with its own final boss.
>
> - Plays in the browser, nothing to install. Works with keyboard and mouse, a controller or touch.
> - Online co-op for up to 5 players with a 4-digit room code, no account.
> - Free.
>
> https://beuworf.itch.io/fall-with-honor
>
> I'd like to know which class you picked and where you died. Bug reports with the browser name help a lot.

---

## Peça 4: fórum do three.js, Showcase (seg 04/01)

Aqui o público quer saber como foi feito. Texto mais técnico.

**Title:** Fall With Honor: a horde action RPG in a single HTML file with three.js r128

**Body:**

> Hi, this is my game, made solo. It's a 3D horde action RPG that runs in the browser on PC and phones:
> https://beuworf.itch.io/fall-with-honor
>
> Some details that might interest people here:
>
> - The whole game is one `index.html` with three.js r128. The stages are built in code at load time;
>   only characters, weapons and props come from model files (mostly CC0 packs from Quaternius and
>   KayKit).
> - Heroes are skinned models driven by clips from several CC0 animation libraries. An upper/lower body
>   mask lets the hero swing a weapon while the legs keep walking.
> - Online co-op uses a small MQTT client over WebSocket on public brokers. One player hosts the
>   simulation and the others send their inputs, so there's no game server of my own.
> - Hit effects are pixel-art sprite sheets placed in 3D, with a hue shift per element.
> - Phones are the weakest target, so there is a Low quality setting that drops the heavier scenery
>   models.
>
> Happy to answer questions about any of this.

---

## Peça 5: r/playmygame (qui 07/01)

Conferir antes: costuma pedir que o post diga que tipo de opinião se quer.

**Title:** Fall With Honor, a browser horde action RPG. Looking for feedback on the first 10 minutes

**Body:**

> Solo dev here. Fall With Honor is a 3D horde action RPG that runs in the browser (PC and phones),
> solo or online co-op.
>
> What I'd like to hear:
> - Did the first stage feel too slow or too hard?
> - Was it clear what to do with the merchant and the stage mission?
> - Did combat feel responsive with your input (keyboard, controller or touch)?
>
> https://beuworf.itch.io/fall-with-honor
>
> [Uma linha aqui com o que já mudou por causa dos comentários do devlog, se algo mudou. Se nada mudou,
> apagar esta linha.]
