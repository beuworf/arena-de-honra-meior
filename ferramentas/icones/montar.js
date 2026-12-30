// Monta a folha de ícones da tela de seleção (previas/icones.png) e atualiza a lista GIN do index.html (a ordem dos ícones na folha).
// Os nomes vêm das tabelas SELE, SELI e SELT do index.html. Ícones: game-icons.net (CC BY 3.0), do pacote npm @iconify-json/game-icons.
// Uso: npm pack @iconify-json/game-icons (numa pasta de rascunho), descompactar e: NODE_PATH=... node montar.js <pasta>/package/icons.json
const fs=require('fs'),path=require('path'),R=path.resolve(__dirname,'../..'),H=R+'/index.html',N=17,T=64;
(async()=>{let s=fs.readFileSync(H,'utf8');const d=JSON.parse(fs.readFileSync(process.argv[2])),a=s.indexOf('const SELE='),b=s.indexOf('// fim das tabelas de ícones');
 const {SELE,SELI,SELT}=new Function(s.slice(a,b)+';return {SELE,SELI,SELT}')(),L=new Set(SELT);for(const k in SELE)L.add(SELE[k][0]);for(const c of SELI)for(const m of [...c.m,...c.e])L.add(m[0]);
 const G=[...L],F=G.filter(n=>!d.icons[n]);if(F.length)throw 'sem ícone: '+F;
 const svg=G.map((n,i)=>`<g transform="translate(${i%N*T+3} ${(i/N|0)*T+3}) scale(${(T-6)/512})">${d.icons[n].body.replace(/currentColor/g,'#f3ead6')}</g>`).join('');
 const w=N*T,h=Math.ceil(G.length/N)*T,b2=await require('playwright').chromium.launch(),p=await b2.newPage({viewport:{width:w,height:h}});
 await p.setContent(`<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">${svg}</svg>`);await p.screenshot({path:R+'/previas/icones.png',omitBackground:true});await b2.close();
 // uma cor só com 16 níveis de transparência: um quarto do tamanho
 require('child_process').execFileSync('python3',['-c',"import sys;from PIL import Image;p=sys.argv[1];a=Image.open(p).getchannel('A').point(lambda v:round(v/17));a.putpalette([243,234,214]*16);a.save(p,transparency=bytes(i*17 for i in range(16)),bits=4,optimize=True)",R+'/previas/icones.png']);
 s=s.replace(/const GIN='[^']*'/,()=>"const GIN='"+G.join(' ')+"'");fs.writeFileSync(H,s);console.log(G.length+' ícones',w+'x'+h,Math.round(fs.statSync(R+'/previas/icones.png').size/1024)+' KB')})();
