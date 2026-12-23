# Sistema de itens (arquétipos): fonte única dos itens iniciais e dos 67 itens grandes.
# Gera o bloco de dados do index.html (entre os marcadores ITENS-INICIO/ITENS-FIM) e docs/itens.json (usado pelo PDF).
# [id, nome, ícone, atributos, receita (componentes; 'a|b' = qualquer um dos dois), peso de preço, código da habilidade, crescimento por nível, limite do crescimento]
import json,sys
BAS=[['lam','Lâmina Curta',0,{'dp':.08}],['var','Varinha de Aprendiz',1,{'dq':.08}],['cri','Cristal de Vida',2,{'hp':12}],['bot','Botas de Couro',3,{'sp':.05}],
 ['eng','Engrenagem do Tempo',4,{'cd':.06}],['pen','Pena Leve',5,{'ev':.03},1.2],['erv','Tônico de Ervas',6,{'rg':.5}],['car','Carne de Caça',7,{'kh':2}],
 ['pre','Presa Sedenta',8,{'lh':.35}],['fle','Flechas Afiadas',9,{'pj':.1}],['dar','Dardo de Seiva',10,{'ls':.35}],['bro','Escudo de Tábuas',11,{'rp':.08}],
 ['cot','Cota de Malha',12,{'rm':.07}],['elm','Elmo de Ferro',13,{'rc':.2}],['adp','Adaga de Precisão',14,{'pc':.04},1.15],['gem','Gema Arcana',15,{'qc':.04},1.15],
 ['tal','Kit de Curandeiro',16,{'hl':.1}],['cra','Crânio Ritual',17,{'mn':.08}],['chv','Chave Inglesa',18,{'mn':.08}],['ptr','Engrenagem de Torreta',19,{'ct':1},1.3],
 ['nuc','Núcleo de Golem',20,{'cg':1},1.3],['din','Dinamite',21,{'tc':1},1.2],['ins','Insígnia do Aliado',40,{'hl':.05}],['fio','Fio Afiado',46,{'pd':.15}],['pri','Prisma Arcano',47,{'qd':.15}],
 ['luv','Luvas Ágeis',48,{'as':.08}],['sab','Saber do Aprendiz',58,{'hl':.04},.8],['moe','Moeda da Sorte',66,{'gp':.06}],['amo','Pedra de Amolar',67,{'bd':.1}],['fit','Fita do Duelista',68,{'cb':.15}]]
INI=[['icv','Coração de Carvalho',80,{'hp':20,'dp':.03},{'hp':6},None],['ils','Lâmina Sedenta',81,{'dp':.06,'lh':.3},{'dp':.01},None],['ifa','Foco Arcano',82,{'dq':.06,'qc':.02},{'dq':.01},None],
 ['imc','Mira do Caçador',83,{'pc':.04,'pj':.05},{'pc':.005},None],['iae','Amuleto do Elo',84,{'mn':.06,'dq':.03},{'mn':.015},None],['irp','Ramo da Primavera',85,{'hl':.08,'rg':.3,'dq':.03},{'hl':.01,'rg':.1},None],
 ['iar','Ampulheta Rachada',86,{'cd':.05,'dq':.03},{'cd':.005},{'cd':.1}],['iba','Botas do Andarilho',87,{'sp':.05,'ev':.02,'pc':.02},{'sp':.005},None]]
# grandes: [id, nome, ícone, atributos, receita, grupo, código, nome da habilidade, descrição]
BIG=[
 ['egi','Égide do Colosso',27,{'hp':35,'rp':.1,'rm':.1,'dp':.05},['icv','bro'],'Tanque','mur','Muralha','ao defender um golpe ganha um escudo de 8% da vida máx. e empurra os inimigos a até 4 m (a cada 4 s); sem defender, ao levar um golpe (a cada 10 s)'],
 ['cvi','Couraça Viva',26,{'hp':30,'rm':.12,'dp':.05},['icv','cot'],'Tanque','rai','Raízes','regenera 1% da vida máx. por segundo para cada inimigo a até 5 m (até 4)'],
 ['bsp','Bastião de Espinhos',57,{'rm':.14,'rc':.3,'dp':.05},['cot','elm'],'Tanque','esa','Espinhos de Aço','quem te bate de perto recebe 40% do dano de volta e fica lento por 1,5 s'],
 ['mju','Martelo do Juramento',52,{'hp':25,'dp':.08},['cri','lam'],'Tanque','pdv','Peso da Vida','golpes causam dano extra igual a 2% da sua vida máxima; tiros e magias, 1%'],
 ['mfo','Machado da Fome',39,{'dp':.14,'lh':.8},['ils','lam'],'Lutador','cse','Fúria Sanguínea','quanto menos vida, mais dano: até +35% com 25% de vida ou menos'],
 ['lca','Lâmina do Carniceiro',22,{'dp':.12,'hp':20},['lam','cri'],'Lutador','mar','Tremor','a cada 4 golpes (ou 6 tiros ou magias), uma onda de choque atinge tudo a até 3 m'],
 ['gse','Garra Selvagem',72,{'dp':.1,'as':.12},['lam','bot'],'Lutador','fre','Frenesi','cada acerto dá +4% de velocidade de ataque por 3 s (até +20%)'],
 ['cpr','Couro do Predador',38,{'hp':30,'rg':1,'dp':.05},['cri','erv'],'Lutador','sdb','Sede de Batalha','cada inimigo atingido cura 1% da vida máx. (até 3 por golpe); tiros e magias, 0,5%'],
 ['gdu','Gume do Duelista',49,{'dp':.12,'pc':.06},['ils','adp'],'Duelista','due','Duelo','contra o último alvo que você acertou: +15% de dano e -15% de dano recebido dele'],
 ['fme','Faixa do Mestre',71,{'dp':.1,'ev':.06},['pen','lam'],'Duelista','cat','Contra-ataque','depois de esquivar ou aparar, o próximo golpe dá +80% de dano'],
 ['lda','Lâmina Dançante',51,{'sp':.08,'pc':.06,'as':.1},['bot','adp'],'Duelista','rit','Ritmo','todo 5º golpe do combo é crítico garantido e corta em arco; com tiros e magias, um crítico a cada 7 acertos'],
 ['pin','Punhos Inabaláveis',70,{'dp':.08,'rc':.25},['elm','lam'],'Duelista','ina','Inabalável','durante um combo (3+ acertos) você recebe -15% de dano e não é empurrado'],
 ['lso','Lâmina Sombria',74,{'dp':.1,'pc':.1,'pd':.3},['imc','adp'],'Assassino','emb','Emboscada','golpes pelas costas ou o primeiro acerto num inimigo dão +60% de dano'],
 ['pfa','Passo Fantasma',63,{'sp':.1,'ev':.08,'pc':.04},['iba','pen'],'Assassino','som','Sombra','depois de um abate fica 2 s intocável (os inimigos perdem o alvo) e o próximo golpe é crítico (a cada 6 s)'],
 ['crr','Cutelo do Algoz',73,{'dp':.18,'pc':.06,'pd':.3},['lam','adp'],'Assassino','crr','Execução','golpes, tiros e magias matam na hora inimigos comuns com menos de 12% de vida'],
 ['tne','Toxina Negra',31,{'dp':.1,'ls':.4},['dar','lam'],'Assassino','tox','Toxina','golpes, tiros e magias envenenam: 3% da vida máx. do alvo em 3 s (acumula 3 vezes)'],
 ['ave','Arco do Vendaval',30,{'pj':.12,'pc':.08},['imc','fle'],'Atirador','arc','Rajada','a cada 4 tiros que acertam (ou 6 golpes ou magias), o último dá +60% de dano'],
 ['ain','Aljava Infinita',53,{'pj':.1,'cd':.08},['fle','eng'],'Atirador','prf','Perfurar','tiros atravessam 1 inimigo a mais; golpes e magias também acertam o inimigo ao lado com 35% do dano'],
 ['lub','Luneta do Batedor',69,{'pj':.1,'pc':.05},['fle','adp'],'Atirador','lon','Longo Alcance','+1% de dano para cada metro de distância do alvo (até +25%)'],
 ['bst','Besta de Estilhaços',37,{'pj':.12,'dp':.06},['fle','lam'],'Atirador','bom','Estilhaços','a cada 3 tiros que acertam (ou 5 golpes ou magias), o último explode em área (2,5 m)'],
 ['cca','Cajado do Cataclismo',24,{'dq':.18},['ifa','var'],'Mago','arq','Sobrecarga Arcana','a cada 6 s a próxima magia dá +100% de dano em área; golpes e tiros, +60%'],
 ['gec','Grimório do Eco',25,{'dq':.12,'cd':.1},['var','eng'],'Mago','eco','Eco','20% de chance da magia acertar de novo com 50% do dano; golpes e tiros, 10%'],
 ['rar','Relógio do Arquimago',60,{'dq':.1,'cd':.12},['iar','var'],'Mago','tom','Eco do Tempo','cada abate reduz em 1 s todas as recargas'],
 ['cin','Coroa Incandescente',56,{'dq':.12,'hp':20},['var','cri'],'Mago','ign','Ignição','magias, golpes e tiros queimam o alvo por 2 s'],
 ['cle','Cetro da Legião',34,{'mn':.2,'dq':.05},['iae','cra|chv'],'Invocador','cmn','Comando','lacaios e construções a até 10 m atacam 15% mais rápido'],
 ['fms','Forja do Mestre',35,{'mn':.15,'ct':1,'cg':1,'dp':.05},['iae','ptr|nuc'],'Invocador','ofi','Oficina','torretas a até 10 m causam +20% de dano e golens a até 10 m ganham +25% de vida'],
 ['gal','Grilhão de Almas',75,{'mn':.15,'rg':.5,'dq':.05},['cra|chv','erv'],'Invocador','gri','Colheita de Almas','abates curam 3% da sua vida e 10% da vida dos lacaios'],
 ['erg','Engrenagem Dourada',19,{'ct':1,'mn':.12,'dp':.05},['ptr','chv'],'Invocador','rea','Reaproveitar','25% de chance do upgrade de torreta ou golem sair de graça (as peças não são gastas)'],
 ['eva','Engrenagem Viva',36,{'mn':.12,'hp':20,'dp':.05},['chv|cra','cri'],'Invocador','man','Manutenção','lacaios, torretas e golens regeneram 2% da vida por segundo'],
 ['cma','Cajado da Maré',43,{'hl':.11,'rg':.4,'dq':.1},['irp','tal'],'Suporte','rel','Bênção','a cada 10 s cura 6% da vida sua e dos aliados perto'],
 ['tan','Totem Ancestral',42,{'hl':.07,'cd':.08,'dq':.08},['irp','eng'],'Suporte','amg','Proteção','a cada 10 s, o aliado mais ferido a até 12 m ganha um escudo; sem aliado ferido, o escudo é seu'],
 ['mau','Manto da Aurora',61,{'hp':25,'hl':.07,'dq':.08},['irp','cri'],'Suporte','bal','Aurora','quando você cura um aliado, também recebe 50% dessa cura; suas curas em você valem +10%'],
 ['egu','Estandarte de Guerra',41,{'hl':.06,'dp':.12},['tal','lam'],'Suporte','est','Grito de Guerra','aliados a até 10 m causam +15% de dano e você, +7%'],
 ['ein','Engrenagem Infinita',59,{'tc':1,'cd':.1,'dp':.05},['iar','din'],'Controlador','exp','Pavio Curto','a cada 15 s ganha 1 carga de armadilha (até o máximo)'],
 ['rco','Rede de Correntes',62,{'tc':1,'rc':.2,'dp':.05},['din','elm'],'Controlador','prs','Prisão','armadilhas prendem 1 s a mais e depois deixam lento por 2 s'],
 ['pne','Pólvora Negra',76,{'dp':.1,'tc':1},['din','lam'],'Controlador','det','Detonação','armadilhas ficam 30% maiores e causam +30% de dano'],
 ['ima','Ímã de Ferro',65,{'cd':.08,'tc':1,'dp':.05},['din','eng'],'Controlador','atr','Atração','armadilhas puxam os inimigos a até 4 m para o centro ao disparar'],
 ['lgl','Lâmina Glacial',54,{'dp':.1,'rc':.15},['lam','elm'],'Estilo: lentidão','gla','Gelo Cortante','golpes, tiros e magias deixam o inimigo lento por 2 s'],
 ['cge','Cetro Gélido',55,{'dq':.12,'rc':.15},['var','elm'],'Estilo: lentidão','inv','Toque Gélido','magias, golpes e tiros deixam os inimigos lentos por 2 s'],
 ['gte','Grevas da Tempestade',77,{'sp':.08,'rc':.2,'dp':.05},['iba','elm'],'Estilo: lentidão','ras','Rastro Gelado','ao correr deixa um rastro de gelo que deixa lento quem passar'],
 ['pca','Presa Carmesim',29,{'dp':.1,'lh':1.2},['ils','pre'],'Estilo: roubo de vida','sng','Sangria','golpes, tiros e magias fazem o inimigo sangrar por 3 s; acertar quem sangra cura você'],
 ['msg','Machado Rubro',23,{'dp':.14,'lh':.7},['lam','pre'],'Estilo: roubo de vida','msg','Banquete Rubro','cada abate cura 4% da vida máxima'],
 ['csa','Cálice Sanguíneo',32,{'dq':.12,'ls':.5},['var','dar'],'Estilo: roubo de vida','vam','Vampirismo Arcano','magias curam 8% do dano que causam; golpes e tiros, 3%'],
 ['ofa','Olho do Falcão',50,{'pc':.1,'pd':.4},['imc','adp'],'Estilo: crítico','gum','Olho Certeiro','a cada 5 s o próximo golpe ou tiro é crítico garantido'],
 ['ore','Orbe Ressonante',45,{'qc':.1,'qd':.4},['ifa','gem'],'Estilo: crítico','oco','Ressonância','críticos mágicos reduzem 0,5 s de todas as recargas; críticos físicos, 0,25 s'],
 ['mfr','Moeda da Fortuna',79,{'pc':.06,'qc':.06},['adp','gem'],'Estilo: crítico','sor','Sorte','cada crítico dá +3% de chance crítica por 3 s (acumula até +15%)'],
 ['cti','Coração do Titã',33,{'hp':30,'dp':.05},['icv','cri'],'Estilo: escala','cre','Crescer','+1 de vida máx. por abate (até +60)'],
 ['gvi','Grimório Vivo',64,{'dq':.1},['ifa','var'],'Estilo: escala','con','Conhecimento','+0,5% de dano mágico por abate (até +30%); perde metade ao cair'],
 ['cmo','Coroa dos Mortos',44,{'mn':.1,'dq':.05},['iae','cra|chv'],'Estilo: escala','exe','Exército','+1% de dano das invocações e construções a cada 3 abates (até +40%)'],
 ['bre','Botas Relâmpago',28,{'sp':.12,'ev':.04,'pc':.03},['iba','bot'],'Estilo: mobilidade','and','Impulso','depois de esquivar, +30% de velocidade por 2 s'],
 ['sti','Sino do Tempo',78,{'cd':.08,'ev':.06,'pc':.03},['iar','pen'],'Estilo: mobilidade','prd','Caçada','abates zeram a recarga da esquiva e curam 3% da vida'],
 # arquétipos que faltavam (23/12): antitanque, dano instantâneo, dano contínuo, offtank, sobrevivência, combo, ouro
 ['qml','Lança Quebra-Muralha',88,{'dp':.1,'bd':.12},['ils','amo'],'Antitanque','arp','Quebra-muralha','cada acerto tira mais 2,5% da vida atual do alvo e atravessa armaduras (bom contra chefes e inimigos grandes)'],
 ['pfo','Prisma da Forja',89,{'dq':.12,'bd':.1},['ifa','amo'],'Antitanque','der','Derreter','cada acerto derrete a defesa do alvo: +3% do seu dano nele por 4 s (acumula 5 vezes)'],
 ['apr','Anel do Prelúdio',90,{'dq':.1,'qd':.3},['ifa','pri'],'Dano instantâneo','run','Prelúdio','depois de usar uma habilidade, o próximo acerto em até 4 s dá o dobro de dano'],
 ['esg','Esporas de Guerra',91,{'dp':.1,'pd':.25,'sp':.04},['imc','fio'],'Dano instantâneo','esr','Investida','depois de correr 2 s, o próximo acerto dá +60% de dano e derruba inimigos comuns'],
 ['fes','Faca de Esfolar',92,{'dp':.1,'as':.08},['ils','luv'],'Dano contínuo','ser','Ferida Aberta','acertos fazem sangrar por 3 s; inimigos sangrando levam +12% do seu dano'],
 ['cpg','Caldeirão da Praga',93,{'dq':.1,'rg':.4},['ifa','erv'],'Dano contínuo','pra','Praga','18% do dano de cada acerto volta como veneno em 3 s; se o alvo cair, a praga passa para o inimigo mais perto'],
 ['pbr','Peitoral em Brasas',94,{'hp':30,'rm':.1,'dp':.06},['icv','cot|lam'],'Offtank','brs','Brasas','inimigos a até 3 m queimam sem parar: 1,2% da sua vida máx. por segundo'],
 ['ber','Broquel do Eremita',95,{'hp':25,'rp':.08,'rm':.07,'cd':.04},['bro','eng'],'Offtank','col','Firmeza','abaixo de 30% de vida ganha um escudo de 25% da vida máx. (a cada 45 s)'],
 ['rsv','Relicário da Segunda Vida',96,{'hp':25,'rg':.6,'rm':.05},['irp','elm'],'Estilo: sobrevivência','fen','Segunda Vida','ao cair, volta com 40% da vida e 2 s invulnerável (a cada 180 s)'],
 ['ees','Escudo Espelhado',97,{'rp':.14,'ev':.04,'hp':12},['bro','pen'],'Estilo: sobrevivência','esp','Reflexo','20% de chance de devolver um projétil inimigo'],
 ['mka','Máscara do Agouro',98,{'hp':20,'hl':.06,'cd':.04},['ins','cri'],'Suporte','ido','Agouro','seus acertos amaldiçoam o inimigo por 4 s: ele causa 20% menos dano em você'],
 ['fic','Fita do Campeão',99,{'cb':.2,'as':.08,'dp':.07},['fit','luv'],'Estilo: combo','cgl','Embalo','com 10 ou mais acertos no combo, +15% de dano; levar dano só tira metade do combo (a cada 6 s)'],
 ['alg','Algibeira do Agiota',100,{'gp':.12,'hp':15},['moe','car'],'Estilo: ouro','bol','Juros','quando o mercador chega, você ganha 15% dos pontos que guardou (até o preço de 2 itens básicos)'],
 ['ctr','Colar de Troféus',101,{'dp':.1,'kh':2},['car','lam'],'Estilo: escala','trf','Troféus','+0,5% de dano físico por abate (até +30%); perde metade ao cair'],
 ['uec','Urna dos Ecos',102,{'mn':.1,'dp':.05,'dq':.05},['iae','sab'],'Invocador','urn','Espectro','ao matar, invoca um espectro por 8 s que ataca o inimigo mais perto (a cada 18 s)'],
 ['ett','Estrela da Tormenta',103,{'pc':.05,'qc':.05,'cd':.05},['iar','gem'],'Estilo: crítico','ess','Tormenta','todo crítico solta um raio que salta para até 3 inimigos']]
assert len(BIG)==67 and len({b[0] for b in BIG})==67 and len({b[2] for b in BIG})==67 and len({x[0] for x in BAS+INI+BIG})==len(BAS+INI+BIG)
ids={x[0] for x in BAS}|{x[0] for x in INI}
for b in BIG:
    for q in b[4]:
        for o in q.split('|'):assert o in ids,(b[0],o)
js=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
# itens que crescem em ritmo menor (60%): os de 23/12, para os arquétipos novos acompanharem o fim do jogo sem passar dos antigos
LVH=['qml','pfo','apr','esg','fes','cpg','pbr','rsv','uec','ett']
rows=[]
for r in BAS:rows.append([r[0],r[1],r[2],r[3],0,0,r[4] if len(r)>4 else 1])
for r in INI:rows.append([r[0],r[1],r[2],r[3],0,0,1.2,0,r[4],r[5],1])
for b in BIG:rows.append([b[0],b[1],b[2],b[3],0,b[4],1,b[6]])
out='// ITENS-INICIO (gerado por ferramentas/itens/itens.py — editar lá)\n// [id, nome, ícone, atributos, classes (0 = todas: qualquer classe compra qualquer item), receita (\'a|b\' = um dos dois), peso de preço, código da habilidade, crescimento por nível, limite do crescimento, item inicial]\n'
out+='const ITL='+js(rows)+';\n'
out+='const PSV='+js({b[0]:[b[7],b[8]] for b in BIG})+';\n'
out+='const IGRP='+js({b[0]:b[5] for b in BIG})+';\nconst LVH='+js(LVH)+';\n// ITENS-FIM\n'
open(sys.argv[1],'w').write(out)
json.dump({'iniciais':INI,'grandes':BIG,'basicos':BAS},open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
print('ok',len(rows),'itens')
