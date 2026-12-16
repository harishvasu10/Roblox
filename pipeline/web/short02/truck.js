// The midnight ice cream truck (assets/truck.glb from blender/build_short02.py), brought to life in three.js:
// headlights + beams, roof bulbs, spinning wheels, swinging rear freezer doors, frosty freezer full of name tubs,
// a menu board drawn on a canvas (flavors named after the kids it took) and a sign over the window.
// Truck space: front = +X, serving window faces +Z, ground at y = 0.
import * as THREE from 'three';
import { loadGLB } from '../lib/roblox.js';

const FONT = 'Lilita One';
async function font() {
  if ([...document.fonts].some(f => f.family === FONT)) return;
  const face = new FontFace(FONT, `url(${new URL('../../assets/fonts/LilitaOne-Regular.ttf', import.meta.url).href})`);
  await face.load(); document.fonts.add(face);
}
function canvasTex(w, h, draw, flipY = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.flipY = flipY; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}

export const FLAVORS = ['MINT MAYA', 'ROCKY ROAD RYAN', 'BUBBLEGUM BELLA', 'COOKIE CHLOE', 'FUDGE FINN', 'PEACH PRIYA', 'CARAMEL CARL'];
function menuTex(withLeo) {
  return canvasTex(768, 1024, (g, w, h) => {
    g.fillStyle = '#1d1a24'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#f3c6d0'; g.lineWidth = 14; g.strokeRect(14, 14, w - 28, h - 28);
    g.fillStyle = '#ffd6e0'; g.font = `96px "${FONT}"`; g.textAlign = 'center';
    g.fillText('MENU', w / 2, 120);
    g.font = `40px "${FONT}"`; g.fillStyle = '#9fe3c8'; g.fillText('EVERY SCOOP: 1 COIN', w / 2, 175);
    g.textAlign = 'left';
    const rows = withLeo ? [...FLAVORS.slice(0, 6), 'LEO LIME'] : FLAVORS;
    rows.forEach((f, i) => {
      const y = 265 + i * 104, leo = withLeo && f === 'LEO LIME';
      g.font = `${leo ? 64 : 56}px "${FONT}"`;
      g.fillStyle = leo ? '#b6ff4a' : '#fff6e8'; g.fillText(f, 60, y);
      g.fillStyle = 'rgba(255,255,255,0.25)'; g.fillRect(60, y + 18, w - 120, 4);
      if (leo) {
        g.save(); g.translate(w - 120, y - 22); g.rotate(-0.2);
        g.fillStyle = '#ff2a2a'; g.fillRect(-70, -34, 140, 60);
        g.fillStyle = '#fff'; g.font = `44px "${FONT}"`; g.textAlign = 'center'; g.fillText('NEW', 0, 10); g.restore();
      }
    });
  }, false);
}
function signTex() {
  return canvasTex(2048, 224, (g, w, h) => {
    const grd = g.createLinearGradient(0, 0, w, 0); grd.addColorStop(0, '#f7b7c4'); grd.addColorStop(1, '#fbe3c9');
    g.fillStyle = grd; g.fillRect(0, 0, w, h);
    g.font = `150px "${FONT}"`; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.lineWidth = 16; g.strokeStyle = '#7a1e2e'; g.strokeText('SWEET DREAMS ICE CREAM', w / 2, h / 2 + 6);
    g.fillStyle = '#fff8ec'; g.fillText('SWEET DREAMS ICE CREAM', w / 2, h / 2 + 6);
  }, false);
}
export function labelTex(name, { frost = 0.4 } = {}) {
  return canvasTex(256, 128, (g, w, h) => {
    g.fillStyle = '#f4efe4'; g.fillRect(0, 0, w, h);
    g.fillStyle = `rgba(190,225,255,${frost})`; g.fillRect(0, 0, w, h);
    g.font = `${name.length > 5 ? 54 : 70}px "${FONT}"`; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillStyle = '#2a2430'; g.fillText(name, w / 2, h / 2 + 4);
  });
}

// One tub of "ice cream" with a name label on its front and lid. group.userData.jiggle(t, amount)
export function makeTub(name, color = 0xf2c9d4) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.13, 0.22, 24, 1, true),
    new THREE.MeshStandardMaterial({ color: 0xf6f1e8, roughness: 0.5, side: THREE.DoubleSide }));
  body.position.y = 0.11; g.add(body);
  const cream = new THREE.Mesh(new THREE.SphereGeometry(0.15, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color, roughness: 0.65 }));
  cream.scale.y = 0.45; cream.position.y = 0.21; g.add(cream);
  const lid = new THREE.Mesh(new THREE.CylinderGeometry(0.158, 0.158, 0.025, 28), new THREE.MeshStandardMaterial({ color: 0xe8e3da, roughness: 0.4 }));
  lid.position.y = 0.235; g.add(lid);
  const lab = labelTex(name);
  const top = new THREE.Mesh(new THREE.PlaneGeometry(0.24, 0.12), new THREE.MeshStandardMaterial({ map: lab, roughness: 0.6 }));
  top.rotation.x = -Math.PI / 2; top.position.y = 0.249; g.add(top);
  const front = new THREE.Mesh(new THREE.PlaneGeometry(0.2, 0.1), new THREE.MeshStandardMaterial({ map: lab, roughness: 0.6, transparent: true }));
  front.position.set(0, 0.11, 0.148); g.add(front);
  const frostM = new THREE.Mesh(new THREE.CylinderGeometry(0.152, 0.132, 0.222, 24, 1, true),
    new THREE.MeshStandardMaterial({ color: 0xdff2ff, roughness: 0.2, transparent: true, opacity: 0.28 }));
  frostM.position.y = 0.11; g.add(frostM);
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  g.userData = { lid, name, jiggle(t, k) { lid.position.y = 0.235 + k * Math.max(0, Math.sin(t * 23 + name.length)) * 0.03; lid.rotation.z = k * 0.25 * Math.sin(t * 17); g.rotation.z = k * 0.06 * Math.sin(t * 29); } };
  return g;
}

export async function loadTruck(scene) {
  await font();
  const gltf = await loadGLB('truck.glb');
  const root = gltf.scene; root.name = 'truckRoot';
  const P = {};
  root.traverse(o => { if (o.name) P[o.name.replace(/[._:]\d+$/, '')] = o; if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  // Harish's review (2026-12-11): the box's floor slab and end wall shared faces with the outer side panels, so the
  // bottom of the truck z-fought (flickered) as the camera moved. Pull each inner part 1-2 cm inside the shell.
  const squeeze = (m, f) => { if (!m || !m.geometry) return; const g = m.geometry; g.computeBoundingBox(); const b = g.boundingBox, pos = g.attributes.position;
    for (let i = 0; i < pos.count; i++) for (const [ax, lo, hi] of f) { const v = pos.getComponent(i, ax), mn = b.min.getComponent(ax), mx = b.max.getComponent(ax); pos.setComponent(i, ax, lo + (v - mn) / (mx - mn) * (hi - lo)); }
    pos.needsUpdate = true; g.computeBoundingBox(); g.computeBoundingSphere(); };
  squeeze(P.BoxFloor, [[0, -2.685, 0.985], [1, 0.565, 0.62], [2, -1.135, 1.135]]);
  squeeze(P.BoxWallFront, [[0, 0.93, 0.99], [1, 0.565, 2.94], [2, -1.07, 1.07]]);
  squeeze(P.TrimL, [[0, -1.81, -1.742], [1, 1.542, 2.508]]); squeeze(P.TrimR, [[0, 0.042, 0.11], [1, 1.542, 2.508]]);   // window trims stand proud of the opening's edges
  scene.add(root);
  const mats = {};
  root.traverse(o => { if (o.isMesh && o.material) mats[o.material.name] = o.material; });

  // menu + sign
  const menuBase = menuTex(false), menuLeo = menuTex(true);
  P.MenuBoard.material = new THREE.MeshStandardMaterial({ map: menuBase, emissiveMap: menuBase, emissive: 0xffffff, emissiveIntensity: 0.55, roughness: 0.5 });
  const sign = signTex();
  P.SideSign.material = new THREE.MeshStandardMaterial({ map: sign, emissiveMap: sign, emissive: 0xffffff, emissiveIntensity: 0.25, roughness: 0.5 });

  // headlights: spot lights + soft visible beams
  const beams = [];
  const beamMat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { color: { value: new THREE.Color(0xfff0c8) }, strength: { value: 0.22 } },
    vertexShader: 'varying float vY; varying vec3 vN; varying vec3 vV; void main(){ vY = uv.y; vec4 mv = modelViewMatrix*vec4(position,1.0); vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }',
    fragmentShader: 'uniform vec3 color; uniform float strength; varying float vY; varying vec3 vN; varying vec3 vV; void main(){ float rim = pow(abs(dot(vN, vV)), 1.5); gl_FragColor = vec4(color, strength * pow(vY, 1.6) * rim); }',
  });
  const spots = [];
  for (const s of ['L', 'R']) {
    const aim = P['HeadlightAim' + s];
    const sp = new THREE.SpotLight(0xfff0cc, 32, 28, 0.42, 0.5, 1.4);
    sp.position.set(0, 0, 0); aim.add(sp);
    const tgt = new THREE.Object3D(); tgt.position.set(10, -1.1, 0); aim.add(tgt); sp.target = tgt;
    if (s === 'L') { sp.castShadow = true; sp.shadow.mapSize.set(1024, 1024); sp.shadow.bias = -0.002; }
    spots.push(sp);
    const beam = new THREE.Mesh(new THREE.ConeGeometry(2.2, 9, 32, 1, true), beamMat);
    beam.geometry.translate(0, -4.5, 0); beam.rotation.z = Math.PI / 2 + 0.08; aim.add(beam); beams.push(beam);
  }
  // fill: warm glow from the roof bulbs, a fluorescent tube inside the serving box, a sickly green rim from the menu
  const bulbGlow = [new THREE.PointLight(0xffc27a, 5, 7, 1.6), new THREE.PointLight(0xffc27a, 5, 7, 1.6)];
  bulbGlow[0].position.set(-1.8, 3.2, -1.6); bulbGlow[1].position.set(-1.8, 3.2, 1.6); bulbGlow.forEach(l => root.add(l));
  const tube = new THREE.PointLight(0xc8f0d8, 3.5, 3.5, 1.4); tube.position.set(-0.8, 2.75, -0.2); root.add(tube);
  const menuGlow = new THREE.PointLight(0x9cffc8, 1.5, 3, 1.6); menuGlow.position.set(-2.27, 2.05, 1.6); root.add(menuGlow);
  // freezer: cold light + tubs on three shelves (facing the rear doors, -X)
  const fl = new THREE.PointLight(0x9fd8ff, 0, 5, 1.5); P.FreezerLight.add(fl);
  const tubs = [];
  const names = ['MAYA', 'RYAN', 'BELLA', 'CHLOE', 'FINN', 'PRIYA', 'CARL', 'ETHAN', 'ZOE', 'NOAH', 'LILY', 'OWEN', 'AVA', 'MILO', 'JADE', 'KAI', 'RUBY', 'ELI', 'NORA', 'LUCA', 'IVY'];
  const cols = [0xf2c9d4, 0xbfe8d0, 0x6b4430, 0xf7e6b0, 0xc9b8f0, 0xffc9a0];
  const shelfY = [1.02, 1.67, 2.32], X0 = -2.7;
  // walk-in aisle (Harish: nobody may pass through shelves): the GLB cabinet spans the full width, so swap it for
  // two narrow side racks, leave a 1.4 m aisle down the middle and close its back with a dark strip curtain
  for (const k of ['FreezerShelf0', 'FreezerShelf1', 'FreezerShelf2', 'FreezerBack']) if (P[k]) P[k].visible = false;
  const frostM = mats.truck_frost || new THREE.MeshStandardMaterial({ color: 0xcce6f7, roughness: 0.35 });
  const AZ = 0.72, RW = 0.31, RZ = AZ + RW / 2;          // aisle half-width, rack width, rack centre
  for (const s of [-1, 1]) {
    for (const y of [1.0, 1.65, 2.3]) { const sh = new THREE.Mesh(new THREE.BoxGeometry(1.15, 0.04, RW), frostM); sh.position.set(X0 + 0.65, y, s * RZ); root.add(sh); }
    const bk = new THREE.Mesh(new THREE.BoxGeometry(0.06, 1.9, RW + 0.04), frostM); bk.position.set(X0 + 1.25, 1.55, s * (RZ + 0.02)); root.add(bk);
    for (const x of [X0 + 0.1, X0 + 1.2]) { const up = new THREE.Mesh(new THREE.BoxGeometry(0.04, 1.9, 0.04), frostM); up.position.set(x, 1.55, s * (AZ + 0.02)); root.add(up); }   // thin uprights keep the racks readable from the doors
  }
  const curtain = new THREE.Group(); root.add(curtain);
  const stripM = new THREE.MeshStandardMaterial({ color: 0x4f6a7a, roughness: 0.3, transparent: true, opacity: 0.94 });
  for (let i = 0; i < 8; i++) { const st = new THREE.Mesh(new THREE.BoxGeometry(0.012, 1.9, 0.19), stripM); st.position.set(X0 + 1.24 - (i % 2) * 0.014, 1.55, -AZ + 0.09 + i * 0.18); curtain.add(st); }
  let n = 0;
  for (const y of shelfY) for (const s of [-1, 1]) for (let j = 0; j < 3; j++) {
    if (y === shelfY[1] && s === 1 && j === 0) continue;   // Leo's spot
    const tub = makeTub(names[n % names.length], cols[n % cols.length]);
    tub.position.set(X0 + 0.28 + j * 0.34, y + 0.02, s * RZ);
    tub.rotation.y = -Math.PI / 2; root.add(tub); tubs.push(tub); n++;
  }
  const leoTub = makeTub('LEO', 0xb6ff4a); leoTub.position.set(X0 + 0.28, shelfY[1] + 0.02, RZ); leoTub.rotation.y = -Math.PI / 2; leoTub.visible = false; root.add(leoTub);

  let menuState = 'base';
  const truck = {
    root, P, tubs, leoTub, curtain, spots, beams, freezerLight: fl,
    // lights 0..1 headlights, bulbs 0..1, doors 0..1 open, menu 'base' | 'leo', roll = metres travelled (spins wheels)
    update(t, { lights = 1, bulbs = 1, doors = 0, menu = 'base', roll = 0, jiggle = 0, flicker = 0 } = {}) {
      const fk = flicker ? (Math.sin(t * 61) * Math.sin(t * 23) > 0.3 ? 0.25 : 1) : 1;
      spots.forEach(s => { s.intensity = 9 * lights * fk; });
      beamMat.uniforms.strength.value = 0; beams.forEach(b => { b.visible = false; });   // no hazy beam cones (Harish: no light spread)
      if (mats.truck_headlight) mats.truck_headlight.emissiveIntensity = 4 * lights * fk;
      if (mats.truck_bulb) mats.truck_bulb.emissiveIntensity = 3 * bulbs * (0.85 + 0.15 * Math.sin(t * 9));
      bulbGlow.forEach(l => { l.intensity = 5 * bulbs; }); tube.intensity = 3.5 * bulbs * (flicker ? fk : 1); menuGlow.intensity = 1.5 * bulbs;
      if (mats.truck_taillight) mats.truck_taillight.emissiveIntensity = 2 * lights;
      P.RearDoorL.rotation.y = doors * 1.9; P.RearDoorR.rotation.y = -doors * 1.9;
      fl.intensity = 2.2 * doors;
      if (mats.truck_frost) mats.truck_frost.emissiveIntensity = 0.05 + 0.15 * doors;
      for (const w of ['WheelFL', 'WheelFR', 'WheelBL', 'WheelBR']) if (P[w]) P[w].rotation.z = -roll / 0.45;
      tubs.forEach((tb, i) => tb.userData.jiggle(t + i * 0.37, jiggle * (0.6 + 0.4 * (i % 2))));
      leoTub.userData.jiggle(t, jiggle);
      if (menu !== menuState) { const m = menu === 'leo' ? menuLeo : menuBase; P.MenuBoard.material.map = m; P.MenuBoard.material.emissiveMap = m; P.MenuBoard.material.needsUpdate = true; menuState = menu; }
    },
    // put a character behind the serving window, facing out (+Z in truck space)
    serve(ch, { dx = 0, lean = 0 } = {}) {
      root.updateMatrixWorld(true);
      const p = new THREE.Vector3(); P.ServeSpot.getWorldPosition(p);
      ch.root.position.copy(p); ch.root.position.x += dx; ch.root.position.z += lean;
      ch.root.rotation.y = root.rotation.y;
    },
    world(name) { root.updateMatrixWorld(true); return P[name].getWorldPosition(new THREE.Vector3()); },
  };
  return truck;
}
