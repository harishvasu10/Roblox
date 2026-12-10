// Sets for Short #1 "Every Reflection Gets One Minute Outside".
// Each set is a THREE.Group placed far from the others; the shot list shows one set at a time.
//   bedroom  at the origin       (Mia's room: bed, nightstand + clock, standing mirror, door on the right wall)
//   hallway  at x = +20          (corridor of covered mirrors, one uncovered mirror)
//   bathroom at x = -20          (vanity mirror the hand pushes out of)
//   town     at z = -150         (aerial with clock tower, plus Mia's house for the lightning shot)
import * as THREE from 'three';
import { loadSet } from '../lib/roblox.js';
import { pbr, stringLights, foliage } from '../lib/look.js';
import { magicMirror } from '../lib/mirror.js';
import { mirrorSheet, digitalClock, analogClock, windowTexture, rain, lightningBolt } from '../lib/fx.js';

export const HX = 20, BX = -20, TZ = -150;

function box(g, size, pos, mat, { rotY = 0, cast = true, receive = true } = {}) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(...size), mat);
  m.position.set(...pos); m.rotation.y = rotY; m.castShadow = cast; m.receiveShadow = receive;
  g.add(m); return m;
}
const std = (color, roughness = 0.8, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...extra });

function canvasTex(w, h, draw, repeat = [1, 1]) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); t.anisotropy = 8;
  return t;
}

// Window-shaped light cookie for spotlights (moonlight through a window with cross bars).
function windowCookie() {
  const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d');
  g.fillStyle = '#000'; g.fillRect(0, 0, 256, 256);
  g.fillStyle = '#fff'; g.fillRect(58, 58, 140, 140);
  g.fillStyle = '#000'; g.fillRect(124, 58, 9, 140); g.fillRect(58, 124, 140, 9);
  const t = new THREE.CanvasTexture(c); return t;
}

// Ornate frame around a mirror (w x h glass centred at the origin, facing +Z).
function mirrorFrame(g, w, h, mat, { border = 0.06, depth = 0.05, crown = true } = {}) {
  box(g, [w + border * 2, border, depth], [0, h / 2 + border / 2, -0.01], mat);
  box(g, [w + border * 2, border, depth], [0, -h / 2 - border / 2, -0.01], mat);
  box(g, [border, h + border * 2, depth], [w / 2 + border / 2, 0, -0.01], mat);
  box(g, [border, h + border * 2, depth], [-w / 2 - border / 2, 0, -0.01], mat);
  if (crown) {
    box(g, [w * 0.6, border * 1.2, depth * 1.2], [0, h / 2 + border * 1.4, -0.01], mat);
    const knob = new THREE.Mesh(new THREE.SphereGeometry(border * 0.7, 12, 8), mat); knob.position.set(0, h / 2 + border * 2.4, 0); g.add(knob);
  }
  box(g, [w + border, h + border, 0.02], [0, 0, -0.04], mat);   // backing board
}

// A crumpled sheet lying on the floor.
function floorSheet(color = 0xe9e4da, seed = 1) {
  const geo = new THREE.PlaneGeometry(1.0, 0.8, 24, 20); geo.rotateX(-Math.PI / 2);
  const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i);
    const edge = Math.min(0.5 - Math.abs(x), 0.4 - Math.abs(z));
    p.setY(i, 0.012 + Math.max(0, Math.min(1, edge * 6)) * (0.05 + 0.035 * Math.sin(x * 17 + seed) * Math.cos(z * 13 + seed * 2) + 0.03 * Math.sin(x * 7 - z * 9)));
  }
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, std(color, 0.95, { side: THREE.DoubleSide }));
  m.castShadow = m.receiveShadow = true;
  return m;
}

// =====================================================================================
export async function buildBedroom(scene) {
  const g = new THREE.Group(); g.name = 'bedroom'; scene.add(g);
  const room = await loadSet(g, 'bedroom.glb');
  const P = room.parts;
  for (const n of ['Wardrobe', 'MirrorFrame', 'MirrorSurface', 'FallenSheet', 'Blanket', 'WallRight', 'Poster', 'ClockFace'])
    if (P[n]) P[n].visible = false;

  const floorMat = await pbr('wood_floor', { repeat: [3, 3] });
  const wallMat = await pbr('beige_wall_001', { repeat: [2.5, 1.5], color: 0xd8c2ea });
  P.Floor.material = floorMat;
  P.WallBack.material = wallMat; P.WallLeft.material = wallMat;
  P.WallBack.castShadow = false;
  // ceiling + right wall with a doorway (opening z 0.3..1.2, 2.1 m high)
  box(g, [5.2, 0.1, 5.2], [0, 3.02, 0], std(0x3a3448, 0.9));
  box(g, [0.1, 3, 2.8], [2.5, 1.5, -1.1], wallMat);
  box(g, [0.1, 3, 1.3], [2.5, 1.5, 1.85], wallMat);
  box(g, [0.1, 0.9, 0.9], [2.5, 2.55, 0.75], wallMat);
  box(g, [5.2, 3, 0.1], [0, 1.5, 2.55], wallMat);                     // front wall (behind the camera; mirrors see it)
  const trim = std(0xf2ece0, 0.5);
  box(g, [0.16, 2.12, 0.07], [2.5, 1.06, 0.27], trim); box(g, [0.16, 2.12, 0.07], [2.5, 1.06, 1.23], trim); box(g, [0.16, 0.07, 1.03], [2.5, 2.13, 0.75], trim);
  // dark hallway beyond the door
  box(g, [2.4, 0.05, 2.4], [3.7, -0.02, 0.75], std(0x2a1d14, 0.8));
  box(g, [2.4, 3, 0.1], [3.7, 1.5, -0.45], std(0x29303a, 0.9)); box(g, [2.4, 3, 0.1], [3.7, 1.5, 1.95], std(0x29303a, 0.9));
  box(g, [0.1, 3, 2.4], [4.9, 1.5, 0.75], std(0x222831, 0.9));
  const door = box(g, [0.05, 2.04, 0.88], [2.98, 1.02, 0.31 - 0.44], std(0x6b4a33, 0.6), { rotY: -1.2 });
  const hallGlow = new THREE.PointLight(0xffb070, 2.5, 4, 1.6); hallGlow.position.set(3.8, 2.2, 1.2); g.add(hallGlow);

  // window: curtains + moonlight through it (spotlight with a window cookie)
  const curtain = std(0xd77fa8, 0.95);
  for (const s of [-1, 1]) {
    const c = new THREE.Mesh(new THREE.PlaneGeometry(0.42, 1.45, 12, 1), curtain);
    const p = c.geometry.attributes.position;
    for (let i = 0; i < p.count; i++) p.setZ(i, 0.03 * Math.sin(p.getX(i) * 40));
    c.geometry.computeVertexNormals();
    c.position.set(-0.3 + s * 0.66, 1.68, -2.36); g.add(c);
  }
  box(g, [1.6, 0.04, 0.04], [-0.3, 2.42, -2.36], std(0xc9b48a, 0.4, { metalness: 0.6 }));
  const moon = new THREE.SpotLight(0x8aa6ff, 26, 9, 0.62, 0.5, 1.1);
  moon.position.set(-0.3, 2.35, -2.3); moon.target.position.set(0.6, 0, 0.6);
  moon.map = windowCookie(); moon.castShadow = true; moon.shadow.mapSize.set(1024, 1024); moon.shadow.bias = -0.002; moon.shadow.normalBias = 0.04;
  g.add(moon, moon.target);
  const glassMat = P.WindowGlass.material;
  const hemi = new THREE.HemisphereLight(0x5c6cb0, 0x221a20, 0.45); g.add(hemi);

  // night lamp + fairy lights over the bed
  const lamp = new THREE.PointLight(0xffa860, 2.2, 4.5, 1.8); lamp.position.set(-1.05, 1.0, -2.05); g.add(lamp);
  const fairy = stringLights(g, [-2.42, 2.25, -2.4], [-1.0, 2.35, -2.4], { sag: 0.22, spacing: 0.16, realLights: 1, lightIntensity: 1.6 });
  const fairy2 = stringLights(g, [-2.42, 2.3, -2.3], [-2.42, 2.25, 0.2], { sag: 0.25, spacing: 0.17, realLights: 1, lightIntensity: 1.2 });

  // standing mirror (full length so a reflection can walk out of it)
  const SM = new THREE.Group(); SM.position.set(0.85, 0, -2.05); SM.rotation.y = -0.45; g.add(SM);
  const darkWood = std(0x2b1a12, 0.45);
  const MW = 0.72, MH = 1.75;
  const frameG = new THREE.Group(); frameG.position.y = 0.05 + MH / 2; SM.add(frameG);
  mirrorFrame(frameG, MW, MH, darkWood, { border: 0.07 });
  box(SM, [0.08, 0.05, 0.4], [-MW / 2 - 0.03, 0.025, -0.05], darkWood); box(SM, [0.08, 0.05, 0.4], [MW / 2 + 0.03, 0.025, -0.05], darkWood);
  const standMirror = magicMirror(MW, MH, { res: 640 });
  standMirror.position.set(0, 0.05 + MH / 2, 0.002); SM.add(standMirror);
  const sheetOnFloor = floorSheet(0xece6dc, 2); sheetOnFloor.position.set(0.05, 0, 0.55); sheetOnFloor.rotation.y = 0.3; SM.add(sheetOnFloor);

  // poster, books, toys
  const poster = new THREE.Mesh(new THREE.PlaneGeometry(0.55, 0.75), new THREE.MeshStandardMaterial({ roughness: 0.8, map: canvasTex(128, 176, (c) => {
    const grd = c.createLinearGradient(0, 0, 0, 176); grd.addColorStop(0, '#3a2a7a'); grd.addColorStop(1, '#d45a9a'); c.fillStyle = grd; c.fillRect(0, 0, 128, 176);
    c.fillStyle = '#ffe36b'; for (let i = 0; i < 14; i++) { c.beginPath(); c.arc((i * 37) % 128, (i * 53) % 120, 2 + (i % 3), 0, 7); c.fill(); }
    c.beginPath(); c.arc(64, 120, 34, 0, 7); c.fill(); c.fillStyle = '#3a2a7a'; c.beginPath(); c.arc(78, 110, 30, 0, 7); c.fill();
  }) }));
  poster.position.set(1.9, 1.85, -2.44); g.add(poster);
  const bookCols = [0xc0392b, 0x2e86c1, 0xf1c40f, 0x27ae60, 0x8e44ad, 0xe67e22];
  for (let i = 0; i < 11; i++) box(g, [0.16, 0.2 + (i % 3) * 0.03, 0.05], [-2.4, 1.72 + (i % 3) * 0.015, -0.05 + i * 0.065], std(bookCols[i % 6], 0.7));

  // blanket (quilt) that can be shaped around a lying or sitting kid
  const quiltTex = canvasTex(256, 256, (c) => {
    const cols = ['#f6b8d1', '#c9b6f2', '#fbe3a1', '#a9dcf0'];
    for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { c.fillStyle = cols[(x + y * 3) % 4]; c.fillRect(x * 64, y * 64, 64, 64); }
    c.strokeStyle = 'rgba(255,255,255,0.8)'; c.setLineDash([6, 5]); c.lineWidth = 3;
    for (let i = 0; i <= 4; i++) { c.beginPath(); c.moveTo(i * 64, 0); c.lineTo(i * 64, 256); c.stroke(); c.beginPath(); c.moveTo(0, i * 64); c.lineTo(256, i * 64); c.stroke(); }
    c.fillStyle = '#fff'; for (let i = 0; i < 16; i++) { c.beginPath(); c.arc(32 + (i % 4) * 64, 32 + Math.floor(i / 4) * 64, 5, 0, 7); c.fill(); }
  }, [2, 2]);
  const qGeo = new THREE.PlaneGeometry(1.2, 1.5, 30, 36); qGeo.rotateX(-Math.PI / 2);
  const qBase = qGeo.attributes.position.array.slice();
  const quilt = new THREE.Mesh(qGeo, new THREE.MeshStandardMaterial({ map: quiltTex, roughness: 0.95, side: THREE.DoubleSide }));
  quilt.castShadow = quilt.receiveShadow = true; g.add(quilt);
  const BEDX = -1.85;
  // k = 0 kid lying (covered to the chest), 1 = sitting up (covered to the hips)
  quilt.shape = (k) => {
    const p = qGeo.attributes.position;
    const zTop = -1.62 + 0.36 * k, zEnd = -0.22;
    for (let i = 0; i < p.count; i++) {
      const u = qBase[i * 3] / 1.2, v = (qBase[i * 3 + 2] + 0.75) / 1.5;      // u -0.5..0.5, v 0..1 (top to foot)
      const x = BEDX + u * 1.2, z = lerp(zTop, zEnd, v);
      const ax = Math.abs(u * 1.2);
      const bodyH = (z < -1.2 + 0.05 * k ? lerp(0.92, 0.62, k) : 0.9) - (z > -0.62 ? (z + 0.62) * 0.35 : 0);
      let y = ax < 0.18 ? bodyH : ax < 0.5 ? lerp(bodyH, 0.66, Math.pow((ax - 0.18) / 0.32, 0.8)) : lerp(0.66, 0.38, Math.min(1, (ax - 0.5) / 0.1));
      y += 0.012 * Math.sin(u * 30 + v * 9) + 0.01;
      const xo = ax > 0.5 ? Math.sign(u) * Math.min(0.06, (ax - 0.5)) : 0;
      p.setXYZ(i, x + xo, y, z);
    }
    p.needsUpdate = true; qGeo.computeVertexNormals();
  };
  quilt.shape(0);

  // digital alarm clock face on the nightstand clock
  const clock = digitalClock({ w: 0.22, h: 0.09 });
  clock.mesh.position.set(-0.8, 0.665, -2.086); g.add(clock.mesh);
  const clockGlow = new THREE.PointLight(0xff2a1a, 0.25, 1.0, 2); clockGlow.position.set(-0.8, 0.7, -1.95); g.add(clockGlow);

  // cold glow in front of the standing mirror (on while a reflection is out) + soft fill at the doorway
  const mirrorGlow = new THREE.PointLight(0x7f9cff, 0, 3.5, 1.6); mirrorGlow.position.set(0.85 - 0.435 * 0.6, 1.2, -2.05 + 0.9 * 0.6); g.add(mirrorGlow);
  const doorFill = new THREE.PointLight(0xa8b8ff, 1.4, 3.2, 1.6); doorFill.position.set(1.9, 1.9, 0.6); g.add(doorFill);
  return { group: g, parts: P, mirrorGlow, doorFill, standMirror, SM, MW, MH, sheetOnFloor, quilt, clock, moon, lamp, fairy, fairy2, hemi, glassMat, door };
}

// =====================================================================================
export async function buildHallway(scene) {
  const g = new THREE.Group(); g.name = 'hallway'; scene.add(g);
  const floorMat = await pbr('wood_floor', { repeat: [1.2, 6] });
  const wallMat = await pbr('beige_wall_001', { repeat: [5, 1.3], color: 0xaebfa6 });
  const L = 11, Z0 = 3, Z1 = Z0 - L, WX = 1.1, HT = 2.7;
  const zc = (Z0 + Z1) / 2;
  box(g, [WX * 2 + 0.2, 0.1, L], [HX, -0.05, zc], floorMat);
  box(g, [WX * 2 + 0.2, 0.1, L], [HX, HT + 0.05, zc], std(0x2a2a2e, 0.9));
  for (const s of [-1, 1]) {
    box(g, [0.1, HT, L], [HX + s * (WX + 0.05), HT / 2, zc], wallMat);
    box(g, [0.03, 0.95, L], [HX + s * (WX - 0.01), 0.475, zc], std(0x5d4636, 0.6));        // wainscot
    box(g, [0.05, 0.05, L], [HX + s * (WX - 0.02), 0.96, zc], std(0x3f2e22, 0.5));          // chair rail
  }
  box(g, [WX * 2, HT, 0.1], [HX, HT / 2, Z0 + 0.05], std(0x1c1c22, 0.9));
  box(g, [WX * 2, HT, 0.1], [HX, HT / 2, Z1 - 0.05], wallMat);
  // runner rug
  const rug = new THREE.Mesh(new THREE.PlaneGeometry(0.9, L - 1), new THREE.MeshStandardMaterial({ roughness: 1, map: canvasTex(64, 512, (c) => {
    c.fillStyle = '#6e1f24'; c.fillRect(0, 0, 64, 512); c.strokeStyle = '#d8b46a'; c.lineWidth = 4; c.strokeRect(6, 6, 52, 500);
    c.fillStyle = '#3c1014'; for (let y = 20; y < 500; y += 40) { c.beginPath(); c.moveTo(32, y); c.lineTo(48, y + 18); c.lineTo(32, y + 36); c.lineTo(16, y + 18); c.fill(); }
  }) }));
  rug.rotation.x = -Math.PI / 2; rug.position.set(HX, 0.006, zc); rug.receiveShadow = true; g.add(rug);
  // doors
  const doorMat = std(0x4a3021, 0.55), knobMat = std(0xd4af37, 0.3, { metalness: 0.9 });
  for (const [s, z] of [[1, -1.9], [1, -5.6], [-1, 1.6], [-1, -6.6]]) {
    box(g, [0.06, 2.05, 0.9], [HX + s * (WX - 0.02), 1.025, z], doorMat);
    box(g, [0.08, 2.15, 1.04], [HX + s * (WX - 0.005), 1.07, z], std(0xe8e0d0, 0.5));
    const k = new THREE.Mesh(new THREE.SphereGeometry(0.035, 12, 8), knobMat); k.position.set(HX + s * (WX - 0.08), 1.0, z + 0.32); g.add(k);
  }
  // picture frames
  const pics = ['#7aa6c2', '#c27a7a', '#9ac27a', '#c2b07a'];
  [[1, 0.9, 1.65], [-1, -2.2, 1.7], [1, -3.5, 1.9], [-1, -4.9, 1.6]].forEach(([s, z, y], i) => {
    box(g, [0.04, 0.42, 0.34], [HX + s * (WX - 0.03), y, z], std(0x2b1a12, 0.5));
    const pm = new THREE.Mesh(new THREE.PlaneGeometry(0.28, 0.36), std(pics[i], 0.8));
    pm.position.set(HX + s * (WX - 0.055), y, z); pm.rotation.y = -s * Math.PI / 2; g.add(pm);
  });
  // window at the far end with moonlight
  const win = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 1.1), new THREE.MeshStandardMaterial({ map: windowTexture({ warm: false, curtains: true }), emissive: 0x6f86c8, emissiveIntensity: 0.8 }));
  win.position.set(HX, 1.6, Z1 + 0.01); g.add(win);
  const moon = new THREE.SpotLight(0x86a2ff, 30, 12, 0.5, 0.5, 1.1);
  moon.position.set(HX, 1.9, Z1 + 0.3); moon.target.position.set(HX + 0.2, 0, Z1 + 6); moon.map = windowCookie();
  moon.castShadow = true; moon.shadow.mapSize.set(1024, 1024); moon.shadow.bias = -0.002; moon.shadow.normalBias = 0.04;
  g.add(moon, moon.target);
  const hemi = new THREE.HemisphereLight(0x55628f, 0x1c1714, 0.4); g.add(hemi);
  // sconces
  const sconces = [];
  for (const z of [0.0, -4.2]) {
    const shade = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.11, 0.16, 16, 1, true), new THREE.MeshStandardMaterial({ color: 0xffe0b0, emissive: 0xffb060, emissiveIntensity: 2.5, side: THREE.DoubleSide }));
    shade.position.set(HX + WX - 0.14, 1.95, z); g.add(shade);
    box(g, [0.04, 0.1, 0.04], [HX + WX - 0.04, 1.9, z], knobMat);
    const l = new THREE.PointLight(0xffb36b, 3.5, 6, 1.6); l.position.set(HX + WX - 0.25, 1.9, z); g.add(l); sconces.push({ l, shade });
  }
  // the uncovered mirror (left wall) + its sheet, and covered mirrors
  const frameMat = std(0x3a2416, 0.4);
  const MG = new THREE.Group(); MG.position.set(HX - WX + 0.05, 1.35, -0.9); MG.rotation.y = Math.PI / 2; g.add(MG);
  mirrorFrame(MG, 0.66, 1.1, frameMat, { border: 0.06 });
  const hallMirror = magicMirror(0.66, 1.1, { res: 560 }); hallMirror.position.z = 0.002; MG.add(hallMirror);
  const sheet = mirrorSheet({ w: 0.78, h: 1.22, seed: 5 }); MG.add(sheet);
  const fallen = floorSheet(0xe9e4da, 5); fallen.position.set(HX - WX + 0.45, 0, -0.85); fallen.rotation.y = 1.2; fallen.scale.set(0.9, 1, 0.8); g.add(fallen);
  for (const [s, z] of [[-1, -3.4], [-1, -5.2], [1, 0.9 - 2.3], [1, -3.6], [1, -7.0]]) {
    const cg = new THREE.Group(); cg.position.set(HX + s * (WX - 0.05), 1.35, z); cg.rotation.y = -s * Math.PI / 2; g.add(cg);
    mirrorFrame(cg, 0.6, 1.0, frameMat, { border: 0.05 });
    const sh = mirrorSheet({ w: 0.72, h: 1.12, seed: 11 + z * 3 }); cg.add(sh);
  }
  return { group: g, hallMirror, MG, sheet, fallen, moon, sconces, hemi };
}

// =====================================================================================
export async function buildBathroom(scene) {
  const g = new THREE.Group(); g.name = 'bathroom'; scene.add(g);
  const tile = canvasTex(256, 256, (c) => {
    c.fillStyle = '#b9c2c4'; c.fillRect(0, 0, 256, 256);
    for (let y = 0; y < 8; y++) for (let x = -1; x < 5; x++) {
      const ox = (y % 2) * 32; c.fillStyle = `hsl(185, 14%, ${86 - ((x * 7 + y * 3) % 5)}%)`;
      c.fillRect(x * 64 + ox + 2, y * 32 + 2, 60, 28);
    }
  }, [4, 3]);
  const tileMat = new THREE.MeshStandardMaterial({ map: tile, roughness: 0.25 });
  const floorTile = canvasTex(128, 128, (c) => { for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { c.fillStyle = (x + y) % 2 ? '#2b2f36' : '#d7d3c8'; c.fillRect(x * 32, y * 32, 32, 32); } }, [5, 6]);
  const paint = std(0x4f6a72, 0.85);
  const X0 = BX - 1.3, X1 = BX + 1.3, Z0 = -1.5, Z1 = 2.0, HT = 2.6;
  box(g, [2.6, 0.1, 3.5], [BX, -0.05, 0.25], new THREE.MeshStandardMaterial({ map: floorTile, roughness: 0.3 }));
  box(g, [2.6, 0.1, 3.5], [BX, HT + 0.05, 0.25], std(0x2c3236, 0.9));
  // walls: tiles to 1.2 m, paint above
  box(g, [2.6, 1.2, 0.1], [BX, 0.6, Z0 - 0.05], tileMat); box(g, [2.6, HT - 1.2, 0.1], [BX, 1.2 + (HT - 1.2) / 2, Z0 - 0.05], paint);
  for (const s of [-1, 1]) {
    box(g, [0.1, 1.2, 3.5], [BX + s * 1.35, 0.6, 0.25], tileMat); box(g, [0.1, HT - 1.2, 3.5], [BX + s * 1.35, 1.2 + (HT - 1.2) / 2, 0.25], paint);
  }
  box(g, [2.6, HT, 0.1], [BX, HT / 2, Z1 + 0.05], paint);
  // vanity, sink, faucet
  box(g, [1.2, 0.82, 0.5], [BX, 0.41, Z0 + 0.25], std(0x3c5a66, 0.6));
  box(g, [1.26, 0.05, 0.54], [BX, 0.845, Z0 + 0.27], std(0xeeeeea, 0.2));
  box(g, [0.5, 0.02, 0.32], [BX, 0.87, Z0 + 0.28], std(0x9aa4a8, 0.15, { metalness: 0.2 }));
  const chrome = std(0xdddddd, 0.15, { metalness: 1 });
  const fauc = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.022, 0.2, 12), chrome); fauc.position.set(BX, 0.97, Z0 + 0.08); g.add(fauc);
  const spout = new THREE.Mesh(new THREE.CylinderGeometry(0.014, 0.014, 0.14, 10), chrome); spout.rotation.x = Math.PI / 2; spout.position.set(BX, 1.06, Z0 + 0.14); g.add(spout);
  const cup = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.03, 0.1, 14), std(0x7fc8d8, 0.3)); cup.position.set(BX + 0.42, 0.92, Z0 + 0.16); g.add(cup);
  for (const [dx, col] of [[-0.01, 0xff6b6b], [0.015, 0x6bc5ff]]) box(g, [0.012, 0.18, 0.012], [BX + 0.42 + dx, 1.0, Z0 + 0.16], std(col, 0.4));
  // mirror + frame + light bar
  const MG = new THREE.Group(); MG.position.set(BX, 1.62, Z0 + 0.02); g.add(MG);
  mirrorFrame(MG, 0.9, 1.0, std(0xb8bcc0, 0.25, { metalness: 0.8 }), { border: 0.035, crown: false });
  const bathMirror = magicMirror(0.9, 1.0, { res: 600 }); bathMirror.position.z = 0.002; MG.add(bathMirror);
  const bar = box(g, [0.8, 0.07, 0.07], [BX, 2.25, Z0 + 0.06], new THREE.MeshStandardMaterial({ color: 0xfff4e0, emissive: 0xfff0d8, emissiveIntensity: 1.2 }));
  const vanity = new THREE.PointLight(0xfff0d8, 3.0, 5, 1.6); vanity.position.set(BX, 2.1, Z0 + 0.5); vanity.castShadow = true;
  vanity.shadow.bias = -0.003; vanity.shadow.normalBias = 0.05; vanity.shadow.mapSize.set(512, 512); g.add(vanity);
  const hemi = new THREE.HemisphereLight(0x6f86a8, 0x202428, 0.8); g.add(hemi);
  // shower curtain + towel
  const curtain = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.9, 40, 1), new THREE.MeshStandardMaterial({ color: 0xf2f2f2, roughness: 0.6, side: THREE.DoubleSide,
    map: canvasTex(128, 128, (c) => { c.fillStyle = '#f2f2f2'; c.fillRect(0, 0, 128, 128); c.fillStyle = '#8fc6d8'; for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) { c.beginPath(); c.arc(i * 22 + 10, j * 22 + 10 + (i % 2) * 8, 5, 0, 7); c.fill(); } }, [6, 6]) }));
  const cp = curtain.geometry.attributes.position; for (let i = 0; i < cp.count; i++) cp.setZ(i, 0.05 * Math.sin(cp.getX(i) * 22));
  curtain.geometry.computeVertexNormals(); curtain.rotation.y = Math.PI / 2; curtain.position.set(X0 + 0.3, 1.1, 0.9); g.add(curtain);
  box(g, [0.05, 0.6, 0.4], [X1 - 0.07, 1.25, 0.2], std(0xd9a5b3, 0.95));
  box(g, [0.06, 0.03, 0.5], [X1 - 0.06, 1.56, 0.2], chrome);
  return { group: g, bathMirror, MG, vanity, bar, hemi };
}

// =====================================================================================
export async function buildTown(scene) {
  const g = new THREE.Group(); g.name = 'town'; scene.add(g);
  const grass = await pbr('leafy_grass', { repeat: [40, 40], color: 0x6f7a5a });
  const siding = await pbr('dark_planks', { repeat: [3, 2], normalScale: 1.2 });
  const roofTex = await pbr('grey_roof_01', { repeat: [4, 3], normalScale: 1.2 });
  const bark = await pbr('bark_brown_02', { repeat: [1, 3] });
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(160, 160), grass); ground.rotation.x = -Math.PI / 2; ground.position.set(0, 0, TZ); ground.receiveShadow = true; g.add(ground);
  const asphalt = std(0x1d1f24, 0.7), walk = std(0x6a6a66, 0.85), lineM = std(0xd8c070, 0.6);
  const road = (w, d, x, z) => { const m = box(g, [w, 0.04, d], [x, 0.02, z], asphalt, { cast: false }); return m; };
  road(120, 7, 0, TZ + 6); road(7, 120, 0, TZ);
  for (let i = -10; i < 10; i++) { box(g, [1.4, 0.045, 0.14], [i * 6 + 3, 0.025, TZ + 6], lineM, { cast: false }); box(g, [0.14, 0.045, 1.4], [0, 0.025, TZ + i * 6 + 3], lineM, { cast: false }); }
  for (const s of [-1, 1]) { box(g, [120, 0.12, 1.5], [0, 0.06, TZ + 6 + s * 4.25], walk, { cast: false }); box(g, [1.5, 0.12, 120], [s * 4.25, 0.06, TZ], walk, { cast: false }); }

  // clock tower in the town square
  const stone = std(0x6b6660, 0.9), stoneDark = std(0x4a4640, 0.9);
  const tower = new THREE.Group(); tower.position.set(-9, 0, TZ - 6); g.add(tower);
  box(tower, [4, 15, 4], [0, 7.5, 0], stone); box(tower, [4.6, 0.6, 4.6], [0, 15.2, 0], stoneDark);
  for (const y of [5, 10]) box(tower, [4.3, 0.3, 4.3], [0, y, 0], stoneDark);
  const spire = new THREE.Mesh(new THREE.ConeGeometry(3.3, 6, 4), new THREE.MeshStandardMaterial({ color: 0x2c3440, roughness: 0.6 })); spire.rotation.y = Math.PI / 4; spire.position.y = 18.5; tower.add(spire);
  const towerClock = analogClock(1.35, { glow: 0.55 }); towerClock.position.set(0, 12.6, 2.02); tower.add(towerClock);
  const towerRing = new THREE.Mesh(new THREE.TorusGeometry(1.42, 0.12, 8, 40), stoneDark); towerRing.position.set(0, 12.6, 2.03); tower.add(towerRing);
  const towerLight = new THREE.PointLight(0xffd59a, 9, 10, 1.6); towerLight.position.set(0, 12.6, 4.5); tower.add(towerLight);
  for (const s of [-1, 1]) box(tower, [0.6, 1.6, 0.1], [s * 1.1, 8, 2.02], new THREE.MeshStandardMaterial({ map: windowTexture({ warm: true, curtains: false }), emissive: 0xffaa55, emissiveIntensity: 0.9 }));

  // houses
  const palette = [0x8fa6c0, 0xc7a27c, 0x9bb59a, 0xc48b8b, 0xd8cfa8, 0x8b8fb8, 0xb0b0b0];
  const roofCols = [0x5a5f6b, 0x6b4a3a, 0x3f4a5a, 0x584848];
  let seed = 7; const r = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const houses = [];
  function house(x, z, rotY, { w = 6, d = 5, h = 4.2, figure = false, mia = false } = {}) {
    const hg = new THREE.Group(); hg.position.set(x, 0, z); hg.rotation.y = rotY; g.add(hg);
    const m = siding.clone(); m.color = new THREE.Color(palette[Math.floor(r() * palette.length)]);
    box(hg, [w, h, d], [0, h / 2, 0], m);
    const shape = new THREE.Shape(); shape.moveTo(-w / 2 - 0.4, 0); shape.lineTo(w / 2 + 0.4, 0); shape.lineTo(0, h * 0.55); shape.lineTo(-w / 2 - 0.4, 0);
    const rg = new THREE.ExtrudeGeometry(shape, { depth: d + 0.6, bevelEnabled: false }); rg.translate(0, 0, -(d + 0.6) / 2);
    const rm = roofTex.clone(); rm.color = new THREE.Color(roofCols[Math.floor(r() * roofCols.length)]);
    const roof = new THREE.Mesh(rg, rm); roof.position.y = h; roof.castShadow = roof.receiveShadow = true; hg.add(roof);
    box(hg, [0.6, 1.6, 0.6], [w * 0.25, h + 1.2, -d * 0.15], std(0x5a3a2a, 0.9));
    box(hg, [1.0, 2.0, 0.08], [w * 0.28, 1.0, d / 2 + 0.03], std(0x3a2418, 0.6));
    const slots = [[-w * 0.28, 1.3], [-w * 0.28, h - 1.1], [w * 0.05, h - 1.1], [w * 0.3, h - 1.1]];
    slots.forEach(([wx, wy], i) => {
      const lit = mia ? (i === 2 || i === 0) : r() > 0.35;
      const fig = figure && i === 1;
      const tex = lit ? windowTexture({ warm: !(mia && i === 2) || true, figure: fig, seed: i }) : null;
      const mat = lit ? new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: mia && i === 2 ? 0xff8fc8 : 0xffffff, emissiveIntensity: mia && i === 2 ? 2.4 : 1.5 })
        : std(0x111622, 0.2, { metalness: 0.3 });
      const pane = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 1.1), mat); pane.position.set(wx, wy, d / 2 + 0.03); hg.add(pane);
      box(hg, [1.05, 1.25, 0.05], [wx, wy, d / 2 + 0.005], std(0xe8e2d6, 0.6));
    });
    houses.push(hg); return hg;
  }
  const lots = [];
  for (let i = -4; i <= 4; i++) for (const s of [-1, 1]) {
    lots.push([i * 9 + 2, TZ + 6 + s * 10, s > 0 ? 0 : Math.PI]);               // along the east-west road
    if (Math.abs(i) >= 1) lots.push([s * 10, TZ + i * 9 - 1, s > 0 ? -Math.PI / 2 : Math.PI / 2]);   // along the north-south road
  }
  for (const [x, z, ry] of lots) {
    if (Math.abs(x + 9) < 5 && Math.abs(z - (TZ - 6)) < 5) continue;           // keep the tower clear
    if (Math.abs(x - 7) < 5 && Math.abs(z - (TZ + 16)) < 4) continue;           // Mia's lot
    house(x, z, ry, { w: 5 + r() * 2, d: 4.5 + r() * 1.5, h: 3.6 + r() * 1.6, figure: r() > 0.7 });
  }
  const miaHouse = house(7, TZ + 16, 0, { w: 6.5, d: 5.5, h: 4.6, mia: true });
  const porch = new THREE.PointLight(0xffb36b, 4, 6, 1.6); porch.position.set(7 + 1.82, 2.4, TZ + 16 + 3.4); g.add(porch);

  // street lights (emissive heads, a few real lights)
  const poleM = std(0x222428, 0.5, { metalness: 0.6 });
  const headM = new THREE.MeshStandardMaterial({ color: 0xffe2b0, emissive: 0xffc070, emissiveIntensity: 4 });
  for (let i = -5; i <= 5; i++) for (const s of [-1, 1]) {
    const x = i * 11 + 4, z = TZ + 6 + s * 4.4;
    box(g, [0.14, 5, 0.14], [x, 2.5, z], poleM); box(g, [0.1, 0.1, 1.0], [x, 4.95, z - s * 0.45], poleM);
    const hd = new THREE.Mesh(new THREE.SphereGeometry(0.2, 12, 8), headM); hd.position.set(x, 4.8, z - s * 0.9); g.add(hd);
    if (Math.abs(i) <= 1) { const l = new THREE.PointLight(0xffb870, 18, 14, 1.6); l.position.set(x, 4.6, z - s * 0.9); g.add(l); }
  }
  // trees
  const treeCols = [0x1f3320, 0x2a3f22, 0x17261a, 0x33452a];
  for (let i = 0; i < 26; i++) {
    const x = (r() - 0.5) * 90, z = TZ + (r() - 0.5) * 90;
    if (Math.abs(x) < 6 || Math.abs(z - TZ - 6) < 6) continue;
    const t = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.28, 3, 8), bark); t.position.set(x, 1.5, z); t.castShadow = true; g.add(t);
    foliage(g, { center: [x, 3.8, z], radii: [1.6, 1.8, 1.6], count: 500, colors: treeCols, core: 0x0c140c, seed: 40 + i, size: [0.25, 0.45] });
  }
  // moon + moonlight
  const moonBall = new THREE.Mesh(new THREE.SphereGeometry(5, 32, 16), new THREE.MeshBasicMaterial({ color: 0xdfe8ff }));
  moonBall.position.set(-40, 55, TZ - 110); g.add(moonBall);
  const moonL = new THREE.DirectionalLight(0x8fa8ff, 1.1); moonL.position.set(-30, 50, TZ - 40); moonL.target.position.set(0, 0, TZ);
  moonL.castShadow = true; moonL.shadow.mapSize.set(2048, 2048); moonL.shadow.bias = -0.001; moonL.shadow.normalBias = 0.05;
  Object.assign(moonL.shadow.camera, { left: -45, right: 45, top: 45, bottom: -45, near: 1, far: 160 });
  g.add(moonL, moonL.target);
  const hemi = new THREE.HemisphereLight(0x51608f, 0x141016, 0.5); g.add(hemi);
  // storm: rain near Mia's house + lightning bolt behind it
  const rainM = rain(g, { box: [1, 13, 0, 9, TZ + 18, TZ + 27], count: 2600 });
  const bolt = lightningBolt(g, { from: [16, 45, TZ - 20], to: [11, 6, TZ - 14] });
  const flash = new THREE.DirectionalLight(0xdfe6ff, 0); flash.position.set(14, 40, TZ - 30); flash.target.position.set(7, 0, TZ + 16); g.add(flash, flash.target);
  return { group: g, towerClock, tower, miaHouse, rain: rainM, bolt, flash, moonL, hemi, porch };
}

const lerp = (a, b, t) => a + (b - a) * t;
