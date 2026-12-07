import {chromium} from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'fs';
// usage: node render.mjs [t1,t2,...]  (preview times) | no args = all frames
const D = fs.readFileSync('timeline.json', 'utf8');
fs.writeFileSync(process.env.PR||'page_run.html', fs.readFileSync('page.html', 'utf8').replace('__DATA__', D));
const total = JSON.parse(D).total, FPS = 30;
const b = await chromium.launch();
const p = await b.newPage({viewport: {width: 2160, height: 3840}});
await p.goto('file://' + process.cwd() + '/'+(process.env.PR||'page_run.html'));
await p.evaluate(async () => { await document.fonts.ready; });

const times = process.argv[2] ? process.argv[2].split(',').map(Number) : null;
fs.mkdirSync('frames', {recursive: true});
const N = times ? times.length : Number(process.env.END || Math.round(total * FPS));
for (let f = (times ? 0 : Number(process.env.START || 0)); f < N; f++) {
  const t = times ? times[f] : f / FPS;
  await p.evaluate(async t => { window.TL.seek(t, false); await window.BG(t); }, t);
  await p.screenshot({path: times ? `prev_${f}.jpg` : `frames/${String(f).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92});
  if (!times && f % 150 === 0) console.log('frame', f, '/', N);
}
await b.close();
