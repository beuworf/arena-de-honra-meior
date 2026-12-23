# Pedido para a sessão do Blender — Fall With Honor

Você cria e edita modelos no Blender (Blender MCP). O jogo é three.js r128 e roda no navegador e no celular. Uma sessão na nuvem integra e testa. Não mexa no index.html.

## Onde pegar e onde entregar
- Repositório de teste `beuworf/Arena-de-honra-`, branch `ccr-16672f3a-8mk6ca` (faça `git pull` antes de começar).
- Os modelos atuais ficam em `modelos/*.json`, com o .glb em base64. Para tirar um .glb de referência:
  `python3 -c "import json,base64,sys;n=sys.argv[1];open(n+'.glb','wb').write(base64.b64decode(json.load(open('modelos/'+n+'.json'))['b']))" herois_m`
  (serve também para herois_f, ini_orc_m, ini_elf_f, ani_demonio...). Não commite esses .glb extraídos.
- Entregue em `modelos/novos/<tema>/<nome>.glb` (ex.: `modelos/novos/vila/casa_a.glb`).
- Em `modelos/novos/LISTA.md`, uma linha por arquivo: o que é, triângulos, tamanho da textura, clipes e quadro de impacto, origem (feito à mão ou pacote X) e licença.
- Guarde o .blend fora do repositório.
- Um commit por tema, mensagem em português. Sem push forçado, sem mexer em outras pastas.
- Depois de cada tema, avise "tema X pronto" com um render rápido do herói importado ao lado, para conferir a escala.

## Regras de arte
- Low-poly de cor chapada (estilo Quaternius/KayKit). Sem textura de ruído, sem normal map, sem PBR. Uma textura de paleta de 256 px ou cor por vértice. 1 material por objeto.
- Cores sem saturação máxima, na paleta da fase: oliva e terra (vila), areia (deserto), pedra escura (castelo), cinza-azulado (neve), musgo (cemitério).
- Nada gerado por IA. Nada que lembre League of Legends ou outro jogo, nem personagem conhecido de filme. Ex.: o Armadilheiro é caçador de monstros + gambiarra + guerrilha, mas SEM faixa vermelha na testa e SEM casaco longo com chapéu de aba larga.
- Só pacotes CC0 (Quaternius, Kenney, KayKit, Poly Haven) ou CC-BY com o crédito anotado. Confira a licença na página oficial do pacote. Não rode scripts que venham nos pacotes.
- 1 unidade = 1 metro. O herói tem 1,82 m no arquivo (1,9 m no jogo). Porta com pelo menos 2,1 m. Aplique escala e rotação (Ctrl+A).
- Origem no centro da base, no chão. Armas com origem no ponto da mão. Frente virada para o mesmo lado do herói importado de herois_m.glb.

## Limites para o celular (triângulos / textura)
| Peça | Triângulos | Textura |
|---|---|---|
| Peça pequena | 100–600 | paleta 256 |
| Casa, tenda | 1.500–4.000 | 256 |
| Marco (portal, mausoléu) | até 6.000 | 256–512 |
| Montanha de fundo | até 1.500 | cor por vértice |
| Arma ou acessório | 300–1.500 | 256 |
| Roupa de classe (soma) | até 4.000 | 512 |
| Inimigo inteiro | até 6.000 | 256 |
| Chefe | até 15.000 | 512 (1024 só se precisar) |

## Esqueleto e animação
- Heróis, inimigos humanos, Brunilda, Nicolau e Jack Geisel usam o esqueleto de 65 ossos de herois_m.glb (Root, Hips, Spine, Chest, UpperChest, Neck, Head, LeftShoulder, LeftUpperArm, LeftLowerArm, LeftHand, dedos, pernas; o mesmo com Right).
- Não renomeie, não crie e não apague ossos. Não mude a pose de descanso.
- Roupa: pesos nesses ossos, no máximo 4 por vértice. Versões para herois_m e herois_f.
- Clipes: 30 fps, no lugar (sem andar para a frente), ciclos com primeiro e último quadro iguais.
- A arma fica na mão ESQUERDA do herói (o jogo é canhoto).
- Nomes curtos em inglês (huntKick, fuseLight, rideIdle, rideGallop, deathBack, hitLeft). Anote o quadro de impacto na LISTA.md.
- Demônio, animais, robô e golem: use o esqueleto do próprio arquivo deles.

## Exportação (glTF 2.0)
- glTF Binary (.glb), +Y para cima, só os objetos selecionados.
- Aplicar modificadores. UV e normais sim, tangentes não.
- Draco DESLIGADO (a nuvem comprime depois).
- Animação: só ossos que deformam, amostrar sempre, 30 fps, um clipe por ação (faixas NLA), "Optimize Animation Size" ligado, sem shape keys.
- Texturas PNG ou JPEG no tamanho da tabela.

## Ordem (só os temas que o dono liberar)
1. montanhas de fundo
2. kit da vila (casas e enfeites)
3. margem do lago
4. portal
5. clipes do Demônio
6. toucado e obeliscos do Faraó
7. versão leve dos inimigos e botas
8. kit do cemitério
9. baú/Mímico, coração, chave, relíquia
10. peças das raças
