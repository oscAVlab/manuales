// SVG 1:1 -> PDF del mismo tamaño (vectorial, con fuentes incrustadas)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [svg, pdf, extra] of JSON.parse(process.argv[2])) {
    const src = fs.readFileSync(svg, 'utf8');
    const m = src.match(/width="([\d.]+)mm" height="([\d.]+)mm"/);
    let [w, h] = [m[1], m[2]];
    let body = src, page = `${w}mm ${h}mm`;
    if (extra) { // prueba en A4/A3 apaisado centrada
      page = extra;
    }
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>@page{size:${page};margin:0}html,body{margin:0;padding:0}
      body{display:flex;align-items:center;justify-content:center;width:100vw;height:100vh}svg{display:block;flex:none}</style></head><body>${body}</body></html>`;
    fs.writeFileSync(path.join(path.dirname(svg), '_tmp.html'), html);
    await p.goto('file://' + path.join(path.dirname(svg), '_tmp.html')); await p.waitForTimeout(400);
    await p.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true });
  }
  await b.close();
})();
