# Traduções das habilidades do nível 100 (AWT3) e do aprimoramento sem limite. Uso: python3 ferramentas/itens/nivel100.py
# Cada linha: pt|en|es|ja|ru|zh. A descrição de cada habilidade vai para o dicionário já com a frase final (FIM), igual ao jogo monta.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from efeitos import poe
FIM=' Dispara sozinha a cada 50 s, com 4 inimigos ou um chefe por perto.| Triggers on its own every 50 s, with 4 enemies or a boss nearby.| Se activa sola cada 50 s, con 4 enemigos o un jefe cerca.|敵4体かボスが近くにいると、50秒ごとに自動で発動。| Срабатывает сама каждые 50 с, если рядом 4 врага или босс.|附近有4个敌人或首领时，每50秒自动发动。'.split('|')
H='''Cidadela|Citadel|Ciudadela|シタデル|Цитадель|堡垒
Oito escudos gigantes giram em volta de você por 8 s: barram projéteis, batem em quem chega perto e no fim disparam para todos os lados.|Eight giant shields spin around you for 8 s: they block projectiles, hit anyone who gets close and finally shoot out in all directions.|Ocho escudos gigantes giran a tu alrededor durante 8 s: bloquean proyectiles, golpean a quien se acerca y al final salen disparados en todas direcciones.|8枚の巨大な盾が8秒間あなたの周りを回る。飛び道具を防ぎ、近づく敵を打ち、最後に四方へ飛び出す。|Восемь огромных щитов вращаются вокруг вас 8 с: блокируют снаряды, бьют всех, кто подойдёт, и в конце разлетаются во все стороны.|八面巨盾环绕你8秒：挡住飞射物，击打靠近的敌人，最后向四面八方射出。
Dez Espadas|Ten Swords|Diez Espadas|十の剣|Десять мечей|十剑
Dez espadas de luz caem uma atrás da outra nos inimigos perto; você não toma dano enquanto isso.|Ten swords of light fall one after another on nearby enemies; you take no damage meanwhile.|Diez espadas de luz caen una tras otra sobre los enemigos cercanos; mientras tanto no recibes daño.|10本の光の剣が近くの敵に次々と落ちる。その間はダメージを受けない。|Десять мечей света один за другим падают на врагов рядом; в это время вы не получаете урона.|十把光剑接连落在附近敌人身上；期间你不会受到伤害。
Machado do Fim do Mundo|World's End Axe|Hacha del Fin del Mundo|終末の斧|Топор конца света|末日巨斧
Um machado colossal dá três voltas cada vez maiores, faz sangrar e cura você a cada inimigo cortado.|A colossal axe makes three ever wider spins, causes bleeding and heals you for each enemy cut.|Un hacha colosal da tres giros cada vez más amplios, causa sangrado y te cura por cada enemigo cortado.|巨大な斧が広がりながら3回転し、出血させ、敵を斬るたびにあなたを回復する。|Огромный топор делает три всё более широких круга, вызывает кровотечение и лечит вас за каждого задетого врага.|巨斧旋转三圈，范围越来越大，造成流血，每砍中一个敌人就治疗你。
Céu de Flechas|Sky of Arrows|Cielo de Flechas|矢の空|Небо из стрел|箭雨苍穹
Por 4 s chovem flechas em tudo a até 11 m de você.|For 4 s arrows rain on everything within 11 m of you.|Durante 4 s llueven flechas sobre todo a menos de 11 m de ti.|4秒間、周囲11mのすべてに矢の雨が降る。|4 с стрелы сыплются на всё в пределах 11 м от вас.|4秒内箭雨落在你周围11米的一切之上。
Estouro da Matilha|Pack Stampede|Estampida de la Manada|群れの暴走|Натиск стаи|狼群奔袭
Dez lobos espirituais atropelam o campo inteiro e deixam todos sangrando.|Ten spirit wolves trample the whole field and leave everyone bleeding.|Diez lobos espirituales arrollan todo el campo y dejan a todos sangrando.|10匹の霊狼が戦場を駆け抜け、全員を出血させる。|Десять призрачных волков проносятся по всему полю и оставляют всех истекать кровью.|十只灵狼踏过整个战场，让所有敌人流血。
Hora da Ceifa|Reaping Hour|Hora de la Siega|刈り取りの刻|Час жатвы|收割时刻
Uma guilhotina cai em cada inimigo perto; os comuns com menos da metade da vida caem na hora.|A guillotine falls on each nearby enemy; common ones below half health die at once.|Una guillotina cae sobre cada enemigo cercano; los comunes con menos de la mitad de la vida mueren al instante.|近くの敵それぞれにギロチンが落ちる。体力が半分未満の通常の敵は即死する。|На каждого врага рядом падает гильотина; обычные враги, у которых меньше половины здоровья, гибнут сразу.|断头台落在每个附近敌人身上；生命低于一半的普通敌人立即死亡。
Chuva de Meteoros|Meteor Rain|Lluvia de Meteoros|流星雨|Метеоритный дождь|陨石雨
Oito meteoros caem nos inimigos em 3 s.|Eight meteors fall on enemies in 3 s.|Ocho meteoros caen sobre los enemigos en 3 s.|3秒間に8つの隕石が敵に落ちる。|За 3 с на врагов падают восемь метеоров.|3秒内八颗陨石砸向敌人。
Sol do Juízo|Judgment Sun|Sol del Juicio|裁きの太陽|Солнце суда|审判之日
Um sol se abre no chão por 3 s: queima os inimigos e cura você e os aliados.|A sun opens on the ground for 3 s: it burns enemies and heals you and your allies.|Un sol se abre en el suelo durante 3 s: quema a los enemigos y te cura a ti y a tus aliados.|3秒間、地面に太陽が開き、敵を燃やし、あなたと味方を回復する。|На земле на 3 с раскрывается солнце: оно жжёт врагов и лечит вас и союзников.|地面绽开烈日3秒：灼烧敌人，治疗你和队友。
Palma Celeste|Heavenly Palm|Palma Celestial|天の掌|Небесная ладонь|天降神掌
Uma mão gigante desce do céu, esmaga a área e atordoa por 2 s.|A giant hand comes down from the sky, crushes the area and stuns for 2 s.|Una mano gigante baja del cielo, aplasta la zona y aturde durante 2 s.|巨大な手が空から降り、一帯を押しつぶして2秒気絶させる。|Огромная рука опускается с неба, сокрушает область и оглушает на 2 с.|巨掌从天而降，碾压区域并眩晕2秒。
Maré de Ossos|Tide of Bones|Marea de Huesos|骨の潮|Прилив костей|白骨之潮
Três ondas de mãos de ossos prendem os inimigos e quatro mortos levantam para lutar por você.|Three waves of bone hands hold the enemies and four dead rise to fight for you.|Tres oleadas de manos de hueso atrapan a los enemigos y cuatro muertos se levantan para luchar por ti.|骨の手の波が3回敵を捕らえ、4体の死者があなたのために立ち上がる。|Три волны костяных рук держат врагов, а четверо мертвецов встают сражаться за вас.|三波骨手困住敌人，四名死者起身为你而战。
Boca do Abismo|Maw of the Abyss|Boca del Abismo|深淵の口|Пасть бездны|深渊之口
Um buraco negro puxa os inimigos, tritura por 3 s e explode.|A black hole pulls enemies in, grinds them for 3 s and explodes.|Un agujero negro atrae a los enemigos, los tritura durante 3 s y explota.|ブラックホールが敵を引き寄せ、3秒間すりつぶして爆発する。|Чёрная дыра притягивает врагов, перемалывает их 3 с и взрывается.|黑洞吸入敌人，碾磨3秒后爆炸。
Céu Partido|Broken Sky|Cielo Partido|裂けた空|Расколотое небо|破碎苍穹
Por 4 s o céu desaba em vinte raios nos inimigos a até 14 m.|For 4 s the sky comes down in twenty lightning bolts on enemies within 14 m.|Durante 4 s el cielo se desploma en veinte rayos sobre los enemigos a menos de 14 m.|4秒間、14m以内の敵に20本の雷が落ちる。|4 с небо обрушивает двадцать молний на врагов в пределах 14 м.|4秒内天空降下二十道闪电，劈向14米内的敌人。
Expresso de Ferro|Iron Express|Expreso de Hierro|鉄の急行|Железный экспресс|钢铁快车
Uma locomotiva atravessa o campo e atropela tudo no caminho.|A locomotive crosses the field and runs over everything in its path.|Una locomotora cruza el campo y atropella todo a su paso.|機関車が戦場を横切り、進路のすべてをひき倒す。|Паровоз проносится по полю и сбивает всё на своём пути.|一列火车头横穿战场，碾过路上的一切。
Campo de Mandíbulas|Field of Jaws|Campo de Mandíbulas|顎の原|Поле челюстей|巨颚之地
Armadilhas gigantes se fecham embaixo dos inimigos e depois explodem.|Giant traps snap shut under the enemies and then explode.|Trampas gigantes se cierran bajo los enemigos y luego explotan.|巨大な罠が敵の足元で閉じ、そのあと爆発する。|Огромные капканы захлопываются под врагами, а затем взрываются.|巨型陷阱在敌人脚下合拢，随后爆炸。'''
L=[l.split('|') for l in H.split('\n')];L=[q if i%2==0 else [a+b for a,b in zip(q,FIM)] for i,q in enumerate(L)]
L+=[l.split('|') for l in '''Nível 100|Level 100|Nivel 100|レベル100|Уровень 100|100级
Nv 100 👑 Lenda|Lv 100 👑 Legend|Nv 100 👑 Leyenda|Lv 100 👑 伝説|Ур. 100 👑 Легенда|Lv 100 👑 传奇
Nv 100 👑 Lenda · ⭐ 1|Lv 100 👑 Legend · ⭐ 1|Nv 100 👑 Leyenda · ⭐ 1|Lv 100 👑 伝説 · ⭐ 1|Ур. 100 👑 Легенда · ⭐ 1|Lv 100 👑 传奇 · ⭐ 1
Cada aprimoramento dá +50% dos atributos do item, sem limite|Each upgrade adds +50% of the item's stats, with no limit|Cada mejora suma +50% de los atributos del objeto, sin límite|強化1回ごとにアイテム能力+50%(上限なし)|Каждое улучшение даёт +50% характеристик предмета, без предела|每次强化增加物品属性的50%，没有上限
segure L1: aprimorar · SELECT: vender|hold L1: upgrade · SELECT: sell|mantén L1: mejorar · SELECT: vender|L1長押し:強化 · SELECT:売却|удерживать L1: улучшить · SELECT: продать|按住L1:强化 · SELECT:出售
segure L1: aprimorar · ↑: vender|hold L1: upgrade · ↑: sell|mantén L1: mejorar · ↑: vender|L1長押し:強化 · ↑:売却|удерживать L1: улучшить · ↑: продать|按住L1:强化 · ↑:出售
Aperte de novo para vender:|Press again to sell:|Pulsa otra vez para vender:|もう一度押すと売却:|Нажмите ещё раз, чтобы продать:|再按一次出售：
versão 26/12 · efeitos em todos os itens, aprimoramento sem limite e nível 100|version 26/12 · effects on every item, unlimited upgrades and level 100|versión 26/12 · efectos en todos los objetos, mejoras sin límite y nivel 100|バージョン 26/12 · 全アイテムに効果、上限なしの強化、レベル100|версия 26/12 · эффекты у всех предметов, улучшения без предела и уровень 100|版本 26/12 · 所有物品都有效果、无限强化与100级'''.split('\n')]
if __name__=='__main__':poe(L)
