// Render chosen frames of a page as PNG stills (quick look-dev checks without rendering the whole video).
// Usage: node render/stills.mjs web/short01.html out/stills --scale 0.4 --frames 10,80,150
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { createServer } from 'node:http';
import { readFile, mkdir, writeFile } from 'node:fs/promises';
import { extname, join, resolve } from 'node:path';

const [page_, outDir, ...rest] = process.argv.slice(2);
const opt = (k, d) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : d; };
const scale = parseFloat(opt('--scale', '0.4'));
const frames = opt('--frames', '0').split(',').map(Number);
const root = resolve(new URL('..', import.meta.url).pathname);
const types = { '.hdr': 'application/octet-stream', '.jpg': 'image/jpeg', '.ttf': 'font/ttf', '.html': 'text/html', '.js': 'text/javascript', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(req.url.split('?')[0])); if (!p.startsWith(root)) throw 0;
    const b = await readFile(p); res.writeHead(200, { 'Content-Type': types[extname(p)] || 'application/octet-stream' }); res.end(b); }
  catch { res.writeHead(404); res.end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: Math.round(1080 * scale), height: Math.round(1920 * scale) } });
page.on('console', m => console.log('[page]', m.text()));
page.on('pageerror', e => console.log('[page error]', e.message));
const qi = rest.indexOf('--query'); const extraQ = qi >= 0 ? rest[qi + 1] : '';
page.on('pageerror', e => console.error('PAGEERR', e.message)); await page.goto(`http://127.0.0.1:${server.address().port}/${page_}?headless=1&scale=${scale}${extraQ ? '&' + extraQ : ''}`);
await page.waitForFunction(() => window.READY === true, null, { timeout: 180000 });
await mkdir(outDir, { recursive: true });
for (const f of frames) {
  const t0 = Date.now();
  const data = await page.evaluate((f) => window.captureFrame(f), f);
  await writeFile(join(outDir, `s_${String(f).padStart(4, '0')}.png`), Buffer.from(data.split(',')[1], 'base64'));
  console.log(`frame ${f} ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}
await browser.close(); server.close();
