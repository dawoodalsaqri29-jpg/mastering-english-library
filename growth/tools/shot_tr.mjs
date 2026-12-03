import {chromium} from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'fs';
const list = JSON.parse(fs.readFileSync(process.argv[2]));
const b = await chromium.launch();
const p = await b.newPage({viewport: {width: 2160, height: 3840}});
for (const n of list) {
  await p.goto('file://' + n + '.html');
  await p.evaluate(async () => { await document.fonts.ready; });
  await p.waitForTimeout(200);
  await p.screenshot({path: n + '.png', omitBackground: true});
}
await b.close();
