# Modelos 3D do jogo

O jogo traz modelos 3D gratuitos (CC0, domínio público), guardados aqui como
JSON com o `.glb` em base64. Veja os créditos em `CREDITOS.txt`.

- `herois_m.json` / `herois_f.json`: heróis 3D (Quaternius). Cada raça muda
  proporções, pele, cabelo e traços; cada classe veste a sua roupa.
- `ini_*.json`: inimigos 3D (orcs, elfos, puglin e diabinho, Quaternius), com
  roupas por tipo e pintura de ossos nos esqueletos.
- `animacoes2.json`: animações (Universal Animation Library 1 e 2, Quaternius, e biblioteca humana do
  Mesh2Motion, CC0), convertidas para o esqueleto dos heróis, com o instante de impacto de cada golpe.
  Os clipes com prefixo `m` (golpes novos do Mesh2Motion) trazem só os ossos do corpo; os dedos usam a
  pegada fixa de `p.grip`. Ferramenta da conversão: `ferramentas/animacoes/`.
- `torretas.json`: torretas do Maquinista (24 modelos OBJ do pacote de torretas da Quaternius, CC0). Formato v2: `m[nome].B` = base parada, `m[nome].H` = meio + cano (giram), cada material (Dark/Light) como malha indexada `[vértices Int16 base64 (escala 10000), índices Uint16 base64]`; `y[nome]` = altura do topo da base, usada para encaixar a cabeça de um modelo na base de outro. O jogo escolhe o modelo de cada nível (1–5) na tabela `TMT`.
- `golem.json`: golem do Maquinista (modelo "Giant", Quaternius), com pintura de metal e circuitos feita no shader.
- `natureza.json`: árvores (bétulas, bordos e árvores secas), arbustos, grama, flores e a textura das pedras ("Stylized Nature MegaKit", Quaternius, CC0). Troncos simplificados e metade dos cartões de folha (os que ficam um pouco maiores), texturas reduzidas para 256 px. Usado na qualidade Alta.
- `ani_vaca.json`, `ani_cervo.json`: vaca e cervo ("Ultimate Animated Animals", Quaternius), animais de cenário na vila e no caminho (qualidades Média e Alta).
- `armas.json`: armas 3D (KayKit Fantasy Weapons Bits).
- `equip.json`: equipamentos dos NPCs (KayKit Adventurers e Skeletons, Kay Lousberg, CC0), num formato compacto: para cada item, posição Int16 (×10000), normal Int8 (×127), cor Uint8 e índices Uint16, em base64. Comprimento em +Z com o cabo na origem; escudos com a frente em X. Itens: `kSword`, `kGreat`, `kAxe`, `kGAxe`, `kDagger`, `kWand`, `kStaff`, `kShRound`, `kShSquare`, `kShBadge`, `kShSpikes`, `kBook`, `kTome`, `kSmoke`, `kQuiver`, `sAxe`, `sBlade`, `sShLA`, `sShLB`, `sShSA`, `sShSB`. Conversor em `ferramentas/equipamentos/`.
- `armas2.json`: armas próprias de classe — chave de boca do Maquinista (KayKit RPG Tools Bits), cajado do Necromante e kukri do Armadilheiro (Low Poly Weapon Pack, Kickin' It Studios) e cajado do Xamã (KayKit Fantasy Weapons Bits), mais as armas dos inimigos (chaves com prefixo `e`). Malhas com cor por vértice, cabo no eixo Z.

O boneco 3D vem ligado por padrão (*Configurações → Boneco 3D*). Desligado, o
jogo volta aos bonecos de blocos.

## Seu próprio modelo VRoid (.vrm)

1. Em *Configurações → Boneco 3D*, toque em **Carregar arquivo** e escolha um
   `.vrm`. Ele substitui o herói 3D e fica salvo só no seu aparelho.
2. **Remover** apaga o modelo e o jogo volta ao herói 3D.
3. No VRoid Studio: **Exportar → Exportar como VRM**, versão **VRM 0.0**, com
   texturas de 1024 ou 512 para ficar leve no celular.

Use só modelos que você criou ou que tenham licença que permita esse uso.
- `natureza2.json`: "Ultimate Nature Pack" (Quaternius, CC0), 52 modelos convertidos por `ferramentas/natureza2/converter.py` a partir dos OBJ/MTL: `{m:{nome:[posições Int16 ×1000 em base64 (triângulos soltos), material de cada triângulo (Uint8), paleta hex sRGB]}}`. Normais calculadas no jogo (facetado). Usado nas qualidades Média e Alta.
- `natureza2_leve.json`: versão leve da `natureza2.json` para a qualidade Baixa (mesmo formato), feita no Blender por `ferramentas/natureza2/leve.py`, com árvores e arbustos próprios da Vila e do Caminho.
- `roupas.json`: peças de placa das roupas das classes, tiradas dos conjuntos `arm_*` por `ferramentas/armaduras/roupas.py` (sem forro nem dedos; o `u` guarda o tipo do material: metal, borda, couro, joia).
- `robo.json`: "Animated Robot" (Quaternius, CC0) em GLB (base64), convertido do FBX no navegador (FBXLoader → GLTFExporter), peças de vários materiais separadas por material; animações Idle, Walk, Run, Attack, Death, HitRecieve, Yes, Wave. Usado nos golens do Maquinista.
- `arm_base.json` e `arm_<conjunto>.json`: armaduras do "Modular Warrior" (Imphenzia), exportadas por `ferramentas/armaduras/exportar.js` (posições na pose de ligação, olhando para +Z, pesos por nome de osso; base com as juntas, o corpo padrão por osso e a textura PixPal). Encaixadas no herói em tempo de jogo (`rigFit`). Cada conjunto só é baixado quando alguém escolhe.
- `esqueleto.json`: "Stylized Skeleton" (esqueleto CC_Base), exportado por `ferramentas/armaduras/esqueleto.js` (malha simplificada com meshoptimizer de 28 mil para ~2,7 mil vértices, 4 texturas de cor em 512 px). Encaixado nos modelos dos inimigos esqueleto (`sklFit`).
- `templo.json`: 35 peças do "Modular Temple" convertidas por `ferramentas/templo/converter.py` (triângulos com o material de cada um, nomes dos materiais e caixa); o jogo pinta pela paleta da fase (`T2P`: arenito com tecido vermelho na entrada do castelo, pedra escura no castelo, paleta `r` do tapete). Aparece em todas as qualidades.
- `kit_vila.json`, `kit_montanhas.json`, `kit_lago.json`, `kit_portal.json`, `kit_cemiterio.json`, `kit_obeliscos.json`, `kit_itens.json`: kits de cenário feitos do zero no Blender pelo Claude (scripts de modelagem; peças do próprio jogo, ver `novos/LISTA.md`). Cada kit é um GLB (base64) com um nó por peça: posição Float32, cor por vértice RGBA em bytes (sRGB) e índices; sem normais (o jogo calcula, facetado). As partes que brilham (chama dos lampiões e das velas, brasa da forja, runas do portal) vêm num nó à parte `<peça>_luz`, desenhado sem luz. Montados por `ferramentas/kits/pack.py` a partir de `novos/<tema>/*.glb`; depois `ferramentas/kits/leve.js` simplifica as peças mais pesadas (casas, oficinas, carroças, jazigos e lápides; erro máximo de 1% do tamanho, cor preservada) para o celular. O jogo baixa só os kits da fase (`kitNeed`); sem o kit, ficam as peças montadas no código.
- `ani_golpes.json`: golpes próprios do boi, do burro e do lobo do Caçador Selvagem e do lobo do Xamã (clipes `w…`), do cão e do demônio do Necromante (só animação, sem malha), feitos no Blender por `ferramentas/animacoes/combate/bichos.py`; entram nos modelos `ani_boi`, `ani_burro` e `ani_lobo` só quando são do Selvagem, do Xamã ou do Necromante.
- `dm_clipes.json`: 11 clipes do Demônio do Castelo (clawSwipe, castVolley, flameBreath, groundFire, dash, summon, roar, stunned, hitLeft, hitRight, deathBack), feitos à mão no Blender pelo Claude (por script) em cima da malha e dos 43 ossos do `ani_demonio.json`. O arquivo é um GLB (base64) só com os ossos (nomes e pose de descanso) e os clipes: canais parados na pose de descanso saem, rotações em Int16 normalizado. O jogo baixa quando o Demônio aparece e prende os clipes no mesmo mixer do `ani_demonio`; sem ele, fica o `Flying_Idle`.
- `kit_bau.json`, `kit_farao.json`, `kit_racas.json`: baú com clipes open/openIdle/close e Mímico com sleep/wake/idle/walk/bite/lick/hit/death (`kit_bau`), toucado e gola do Faraó (`kit_farao`) e peças das raças (`kit_racas`), feitos do zero no Blender pelo Claude (scripts de modelagem e animação; peças do próprio jogo, ver `novos/LISTA.md`). Cada kit é um GLB (base64) com um nó `K_<peça>` por arquivo de `novos/`; clipes com o prefixo `<peça>:`; cor por vértice gravada em sRGB. Montados por `ferramentas/kits/pack_combate.py` (que também monta o `dm_clipes.json`). Baixados só quando aparecem; sem eles, ficam as peças montadas no código.
- `chefe_<nome>.json` e `jack_urso.json`: chefes e subchefes esculpidos do zero no Blender (`ferramentas/esculturas/`): esqueleto, posição Int16 ×10000, normal Int8, UV Uint16, ossos e pesos, textura de cor e textura do brilho em JPEG dentro do JSON. Baixados quando a fase do chefe começa (`chGet`/`chPre`).
- `arm_<conjunto>.json` (10 armaduras) e `arm_R00.json` a `arm_R22.json` (roupas das 14 classes, 4 trajes especiais e 5 simples): versão 2, esculpidas no Blender (`ferramentas/esculturas/`), mesmo formato dos chefes; `t` = máscara (255 pano que muda de cor, 128 pele), `tl` = cor original do pano, `nu` = braços de fora, `cab` = cabelo à mostra. `arm_base.json` e `roupas.json` (Imphenzia) ficam como reserva enquanto os novos baixam.
- `corpo_inteiro.json`: faces do corpo dos heróis (Quaternius, "Universal Base Characters", CC0) que não vinham nos `herois_*`; só índices (os pontos já estão lá).
- `armas_c<classe>.json` (e `armas_c0b.json`, escudos): armas do jogador esculpidas no Blender (`ferramentas/esculturas/armas.py`), uma textura por classe (`tex` cor, `luz` parte acesa) e `m` = `{w<classe>a<opção>: [posição Int16 ×10000, normal Int8, UV Uint16, índices]}`, já na medida e nos eixos do jogo (z = ponta, x = fio). Baixadas só para a classe em uso.
