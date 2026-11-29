// node print_booklet.cjs <dir>  -> <dir>/dock-build-booklet.pdf + pageNN.png
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2]);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + dir + '/booklet.html');
  await p.pdf({ path: dir + '/dock-build-booklet.pdf', width: '1600px', height: '1131px', printBackground: true });
  const q = await b.newPage({ viewport: { width: 1600, height: 1131 } });
  for (const f of fs.readdirSync(dir).filter(x => /^page\d+\.svg$/.test(x))) {
    await q.goto('file://' + dir + '/' + f);
    await q.screenshot({ path: dir + '/' + f.replace('.svg', '.png') });
  }
  await b.close();
})();
