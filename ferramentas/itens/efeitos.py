# Efeitos visuais dos itens normais (1226j): cada item avançado e inicial tem o seu; os básicos dividem 11 miniefeitos.
# Uso: itens.py importa efeitos() e grava as tabelas NIF e NIE no index.html; python3 ferramentas/itens/efeitos.py põe os textos nos 5 idiomas.
# Linha: 'id forma peça cor gatilho n recarga k estado extras' + nome + frase (pt|en|es|ja|ru|zh)
#  gatilho: t tempo (com inimigo perto), h a cada n acertos, k ao matar, d ao levar golpe, c no crítico, e ao esquivar
#  k = parte do dano base da classe (os lendários ficam entre 2 e 6); estado: sl lento, st atordoa, bl sangra, bu queima, ic amaldiçoa, he cura, kb empurra, pu puxa
#  extras: s escala, n peças, r raio ou distância, a alcance do gatilho
T='''
egi orbita escudo 7ab8ff d 0 9 .45 kb s=.8,n=3
Escudos Girantes|Whirling Shields|Escudos Giratorios|回る盾|Кружащие щиты|旋转盾
três escudos giram em volta de você por 3 s|three shields circle you for 3 s|tres escudos giran a tu alrededor 3 s|3つの盾が3秒間周囲を回る|три щита кружат вокруг вас 3 с|三面盾牌环绕你3秒
cvi brota raiz 7ae05a t 0 10 .9 sl s=1,n=5,v=2.3,a=3.4
Raízes Vivas|Living Roots|Raíces Vivas|生きた根|Живые корни|活根
raízes brotam em volta de você|roots sprout around you|brotan raíces a tu alrededor|周囲に根が生える|вокруг вас прорастают корни|你周围长出树根
bsp brota espinho d0dcf0 d 0 8 1 bl s=.95,n=6,v=2,a=3.4
Espinheiro|Bramble|Zarzal|いばら|Терновник|荆棘丛
espinhos de aço saltam do chão em volta de você|steel thorns burst from the ground around you|espinas de acero brotan del suelo a tu alrededor|鋼のとげが周囲の地面から突き出す|стальные шипы вырываются из земли вокруг вас|钢刺从你周围的地面刺出
mju cai martelo ffd060 t 0 10 1.2 st s=1.15,a=9
Martelada|Hammer Fall|Martillazo|鉄槌|Удар молота|重锤
um martelo cai no inimigo mais perto|a hammer drops on the nearest enemy|un martillo cae sobre el enemigo más cercano|最も近い敵にハンマーが落ちる|молот падает на ближайшего врага|一柄战锤砸向最近的敌人
mfo gira machado ff5a3a h 10 6 .95 he s=.62,r=2.9
Talho Faminto|Hungry Cleave|Tajo Hambriento|飢えた一振り|Голодный взмах|饥饿横斩
um machado dá a volta em você|an axe sweeps around you|un hacha gira a tu alrededor|斧が周囲をなぎ払う|топор делает круг вокруг вас|一把斧头绕你横扫一圈
lca fenda fragmento d8a070 h 9 6 1.1 - s=1,n=6
Rachadura|Fissure|Grieta|地割れ|Трещина|地裂
pedras rasgam o chão em linha até o inimigo|rocks tear the ground in a line to the enemy|rocas rasgan el suelo en línea hasta el enemigo|岩が敵まで一直線に地面を裂く|камни вспарывают землю до врага|岩石沿直线撕裂地面直到敌人
gse rasgo garra ff9a4a h 8 5 1.1 bl s=.62
Garra Fantasma|Phantom Claw|Garra Fantasma|幻の爪|Призрачный коготь|幻爪
uma garra rasga o inimigo e quem está colado nele|a claw rips the enemy and those next to it|una garra rasga al enemigo y a los que están pegados|爪が敵とそのすぐ隣を引き裂く|коготь рвёт врага и тех, кто рядом с ним|利爪撕裂敌人及其身旁的敌人
cpr passa lobo 5ab0ff t 0 11 1.1 bl s=.8,r=11,a=10
Lobo Solitário|Lone Wolf|Lobo Solitario|一匹狼|Одинокий волк|独狼
um lobo espiritual corre pelo inimigo mais perto|a spirit wolf runs through the nearest enemy|un lobo espiritual atraviesa al enemigo más cercano|霊狼が最も近い敵を駆け抜ける|дух волка пробегает сквозь ближайшего врага|一只灵狼穿过最近的敌人
gdu passa espada bfe0ff h 8 5 1.1 - s=.5,r=8,l=1
Estocada|Lunge|Estocada|突き|Выпад|突刺
uma espada de luz atravessa a fila de inimigos|a sword of light pierces the line of enemies|una espada de luz atraviesa la fila de enemigos|光の剣が敵の列を貫く|меч света пронзает врагов по прямой|一把光剑贯穿一排敌人
fme passa palma ffd880 e 0 5 1.1 kb s=.6,r=7
Palma de Resposta|Answering Palm|Palma de Respuesta|返しの掌|Ответная ладонь|回应之掌
uma mão de energia sai à sua frente|a hand of energy shoots out in front of you|una mano de energía sale frente a ti|気の手が前方へ放たれる|ладонь энергии вылетает вперёд|一只能量之手向前推出
lda orbita espada 9ae8ff t 0 10 .4 - s=.42,n=2,a=4
Dança das Espadas|Sword Dance|Danza de Espadas|剣の舞|Танец мечей|剑舞
duas espadas dançam em volta de você por 3 s|two swords dance around you for 3 s|dos espadas bailan a tu alrededor 3 s|2本の剣が3秒間周囲を舞う|два меча кружат вокруг вас 3 с|两把剑在你身边飞舞3秒
pin cai punho d8c0a0 t 0 10 1.2 st s=1.1,a=8
Punho de Pedra|Stone Fist|Puño de Piedra|石の拳|Каменный кулак|石拳
um punho de pedra esmaga o inimigo mais perto|a stone fist crushes the nearest enemy|un puño de piedra aplasta al enemigo más cercano|石の拳が最も近い敵を叩き潰す|каменный кулак давит ближайшего врага|石拳砸碎最近的敌人
lso voa faca 9a6aff h 7 5 .4 - s=1.2,n=3,a=9
Três Facas|Three Knives|Tres Cuchillos|三本の刃|Три ножа|三把飞刀
três facas de sombra voam nos inimigos perto|three shadow knives fly at nearby enemies|tres cuchillos de sombra vuelan a los enemigos cercanos|影のナイフ3本が近くの敵へ飛ぶ|три теневых ножа летят в ближайших врагов|三把暗影飞刀飞向附近的敌人
pfa passa lua b8a8ff e 0 5 1.1 bl s=1.1,r=7
Corte Fantasma|Phantom Cut|Corte Fantasma|幻の斬撃|Призрачный разрез|幻影斩
uma meia-lua corta tudo à sua frente|a crescent slices everything in front of you|una media luna corta todo frente a ti|三日月の刃が前方を切り裂く|полумесяц рассекает всё перед вами|一道新月斩开前方的一切
crr cai guilhotina ff4a6a k 0 5 1.3 - s=.62,a=9,r=1.3
Próximo da Fila|Next in Line|El Siguiente|次の番|Следующий|下一个
uma lâmina cai no próximo inimigo|a blade drops on the next enemy|una hoja cae sobre el siguiente enemigo|次の敵に刃が落ちる|лезвие падает на следующего врага|铡刀落向下一个敌人
tne zona - 7ae040 k 0 7 1 sl r=2.2
Poça de Veneno|Venom Pool|Charco de Veneno|毒だまり|Лужа яда|毒池
o caído deixa uma poça de veneno por 3 s|the fallen enemy leaves a venom pool for 3 s|el caído deja un charco de veneno 3 s|倒れた敵が3秒間の毒だまりを残す|павший оставляет лужу яда на 3 с|倒下的敌人留下毒池3秒
ave voa flecha 7affc0 h 8 5 .33 - s=1,n=4,a=14
Revoada|Flight of Arrows|Bandada de Flechas|矢の群れ|Стая стрел|飞箭群
quatro flechas de vento perseguem os inimigos|four wind arrows chase enemies|cuatro flechas de viento persiguen a los enemigos|4本の風の矢が敵を追う|четыре стрелы ветра преследуют врагов|四支风箭追击敌人
ain passa flecha c8ff7a t 0 9 .75 - s=1.4,n=3,r=13,a=12
Leque de Flechas|Arrow Fan|Abanico de Flechas|扇の矢|Веер стрел|箭扇
três flechas atravessam tudo em leque|three arrows pierce everything in a fan|tres flechas atraviesan todo en abanico|3本の矢が扇状にすべてを貫く|три стрелы веером пронзают всё|三支箭呈扇形贯穿一切
lub cai flecha ffe27a t 0 9 1.3 - s=2.4,a=18,r=1.3,w=1
Tiro das Alturas|Shot from Above|Tiro desde lo Alto|天からの一射|Выстрел с небес|高空射击
uma flecha gigante cai no inimigo mais longe|a giant arrow drops on the farthest enemy|una flecha gigante cae sobre el enemigo más lejano|巨大な矢が最も遠い敵に落ちる|гигантская стрела падает на самого дальнего врага|巨箭落向最远的敌人
bst joga granada ff9a4a h 9 6 1.1 - s=.9,r=2,a=12
Virote Explosivo|Explosive Bolt|Virote Explosivo|炸裂弾|Взрывной болт|爆裂弹
um explosivo voa até o inimigo e estoura|an explosive flies to the enemy and bursts|un explosivo vuela hasta el enemigo y estalla|爆薬が敵へ飛んで爆発する|заряд летит во врага и взрывается|爆弹飞向敌人并炸开
cca cai meteoro ffa040 t 0 11 1.3 bu s=.62,a=14,r=2.1
Cometa Menor|Lesser Comet|Cometa Menor|小さな彗星|Малая комета|小彗星
um cometa pequeno cai no inimigo mais perto|a small comet falls on the nearest enemy|un cometa pequeño cae sobre el enemigo más cercano|小さな彗星が最も近い敵に落ちる|малая комета падает на ближайшего врага|小彗星落向最近的敌人
gec voa pagina c8a0ff h 6 5 .28 - s=1,n=5,a=12
Páginas Soltas|Loose Pages|Páginas Sueltas|舞う頁|Вырванные страницы|散落书页
cinco páginas cortantes voam nos inimigos|five razor pages fly at enemies|cinco páginas cortantes vuelan a los enemigos|5枚の鋭い頁が敵へ飛ぶ|пять острых страниц летят во врагов|五张锋利书页飞向敌人
rar gira ponteiro ffe08a t 0 10 .9 sl s=1.35,r=3.1,a=3.3
Ponteiro das Horas|Hour Hand|Manecilla de las Horas|時の針|Часовая стрелка|时针
um ponteiro de relógio varre em volta de você|a clock hand sweeps around you|una manecilla de reloj barre a tu alrededor|時計の針が周囲をなぎ払う|стрелка часов проходит круг вокруг вас|一根时针绕你横扫
cin anel fogo ff7a2a t 0 10 .9 bu r=3.2,a=3.4
Coroa de Fogo|Crown of Fire|Corona de Fuego|炎の冠|Огненная корона|火焰之冠
um anel de fogo se abre em volta de você|a ring of fire opens around you|un anillo de fuego se abre a tu alrededor|炎の輪が周囲に広がる|огненное кольцо раскрывается вокруг вас|一圈火焰在你周围展开
cle voa caveira 70ffb0 t 0 10 .6 - s=.42,n=2,a=13
Duas Caveiras|Two Skulls|Dos Calaveras|二つの髑髏|Два черепа|双骷髅
duas caveiras espirituais mordem os inimigos|two spirit skulls bite enemies|dos calaveras espirituales muerden a los enemigos|2つの霊の髑髏が敵に噛みつく|два призрачных черепа кусают врагов|两个幽灵骷髅撕咬敌人
fms cai bigorna ffb060 t 0 11 1.3 st s=1.15,a=9
Bigorna|Anvil|Yunque|金床|Наковальня|铁砧
uma bigorna despenca no inimigo mais perto|an anvil plummets onto the nearest enemy|un yunque se desploma sobre el enemigo más cercano|金床が最も近い敵に落下する|наковальня рушится на ближайшего врага|铁砧砸向最近的敌人
gal corrente elo 9affd0 t 0 10 .55 sl s=1,n=3,a=8
Correntes da Alma|Soul Chains|Cadenas del Alma|魂の鎖|Цепи душ|灵魂锁链
correntes de alma prendem até 3 inimigos|soul chains catch up to 3 enemies|cadenas de alma atrapan hasta a 3 enemigos|魂の鎖が最大3体を捕らえる|цепи душ хватают до 3 врагов|灵魂锁链缠住最多3个敌人
erg salta engrenagem ffc84a t 0 9 .55 - s=.8,n=3,a=11
Ricochete Dourado|Golden Ricochet|Rebote Dorado|黄金の跳弾|Золотой рикошет|黄金弹跳
uma engrenagem quica em até 3 inimigos|a gear bounces between up to 3 enemies|un engranaje rebota en hasta 3 enemigos|歯車が最大3体の敵を跳ね回る|шестерня отскакивает между 3 врагами|齿轮在最多3个敌人间弹跳
eva orbita engrenagem e0a050 t 0 10 .4 - s=.9,n=2,a=4
Engrenagens em Órbita|Orbiting Gears|Engranajes en Órbita|周回する歯車|Шестерни на орбите|环绕齿轮
duas engrenagens giram em volta de você por 3 s|two gears spin around you for 3 s|dos engranajes giran a tu alrededor 3 s|2つの歯車が3秒間周囲を回る|две шестерни кружат вокруг вас 3 с|两个齿轮环绕你旋转3秒
cma onda - 5ac8ff t 0 10 .6 he r=4,a=5
Maré|Tide|Marea|潮|Прилив|潮汐
uma onda de água se espalha a partir de você|a wave of water spreads out from you|una ola de agua se extiende desde ti|あなたから水の波が広がる|волна воды расходится от вас|水浪从你身边扩散
tan planta totem 7ff0ff t 0 11 .4 sl s=1,r=3.6,a=6
Totem de Guarda|Guard Totem|Tótem Guardián|守りのトーテム|Сторожевой тотем|守护图腾
um totem nasce ao seu lado e solta 3 pulsos|a totem rises beside you and sends 3 pulses|un tótem nace a tu lado y suelta 3 pulsos|そばにトーテムが現れ3回波動を放つ|рядом вырастает тотем и даёт 3 импульса|身旁升起图腾并释放3次脉冲
mau luz - ffe890 t 0 10 1 he r=1.8,a=11
Raio de Aurora|Dawn Ray|Rayo de Aurora|暁の光|Луч зари|曙光之柱
um raio de luz desce no inimigo mais perto|a ray of light descends on the nearest enemy|un rayo de luz desciende sobre el enemigo más cercano|光の柱が最も近い敵に降りる|луч света падает на ближайшего врага|一道光柱降在最近的敌人身上
egu planta estandarte ff6a4a t 0 11 .4 kb s=1,r=3.8,a=6
Bandeira Cravada|Planted Banner|Bandera Clavada|打ち込む軍旗|Водружённое знамя|插旗
um estandarte crava no chão e solta 3 ondas|a banner stabs into the ground and sends 3 waves|un estandarte se clava en el suelo y suelta 3 ondas|軍旗が地面に刺さり3回衝撃波を放つ|знамя вонзается в землю и даёт 3 волны|战旗插入地面并释放3道冲击波
ein voa engrenagem ffd890 t 0 9 .42 - s=.62,n=3,a=12
Peças Soltas|Loose Parts|Piezas Sueltas|飛び出す部品|Летящие детали|飞散零件
três engrenagens voam nos inimigos perto|three gears fly at nearby enemies|tres engranajes vuelan a los enemigos cercanos|3つの歯車が近くの敵へ飛ぶ|три шестерни летят в ближайших врагов|三个齿轮飞向附近的敌人
rco corrente elo c8d0dc t 0 11 .6 st s=1.1,n=2,a=9
Puxão de Corrente|Chain Snag|Tirón de Cadena|鎖の捕縛|Рывок цепи|铁链束缚
correntes de ferro agarram até 2 inimigos|iron chains grab up to 2 enemies|cadenas de hierro agarran hasta a 2 enemigos|鉄の鎖が最大2体をつかむ|железные цепи хватают до 2 врагов|铁链抓住最多2个敌人
pne joga granada ffb050 t 0 10 1.2 bu s=1.05,r=2.3,a=12
Bomba de Bolso|Pocket Bomb|Bomba de Bolsillo|懐の爆弾|Карманная бомба|口袋炸弹
uma bomba é arremessada no inimigo mais perto|a bomb is tossed at the nearest enemy|una bomba es lanzada al enemigo más cercano|最も近い敵に爆弾が投げられる|бомба летит в ближайшего врага|向最近的敌人投掷炸弹
ima planta ima ff7a6a t 0 11 .3 pu s=1,r=4.4,a=6
Ímã Cravado|Planted Magnet|Imán Clavado|据え置き磁石|Вкопанный магнит|落地磁铁
um ímã nasce ao seu lado e puxa os inimigos 3 vezes|a magnet rises beside you and pulls enemies 3 times|un imán nace a tu lado y atrae a los enemigos 3 veces|そばに磁石が現れ敵を3回引き寄せる|рядом встаёт магнит и трижды притягивает врагов|身旁立起磁铁，吸引敌人3次
lgl brota gelo 9ae0ff h 8 5 1 sl s=1,n=1
Estaca de Gelo|Ice Spike|Estaca de Hielo|氷の杭|Ледяной кол|冰锥
estacas de gelo saltam embaixo do inimigo|ice spikes burst under the enemy|estacas de hielo brotan bajo el enemigo|敵の足元から氷の杭が突き出す|ледяные колья бьют из-под врага|冰锥从敌人脚下刺出
cge voa cristal 8ad8ff h 7 5 .4 sl s=1.1,n=3,a=12
Lascas de Cristal|Crystal Shards|Esquirlas de Cristal|氷晶の破片|Осколки кристалла|冰晶碎片
três cristais de gelo voam nos inimigos perto|three ice crystals fly at nearby enemies|tres cristales de hielo vuelan a los enemigos cercanos|3つの氷晶が近くの敵へ飛ぶ|три ледяных кристалла летят в ближайших врагов|三块冰晶飞向附近的敌人
gte brota gelo c8f4ff e 0 5 .9 sl s=.75,n=5,v=2
Pegada de Gelo|Frozen Footprint|Huella Helada|氷の足跡|Ледяной след|冰霜足迹
gelo brota em volta de onde você esquivou|ice sprouts around the spot you dodged from|brota hielo alrededor de donde esquivaste|回避した場所の周囲に氷が生える|лёд вырастает там, где вы увернулись|你闪避处周围长出冰锥
pca morde presa ff4a5a h 8 5 1.1 he s=1
Mordida Carmesim|Crimson Bite|Mordida Carmesí|深紅の噛みつき|Багровый укус|猩红撕咬
uma boca de presas morde o inimigo|a fanged maw bites the enemy|unas fauces con colmillos muerden al enemigo|牙の口が敵に噛みつく|клыкастая пасть кусает врага|獠牙巨口咬住敌人
msg volta machado ff6a5a t 0 9 .7 bl s=.42,r=8,a=9
Machado que Volta|Returning Axe|Hacha que Vuelve|戻る斧|Топор-бумеранг|回旋斧
um machado voa e volta para a sua mão|an axe flies out and returns to your hand|un hacha vuela y regresa a tu mano|斧が飛んで手元に戻る|топор летит и возвращается в руку|斧头飞出后回到你手中
csa suga gota ff4060 t 0 10 .5 he s=1.3,n=4,a=8
Sede do Cálice|Thirst of the Chalice|Sed del Cáliz|杯の渇き|Жажда кубка|圣杯之渴
o sangue de até 4 inimigos voa até você|the blood of up to 4 enemies flies to you|la sangre de hasta 4 enemigos vuela hacia ti|最大4体の敵の血があなたへ飛ぶ|кровь до 4 врагов летит к вам|最多4个敌人的鲜血飞向你
ofa voa falcao a8d0ff c 0 6 1.1 - s=1,n=1,a=16
Rasante|Swoop|Vuelo Rasante|急降下|Пике|俯冲
um falcão mergulha no inimigo|a falcon dives at the enemy|un halcón se lanza sobre el enemigo|鷹が敵に急降下する|сокол пикирует на врага|猎鹰俯冲敌人
ore voa orbe 9a8aff c 0 6 .6 - s=.8,n=2,a=14
Orbes Gêmeos|Twin Orbs|Orbes Gemelos|双子のオーブ|Сферы-близнецы|双生法球
dois orbes voam nos inimigos perto|two orbs fly at nearby enemies|dos orbes vuelan a los enemigos cercanos|2つのオーブが近くの敵へ飛ぶ|две сферы летят в ближайших врагов|两颗法球飞向附近的敌人
mfr salta moeda ffd84a c 0 6 .45 - s=1.2,n=4,a=12
Moeda no Ar|Coin Toss|Moneda al Aire|跳ねるコイン|Летящая монета|弹跳金币
uma moeda quica em até 4 inimigos|a coin bounces between up to 4 enemies|una moneda rebota en hasta 4 enemigos|コインが最大4体の敵を跳ね回る|монета отскакивает между 4 врагами|金币在最多4个敌人间弹跳
cti cai pe e0c8a0 t 0 12 1.5 st s=1.3,a=9,r=2.2
Pisada do Titã|Titan's Step|Pisada del Titán|巨人の踏みつけ|Шаг титана|泰坦践踏
um pé de pedra pisa no inimigo mais perto|a stone foot stomps the nearest enemy|un pie de piedra pisa al enemigo más cercano|石の足が最も近い敵を踏みつける|каменная нога топчет ближайшего врага|石脚踩踏最近的敌人
gvi morde capa d8a0ff t 0 9 1.2 - s=1,a=11
Livro que Morde|Biting Book|Libro que Muerde|噛みつく本|Кусачая книга|咬人的书
um livro cheio de dentes morde o inimigo mais perto|a book full of teeth bites the nearest enemy|un libro lleno de dientes muerde al enemigo más cercano|歯の生えた本が最も近い敵に噛みつく|зубастая книга кусает ближайшего врага|长满牙齿的书咬住最近的敌人
cmo brota mao 9affc0 k 0 7 1 st s=.85,n=1,a=9
Mão do Além|Hand from Beyond|Mano del Más Allá|冥府の手|Рука с того света|彼岸之手
uma mão de ossos agarra o próximo inimigo|a bone hand grabs the next enemy|una mano de huesos agarra al siguiente enemigo|骨の手が次の敵をつかむ|костяная рука хватает следующего врага|骨手抓住下一个敌人
bre raio - bfe8ff e 0 4 .7 - n=3,a=8
Faísca nos Pés|Sparking Steps|Chispa en los Pies|足元の火花|Искры под ногами|脚下电光
raios saltam para até 3 inimigos|lightning jumps to up to 3 enemies|rayos saltan a hasta 3 enemigos|稲妻が最大3体へ走る|молнии бьют до 3 врагов|闪电跳向最多3个敌人
sti cai sino ffd890 k 0 8 1 sl s=.6,a=10,r=2
Badalada Curta|Short Toll|Campanada Corta|短い鐘|Короткий звон|短促钟声
um sino pequeno cai no próximo inimigo|a small bell drops on the next enemy|una campana pequeña cae sobre el siguiente enemigo|小さな鐘が次の敵に落ちる|малый колокол падает на следующего врага|小钟落向下一个敌人
qml passa lanca ffe0b0 h 8 5 1.3 - s=1.1,r=12
Lança Arremessada|Hurled Spear|Lanza Arrojada|投げ槍|Брошенное копьё|投掷长矛
uma lança atravessa tudo no caminho|a spear pierces everything in its path|una lanza atraviesa todo a su paso|槍が進路上のすべてを貫く|копьё пронзает всё на пути|长矛贯穿路径上的一切
pfo luz - ff8a3a t 0 10 1.1 bu r=1.6,a=12
Feixe Derretido|Molten Beam|Haz Fundido|溶鉄の光線|Расплавленный луч|熔火光束
um feixe de metal quente desce no inimigo mais perto|a beam of hot metal descends on the nearest enemy|un haz de metal caliente desciende sobre el enemigo más cercano|灼熱の光線が最も近い敵に降りる|луч раскалённого металла бьёт ближайшего врага|炽热金属光束降在最近的敌人身上
apr voa nota 9ac0ff h 6 5 .42 - s=1.1,n=3,a=13
Três Notas|Three Notes|Tres Notas|三つの音|Три ноты|三个音符
três notas musicais voam nos inimigos|three musical notes fly at enemies|tres notas musicales vuelan a los enemigos|3つの音符が敵へ飛ぶ|три ноты летят во врагов|三个音符飞向敌人
esg fenda fragmento e0b870 e 0 6 1.1 kb s=.8,n=5
Coice|Kickback|Coz|蹴り返し|Отдача копыта|蹄击
o chão se abre em linha à sua frente|the ground splits in a line in front of you|el suelo se abre en línea frente a ti|前方の地面が一直線に割れる|земля раскалывается перед вами|前方地面沿直线裂开
fes volta faca ffb0a0 h 8 5 .6 bl s=1.6,r=8,a=10
Faca que Volta|Returning Knife|Cuchillo que Vuelve|戻るナイフ|Нож-бумеранг|回旋刀
uma faca vai, corta e volta|a knife goes out, cuts and comes back|un cuchillo va, corta y vuelve|ナイフが飛び、斬って戻る|нож летит, режет и возвращается|飞刀飞出切割后返回
cpg joga frasco 9aff6a t 0 10 .9 sl s=1.1,r=2.2,a=12,z=1
Frasco Quebrado|Broken Flask|Frasco Roto|割れる瓶|Разбитая склянка|破碎药瓶
um frasco quebra no inimigo e deixa veneno por 3 s|a flask breaks on the enemy and leaves poison for 3 s|un frasco se rompe en el enemigo y deja veneno 3 s|瓶が敵に当たって割れ3秒間毒を残す|склянка разбивается о врага и оставляет яд на 3 с|药瓶在敌人身上破碎并留下毒液3秒
pbr anel fogo ff5a2a d 0 9 1 bu r=3,a=3.4
Baforada|Fire Burst|Bocanada|火の息吹|Вспышка жара|烈焰喷发
o peitoral solta um anel de fogo|the breastplate lets out a ring of fire|el peto suelta un anillo de fuego|胸当てが炎の輪を放つ|нагрудник выпускает кольцо огня|胸甲喷出一圈火焰
ber salta escudo a8c8ff d 0 8 .55 st s=.7,n=3,a=9
Escudo Arremessado|Thrown Shield|Escudo Lanzado|投げる盾|Брошенный щит|投掷盾牌
o broquel quica em até 3 inimigos|the buckler bounces between up to 3 enemies|el broquel rebota en hasta 3 enemigos|小盾が最大3体の敵を跳ね回る|баклер отскакивает между 3 врагами|小圆盾在最多3个敌人间弹跳
rsv onda - ffb0d8 d 0 12 .6 he r=3.6,a=5,h=3
Sopro de Vida|Breath of Life|Soplo de Vida|命の息吹|Дыхание жизни|生命气息
uma onda de vida sai do relicário|a wave of life flows from the reliquary|una onda de vida sale del relicario|聖遺物箱から命の波が広がる|волна жизни исходит из реликвария|圣物匣散发出生命波动
ees voa caco c8f0ff d 0 7 .33 - s=1.5,n=4,a=9
Cacos de Espelho|Mirror Shards|Fragmentos de Espejo|鏡の破片|Осколки зеркала|镜片
quatro cacos voam nos inimigos perto|four shards fly at nearby enemies|cuatro fragmentos vuelan a los enemigos cercanos|4つの破片が近くの敵へ飛ぶ|четыре осколка летят в ближайших врагов|四块碎片飞向附近的敌人
mka planta mascara c080ff t 0 11 .4 ic s=1.3,r=3.8,a=6,f=1
Mau-olhado|Evil Eye|Mal de Ojo|邪眼|Дурной глаз|邪眼
uma máscara flutua ao seu lado e solta 3 pulsos|a mask floats beside you and sends 3 pulses|una máscara flota a tu lado y suelta 3 pulsos|仮面がそばに浮かび3回波動を放つ|рядом парит маска и даёт 3 импульса|面具在你身旁漂浮并释放3次脉冲
fic gira lua ff7ab0 h 10 5 .9 - s=1,r=2.7
Laço Cortante|Cutting Ribbon|Lazo Cortante|斬るリボン|Режущая лента|利刃缎带
uma lâmina de fita dá a volta em você|a ribbon blade sweeps around you|una hoja de cinta gira a tu alrededor|リボンの刃が周囲をなぎ払う|лезвие-лента делает круг вокруг вас|缎带之刃绕你一圈
alg chuva moeda ffd84a t 0 10 1.1 - s=1.1,n=14,a=12,r=2.1
Chuva de Moedas|Coin Rain|Lluvia de Monedas|コインの雨|Дождь монет|金币雨
moedas pesadas chovem no inimigo mais perto|heavy coins rain on the nearest enemy|monedas pesadas llueven sobre el enemigo más cercano|重いコインが最も近い敵に降り注ぐ|тяжёлые монеты сыплются на ближайшего врага|沉重的金币砸向最近的敌人
ctr passa caveira ffd0a0 k 0 6 1 - s=.5,r=10,a=11
Troféu Furioso|Furious Trophy|Trofeo Furioso|怒れる戦利品|Яростный трофей|狂怒战利品
um crânio dispara contra o próximo inimigo|a skull charges at the next enemy|un cráneo se lanza contra el siguiente enemigo|頭蓋骨が次の敵へ突進する|череп бросается на следующего врага|头骨冲向下一个敌人
uec volta caveira 9ff0ff t 0 10 .6 - s=.48,r=9,a=10
Alma Penada|Restless Soul|Alma en Pena|さまよう魂|Неупокоенная душа|游荡亡魂
uma alma vai até o inimigo e volta|a soul goes to the enemy and comes back|un alma va hasta el enemigo y vuelve|魂が敵まで飛んで戻る|душа летит к врагу и возвращается|亡魂飞向敌人后返回
ett voa estrela b8d8ff c 0 5 .42 - s=1,n=3,a=13
Estrelas Cortantes|Razor Stars|Estrellas Cortantes|刃の星|Режущие звёзды|利刃之星
três estrelas de metal voam nos inimigos|three metal stars fly at enemies|tres estrellas de metal vuelan a los enemigos|3つの金属の星が敵へ飛ぶ|три металлические звезды летят во врагов|三颗金属星飞向敌人
icv brota raiz 9ae070 t 0 9 .55 sl s=.75,n=1,a=7
Broto de Carvalho|Oak Sprout|Brote de Roble|樫の芽|Росток дуба|橡树嫩芽
uma raiz brota embaixo do inimigo mais perto|a root sprouts under the nearest enemy|una raíz brota bajo el enemigo más cercano|最も近い敵の足元に根が生える|корень прорастает под ближайшим врагом|树根从最近的敌人脚下长出
ils passa lua ff8a7a h 7 6 .5 - s=.75,r=5
Corte Sedento|Thirsty Cut|Corte Sediento|渇いた一閃|Жадный разрез|嗜血斩
uma meia-lua vermelha sai à sua frente|a red crescent shoots out in front of you|una media luna roja sale frente a ti|赤い三日月が前方へ放たれる|красный полумесяц летит вперёд|红色新月向前飞出
ifa voa orbe b080ff t 0 8 .5 - s=.62,n=1,a=12
Orbe de Aprendiz|Apprentice Orb|Orbe de Aprendiz|見習いのオーブ|Сфера ученика|学徒法球
um orbe voa no inimigo mais perto|an orb flies at the nearest enemy|un orbe vuela al enemigo más cercano|オーブが最も近い敵へ飛ぶ|сфера летит в ближайшего врага|法球飞向最近的敌人
imc voa flecha ffe08a t 0 8 .5 - s=1,n=1,a=14
Flecha Fiel|Faithful Arrow|Flecha Fiel|忠実な矢|Верная стрела|忠诚之箭
uma flecha persegue o inimigo mais perto|an arrow chases the nearest enemy|una flecha persigue al enemigo más cercano|矢が最も近い敵を追う|стрела преследует ближайшего врага|一支箭追击最近的敌人
iae voa conta ffb060 t 0 8 .28 - s=1.3,n=2,a=12
Contas do Elo|Bond Beads|Cuentas del Vínculo|絆の珠|Бусины связи|羁绊之珠
duas contas em brasa voam nos inimigos|two glowing beads fly at enemies|dos cuentas en brasa vuelan a los enemigos|2つの赤熱した珠が敵へ飛ぶ|две раскалённые бусины летят во врагов|两颗炽热珠子飞向敌人
irp onda - a0f090 t 0 10 .3 he r=2.8,a=4
Flor da Primavera|Spring Bloom|Flor de Primavera|春の花|Весенний цветок|春之花
uma onda verde se espalha a partir de você|a green wave spreads out from you|una onda verde se extiende desde ti|あなたから緑の波が広がる|зелёная волна расходится от вас|绿色波纹从你身边扩散
iar gira ponteiro ffd890 t 0 10 .45 sl s=.95,r=2.2,a=2.5
Volta do Ponteiro|Hand's Turn|Vuelta de la Aguja|針の一周|Оборот стрелки|指针一圈
um ponteiro pequeno varre em volta de você|a small clock hand sweeps around you|una manecilla pequeña barre a tu alrededor|小さな針が周囲をなぎ払う|маленькая стрелка проходит круг вокруг вас|小指针绕你横扫
iba passa lua c8f4e0 e 0 5 .5 kb s=.75,r=5
Lufada|Gust|Ráfaga|突風|Порыв|疾风
um corte de vento sai à sua frente|a cut of wind shoots out in front of you|un corte de viento sale frente a ti|風の刃が前方へ放たれる|порыв ветра летит вперёд|风刃向前飞出
'''
M='''
_c passa lua e0ecff h 8 8 .35 - s=.6,r=4
Talho Leve|Light Cut|Corte Leve|軽い斬撃|Лёгкий разрез|轻斩
um corte curto sai à sua frente|a short slash shoots out in front of you|un corte corto sale frente a ti|短い斬撃が前方へ放たれる|короткий взмах летит вперёд|短促斩击向前飞出
_m voa orbe a890ff t 0 9 .35 - s=.45,n=1,a=10
Centelha|Spark|Centella|火花|Искра|火花
uma centelha voa no inimigo mais perto|a spark flies at the nearest enemy|una centella vuela al enemigo más cercano|火花が最も近い敵へ飛ぶ|искра летит в ближайшего врага|火花飞向最近的敌人
_v brota espinho c0cad8 d 0 8 .4 - s=.6,n=1,a=5
Espinho|Thorn|Espina|とげ|Шип|尖刺
um espinho salta do chão em quem está perto|a thorn bursts from the ground under whoever is near|una espina brota del suelo bajo quien esté cerca|近くの敵の足元からとげが突き出す|шип бьёт из земли под тем, кто рядом|尖刺从附近敌人脚下刺出
_s suga gota ff5a70 h 8 8 .25 he s=1,n=1,a=6
Gole|Sip|Sorbo|ひと口|Глоток|啜饮
uma gota de sangue voa do inimigo até você|a drop of blood flies from the enemy to you|una gota de sangre vuela del enemigo a ti|敵の血のしずくがあなたへ飛ぶ|капля крови летит от врага к вам|一滴血从敌人飞向你
_p onda - d8f0ff e 0 6 .25 kb r=2.4,a=4
Brisa|Breeze|Brisa|そよ風|Ветерок|微风
um sopro de vento empurra quem está perto|a puff of wind pushes whoever is near|un soplo de viento empuja a quien esté cerca|風が近くの敵を押し返す|порыв ветра толкает тех, кто рядом|微风推开附近的敌人
_b onda - 90e8a0 t 0 12 .2 he r=2.4,a=5
Alívio|Relief|Alivio|癒やし|Облегчение|舒缓
um sopro verde sai de você|a green breath flows from you|un soplo verde sale de ti|緑の息吹があふれる|зелёное дыхание исходит от вас|绿色气息从你身上散出
_e voa engrenagem e8b860 t 0 9 .35 - s=.45,n=1,a=10
Porca Solta|Loose Nut|Tuerca Suelta|外れたナット|Слетевшая гайка|松脱螺母
uma engrenagem pequena voa no inimigo mais perto|a small gear flies at the nearest enemy|un engranaje pequeño vuela al enemigo más cercano|小さな歯車が最も近い敵へ飛ぶ|маленькая шестерня летит в ближайшего врага|小齿轮飞向最近的敌人
_d joga granada ffa050 t 0 11 .5 - s=.6,r=1.5,a=10
Estalinho|Firecracker|Petardo|かんしゃく玉|Петарда|小爆竹
uma bombinha estoura no inimigo mais perto|a small bomb pops on the nearest enemy|una bombita estalla en el enemigo más cercano|小さな爆弾が最も近い敵で弾ける|маленькая бомба лопается на ближайшем враге|小炸弹在最近的敌人身上爆开
_g voa moeda ffd84a t 0 9 .35 - s=.9,n=1,a=10
Troco|Loose Change|Cambio|小銭|Сдача|零钱
uma moeda voa no inimigo mais perto|a coin flies at the nearest enemy|una moneda vuela al enemigo más cercano|コインが最も近い敵へ飛ぶ|монета летит в ближайшего врага|金币飞向最近的敌人
_a voa caveira 80ffc0 t 0 10 .4 - s=.28,n=1,a=10
Sussurro|Whisper|Susurro|ささやき|Шёпот|低语
uma caveira pequena morde o inimigo mais perto|a small skull bites the nearest enemy|una calavera pequeña muerde al enemigo más cercano|小さな髑髏が最も近い敵に噛みつく|маленький череп кусает ближайшего врага|小骷髅咬住最近的敌人
_f voa flecha d8e8a0 t 0 9 .35 - s=.8,n=1,a=12
Flecha Perdida|Stray Arrow|Flecha Perdida|流れ矢|Шальная стрела|流矢
uma flecha voa no inimigo mais perto|an arrow flies at the nearest enemy|una flecha vuela al enemigo más cercano|矢が最も近い敵へ飛ぶ|стрела летит в ближайшего врага|一支箭飞向最近的敌人
'''
MINI={'_c':'lam luv fit adp fio amo','_m':'var gem pri sab','_v':'cri car bro cot elm','_s':'pre dar','_p':'bot pen','_b':'erv tal ins','_e':'eng chv ptr nuc','_d':'din','_g':'moe','_a':'cra','_f':'fle'}
# pedaços do texto da loja (gatilho, recarga e estado)
FR='''com inimigo perto, a cada # s|with an enemy nearby, every # s|con un enemigo cerca, cada # s|敵が近くにいると#秒ごとに|когда враг рядом, каждые # с|附近有敌人时每#秒
a cada # acertos|every # hits|cada # aciertos|#回命中ごとに|каждые # попаданий|每命中#次
ao matar|on kill|al matar|敵を倒すと|при убийстве|击杀时
ao levar um golpe|when you are hit|al recibir un golpe|攻撃を受けると|при получении удара|受到攻击时
em acerto crítico|on a critical hit|en golpe crítico|クリティカル時|при критическом ударе|暴击时
ao esquivar|on dodge|al esquivar|回避すると|при уклонении|闪避时
(recarga # s)|(cooldown # s)|(recarga # s)|（クールダウン#秒）|(перезарядка # с)|（冷却#秒）
deixa lento|slows|ralentiza|鈍足にする|замедляет|减速
atordoa|stuns|aturde|気絶させる|оглушает|眩晕
faz sangrar|causes bleeding|causa sangrado|出血させる|вызывает кровотечение|造成流血
queima|burns|quema|燃やす|поджигает|灼烧
amaldiçoa|curses|maldice|呪う|проклинает|诅咒
cura você|heals you|te cura|あなたを回復|лечит вас|治疗你
empurra|knocks back|empuja|押し飛ばす|отталкивает|击退
puxa|pulls|atrae|引き寄せる|притягивает|拉拽'''
LING=('en','es','ja','ru','zh')
def le(txt):
    L=[l for l in txt.strip().split('\n')];O=[]
    for i in range(0,len(L),3):
        a=L[i].split();n=L[i+1].split('|');d=L[i+2].split('|');assert len(a)==10 and len(n)==6 and len(d)==6,L[i:i+3]
        x={k:float(v) for k,v in (q.split('=') for q in a[9].split(','))};O.append((a,x,n,d))
    return O
def efeitos():
    """NIF[código]=[forma,peça,cor,gatilho,n,recarga,dano,estado,extras,nome,frase] e NIE[item]=código"""
    num=lambda v:int(v) if v==int(v) else v;F={};N={}
    for a,x,n,d in le(T)+le(M):F[a[0]]=[a[1],a[2] if a[2]!='-' else '',int(a[3],16),a[4],int(a[5]),num(float(a[6])),float(a[7]),a[8] if a[8]!='-' else '',{k:num(v) for k,v in x.items()},n[0],d[0]]
    for a,*_ in le(T):N[a[0]]=a[0]
    for k,l in MINI.items():
        for i in l.split():N[i]=k
    return F,N
def textos():
    for a,x,n,d in le(T)+le(M):yield n;yield d
    for l in FR.split('\n'):yield l.split('|')
def poe(linhas):
    """põe no fim do dicionário 't' de cada idioma o que ainda não existe (troca de texto, sem reescrever o arquivo)"""
    import json,os
    R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    for i,l in enumerate(LING):
        f=os.path.join(R,'idiomas',l+'.json');s=open(f,encoding='utf-8').read();t=json.loads(s)['t'];add={}
        for q in linhas:
            assert len(q)==6,q
            if q[0] not in t and q[0] not in add:add[q[0]]=q[i+1]
        if not add:print(l,'nada novo');continue
        s=s.replace('"t":{','"t":{'+json.dumps(add,ensure_ascii=False,separators=(',',':'))[1:-1]+',',1);json.loads(s);open(f,'w',encoding='utf-8').write(s);print(l,'+',len(add))
if __name__=='__main__':poe(list(textos()))
