# Faz o kit de natureza da qualidade Baixa (modelos/natureza2_leve.json) no Blender (5.1 ou mais novo), a partir de modelos/natureza2.json.
# Uso: blender --background --factory-startup --python ferramentas/natureza2/leve.py -- <natureza2.json> <saida.json> [previa.png]
# O formato da saída é o mesmo do converter.py. Entram só os modelos que o jogo mostra na Baixa.
import base64, json, os, struct, sys
import bmesh, bpy

# triângulos desejados de cada modelo (o nome não muda)
ALVO = {
    'PineTree_Snow_1': 600, 'PineTree_Snow_2': 600, 'PineTree_Snow_3': 650, 'PineTree_Snow_4': 600,
    'PalmTree_1': 600, 'PalmTree_2': 500, 'PalmTree_3': 550,
    'CommonTree_Dead_1': 550, 'CommonTree_Dead_2': 550, 'CommonTree_Dead_3': 400, 'CommonTree_Dead_4': 400,
    'Willow_Dead_1': 450, 'Willow_Dead_2': 500, 'CactusFlowers_2': 500, 'CactusFlowers_3': 450,
}
# já são leves: vão sem mudança
IGUAL = ['Cactus_1', 'Cactus_2', 'Cactus_3', 'Rock_1', 'Rock_2', 'Rock_3', 'Rock_Snow_1', 'Rock_Snow_2', 'Rock_Snow_3']
# árvores e arbustos do mapa base (Vila = verde, Caminho = outono): origem, triângulos de cada cor
BASE = {
    '1': ('CommonTree_Autumn_1', {0x62433e: 90, 0xa96f45: 200}),
    '2': ('CommonTree_Autumn_2', {0x62433e: 90, 0xa96f45: 120, 0xb18c52: 90}),
    '3': ('CommonTree_Autumn_3', {0x62433e: 80, 0xa96f45: 110, 0xb18c52: 110}),
    '4': ('BirchTree_Autumn_1', {0xc0c3bc: 160, 0x3b3b3b: 24, 0xa96f45: 160, 0xb18c52: 40}),
}
ARBUSTO = ('CommonTree_Autumn_2', {0xa96f45: 90})   # um pedaço da copa, achatado, vira um arbusto facetado
VERDE = {0xa96f45: 0x4a7038, 0xb18c52: 0x64843f}


def linear(c):
    return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4


def material(cor):
    nome = 'n2_%06x' % cor
    m = bpy.data.materials.get(nome)
    if not m:
        m = bpy.data.materials.new(nome)
        m.diffuse_color = [linear((cor >> d & 255) / 255) for d in (16, 8, 0)] + [1]
    return m


def importar(nome, dados, col):
    """Triângulos soltos (Y para cima) -> malha soldada do Blender (Z para cima)."""
    p = base64.b64decode(dados[0])
    p = struct.unpack('<%dh' % (len(p) // 2), p)
    mats = base64.b64decode(dados[1])
    v = [(p[i] / 1000, -p[i + 2] / 1000, p[i + 1] / 1000) for i in range(0, len(p), 3)]
    me = bpy.data.meshes.new(nome)
    me.from_pydata(v, [], [(i, i + 1, i + 2) for i in range(0, len(v), 3)])
    for c in dados[2]:
        me.materials.append(material(c))
    for f, k in zip(me.polygons, mats):
        f.material_index = k
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0015)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(nome, me)
    col.objects.link(ob)
    return ob


def simplificar(ob, alvo, col):
    """Copia do objeto com o Decimate aplicado, já em triângulos."""
    mod = ob.modifiers.new('leve', 'DECIMATE')
    mod.ratio = min(1, alvo / len(ob.data.polygons))
    mod.use_collapse_triangulate = True
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), depsgraph=dg)
    ob.modifiers.remove(mod)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    novo = bpy.data.objects.new(ob.name + '_leve', me)
    col.objects.link(novo)
    return novo


def separar(dados, cor):
    """Só os triângulos de uma cor."""
    k = dados[2].index(cor)
    p, m = base64.b64decode(dados[0]), base64.b64decode(dados[1])
    q = b''.join(p[i * 18:i * 18 + 18] for i in range(len(m)) if m[i] == k)
    return [base64.b64encode(q).decode(), base64.b64encode(bytes(len(q) // 18)).decode(), [cor]]


def juntar(partes, troca={}):
    """Une modelos de uma cor só num modelo (troca = cores novas)."""
    p = b''.join(base64.b64decode(x[0]) for x in partes)
    m = b''.join(bytes([i]) * len(base64.b64decode(x[1])) for i, x in enumerate(partes))
    return [base64.b64encode(p).decode(), base64.b64encode(m).decode(), [troca.get(x[2][0], x[2][0]) for x in partes]]


def assentar(d, sy=1):
    """Põe o ponto mais baixo no chão, centraliza e achata na altura (sy)."""
    p = base64.b64decode(d[0])
    p = list(struct.unpack('<%dh' % (len(p) // 2), p))
    y0, cx, cz = min(p[1::3]), (min(p[0::3]) + max(p[0::3])) // 2, (min(p[2::3]) + max(p[2::3])) // 2
    p = [v for i in range(0, len(p), 3) for v in (p[i] - cx, round((p[i + 1] - y0) * sy), p[i + 2] - cz)]
    return [base64.b64encode(struct.pack('<%dh' % len(p), *p)).decode(), d[1], d[2]]


def exportar(ob, paleta):
    me, p = ob.data, []
    for f in me.polygons:
        for i in f.vertices:
            x, y, z = me.vertices[i].co
            p += [max(-32767, min(32767, round(c * 1000))) for c in (x, z, -y)]
    m = bytes(f.material_index for f in me.polygons)
    return [base64.b64encode(struct.pack('<%dh' % len(p), *p)).decode(), base64.b64encode(m).decode(), paleta]


def previa(pares, arquivo):
    """Original em cima e leve embaixo, na mesma escala."""
    cols = 8
    linhas = (len(pares) + cols - 1) // cols
    for n, (a, b) in enumerate(pares):
        esc = 3 / max(.01, a.dimensions.z)
        x, base = (n % cols) * 4, -(n // cols) * 8
        for ob, dz in ((a, 4), (b, 0)):
            ob.scale = (esc,) * 3
            ob.location = (x, 0, base + dz)
    sc = bpy.context.scene
    cam = bpy.data.objects.new('camera_previa', bpy.data.cameras.new('camera_previa'))
    sc.collection.objects.link(cam)
    cam.data.type = 'ORTHO'
    cam.data.clip_end = 500
    cam.data.ortho_scale = max(cols * 4, linhas * 8)
    cam.location = ((cols - 1) * 2, -100, 7.5 - linhas * 4)
    cam.rotation_euler = (1.5707963, 0, 0)
    sc.camera = cam
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.render.resolution_x = 1600
    sc.render.resolution_y = round(1600 * linhas * 8 / (cols * 4))
    sc.render.resolution_percentage = 100
    sc.display.shading.light = 'STUDIO'
    sc.display.shading.color_type = 'MATERIAL'
    sc.view_settings.view_transform = 'Standard'
    sc.render.filepath = arquivo
    bpy.ops.render.render(write_still=True)


def main(entrada, saida, png=None):
    with open(entrada, encoding='utf-8') as f:
        modelos = json.load(f)['m']
    for o in list(bpy.data.objects):   # cena padrão do Blender
        if bpy.app.background:
            bpy.data.objects.remove(o)
    col = bpy.data.collections.new('natureza2_leve')
    bpy.context.scene.collection.children.link(col)
    fora, pares, tabela = {}, [], []
    for nome, alvo in ALVO.items():
        a = importar(nome, modelos[nome], col)
        b = simplificar(a, alvo, col)
        fora[nome] = exportar(b, modelos[nome][2])
        pares.append((a, b))
    for nome in IGUAL:
        fora[nome] = modelos[nome]

    def partes(origem, cores):
        r = []
        for cor, alvo in cores.items():
            d = separar(modelos[origem], cor)
            a = importar('parte', d, col)
            b = simplificar(a, alvo, col)
            r.append(exportar(b, [cor]))
            for o in (a, b):
                bpy.data.objects.remove(o)
        return r
    for k, (origem, cores) in BASE.items():
        r = partes(origem, cores)
        fora['Vila_' + k], fora['Caminho_' + k] = juntar(r, VERDE), juntar(r)
        for nome in ('Vila_' + k, 'Caminho_' + k):
            pares.append((importar(origem + '_', modelos[origem], col), importar(nome, fora[nome], col)))
    arb = assentar(partes(*ARBUSTO)[0], .8)
    fora['Arbusto_Vila'], fora['Arbusto_Caminho'] = juntar([arb], {0xa96f45: 0x587a3a}), juntar([arb], {0xa96f45: 0x9a7a40})
    for nome in ('Arbusto_Vila', 'Arbusto_Caminho'):
        pares.append((importar(ARBUSTO[0] + '_', modelos[ARBUSTO[0]], col), importar(nome, fora[nome], col)))
    bpy.context.view_layer.update()
    for a, b in pares:
        tabela.append([b.name, len(a.data.polygons), len(b.data.polygons), round(b.dimensions.z / a.dimensions.z, 3)])
    with open(saida, 'w', encoding='utf-8') as f:
        json.dump({'m': fora}, f, separators=(',', ':'))
    if png:
        previa(pares, png)
    return {'modelos': tabela, 'antes': sum(t[1] for t in tabela), 'depois': sum(t[2] for t in tabela), 'kb': os.path.getsize(saida) // 1024}


if __name__ == '__main__' and '--' in sys.argv:
    r = main(*[os.path.abspath(a) for a in sys.argv[sys.argv.index('--') + 1:]])
    for t in r['modelos']:
        print(*t)
    print(r['antes'], '->', r['depois'], 'triângulos,', r['kb'], 'KB')
