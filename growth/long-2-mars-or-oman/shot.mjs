import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const [,, html, out, w, h] = process.argv;
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:+w,height:+h}});
await p.goto('file://'+html); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(600);
await p.screenshot({path:out, type:'jpeg', quality:92}); await b.close();
