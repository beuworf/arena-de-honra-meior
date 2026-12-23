#!/usr/bin/env python3
"""Monta itch/fall-with-honor.zip para enviar ao itch.io.
- Os modelos (.json) são compactados por ferramentas/comprimir/empacotar.py e vão como .glb (o itch manda .glb já comprimido para o jogador).
- O index.html do pacote liga MGLB=1 para o jogo abrir esses arquivos; no repositório continua lendo os .json.
Uso (na pasta do projeto):  python3 itch/montar-zip.py
"""
import os, sys, zipfile, glob
from concurrent.futures import ProcessPoolExecutor
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(raiz)
sys.path.insert(0, os.path.join(raiz, 'ferramentas', 'comprimir'))
import empacotar
def modelo(f): return empacotar.arquivo(open(f, encoding='utf-8').read())
def montar():
    saida = os.path.join('itch', 'fall-with-honor.zip')
    fixos = ['manifest.webmanifest', 'icon.svg', 'icon-180.png', 'icon-512.png', 'sw.js', 'modelos/CREDITOS.txt', 'modelos/orc_vermelho.jpg', 'modelos/orc_azul.jpg', 'modelos/orcf_azul.jpg', 'modelos/elff_roxo.jpg', 'modelos/elfm_roxo.jpg', 'modelos/cabelo_2.jpg', 'modelos/cabelo_3.jpg', 'modelos/orc_areia.jpg', 'modelos/orcf_areia.jpg', 'modelos/orc_cinza.jpg', 'modelos/orcf_cinza.jpg', 'modelos/elff_bronze.jpg', 'modelos/elfm_bronze.jpg', 'modelos/elff_gelo.jpg', 'modelos/elfm_gelo.jpg']
    pastas = ['idiomas', 'sons', 'efeitos', 'previas']
    with zipfile.ZipFile(saida + '.tmp', 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        html = open('index.html', encoding='utf-8').read()
        assert 'var MGLB=0;' in html
        z.writestr('index.html', html.replace('var MGLB=0;', 'var MGLB=1;', 1))
        for f in fixos:
            if os.path.exists(f): z.write(f)
        for p in pastas:
            for f in sorted(glob.glob(p + '/**/*', recursive=True)):
                if os.path.isfile(f): z.write(f)
        M = sorted(glob.glob('modelos/*.json'))
        with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as ex:
            for f, b in zip(M, ex.map(modelo, M)): z.writestr(f[:-5] + '.glb', b)
    os.replace(saida + '.tmp', saida)
    print(saida, round(os.path.getsize(saida) / 1e6, 1), 'MB')
# no Windows cada processo novo relê este arquivo: sem esta linha ele tentaria montar o zip de novo e travava
if __name__ == '__main__': montar()
