// Sets for Short #4 "The Red Chalk" (SensBlox-style world: photo-real textures, overgrown and abandoned, fog, a ruined skyline).
// Street-local layout: road along X at z = 0, our house on the north side at x = 0 (front faces +Z, the road).
// Every house has a white chalk circle around it (the town's rule). Zombies stop at those lines.
import * as THREE from 'three';
import { pbr, grassField } from '../lib/look.js';

export const OURS = [0, -11];            // our house centre (x, z)
export const HOUSE_D = 7;
export const CIRCLE_R = 6.0;             // chalk loop half-depth (z); it is stretched 1.25x along x to wrap the whole house
export const CIRCLE_SX = 1.25;
export const TOWN_K = 1.5;               // the whole town is built at 1/1.5 and scaled up: Roblox-true proportions (doors ~1.4x a character)
let seed = 41; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const std = (color, roughness = 0.85, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...extra });
function box(g, size, pos, mat, { rotY = 0, rotX = 0, rotZ = 0, cast = true, receive = true } = {}) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(...size), mat);
  m.position.set(...pos); m.rotation.set(rotX, rotY, rotZ); m.castShadow = cast; m.receiveShadow = receive; g.add(m); return m;
}
export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}

// ---------- chalk ----------
// A hand-drawn chalk ring: a rough band with grainy gaps-free coverage (kids redraw it every morning).
export function chalkRing(r, { color = '#f4f2ea', width = 0.16, wobble = 0.12, seed: s0 = 1, broken = 0 } = {}) {
  let s = s0 * 7919 + 13; const rr = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const N = 2048, tex = canvasTex(N, N, (g) => {
    const c = N / 2, px = N / 2 / (r + 0.6);
    for (let pass = 0; pass < 3; pass++) {
      g.beginPath();
      const ph1 = rr() * 6.28, ph2 = rr() * 6.28;
      for (let k = 0; k <= 720; k++) {
        const a = k / 720 * Math.PI * 2;
        const rad = (r + Math.sin(a * 3 + ph1) * wobble * 0.6 + Math.sin(a * 7 + ph2) * wobble * 0.3 + (pass - 1) * width * 0.25) * px;
        const x = c + Math.cos(a) * rad, y = c + Math.sin(a) * rad; k ? g.lineTo(x, y) : g.moveTo(x, y);
      }
      g.strokeStyle = color; g.globalAlpha = 0.55; g.lineWidth = width * px * (0.55 + pass * 0.15); g.lineCap = 'round'; g.stroke();
    }
    g.globalAlpha = 1;
    // chalk grain: punch tiny holes
    g.globalCompositeOperation = 'destination-out';
    for (let i = 0; i < 26000; i++) { const x = rr() * N, y = rr() * N; g.fillStyle = `rgba(0,0,0,${0.25 + rr() * 0.6})`; g.fillRect(x, y, 2 + rr() * 2, 2 + rr() * 2); }
    if (broken > 0) for (let i = 0; i < broken; i++) {   // washed-out gaps (rain)
      const a = rr() * 6.28, rad = r * px; g.beginPath(); g.arc(c + Math.cos(a) * rad, c + Math.sin(a) * rad, (0.4 + rr() * 0.8) * px, 0, 6.28); g.fill();
    }
    g.globalCompositeOperation = 'source-over';
  });
  const m = new THREE.Mesh(new THREE.PlaneGeometry((r + 0.6) * 2, (r + 0.6) * 2),
    new THREE.MeshStandardMaterial({ map: tex, transparent: true, alphaTest: 0.08, roughness: 1, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));
  m.rotation.x = -Math.PI / 2; m.receiveShadow = true; m.renderOrder = 2;
  // animatable: prog 0..1 drawn fraction starting at `start` (radians, ring-local: +x right, -z up), plus one gap
  const u = { prog: { value: 1 }, start: { value: 0 }, gapC: { value: 0 }, gapW: { value: 0 } };
  m.material.onBeforeCompile = (sh) => {
    Object.assign(sh.uniforms, u);
    sh.fragmentShader = 'uniform float prog, start, gapC, gapW;\n' + sh.fragmentShader.replace('#include <map_fragment>',
      `float aa = atan(vMapUv.y - 0.5, vMapUv.x - 0.5);
       float fr = mod(aa - start + 12.56637, 6.28318) / 6.28318;
       if (fr > prog + 0.0005) discard;
       float ga = mod(aa - gapC + 9.42478, 6.28318) - 3.14159;
       if (abs(ga) < gapW) discard;
       #include <map_fragment>`);
  };
  m.userData.u = u;
  return m;
}
// ring-local angle of a world point (x, z) on a ring centred at (cx, cz) stretched sx along x
export const ringAngle = (cx, cz, x, z, sx = 1.25) => Math.atan2(-(z - cz), (x - cx) / sx);

// A chalk drawing on the ground (Mom's red pictures). kind: house | heart | school | roof | arrow | family
export function chalkDrawing(kind, { color = '#d8332e', size = 1.4, seed: s0 = 3 } = {}) {
  const N = 1024;
  const tex = canvasTex(N, N, (g) => {
    g.strokeStyle = color; g.fillStyle = color; g.lineWidth = 26; g.lineCap = 'round'; g.lineJoin = 'round'; g.globalAlpha = 0.9;
    // v4.5 (Harish F628: "Mia's drawings are very artificial"): hand-drawn chalk, not clip-art. Every stroke is resampled and bent by a slow
    // wobble, drawn twice (a firm pass + a lighter, offset re-trace like a kid going over it again), with uneven width; circles never close
    // exactly (the end runs past the start) and come out a little lumpy.
    let ws = s0 * 7919 + 17; const wr = () => (ws = (ws * 16807) % 2147483647) / 2147483647;
    const wob = (pts, A) => { const out = [], p1 = wr() * 6.28, p2 = wr() * 6.28, f1 = 0.012 + wr() * 0.01, f2 = 0.03 + wr() * 0.02; let d = 0;
      for (let i = 0; i < pts.length - 1; i++) { const [x0, y0] = pts[i], [x1, y1] = pts[i + 1], len = Math.hypot(x1 - x0, y1 - y0), n = Math.max(1, Math.ceil(len / 10));
        for (let k = 0; k < n; k++) { const f = k / n, x = x0 + (x1 - x0) * f, y = y0 + (y1 - y0) * f, q = d + len * f;
          out.push([x + A * (Math.sin(q * f1 + p1) + 0.4 * Math.sin(q * f2 + p2)), y + A * (Math.cos(q * f1 * 0.9 + p2) + 0.4 * Math.sin(q * f2 * 1.1 + p1))]); }
        d += len; }
      const e = pts[pts.length - 1]; out.push([e[0] + A * Math.sin(d * f1 + p1), e[1] + A * Math.cos(d * f1 * 0.9 + p2)]); return out; };
    const path = (pts) => { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); };
    const hand = (pts) => { const w0 = g.lineWidth, a0 = g.globalAlpha, A = 4 + w0 * 0.12;
      g.lineWidth = w0 * (0.85 + wr() * 0.3); path(wob(pts, A));
      g.globalAlpha = a0 * 0.55; g.lineWidth = w0 * (0.45 + wr() * 0.2); const ox = (wr() - 0.5) * w0 * 0.5, oy = (wr() - 0.5) * w0 * 0.5;
      path(wob(pts.map(([x, y]) => [x + ox, y + oy]), A * 1.2)); g.lineWidth = w0; g.globalAlpha = a0; };
    const L = (pts) => hand(pts);
    const O = (x, y, r) => { const a0 = wr() * 6.28, over = 0.25 + wr() * 0.35, n = Math.max(12, Math.ceil(r / 4)), sq = 0.9 + wr() * 0.2, lump = wr() * 6.28, pts = [];
      for (let i = 0; i <= n; i++) { const a = a0 + (6.28 + over) * i / n, rr2 = r * (1 + 0.06 * Math.sin(a * 2 + lump) + 0.04 * (i / n)); pts.push([x + Math.cos(a) * rr2 * sq, y + Math.sin(a) * rr2 / sq]); }
      hand(pts); };
    const person = (x, h, kid = false) => { const k = kid ? 0.75 : 1; O(x, 700 - 300 * k, 42 * k); L([[x, 742 - 300 * k], [x, 860 - 120 * (1 - k)]]);
      L([[x - 60 * k, 600 - 60 * (1 - k)], [x + 60 * k, 600 - 60 * (1 - k)]]); L([[x, 860 - 120 * (1 - k)], [x - 45 * k, 960]]); L([[x, 860 - 120 * (1 - k)], [x + 45 * k, 960]]); };
    if (kind === 'house') { L([[260, 520], [260, 860], [700, 860], [700, 520]]); L([[200, 540], [480, 260], [760, 540]]); L([[420, 860], [420, 700], [520, 700], [520, 860]]);
      L([[840, 860], [840, 700]]); for (let k = 0; k < 5; k++) { const a = k / 5 * 6.28; O(840 + Math.cos(a) * 34, 660 + Math.sin(a) * 34, 24); } }
    if (kind === 'heart') { g.beginPath(); g.moveTo(512, 860); g.bezierCurveTo(120, 600, 230, 230, 512, 420); g.bezierCurveTo(794, 230, 904, 600, 512, 860); g.stroke();
      g.beginPath(); g.arc(440, 520, 14, 0, 6.28); g.arc(584, 520, 14, 0, 6.28); g.fill(); g.beginPath(); g.arc(512, 600, 90, 0.2, Math.PI - 0.2); g.stroke(); }
    if (kind === 'school') { L([[180, 860], [180, 460], [840, 460], [840, 860], [180, 860]]); L([[150, 470], [512, 250], [874, 470]]);
      L([[512, 250], [512, 140], [620, 170], [512, 200]]); for (const x of [270, 420, 600, 750]) L([[x, 560], [x + 60, 560], [x + 60, 640], [x, 640], [x, 560]]); L([[470, 860], [470, 720], [554, 720], [554, 860]]); }
    if (kind === 'roof') { L([[160, 700], [512, 380], [864, 700]]); L([[160, 700], [864, 700]]); for (const x of [260, 512, 764]) L([[x, 700], [x, 900]]);
      for (let k = 0; k < 9; k++) L([[300 + k * 50, 960], [290 + k * 50, 1000]]); }
    if (kind === 'arrow') { g.lineWidth = 40; L([[150, 512], [850, 512]]); L([[650, 330], [870, 512], [650, 694]]); }
    if (kind === 'family') { person(250, 0); person(430, 0); person(590, 0, true); person(760, 0, true);
      L([[310, 600], [370, 600]]); L([[490, 600], [540, 610]]); L([[640, 610], [700, 610]]); }
    if (kind === 'sun') { O(512, 512, 170); for (let k = 0; k < 12; k++) { const a = k / 12 * 6.28; L([[512 + Math.cos(a) * 230, 512 + Math.sin(a) * 230], [512 + Math.cos(a) * 340, 512 + Math.sin(a) * 340]]); }
      g.beginPath(); g.arc(460, 480, 16, 0, 6.28); g.arc(564, 480, 16, 0, 6.28); g.fill(); g.beginPath(); g.arc(512, 540, 70, 0.3, Math.PI - 0.3); g.stroke(); }
    if (kind === 'cat') { O(512, 430, 150); L([[400, 330], [380, 190], [470, 290]]); L([[624, 330], [644, 190], [554, 290]]);
      g.beginPath(); g.arc(460, 420, 14, 0, 6.28); g.arc(564, 420, 14, 0, 6.28); g.fill(); L([[512, 460], [490, 490]]); L([[512, 460], [534, 490]]);
      for (const sy of [-1, 1]) { L([[440, 470], [300, 470 + sy * 30]]); L([[584, 470], [724, 470 + sy * 30]]); }
      { const pts = []; for (let i = 0; i <= 40; i++) { const a = 1.2 + 6.6 * i / 40; pts.push([512 + Math.cos(a) * 150, 760 + Math.sin(a) * 180]); } L(pts); } L([[650, 820], [820, 700], [860, 560]]); }
    // Mia's family: Dad (tall, round glasses), Me (spiky hair), Her (pigtails), Mom (long hair + a flower)
    if (kind === 'mfamily' || kind === 'hands') {
      const fig = (x, k, extra) => { const hy = 700 - 330 * k, r = 46 * k; O(x, hy, r); L([[x, hy + r], [x, 860 - 110 * (1 - k)]]);
        L([[x, 860 - 110 * (1 - k)], [x - 50 * k, 965]]); L([[x, 860 - 110 * (1 - k)], [x + 50 * k, 965]]);
        if (kind === 'hands') { L([[x - 95 * k, hy + 150 * k], [x, hy + 110 * k], [x + 95 * k, hy + 150 * k]]); } else { L([[x - 70 * k, hy + 140 * k], [x + 70 * k, hy + 140 * k]]); }
        extra(x, hy, r); };
      const glasses = (x, y, r) => { g.lineWidth = 12; O(x - r * 0.4, y, r * 0.3); O(x + r * 0.4, y, r * 0.3); g.lineWidth = 26; };
      const spikes = (x, y, r) => { for (let k = -2; k <= 2; k++) L([[x + k * r * 0.35, y - r * 0.9], [x + k * r * 0.45, y - r * 1.5]]); };
      const pig = (x, y, r) => { O(x - r * 1.3, y - r * 0.4, r * 0.4); O(x + r * 1.3, y - r * 0.4, r * 0.4); };
      const momF = (x, y, r) => { L([[x - r, y - r * 0.3], [x - r * 1.3, y + r * 1.6]]); L([[x + r, y - r * 0.3], [x + r * 1.3, y + r * 1.6]]);
        for (let k = 0; k < 5; k++) { const a = k / 5 * 6.28; O(x + r * 1.1 + Math.cos(a) * r * 0.32, y - r * 0.9 + Math.sin(a) * r * 0.32, r * 0.2); } };
      if (kind === 'mfamily') { fig(190, 1, glasses); fig(400, 0.72, spikes); fig(580, 0.6, pig); fig(800, 1, momF); }
      else {   // holding hands inside a drawn circle, Mom just outside it
        { const pts = []; for (let i = 0; i <= 80; i++) { const a = -1.7 + 6.6 * i / 80; pts.push([400 + Math.cos(a) * 330, 640 + Math.sin(a) * 380]); } L(pts); }
        fig(210, 0.9, glasses); fig(400, 0.66, spikes); fig(570, 0.56, pig); fig(860, 0.9, momF);
        g.lineWidth = 14; L([[770, 600], [745, 610]]); g.lineWidth = 26; }
    }
    g.globalAlpha = 1; g.globalCompositeOperation = 'destination-out';
    let s = s0 * 104729; const rr = () => (s = (s * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(0,0,0,${0.3 + rr() * 0.6})`; g.fillRect(rr() * N, rr() * N, 2 + rr() * 3, 2 + rr() * 3); }
  });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size),
    new THREE.MeshStandardMaterial({ map: tex, transparent: true, alphaTest: 0.08, roughness: 1, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3 }));
  m.rotation.x = -Math.PI / 2; m.renderOrder = 3;
  return m;
}

// ---------- ivy / overgrowth: instanced leaf cards on a wall patch ----------
function leafTex() {
  return canvasTex(64, 64, (g) => { g.fillStyle = '#fff'; g.beginPath(); g.moveTo(32, 2); g.bezierCurveTo(62, 18, 58, 50, 32, 62); g.bezierCurveTo(6, 50, 2, 18, 32, 2); g.fill(); });
}
let LEAF = null;
export function ivy(g, origin, axisU, axisV, { w = 3, h = 4, count = 900, colors = [0x2f4a22, 0x3d5c28, 0x4a6a2c, 0x26401c], size = 0.16 } = {}) {
  LEAF = LEAF || leafTex();
  const im = new THREE.InstancedMesh(new THREE.PlaneGeometry(size, size), new THREE.MeshStandardMaterial({ map: LEAF, alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.9 }), count);
  const o = new THREE.Object3D(), c = new THREE.Color(), n = new THREE.Vector3().crossVectors(axisU, axisV).normalize();
  for (let i = 0; i < count; i++) {
    const u = (rnd() - 0.5) * w, v = Math.pow(rnd(), 0.7) * h;           // denser at the bottom
    if (Math.abs(u) > (w / 2) * (1 - v / h * 0.6) + rnd() * 0.3) { i--; continue; }   // tapering, ragged top
    o.position.copy(origin).addScaledVector(axisU, u).addScaledVector(axisV, v).addScaledVector(n, 0.03 + rnd() * 0.06);
    o.lookAt(o.position.clone().add(n)); o.rotateZ(rnd() * 6.28); o.rotateX((rnd() - 0.5) * 0.8); o.scale.setScalar(0.7 + rnd() * 0.8); o.updateMatrix();
    im.setMatrixAt(i, o.matrix); im.setColorAt(i, c.setHex(colors[Math.floor(rnd() * colors.length)]));
  }
  im.castShadow = true; im.receiveShadow = true; g.add(im); return im;
}

// ---------- car ----------
function car(g, x, z, rotY, color, { rust } = {}) {
  const c = new THREE.Group(); c.position.set(x, 0, z); c.rotation.y = rotY; g.add(c);
  const paint = std(color, 0.55, { metalness: 0.35 });
  const body = rust ? rust.clone() : paint; if (rust) body.color = new THREE.Color(color).lerp(new THREE.Color(0xffffff), 0.35);
  box(c, [4.3, 0.8, 1.8], [0, 0.65, 0], body);
  box(c, [2.3, 0.7, 1.65], [-0.2, 1.38, 0], body);
  const glass = std(0x1a2026, 0.1, { metalness: 0.6 });
  box(c, [2.2, 0.55, 1.68], [-0.2, 1.4, 0], glass);
  box(c, [0.05, 0.5, 1.5], [0.97, 1.38, 0], glass, { rotZ: 0.5 });
  for (const sx of [-1.35, 1.35]) for (const sz of [-0.88, 0.88]) {
    const w = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.26, 18), std(0x151515, 0.9)); w.rotation.x = Math.PI / 2; w.position.set(sx, 0.36, sz); w.castShadow = true; c.add(w);
  }
  box(c, [0.06, 0.18, 0.4], [2.16, 0.75, 0.6], std(0xe9e4d0, 0.3)); box(c, [0.06, 0.18, 0.4], [2.16, 0.75, -0.6], std(0xe9e4d0, 0.3));
  return c;
}

// ---------- ruined towers on the skyline ----------
function towerTex(seedT, lit = 0) {
  return canvasTex(256, 1024, (g, W, H) => {
    let s = seedT * 31; const rr = () => (s = (s * 16807) % 2147483647) / 2147483647;
    g.fillStyle = '#5d646b'; g.fillRect(0, 0, W, H);
    for (let y = 8; y < H; y += 26) for (let x = 6; x < W; x += 22) {
      const k = rr(); g.fillStyle = k < 0.25 ? '#0d1013' : k < 0.5 ? '#2a3238' : k < 0.53 && lit ? '#ffcf80' : '#3d4a55'; g.fillRect(x, y, 15, 18);
    }
    for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(40,60,30,${0.4 + rr() * 0.4})`; const x = rr() * W, w = 20 + rr() * 60; g.fillRect(x, H - rr() * H * 0.7, w, H); }  // vines
    for (let i = 0; i < 14; i++) { g.fillStyle = 'rgba(0,0,0,0.5)'; g.fillRect(rr() * W, rr() * H, 30 + rr() * 50, 8); }
  });
}

// ---------- the street ----------
export async function buildTown(scene, { crowdFiles = [] } = {}) {
  const g = new THREE.Group(); g.name = 'town'; g.scale.setScalar(TOWN_K); scene.add(g);
  const asphalt = await pbr('asphalt_02', { repeat: [40, 2] });
  const concrete = await pbr('concrete_floor_worn_001', { repeat: [60, 1], color: 0x8a8884 });
  const grass = await pbr('leafy_grass', { repeat: [40, 14], color: 0x9aa070 });
  const roofM = await pbr('grey_roof_01', { repeat: [3, 2] });
  const brick = await pbr('red_brick_03', { repeat: [3, 2] });
  const planks = await pbr('wood_planks_grey', { repeat: [2, 2] });
  const plaster = await pbr('painted_plaster_wall', { repeat: [2, 2] });
  const rust = await pbr('rusty_metal_02', { repeat: [2, 1] });
  const boards = await pbr('old_planks_02', { repeat: [1, 1] });

  const ground = new THREE.Mesh(new THREE.PlaneGeometry(260, 90), grass); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; g.add(ground);
  box(g, [260, 0.04, 7], [0, 0.02, 0], asphalt, { cast: false });
  // v4.4 (Harish F3081): no sidewalk over the school playground slab (local x 103-118.4), it hid the red circle
  for (const s of [-1, 1]) { if (s > 0) box(g, [260, 0.05, 2.0], [0, 0.025, s * 4.5], concrete, { cast: false });
    else { box(g, [233, 0.05, 2.0], [-13.5, 0.025, -4.5], concrete, { cast: false }); box(g, [11.6, 0.05, 2.0], [124.2, 0.025, -4.5], concrete, { cast: false }); } box(g, [260, 0.07, 0.18], [0, 0.035, s * 3.5], std(0x9a9890, 0.9), { cast: false }); }
  // faded lane line + cracks with weeds
  for (let x = -130; x < 130; x += 4) box(g, [2, 0.005, 0.12], [x, 0.045, 0], std(0xb8ae84, 0.9), { cast: false });
  const GR = [];
  GR.push(grassField(g, { count: 9000, area: [-60, 60, -3.4, 3.4], height: [0.08, 0.22], colors: [0x56662c, 0x6b7a35, 0x7b7340], seed: 3 }).mesh);     // weeds in the road cracks
  GR.push(grassField(g, { count: 26000, area: [-60, 60, -16, -5.6], height: [0.15, 0.42], colors: [0x5f7a2e, 0x7d8a3a, 0x8a7a3c, 0x4e6a2a], seed: 5 }).mesh);   // overgrown yards
  GR.push(grassField(g, { count: 26000, area: [-60, 60, 5.6, 16], height: [0.15, 0.42], colors: [0x5f7a2e, 0x7d8a3a, 0x8a7a3c, 0x4e6a2a], seed: 6 }).mesh);

  const walls = [planks, plaster, brick];
  const tints = [0x9fb2c4, 0xd9c8a8, 0xb8c4a8, 0xc9a08e, 0xe3dcc8, 0xa8a4be];
  const houses = [], circles = [];
  function house(x, side, { ours = false } = {}) {
    const w = 8 + rnd() * 1.5, d = HOUSE_D, h = 5.2 + rnd() * 0.8;
    const z = side * 11, hg = new THREE.Group(); hg.position.set(x, 0, z); hg.rotation.y = side > 0 ? Math.PI : 0; g.add(hg);
    const shutterM = std([0x2f4a3a, 0x2a3446, 0x5a2a28, 0x1f2224, 0x4a5a6a][Math.floor(rnd() * 5)], 0.7);
    const wm = walls[ours ? 0 : Math.floor(rnd() * 3)].clone(); wm.color = new THREE.Color(ours ? 0xd9c8a8 : tints[Math.floor(rnd() * tints.length)]);
    box(hg, [w, h, d], [0, h / 2, 0], wm);
    // pitched roof (ridge along x)
    const shp = new THREE.Shape(); shp.moveTo(-d / 2 - 0.5, 0); shp.lineTo(d / 2 + 0.5, 0); shp.lineTo(0, h * 0.42); shp.closePath();
    const rg = new THREE.ExtrudeGeometry(shp, { depth: w + 0.8, bevelEnabled: false }); rg.translate(0, 0, -(w + 0.8) / 2); rg.rotateY(Math.PI / 2);
    const roof = new THREE.Mesh(rg, roofM); roof.position.y = h; roof.castShadow = roof.receiveShadow = true; hg.add(roof);
    box(hg, [0.8, 1.8, 0.8], [w * 0.28, h + 1.5, -d * 0.12], brick);
    box(hg, [w + 0.9, 0.12, 0.18], [0, h - 0.02, d / 2 + 0.45], std(0x6b6b66, 0.6, { metalness: 0.4 }));   // gutter
    // porch + door
    const dx = w * 0.2;
    box(hg, [2.6, 0.32, 1.8], [dx, 0.16, d / 2 + 0.9], concrete);
    box(hg, [2.8, 0.12, 2.0], [dx, 2.9, d / 2 + 1.0], std(0x4a4440, 0.8));
    for (const px of [-1.25, 1.25]) box(hg, [0.14, 2.6, 0.14], [dx + px, 1.6, d / 2 + 1.8], std(0xe2ddd0, 0.7));
    box(hg, [1.1, 2.2, 0.1], [dx, 1.4, d / 2 + 0.03], std(ours ? 0x7a2c22 : 0x3a2c22, 0.6));
    box(hg, [0.08, 0.08, 0.1], [dx + 0.4, 1.35, d / 2 + 0.1], std(0xc9a640, 0.3, { metalness: 0.8 }));
    // windows: ours lit warm & curtained; others dark, some boarded up or broken
    const slots = [[-w * 0.3, 1.6], [-w * 0.3, h - 1.3], [w * 0.05, h - 1.3], [w * 0.32, h - 1.3]];
    for (const [wx, wy] of slots) {
      const boarded = !ours && rnd() < 0.4;
      box(hg, [1.4, 1.5, 0.08], [wx, wy, d / 2 + 0.02], std(0xe6e1d4, 0.6));
      const pane = std(ours ? 0x2b2116 : 0x0f1418, 0.15, { metalness: 0.5, emissive: ours ? 0xffa850 : 0x000000, emissiveIntensity: ours ? 0.08 : 0 });
      box(hg, [1.2, 1.3, 0.06], [wx, wy, d / 2 + 0.05], pane);
      if (boarded) for (let b = 0; b < 3; b++) box(hg, [1.55, 0.22, 0.05], [wx, wy - 0.45 + b * 0.45, d / 2 + 0.12], boards, { rotZ: (rnd() - 0.5) * 0.35 });
      for (const sx of [-1, 1]) box(hg, [0.42, 1.5, 0.06], [wx + sx * 0.93, wy, d / 2 + 0.04], shutterM, { rotY: !ours && rnd() < 0.15 ? sx * 0.5 : 0 });   // shutters (a few hang loose)
    }
    // mailbox inside the loop by the walk, flag up on the empty houses
    box(hg, [0.12, 1.05, 0.12], [dx + 2.3, 0.52, d / 2 + 2.45], std(0x5a4a3a, 0.9));
    box(hg, [0.32, 0.3, 0.55], [dx + 2.3, 1.15, d / 2 + 2.45], std(ours ? 0x2d4a6e : [0x2a2a2a, 0x6b2420, 0x2f4a32][Math.floor(rnd() * 3)], 0.5, { metalness: 0.4 }));
    if (!ours) box(hg, [0.03, 0.22, 0.08], [dx + 2.48, 1.3, d / 2 + 2.6], std(0xc8322a, 0.5));
    if (!ours) for (let k = 0; k < 2; k++) ivy(hg, new THREE.Vector3((rnd() - 0.5) * w * 0.8, 0, d / 2 + 0.01), new THREE.Vector3(1, 0, 0), new THREE.Vector3(0, 1, 0), { w: 3 + rnd() * 2.5, h: 3 + rnd() * 3, count: 1100 });
    else ivy(hg, new THREE.Vector3(-w / 2 + 0.6, 0, d / 2 + 0.01), new THREE.Vector3(1, 0, 0), new THREE.Vector3(0, 1, 0), { w: 1.4, h: 2.6, count: 400 });
    ivy(hg, new THREE.Vector3(w / 2 + 0.01, 0, 0), new THREE.Vector3(0, 0, -1), new THREE.Vector3(0, 1, 0), { w: 5, h: 4 + rnd() * 2, count: 1200 });
    // the chalk circle around the house, crossing the yard to the sidewalk edge
    const cz = z + (side > 0 ? -0.8 : 0.8);
    const ring = chalkRing(CIRCLE_R, { seed: Math.floor(x * 3 + side * 100 + 500) }); ring.position.set(x, 0.062, cz); ring.scale.x = CIRCLE_SX; g.add(ring);
    circles.push({ x: x * TOWN_K, z: cz * TOWN_K, r: CIRCLE_R * TOWN_K, mesh: ring, ours });
    houses.push({ x: x * TOWN_K, z: z * TOWN_K, w, h, side, group: hg, ours });
    return hg;
  }
  for (let i = -4; i <= 4; i++) { house(i * 17, -1, { ours: i === 0 }); house(i * 17 + 8.5, 1); }

  // cars, poles, lamps, mailboxes, trash: the street was left in a hurry
  car(g, -9, 1.8, 0.08, 0x7a1e1e, { rust }); car(g, 13, -1.6, Math.PI - 0.25, 0x2c4a6e, { rust }); car(g, 30, 2.0, 0.4, 0xa8a49a, { rust });
  car(g, -28, -2.0, Math.PI + 0.1, 0x3f5a3a, { rust }); car(g, 46, -0.4, 1.3, 0x5a5a5a, { rust });
  const poleM = std(0x4a3a2c, 0.9);
  const poles = [];
  for (let x = -68; x <= 68; x += 17) { const p = box(g, [0.26, 9, 0.26], [x + 4, 4.5, -5.8], poleM); box(g, [2.4, 0.16, 0.16], [x + 4, 8.4, -5.8], poleM); poles.push(new THREE.Vector3(x + 4, 8.4, -5.8)); }
  const wireM = new THREE.LineBasicMaterial({ color: 0x15171a });
  for (let k = 0; k < poles.length - 1; k++) for (const dz of [-1.0, 0, 1.0]) {
    const a = poles[k].clone().add(new THREE.Vector3(0, 0, dz)), b = poles[k + 1].clone().add(new THREE.Vector3(0, 0, dz)), pts = [];
    for (let t = 0; t <= 20; t++) { const u = t / 20; pts.push(new THREE.Vector3().lerpVectors(a, b, u).add(new THREE.Vector3(0, -Math.sin(u * Math.PI) * 0.9, 0))); }
    g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), wireM));
  }
  // fire hydrants at the curb (outside the loops, among the horde)
  for (const [x, sz] of [[-30, 1], [31, -1], [-62, -1], [60, 1], [14, 1], [-15, -1]]) { const hy = new THREE.Group(); hy.position.set(x, 0, sz * 3.78); g.add(hy);
    const red = std(0xb8261e, 0.45, { metalness: 0.2 });
    const b1 = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.19, 0.62, 12), red); b1.position.y = 0.31; b1.castShadow = true; hy.add(b1);
    const b2 = new THREE.Mesh(new THREE.SphereGeometry(0.17, 12, 8, 0, 6.29, 0, 1.6), red); b2.position.y = 0.62; hy.add(b2);
    const b3 = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.46, 8), red); b3.rotation.z = Math.PI / 2; b3.position.y = 0.44; hy.add(b3); }
  const trashM = std(0x2f3a30, 0.6);
  for (let i = 0; i < 14; i++) { let x = -60 + rnd() * 120; const s = rnd() > 0.5 ? 1 : -1; if (Math.abs(x) < 9) x += 18; const b = box(g, [0.6, 0.9, 0.6], [x, 0.45, s * 4.8], trashM); if (rnd() < 0.4) { b.rotation.z = Math.PI / 2; b.position.y = 0.3; } }
  for (let i = 0; i < 40; i++) { const x = -60 + rnd() * 120, z = (rnd() - 0.5) * 9; box(g, [0.3 + rnd() * 0.4, 0.02, 0.2 + rnd() * 0.3], [x, 0.05, z], std([0xd8d0b8, 0x8a7a5a, 0x6a5a40][i % 3], 1), { rotY: rnd() * 6, cast: false }); }   // paper litter

  // ruined skyline: tall towers far behind the houses (both sides), vine-covered, some broken tops
  const towers = new THREE.Group(); g.add(towers);
  for (let i = 0; i < 44; i++) {
    const side = i % 2 ? 1 : -1, near = i % 4 < 2, x = -160 + (i / 44) * 320 + (rnd() - 0.5) * 12, z = side * (near ? 34 + rnd() * 14 : 70 + rnd() * 50), h = near ? 28 + rnd() * 40 : 45 + rnd() * 75, w = 12 + rnd() * 14;
    const tm = new THREE.MeshStandardMaterial({ map: towerTex(i + 1), roughness: 0.9, color: 0xc8ccd0 });
    tm.map.repeat.set(w / 14, h / 50); tm.map.wrapS = tm.map.wrapT = THREE.RepeatWrapping;
    const t = box(towers, [w, h, w], [x, h / 2, z], tm, { rotY: (rnd() - 0.5) * 0.3 });
    if (rnd() < 0.5) box(towers, [w * 0.6, 6, w * 0.7], [x + w * 0.2, h + 2, z], tm, { rotZ: 0.3 });   // broken top slab
  }

  // street trees (overgrown, a few) kept away from the camera lanes
  const bark = await pbr('bark_brown_02', { repeat: [1, 3] });
  const crownM = std(0x3d5a2a, 0.9);
  for (const [x, z] of [[-24, -6.4], [22, 6.4], [-46, 6.4], [52, -6.4], [38, -6.4]]) {
    const t = new THREE.Group(); t.position.set(x, 0, z); g.add(t);
    const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.32, 5, 8), bark); tr.position.y = 2.5; tr.castShadow = true; t.add(tr);
    for (let k = 0; k < 6; k++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(1.4 + rnd() * 0.8, 1), crownM); b.position.set((rnd() - 0.5) * 2.4, 5 + rnd() * 1.8, (rnd() - 0.5) * 2.4); b.castShadow = true; t.add(b); }
  }
  return { group: g, grass: GR, houses, circles, ours: houses.find(h => h.ours), towers };
}

// ---------- the crowd ----------
// Clones of the zombie rigs (s4_z1..8), each with its own pose phase. pose(t) is applied per frame by the page.
export function placeCrowd(protos, spots, { faceTex, heading = 0, seedC = 9 } = {}) {
  let s = seedC; const rr = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const list = [];
  spots.forEach(([x, z, hd], i) => {
    const p = protos[(i * 5 + Math.floor(rr() * 3)) % protos.length];
    const root = p.root.clone(true); root.visible = true;
    const parts = {}; root.traverse(o => { if (o.name) parts[o.name.replace(/[._:]\d+$/, '')] = o; });
    root.position.set(x, 0, z); root.rotation.y = hd ?? heading + (rr() - 0.5) * 0.5;
    const k = 0.94 + rr() * 0.14; root.scale.setScalar(k);
    list.push({ root, parts, ph: rr() * 10, sp: 0.8 + rr() * 0.5, face: [0, 2, 1, 7, 0, 2, 1][i % 7], tilt: (rr() < 0.5 ? -1 : 1) * (0.18 + rr() * 0.22) });
  });
  return list;
}
