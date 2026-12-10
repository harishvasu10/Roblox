// Horror FX kit: lightning, rain, a sheet thrown over a mirror, digital + analog clocks, lit windows.
// Everything is deterministic in t (seconds) so any frame renders the same every time.
import * as THREE from 'three';
import { ease, clamp01, lerp } from './roblox.js';

const rng = (seed) => { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; };

// 0..1 brightness of a lightning strike at time t (strikes = list of start times). Double flicker, then decay.
export function lightningLevel(t, strikes) {
  let v = 0;
  for (const s of strikes) {
    const d = t - s;
    if (d < 0 || d > 1.0) continue;
    const f = d < 0.05 ? 1 : d < 0.09 ? 0.15 : d < 0.16 ? 0.95 : Math.exp(-(d - 0.16) * 6) * 0.7;
    v = Math.max(v, f);
  }
  return v;
}

// A jagged bolt in the sky (glows through bloom). show(level) makes it visible during the brightest flicker.
export function lightningBolt(scene, { from = [0, 30, -40], to = [4, 8, -40], seed = 4, radius = 0.09 } = {}) {
  const r = rng(seed), pts = [], n = 14;
  for (let i = 0; i <= n; i++) {
    const k = i / n;
    pts.push(new THREE.Vector3(lerp(from[0], to[0], k) + (i && i < n ? (r() - 0.5) * 3 : 0), lerp(from[1], to[1], k), lerp(from[2], to[2], k) + (r() - 0.5) * 1.2));
  }
  const g = new THREE.Group();
  const mat = new THREE.MeshBasicMaterial({ color: 0xe8f0ff });
  const main = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0.1), 80, radius, 5), mat);
  g.add(main);
  for (let b = 0; b < 3; b++) {               // forks
    const s = pts[3 + b * 3], br = [s.clone()];
    for (let i = 1; i < 5; i++) br.push(s.clone().add(new THREE.Vector3((r() - 0.3) * 2.2 * i, -i * 1.6, (r() - 0.5))));
    g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(br), 30, radius * 0.5, 4), mat));
  }
  scene.add(g);
  g.show = (level) => { g.visible = level > 0.6; };
  return g;
}

// Falling rain streaks inside a box. update(t).
export function rain(scene, { count = 2500, box = [-8, 8, 0, 9, -8, 4], speed = 11, color = 0xa9bdd8, opacity = 0.32, seed = 2 } = {}) {
  const geo = new THREE.BoxGeometry(0.006, 0.38, 0.006);
  const mat = new THREE.MeshBasicMaterial({ color, transparent: true, opacity, depthWrite: false });
  const mesh = new THREE.InstancedMesh(geo, mat, count);
  const r = rng(seed), d = [];
  for (let i = 0; i < count; i++) d.push([box[0] + r() * (box[1] - box[0]), r(), box[4] + r() * (box[5] - box[4])]);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, 0.12)), one = new THREE.Vector3(1, 1, 1), p = new THREE.Vector3();
  const span = box[3] - box[2];
  scene.add(mesh);
  mesh.update = (t) => {
    for (let i = 0; i < count; i++) {
      const [x, ph, z] = d[i];
      const y = box[3] - ((ph * span + t * speed) % span);
      m4.compose(p.set(x + (box[3] - y) * 0.12, y, z), q, one);
      mesh.setMatrixAt(i, m4);
    }
    mesh.instanceMatrix.needsUpdate = true;
  };
  return mesh;
}

// A cloth sheet that flies through the air and drapes over a rectangle (a mirror) of size w x h.
// Local frame: the mirror is the XY plane centred at the origin, facing +Z. set(k): 0 = in the air, 1 = draped.
export function mirrorSheet({ w = 0.8, h = 1.3, color = 0xe9e4da, seed = 3 } = {}) {
  const SW = w * 1.25, SH = h * 1.12, nx = 22, ny = 30;
  const geo = new THREE.PlaneGeometry(SW, SH, nx, ny);
  const mat = new THREE.MeshStandardMaterial({ color, roughness: 0.95, side: THREE.DoubleSide });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.castShadow = mesh.receiveShadow = true;
  const pos = geo.attributes.position, N = pos.count;
  const uv = geo.attributes.uv;
  const r = rng(seed), folds = [r() * 6, r() * 6, r() * 6];
  const top = h / 2 + 0.04;
  mesh.set = (k, t = 0) => {
    for (let i = 0; i < N; i++) {
      const u = uv.getX(i), v = 1 - uv.getY(i);             // v: 0 at the top edge, 1 at the bottom
      // draped: hangs from the top of the frame, folds, flares at the bottom
      const over = 0.09;                                     // part that goes over the top and behind
      let dx = (u - 0.5) * SW * (0.86 + 0.1 * v), dy, dz;
      if (v < over) { const a = (v / over) * Math.PI / 2; dy = top + 0.03 * Math.cos(a); dz = -0.06 + 0.1 * Math.sin(a); }
      else {
        const vv = (v - over) / (1 - over);
        dy = top - vv * SH * 0.92;
        dz = 0.05 + 0.025 * Math.sin(u * 18 + folds[0]) * (0.3 + vv) + 0.02 * Math.sin(u * 7 + folds[1]) + vv * vv * 0.08;
        dx *= 1 + 0.06 * vv * vv;
      }
      // in the air: spread, billowing toward the mirror, sailing down from above
      const ax = (u - 0.5) * SW * 1.05, ay = top + 0.35 - v * SH * 0.8, az = 0.75 - v * 0.35 + 0.22 * Math.sin(u * Math.PI) + 0.06 * Math.sin(u * 9 + t * 8);
      const kk = ease(clamp01((k - v * 0.35) / 0.65));          // the top lands first
      const settle = k >= 1 ? 0 : 0.03 * Math.sin(u * 10 + t * 14) * (1 - kk) * kk * 4;
      pos.setXYZ(i, lerp(ax, dx, kk), lerp(ay, dy, kk), lerp(az, dz, kk) + settle);
    }
    pos.needsUpdate = true;
    geo.computeVertexNormals();
  };
  mesh.set(1);
  return mesh;
}

// Seven-segment alarm clock display. Returns { mesh, set('2:59') }.
export function digitalClock({ w = 0.22, h = 0.09, color = '#ff2a1a' } = {}) {
  const c = document.createElement('canvas'); c.width = 512; c.height = 210;
  const g = c.getContext('2d');
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  const mat = new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: 1.3, roughness: 0.3 });
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat);
  const SEG = { 0: 'abcdef', 1: 'bc', 2: 'abdeg', 3: 'abcdg', 4: 'bcfg', 5: 'acdfg', 6: 'acdefg', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg' };
  const digit = (x, y, d, on) => {
    const L = 62, T = 14, segs = { a: [x, y, L, T, 0], b: [x + L, y, T, L, 1], c: [x + L, y + L, T, L, 1], d: [x, y + 2 * L, L, T, 0], e: [x, y + L, T, L, 1], f: [x, y, T, L, 1], g: [x, y + L, L, T, 0] };
    for (const [k, [sx, sy, sw, sh]] of Object.entries(segs)) {
      g.fillStyle = SEG[d].includes(k) ? on : 'rgba(255,40,20,0.07)';
      g.fillRect(sx + 4, sy + 4, sw, sh);
    }
  };
  let cur = null;
  const set = (str) => {
    if (str === cur) return; cur = str;
    g.fillStyle = '#060202'; g.fillRect(0, 0, 512, 210);
    g.shadowColor = color; g.shadowBlur = 18;
    const [hh, mm] = str.split(':');
    const ds = hh.padStart(2, ' ') + mm;
    const xs = [40, 145, 300, 405];
    [...ds].forEach((d, i) => { if (d !== ' ') digit(xs[i], 30, +d, color); });
    g.fillStyle = color; g.fillRect(250, 75, 16, 16); g.fillRect(250, 125, 16, 16);
    g.shadowBlur = 0;
    tex.needsUpdate = true;
  };
  set('2:58');
  return { mesh, set };
}

// Analog clock face (for a clock tower). set(hours, minutes).
export function analogClock(radius = 1, { face = '#efe6cf', ink = '#1a1410', glow = 1.4 } = {}) {
  const c = document.createElement('canvas'); c.width = c.height = 512;
  const g = c.getContext('2d');
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  const mesh = new THREE.Mesh(new THREE.CircleGeometry(radius, 48), new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: 0xffe2a8, emissiveIntensity: glow, roughness: 0.6 }));
  let cur = '';
  mesh.set = (hr, min) => {
    const key = hr + ':' + min.toFixed(2); if (key === cur) return; cur = key;
    const grd = g.createRadialGradient(256, 256, 40, 256, 256, 256); grd.addColorStop(0, face); grd.addColorStop(1, '#b9a77e');
    g.fillStyle = grd; g.fillRect(0, 0, 512, 512);
    g.strokeStyle = ink; g.lineWidth = 14; g.beginPath(); g.arc(256, 256, 236, 0, 7); g.stroke();
    g.fillStyle = ink; g.font = 'bold 64px serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    ['XII', 'III', 'VI', 'IX'].forEach((s, i) => { const a = i * Math.PI / 2; g.fillText(s, 256 + Math.sin(a) * 180, 256 - Math.cos(a) * 180); });
    for (let i = 0; i < 60; i++) { const a = i * Math.PI / 30, r0 = i % 5 ? 222 : 205; g.lineWidth = i % 5 ? 3 : 8; g.beginPath(); g.moveTo(256 + Math.sin(a) * r0, 256 - Math.cos(a) * r0); g.lineTo(256 + Math.sin(a) * 230, 256 - Math.cos(a) * 230); g.stroke(); }
    const hand = (a, len, wdt) => { g.lineWidth = wdt; g.lineCap = 'round'; g.beginPath(); g.moveTo(256, 256); g.lineTo(256 + Math.sin(a) * len, 256 - Math.cos(a) * len); g.stroke(); };
    hand(((hr % 12) + min / 60) * Math.PI / 6, 120, 18);
    hand(min * Math.PI / 30, 185, 10);
    g.beginPath(); g.arc(256, 256, 16, 0, 7); g.fill();
    tex.needsUpdate = true;
  };
  mesh.set(3, 0);
  return mesh;
}

// A lit window texture (warm or cold), optionally with a dark figure in it.
export function windowTexture({ warm = true, figure = false, curtains = true, seed = 1 } = {}) {
  const c = document.createElement('canvas'); c.width = 128; c.height = 160; const g = c.getContext('2d');
  const grd = g.createRadialGradient(64, 70, 10, 64, 80, 110);
  if (warm) { grd.addColorStop(0, '#ffd690'); grd.addColorStop(1, '#b85c18'); } else { grd.addColorStop(0, '#9fc0ff'); grd.addColorStop(1, '#23356e'); }
  g.fillStyle = grd; g.fillRect(0, 0, 128, 160);
  if (figure) { g.fillStyle = '#0b0605'; g.fillRect(46, 40, 36, 36); g.fillRect(36, 78, 56, 82); g.fillStyle = '#fff6c0'; g.fillRect(53, 52, 7, 5); g.fillRect(68, 52, 7, 5); }
  if (curtains) { g.fillStyle = warm ? 'rgba(120,30,20,0.85)' : 'rgba(20,25,60,0.85)'; g.fillRect(0, 0, 24, 160); g.fillRect(104, 0, 24, 160); }
  g.fillStyle = '#1b130d'; g.fillRect(60, 0, 8, 160); g.fillRect(0, 76, 128, 8);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}
