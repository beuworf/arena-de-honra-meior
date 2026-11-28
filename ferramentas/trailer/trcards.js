const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const n of ['title','end']){await p.goto('file://'+__dirname+'/tr_'+n+'.html');await p.waitForTimeout(2500);await p.screenshot({path:__dirname+'/tr/card_'+n+'.png',omitBackground:true})}await b.close()})();
