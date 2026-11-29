#!/usr/bin/env python3
"""Monta itch/arena-de-honra.zip para enviar ao itch.io.
- Os modelos que são .glb em base64 dentro de JSON viram .glb de verdade (25% menores, sem JSON.parse/atob no celular).
- O index.html do pacote liga MGLB=1 para o jogo ler os .glb; no repositório continua lendo os .json.
Uso (na pasta do projeto):  python3 itch/montar-zip.py
"""
import base64, json, os, zipfile, glob
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(raiz)
saida = os.path.join('itch', 'arena-de-honra.zip')
fixos = ['manifest.webmanifest', 'icon.svg', 'icon-180.png', 'icon-512.png', 'sw.js', 'modelos/CREDITOS.txt']
pastas = ['idiomas', 'sons', 'efeitos', 'previas']
with zipfile.ZipFile(saida + '.tmp', 'w', zipfile.ZIP_DEFLATED) as z:
    html = open('index.html', encoding='utf-8').read()
    assert 'var MGLB=0;' in html
    z.writestr('index.html', html.replace('var MGLB=0;', 'var MGLB=1;', 1))
    for f in fixos:
        if os.path.exists(f): z.write(f)
    for p in pastas:
        for f in sorted(glob.glob(p + '/**/*', recursive=True)):
            if os.path.isfile(f): z.write(f)
    for f in sorted(glob.glob('modelos/*.json')):
        j = json.load(open(f, encoding='utf-8'))
        if isinstance(j, dict) and list(j.keys()) == ['b']:
            z.writestr(f[:-5] + '.glb', base64.b64decode(j['b']))
        else:
            z.write(f)
os.replace(saida + '.tmp', saida)
print(saida, round(os.path.getsize(saida) / 1e6, 1), 'MB')
