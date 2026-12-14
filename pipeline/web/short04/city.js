// SensBlox-scale world for Short #4: a ruined, overgrown city around the street, and a horde of thousands.
// Everything here is in WORLD units (metres; the street from town.js is already scaled by TOWN_K).
//   buildCity(scene, { circles }) -> { towers }     tall broken towers with window grids, floor ledges, hanging vines, roof gardens
//   massCrowd(scene, spots)       -> { update(t) }   instanced blocky zombies (4 meshes, 1 matrix each) for drone and far shots
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { canvasTex, ivy } from './town.js';

let seed = 77; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const std = (color, roughness = 0.9, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...extra });

// ---------- facades ----------
// One canvas covers a whole face: FLOORS rows of windows. Variants: concrete, beige, brick-brown, blue glass, white.
const FLOORS = 24;
const FACADES = [
  { wall: '#7c7e7a', win: ['#15191c', '#26313a', '#3a4954', '#0b0d0f'], cols: 7 },
  { wall: '#8a8374', win: ['#1a1c1d', '#2d3438', '#43505a', '#0b0d0f'], cols: 6 },
  { wall: '#7a5c4c', win: ['#141414', '#2a2e31', '#3c444b', '#0a0a0a'], cols: 8 },
  { wall: '#5f6e7a', win: ['#2f4252', '#41596c', '#22303b', '#0d1114'], cols: 10, glass: true },
  { wall: '#94928a', win: ['#1b1f22', '#2f383f', '#4b5a66', '#0c0e10'], cols: 6 },
  { wall: '#6f726f', win: ['#121415', '#262c30', '#384148', '#090a0b'], cols: 9 },
];
function facadeTex(v, s0) {
  let s = s0 * 131 + 7; const rr = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const F = FACADES[v];
  return canvasTex(256, 1024, (g, W, H) => {
    g.fillStyle = F.wall; g.fillRect(0, 0, W, H);
    const fh = H / FLOORS, cw = W / F.cols;
    for (let f = 0; f < FLOORS; f++) {
      g.fillStyle = 'rgba(0,0,0,0.18)'; g.fillRect(0, f * fh + fh - 5, W, 5);                 // slab line
      g.fillStyle = 'rgba(255,255,255,0.08)'; g.fillRect(0, f * fh + fh - 7, W, 2);
      for (let c = 0; c < F.cols; c++) {
        const k = rr(), x = c * cw + cw * (F.glass ? 0.06 : 0.18), w = cw * (F.glass ? 0.88 : 0.64), y = f * fh + fh * 0.2, h = fh * (F.glass ? 0.72 : 0.56);
        g.fillStyle = k < 0.22 ? F.win[3] : F.win[Math.floor(rr() * 3)]; g.fillRect(x, y, w, h);
        if (k > 0.92) { g.fillStyle = 'rgba(200,215,225,0.35)'; g.beginPath(); g.moveTo(x, y + h); g.lineTo(x + w * 0.6, y); g.lineTo(x + w, y); g.lineTo(x + w * 0.2, y + h); g.fill(); }   // glint shard
      }
    }
    for (let i = 0; i < 26; i++) { const x = rr() * W, w = 3 + rr() * 10, y = rr() * H * 0.5; const gr = g.createLinearGradient(0, y, 0, y + 200 + rr() * 300);
      gr.addColorStop(0, 'rgba(20,18,14,0.35)'); gr.addColorStop(1, 'rgba(20,18,14,0)'); g.fillStyle = gr; g.fillRect(x, y, w, 500); }   // rain streaks
    for (let i = 0; i < 70; i++) { g.fillStyle = `rgba(${rr() < 0.5 ? '30,28,24' : '170,165,150'},${0.06 + rr() * 0.12})`; g.beginPath(); g.ellipse(rr() * W, rr() * H, 6 + rr() * 30, 4 + rr() * 22, rr() * 3, 0, 6.3); g.fill(); }   // v4: weathered concrete patches (reference ruins)
    for (let i = 0; i < 16; i++) { const x = rr() * W, y = rr() * H; g.fillStyle = 'rgba(52,74,36,0.55)'; for (let k = 0; k < 12; k++) { g.beginPath(); g.arc(x + (rr() - 0.5) * 30, y + rr() * 60, 2 + rr() * 6, 0, 6.3); g.fill(); } }   // moss / creepers
    for (let i = 0; i < 18; i++) { g.fillStyle = 'rgba(0,0,0,0.75)'; const x = rr() * W, y = rr() * H; g.beginPath(); g.ellipse(x, y, 10 + rr() * 26, 8 + rr() * 18, rr() * 3, 0, 6.3); g.fill(); }   // blown-out holes
    const gm = g.createLinearGradient(0, H * 0.72, 0, H); gm.addColorStop(0, 'rgba(48,70,34,0)'); gm.addColorStop(1, 'rgba(48,70,34,0.85)'); g.fillStyle = gm; g.fillRect(0, H * 0.72, W, H * 0.28);   // moss at the base
  });
}

// ---------- one tower ----------
function tower(g, x, z, w, d, h, v, mats, { vines = true, rotY = 0 } = {}) {
  const t = new THREE.Group(); t.position.set(x, 0, z); t.rotation.y = rotY; g.add(t);
  const body = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mats[v]); body.position.y = h / 2; body.castShadow = true; body.receiveShadow = true; t.add(body);
  const m = mats[v].map; // texture is per-face; repeat horizontally by width so windows keep their size
  // floor ledges (merged)
  if (v !== 3 && rnd() < 0.7) {
    const gs = []; const fh = h / FLOORS;
    for (let f = 1; f < FLOORS; f += (rnd() < 0.5 ? 1 : 2)) { const lg = new THREE.BoxGeometry(w + 0.5, 0.35, d + 0.5); lg.translate(0, f * fh, 0); gs.push(lg); }
    const lm = new THREE.Mesh(mergeGeometries(gs), mats.ledge); lm.castShadow = true; lm.receiveShadow = true; t.add(lm);
  }
  // broken top: a missing corner + jagged slabs + bent columns
  if (rnd() < 0.65) {
    const cut = new THREE.Mesh(new THREE.BoxGeometry(w * 0.55, h * 0.12, d * 0.55), mats.dark); cut.position.set(w * 0.23, h - h * 0.06 + 0.02, d * 0.23); t.add(cut);
    for (let k = 0; k < 4; k++) { const s = new THREE.Mesh(new THREE.BoxGeometry(w * (0.2 + rnd() * 0.3), 0.6, d * (0.2 + rnd() * 0.3)), mats.ledge);
      s.position.set((rnd() - 0.5) * w * 0.6, h + 0.3 + rnd() * 2.5, (rnd() - 0.5) * d * 0.6); s.rotation.set((rnd() - 0.5) * 0.6, rnd(), (rnd() - 0.5) * 0.6); s.castShadow = true; t.add(s); }
    for (let k = 0; k < 5; k++) { const c = new THREE.Mesh(new THREE.BoxGeometry(0.5, 3 + rnd() * 4, 0.5), mats.ledge); c.position.set((rnd() - 0.5) * w * 0.9, h + 1.5, (rnd() - 0.5) * d * 0.9); c.rotation.z = (rnd() - 0.5) * 0.5; t.add(c); }
  }
  // roof garden: trees grew on the roof
  for (let k = 0; k < 3 + rnd() * 5; k++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(1.2 + rnd() * 2.2, 1), mats.leaf[k % mats.leaf.length]);
    b.position.set((rnd() - 0.5) * w * 0.8, h + 0.6 + rnd() * 1.2, (rnd() - 0.5) * d * 0.8); b.castShadow = true; t.add(b); }
  // hanging vines on the faces that look at the street (local +z and -z)
  if (vines) for (const sz of [1, -1]) for (let k = 0; k < 3; k++) {
    const ox = (rnd() - 0.5) * w * 0.7, top = h * (0.35 + rnd() * 0.6), len = top * (0.6 + rnd() * 0.4);
    const im = ivy(t, new THREE.Vector3(ox, top - len, sz * (d / 2 + 0.05)), new THREE.Vector3(sz, 0, 0), new THREE.Vector3(0, 1, 0), { w: 3 + rnd() * 6, h: len, count: 500, size: 1.1 });
    im.castShadow = false;
  }
  return t;
}

export function buildCity(scene, { circles = [] } = {}) {
  const g = new THREE.Group(); g.name = 'city'; scene.add(g);
  // ground beyond the street: overgrown lots, hazy
  const lot = new THREE.Mesh(new THREE.PlaneGeometry(2400, 2400), std(0x5d6440, 1)); lot.rotation.x = -Math.PI / 2; lot.position.y = -0.6; lot.receiveShadow = true; g.add(lot);   // well below the town ground: at -0.03 it z-fought with it (flicker)
  const mats = FACADES.map((F, i) => { const tx = facadeTex(i, i + 3); tx.wrapS = THREE.RepeatWrapping; return new THREE.MeshStandardMaterial({ map: tx, roughness: F.glass ? 0.35 : 0.92, metalness: F.glass ? 0.3 : 0 }); });
  mats.ledge = std(0x8e8b84, 0.95); mats.dark = std(0x55534e, 1);
  mats.leaf = [std(0x3f5f2a, 0.9), std(0x4f6e30, 0.9), std(0x2f4a22, 0.9)];
  const towers = [];
  const rows = [38, 60, 86, 118, 152, 190];
  for (const side of [-1, 1]) rows.forEach((rz, ri) => {
    for (let x = -360; x <= 360; x += 26 + ri * 4) {
      if (rnd() < 0.18) continue;
      const w = 13 + rnd() * 12, d = 12 + rnd() * 10, h = (ri === 0 ? 26 : 34) + rnd() * (30 + ri * 16) + ri * 6;
      const z = side * (rz + rnd() * 10), xx = x + (rnd() - 0.5) * 8;
      towers.push(tower(g, xx, z, w, d, h, Math.floor(rnd() * FACADES.length), mats, { vines: ri < 3, rotY: (rnd() - 0.5) * 0.12 }));
    }
  });
  // close the far ends of the street so the glide has a skyline to fly toward (leave the road corridor open)
  for (const ex of [-1, 1]) for (let k = 0; k < 10; k++) {
    const z = (k % 2 ? 1 : -1) * (16 + Math.floor(k / 2) * 9 + rnd() * 6), x = ex * (190 + rnd() * 120);
    towers.push(tower(g, x, z, 14 + rnd() * 10, 14 + rnd() * 10, 50 + rnd() * 70, Math.floor(rnd() * FACADES.length), mats, { vines: false }));
  }
  return { group: g, towers };
}

// ---------- the horde (instanced) ----------
// R6 proportions at 2.1 m: legs 2u, torso 2u, head 1.2u. Arms raised forward, like every zombie in the cast.
const U = 2.1 / 5.2;
function partGeos() {
  const head = new THREE.BoxGeometry(1.15 * U, 1.15 * U, 1.15 * U); head.translate(0, 4.6 * U, 0);
  // only the front of the head (+z, group 4) shows the face; other faces sample the plain corner of the canvas
  const uv = head.attributes.uv; for (let i = 0; i < uv.count; i++) if (Math.floor(i / 4) !== 4) uv.setXY(i, 0.02, 0.98);
  const torso = new THREE.BoxGeometry(2 * U, 2 * U, 1 * U); torso.translate(0, 3 * U, 0);
  const arm = (sx) => { const a = new THREE.BoxGeometry(1 * U, 2 * U, 1 * U); a.translate(0, -0.85 * U, 0); a.rotateX(-1.45 - sx * 0.08); a.translate(sx * 1.5 * U, 3.75 * U, 0); return a; };
  const arms = mergeGeometries([arm(-1), arm(1)]);
  const leg = (sx, ph) => { const l = new THREE.BoxGeometry(1 * U, 2 * U, 1 * U); l.translate(0, -1 * U, 0); l.rotateX(ph); l.translate(sx * 0.5 * U, 2 * U, 0); return l; };
  const legs = mergeGeometries([leg(-1, 0.22), leg(1, -0.22)]);
  return { head, torso, arms, legs };
}
function faceTex() {   // v5 (Harish 2026-12-14 refs): white eyes, thick black lid line (the lid is skin), tiny pupils, big black mouth + white top teeth
  return canvasTex(128, 128, (g) => {
    g.fillStyle = '#b8bec2'; g.fillRect(0, 0, 128, 128);   // skin grey: the instance colour tints it, eyes stay brighter
    for (const [x, lid] of [[44, 47], [84, 50]]) {
      g.save(); g.beginPath(); g.ellipse(x, 54, 12, 15, 0, 0, 6.3); g.clip();
      g.fillStyle = '#ffffff'; g.fillRect(x - 13, 38, 26, 32); g.fillStyle = '#b8bec2'; g.fillRect(x - 13, 38, 26, lid - 38); g.restore();
      g.strokeStyle = '#121212'; g.lineWidth = 3.2; g.beginPath(); g.moveTo(x - 12, lid); g.lineTo(x + 12, lid + 1); g.stroke();
      g.strokeStyle = '#121212'; g.lineWidth = 3; g.beginPath(); g.ellipse(x, 54, 12, 15, 0, 0, 6.3); g.stroke();
      g.fillStyle = '#121212'; g.beginPath(); g.arc(x + 1, 59, 2.2, 0, 6.3); g.fill();
    }
    g.fillStyle = '#100c0e'; g.beginPath(); g.moveTo(42, 80); g.lineTo(86, 80); g.quadraticCurveTo(88, 110, 64, 110); g.quadraticCurveTo(40, 110, 42, 80); g.fill();
    g.strokeStyle = '#121212'; g.lineWidth = 2.5; g.stroke();
    g.fillStyle = '#f2f0e6'; for (let i = 0; i < 6; i++) g.fillRect(45 + i * 6.6, 81, 5, 7 + (i % 2) * 2);
  });
}
function clothTex() {
  return canvasTex(64, 64, (g) => {
    g.fillStyle = '#e8e8e8'; g.fillRect(0, 0, 64, 64);
    let s = 5; const rr = () => (s = (s * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < 180; i++) { g.fillStyle = `rgba(${60 + rr() * 40},${50 + rr() * 30},${30},${0.08 + rr() * 0.18})`; g.fillRect(rr() * 64, rr() * 64, 2 + rr() * 9, 1 + rr() * 5); }
    for (let i = 0; i < 6; i++) { g.fillStyle = 'rgba(70,20,18,0.35)'; g.beginPath(); g.ellipse(rr() * 64, rr() * 64, 3 + rr() * 6, 2 + rr() * 4, rr() * 3, 0, 6.3); g.fill(); }
  });
}
const SKIN = [0xb4c8d6, 0xb8cabc, 0xc0ccd6, 0xaec4ca, 0xc4d0c6, 0xb0c0d0];   // v5: PALE blue-grey / grey-green like Harish's 2026-12-14 refs (face canvas is 0.72 grey)
const SHIRT = [0x8a5e52, 0x6a7a8c, 0x7a7e62, 0x9a988e, 0xb8b09a, 0xd2d0c8, 0xc4c2ba, 0x52647e, 0x6e7a5a, 0x7e6650, 0x8a7882, 0x7a8896];   // v5: faded, lighter, like the refs
const PANTS = [0x3e4652, 0x4b4136, 0x5a5a58, 0x3a3c3e, 0x6e6656, 0x444c40];

export function massCrowd(scene, spots, { seedC = 11, still = false } = {}) {
  let s = seedC; const rr = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const G = partGeos(), N = spots.length, cloth = clothTex();
  const mk = (geo, mat) => { const im = new THREE.InstancedMesh(geo, mat, N); im.castShadow = true; im.receiveShadow = true; im.frustumCulled = false; scene.add(im); return im; };
  const head = mk(G.head, new THREE.MeshStandardMaterial({ map: faceTex(), roughness: 0.6 }));
  const torso = mk(G.torso, new THREE.MeshStandardMaterial({ map: cloth, roughness: 0.85 }));
  const arms = mk(G.arms, new THREE.MeshStandardMaterial({ map: cloth, roughness: 0.75 }));
  const legs = mk(G.legs, new THREE.MeshStandardMaterial({ map: cloth, roughness: 0.85 }));
  const c = new THREE.Color(), info = [];
  spots.forEach(([x, z, hd], i) => {
    const sk = SKIN[Math.floor(rr() * SKIN.length)], sh = SHIRT[Math.floor(rr() * SHIRT.length)];
    head.setColorAt(i, c.setHex(sk)); torso.setColorAt(i, c.setHex(sh)); arms.setColorAt(i, c.setHex(rr() < 0.55 ? sh : sk)); legs.setColorAt(i, c.setHex(PANTS[Math.floor(rr() * PANTS.length)]));
    info.push({ x, z, hd, k: 0.92 + rr() * 0.16, ph: rr() * 10, sp: 0.7 + rr() * 0.6, lean: 0.2 + rr() * 0.2, tilt: (rr() - 0.5) * 0.25 });
  });
  const o = new THREE.Object3D();
  // v4.2 (Harish: no treadmill walking): every herd really wanders to and fro along its heading; neighbours share a phase so a herd moves together
  const DW = 0.28, DA = 1.0;
  function drift(p, t) { if (still) return { dx: 0, dz: 0, turn: 0, a: 0 }; const th = DW * t + 0.09 * p.x + 0.13 * p.z, d = DA * p.k * Math.sin(th), v = Math.cos(th), x = Math.max(0, Math.min(1, (0.3 - v) / 0.6));
    return { dx: Math.sin(p.hd) * d, dz: Math.cos(p.hd) * d, turn: Math.PI * x * x * (3 - 2 * x), a: Math.abs(v) }; }
  function update(t) {
    for (let i = 0; i < N; i++) { const p = info[i], w = (t + p.ph) * p.sp, m = drift(p, t);
      o.position.set(p.x + m.dx, 0.5 * U * p.k * Math.sin(0.24 + p.lean + 0.05) + 0.02 * Math.abs(Math.sin(w * 2.4)), p.z + m.dz);   // v4.1: lift so the tilted feet never dip into the road
      o.rotation.set(p.lean + 0.04 * Math.sin(w * 1.3), p.hd + m.turn + 0.12 * Math.sin(w * 0.6), p.tilt + 0.06 * Math.sin(w * 2.4) * (0.4 + 0.6 * m.a), 'YXZ');
      o.scale.setScalar(p.k); o.updateMatrix();
      head.setMatrixAt(i, o.matrix); torso.setMatrixAt(i, o.matrix); arms.setMatrixAt(i, o.matrix); legs.setMatrixAt(i, o.matrix); }
    for (const m of [head, torso, arms, legs]) m.instanceMatrix.needsUpdate = true;
  }
  // v4.1 (Harish F2570: "their body is passing through the zombies"): zombies near a runner step aside to keep R metres clear
  let lastT = 0; const _u = update; function update2(t) { lastT = t; _u(t); }
  function push(pts, R = 1.25) { let any = false;
    for (let i = 0; i < N; i++) { const p = info[i], m0 = drift(p, lastT); let px = p.x + m0.dx, pz = p.z + m0.dz, moved = false;
      for (const q of pts) { const dx = px - q.x, dz = pz - q.z, d = Math.hypot(dx, dz); if (d < R) { const k = (R - d) / (d || 1e-3); px += dx * k; pz += dz * k; moved = true; } }
      if (!moved) continue; any = true; const w = (lastT + p.ph) * p.sp;
      o.position.set(px, 0.5 * U * p.k * Math.sin(0.24 + p.lean + 0.05) + 0.02 * Math.abs(Math.sin(w * 2.4)), pz);
      o.rotation.set(p.lean + 0.04 * Math.sin(w * 1.3), p.hd + m0.turn + 0.12 * Math.sin(w * 0.6), p.tilt + 0.06 * Math.sin(w * 2.4), 'YXZ'); o.scale.setScalar(p.k); o.updateMatrix();
      head.setMatrixAt(i, o.matrix); torso.setMatrixAt(i, o.matrix); arms.setMatrixAt(i, o.matrix); legs.setMatrixAt(i, o.matrix); }
    if (any) for (const m of [head, torso, arms, legs]) m.instanceMatrix.needsUpdate = true; }
  update2(0);
  return { update: update2, push, meshes: [head, torso, arms, legs], info };
}

// is (x, z) inside any chalk loop (world units)? circles from buildTown: { x, z, r } with the x half-axis stretched by sx
export function insideAny(circles, x, z, margin = 0, sx = 1.25) {
  for (const c of circles) { const dx = (x - c.x) / (c.r * sx + margin), dz = (z - c.z) / (c.r + margin); if (dx * dx + dz * dz < 1) return true; }
  return false;
}
