// Step a page's scene state (no rendering) over frames and print a JS expression per frame: fast checks for
// clipping, popping and camera problems. The expression sees window.DBG and frame f.
// Usage: node render/probe.mjs web/short02.html --frames 1600-1620 --expr "DBG.C.brother.root.visible"
//        node render/probe.mjs web/short02.html --frames 0-4505 --script render/checks/short02_clip.js
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, resolve } from 'node:path';

const [page_, ...rest] = process.argv.slice(2);
const opt = (k, d) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : d; };
const fr = opt('--frames', '0');
const frames = fr.includes('-') ? (([a, b]) => Array.from({ length: b - a + 1 }, (_, i) => a + i))(fr.split('-').map(Number)) : fr.split(',').map(Number);
const step = parseInt(opt('--step', '1'));
const scriptFile = opt('--script', null);
const expr = scriptFile ? await readFile(scriptFile, 'utf8') : `return (${opt('--expr', 'null')});`;
const root = resolve(new URL('..', import.meta.url).pathname);
const types = { '.hdr': 'application/octet-stream', '.jpg': 'image/jpeg', '.ttf': 'font/ttf', '.html': 'text/html', '.js': 'text/javascript', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const server = createServer(async (req, res) => {
  try { const p = join(root, decodeURIComponent(req.url.split('?')[0])); if (!p.startsWith(root)) throw 0;
    const b = await readFile(p); res.writeHead(200, { 'Content-Type': types[extname(p)] || 'application/octet-stream' }); res.end(b); }
  catch { res.writeHead(404); res.end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 108, height: 192 } });
page.on('pageerror', e => console.log('[page error]', e.message));
await page.goto(`http://127.0.0.1:${server.address().port}/${page_}?headless=1&scale=0.1&nocap=1`);
await page.waitForFunction(() => window.READY === true, null, { timeout: 180000 });
const out = await page.evaluate(({ frames, step, expr }) => {
  const fn = new Function('f', 'DBG', 'THREE_V', expr); const res = [];
  for (let i = 0; i < frames.length; i += step) { const f = frames[i]; window.updateOnly(f); const r = fn(f, window.DBG); if (r != null && r !== '') res.push(`${f}: ${typeof r === 'string' ? r : JSON.stringify(r)}`); }
  return res;
}, { frames, step, expr });
console.log(out.join('\n'));
await browser.close(); server.close();
