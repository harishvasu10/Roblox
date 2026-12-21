#!/usr/bin/env node
// Clip timing planner: how many seconds each clip stays on screen, and the word it changes on.
//
//   node plan_clips.mjs --script script.md --wpm 250                       (no voice yet: estimated times)
//   node plan_clips.mjs --script script.md --words voice.words.json --end 136.2   (real voice times)
//   options: --out <folder>   --name <slug>
//
// --script  text or .md file. In .md the words are read from the ``` block under "VOICE COPY".
//           Put a lone | between two words to force a clip change there.
// --words   word times as [[start,"WORD",...]], [[start,end,"word"]] or [["word",start,end]].
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const planClips = new Function(fs.readFileSync(path.join(here, 'plan_core.js'), 'utf8') + '\nreturn planClips;')();
const rules = JSON.parse(fs.readFileSync(path.join(here, 'baseplate_rules.json'), 'utf8'));

const arg = {};
for (let i = 2; i < process.argv.length; i += 2) arg[process.argv[i].replace(/^--/, '')] = process.argv[i + 1];
const die = m => { console.error(m); process.exit(1); };
if (!arg.script) die('Give me --script <file> (and --words <json> when the voice is ready).');

const norm = s => String(s).toLowerCase().replace(/[^a-z0-9]/g, '');

function readScript(file) {
  const raw = fs.readFileSync(file, 'utf8').replace(/\r/g, '');
  const m = raw.match(/VOICE COPY[^\n]*\n[\s\S]*?```[^\n]*\n([\s\S]*?)```/);
  const lines = (m ? m[1] : raw).split('\n').map(l => l.trim()).filter(l => l && !/^[#|>]/.test(l));
  const words = [];
  let cut = false;                                       // a lone | in the script forces a clip change there
  lines.forEach((l, k) => l.split(/\s+/).forEach(w => {
    if (w === '|') cut = true;
    else if (norm(w)) { words.push({ w, line: k + 1, cut }); cut = false; }
  }));
  const shots = {};                                      // "| 3 | line | what we see | ..." rows under SHOT NOTES
  for (const r of (raw.split(/SHOT NOTES/)[1] || '').matchAll(/^\|\s*(\d+)\s*\|[^|]*\|([^|]*)\|/gm)) shots[r[1]] ??= r[2].trim();
  return { lines, words, shots };
}

// Rough spoken length when there is no voice yet: syllables plus pauses, scaled to the chosen words per minute.
function estimate(words, wpm) {
  const u = words.map(({ w }) => {
    const syl = Math.max(1, (w.toLowerCase().replace(/e\b/, '').match(/[aeiouy]+/g) || []).length);
    return 0.6 + 0.55 * syl + (/[.?!]["”’']?$/.test(w) ? 0.8 : /[,;:]["”’']?$/.test(w) ? 0.35 : 0);
  });
  const total = words.length / wpm * 60, k = total / u.reduce((a, b) => a + b, 0);
  let t = 0;
  words.forEach((w, i) => { w.t = t; t += u[i] * k; });
  return total;
}

// Puts the voice's word times on the script's words (which carry the punctuation).
function align(words, file) {
  const timed = JSON.parse(fs.readFileSync(file, 'utf8')).map(r => {
    if (!Array.isArray(r)) return { t: +(r.start ?? r.t), e: r.end, w: r.word ?? r.w };
    if (typeof r[0] === 'string') return { t: r[1], e: r[2], w: r[0] };
    return typeof r[1] === 'string' ? { t: r[0], w: r[1] } : { t: r[0], e: r[1], w: r[2] };
  }).filter(r => norm(r.w));
  const a = words.map(w => norm(w.w)), b = timed.map(w => norm(w.w)), m = b.length;
  let n = a.length;
  const L = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--)
    L[i][j] = a[i] === b[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  let i = 0, j = 0, hit = 0;
  while (i < n && j < m) {
    if (a[i] === b[j]) { words[i++].t = timed[j++].t; hit++; }
    else if (L[i + 1][j] >= L[i][j + 1]) i++; else j++;
  }
  const heard = new Set(words.filter(w => w.t !== undefined).map(w => w.line));
  const silent = words.filter(w => !heard.has(w.line));
  if (silent.length) {                                   // titles and notes that nobody speaks
    console.log(`Skipped ${new Set(silent.map(w => w.line)).size} line(s) that are not in the voice, e.g. "${silent.slice(0, 8).map(w => w.w).join(' ')}"`);
    words.splice(0, words.length, ...words.filter(w => heard.has(w.line)));
    n = words.length;
  }
  if (hit < 0.8 * n) die(`Only ${hit} of ${n} script words were found in ${file}. Is it the voice for this script?`);
  for (let k = 0; k < n; k++) if (words[k].t === undefined) {           // not heard: spread between neighbours
    let q = k; while (q < n && words[q].t === undefined) q++;
    const p = k ? words[k - 1].t : 0, z = q < n ? words[q].t : timed.at(-1).t;
    for (let x = k; x < q; x++) words[x].t = p + (z - p) * (x - k + 1) / (q - k + 1);
  }
  const last = timed.at(-1);
  return { end: last.e ?? last.t + 0.5, hit };
}

const { words, shots } = readScript(arg.script);
if (!words.length) die('No spoken words found in the script.');
let end, how;
if (arg.words) {
  const r = align(words, arg.words); end = arg.end ? +arg.end : r.end;
  how = `real voice times (${r.hit} of ${words.length} words matched)`;
} else { const wpm = +(arg.wpm || 250); end = estimate(words, wpm); how = `ESTIMATED at ${wpm} words per minute; run again with the real voice`; }

const at = t => (rules.sections.find(s => t < s.until * end) || rules.sections.at(-1));
const clips = planClips(words, end, { ...rules.planner, targetAt: t => at(t).target });
const F = 30;
clips.forEach((c, k) => {
  c.startFrame = Math.round(c.start * F); c.endFrame = Math.round(c.end * F);
  c.line = words[c.first].line; c.section = at(c.start).name;
  c.part = clips.slice(0, k).filter(x => words[x.first].line === c.line).length + 1;
});

const d = clips.map(c => c.dur).sort((a, b) => a - b), med = d[d.length >> 1], avg = end / clips.length;
const flags = [];
clips.forEach(c => {
  if (c.dur > rules.hold_over) flags.push(`Clip ${c.n} holds ${c.dur.toFixed(1)} s ("${c.text}"): keep it only if something big moves on screen, else split it.`);
  if (c.dur < 0.5) flags.push(`Clip ${c.n} is only ${c.dur.toFixed(2)} s ("${c.text}"): keep the picture very simple.`);
});
const mmss = t => `${Math.floor(t / 60)}:${(t % 60).toFixed(2).padStart(5, '0')}`;
const secRows = rules.sections.map(s => {
  const x = clips.filter(c => c.section === s.name); if (!x.length) return '';
  return `| ${s.name} | ${x.length} | ${(x.reduce((a, c) => a + c.dur, 0) / x.length).toFixed(2)} s | ${s.note} |`;
}).filter(Boolean).join('\n');
const pic = Object.keys(shots).length > 0;
const name = arg.name || path.basename(arg.script).replace(/\.\w+$/, '');
const md = `# Clip timing sheet: ${name}

- **${clips.length} clips** in ${mmss(end)}. Average ${avg.toFixed(2)} s, middle value ${med.toFixed(2)} s, shortest ${d[0].toFixed(2)} s, longest ${d.at(-1).toFixed(2)} s.
- Times: ${how}.

| Part | Clips | Average clip | Pace |
|---|---|---|---|
${secRows}

## Every clip

| Clip | Starts | Seconds | Frames (30 fps) | Script line | Words under it |${pic ? ' Picture |' : ''}
|---|---|---|---|---|---|${pic ? '---|' : ''}
${clips.map(c => `| ${c.n} | ${mmss(c.start)} | ${c.dur.toFixed(2)} | ${c.startFrame}-${c.endFrame} | ${c.line}${c.part > 1 ? ` (part ${c.part})` : ''} | ${c.text.replace(/\|/g, '/')} |${pic ? ` ${c.part > 1 ? 'new angle or detail of the same line' : shots[c.line] || ''} |` : ''}`).join('\n')}

## Check these

${flags.length ? flags.map(f => '- ' + f).join('\n') : '- Nothing to fix.'}
`;
const out = arg.out || '.';
fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(path.join(out, `${name}_clips.md`), md);
fs.writeFileSync(path.join(out, `${name}_clips.json`), JSON.stringify(clips.map(c => ({
  n: c.n, start: +c.start.toFixed(3), end: +c.end.toFixed(3), dur: +c.dur.toFixed(3), startFrame: c.startFrame, endFrame: c.endFrame,
  line: c.line, part: c.part, section: c.section, text: c.text })), null, 1));
console.log(`${clips.length} clips, average ${avg.toFixed(2)} s, longest ${d.at(-1).toFixed(2)} s -> ${path.join(out, name + '_clips.md')}`);
