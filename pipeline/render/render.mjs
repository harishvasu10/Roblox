// Render a three.js shot page frame by frame with headless Chromium, then encode an MP4.
// Usage: node render/render.mjs web/test_shot.html out/test_shot [--scale 0.5] [--frames N] [--start F] [--audio file]
// (--start/--frames render a slice of frames for quick checks; the MP4 step then only covers a full run.)
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { createServer } from 'node:http';
import { readFile, mkdir, writeFile } from 'node:fs/promises';
import { extname, join, resolve } from 'node:path';
import { execFileSync } from 'node:child_process';

const [page_, outDir, ...rest] = process.argv.slice(2);
const opt = (k, d) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : d; };
const scale = parseFloat(opt('--scale', '1'));
const root = resolve(new URL('..', import.meta.url).pathname);
const types = { '.hdr': 'application/octet-stream', '.jpg': 'image/jpeg', '.ttf': 'font/ttf', '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.glb': 'model/gltf-binary', '.png': 'image/png', '.json': 'application/json' };

const server = createServer(async (req, res) => {
  try {
    const p = join(root, decodeURIComponent(req.url.split('?')[0]));
    if (!p.startsWith(root)) throw new Error('outside root');
    const b = await readFile(p);
    res.writeHead(200, { 'Content-Type': types[extname(p)] || 'application/octet-stream' });
    res.end(b);
  } catch { res.writeHead(404); res.end(); }
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const port = server.address().port;

const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: Math.round(1080 * scale), height: Math.round(1920 * scale) } });
page.on('console', m => console.log('[page]', m.text()));
page.on('pageerror', e => console.log('[page error]', e.message));
const extraQ = opt('--query', '');            // e.g. --query nocap=1  or  --query overlayonly=1
await page.goto(`http://127.0.0.1:${port}/${page_}?headless=1&scale=${scale}${extraQ ? '&' + extraQ : ''}`);
await page.waitForFunction(() => window.READY === true, null, { timeout: 120000 });

const total = parseInt(opt('--frames', '0')) || await page.evaluate(() => window.TOTAL_FRAMES);
const frames = join(outDir, 'frames');
await mkdir(frames, { recursive: true });
const t0 = Date.now();
const start = parseInt(opt('--start', '0'));
// warm-up: a slice's first frame used to come out wrong (textures/post still settling), so draw two throwaway frames first
for (const w of [Math.max(0, start - 2), Math.max(0, start - 1)]) await page.evaluate((f) => window.captureFrame(f), w);
const listFile = opt('--list', null);   // render only these frames (one number per line), e.g. the frames a fix changed
const todo = listFile ? (await import('node:fs')).readFileSync(listFile, 'utf8').split(/\s+/).filter(Boolean).map(Number) : Array.from({ length: Math.max(0, total - start) }, (_, i) => start + i);
const { existsSync } = await import('node:fs');
for (const f of todo) {
  if (process.env.SKIP_EXISTING && existsSync(join(frames, `f_${String(f).padStart(4, '0')}.png`))) continue;   // resume a stopped render
  const data = await page.evaluate((f) => window.captureFrame ? window.captureFrame(f) : (window.renderFrame(f), document.querySelector('canvas').toDataURL('image/png')), f);
  await writeFile(join(frames, `f_${String(f).padStart(4, '0')}.png`), Buffer.from(data.split(',')[1], 'base64'));
  if (f % 15 === 0) console.log(`frame ${f}/${total}  ${((Date.now() - t0) / 1000).toFixed(1)}s`);
}
await browser.close();
server.close();

if (start > 0 || listFile) { console.log(`wrote frames ${start}..${total - 1} to ${frames} (slice: no MP4)`); process.exit(0); }
const mp4 = join(outDir, 'video.mp4');
const audio = opt('--audio', null);
const args = ['-y', '-loglevel', 'error', '-framerate', '30', '-i', join(frames, 'f_%04d.png')];
if (audio) args.push('-i', audio, '-shortest', '-c:a', 'aac', '-b:a', '192k');
args.push('-vf', 'scale=1080:1920:flags=lanczos', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-r', '30', mp4);
execFileSync('ffmpeg', args, { stdio: 'inherit' });
console.log('wrote', mp4, `in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
