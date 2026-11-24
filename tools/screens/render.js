const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:600},deviceScaleFactor:1});
for(const f of fs.readdirSync('html')){await p.goto('file://'+process.cwd()+'/html/'+f);await p.waitForTimeout(150);
const h=await p.evaluate(()=>document.body.scrollHeight);await p.setViewportSize({width:1600,height:h});
await p.screenshot({path:'png/'+f.replace('.html','.png')});console.log(f,h)}
await b.close()})();
