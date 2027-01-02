# Esculturas (Blender)

Scripts que esculpem e pintam chefes, armaduras e roupas do zero, sem abrir a janela do Blender (5.3 ou mais novo):

    blender -b --factory-startup -P roupas.py

- `esc.py`: oficina (formas, materiais pintados com luz, sombra e desgaste, textura e exportação). `pecas.py`: corpo, couraça, saia, capa, elmo, barba, esqueleto…
- Chefes (`modelos/chefe_<nome>.json`): `brunilda`, `campeao`, `cerbero`, `corcel` (os dois cavalos), `demonio`, `farao`, `guardas` (sol e lua), `infernal`, `peste`, `rei`, `sepulvia`, `sombrio`. Nicolau e Jack, no corpo padrão do herói (`heroi.py`): `nicolau`, `jack` e `fera` (homem-urso, reaproveita o `jack.py`); depois do `fera.py` rode `urso.py`, que refaz as animações (`modelos/jack_urso.json`).
- `arm_lib.py` + `armaduras.py` (10 conjuntos) e `roupas.py` (R00 a R22) → `modelos/arm_<id>.json`. A variável de ambiente `SO=08,09` escolhe quais refazer.
- `detalhes.py`: miudezas dos heróis (fivelas, correias, cordões, rebites, frascos, livros, chaves…). Entram depois da costura, com `c.depois(f)`; a posição é dada por ('T' tronco, 'C' cabeça, 'B' braço, 'P' perna, 'O' ombro) e `sonda` acha a superfície. `padroes.py` desenha os bordados de `padroes/`.
- Sem o programa do Blender: `pip install bpy` e `SO=08 python3 roupas.py` dá no mesmo.
- `tecidos.py`: a costura das roupas. As receitas do `roupas.py` só anotam as peças (`tunica`, `manga`, `calca`, `robe`, `mantelete`, `capuz`, `tabardo`…); `vestir()` monta o corpo na pose de guarda, deixa o pano cair com a simulação do Blender, prende embaixo do cinto e das braçadeiras (`por_baixo`) e devolve tudo para a pose T. Pano novo usa o material `'dobra'` (escurece o fundo das dobras). Letras em `nu`: `G` = gola fechada, `M` = tem manga (o jogo esconde a pele de baixo, `armPele`). Cada roupa leva de 1 a 2 minutos; dá para rodar 3 ao mesmo tempo com `SO=`.
- `corpo_inteiro.py <pasta>`: devolve as faces do corpo dos heróis a partir do "Universal Base Characters" (Quaternius, CC0) → `modelos/corpo_inteiro.json`.

Rode um de cada vez (cada peça leva de 10 a 20 segundos). Depois mude o `SWV` no `index.html`.
- `armas_lib.py` + `armas.py`: armas de todas as classes e escudos → `modelos/armas_c<classe>.json` (`SO=c0,c0b,c7` escolhe). Eixos na hora de desenhar: y = ponta, x = fio, z = grossura.
