# Roteiro da semana 1. Cada corte: (cena, início s, duração s, texto pt, texto en). '' = repete o texto anterior; None = sem texto
FIM=2.6
NC=['Guardião|Guardian','Disciplinado|Disciplined','Berserk|Berserk','Arqueiro|Archer','Selvagem|Wild','Assassino|Assassin','Mago|Mage','Paladino|Paladin','Monge|Monk','Necromante|Necromancer','Corrompido|Corrupted','Xamã|Shaman','Maquinista|Machinist','Armadilheiro|Trapper']
IN=[.4,.4,.2,.3,.3,.3,.2,.2,.2,.3,1.05,.3,.4,.3]
V={
'1-navegador':dict(mus='mus_combate',t0=8,cor=[
 ('b5',.3,2.2,'Eu fiz este RPG\ne ele roda\nno navegador','I made this RPG\nand it runs\nin your browser'),
 ('k6',.2,1.5,'14 classes','14 classes'),('k10',.95,1.2,'',''),
 ('b2',.3,1.9,'8 chefes finais','8 final bosses'),
 ('a1',.5,2.4,'Dá para jogar\ncom os amigos','Play it with friends'),
 ('d1',1.7,2.0,'E derrubar a vila\ninteira','And knock down\nthe whole village'),
 ('v3',.5,1.8,'No PC ou no celular,\nsem instalar nada','On PC or phone,\nnothing to install')],
 fim=('Você passa da\nprimeira fase?','Can you beat\nthe first stage?')),
'3-classes':dict(mus='mus_combate',t0=22,cor=[('k%d'%i,IN[i],1.35 if i in(0,13) else 1.12,*(n.split('|'))) for i,n in enumerate(NC)],topo=('Qual é a sua classe?','Which one are you?'),
 fim=('Comenta a sua','Comment yours')),
'7-voando':dict(mus='mus_chefe',t0=6,cor=[
 ('v3',.2,2.0,'Mexi na reação\ndos inimigos','I reworked how\nenemies get hit'),
 ('v1',.45,1.5,'Agora eles voam','Now they fly'),
 ('v2',.15,1.7,'Caem de costas,\nde bruços,\ngirando','On their back,\nface down,\nspinning'),
 ('k2',.2,1.9,'Cada classe\nderruba de um jeito','Every class\nhits differently'),('k8',.2,1.6,'',''),
 ('v3',.75,1.1,None,None)],
 fim=('Atualização de graça','Free update, out now')),
'4-herois-mortos':dict(mus='mus_chefe',t0=20,cor=[
 ('x0',.5,2.3,'Eles já foram\nheróis','They used to be\nheroes'),
 ('x1',1.7,1.3,'Eles usam\nas mesmas classes\nque você','They fight with\nyour own classes'),('x2',1.8,1.2,'',''),
 ('x3',.3,2.6,'Quanto mais pontos\nvocê faz, mais deles\naparecem','The more points\nyou score, the more\nof them show up')],
 fim=('Você encara?','Would you face them?')),
'2-derruba-a-vila':dict(mus='mus_combate',t0=40,cor=[
 ('d1',.2,1.5,'A missão é salvar\na vila','Your job is to save\nthe village'),
 ('d1',1.75,1.9,'Mas dá para\nderrubar tudo','But you can tear\nit all down'),
 ('d2',1.6,2.0,'',''),
 ('d3',1.6,2.0,'Templo também','Temples too'),
 ('d4',1.6,2.0,'E tem conquista\npor isso','There is an\nachievement for it')],
 fim=('Salvar ou derrubar?','Save it or wreck it?')),
'6-oito-chefes':dict(mus='mus_chefe',t0=32,topo=('Quantos você derruba?','How many can you beat?'),cor=[
 ('b1',.3,1.8,'1. Brunilda','1. Brunhilda'),('b2',.3,1.8,'2. Cavaleiro Sombrio','2. The Dark Knight'),('b3',.3,1.8,'3. Faraó','3. The Pharaoh'),('b4',.3,1.8,'4. Sentinelas\ndo Portão','4. The Gate\nSentinels'),
 ('b5',.3,1.8,'5. Demônio do Castelo','5. The Castle Demon'),('b7',.3,1.8,'6. Nicolau,\no Andarilho','6. Nicholas,\nthe Wanderer'),('b6',.3,1.8,'7. Jack Geisel','7. Jack Geisel'),('b8',.3,1.8,'8. Sepúlvia','8. Sepulvia')],
 fim=('Até qual você chega?','How far can you get?')),
'5-com-amigos':dict(mus='mus_combate',t0=55,cor=[
 ('a1',.4,2.6,'Marca o amigo\nque ia morrer\nprimeiro','Tag the friend\nwho would\ndie first'),
 ('a2',.4,2.6,'Ninguém precisa\ninstalar nada','Nobody has to\ninstall anything'),
 ('a3',.4,2.8,'Cria a sala\ne passa o código\nde 4 números','Make a room,\nshare the\n4-digit code'),
 ('a1',2.2,1.1,'Sem ninguém agora?\nO jogo manda aliados','No friends online?\nBring AI allies'),('a2',2.0,1.3,'','')],
 fim=('Chama a galera','Bring your friends')),
}
