// Sets for Short #6 "The Gift Taker".
//   living room at the origin: fireplace + chimney on the back wall (z = -3), Christmas tree back right, window in
//   the right wall (x = 4) looking out at a snowy yard, armchair, rug, lamp, gifts. Floor y = 0, ceiling 3.6
//   (Roblox proportions: Jake is ~1.8 m, the door/opening ~1.4x a character).
//   street: Short #3's snowy Christmas street (web/short03/sets.js) re-used, its rule sign hidden.
import * as THREE from 'three';
import { pbr } from '../lib/look.js';
import { windowTexture } from '../lib/fx.js';

let seed = 61; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
export const std = (color, roughness = 0.8, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...extra });
export function box(g, size, pos, mat, { rot = [0, 0, 0], cast = true, receive = true } = {}) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(...size), mat);
  m.position.set(...pos); m.rotation.set(...rot); m.castShadow = cast; m.receiveShadow = receive; g.add(m); return m;
}
export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
const SNOW = () => std(0xf1f5fb, 0.82);

// ---------- props ----------
export function pine(g, x, z, h, { needles = std(0x1d3324, 0.9), snow = SNOW(), bark = std(0x3b2a1e, 0.9) } = {}) {
  const t = new THREE.Group(); t.position.set(x, 0, z); g.add(t);
  const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.1 * h / 6, 0.18 * h / 6, h * 0.3, 8), bark); tr.position.y = h * 0.15; t.add(tr);
  for (let k = 0; k < 4; k++) { const r = h * (0.32 - k * 0.065), y = h * (0.28 + k * 0.17), hh = h * 0.3;
    const c = new THREE.Mesh(new THREE.ConeGeometry(r, hh, 10), needles); c.position.y = y + hh / 2; c.castShadow = true; t.add(c);
    const s = new THREE.Mesh(new THREE.ConeGeometry(r * 0.72, hh * 0.42, 10), snow); s.position.y = y + hh * 0.84; t.add(s); }
  return t;
}
// a lumpy, organic cone (needle tiers) so the tree does not read as plastic
function bushyCone(r, h, segs, mat) {
  const geo = new THREE.ConeGeometry(r, h, segs, 6, true); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const y = p.getY(i), a = Math.atan2(p.getZ(i), p.getX(i)); const k = 1 + 0.13 * Math.sin(a * 9 + y * 7) + 0.09 * (rnd() - 0.5);
    p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * k); if (y < -h / 2 + 0.01) p.setY(i, y - 0.08 * Math.abs(Math.sin(a * 9))); }
  geo.computeVertexNormals(); const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; return m;
}
export function christmasTree(g, x, z, { h = 3.1 } = {}) {
  const t = new THREE.Group(); t.position.set(x, 0, z); g.add(t);
  box(t, [0.7, 0.42, 0.7], [0, 0.21, 0], std(0x8a2a22, 0.6));                 // red pot
  const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.09, 0.7, 10), std(0x4a3020, 0.9)); tr.position.y = 0.6; t.add(tr);
  const needles = std(0x1f4a2a, 0.88), needles2 = std(0x2a5c34, 0.86);
  const tiers = 6;
  for (let k = 0; k < tiers; k++) { const u = k / tiers, r = 1.05 * (1 - u * 0.82), hh = 0.9 - u * 0.25;
    const c = bushyCone(r, hh, 26, k % 2 ? needles : needles2); c.position.y = 0.75 + u * (h - 1.0) + hh / 2; c.rotation.y = rnd() * 3; t.add(c); }
  const lights = []; const cols = [0xffc46b, 0xff5a4a, 0x7fd0ff, 0xffe36b, 0x9cff8a, 0xffc46b];
  const bulb = new THREE.SphereGeometry(0.026, 8, 6);
  for (let i = 0; i < 130; i++) { const u = rnd(), y = 0.85 + u * (h - 1.1), r = 1.0 * (1 - u * 0.85) * (0.92 + rnd() * 0.08), a = rnd() * Math.PI * 2;
    const m = new THREE.Mesh(bulb, new THREE.MeshBasicMaterial({ color: new THREE.Color(cols[i % cols.length]).multiplyScalar(1.3) }));
    m.position.set(Math.cos(a) * r, y, Math.sin(a) * r); t.add(m); lights.push(m); }
  const bc = [0xc0262b, 0xd4a640, 0x2f5d9e, 0xe8e2d6, 0x7a1d5a];
  for (let i = 0; i < 46; i++) { const u = rnd(), y = 0.9 + u * (h - 1.3), r = 0.98 * (1 - u * 0.84), a = rnd() * Math.PI * 2;
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.06 + rnd() * 0.03, 16, 12), std(bc[i % bc.length], 0.22, { metalness: 0.75 }));
    b.position.set(Math.cos(a) * r, y, Math.sin(a) * r); b.castShadow = true; t.add(b); }
  const star = new THREE.Mesh(new THREE.OctahedronGeometry(0.14, 0), std(0xf2c94c, 0.25, { metalness: 0.9, emissive: 0x6a4a10, emissiveIntensity: 0.6 }));
  star.position.y = h + 0.02; star.scale.set(1, 1.3, 0.4); t.add(star);
  const glow = []; for (const [gx, gy, gz] of [[0.5, 1.2, 0.5], [-0.5, 1.9, 0.4], [0.2, 2.5, -0.3]]) { const l = new THREE.PointLight(0xffc070, 0, 3.2, 1.6); l.position.set(gx, gy, gz); t.add(l); glow.push(l); }
  return { group: t, lights, glow };
}
export function gift(g, x, z, { w = 0.4, h = 0.3, d = 0.4, color = 0xc0262b, ribbon = 0xe8c050, rot = 0, open = false } = {}) {
  const b = new THREE.Group(); b.position.set(x, 0, z); b.rotation.y = rot; g.add(b);
  const m = std(color, 0.55), r = std(ribbon, 0.35, { metalness: 0.4 });
  if (open) {
    box(b, [w, 0.02, d], [0, 0.01, 0], m);
    for (const [sx, sz] of [[0, 1], [0, -1]]) box(b, [w, h, 0.02], [0, h / 2, sz * d / 2], m);
    for (const sx of [1, -1]) box(b, [0.02, h, d], [sx * w / 2, h / 2, 0], m);
    box(b, [w - 0.03, h - 0.02, d - 0.03], [0, h / 2, 0], std(0x1a0e0a, 0.95, { side: THREE.BackSide }));
    box(b, [w + 0.03, 0.05, d + 0.03], [0, h + 0.08, -d / 2 - 0.12], m, { rot: [-1.1, 0, 0] });
  } else {
    box(b, [w, h, d], [0, h / 2, 0], m);
    box(b, [w + 0.006, h + 0.006, 0.05], [0, h / 2, 0], r); box(b, [0.05, h + 0.006, d + 0.006], [0, h / 2, 0], r);
    for (const s of [-1, 1]) { const bow = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.016, 8, 16), r); bow.position.set(s * 0.05, h + 0.03, 0); bow.rotation.set(0, Math.PI / 2, s * 0.6); b.add(bow); }
  }
  return b;
}
function flames(n = 22, w = 0.8) {
  const g = new THREE.Group();
  for (let i = 0; i < n; i++) { const c = [0xff6a1a, 0xff9a2a, 0xffd25a][i % 3];
    const m = new THREE.Mesh(new THREE.ConeGeometry(0.05 + rnd() * 0.06, 0.25 + rnd() * 0.35, 8), new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: 0.88, depthWrite: false }));
    m.position.set((rnd() - 0.5) * w, 0.18 + rnd() * 0.08, (rnd() - 0.5) * 0.25); m.rotation.z = (rnd() - 0.5) * 0.3; g.add(m); }
  return g;
}

// ---------- the living room ----------
export async function buildLivingRoom(scene, { W = 8, D = 6, H = 3.6 } = {}) {
  const g = new THREE.Group(); g.name = 'living'; scene.add(g);
  const floor = await pbr('wood_floor', { repeat: [4, 3] });
  const wall = await pbr('painted_plaster_wall', { repeat: [3, 1.5], color: 0xe9dcc4, normalScale: 0.6 });
  const brick = await pbr('red_brick_03', { repeat: [2, 2] });
  const wood = await pbr('dark_planks', { repeat: [1, 1] });
  const FR = 7;   // the room runs on FR m towards the camera (no wall there), so wide shots never see past the floor
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(W, D + FR), floor); fl.rotation.x = -Math.PI / 2; fl.position.z = FR / 2; fl.receiveShadow = true; g.add(fl);
  box(g, [W, 0.1, D + FR], [0, H + 0.05, FR / 2], std(0xf2ede4, 0.9), { cast: false });
  for (let z = -D / 2 + 0.6; z < D / 2 + FR; z += 1.3) box(g, [W, 0.24, 0.2], [0, H - 0.12, z], wood);   // cottage ceiling beams (SensBlox interiors)
  box(g, [0.2, H, FR], [-W / 2 - 0.1, H / 2, D / 2 + FR / 2], wall); box(g, [0.2, H, FR], [W / 2 + 0.1, H / 2, D / 2 + FR / 2], wall);
  const trim = std(0xf4efe6, 0.5), wains = std(0x5b3a2a, 0.6);
  // back wall (z = -D/2) and left wall (x = -W/2): solid. Right wall (x = W/2): window hole z -1.7..0.5, y 1.0..2.8
  box(g, [W, H, 0.2], [0, H / 2, -D / 2 - 0.1], wall);
  box(g, [0.2, H, D], [-W / 2 - 0.1, H / 2, 0], wall);
  const hz0 = -1.7, hz1 = 0.5, hy0 = 1.0, hy1 = 2.8;
  box(g, [0.2, H, hz0 + D / 2], [W / 2 + 0.1, H / 2, (-D / 2 + hz0) / 2], wall);
  box(g, [0.2, H, D / 2 - hz1], [W / 2 + 0.1, H / 2, (hz1 + D / 2) / 2], wall);
  box(g, [0.2, hy0, hz1 - hz0], [W / 2 + 0.1, hy0 / 2, (hz0 + hz1) / 2], wall);
  box(g, [0.2, H - hy1, hz1 - hz0], [W / 2 + 0.1, (H + hy1) / 2, (hz0 + hz1) / 2], wall);
  // window frame, mullions, sill, curtains
  const zc = (hz0 + hz1) / 2, zw = hz1 - hz0;
  for (const [sz, sy, pz, py] of [[zw + 0.2, 0.1, zc, hy0 - 0.05], [zw + 0.2, 0.1, zc, hy1 + 0.05], [0.1, hy1 - hy0, hz0 - 0.05, (hy0 + hy1) / 2], [0.1, hy1 - hy0, hz1 + 0.05, (hy0 + hy1) / 2],
    [0.05, hy1 - hy0, zc, (hy0 + hy1) / 2], [zw, 0.05, zc, (hy0 + hy1) / 2]]) box(g, [0.14, sy, sz], [W / 2 - 0.02, py, pz], trim);
  box(g, [0.32, 0.06, zw + 0.4], [W / 2 - 0.12, hy0 - 0.08, zc], trim);
  const glass = new THREE.Mesh(new THREE.PlaneGeometry(zw, hy1 - hy0), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.05, transmission: 0.0, transparent: true, opacity: 0.08 }));
  glass.rotation.y = -Math.PI / 2; glass.position.set(W / 2 + 0.06, (hy0 + hy1) / 2, zc); g.add(glass);
  const curt = std(0x7a1d22, 0.95);
  for (const z of [hz0 - 0.45, hz1 + 0.45]) { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.26, 2.9, 14, 1, false), curt); c.scale.set(0.5, 1, 1); c.position.set(W / 2 - 0.2, 1.55, z); c.castShadow = true; g.add(c); }
  box(g, [0.05, 0.05, zw + 1.6], [W / 2 - 0.2, 3.05, zc], std(0x2a2420, 0.4, { metalness: 0.6 }));
  // wainscot + baseboard + crown on all three walls
  box(g, [W, 1.0, 0.04], [0, 0.5, -D / 2 + 0.02], wains); box(g, [0.04, 1.0, D], [-W / 2 + 0.02, 0.5, 0], wains);
  box(g, [W, 0.06, 0.08], [0, 1.02, -D / 2 + 0.04], trim); box(g, [0.08, 0.06, D], [-W / 2 + 0.04, 1.02, 0], trim);
  box(g, [W, 0.14, 0.12], [0, H - 0.07, -D / 2 + 0.06], trim); box(g, [0.12, 0.14, D], [-W / 2 + 0.06, H - 0.07, 0], trim); box(g, [0.12, 0.14, D], [W / 2 - 0.06, H - 0.07, 0], trim);
  // fireplace on the back wall: brick surround + chimney breast to the ceiling, black firebox, logs, fire, mantel, stockings
  const FX = -1.0;
  const fire = new THREE.Group(); fire.position.set(FX, 0, -D / 2); g.add(fire);
  box(fire, [2.6, 1.6, 0.6], [0, 0.8, 0.3], brick);
  box(fire, [2.0, H - 1.6, 0.4], [0, 1.6 + (H - 1.6) / 2, 0.2], brick);
  box(fire, [1.3, 1.05, 0.5], [0, 0.55, 0.36], std(0x090605, 0.95));             // firebox opening (dark)
  box(fire, [2.9, 0.12, 0.2], [0, 0.06, 0.7], std(0x3a3632, 0.8));               // hearth
  box(fire, [3.0, 0.14, 0.5], [0, 1.67, 0.35], wood);                            // mantel
  for (let i = 0; i < 3; i++) { const lg = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.09, 0.9, 10), std(0x3a2418, 0.9)); lg.rotation.z = Math.PI / 2; lg.rotation.y = (i - 1) * 0.25; lg.position.set(0, 0.12 + (i === 1 ? 0.12 : 0), 0.45); fire.add(lg); }
  const fl2 = flames(); fl2.position.set(0, 0.12, 0.45); fire.add(fl2);
  const ember = new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.05, 0.35), new THREE.MeshBasicMaterial({ color: 0xff5a1a })); ember.position.set(0, 0.06, 0.45); fire.add(ember);
  const fireL = new THREE.PointLight(0xff7a30, 0, 9, 1.5); fireL.position.set(0, 0.7, 1.1); fireL.castShadow = true; fireL.shadow.bias = -0.002; fire.add(fireL);
  const sc = [0xb3202a, 0x2a6a3a, 0xb3202a, 0x2f5d9e];
  for (let i = 0; i < 4; i++) { const sx = -1.05 + i * 0.7, s = new THREE.Group(); s.position.set(sx, 1.45, 0.62); fire.add(s);
    box(s, [0.22, 0.42, 0.08], [0, -0.1, 0], std(sc[i], 0.9)); box(s, [0.3, 0.12, 0.09], [0.04, -0.33, 0], std(sc[i], 0.9));
    box(s, [0.26, 0.09, 0.1], [0, 0.12, 0], std(0xf4f1ea, 0.95)); }
  // garland + candles + clock on the mantel
  for (let i = 0; i < 26; i++) { const lf = new THREE.Mesh(new THREE.SphereGeometry(0.08, 8, 6), std(i % 3 ? 0x1f4a2a : 0x2a5c34, 0.9)); lf.position.set(-1.4 + i * 0.112, 1.78, 0.45 + Math.sin(i) * 0.04); lf.scale.set(1.3, 0.7, 0.9); fire.add(lf); }
  for (const cx of [-1.15, 1.15]) { box(fire, [0.08, 0.32, 0.08], [cx, 1.9, 0.4], std(0xf1ead8, 0.6)); const fz = new THREE.Mesh(new THREE.SphereGeometry(0.025, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffc060 })); fz.scale.y = 1.8; fz.position.set(cx, 2.1, 0.4); fire.add(fz); }
  // a framed painting over the mantel
  const paint = canvasTex(512, 360, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#2a3b5a'); gr.addColorStop(1, '#c9d4e2'); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    c.fillStyle = '#1b2a22'; for (let i = 0; i < 9; i++) { const x = 30 + i * 55; c.beginPath(); c.moveTo(x, 300); c.lineTo(x + 28, 140 + (i % 3) * 30); c.lineTo(x + 56, 300); c.fill(); }
    c.fillStyle = '#eef2f7'; c.fillRect(0, 300, w, 60); });
  const pic = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.85), new THREE.MeshStandardMaterial({ map: paint, roughness: 0.7 })); pic.position.set(0, 2.55, 0.415); fire.add(pic);
  box(fire, [1.32, 0.97, 0.05], [0, 2.55, 0.39], std(0x6a4a24, 0.4, { metalness: 0.5 }));
  // tree + gifts (back right corner)
  const tree = christmasTree(g, 2.55, -1.95);
  const gifts = [];
  for (const [x, z, w, h, d, c, r, rot] of [[1.9, -1.2, 0.5, 0.36, 0.45, 0xc0262b, 0xe8c050, 0.2], [2.6, -0.95, 0.38, 0.28, 0.38, 0x2f5d9e, 0xe8e2d6, -0.3], [3.2, -1.35, 0.44, 0.5, 0.4, 0x2a6a3a, 0xc0262b, 0.5],
    [2.2, -0.75, 0.3, 0.22, 0.3, 0xe8e2d6, 0xc0262b, 0.9], [3.35, -0.75, 0.32, 0.26, 0.3, 0x7a1d5a, 0xe8c050, -0.6], [1.55, -1.75, 0.36, 0.3, 0.36, 0xd4a640, 0x2a6a3a, 0.1]])
    gifts.push(gift(g, x, z, { w, h, d, color: c, ribbon: r, rot }));
  // armchair (left of the fireplace), side table + lamp, rug, bookshelf on the left wall
  const fab = std(0x4a5a3a, 0.95); const ch = new THREE.Group(); ch.position.set(-3.2, 0, -1.3); ch.rotation.y = 0.7; g.add(ch);
  box(ch, [1.1, 0.42, 1.0], [0, 0.3, 0], fab); box(ch, [1.1, 0.9, 0.22], [0, 0.85, -0.42], fab);
  for (const s of [-1, 1]) box(ch, [0.2, 0.62, 1.0], [s * 0.55, 0.52, 0], fab);
  box(ch, [0.88, 0.14, 0.8], [0, 0.58, 0.06], std(0x55673f, 0.95));
  const tb = new THREE.Group(); tb.position.set(-2.4, 0, -2.4); g.add(tb);
  box(tb, [0.55, 0.06, 0.55], [0, 0.66, 0], wood); for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) box(tb, [0.05, 0.66, 0.05], [sx * 0.22, 0.33, sz * 0.22], wood);
  box(tb, [0.1, 0.45, 0.1], [0, 0.92, 0], std(0x2a2420, 0.4, { metalness: 0.6 }));
  const shadeM = new THREE.MeshStandardMaterial({ color: 0xf3e3c0, roughness: 0.9, emissive: 0xffc880, emissiveIntensity: 0 });
  const shade = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.24, 0.3, 20, 1, true), shadeM); shade.position.y = 1.25; tb.add(shade);
  const lampL = new THREE.PointLight(0xffc880, 0, 6, 1.6); lampL.position.set(0, 1.2, 0.1); tb.add(lampL);
  const rugT = canvasTex(1024, 768, (c, w, h) => { c.fillStyle = '#7a1d22'; c.fillRect(0, 0, w, h); c.strokeStyle = '#d4b06a'; c.lineWidth = 18; c.strokeRect(40, 40, w - 80, h - 80);
    c.strokeStyle = '#1f3a2a'; c.lineWidth = 10; c.strokeRect(80, 80, w - 160, h - 160);
    for (let i = 0; i < 7; i++) for (let j = 0; j < 5; j++) { c.fillStyle = (i + j) % 2 ? '#a83a2a' : '#5a1418'; c.beginPath(); const x = 160 + i * 117, y = 150 + j * 117; c.moveTo(x, y - 40); c.lineTo(x + 40, y); c.lineTo(x, y + 40); c.lineTo(x - 40, y); c.fill(); }
    const id = c.getImageData(0, 0, w, h); for (let k = 0; k < id.data.length; k += 4) { const n = (Math.random() - 0.5) * 26; id.data[k] += n; id.data[k + 1] += n; id.data[k + 2] += n; } c.putImageData(id, 0, 0); });
  const rug = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 2.6), new THREE.MeshStandardMaterial({ map: rugT, roughness: 1 })); rug.rotation.x = -Math.PI / 2; rug.position.set(-0.4, 0.012, 0.2); rug.receiveShadow = true; g.add(rug);
  const sh = new THREE.Group(); sh.position.set(-W / 2 + 0.25, 0, 1.2); g.add(sh);
  box(sh, [0.4, 2.4, 1.6], [0, 1.2, 0], wood);
  const bookC = [0x7a1d22, 0x1f3a5a, 0x2a5c34, 0xd4a640, 0x5a3a6a, 0xe8e2d6];
  for (let s = 0; s < 4; s++) { box(sh, [0.38, 0.03, 1.5], [0.03, 0.35 + s * 0.55, 0], std(0x4a3020, 0.8));
    let z = -0.7; while (z < 0.65) { const bw = 0.05 + rnd() * 0.06, bh = 0.3 + rnd() * 0.15; box(sh, [0.28, bh, bw], [0.06, 0.37 + s * 0.55 + bh / 2, z + bw / 2], std(bookC[Math.floor(rnd() * 6)], 0.8)); z += bw + 0.005; } }
  // outside the window: snowy yard, fence, pines, a neighbour's house with warm windows
  const out = new THREE.Group(); out.position.set(W / 2, 0, 0); g.add(out);
  const snowM = SNOW();
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), snowM); ground.rotation.x = -Math.PI / 2; ground.position.set(40, -0.01, 0); ground.receiveShadow = true; out.add(ground);
  for (let k = 0; k < 14; k++) { box(out, [0.08, 0.9, 0.06], [5, 0.45, -4 + k * 0.6], std(0xe8e2d6, 0.7)); box(out, [0.1, 0.05, 0.08], [5, 0.92, -4 + k * 0.6], snowM); }
  box(out, [0.05, 0.08, 8.4], [5, 0.7, 0], std(0xe8e2d6, 0.7));
  for (let i = 0; i < 16; i++) pine(out, 9 + rnd() * 18, -14 + rnd() * 28, 5 + rnd() * 5, { snow: snowM });
  const nh = new THREE.Group(); nh.position.set(15, 0, -3); out.add(nh); box(nh, [5, 4, 7], [0, 2, 0], std(0x8fa6c0, 0.8));
  const roof = new THREE.Mesh(new THREE.ConeGeometry(5.0, 2.2, 4), std(0xf1f5fb, 0.85)); roof.rotation.y = Math.PI / 4; roof.scale.set(0.75, 1, 1.05); roof.position.y = 5.1; nh.add(roof);
  const nwin = [];
  for (const z of [-2, 0.5, 2.6]) { const tex = windowTexture({ warm: true, seed: Math.floor(rnd() * 9) });
    const m = new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: 0.25 }); const p = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 1.1), m); p.rotation.y = -Math.PI / 2; p.position.set(-2.52, 2.2, z); nh.add(p); nwin.push(m); }
  for (let i = 0; i < 18; i++) { const bm = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), new THREE.MeshBasicMaterial({ color: [0xff3b30, 0x34c759, 0xffcc00, 0x0a84ff][i % 4] })); bm.position.set(-2.6, 3.9 - 0.1 * Math.abs(Math.sin(i * 0.9)), -3.4 + i * 0.4); nh.add(bm); }
  return { group: g, W, D, H, fire, fireL, flames: fl2, tree, gifts, lampL, shadeM, nwin, window: { x: W / 2, z: zc, y: (hy0 + hy1) / 2 }, FX };
}

// falling snow (static for stills, `update(t)` moves it for shots)
export function snowfall(scene, { count = 4000, box: b = [-8, 8, 0, 8, -8, 8], size = 0.035, opacity = 0.9 } = {}) {
  const pos = new Float32Array(count * 3), sp = new Float32Array(count);
  for (let i = 0; i < count; i++) { pos[i * 3] = b[0] + rnd() * (b[1] - b[0]); pos[i * 3 + 1] = b[2] + rnd() * (b[3] - b[2]); pos[i * 3 + 2] = b[4] + rnd() * (b[5] - b[4]); sp[i] = 0.5 + rnd() * 0.6; }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const dot = canvasTex(32, 32, (c) => { const gr = c.createRadialGradient(16, 16, 0, 16, 16, 16); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.5, 'rgba(255,255,255,0.7)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = gr; c.fillRect(0, 0, 32, 32); });
  const pts = new THREE.Points(geo, new THREE.PointsMaterial({ map: dot, size, transparent: true, opacity, depthWrite: false, color: 0xffffff }));
  scene.add(pts); const base = pos.slice();
  pts.update = (t) => { for (let i = 0; i < count; i++) { let y = base[i * 3 + 1] - t * sp[i]; const hgt = b[3] - b[2]; y = b[2] + ((((y - b[2]) % hgt) + hgt) % hgt);
    pos[i * 3 + 1] = y; pos[i * 3] = base[i * 3] + 0.15 * Math.sin(t * 0.8 + i); } geo.attributes.position.needsUpdate = true; };
  return pts;
}
