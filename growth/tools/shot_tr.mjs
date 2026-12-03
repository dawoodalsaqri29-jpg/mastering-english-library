import {chromium} from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'fs';
// list: [[path, secs, fps], ...] -> path_000.png ... (GSAP timeline window.TL seeked frame by frame, transparent)
const list = JSON.parse(fs.readFileSync(process.argv[2]));
const b = await chromium.launch();
const p = await b.newPage({viewport: {width: 2160, height: 3840}});
for (const item of list) {
  const [n, secs, fps] = Array.isArray(item) ? item : [item, 0, 30];
  await p.goto('file://' + n + '.html');
  await p.evaluate(async () => { await document.fonts.ready; await document.fonts.ready; });
  await p.waitForTimeout(200);
  const frames = Math.max(1, Math.round(secs * fps) + 1);
  for (let f = 0; f < frames; f++) {
    await p.evaluate(t => { if (window.TL) window.TL.seek(t, false); }, frames === 1 ? 999 : Math.min(secs, 0.12 + f / fps));
    await p.screenshot({path: `${n}_${String(f).padStart(3, '0')}.png`, omitBackground: true});
  }
}
await b.close();
