import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('/opt/npm-tools/node_modules/playwright/index.js');
const [,,V,times,w='0',W='1']=process.argv;const d=fs.readFileSync(`timeline-${V}.json`,'utf8'),T=JSON.parse(d).total;
const pg=`run-${V}.html`;if(times!=='all'||w==='0')fs.writeFileSync(pg,fs.readFileSync('page.html','utf8').replace('__DATA__',d));
const b=await chromium.launch();const full=times==='all';const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:full?2:0.5});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+process.cwd()+'/'+pg);await p.evaluate(async()=>{await Promise.all(['900 80px Cairo','800 50px Cairo','900 80px Inter','800 50px Inter','700 30px Inter'].map(f=>document.fonts.load(f,'aبق')));await document.fonts.ready;build()});
if(!full){console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.item')].map(s=>[s.dataset.font,s.dataset.bottom]))));let i=0;for(const t of times.split(',')){await p.evaluate(t=>{TL.seek(+t,false)},t);await p.screenshot({path:`prev-${V}-${i++}.png`})}}
else{fs.mkdirSync('fr-'+V,{recursive:true});const N=+(process.env.LIMIT||Math.round(T*30));for(let f=+w;f<N;f+=+W){await p.evaluate(t=>{TL.seek(t,false)},f/30);await p.screenshot({path:`fr-${V}/${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:92})}}
await b.close();
