// Renders the captions. Works the same on Windows, Mac and Linux.
//
//   node render.mjs --captions captions.json --out captions.mov                     see-through overlay (ProRes 4444)
//   node render.mjs --captions captions.json --video film.mp4 --out final.mp4       captions burned onto the film
//
// Options: --frames 4073   total length in frames (use the film's own frame count)
//          --scale 2       2160x3840 output with sharp 4K letters
//          --y 1335        text baseline in 1080x1920 pixels (Gneef: 1335)
//          --still 45      save one frame as a PNG instead of a video
//          --range 0-299   only these frames
//          --concurrency 2 use fewer CPU cores when the computer is busy
//          --background #888   solid colour behind the captions (for testing)
import {bundle} from '@remotion/bundler';
import {renderMedia, renderStill, selectComposition} from '@remotion/renderer';
import {cpSync, existsSync, linkSync, mkdtempSync, readFileSync, readdirSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {parseArgs} from 'node:util';

const {values: a} = parseArgs({
  options: Object.fromEntries(
    ['captions', 'out', 'video', 'frames', 'scale', 'y', 'still', 'range', 'concurrency', 'background', 'browser'].map((k) => [k, {type: 'string'}]),
  ),
});
if (!a.captions || !a.out) {
  console.error('Need --captions file.json and --out file.mov (or .mp4 together with --video)');
  process.exit(1);
}
const here = path.dirname(fileURLToPath(import.meta.url));
const publicDir = mkdtempSync(path.join(tmpdir(), 'captions-'));
process.on('exit', () => rmSync(publicDir, {recursive: true, force: true}));
cpSync(path.join(here, 'public'), publicDir, {recursive: true});
if (a.video) {
  const target = path.join(publicDir, 'film.mp4');
  try {
    linkSync(path.resolve(a.video), target);
  } catch {
    cpSync(a.video, target);
  }
}

const inputProps = {
  captions: JSON.parse(readFileSync(a.captions, 'utf8')),
  frames: a.frames ? Number(a.frames) : null,
  video: a.video ? 'film.mp4' : null,
  baselineY: a.y ? Number(a.y) : null,
  background: a.background ?? null,
};
// Claude's cloud machines already have a browser; anywhere else Remotion downloads its own once.
const cloudBrowsers = '/opt/pw-browsers';
const cloudChrome = existsSync(cloudBrowsers)
  ? readdirSync(cloudBrowsers)
      .map((d) => path.join(cloudBrowsers, d, 'chrome-headless-shell-linux64', 'chrome-headless-shell'))
      .find(existsSync)
  : null;
const browserExecutable = a.browser ?? cloudChrome ?? null;
let font = null;
const onBrowserLog = ({text}) => {
  if (text.startsWith('CAPTION_FONT')) font = text.slice(13);
};

const serveUrl = await bundle({entryPoint: path.join(here, 'src', 'index.jsx'), publicDir});
const composition = await selectComposition({serveUrl, id: 'Captions', inputProps, browserExecutable});
const common = {serveUrl, composition, inputProps, browserExecutable, onBrowserLog, scale: Number(a.scale ?? 1)};

if (a.still) {
  await renderStill({...common, frame: Number(a.still), output: a.out, imageFormat: 'png'});
} else {
  let shown = -1;
  await renderMedia({
    ...common,
    outputLocation: a.out,
    concurrency: a.concurrency ? Number(a.concurrency) : null,
    frameRange: a.range ? a.range.split('-').map(Number) : null,
    ...(a.video || a.background
      ? {codec: 'h264', imageFormat: 'jpeg', jpegQuality: 100, crf: 12, colorSpace: 'bt709', pixelFormat: 'yuv420p'}
      : {codec: 'prores', proResProfile: '4444', imageFormat: 'png', pixelFormat: 'yuva444p10le', muted: true}),
    onProgress: ({progress}) => {
      const pct = Math.floor(progress * 10) * 10;
      if (pct > shown) console.log(`${(shown = pct)}%`);
    },
  });
}
console.log(`Saved ${a.out} (${composition.durationInFrames} frames in the film, font: ${font})`);
if (font !== 'Tahoma Bold') console.warn('Tahoma Bold is not on this computer, so the free look-alike was used. Do the final render on Windows.');
