// Short #6: Jake's bedroom (shots 20, 41, 71-74). Bed against the back wall with a high frame so the taped box shows
// underneath, nightstand + red digital clock (setClock), a frosted window onto the snowy yard at night, posters, a toy shelf,
// a desk, a rug, a lamp. Built at X0 on the x axis, away from the living room; open towards +z (the camera side).
import * as THREE from 'three';
import { std, box, canvasTex, pine, gift } from './sets.js';
import { wallpaperTex, knitTex, fabricMat, books, plant, frame, photoTex, frostTex, mug } from './detail.js';
import { pbr } from '../lib/look.js';

export const BX = 40;   // room centre x

export async function buildBedroom(scene) {
  const g = new THREE.Group(); g.name = 'bedroom'; g.position.x = BX; scene.add(g);
  const W = 4.8, D = 4.4, H = 3.0, FR = 5;
  const floor = await pbr('wood_floor', { repeat: [3, 3] });
  const wp = new THREE.MeshStandardMaterial({ map: wallpaperTex(), roughness: 0.9, color: 0xc8d4e8 }); wp.map = wp.map.clone(); wp.map.repeat.set(1.7, 0.95); wp.map.needsUpdate = true;
  const trim = std(0xf2ede2, 0.5), wood = std(0x6a4a30, 0.55), dark = std(0x3a2a1e, 0.6);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(W, D + FR), floor); fl.rotation.x = -Math.PI / 2; fl.position.z = FR / 2; fl.receiveShadow = true; g.add(fl);
  box(g, [W, 0.1, D + FR], [0, H + 0.05, FR / 2], std(0xeef0f4, 0.9), { cast: false });
  // back wall (z = -D/2) with a window hole x 0.4..1.8, y 1.0..2.3; side walls solid
  const wx0 = 0.4, wx1 = 1.8, wy0 = 1.0, wy1 = 2.3;
  box(g, [wx0 + W / 2, H, 0.2], [(-W / 2 + wx0) / 2, H / 2, -D / 2 - 0.1], wp);
  box(g, [W / 2 - wx1, H, 0.2], [(wx1 + W / 2) / 2, H / 2, -D / 2 - 0.1], wp);
  box(g, [wx1 - wx0, wy0, 0.2], [(wx0 + wx1) / 2, wy0 / 2, -D / 2 - 0.1], wp);
  box(g, [wx1 - wx0, H - wy1, 0.2], [(wx0 + wx1) / 2, (H + wy1) / 2, -D / 2 - 0.1], wp);
  for (const s of [-1, 1]) box(g, [0.2, H, D + FR], [s * (W / 2 + 0.1), H / 2, FR / 2], wp);
  for (const [sx, sy, px, py] of [[wx1 - wx0 + 0.2, 0.09, (wx0 + wx1) / 2, wy0 - 0.04], [wx1 - wx0 + 0.2, 0.09, (wx0 + wx1) / 2, wy1 + 0.04],
    [0.09, wy1 - wy0, wx0 - 0.04, (wy0 + wy1) / 2], [0.09, wy1 - wy0, wx1 + 0.04, (wy0 + wy1) / 2], [0.05, wy1 - wy0, (wx0 + wx1) / 2, (wy0 + wy1) / 2], [wx1 - wx0, 0.05, (wx0 + wx1) / 2, (wy0 + wy1) / 2]])
    box(g, [sx, sy, 0.12], [px, py, -D / 2 + 0.02], trim);
  box(g, [wx1 - wx0 + 0.4, 0.05, 0.26], [(wx0 + wx1) / 2, wy0 - 0.07, -D / 2 + 0.1], trim);
  const fr = new THREE.Mesh(new THREE.PlaneGeometry(wx1 - wx0, wy1 - wy0), new THREE.MeshBasicMaterial({ map: frostTex(), transparent: true, depthWrite: false, opacity: 0.75 }));
  fr.position.set((wx0 + wx1) / 2, (wy0 + wy1) / 2, -D / 2 - 0.02); g.add(fr);
  const curt = std(0x2f4a7a, 0.95);
  for (const x of [wx0 - 0.3, wx1 + 0.3]) { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.24, 2.4, 14), curt); c.scale.set(1, 1, 0.45); c.position.set(x, 1.5, -D / 2 + 0.12); c.castShadow = true; g.add(c); }
  // outside: snowy yard, fence, pines, a night sky backdrop
  const out = new THREE.Group(); out.position.z = -D / 2; g.add(out);
  const yard = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), std(0xdfe6f0, 0.95)); yard.rotation.x = -Math.PI / 2; yard.position.set(0, 0.6, -15); out.add(yard);
  for (let i = 0; i < 12; i++) box(out, [0.08, 0.8, 0.05], [-2 + i * 0.6, 1.0, -4], std(0xd8d2c6, 0.7));
  box(out, [8, 0.07, 0.05], [1, 1.25, -4], std(0xd8d2c6, 0.7));
  for (let i = 0; i < 9; i++) pine(out, -6 + i * 1.7, -9 - (i % 3) * 2.5, 4 + (i % 4));
  const sky = new THREE.Mesh(new THREE.PlaneGeometry(60, 30), new THREE.MeshBasicMaterial({ map: canvasTex(512, 256, (c, w, h) => {
    const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#060a18'); gr.addColorStop(1, '#25314f'); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 300; i++) { c.fillStyle = `rgba(255,255,255,${Math.random() * 0.8})`; c.fillRect(Math.random() * w, Math.random() * h * 0.7, 1, 1); } }), fog: false }));
  sky.position.set(0, 8, -20); out.add(sky);
  const moonL = new THREE.DirectionalLight(0x9ab0e0, 0); moonL.position.set(BX + 1.5, 5, -D / 2 - 6); moonL.target.position.set(BX - 1, 0, 0); moonL.castShadow = true;
  moonL.shadow.mapSize.set(2048, 2048); Object.assign(moonL.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: 1, far: 20 }); scene.add(moonL, moonL.target);
  // trim, baseboards
  box(g, [W, 0.12, 0.05], [0, 0.06, -D / 2 + 0.03], trim); for (const s of [-1, 1]) box(g, [0.05, 0.12, D + FR], [s * (W / 2 - 0.03), 0.06, FR / 2], trim);
  box(g, [W, 0.1, 0.1], [0, H - 0.05, -D / 2 + 0.05], trim);
  // the bed: headboard on the back wall, high frame (box underneath shows), mattress, blue duvet, pillow, knit throw
  const bed = new THREE.Group(); bed.position.set(-1.1, 0, -D / 2); g.add(bed);
  const BL = 2.3, BW = 1.25;
  box(bed, [BW + 0.12, 1.25, 0.08], [0, 0.62, 0.05], wood);
  for (let i = 0; i < 5; i++) box(bed, [0.05, 0.6, 0.05], [-BW / 2 + 0.12 + i * (BW - 0.24) / 4, 0.75, 0.1], dark);
  box(bed, [BW + 0.12, 0.06, 0.1], [0, 1.27, 0.05], dark);
  box(bed, [BW + 0.08, 0.12, BL], [0, 0.38, BL / 2 + 0.05], wood);
  for (const [sx, sz] of [[-1, 0.13], [1, 0.13], [-1, BL - 0.03], [1, BL - 0.03]]) box(bed, [0.08, 0.335, 0.08], [sx * (BW / 2 - 0.03), 0.1675, sz], dark);   // v11 F3788: legs tucked 3 cm inside the frame (their faces were coplanar with it: the flicker where they join)
  box(bed, [BW + 0.12, 0.55, 0.06], [0, 0.42, BL + 0.06], wood);
  box(bed, [BW, 0.2, BL - 0.05], [0, 0.54, BL / 2 + 0.06], std(0xf2f0ea, 0.85));
  const duvet = box(bed, [BW + 0.06, 0.12, BL - 0.75], [0, 0.7, BL / 2 + 0.42], fabricMat(0x34558a));
  box(bed, [0.04, 0.38, BL - 0.75], [BW / 2 + 0.04, 0.55, BL / 2 + 0.42], fabricMat(0x34558a)); box(bed, [0.04, 0.38, BL - 0.75], [-BW / 2 - 0.04, 0.55, BL / 2 + 0.42], fabricMat(0x34558a));
  const kn = new THREE.MeshStandardMaterial({ map: knitTex('#b3202a', '#efe6d2'), roughness: 0.97 }); box(bed, [BW + 0.1, 0.05, 0.5], [0, 0.78, BL - 0.3], kn);
  const pillow = new THREE.Mesh(new THREE.BoxGeometry(0.75, 0.16, 0.42), std(0xf8f6f0, 0.9)); pillow.position.set(0, 0.7, 0.35); pillow.castShadow = true; bed.add(pillow);
  // nightstand + red digital clock + lamp + a glass of water
  const ns = new THREE.Group(); ns.position.set(-0.08, 0, -D / 2 + 0.3); g.add(ns);
  box(ns, [0.55, 0.62, 0.45], [0, 0.31, 0], wood); box(ns, [0.45, 0.2, 0.02], [0, 0.42, 0.23], dark); box(ns, [0.08, 0.02, 0.02], [0, 0.42, 0.25], std(0xc8a050, 0.3, { metalness: 0.7 }));
  const clockC = document.createElement('canvas'); clockC.width = 256; clockC.height = 96; const clockT = new THREE.CanvasTexture(clockC); clockT.colorSpace = THREE.SRGBColorSpace;
  const setClock = (s) => { const c = clockC.getContext('2d'); c.fillStyle = '#0a0606'; c.fillRect(0, 0, 256, 96); c.fillStyle = '#ff2a20'; c.font = 'bold 72px monospace'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(s, 128, 50); clockT.needsUpdate = true; };
  setClock('11:58');
  box(ns, [0.3, 0.13, 0.1], [-0.08, 0.68, 0.05], std(0x151515, 0.4));
  const face = new THREE.Mesh(new THREE.PlaneGeometry(0.26, 0.1), new THREE.MeshBasicMaterial({ map: clockT })); face.position.set(-0.08, 0.68, 0.101); ns.add(face);
  const clockL = new THREE.PointLight(0xff2a20, 0, 1.2, 2); clockL.position.set(-0.08, 0.7, 0.3); ns.add(clockL);
  box(ns, [0.12, 0.03, 0.12], [0.15, 0.635, -0.05], std(0x2a2a2a, 0.4)); box(ns, [0.025, 0.28, 0.025], [0.15, 0.77, -0.05], std(0x2a2a2a, 0.4));
  const shadeM = new THREE.MeshStandardMaterial({ color: 0xf0e2c0, emissive: 0xffc070, emissiveIntensity: 0, roughness: 0.8, side: THREE.DoubleSide });
  const shade = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.14, 0.16, 18, 1, true), shadeM); shade.position.set(0.15, 0.95, -0.05); ns.add(shade);
  const lampL = new THREE.PointLight(0xffc080, 0, 5, 1.6); lampL.position.set(0.15, 0.95, 0.1); lampL.castShadow = true; ns.add(lampL);
  { const gl = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.03, 0.12, 14), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.05, transparent: true, opacity: 0.4 })); gl.position.set(0.12, 0.68, 0.13); ns.add(gl); }
  // posters + photos on the left wall, a toy shelf, a desk + chair, a rug, a plant, slippers
  const poster = (x, z, w, h, draw) => { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: canvasTex(256, Math.round(256 * h / w), draw), roughness: 0.7 }));
    p.rotation.y = Math.PI / 2; p.position.set(-W / 2 + 0.01, 1.85, z); g.add(p); };
  poster(0, -0.3, 0.7, 0.95, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#0b1a3a'); gr.addColorStop(1, '#3a1a5a'); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    c.fillStyle = '#ffd84a'; for (let i = 0; i < 40; i++) c.fillRect(Math.random() * w, Math.random() * h, 2, 2); c.fillStyle = '#e8e8f0'; c.beginPath(); c.arc(w * 0.6, h * 0.35, 40, 0, 7); c.fill();
    c.fillStyle = '#c33'; c.beginPath(); c.moveTo(w * 0.3, h * 0.8); c.lineTo(w * 0.4, h * 0.5); c.lineTo(w * 0.5, h * 0.8); c.fill(); c.fillStyle = '#fff'; c.font = 'bold 30px sans-serif'; c.textAlign = 'center'; c.fillText('SPACE', w / 2, h - 20); });
  poster(0, 0.75, 0.6, 0.8, (c, w, h) => { c.fillStyle = '#1f6a3a'; c.fillRect(0, 0, w, h); c.strokeStyle = '#fff'; c.lineWidth = 5; c.strokeRect(20, 20, w - 40, h - 40); c.beginPath(); c.arc(w / 2, h / 2, 40, 0, 7); c.stroke();
    c.beginPath(); c.moveTo(20, h / 2); c.lineTo(w - 20, h / 2); c.stroke(); c.fillStyle = '#fff'; c.font = 'bold 28px sans-serif'; c.textAlign = 'center'; c.fillText('GOAL!', w / 2, 60); });
  frame(g, -W / 2 + 0.03, 1.2, 1.6, 0.3, 0.38, photoTex(2), { rotY: Math.PI / 2 });
  const sh = new THREE.Group(); sh.position.set(W / 2 - 0.2, 0, 0.2); g.add(sh);
  for (const y of [0.05, 0.6, 1.15, 1.7]) box(sh, [0.35, 0.04, 1.4], [0, y, 0], wood);
  for (const s of [-1, 1]) box(sh, [0.35, 1.75, 0.04], [0, 0.875, s * 0.7], wood);
  books(sh, -0.05, 0.62, -0.6, 0.6, { depth: 0.25, rotY: Math.PI / 2 });
  for (const [z, col] of [[0.2, 0xc0262b], [0.45, 0x2f5d9e]]) { box(sh, [0.18, 0.18, 0.18], [0, 1.26, z], std(col, 0.5)); }
  { const ball = new THREE.Mesh(new THREE.SphereGeometry(0.12, 20, 14), std(0xf2f2f2, 0.5)); ball.position.set(0, 0.19, -0.3); sh.add(ball); }
  { const robot = new THREE.Group(); robot.position.set(0, 1.72, -0.35); sh.add(robot); box(robot, [0.14, 0.18, 0.1], [0, 0.09, 0], std(0x8a9aaa, 0.3, { metalness: 0.6 })); box(robot, [0.1, 0.09, 0.09], [0, 0.23, 0], std(0x8a9aaa, 0.3, { metalness: 0.6 })); }
  plant(g, W / 2 - 0.35, 0, -D / 2 + 0.4, 1.1);
  const desk = new THREE.Group(); desk.position.set(W / 2 - 0.45, 0, 1.6); g.add(desk);
  box(desk, [0.7, 0.05, 1.1], [0, 0.75, 0], wood); for (const [sx, sz] of [[-0.3, -0.5], [0.3, -0.5], [-0.3, 0.5], [0.3, 0.5]]) box(desk, [0.05, 0.75, 0.05], [sx, 0.375, sz], dark);
  mug(desk, 0.1, 0.775, 0.3, 0x2a6a3a); books(desk, -0.15, 0.775, -0.4, 0.35, { depth: 0.2 });
  const rug = new THREE.Mesh(new THREE.CircleGeometry(1.1, 40), new THREE.MeshStandardMaterial({ map: knitTex('#3a5a8a', '#d8cfb8'), roughness: 0.97 })); rug.rotation.x = -Math.PI / 2; rug.scale.set(1.3, 1, 1); rug.position.set(0.3, 0.008, 0.7); rug.receiveShadow = true; g.add(rug);
  for (const s of [-1, 1]) box(g, [0.1, 0.06, 0.24], [-0.35 + s * 0.08, 0.03, 0.55], std(0x8a3a2a, 0.9));
  // the taped box under the bed (shots 72-74): lid taped shut, a strip of light can leak out (glow)
  const tbox = gift(g, -1.1, -D / 2 + 1.4, { w: 0.42, h: 0.3, d: 0.42, color: 0xc0262b });
  for (const r of [0, Math.PI / 2]) { const t = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.012, 0.07), std(0xd8c89a, 0.6)); t.position.y = 0.305; t.rotation.y = r + 0.6; tbox.add(t); }
  tbox.visible = false;
  return { group: g, W, D, H, bed, BL, BW, bedX: BX - 1.1, bedZ0: -D / 2, setClock, clockL, lampL, shadeM, moonL, tbox, duvet, pillow };
}
