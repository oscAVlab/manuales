const { chromium } = require('playwright');
(async () => {
  const [, , svg, png, scale] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: +scale || 1 });
  await p.goto('file://' + svg); await p.waitForTimeout(500);
  const el = await p.$('svg'); await el.screenshot({ path: png });
  await b.close();
})();
