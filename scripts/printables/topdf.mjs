// Render one paper's HTML to an A4 PDF with page numbers.
// Usage: node topdf.mjs /abs/paper.html /abs/paper.pdf "Footer label"
// Needs Playwright: set PLAYWRIGHT=/path/to/node_modules/playwright/index.mjs if it isn't installed here.
const { chromium } = await import(process.env.PLAYWRIGHT || 'playwright');
const [, , src, out, label] = process.argv;
const browser = await chromium.launch();
const page = await browser.newPage();
await page.goto('file://' + src, { waitUntil: 'networkidle' });
await page.pdf({
  path: out, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
  headerTemplate: '<span></span>',
  footerTemplate: `<div style="font-size:8pt;color:#666;width:100%;text-align:center;font-family:Helvetica,Arial">${label} · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>`,
});
await browser.close();
console.log('wrote', out);
