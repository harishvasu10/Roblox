// Short #7 "The Midnight Shop": the shop set (facade + the cluttered interior behind it, one building), the props
// (bike, phone case, crown, money, bell, facade clock) and the glowing wrist numbers.
// Shop-local frame: front wall at z = 0 (the street side), the interior runs to z = -D, x across the width, floor y = 0.
// Characters are ~2.2 m tall, so the shop is built at that scale (door 3 m, counter 1.2 m).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { pbr } from '../lib/look.js';
import { box, std, canvasTex } from '../short06/sets.js';
import { loadPH } from '../short06/fx.js';

export const SW = 11, SD = 9, SH1 = 4.4, SH2 = 8.6;           // width, depth, ground-floor ceiling, facade top
const PI = Math.PI;
const rnd = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();

// a Poly Haven model scaled to a target height (or width), feet on y = 0
export async function ph(name, { h = null, w = null, at = [0, 0, 0], ry = 0, parent = null } = {}) {
  const o = await loadPH(name, 1); const b = new THREE.Box3().setFromObject(o), sz = b.getSize(new THREE.Vector3());
  const s = h ? h / sz.y : w ? w / Math.max(sz.x, sz.z) : 1; o.scale.setScalar(s);
  const g = new THREE.Group(); g.add(o); o.position.set(-(b.min.x + b.max.x) / 2 * s, -b.min.y * s, -(b.min.z + b.max.z) / 2 * s);
  g.position.set(...at); g.rotation.y = ry; if (parent) parent.add(g); g.userData.size = sz.clone().multiplyScalar(s); return g;
}
function tube(g, a, b, r, m) { const d = new THREE.Vector3().subVectors(b, a), o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d.length(), 12), m);
  o.position.copy(a).addScaledVector(d, 0.5); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); o.castShadow = true; g.add(o); return o; }

// ---------- the bike (a real-looking BMX-style kid bike, red frame) ----------
export function makeBike() {
  const g = new THREE.Group(), V = (x, y, z = 0) => new THREE.Vector3(x, y, z);
  const tyre = std(0x141414, 0.75), rim = std(0xd8dadf, 0.25, { metalness: 0.9 }), frame = new THREE.MeshPhysicalMaterial({ color: 0xc8141e, roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.08 });
  const black = std(0x1a1a1c, 0.5, { metalness: 0.4 }), chrome = std(0xe6e8ec, 0.15, { metalness: 1 });
  const R = 0.46, wb = 1.18, rear = V(-wb / 2, R), front = V(wb / 2, R);
  for (const c of [rear, front]) { const t = new THREE.Mesh(new THREE.TorusGeometry(R - 0.04, 0.045, 14, 48), tyre); t.position.copy(c); t.castShadow = true; g.add(t);
    const rr = new THREE.Mesh(new THREE.TorusGeometry(R - 0.09, 0.014, 8, 48), rim); rr.position.copy(c); g.add(rr);
    for (let k = 0; k < 18; k++) { const a = k / 18 * PI * 2; tube(g, c.clone().add(V(0, 0, (k % 2 ? 0.025 : -0.025))), c.clone().add(V(Math.cos(a) * (R - 0.1), Math.sin(a) * (R - 0.1))), 0.0035, chrome); }
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.1, 14), chrome); hub.rotation.x = PI / 2; hub.position.copy(c); g.add(hub); }
  const bb = V(-0.05, 0.38), seatTop = V(-0.27, 0.98), head = V(0.4, 0.98), headLo = V(0.44, 0.8);
  [[rear, bb], [rear, seatTop.clone().add(V(0.02, -0.12))], [bb, seatTop], [bb, headLo], [seatTop.clone().add(V(0.02, -0.12)), head]].forEach(([a, b]) => { tube(g, a.clone().add(V(0, 0, 0.04)), b, 0.03, frame); tube(g, a.clone().add(V(0, 0, -0.04)), b, 0.03, frame); });
  tube(g, head, V(0.47, 1.12), 0.032, frame); tube(g, front.clone().add(V(0, 0, 0.045)), headLo, 0.022, chrome); tube(g, front.clone().add(V(0, 0, -0.045)), headLo, 0.022, chrome);
  tube(g, V(0.47, 1.12), V(0.43, 1.28), 0.02, chrome); tube(g, V(0.43, 1.28, -0.32), V(0.43, 1.28, 0.32), 0.018, chrome);
  for (const s of [-1, 1]) { const gr = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.12, 12), black); gr.rotation.x = PI / 2; gr.position.set(0.43, 1.28, s * 0.3); g.add(gr); }
  tube(g, seatTop, seatTop.clone().add(V(-0.02, 0.1)), 0.02, chrome);
  const seat = new THREE.Mesh(new RoundedBoxGeometry(0.32, 0.06, 0.14, 3, 0.03), black); seat.position.copy(seatTop).add(V(-0.03, 0.13)); seat.castShadow = true; g.add(seat);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.11, 0.012, 8, 32), chrome); ring.position.copy(bb).add(V(0, 0, 0.08)); g.add(ring);
  for (const s of [-1, 1]) { tube(g, bb.clone().add(V(0, 0, s * 0.08)), bb.clone().add(V(0.05 * s, -0.17 * s, s * 0.1)), 0.012, chrome); box(g, [0.1, 0.02, 0.07], [bb.x + 0.05 * s, bb.y - 0.17 * s, s * 0.14], black); }
  tube(g, bb.clone().add(V(0, 0.11, 0.08)), rear.clone().add(V(0, 0.04, 0.08)), 0.006, black); tube(g, bb.clone().add(V(0, -0.11, 0.08)), rear.clone().add(V(0, -0.04, 0.08)), 0.006, black);
  return g;
}

// ---------- a phone on a velvet stand in a glass case on a pedestal ----------
export function makePhoneCase(velvet, wood) {
  const g = new THREE.Group();
  box(g, [0.7, 1.0, 0.7], [0, 0.5, 0], wood); box(g, [0.78, 0.06, 0.78], [0, 1.03, 0], wood); box(g, [0.78, 0.08, 0.78], [0, 0.04, 0], wood);
  box(g, [0.56, 0.04, 0.56], [0, 1.08, 0], velvet);
  const scr = canvasTex(256, 512, (c, w, h) => { const gr = c.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#3a1c8a'); gr.addColorStop(0.5, '#d63a8a'); gr.addColorStop(1, '#ff9a3a'); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    c.fillStyle = 'rgba(255,255,255,0.95)'; c.font = 'bold 64px sans-serif'; c.textAlign = 'center'; c.fillText('12:00', w / 2, 120); c.font = '22px sans-serif'; c.fillText('Thursday', w / 2, 152);
    for (let r = 0; r < 4; r++) for (let k = 0; k < 4; k++) { c.fillStyle = ['#ffffff', '#ffd24a', '#5ad1ff', '#7aff8a'][(r + k) % 4]; c.globalAlpha = 0.85; c.beginPath(); c.roundRect(28 + k * 54, 250 + r * 58, 40, 40, 10); c.fill(); } c.globalAlpha = 1; });
  const ph = new THREE.Group(); ph.position.set(0, 1.27, 0); ph.rotation.x = -0.18; g.add(ph);
  const body = new THREE.Mesh(new RoundedBoxGeometry(0.19, 0.38, 0.022, 4, 0.02), std(0x101014, 0.2, { metalness: 0.6 })); body.castShadow = true; ph.add(body);
  const s = new THREE.Mesh(new THREE.PlaneGeometry(0.172, 0.36), new THREE.MeshBasicMaterial({ map: scr, toneMapped: false })); s.position.z = 0.0115; ph.add(s);
  box(g, [0.06, 0.16, 0.08], [0, 1.16, -0.05], std(0x1a1a1a, 0.4, { metalness: 0.7 }));
  const glass = new THREE.MeshPhysicalMaterial({ color: 0xe8f0f4, roughness: 0.04, metalness: 0, transparent: true, opacity: 0.14, side: THREE.DoubleSide, depthWrite: false });
  const gc = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.6, 0.62), glass); gc.position.y = 1.37; g.add(gc);
  const brass = std(0xc9a040, 0.3, { metalness: 0.9 }); for (const [x, z] of [[-0.31, -0.31], [0.31, -0.31], [-0.31, 0.31], [0.31, 0.31]]) box(g, [0.025, 0.6, 0.025], [x, 1.37, z], brass);
  box(g, [0.64, 0.025, 0.64], [0, 1.68, 0], brass);
  const l = new THREE.PointLight(0xc8a0ff, 0.6, 1.2, 2); l.position.set(0, 1.35, 0.25); g.add(l); g.userData.screen = s; return g;
}

// ---------- a gold crown on a red cushion under a glass dome ("the most popular kid in school") ----------
export function makeCrown(velvet, wood) {
  const g = new THREE.Group(), gold = new THREE.MeshPhysicalMaterial({ color: 0xffc23a, metalness: 1, roughness: 0.18, clearcoat: 0.4 });
  box(g, [0.7, 1.0, 0.7], [0, 0.5, 0], wood); box(g, [0.78, 0.06, 0.78], [0, 1.03, 0], wood); box(g, [0.78, 0.08, 0.78], [0, 0.04, 0], wood);
  const cu = new THREE.Mesh(new RoundedBoxGeometry(0.5, 0.12, 0.5, 4, 0.05), velvet); cu.position.y = 1.12; cu.castShadow = true; g.add(cu);
  const cr = new THREE.Group(); cr.position.y = 1.18; g.add(cr);
  const band = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.14, 0.09, 40, 1, true), gold); band.material.side = THREE.DoubleSide; band.position.y = 0.045; cr.add(band);
  for (let k = 0; k < 8; k++) { const a = k / 8 * PI * 2, p = new THREE.Mesh(new THREE.ConeGeometry(0.035, 0.12, 4), gold); p.position.set(Math.cos(a) * 0.145, 0.14, Math.sin(a) * 0.145); cr.add(p);
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.014, 10, 8), gold); b.position.set(Math.cos(a) * 0.145, 0.205, Math.sin(a) * 0.145); cr.add(b);
    const j = new THREE.Mesh(new THREE.SphereGeometry(0.016, 10, 8), new THREE.MeshPhysicalMaterial({ color: k % 2 ? 0xc0102a : 0x1060d0, roughness: 0.05, clearcoat: 1 })); j.position.set(Math.cos(a) * 0.152, 0.045, Math.sin(a) * 0.152); cr.add(j); }
  const dome = new THREE.Mesh(new THREE.SphereGeometry(0.3, 40, 20, 0, PI * 2, 0, PI / 2), new THREE.MeshPhysicalMaterial({ color: 0xeef4f8, roughness: 0.03, transparent: true, opacity: 0.13, depthWrite: false, side: THREE.DoubleSide }));
  dome.position.y = 1.06; dome.scale.y = 1.4; g.add(dome);
  const l = new THREE.PointLight(0xffd080, 0.7, 1.3, 2); l.position.set(0, 1.55, 0.3); g.add(l); g.userData.crown = cr; return g;
}

// ---------- paper money (made-up notes) ----------
export function makeMoney() {
  const t = canvasTex(256, 112, (c, w, h) => { c.fillStyle = '#9fbf8a'; c.fillRect(0, 0, w, h); c.strokeStyle = '#2f5a2a'; c.lineWidth = 6; c.strokeRect(6, 6, w - 12, h - 12);
    c.fillStyle = '#2f5a2a'; c.font = 'bold 40px serif'; c.fillText('100', 18, 50); c.fillText('100', w - 86, h - 16); c.beginPath(); c.ellipse(w / 2, h / 2, 26, 34, 0, 0, PI * 2); c.fill(); });
  const g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ map: t, roughness: 0.85, side: THREE.DoubleSide });
  for (let i = 0; i < 4; i++) { const n = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.15), m); n.rotation.x = -PI / 2; n.rotation.z = (i - 1.5) * 0.13; n.position.set((i - 1.5) * 0.03, 0.004 + i * 0.002, (i % 2) * 0.02); n.castShadow = true; g.add(n); }
  return g;
}

// ---------- the clock on the facade (hands move: time in minutes after 11:00 pm) ----------
function clockFace() { return canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#efe6d0'; c.beginPath(); c.arc(w / 2, h / 2, w / 2 - 4, 0, PI * 2); c.fill();
  c.strokeStyle = '#2a2420'; c.lineWidth = 14; c.stroke(); c.fillStyle = '#1e1a16'; c.font = 'bold 62px serif'; c.textAlign = 'center'; c.textBaseline = 'middle';
  ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'].forEach((s, i) => { const a = i / 12 * PI * 2; c.fillText(s, w / 2 + Math.sin(a) * 196, h / 2 - Math.cos(a) * 196); });
  for (let i = 0; i < 60; i++) { const a = i / 60 * PI * 2, r0 = i % 5 ? 236 : 226; c.lineWidth = i % 5 ? 3 : 7; c.beginPath(); c.moveTo(w / 2 + Math.sin(a) * r0, h / 2 - Math.cos(a) * r0); c.lineTo(w / 2 + Math.sin(a) * 244, h / 2 - Math.cos(a) * 244); c.stroke(); } }); }
export function makeClock(r = 0.62) {
  const g = new THREE.Group(), brass = std(0x8a6a2a, 0.35, { metalness: 0.85 });
  const rimM = new THREE.Mesh(new THREE.CylinderGeometry(r + 0.07, r + 0.07, 0.14, 48), std(0x1c1a18, 0.5, { metalness: 0.5 })); rimM.rotation.x = PI / 2; rimM.castShadow = true; g.add(rimM);
  const faceM = new THREE.MeshStandardMaterial({ map: clockFace(), roughness: 0.6, emissive: 0xffe8b0, emissiveMap: null, emissiveIntensity: 0 }); faceM.emissiveMap = faceM.map;
  const face = new THREE.Mesh(new THREE.CircleGeometry(r, 48), faceM); face.position.z = 0.075; g.add(face);
  const hand = (len, wd) => { const p = new THREE.Group(); p.position.z = 0.09; const m = new THREE.Mesh(new THREE.BoxGeometry(wd, len, 0.012), std(0x151210, 0.5)); m.position.y = len / 2 - 0.04; p.add(m); g.add(p); return p; };
  const hr = hand(r * 0.55, 0.05), mn = hand(r * 0.82, 0.032); const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.03, 16), brass); cap.rotation.x = PI / 2; cap.position.z = 0.1; g.add(cap);
  g.userData.set = (minutesAfter11) => { const m = minutesAfter11 % 60, hh = 11 + minutesAfter11 / 60; mn.rotation.z = -m / 60 * PI * 2; hr.rotation.z = -(hh % 12) / 12 * PI * 2; };
  g.userData.light = (k) => { faceM.emissiveIntensity = 0.55 * k; };
  return g;
}

// ---------- the bell above the door (inside); swing(t since the ring) ----------
export function makeBell() {
  const g = new THREE.Group(), brass = new THREE.MeshPhysicalMaterial({ color: 0xd4a84a, metalness: 1, roughness: 0.22, clearcoat: 0.3 }), iron = std(0x1a1816, 0.5, { metalness: 0.6 });
  box(g, [0.04, 0.04, 0.42], [0, 0, 0.21], iron); const sw = new THREE.Group(); sw.position.z = 0.4; g.add(sw);
  tube(sw, new THREE.Vector3(0, 0, 0), new THREE.Vector3(0, -0.12, 0), 0.006, iron);
  const pts = []; for (let i = 0; i <= 16; i++) { const u = i / 16; pts.push(new THREE.Vector2(0.02 + 0.1 * Math.pow(u, 1.6) + (u > 0.9 ? (u - 0.9) * 0.25 : 0), -u * 0.2)); }
  const b = new THREE.Mesh(new THREE.LatheGeometry(pts, 40), brass); b.material.side = THREE.DoubleSide; b.position.y = -0.12; b.castShadow = true; sw.add(b);
  const cl = new THREE.Mesh(new THREE.SphereGeometry(0.022, 10, 8), iron); cl.position.y = -0.31; sw.add(cl);
  g.userData.swing = (dt) => { const a = dt < 0 ? 0 : 0.55 * Math.exp(-dt * 1.6) * Math.sin(dt * 13); sw.rotation.x = a; cl.position.z = -0.4 * a * 0.12; };
  return g;
}

// ---------- the glowing wrist number: a band round the wrist + the number on the side that faces the camera ----------
function numTex(text) { return canvasTex(256, 128, (c, w, h) => { c.clearRect(0, 0, w, h); c.font = 'bold 104px sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.lineJoin = 'round'; c.lineWidth = 14; c.strokeStyle = 'rgba(0,40,52,0.85)'; c.strokeText(text, w / 2, h / 2 + 4); c.fillStyle = '#62f2ff'; c.fillText(text, w / 2, h / 2 + 4);
  c.fillStyle = 'rgba(230,255,255,0.9)'; c.font = 'bold 96px sans-serif'; c.fillText(text, w / 2, h / 2 + 4); c.fillStyle = '#62f2ff'; c.globalAlpha = 0.55; c.fillText(text, w / 2, h / 2 + 4); }); }
export function wristNumber(ch, side = 'Left', text = '71') {
  const arm = ch.p[side + 'Arm']; ch.root.updateMatrixWorld(true);
  const inv = new THREE.Matrix4().copy(arm.matrixWorld).invert(), bb = new THREE.Box3(), v = new THREE.Vector3();
  arm.traverse(o => { if (!o.isMesh) return; const m = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld), p = o.geometry.attributes.position; for (let i = 0; i < p.count; i++) bb.expandByPoint(v.fromBufferAttribute(p, i).applyMatrix4(m)); });
  const sz = bb.getSize(new THREE.Vector3()), c0 = bb.getCenter(new THREE.Vector3()), y = bb.min.y + sz.y * 0.2;
  const g = new THREE.Group(); arm.add(g); g.visible = false;
  const glow = new THREE.MeshBasicMaterial({ color: 0x7ff6ff, toneMapped: false });
  const bw = 0.022 / ch.root.scale.y; const e = 0.004 / ch.root.scale.x;   // band height, lift off the skin (>= 4 mm: no flicker)
  for (const [w, d, x, z] of [[sz.x + 2 * e, e, c0.x, bb.max.z + e / 2], [sz.x + 2 * e, e, c0.x, bb.min.z - e / 2], [e, sz.z + 2 * e, bb.max.x + e / 2, c0.z], [e, sz.z + 2 * e, bb.min.x - e / 2, c0.z]]) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, bw, d), glow); m.position.set(x, y - bw * 1.6, z); g.add(m); }
  const tex = numTex(text), nm = new THREE.MeshBasicMaterial({ map: tex, transparent: true, toneMapped: false, depthWrite: false });
  const faces = [[new THREE.Vector3(0, 0, 1), bb.max.z, sz.x], [new THREE.Vector3(0, 0, -1), bb.min.z, sz.x], [new THREE.Vector3(1, 0, 0), bb.max.x, sz.z], [new THREE.Vector3(-1, 0, 0), bb.min.x, sz.z]];
  const plane = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.5), nm); g.add(plane);
  const light = new THREE.PointLight(0x7ff6ff, 0, 0.9, 2); g.add(light);
  let cur = text;
  return { group: g, set(t) { if (t !== cur) { cur = t; nm.map = numTex(t); nm.needsUpdate = true; } }, on(k = 1) { g.visible = k > 0.01; glow.color.setRGB(0.5 * k, 0.96 * k, 1 * k); nm.opacity = k; light.intensity = 0.5 * k; },
    // put the number on the side of the wrist that faces the camera (called after the camera is set)
    face(camera) { if (!g.visible) return; arm.updateMatrixWorld(true); const nmx = new THREE.Matrix3().getNormalMatrix(arm.matrixWorld), cp = camera.position;
      let best = null, bd = -2; for (const f of faces) { const n = f[0].clone().applyMatrix3(nmx).normalize(); const p = new THREE.Vector3(f[0].x ? f[1] : c0.x, y + sz.y * 0.06, f[0].z ? f[1] : c0.z).applyMatrix4(arm.matrixWorld);
        const d = n.dot(cp.clone().sub(p).normalize()); if (d > bd) { bd = d; best = f; } }
      const n = best[0], off = 0.006 / ch.root.scale.x; plane.position.set(n.x ? best[1] + n.x * off : c0.x, y + sz.y * 0.075, n.z ? best[1] + n.z * off : c0.z);
      plane.rotation.set(0, n.z > 0 ? 0 : n.z < 0 ? PI : n.x > 0 ? PI / 2 : -PI / 2, 0); plane.rotateZ(PI / 2);   // the digits run along the arm
      const fw = best[2] * 0.9; plane.scale.set(fw * 2, fw, 1); plane.position.y = y + fw * 1.05;
      plane.updateMatrixWorld(true); const up = new THREE.Vector3(0, 1, 0).transformDirection(plane.matrixWorld), cu = new THREE.Vector3(0, 1, 0).applyQuaternion(camera.quaternion);
      if (up.dot(cu) < 0) plane.rotateZ(PI);   // never upside down for the camera
      light.position.copy(plane.position).addScaledVector(n, 0.05); } };
}

// ---------- the shop: facade + interior ----------
export async function buildShop(scene) {
  const G = new THREE.Group(); scene.add(G);
  const brick = await pbr('red_brick_03', { repeat: [3.2, 2.6], normalScale: 1.4 }), brickU = await pbr('red_brick_03', { repeat: [3.2, 1.6], normalScale: 1.4 });
  const stone = await pbr('concrete_wall_008', { repeat: [3, 0.4], color: 0xb9b2a6, normalScale: 1.2 });
  const plaster = await pbr('painted_plaster_wall', { repeat: [3, 1.5], color: 0x7a3a32, normalScale: 1 }), plasterB = await pbr('painted_plaster_wall', { repeat: [4, 1.5], color: 0x7a3a32, normalScale: 1 });
  const wains = await pbr('dark_planks', { repeat: [4, 0.5], normalScale: 1.2 }), floor = await pbr('herringbone_parquet', { repeat: [3, 2.4], normalScale: 1 });
  const ceil = await pbr('dark_planks', { repeat: [3, 3], color: 0x8a7a6a }), beamM = await pbr('rough_wood', { repeat: [4, 0.5], color: 0x8a6a4a });
  const wood = await pbr('rough_wood', { repeat: [1, 1], color: 0x6a4a32, normalScale: 1 }), woodTop = await pbr('old_planks_02', { repeat: [2, 0.4], normalScale: 1 });
  const velvet = await pbr('velour_velvet', { repeat: [1, 1], color: 0x9a1420, normalScale: 1 });
  const trim = new THREE.MeshPhysicalMaterial({ color: 0x1d3a2c, roughness: 0.35, clearcoat: 0.6 }), gold = std(0xc9a040, 0.3, { metalness: 0.9 });
  const T = 0.3, DW = 1.6, DH = 3.0, WX0 = 1.4, WX1 = 4.6, WY0 = 0.9, WY1 = 3.4;
  // ---- facade (brick, openings for the door and two display windows) ----
  const F = new THREE.Group(); G.add(F);
  box(F, [SW / 2 - WX1, SH1, T], [-(SW / 2 + WX1) / 2, SH1 / 2, -T / 2], brick); box(F, [SW / 2 - WX1, SH1, T], [(SW / 2 + WX1) / 2, SH1 / 2, -T / 2], brick);
  for (const s of [-1, 1]) { box(F, [WX0 - DW / 2, SH1, T], [s * (WX0 + DW / 2) / 2, SH1 / 2, -T / 2], brick); box(F, [WX1 - WX0, WY0, T], [s * (WX0 + WX1) / 2, WY0 / 2, -T / 2], stone);
    box(F, [WX1 - WX0, SH1 - WY1, T], [s * (WX0 + WX1) / 2, (SH1 + WY1) / 2, -T / 2], brick); }
  box(F, [DW, SH1 - DH, T], [0, (SH1 + DH) / 2, -T / 2], brick);
  box(F, [SW, SH2 - SH1, T], [0, (SH1 + SH2) / 2, -T / 2], brickU);
  box(F, [SW + 0.4, 0.35, 0.5], [0, SH2 + 0.1, 0], std(0x3a3430, 0.8)); box(F, [SW + 0.2, 0.2, 0.42], [0, SH1 + 0.05, 0.08], std(0x3a3430, 0.8));
  // window frames + glass + sills, door frame
  const glass = new THREE.MeshPhysicalMaterial({ color: 0xb8c8d0, roughness: 0.04, metalness: 0.0, transparent: true, opacity: 0.1, depthWrite: false, side: THREE.DoubleSide, envMapIntensity: 0.25 });
  for (const s of [-1, 1]) { const cx = s * (WX0 + WX1) / 2, w = WX1 - WX0, h = WY1 - WY0, cy = (WY0 + WY1) / 2;
    box(F, [w, 0.1, 0.12], [cx, WY0 + 0.05, -0.08], trim); box(F, [w, 0.1, 0.12], [cx, WY1 - 0.05, -0.08], trim); box(F, [0.1, h, 0.12], [cx - w / 2 + 0.05, cy, -0.08], trim); box(F, [0.1, h, 0.12], [cx + w / 2 - 0.05, cy, -0.08], trim);
    box(F, [0.06, h, 0.1], [cx, cy, -0.08], trim); box(F, [w, 0.06, 0.1], [cx, WY1 - 0.65, -0.08], trim);
    const gp = new THREE.Mesh(new THREE.PlaneGeometry(w, h), glass); gp.position.set(cx, cy, -0.1); gp.receiveShadow = false; gp.castShadow = false; F.add(gp);
    box(F, [w + 0.3, 0.08, 0.3], [cx, WY0 - 0.04, 0.08], std(0x8a847a, 0.8)); }
  for (const s of [-1, 1]) box(F, [0.14, DH + 0.1, T + 0.06], [s * (DW / 2 + 0.07), (DH + 0.1) / 2, -T / 2], trim); box(F, [DW + 0.28, 0.14, T + 0.06], [0, DH + 0.07, -T / 2], trim);
  box(F, [DW + 0.4, 0.12, 0.6], [0, 0.06, 0.2], std(0x8a847a, 0.85));   // stone step
  // upstairs windows (dark, curtains)
  const curtain = std(0x3a1418, 0.95);
  for (const x of [-3.4, 3.4]) { box(F, [1.5, 2.0, 0.05], [x, 6.3, -0.22], curtain); const gp = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 2.0), glass); gp.position.set(x, 6.3, -0.1); F.add(gp);
    box(F, [1.7, 0.1, 0.12], [x, 7.35, -0.04], trim); box(F, [1.7, 0.1, 0.12], [x, 5.25, -0.04], trim); box(F, [0.1, 2.1, 0.12], [x - 0.8, 6.3, -0.04], trim); box(F, [0.1, 2.1, 0.12], [x + 0.8, 6.3, -0.04], trim); box(F, [0.06, 2.0, 0.1], [x, 6.3, -0.06], trim);
    box(F, [1.9, 0.08, 0.3], [x, 5.17, 0.06], std(0x8a847a, 0.8)); }
  // the sign board: THE MIDNIGHT SHOP (gold letters that light up)
  const signT = canvasTex(2048, 256, (c, w, h) => { c.fillStyle = '#16241c'; c.fillRect(0, 0, w, h); c.strokeStyle = '#c9a040'; c.lineWidth = 10; c.strokeRect(14, 14, w - 28, h - 28);
    c.fillStyle = '#f2c860'; c.font = 'bold 150px serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('THE MIDNIGHT SHOP', w / 2, h / 2 + 8); });
  const signM = new THREE.MeshStandardMaterial({ map: signT, roughness: 0.55, emissive: 0xffffff, emissiveMap: signT, emissiveIntensity: 0 });
  const sign = new THREE.Mesh(new THREE.BoxGeometry(6.6, 0.82, 0.12), [std(0x16241c, 0.6), std(0x16241c, 0.6), std(0x16241c, 0.6), std(0x16241c, 0.6), signM, std(0x16241c, 0.6)]);
  sign.position.set(0, 3.95, 0.1); sign.castShadow = true; F.add(sign);
  const clock = makeClock(0.62); clock.position.set(0, 6.25, 0.08); F.add(clock);
  // snow on the sills / cornice
  const snow = std(0xeef2f8, 0.9); box(F, [SW + 0.4, 0.08, 0.5], [0, SH2 + 0.31, 0], snow); for (const s of [-1, 1]) box(F, [WX1 - WX0 + 0.3, 0.05, 0.3], [s * (WX0 + WX1) / 2, WY0 + 0.025, 0.08], snow);
  // outside lamps either side of the door (brass lanterns)
  const lanterns = []; for (const s of [-1, 1]) { const l = await ph('Lantern_01', { h: 0.55, at: [s * 1.15, 3.05, 0.22], parent: F }); const pl = new THREE.PointLight(0xffb060, 0, 6, 1.6); pl.position.set(s * 1.15, 3.25, 0.45); F.add(pl); lanterns.push(pl); }
  // ---- the door (hinged on its left side, swings inwards: rotation.y > 0) ----
  const door = new THREE.Group(); door.position.set(-DW / 2, 0, -0.18); G.add(door);
  { const dm = trim; box(door, [DW, 0.25, 0.07], [DW / 2, 0.125, 0], dm); box(door, [DW, 0.9, 0.07], [DW / 2, 1.2, 0], dm); box(door, [DW, 0.2, 0.07], [DW / 2, DH - 0.1, 0], dm);
    box(door, [0.2, DH, 0.07], [0.1, DH / 2, 0], dm); box(door, [0.2, DH, 0.07], [DW - 0.1, DH / 2, 0], dm); box(door, [0.08, 0.25, 0.07], [DW / 2, 0.5 + 0.02, 0], dm); box(door, [DW, 0.25, 0.07], [DW / 2, 0.55, 0], dm);
    const gp = new THREE.Mesh(new THREE.PlaneGeometry(DW - 0.4, DH - 1.95), glass); gp.position.set(DW / 2, 1.65 + (DH - 1.95) / 2, 0); door.add(gp);
    box(door, [0.05, DH - 1.95, 0.08], [DW / 2, 1.65 + (DH - 1.95) / 2, 0], dm);
    for (const z of [0.06, -0.06]) { const k = new THREE.Mesh(new THREE.SphereGeometry(0.05, 14, 10), gold); k.position.set(DW - 0.2, 1.4, z); door.add(k); }
    const ot = canvasTex(256, 128, (c, w, h) => { c.fillStyle = '#efe6d0'; c.fillRect(0, 0, w, h); c.fillStyle = '#6a1a1a'; c.font = 'bold 54px serif'; c.textAlign = 'center'; c.fillText('OPEN', w / 2, 62); c.font = '24px serif'; c.fillText('12 AM - 1 AM', w / 2, 104); });
    const os = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.25), new THREE.MeshStandardMaterial({ map: ot, roughness: 0.8 })); os.position.set(DW / 2, 2.0, 0.045); door.add(os); }
  // ---- interior ----
  const I = new THREE.Group(); G.add(I);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(SW, SD), floor); fl.rotation.x = -PI / 2; fl.position.set(0, 0.002, -SD / 2); fl.receiveShadow = true; I.add(fl);
  const cl = new THREE.Mesh(new THREE.PlaneGeometry(SW, SD), ceil); cl.rotation.x = PI / 2; cl.position.set(0, SH1, -SD / 2); I.add(cl);
  for (let z = -1; z > -SD; z -= 1.8) box(I, [SW, 0.22, 0.24], [0, SH1 - 0.11, z], beamM);
  box(I, [SW, SH1 - 1.1, 0.1], [0, 1.1 + (SH1 - 1.1) / 2, -SD], plasterB); box(I, [SW, 1.1, 0.12], [0, 0.55, -SD + 0.01], wains);
  for (const s of [-1, 1]) { box(I, [0.1, SH1 - 1.1, SD], [s * SW / 2, 1.1 + (SH1 - 1.1) / 2, -SD / 2], plaster); box(I, [0.12, 1.1, SD], [s * (SW / 2 - 0.01), 0.55, -SD / 2], wains);
    box(I, [0.06, 0.08, SD], [s * (SW / 2 - 0.08), 1.12, -SD / 2], wood); }
  // inside face of the facade: wainscot under the windows
  for (const s of [-1, 1]) box(I, [WX1 - WX0, WY0, 0.06], [s * (WX0 + WX1) / 2, WY0 / 2, -T - 0.03], wains);
  // the counter (back of the shop) + register + a bell + jars
  const CZ = -6.3, CW = 5.6;
  box(I, [CW, 1.15, 0.85], [0, 0.575, CZ], wood); box(I, [CW + 0.14, 0.07, 1.0], [0, 1.185, CZ], woodTop);
  for (let x = -CW / 2 + 0.45; x < CW / 2 - 0.2; x += 0.9) box(I, [0.7, 0.85, 0.03], [x, 0.55, CZ + 0.44], std(0x4a3222, 0.6));
  const reg = await ph('CashRegister_01', { h: 0.62, at: [1.45, 1.22, CZ - 0.05], ry: 0, parent: I });
  await ph('vintage_oil_lamp', { h: 0.55, at: [-2.2, 1.22, CZ - 0.1], parent: I }); await ph('mantel_clock_01', { h: 0.42, at: [-1.2, 1.22, CZ - 0.2], parent: I });
  await ph('brass_vase_01', { h: 0.38, at: [2.45, 1.22, CZ - 0.15], parent: I });
  // behind the counter: the grandfather clock, two tall bookshelves, a cabinet
  await ph('vintage_grandfather_clock_01', { h: 3.3, at: [-4.3, 0, -8.55], parent: I });
  await ph('wooden_bookshelf_worn', { h: 3.3, at: [-1.6, 0, -8.6], parent: I }); await ph('wooden_bookshelf_worn', { h: 3.3, at: [1.6, 0, -8.6], parent: I });
  await ph('vintage_cabinet_01', { h: 2.3, at: [4.1, 0, -8.5], parent: I });
  // wall shelves along both side walls, packed with things for sale
  const shelfM = wood; const SMALL = ['boombox', 'gaming_console', 'Camera_01', 'mantel_clock_01', 'brass_vase_03', 'ceramic_vase_02', 'rubber_duck_toy', 'chess_set', 'american_football', 'pocket_watch', 'vintage_suitcase', 'Television_01', 'wall_clock', 'brass_vase_01', 'Lantern_01'];
  const shelfProps = [];
  for (const s of [-1, 1]) { const x = s * (SW / 2 - 0.3);
    for (const y of [1.25, 1.95, 2.65, 3.35]) box(I, [0.55, 0.05, SD - 3.2], [x, y, -1.2 - (SD - 3.2) / 2 - 0.2], shelfM);
    for (const z of [-0.9, -3.6, -6.4]) box(I, [0.55, 3.2, 0.06], [x, 1.25 + 1.0, z], shelfM);
    let k = s > 0 ? 3 : 0; for (const y of [1.275, 1.975, 2.675, 3.375]) for (let z = -1.3; z > -6.4; z -= 0.62 + rnd() * 0.18) { const nm = SMALL[k++ % SMALL.length];
      const hh = nm === 'vintage_suitcase' || nm === 'Television_01' ? 0.42 : nm === 'chess_set' || nm === 'american_football' ? 0.2 : nm === 'pocket_watch' ? 0.12 : 0.4;
      shelfProps.push(ph(nm, { h: hh, at: [x + 0.02 * s, y, z], ry: s * -PI / 2 + (rnd() - 0.5) * 0.5, parent: I })); } }
  await Promise.all(shelfProps);
  // floor clutter: barrels, crates, a treasure chest, a bat in a barrel, suitcases
  await ph('Barrel_01', { h: 1.0, at: [-4.6, 0, -0.9], parent: I }); await ph('wooden_crate_01', { h: 0.7, at: [4.5, 0, -1.0], ry: 0.3, parent: I });
  await ph('treasure_chest', { h: 0.6, at: [3.4, 0, -7.4], ry: -0.4, parent: I }); await ph('baseball_bat', { h: 1.0, at: [-4.45, 0.9, -0.95], parent: I });
  await ph('vintage_suitcase', { h: 0.45, at: [4.5, 0.7, -1.0], ry: -0.2, parent: I });
  // the chandelier + hanging lanterns
  const ch = await ph('Chandelier_02', { h: 1.1, at: [0, SH1 - 1.15, -4.2], parent: I });
  for (const [x, z] of [[-2.8, -2.0], [2.8, -2.0], [-2.8, -5.4], [2.8, -5.4]]) await ph('Lantern_01', { h: 0.5, at: [x, SH1 - 0.75, z], parent: I });
  // display pieces: the bike (left, near the window), the phone case and the crown in the middle aisle
  const bike = makeBike(); bike.position.set(-3.4, 0, -2.4); bike.rotation.y = PI / 2; bike.scale.setScalar(1.15); I.add(bike);
  box(I, [1.2, 0.08, 2.0], [-3.4, 0.04, -2.4], velvet);
  const phone = makePhoneCase(velvet, wood); phone.position.set(-0.95, 0, -3.6); I.add(phone);
  const crown = makeCrown(velvet, wood); crown.position.set(1.15, 0, -3.6); I.add(crown);
  const bell = makeBell(); bell.position.set(0.55, DH - 0.08, -T - 0.02); bell.rotation.y = PI; I.add(bell);
  // lights (warm). Interior: chandelier + two wall washes + a lamp behind the counter. Exterior spill through the windows.
  const Lc = new THREE.PointLight(0xffc27a, 0, 12, 1.4); Lc.position.set(0, SH1 - 1.4, -4.2); Lc.castShadow = true; Lc.shadow.mapSize.set(1024, 1024); Lc.shadow.bias = -0.002; Lc.shadow.normalBias = 0.03; I.add(Lc);
  const Lw = [[-3.6, 2.8, -3.5], [3.6, 2.8, -3.5], [0, 2.6, -7.8], [0, 2.4, -1.3]].map(p => { const l = new THREE.PointLight(0xffb468, 0, 7, 1.6); l.position.set(...p); I.add(l); return l; });
  const Lout = [-3, 3].map(x => { const l = new THREE.PointLight(0xffb060, 0, 9, 1.5); l.position.set(x, 2.2, 1.2); G.add(l); return l; });
  const chM = []; ch.traverse(o => { if (o.isMesh && o.material) { o.material = o.material.clone(); chM.push(o.material); } });
  function lit(k, { inside = 1 } = {}) { Lc.intensity = 26 * k * inside; Lw.forEach((l, i) => l.intensity = (i === 2 ? 6 : 7) * k * inside); Lout.forEach(l => l.intensity = 9 * k); lanterns.forEach(l => l.intensity = 5 * k);
    signM.emissiveIntensity = 0.9 * k; clock.userData.light(k); chM.forEach(m => { if (m.emissive) { m.emissive.set(0xffc27a); m.emissiveIntensity = 0.0; } }); }
  lit(0);
  return { group: G, facade: F, interior: I, door, bell, clock, sign, bike, phone, crown, reg, lit, CZ, DW, DH, Lc, Lw, Lout };
}
