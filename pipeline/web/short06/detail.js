// Short #6 realism pass (Harish 2026-12-15: "ultra pro", SensBlox density: many tidy detailed things, texture on
// everything, cinematic light on the characters). Adds dressing to buildLivingRoom() and buildSnowStreet().
import * as THREE from 'three';
import { std, box, canvasTex, gift } from './sets.js';

let seed = 913; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const pick = (a) => a[Math.floor(rnd() * a.length)];
const mesh = (g, geo, mat, pos, { rot = [0, 0, 0], scl = [1, 1, 1], cast = true } = {}) => { const m = new THREE.Mesh(geo, mat); m.position.set(...pos); m.rotation.set(...rot); m.scale.set(...scl); m.castShadow = cast; m.receiveShadow = true; g.add(m); return m; };

// ---------- canvas textures ----------
function noiseFill(c, w, h, amt) { const id = c.getImageData(0, 0, w, h); for (let k = 0; k < id.data.length; k += 4) { const n = (Math.random() - 0.5) * amt; id.data[k] += n; id.data[k + 1] += n; id.data[k + 2] += n; } c.putImageData(id, 0, 0); }
export function wallpaperTex() {
  // v5 (Harish "make the wallpapers feel real"): printed damask paper, soft stripes, paper fibre, faint roll seams
  const t = canvasTex(1024, 1024, (c, w, h) => { c.fillStyle = '#d8cbb0'; c.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 256) { c.fillStyle = 'rgba(160,140,105,0.10)'; c.fillRect(x + 6, 0, 10, h); c.fillRect(x + 240, 0, 10, h); }
    const med = (x, y, s) => { c.save(); c.translate(x, y); c.scale(s, s);
      for (const m of [1, -1]) { c.save(); c.scale(m, 1); c.beginPath(); c.moveTo(0, -70); c.bezierCurveTo(30, -60, 42, -30, 20, -12); c.bezierCurveTo(50, -10, 58, 22, 30, 34);
        c.bezierCurveTo(22, 52, 8, 60, 0, 78); c.lineTo(0, -70); c.fill(); c.restore(); }
      c.globalCompositeOperation = 'destination-out'; c.beginPath(); c.ellipse(0, 6, 9, 22, 0, 0, 7); c.fill();
      for (const m of [1, -1]) { c.beginPath(); c.ellipse(m * 18, -28, 5, 11, m * 0.5, 0, 7); c.fill(); c.beginPath(); c.ellipse(m * 22, 22, 5, 10, -m * 0.4, 0, 7); c.fill(); }
      c.restore(); };
    c.fillStyle = 'rgba(146,104,74,0.28)';
    for (let r = 0; r < 4; r++) for (let k = 0; k < 4; k++) med(128 + k * 256 + (r % 2) * 128 - (r % 2 && k === 3 ? 1024 : 0), 128 + r * 256, 1.25);
    c.fillStyle = 'rgba(146,104,74,0.28)'; for (let r = 0; r < 4; r++) med(-128 + 1024, 128 + r * 256 + ((r % 2) ? 0 : 1e4), 1.25);
    c.fillStyle = 'rgba(120,90,60,0.16)'; for (let r = 0; r < 8; r++) for (let k = 0; k < 8; k++) { c.beginPath(); c.arc(k * 128 + 64 * (r % 2), r * 128 + 64, 5, 0, 7); c.fill(); }
    for (let i = 0; i < 60000; i++) { const v = Math.random(); c.fillStyle = `rgba(${v > 0.5 ? '255,250,235' : '70,55,40'},${0.025 + Math.random() * 0.04})`; c.fillRect(Math.random() * w, Math.random() * h, 1 + Math.random() * 3, 1); }
    c.fillStyle = 'rgba(90,70,50,0.10)'; c.fillRect(0, 0, 2, h); });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2.5, 1.1); t.userData.wallpaper = true; return t;
}
export function knitTex(col = '#a8322a', col2 = '#efe6d2') {
  const t = canvasTex(256, 256, (c, w, h) => { c.fillStyle = col; c.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 8) for (let x = 0; x < w; x += 8) { c.fillStyle = 'rgba(0,0,0,0.18)'; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 4, y + 8); c.lineTo(x + 8, y); c.stroke(); }
    c.fillStyle = col2; for (const y of [60, 180]) { c.fillRect(0, y, w, 14); for (let x = 0; x < w; x += 24) { c.fillRect(x, y - 12, 10, 10); c.fillRect(x + 12, y + 16, 10, 10); } }
    noiseFill(c, w, h, 18); });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}
export function fabricMat(hex, rough = 0.95) { const t = canvasTex(128, 128, (c, w, h) => { c.fillStyle = '#' + hex.toString(16).padStart(6, '0'); c.fillRect(0, 0, w, h);
  for (let i = 0; i < h; i += 2) { c.fillStyle = `rgba(0,0,0,${0.04 + Math.random() * 0.05})`; c.fillRect(0, i, w, 1); } for (let i = 0; i < w; i += 3) { c.fillStyle = 'rgba(255,255,255,0.04)'; c.fillRect(i, 0, 1, h); } noiseFill(c, w, h, 16); });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 3); return new THREE.MeshStandardMaterial({ map: t, roughness: rough }); }
export function photoTex(seedN) { return canvasTex(160, 200, (c, w, h) => { const sky = ['#9fc1e0', '#e8b48a', '#b8d0a0', '#c9c2e0'][seedN % 4]; c.fillStyle = sky; c.fillRect(0, 0, w, h);
  c.fillStyle = ['#4a6a3a', '#6a5040', '#3a5a6a'][seedN % 3]; c.fillRect(0, h * 0.62, w, h); for (let k = 0; k < 2 + (seedN % 3); k++) { const x = 30 + k * 45; c.fillStyle = '#f0d8b0'; c.fillRect(x, 70, 30, 30);
    c.fillStyle = ['#c0262b', '#2f5d9e', '#2a6a3a', '#e8c050'][(k + seedN) % 4]; c.fillRect(x - 6, 100, 42, 50); } noiseFill(c, w, h, 20); }); }
export function frostTex() { return canvasTex(512, 512, (c, w, h) => { c.clearRect(0, 0, w, h); const gr = c.createRadialGradient(w / 2, h / 2, w * 0.25, w / 2, h / 2, w * 0.72);
  gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(235,245,255,0.85)'); c.fillStyle = gr; c.fillRect(0, 0, w, h);
  c.strokeStyle = 'rgba(255,255,255,0.5)'; for (let i = 0; i < 140; i++) { const a = Math.random() * Math.PI * 2, r0 = w * (0.36 + Math.random() * 0.2); let x = w / 2 + Math.cos(a) * r0 * 1.1, y = h / 2 + Math.sin(a) * r0 * 1.1;
    c.beginPath(); c.moveTo(x, y); for (let s = 0; s < 5; s++) { x -= Math.cos(a) * 9 + (Math.random() - 0.5) * 10; y -= Math.sin(a) * 9 + (Math.random() - 0.5) * 10; c.lineTo(x, y); } c.stroke(); } }); }

// ---------- small props ----------
export function mug(g, x, y, z, col = 0xb3202a) { const m = std(col, 0.35); mesh(g, new THREE.CylinderGeometry(0.045, 0.04, 0.1, 18), m, [x, y + 0.05, z]);
  mesh(g, new THREE.TorusGeometry(0.03, 0.009, 8, 14, Math.PI), m, [x + 0.05, y + 0.05, z], { rot: [0, 0, -Math.PI / 2] });
  mesh(g, new THREE.CylinderGeometry(0.04, 0.04, 0.005, 16), std(0x5a3418, 0.2), [x, y + 0.092, z]); }
export function candle(g, x, y, z, h = 0.18, col = 0xf1ead8) { mesh(g, new THREE.CylinderGeometry(0.03, 0.03, h, 14), std(col, 0.55), [x, y + h / 2, z]);
  const f = mesh(g, new THREE.SphereGeometry(0.014, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffc060 }), [x, y + h + 0.02, z], { scl: [1, 1.9, 1], cast: false }); return f; }
export function books(g, x0, y, z, len, { depth = 0.22, rotY = 0 } = {}) { const cols = [0x7a1d22, 0x1f3a5a, 0x2a5c34, 0xb08a40, 0x5a3a6a, 0xd8cfb8, 0x3a2a20, 0x8a4a2a];
  const grp = new THREE.Group(); grp.position.set(x0, y, z); grp.rotation.y = rotY; g.add(grp); let x = 0;
  while (x < len) { const bw = 0.03 + rnd() * 0.04, bh = 0.2 + rnd() * 0.12; const lean = rnd() < 0.08 ? 0.25 : 0;
    const b = box(grp, [bw, bh, depth * (0.8 + rnd() * 0.2)], [x + bw / 2, bh / 2, 0], std(pick(cols), 0.75), { rot: [0, 0, lean] });
    if (rnd() < 0.5) box(grp, [bw + 0.002, 0.012, depth * 0.82], [x + bw / 2, bh * 0.82, 0], std(0xd8b860, 0.4, { metalness: 0.4 }));
    x += bw + 0.004; } return grp; }
export function plant(g, x, y, z, s = 1, { pot = 0x9a5a3a, leaf = 0x2f5a2a } = {}) { mesh(g, new THREE.CylinderGeometry(0.12 * s, 0.09 * s, 0.2 * s, 16), std(pot, 0.8), [x, y + 0.1 * s, z]);
  mesh(g, new THREE.CylinderGeometry(0.11 * s, 0.11 * s, 0.01, 16), std(0x2a1a10, 1), [x, y + 0.2 * s, z]);
  const lm = std(leaf, 0.7, { side: THREE.DoubleSide }); for (let i = 0; i < 22; i++) { const a = rnd() * Math.PI * 2, r = 0.05 + rnd() * 0.18;
    const l = mesh(g, new THREE.SphereGeometry(0.06 * s, 8, 6), lm, [x + Math.cos(a) * r * s, y + (0.25 + rnd() * 0.35) * s, z + Math.sin(a) * r * s], { scl: [1.6, 0.25, 0.7], rot: [rnd() - 0.5, a, rnd() - 0.5] }); } }
function poinsettia(g, x, y, z) { mesh(g, new THREE.CylinderGeometry(0.08, 0.06, 0.12, 14), std(0xd4a640, 0.3, { metalness: 0.6 }), [x, y + 0.06, z]);
  const red = std(0xb8121c, 0.65, { side: THREE.DoubleSide }); for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2 + rnd() * 0.3; mesh(g, new THREE.SphereGeometry(0.05, 8, 6), red, [x + Math.cos(a) * 0.08, y + 0.15 + rnd() * 0.04, z + Math.sin(a) * 0.08], { scl: [1.7, 0.22, 0.75], rot: [0, -a, 0.3] }); }
  mesh(g, new THREE.SphereGeometry(0.02, 8, 6), std(0xe8c050, 0.5), [x, y + 0.18, z]); }
export function garlandAlong(g, a, b, { sag = 0.18, n = 40, lights = true, berries = true } = {}) {
  const green = [std(0x1f4a2a, 0.9), std(0x2a5c34, 0.88), std(0x173d22, 0.9), std(0x355f2c, 0.9)], geo = new THREE.ConeGeometry(0.022, 0.12, 5); const out = [];
  for (let i = 0; i <= n; i++) { const t = i / n, p = new THREE.Vector3().lerpVectors(a, b, t); p.y -= sag * 4 * t * (1 - t);
    for (let k = 0; k < 7; k++) mesh(g, geo, pick(green), [p.x + (rnd() - 0.5) * 0.08, p.y + (rnd() - 0.5) * 0.07, p.z + (rnd() - 0.5) * 0.07], { rot: [rnd() * 6, rnd() * 6, rnd() * 6], cast: false });   // pine-needle sprigs
    if (berries && i % 3 === 0) mesh(g, new THREE.SphereGeometry(0.018, 6, 4), std(0xb3121c, 0.4), [p.x, p.y - 0.05, p.z + 0.05], { cast: false });
    if (lights && i % 2 === 1) out.push(mesh(g, new THREE.SphereGeometry(0.02, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffd08a }), [p.x, p.y - 0.06, p.z + 0.04], { scl: [1, 1.3, 1], cast: false })); }
  return out; }
export function frame(g, x, y, z, w, h, map, { rotY = 0, col = 0x3a2418 } = {}) { const f = new THREE.Group(); f.position.set(x, y, z); f.rotation.y = rotY; g.add(f);
  box(f, [w + 0.06, h + 0.06, 0.03], [0, 0, 0], std(col, 0.5)); const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map, roughness: 0.6 })); p.position.z = 0.017; f.add(p); return f; }

// ---------- the living room dressing ----------
export function dressLivingRoom(R) {
  const g = R.group, D = R.D, W = R.W, H = R.H, BZ = -D / 2;      // back wall face z = -3
  const wood = std(0x5a3a24, 0.6), darkWood = std(0x3a2418, 0.55), brass = std(0xc9a24a, 0.3, { metalness: 0.85 });
  const twinkle = []; let coffee = null;
  // wallpaper on the upper walls (in front of the plaster), panelled wainscot below
  const wp = new THREE.MeshStandardMaterial({ map: wallpaperTex(), roughness: 0.85 });
  for (const [w, pos, ry] of [[W, [0, (H + 1.05) / 2, BZ + 0.012], 0], [D + 7, [-W / 2 + 0.012, (H + 1.05) / 2, 3.5 / 1], Math.PI / 2]]) {
    const p = new THREE.Mesh(new THREE.PlaneGeometry(w, H - 1.05), wp); p.position.set(...pos); p.rotation.y = ry; p.receiveShadow = true; g.add(p); }
  for (let x = -W / 2 + 0.45; x < W / 2; x += 0.7) if (Math.abs(x - R.FX) > 1.45) box(g, [0.5, 0.62, 0.03], [x, 0.5, BZ + 0.05], std(0x6a4630, 0.55));
  for (let z = -D / 2 + 0.45; z < D / 2 + 6; z += 0.7) box(g, [0.03, 0.62, 0.5], [-W / 2 + 0.05, 0.5, z], std(0x6a4630, 0.55));
  // garlands + fairy lights along the first beams, mistletoe
  for (const z of [-D / 2 + 0.6, -D / 2 + 3.2]) twinkle.push(...garlandAlong(g, new THREE.Vector3(-W / 2 + 0.2, H - 0.26, z + 0.12), new THREE.Vector3(W / 2 - 0.2, H - 0.26, z + 0.12), { sag: 0.22, n: 46 }));
  { const m = new THREE.Group(); m.position.set(0.2, H - 0.6, -D / 2 + 1.9); g.add(m); box(m, [0.01, 0.35, 0.01], [0, 0.17, 0], std(0xb3121c, 0.5));
    for (let i = 0; i < 12; i++) mesh(m, new THREE.SphereGeometry(0.05, 7, 5), std(0x3a6a2a, 0.8), [(rnd() - 0.5) * 0.15, -(rnd()) * 0.15, (rnd() - 0.5) * 0.15], { scl: [1.5, 0.4, 0.7], rot: [rnd(), rnd(), rnd()] });
    for (let i = 0; i < 5; i++) mesh(m, new THREE.SphereGeometry(0.015, 6, 4), std(0xf2f0e8, 0.3), [(rnd() - 0.5) * 0.1, -0.05 - rnd() * 0.08, (rnd() - 0.5) * 0.1]);
    box(m, [0.12, 0.06, 0.03], [0, 0.02, 0], std(0xb3121c, 0.5)); }
  // mantel dressing: garland with lights, nutcrackers, brass clock, pine cones, more candles
  const MX = R.FX, MY = 1.74, MZ = BZ + 0.6;
  twinkle.push(...garlandAlong(g, new THREE.Vector3(MX - 1.45, MY + 0.02, MZ + 0.1), new THREE.Vector3(MX + 1.45, MY + 0.02, MZ + 0.1), { sag: 0.05, n: 34 }));
  for (const [dx, col] of [[-0.75, 0xb3202a], [0.75, 0x1f3a5a]]) { const n = new THREE.Group(); n.position.set(MX + dx, MY, MZ - 0.05); g.add(n);
    box(n, [0.09, 0.14, 0.07], [0, 0.07, 0], std(0x1a1a1a, 0.5)); box(n, [0.11, 0.16, 0.09], [0, 0.22, 0], std(col, 0.45)); box(n, [0.08, 0.08, 0.08], [0, 0.34, 0], std(0xf0d0b0, 0.6));
    box(n, [0.1, 0.1, 0.1], [0, 0.43, 0], std(col, 0.45)); box(n, [0.03, 0.03, 0.03], [0, 0.5, 0], brass); box(n, [0.12, 0.02, 0.1], [0, 0.155, 0], brass); }
  { const c = new THREE.Group(); c.position.set(MX + 0.25, MY + 0.17, MZ - 0.05); g.add(c); mesh(c, new THREE.CylinderGeometry(0.13, 0.13, 0.05, 28), brass, [0, 0, 0], { rot: [Math.PI / 2, 0, 0] });
    const face = canvasTex(128, 128, (cc, w) => { cc.fillStyle = '#efe6cf'; cc.beginPath(); cc.arc(64, 64, 60, 0, 7); cc.fill(); cc.fillStyle = '#1a1410'; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; cc.fillRect(64 + Math.cos(a) * 48 - 2, 64 + Math.sin(a) * 48 - 2, 4, 4); }
      cc.strokeStyle = '#1a1410'; cc.lineWidth = 4; cc.beginPath(); cc.moveTo(64, 64); cc.lineTo(64, 30); cc.moveTo(64, 64); cc.lineTo(88, 70); cc.stroke(); });
    const fp = new THREE.Mesh(new THREE.CircleGeometry(0.11, 28), new THREE.MeshStandardMaterial({ map: face, roughness: 0.5 })); fp.position.z = 0.026; c.add(fp); }
  for (let i = 0; i < 5; i++) mesh(g, new THREE.ConeGeometry(0.035, 0.08, 8), std(0x6a4024, 0.9), [MX - 0.45 + i * 0.06, MY + 0.08, MZ + 0.12], { rot: [Math.PI, rnd(), 0.3] });
  for (const dx of [-0.35, -0.25]) twinkle.push(candle(g, MX + dx, MY + 0.07, MZ - 0.02, 0.14 + rnd() * 0.1, 0xb3202a));
  // fireplace tools, log basket, screen
  { const t = new THREE.Group(); t.position.set(MX + 1.55, 0, BZ + 0.75); g.add(t); mesh(t, new THREE.CylinderGeometry(0.12, 0.14, 0.03, 18), darkWood, [0, 0.015, 0]);
    mesh(t, new THREE.CylinderGeometry(0.012, 0.012, 0.8, 8), std(0x1a1a1a, 0.4, { metalness: 0.8 }), [0, 0.4, 0]);
    for (let i = 0; i < 4; i++) { const a = i / 4 * 6.28; mesh(t, new THREE.CylinderGeometry(0.008, 0.008, 0.7, 6), std(0x1a1a1a, 0.4, { metalness: 0.8 }), [Math.cos(a) * 0.06, 0.38, Math.sin(a) * 0.06], { rot: [Math.sin(a) * 0.1, 0, -Math.cos(a) * 0.1] }); }
    mesh(t, new THREE.SphereGeometry(0.025, 10, 8), brass, [0, 0.82, 0]); }
  { const b = new THREE.Group(); b.position.set(MX - 1.6, 0, BZ + 0.85); g.add(b); mesh(b, new THREE.CylinderGeometry(0.3, 0.25, 0.32, 20, 1, true), std(0x8a6a40, 0.9, { side: THREE.DoubleSide }), [0, 0.16, 0]);
    for (let i = 0; i < 7; i++) mesh(b, new THREE.CylinderGeometry(0.055, 0.06, 0.55, 10), std(0x6a4a30, 0.95), [(rnd() - 0.5) * 0.3, 0.3 + rnd() * 0.1, (rnd() - 0.5) * 0.2], { rot: [Math.PI / 2, rnd() * 0.6, 0] }); }
  { const s = new THREE.Group(); s.position.set(MX, 0, BZ + 0.98); g.add(s); const iron = std(0x161616, 0.45, { metalness: 0.8 });
    for (let i = 0; i <= 12; i++) mesh(s, new THREE.CylinderGeometry(0.006, 0.006, 0.7, 6), iron, [-0.66 + i * 0.11, 0.35, 0]);
    for (const y of [0.05, 0.68]) box(s, [1.36, 0.025, 0.025], [0, y, 0], iron); mesh(s, new THREE.TorusGeometry(0.12, 0.01, 6, 20, Math.PI), iron, [0, 0.68, 0]); }
  // second shelf unit on the back wall between the fireplace and the tree: plates, jars, mugs, little houses, candles
  { const sh = new THREE.Group(); sh.position.set(1.05, 0, BZ + 0.2); g.add(sh);
    box(sh, [0.9, 2.3, 0.32], [0, 1.15, 0], std(0x4a2e1c, 0.6)); box(sh, [0.84, 2.2, 0.02], [0, 1.15, -0.14], std(0x6a4a34, 0.7));
    for (let s = 0; s < 5; s++) { const y = 0.28 + s * 0.46; box(sh, [0.84, 0.025, 0.3], [0, y, 0.01], std(0x5a3a24, 0.6));
      if (s === 0) books(sh, -0.4, y + 0.013, 0.02, 0.8);
      if (s === 1) for (let i = 0; i < 4; i++) { const pl = mesh(sh, new THREE.CylinderGeometry(0.09, 0.09, 0.012, 24), std(0xf2eee4, 0.3), [-0.3 + i * 0.2, y + 0.1, -0.08], { rot: [Math.PI / 2 - 0.15, 0, 0] });
        mesh(sh, new THREE.TorusGeometry(0.07, 0.006, 6, 24), std(0x2f5d9e, 0.3), [-0.3 + i * 0.2, y + 0.1, -0.072], { rot: [-0.15, 0, 0] }); }
      if (s === 2) for (let i = 0; i < 4; i++) { const jx = -0.3 + i * 0.2; mesh(sh, new THREE.CylinderGeometry(0.05, 0.05, 0.16, 14), new THREE.MeshPhysicalMaterial({ color: 0xdfe8e0, roughness: 0.1, transparent: true, opacity: 0.55 }), [jx, y + 0.09, 0]);
        mesh(sh, new THREE.CylinderGeometry(0.045, 0.045, 0.1, 14), std(pick([0xb3202a, 0xd8a040, 0x6a3a1a, 0xe8d8b0]), 0.8), [jx, y + 0.06, 0]); mesh(sh, new THREE.CylinderGeometry(0.052, 0.052, 0.025, 14), std(0x8a6a40, 0.6), [jx, y + 0.18, 0]); }
      if (s === 3) { for (let i = 0; i < 3; i++) { const hx = -0.28 + i * 0.26; box(sh, [0.12, 0.1, 0.1], [hx, y + 0.06, 0], std(pick([0xe8d8b0, 0xb3202a, 0x8fa6c0]), 0.7));
        const rf = mesh(sh, new THREE.ConeGeometry(0.1, 0.08, 4), std(0xf4f6fa, 0.8), [hx, y + 0.15, 0], { rot: [0, Math.PI / 4, 0] }); rf.scale.set(0.95, 1, 0.75);
        twinkle.push(mesh(sh, new THREE.BoxGeometry(0.03, 0.03, 0.005), new THREE.MeshBasicMaterial({ color: 0xffc070 }), [hx, y + 0.06, 0.052], { cast: false })); } }
      if (s === 4) { for (const i of [0, 1, 2]) mug(sh, -0.28 + i * 0.25, y + 0.012, 0, [0xb3202a, 0x2a6a3a, 0xf2eee4][i]); } } }
  // sconces either side of the chimney (warm practicals)
  const sconces = [];
  for (const dx of [-1.6, 1.6]) { const s = new THREE.Group(); s.position.set(MX + dx, 2.35, BZ + 0.04); g.add(s); box(s, [0.08, 0.18, 0.04], [0, 0, 0.02], brass);
    const shade = mesh(s, new THREE.CylinderGeometry(0.07, 0.1, 0.15, 16, 1, true), new THREE.MeshStandardMaterial({ color: 0xf3e3c0, roughness: 0.9, emissive: 0xffc070, emissiveIntensity: 0.6, side: THREE.DoubleSide }), [0, 0.12, 0.14]);
    const l = new THREE.PointLight(0xffb870, 0, 4, 1.8); l.position.set(0, 0.1, 0.25); s.add(l); sconces.push(l); }
  // family photos on the left wall, a mirror, a wall clock on the back wall's right
  for (let i = 0; i < 7; i++) { const fx = -1.2 + (i % 4) * 0.55 + (i > 3 ? 0.27 : 0), fy = 2.0 + (i > 3 ? 0.55 : 0); const w = 0.28 + rnd() * 0.12, h = 0.34 + rnd() * 0.1;
    frame(g, -W / 2 + 0.03, fy, fx + 1.8, w, h, photoTex(i), { rotY: Math.PI / 2, col: pick([0x3a2418, 0xc9a24a, 0x1a1a1a, 0xe8e2d6]) }); }
  { const c = new THREE.Group(); c.position.set(3.35, 2.65, BZ + 0.04); g.add(c); mesh(c, new THREE.CylinderGeometry(0.24, 0.24, 0.05, 32), darkWood, [0, 0, 0.02], { rot: [Math.PI / 2, 0, 0] });
    const face = canvasTex(256, 256, (cc) => { cc.fillStyle = '#efe6cf'; cc.beginPath(); cc.arc(128, 128, 120, 0, 7); cc.fill(); cc.fillStyle = '#1a1410'; cc.font = 'bold 30px serif'; cc.textAlign = 'center'; cc.textBaseline = 'middle';
      for (let i = 1; i <= 12; i++) { const a = i / 12 * 6.283 - 1.571; cc.fillText(['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'][i - 1], 128 + Math.cos(a) * 95, 128 + Math.sin(a) * 95); }
      cc.strokeStyle = '#1a1410'; cc.lineWidth = 6; cc.beginPath(); cc.moveTo(128, 128); cc.lineTo(128, 50); cc.moveTo(128, 128); cc.lineTo(140, 60); cc.stroke(); });
    const fp = new THREE.Mesh(new THREE.CircleGeometry(0.21, 32), new THREE.MeshStandardMaterial({ map: face, roughness: 0.5 })); fp.position.z = 0.05; c.add(fp); }
  // couch (foreground left, facing the fire) with cushions + knit blanket, coffee table with milk + cookies, poinsettia
  { const c = new THREE.Group(); c.position.set(-2.75, 0, 1.6); c.rotation.y = 0.55 + Math.PI; g.add(c); const fab = fabricMat(0x3e4e66);
    box(c, [2.0, 0.42, 0.9], [0, 0.3, 0], fab); box(c, [2.0, 0.6, 0.22], [0, 0.75, 0.36], fab); for (const s of [-1, 1]) box(c, [0.22, 0.6, 0.9], [s * 1.0, 0.45, 0], fab);
    for (const s of [-0.48, 0.48]) box(c, [0.95, 0.14, 0.72], [s, 0.58, -0.05], fabricMat(0x4a5c78));
    for (const [s, col] of [[-0.7, 0xb3202a], [0.65, 0xe8d8b0]]) box(c, [0.4, 0.38, 0.12], [s, 0.82, 0.18], fabricMat(col), { rot: [0.25, 0, s * 0.2] });
    const kn = new THREE.MeshStandardMaterial({ map: knitTex(), roughness: 0.97 }); kn.map.repeat.set(2, 1);
    box(c, [0.7, 0.03, 0.8], [0.2, 0.67, -0.05], kn, { rot: [0, 0.2, 0.05] }); box(c, [0.7, 0.5, 0.03], [0.25, 0.42, -0.47], kn, { rot: [0.1, 0.2, 0] });
    for (const [sx, sz] of [[-0.9, -0.38], [0.9, -0.38], [-0.9, 0.38], [0.9, 0.38]]) mesh(c, new THREE.CylinderGeometry(0.03, 0.02, 0.1, 8), darkWood, [sx, 0.05, sz]); }
  { const t = new THREE.Group(); t.position.set(-1.05, 0, 1.35); t.rotation.y = 0.3; t.name = 'coffeeTable'; g.add(t); coffee = t; box(t, [1.2, 0.06, 0.65], [0, 0.42, 0], std(0x6a4a30, 0.45));
    box(t, [1.1, 0.03, 0.55], [0, 0.12, 0], std(0x5a3a24, 0.6)); for (const [sx, sz] of [[-0.55, -0.28], [0.55, -0.28], [-0.55, 0.28], [0.55, 0.28]]) box(t, [0.06, 0.42, 0.06], [sx, 0.21, sz], darkWood);
    mesh(t, new THREE.CylinderGeometry(0.16, 0.16, 0.012, 28), std(0xf2eee4, 0.3), [-0.25, 0.456, 0.05]);
    for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28; mesh(t, new THREE.CylinderGeometry(0.035, 0.035, 0.012, 14), std(0xb07a40, 0.85), [-0.25 + Math.cos(a) * 0.08, 0.468 + (i % 2) * 0.01, 0.05 + Math.sin(a) * 0.08], { rot: [rnd() * 0.2, 0, rnd() * 0.2] }); }
    mesh(t, new THREE.CylinderGeometry(0.035, 0.03, 0.15, 14), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.1, transparent: true, opacity: 0.5 }), [-0.02, 0.525, -0.1]);
    mesh(t, new THREE.CylinderGeometry(0.031, 0.027, 0.11, 14), std(0xf6f4ee, 0.4), [-0.02, 0.505, -0.1]);
    poinsettia(t, 0.3, 0.45, -0.2); books(t, 0.15, 0.135, 0.0, 0.3, { depth: 0.2 }); mug(t, 0.4, 0.45, 0.12, 0x2a6a3a); }
  // plant by the window, a candle + wreath in the window, frost on the glass
  plant(g, W / 2 - 0.45, 0, 1.2, 1.6);
  { const fr = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.8), new THREE.MeshBasicMaterial({ map: frostTex(), transparent: true, depthWrite: false, opacity: 0.8 }));
    fr.rotation.y = -Math.PI / 2; fr.position.set(W / 2 + 0.04, R.window.y, R.window.z); g.add(fr);
    const wr = mesh(g, new THREE.TorusGeometry(0.28, 0.08, 10, 28), std(0x1f4a2a, 0.9), [W / 2 - 0.12, R.window.y + 0.35, R.window.z], { rot: [0, Math.PI / 2, 0] });
    for (let i = 0; i < 10; i++) { const a = i / 10 * 6.28; mesh(g, new THREE.SphereGeometry(0.025, 8, 6), std(0xb3121c, 0.4), [W / 2 - 0.16, R.window.y + 0.35 + Math.sin(a) * 0.28, R.window.z + Math.cos(a) * 0.28]); }
    box(g, [0.04, 0.12, 0.18], [W / 2 - 0.16, R.window.y + 0.05, R.window.z], std(0xb3202a, 0.5));
    twinkle.push(candle(g, W / 2 - 0.15, 0.94, R.window.z - 0.6, 0.2)); twinkle.push(candle(g, W / 2 - 0.15, 0.94, R.window.z + 0.6, 0.2)); }
  // toy train around the tree, wrapping paper + ribbons on the floor (morning), a teddy bear, a stack of board games
  { const T = new THREE.Group(); T.position.set(2.55, 0, -1.6); g.add(T); const rail = std(0x8a8a90, 0.3, { metalness: 0.8 });
    const curve = new THREE.EllipseCurve(0, 0, 1.25, 0.9); const pts = curve.getPoints(80);
    for (const o of [-0.04, 0.04]) { const tube = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(p.x * (1 + o / 1.2), 0.015, p.y * (1 + o / 0.9))), true), 120, 0.007, 5, true); mesh(T, tube, rail, [0, 0, 0]); }
    for (let i = 0; i < 40; i++) { const p = pts[i * 2]; box(T, [0.12, 0.01, 0.025], [p.x, 0.006, p.y], darkWood, { rot: [0, -Math.atan2(p.y, p.x), 0] }); }
    const cars = [[0xb3202a, 0.14], [0x1f3a5a, 0.12], [0x2a6a3a, 0.12]]; cars.forEach(([col, len], i) => { const p = curve.getPoint(0.1 + i * 0.045), a = curve.getTangent(0.1 + i * 0.045);
      const car = box(T, [len, 0.08, 0.07], [p.x, 0.06, p.y], std(col, 0.4), { rot: [0, -Math.atan2(a.y, a.x), 0] });
      if (i === 0) mesh(T, new THREE.CylinderGeometry(0.02, 0.025, 0.06, 10), std(0x1a1a1a, 0.4), [p.x, 0.12, p.y]); }); }
  const paper = [];
  for (let i = 0; i < 9; i++) { const pp = mesh(g, new THREE.PlaneGeometry(0.3 + rnd() * 0.2, 0.25 + rnd() * 0.15, 4, 4), std(pick([0xb3202a, 0x2a6a3a, 0xe8c050, 0x2f5d9e]), 0.5, { side: THREE.DoubleSide }),
    [1.0 + rnd() * 1.6, 0.02 + rnd() * 0.03, -0.6 + rnd() * 1.2], { rot: [-Math.PI / 2 + (rnd() - 0.5) * 0.5, 0, rnd() * 3], cast: false });
    const pos = pp.geometry.attributes.position; for (let k = 0; k < pos.count; k++) pos.setZ(k, (rnd() - 0.5) * 0.05); pp.geometry.computeVertexNormals(); paper.push(pp); }
  { const b = new THREE.Group(); b.position.set(3.4, 0, -0.35); b.rotation.y = -0.6; g.add(b); const fur = std(0x8a5a30, 1);
    mesh(b, new THREE.SphereGeometry(0.16, 16, 12), fur, [0, 0.16, 0], { scl: [1, 1.1, 0.9] }); mesh(b, new THREE.SphereGeometry(0.12, 16, 12), fur, [0, 0.4, 0]);
    for (const s of [-1, 1]) { mesh(b, new THREE.SphereGeometry(0.045, 10, 8), fur, [s * 0.09, 0.5, 0]); mesh(b, new THREE.SphereGeometry(0.06, 10, 8), fur, [s * 0.15, 0.2, 0.06], { scl: [0.8, 1.2, 0.8] }); mesh(b, new THREE.SphereGeometry(0.018, 8, 6), std(0x111111, 0.3), [s * 0.04, 0.43, 0.105]); }
    mesh(b, new THREE.SphereGeometry(0.045, 10, 8), std(0xd8b080, 1), [0, 0.37, 0.09]); box(b, [0.2, 0.04, 0.04], [0, 0.31, 0.06], std(0xb3202a, 0.6)); }
  for (let i = 0; i < 3; i++) box(g, [0.5, 0.06, 0.35], [-3.6, 0.03 + i * 0.065, 3.0], std([0xb3202a, 0x1f3a5a, 0xe8c050][i], 0.6), { rot: [0, rnd() * 0.3, 0] });
  // an armchair throw + a dog bed by the fire with a little dog bone
  { const db = mesh(g, new THREE.TorusGeometry(0.32, 0.12, 10, 24), fabricMat(0x8a6a50), [MX + 1.9, 0.1, BZ + 1.6], { rot: [Math.PI / 2, 0, 0] }); mesh(g, new THREE.CylinderGeometry(0.3, 0.3, 0.06, 24), fabricMat(0xb89a78), [MX + 1.9, 0.04, BZ + 1.6]); }
  return { twinkle, sconces, paper, coffee };
}

// ---------- the street dressing ----------
function nightSky() {
  return canvasTex(1024, 1820, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#04070f'); gr.addColorStop(0.55, '#0b1630'); gr.addColorStop(0.85, '#1c2a48'); gr.addColorStop(1, '#2a3550');
    c.fillStyle = gr; c.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { const y = Math.pow(Math.random(), 1.6) * h * 0.8, s = Math.random() < 0.06 ? 2.2 : 1.1; c.fillStyle = `rgba(255,255,255,${0.35 + Math.random() * 0.6})`; c.fillRect(Math.random() * w, y, s, s); }
    for (let i = 0; i < 5; i++) { c.fillStyle = 'rgba(120,140,180,0.07)'; c.beginPath(); c.ellipse(Math.random() * w, h * (0.3 + Math.random() * 0.4), 300, 40, 0, 0, 7); c.fill(); } });
}
export function dressStreet(ST, scene, SZ) {
  const g = ST.group, ice = new THREE.MeshPhysicalMaterial({ color: 0xdff0ff, roughness: 0.05, transmission: 0.0, transparent: true, opacity: 0.8 });
  const snowM = ST.snowM;
  // icicles under every eave, snow caps on window sills already; add wreaths' lights, yard snowmen, candy canes, reindeer, footprints of snow piles
  g.traverse(o => { if (o.isGroup && o.parent === g && o.children.length > 30) { const hg = o, w = 7, h = 4.5; } });
  const houses = []; g.children.forEach(o => { if (o.isGroup && o.children.length > 40) houses.push(o); });
  const cane = canvasTex(64, 256, (c, w, h) => { c.fillStyle = '#f4f2ee'; c.fillRect(0, 0, w, h); c.fillStyle = '#c0141c'; for (let y = -64; y < h; y += 40) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y + 32); c.lineTo(w, y + 52); c.lineTo(0, y + 20); c.fill(); } });
  cane.wrapS = cane.wrapT = THREE.RepeatWrapping; const caneM = new THREE.MeshStandardMaterial({ map: cane, roughness: 0.4 });
  const reinM = new THREE.MeshBasicMaterial({ color: 0xfff2d0 }), wireM = new THREE.MeshStandardMaterial({ color: 0x1c2a1c, roughness: 0.6 });
  houses.forEach((hg, hi) => {
    const box3 = new THREE.Box3().setFromObject(hg); const hw = (box3.max.x - box3.min.x), front = 3;
    // icicles: a row of thin cones under the front eave
    for (let x = -3.2; x < 3.2; x += 0.13 + rnd() * 0.1) { const len = 0.08 + rnd() * 0.3; mesh(hg, new THREE.ConeGeometry(0.018, len, 6), ice, [x, 4.25 - len / 2 + rnd() * 0.3 * 0, front + 0.36], { rot: [Math.PI, 0, 0], cast: false }); }
    // candy canes along the path, a snowman or light-up reindeer in the yard
    if (false) for (let k = 0; k < 4; k++) { const z = front + 1.0 + k * 0.7; for (const sx of [-0.85, 0.85]) {   // v7 (Harish): no candy canes along the path const px = 1.6 + sx; mesh(hg, new THREE.CylinderGeometry(0.03, 0.03, 0.6, 10), caneM, [px, 0.3, z]);
      mesh(hg, new THREE.TorusGeometry(0.08, 0.03, 8, 12, Math.PI), caneM, [px + 0.08 * Math.sign(sx), 0.6, z], { rot: [0, 0, 0] }); } }
    if (hi % 2 === 0) { const s = new THREE.Group(); s.position.set(3.15, 0, front + 1.9);   /* v10 (Harish F1601): snowman/reindeer moved to the side lawn as decoration, clear of the gift tree */ hg.add(s); mesh(s, new THREE.SphereGeometry(0.42, 18, 14), snowM, [0, 0.38, 0]); mesh(s, new THREE.SphereGeometry(0.3, 18, 14), snowM, [0, 0.95, 0]); mesh(s, new THREE.SphereGeometry(0.21, 16, 12), snowM, [0, 1.38, 0]);
      for (const ex of [-0.07, 0.07]) mesh(s, new THREE.SphereGeometry(0.025, 8, 6), std(0x111111, 0.6), [ex, 1.43, 0.19]); mesh(s, new THREE.ConeGeometry(0.035, 0.18, 8), std(0xf08020, 0.6), [0, 1.38, 0.27], { rot: [Math.PI / 2, 0, 0] });
      mesh(s, new THREE.TorusGeometry(0.2, 0.05, 8, 16), std([0xb3202a, 0x2f5d9e, 0x2a6a3a][hi % 3], 0.9), [0, 1.2, 0], { rot: [Math.PI / 2, 0, 0] }); }
    else { const r = new THREE.Group(); r.position.set(3.1, 0, front + 1.9); r.rotation.y = -0.5; hg.add(r);
      const seg = (a, b) => { const d = new THREE.Vector3().subVectors(b, a); const m = mesh(r, new THREE.CylinderGeometry(0.012, 0.012, d.length(), 5), reinM, [(a.x + b.x) / 2, (a.y + b.y) / 2, (a.z + b.z) / 2], { cast: false }); m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); };
      const V = (x, y, z = 0) => new THREE.Vector3(x, y, z); [[V(-0.4, 0.75), V(0.35, 0.75)], [V(-0.4, 0.75), V(-0.4, 0)], [V(0.3, 0.75), V(0.3, 0)], [V(0.35, 0.75), V(0.5, 1.15)], [V(0.5, 1.15), V(0.72, 1.1)], [V(0.5, 1.15), V(0.45, 1.45)], [V(0.45, 1.45), V(0.6, 1.6)], [V(0.45, 1.45), V(0.32, 1.62)], [V(-0.4, 0.75), V(-0.55, 0.9)]].forEach(([a, b]) => seg(a, b)); }
    // a lit garland on the fence + snow piles along it
    // v5 (Harish): real string lights on a sagging dark-green wire from post to post, none across the gate opening
    for (const [xa, xb] of [[-3.9, 0.55], [2.65, 3.9]]) { const n = Math.round((xb - xa) / 0.3), pts = [];
      for (let k = 0; k <= 40; k++) { const u = k / 40, seg = (u * n) % 1; pts.push(new THREE.Vector3(xa + (xb - xa) * u, 0.95 - 0.07 * Math.sin(seg * Math.PI), front + 3.6)); }
      mesh(hg, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 160, 0.006, 5), wireM, [0, 0, 0], { cast: false });
      for (let k = 0; k < n; k++) { const x = xa + (xb - xa) * (k + 0.5) / n, y = 0.95 - 0.07, col = [0xff3b30, 0x34c759, 0xffcc00, 0x0a84ff][(k + hi) % 4];
        mesh(hg, new THREE.CylinderGeometry(0.011, 0.011, 0.03, 8), wireM, [x, y - 0.015, front + 3.6], { cast: false });
        mesh(hg, new THREE.SphereGeometry(0.022, 10, 8), new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 0.9, roughness: 0.2 }), [x, y - 0.055, front + 3.6], { scl: [1, 1.45, 1], cast: false }); } }
    for (let k = 0; k < 6; k++) mesh(hg, new THREE.SphereGeometry(0.4 + rnd() * 0.3, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), snowM, [-4 + rnd() * 8, 0, front + 3.3 + rnd() * 0.5], { scl: [1.4, 0.45, 0.8], cast: false });
  });
  // footprint trail in the snow along the sidewalk (shallow darker ovals raised 2 cm: no z-fight)
  const fpM = new THREE.MeshStandardMaterial({ color: 0xc6cfdc, roughness: 1 });
  for (let i = 0; i < 70; i++) { const x = -30 + i * 0.6, z = 4.9 + (i % 2 ? 0.14 : -0.14); mesh(g, new THREE.CircleGeometry(0.07, 10), fpM, [x, 0.02, z], { rot: [-Math.PI / 2, 0, 0], scl: [1.6, 1, 1], cast: false }); }
  // the night sky: deep blue gradient with stars, a crisp moon (no glow haze)
  const sky = nightSky(); const moon = mesh(scene, new THREE.SphereGeometry(2.2, 32, 16), new THREE.MeshBasicMaterial({ color: 0xf2f4ff }), [-40, 30, SZ - 70], { cast: false });
  return { sky, moon };
}

// ---------- cinematic character light: soft key + cool rim, aimed per shot ----------
export function charLights(scene) {
  const key = new THREE.SpotLight(0xfff0e0, 0, 9, 0.55, 0.9, 1.4); const rim = new THREE.SpotLight(0xbfd6ff, 0, 9, 0.6, 0.8, 1.4);
  key.castShadow = false; rim.castShadow = false; scene.add(key, key.target, rim, rim.target);
  return { key, rim, aim(target, { keyFrom = [2, 2.4, 3], rimFrom = [-1.5, 2.6, -2.5], keyI = 18, rimI = 22, keyCol = 0xfff0e0, rimCol = 0xbfd6ff } = {}) {
    const t = new THREE.Vector3(...target); key.position.set(t.x + keyFrom[0], t.y + keyFrom[1], t.z + keyFrom[2]); key.target.position.copy(t); key.intensity = keyI; key.color.set(keyCol);
    rim.position.set(t.x + rimFrom[0], t.y + rimFrom[1], t.z + rimFrom[2]); rim.target.position.copy(t); rim.intensity = rimI; rim.color.set(rimCol); key.target.updateMatrixWorld(); rim.target.updateMatrixWorld(); },
    off() { key.intensity = rim.intensity = 0; } };
}
