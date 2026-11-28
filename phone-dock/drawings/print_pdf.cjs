// node print_pdf.cjs <dir>  -> <dir>/dock-drawings.pdf and sheetN.png previews
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2]);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + dir + '/drawings.html');
  await p.pdf({ path: dir + '/dock-drawings.pdf', width: '420mm', height: '297mm', printBackground: true });
  const q = await b.newPage({ viewport: { width: 1680, height: 1188 } });
  for (let i = 1; i <= 4; i++) {
    await q.goto('file://' + dir + `/sheet${i}.svg`);
    await q.screenshot({ path: dir + `/sheet${i}.png` });
  }
  await b.close();
})();
