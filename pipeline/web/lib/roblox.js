// Reusable three.js toolkit for Roblox-style (R6) character animation.
// Characters come from Blender (blender/build_characters.py -> assets/<name>.glb).
// Every part (Torso, Head, LeftArm, RightArm, LeftLeg, RightLeg) has its pivot at its joint,
// so animating is just rotating parts. Characters face +Z; negative rotation.x swings a limb forward.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

export const W = 1080, H = 1920, FPS = 30;
export const FACE = { neutral: 0, happy: 1, scared: 2, shocked: 3, asleep: 4, creepy: 5, relieved: 6, crying: 7,
  // second atlas (assets/faces2.png, call useFaceAtlas2() once before loading characters)
  grin: 8, stare: 9, giggle: 10, determined: 11, lost: 12, shivering: 13, scream: 14, hollow: 15,
  // third atlas (faces3_googly.png, tools/make_faces_talk.py): talking mouths + key-word expressions
  talk_half: 16, talk_open: 17, worried: 18, worried_talk: 19, angry: 20, angry_talk: 21, hypnotized: 22, determined_talk: 23,
  // atlases 4-5 (Sens only, tools/make_faces_sens2.py): SensBlox "A Stairway Rises" expressions
  surprised_o: 24, laugh: 25, cry_open: 26, sad_tear: 27, content: 28, frown: 29, squint: 30, side_glance: 31,
  laugh_wink: 32, smile_open: 33, awe_up: 34, sob: 35, terrified_tear: 36, gasp: 37, smirk: 38, hurt: 39, creepy_in: 40 };
// Mouth follows the voice: base expression + loudness 0..1 -> face name (only for the character saying the words)
const TALK = { neutral: ['neutral', 'talk_half', 'talk_open'], worried: ['worried', 'worried_talk', 'worried_talk'], scared: ['worried', 'worried_talk', 'worried_talk'],
  angry: ['angry', 'angry_talk', 'angry_talk'], determined: ['determined', 'determined_talk', 'determined_talk'], happy: ['happy', 'talk_half', 'relieved'] };
export function talkFace(base, level) { const t = TALK[base] || TALK.neutral; return level < 0.12 ? t[0] : level < 0.45 ? t[1] : t[2]; }
let FACES2 = null, FACES1 = null, FACES3 = null, FACES4 = null, FACES5 = null, FACES6 = null;
// Competitor-style big round eyes (tools/make_faces_googly.py). Call once before loading characters.
export async function useGooglyFaces() {
  const load = async (f) => { const t = await new THREE.TextureLoader().loadAsync(new URL('../../assets/' + f, import.meta.url).href);
    t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; return t; };
  FACES4 = FACES5 = FACES6 = null; FACE_ZOOM = 1; FACES1 = await load('faces_googly.png'); FACES2 = await load('faces2_googly.png'); FACES3 = await load('faces3_googly.png');
}
// SensBlox-style faces (tools/make_faces_sens.py): thin oval eyes, brows, small mouths. Same names as the googly set.
export let FACE_ZOOM = 1;   // >1 draws the face features bigger on the head (SensBlox-size faces), Short #5: 1.35
export async function useSensFaces({ zoom = 1 } = {}) {
  FACE_ZOOM = zoom;
  const load = async (f) => { const t = await new THREE.TextureLoader().loadAsync(new URL('../../assets/' + f, import.meta.url).href);
    t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; return t; };
  FACES1 = await load('faces_sens.png'); FACES2 = await load('faces2_sens.png'); FACES3 = await load('faces3_sens.png');
  FACES4 = await load('faces4_sens.png'); FACES5 = await load('faces5_sens.png'); FACES6 = await load('faces6_sens.png');
}
// Strong-emotion cast faces (tools/make_faces_emote.py, Short #4 v4.6): thick angled brows, lids, big mouths, tears; same 24 names
export async function useEmoteFaces() {
  const load = async (f) => { const t = await new THREE.TextureLoader().loadAsync(new URL('../../assets/' + f, import.meta.url).href);
    t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; return t; };
  FACES4 = FACES5 = FACES6 = null; FACE_ZOOM = 1; FACES1 = await load('faces_emote.png'); FACES2 = await load('faces2_emote.png'); FACES3 = await load('faces3_emote.png');
}
export async function useFaceAtlas2() {
  FACES2 = await new THREE.TextureLoader().loadAsync(new URL('../../assets/faces2.png', import.meta.url).href);
  FACES2.colorSpace = THREE.SRGBColorSpace; FACES2.flipY = false;
}

// ---------- math helpers ----------
export const clamp01 = (x) => Math.max(0, Math.min(1, x));
export const ease = (x) => { x = clamp01(x); return x * x * (3 - 2 * x); };
export const easeOut = (x) => 1 - Math.pow(1 - clamp01(x), 3);
export const lerp = (a, b, t) => a + (b - a) * t;
export const lerp3 = (a, b, t) => new THREE.Vector3(lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t));
export const noise = (t, s = 0) => Math.sin(t * 13.1 + s) * 0.6 + Math.sin(t * 7.3 + s * 2.1) * 0.4;

// ---------- stage: renderer + scene + camera + post ----------
export function createStage({ background = 0x87b5e8, fog = null, exposure = 1.1, bloom = 0.25, vignette = 1.1 } = {}) {
  const scale = parseFloat(new URLSearchParams(location.search).get('scale') || '1');
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(W * scale, H * scale);
  renderer.setPixelRatio(1);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = exposure;
  document.body.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(background);
  if (fog) scene.fog = new THREE.FogExp2(fog.color, fog.density);
  const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 200);

  const composer = new EffectComposer(renderer);
  composer.setSize(W * scale, H * scale);
  composer.addPass(new RenderPass(scene, camera));
  if (bloom > 0) composer.addPass(new UnrealBloomPass(new THREE.Vector2(W * scale, H * scale), bloom, 0.5, 0.85));
  if (vignette > 0) composer.addPass(new ShaderPass({
    uniforms: { tDiffuse: { value: null }, amount: { value: vignette } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: 'uniform sampler2D tDiffuse; uniform float amount; varying vec2 vUv; void main(){ vec4 c = texture2D(tDiffuse, vUv); vec2 d = vUv - 0.5; d.x *= 0.5625; float v = smoothstep(0.75, 0.2, length(d) * amount); gl_FragColor = vec4(c.rgb * mix(0.45, 1.0, v), c.a); }'
  }));
  composer.addPass(new OutputPass());
  return { renderer, scene, camera, composer, scale };
}

// Standard daylight rig (sun with soft shadows + sky fill). Returns the lights so a shot can animate them.
export function daylight(scene, { sun = 2.6, sky = 1.2, target = [0, 0, 0] } = {}) {
  const hemi = new THREE.HemisphereLight(0xcfe6ff, 0x5a4a3a, sky);
  const sunL = new THREE.DirectionalLight(0xfff1d6, sun);
  sunL.position.set(target[0] + 6, 10, target[2] + 7);
  sunL.target.position.set(...target);
  sunL.castShadow = true;
  sunL.shadow.mapSize.set(2048, 2048);
  sunL.shadow.bias = -0.002; sunL.shadow.normalBias = 0.05;
  Object.assign(sunL.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 1, far: 40 });
  scene.add(hemi, sunL, sunL.target);
  return { hemi, sun: sunL };
}

// Roblox-style studded baseplate (procedural texture, no download needed).
export function baseplate(scene, { size = 40, color = '#4f9a3a' } = {}) {
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d');
  g.fillStyle = color; g.fillRect(0, 0, 128, 128);
  g.strokeStyle = 'rgba(0,0,0,0.12)'; g.lineWidth = 3; g.strokeRect(0, 0, 128, 128);
  g.fillStyle = 'rgba(255,255,255,0.10)'; g.beginPath(); g.arc(64, 64, 30, 0, Math.PI * 2); g.fill();
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.repeat.set(size / 0.7, size / 0.7);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.9 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true;
  scene.add(floor);
  return floor;
}

// A plain coloured block (props, buildings, trees) in metres.
export function brick(scene, size, pos, color, { rough = 0.8, rotY = 0 } = {}) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(...size), new THREE.MeshStandardMaterial({ color, roughness: rough }));
  m.position.set(...pos); m.rotation.y = rotY; m.castShadow = m.receiveShadow = true;
  scene.add(m);
  return m;
}

// ---------- assets ----------
const loader = new GLTFLoader();
export const loadGLB = (file) => new Promise((ok, bad) => loader.load(new URL('../../assets/' + file, import.meta.url).href, ok, undefined, bad));

export async function loadSet(scene, file) {
  const g = await loadGLB(file);
  g.scene.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; } });
  scene.add(g.scene);
  const parts = {}; g.scene.traverse(o => { if (o.name) parts[o.name.replace(/[._:]\d+$/, '')] = o; });
  return { root: g.scene, parts };
}

// ---------- characters ----------
const JOINTS = ['Torso', 'Head', 'LeftArm', 'RightArm', 'LeftLeg', 'RightLeg'];

export class Character {
  constructor(gltfScene) {
    this.root = gltfScene;
    this.p = {};
    this.root.traverse(o => {
      if (o.isMesh) { o.castShadow = o.receiveShadow = true; }
      if (o.name) this.p[o.name.replace(/[._:]\d+$/, '')] = o;
    });
    this.rest = { torsoY: this.p.Torso.position.y };
    this.faceMeshes = [];
    this.root.traverse(o => { if (o.isMesh && o.material && o.material.map && /^Face/.test(o.name)) this.faceMeshes.push(o); });
    this.faceMeshes.forEach(o => {               // give each character its own copy of the face texture
      const m = o.material.clone(); m.map = FACES1 ? FACES1.clone() : m.map.clone();
      m.map.repeat.set(0.25, 0.5); m.transparent = true; m.alphaTest = 0.4;
      o.material = m; o.userData.maps = [m.map];
      if (FACES2) { const m2 = FACES2.clone(); m2.repeat.set(0.25, 0.5); o.userData.maps.push(m2); }
      if (FACES3) { const m3 = FACES3.clone(); m3.repeat.set(0.25, 0.5); o.userData.maps.push(m3); }
      for (const F of [FACES4, FACES5, FACES6]) if (F && o.userData.maps.length >= 3) { const m4 = F.clone(); m4.repeat.set(0.25, 0.5); o.userData.maps.push(m4); }
    });
    this.setFace('neutral');
  }
  // cell: a FACE name or 0..7. glow > 0 makes the face emissive (creepy eyes in the dark).
  setFace(cell, glow = 0) {
    const c = typeof cell === 'string' ? FACE[cell] : cell;
    if (c === this._face && glow === this._glow) return;
    this._face = c; this._glow = glow;
    for (const o of this.faceMeshes) {
      const want = Math.floor(c / 8), atlas = o.userData.maps[want] ? want : 0, cc = c % 8;
      if (o.material.map !== o.userData.maps[atlas]) o.material.map = o.userData.maps[atlas];
      const z = FACE_ZOOM; o.material.map.repeat.set(0.25 / z, 0.5 / z);
      o.material.map.offset.set((cc % 4) * 0.25 + 0.25 * (0.5 - 0.5 / z), Math.floor(cc / 4) * 0.5 + 0.5 * (235 / 512 - 0.5 / z));
      o.material.map.needsUpdate = true;
      if (glow) { o.material.emissiveMap = o.material.map; o.material.emissive = new THREE.Color(0xffffff); o.material.emissiveIntensity = glow; }
      else { o.material.emissiveIntensity = 0; }
      o.material.needsUpdate = true;
    }
  }
  // pose: { Torso:[x,y,z], Head:[...], LeftArm:[...], ..., bob: metres }
  applyPose(pose) {
    for (const j of JOINTS) {
      const r = pose[j] || [0, 0, 0];
      this.p[j].rotation.set(r[0], r[1], r[2]);
    }
    this.p.Torso.position.y = this.rest.torsoY + (pose.bob || 0);
  }
  place(x, z, heading = 0, y = 0) { this.root.position.set(x, y, z); this.root.rotation.y = heading; }
}

export async function loadCharacter(scene, name) {
  const g = await loadGLB(name + '.glb');
  const ch = new Character(g.scene);
  scene.add(ch.root);
  return ch;
}

// ---------- animation clips: (t seconds, options) -> pose ----------
// Speeds are in strides per second. All clips are loopable and can be blended with blendPoses.
export const CLIPS = {
  idle: (t) => {
    const b = Math.sin(t * 2.2);
    return { Torso: [0, 0, 0], Head: [0.03 * b, 0.08 * Math.sin(t * 0.7), 0],
      LeftArm: [0, 0, 0.05 + 0.02 * b], RightArm: [0, 0, -0.05 - 0.02 * b], bob: 0.006 * b };
  },
  walk: (t, { speed = 1.8 } = {}) => {
    const s = Math.sin(t * Math.PI * speed), c = Math.cos(t * Math.PI * speed * 2);
    return { Torso: [0.04, 0.06 * s, 0], Head: [-0.04, -0.05 * s, 0],
      LeftArm: [0.6 * s, 0, 0.05], RightArm: [-0.6 * s, 0, -0.05],
      LeftLeg: [-0.65 * s, 0, 0], RightLeg: [0.65 * s, 0, 0], bob: 0.03 * Math.abs(c) };
  },
  run: (t, { speed = 3 } = {}) => {
    const s = Math.sin(t * Math.PI * speed), c = Math.cos(t * Math.PI * speed * 2);
    return { Torso: [0.22, 0.1 * s, 0], Head: [-0.2, -0.08 * s, 0],
      LeftArm: [1.0 * s - 0.2, 0, 0.1], RightArm: [-1.0 * s - 0.2, 0, -0.1],
      LeftLeg: [-1.0 * s, 0, 0], RightLeg: [1.0 * s, 0, 0], bob: 0.06 * Math.abs(c) };
  },
  wave: (t) => {
    const w = Math.sin(t * 12);
    return { Torso: [0, 0, 0.03], Head: [0, 0, -0.08],
      RightArm: [-0.15, 0, -3.0 + 0.25 * w], LeftArm: [0, 0, 0.06], bob: 0.004 * Math.sin(t * 4) };
  },
  scared: (t) => {   // flinch back, arms up, trembling
    const tr = Math.sin(t * 45) * 0.03;
    return { Torso: [-0.18 + tr, 0, 0], Head: [-0.15, tr, 0],
      LeftArm: [-1.6, 0, 0.35 + tr], RightArm: [-1.6, 0, -0.35 - tr],
      LeftLeg: [0.12, 0, 0.06], RightLeg: [-0.1, 0, -0.06], bob: -0.03 };
  },
  lookAround: (t) => {
    const k = Math.sin(t * 1.6);
    return { Torso: [0, 0.12 * k, 0], Head: [0.05, 0.7 * Math.sign(k) * Math.min(1, Math.abs(k) * 2.5), 0],
      LeftArm: [0, 0, 0.05], RightArm: [0, 0, -0.05], bob: 0.005 * Math.sin(t * 2.2) };
  },
  jump: (t, { duration = 0.8 } = {}) => {   // one-shot: crouch, launch, land. Returns bob as height.
    const k = clamp01(t / duration);
    const h = k < 0.2 ? -0.08 * Math.sin(k / 0.2 * Math.PI) : k < 0.85 ? 0.55 * Math.sin((k - 0.2) / 0.65 * Math.PI) : -0.06 * Math.sin((k - 0.85) / 0.15 * Math.PI);
    const air = k > 0.2 && k < 0.85 ? 1 : 0;
    return { Torso: [0.05, 0, 0], Head: [-0.1 * air, 0, 0],
      LeftArm: [0, 0, 2.6 * air + 0.05], RightArm: [0, 0, -2.6 * air - 0.05],
      LeftLeg: [-0.4 * air, 0, 0], RightLeg: [0.3 * air, 0, 0], bob: h };
  },
  sit: () => ({ Torso: [0, 0, 0], LeftLeg: [-Math.PI / 2, 0, 0], RightLeg: [-Math.PI / 2, 0, 0],
    LeftArm: [-0.5, 0, 0.1], RightArm: [-0.5, 0, -0.1], bob: -0.62 }),
};

export function blendPoses(a, b, w) {
  const out = {};
  for (const j of JOINTS) {
    const ra = a[j] || [0, 0, 0], rb = b[j] || [0, 0, 0];
    out[j] = [lerp(ra[0], rb[0], w), lerp(ra[1], rb[1], w), lerp(ra[2], rb[2], w)];
  }
  out.bob = lerp(a.bob || 0, b.bob || 0, w);
  return out;
}

// ---------- tracks: a character's whole performance as a list of segments ----------
// seg = { from, to, clip, opts, face, glow, path:[[x,z],[x,z]], heading (radians) or face the path,
//         lift: extra root height }  Clips crossfade over `fade` seconds; position eases along path.
export function performTrack(ch, track, t, { fade = 0.2 } = {}) {
  let i = track.findIndex(s => t >= s.from && t < s.to);
  if (i < 0) i = t < track[0].from ? 0 : track.length - 1;
  const s = track[i];
  const local = t - s.from;
  let pose = CLIPS[s.clip](local, s.opts || {});
  const prev = track[i - 1];
  if (prev && local < fade) pose = blendPoses(CLIPS[prev.clip](t - prev.from, prev.opts || {}), pose, ease(local / fade));
  ch.applyPose(pose);
  if (s.face !== undefined) ch.setFace(s.face, s.glow || 0);

  if (s.path) {
    const [a, b] = s.path;
    const k = s.linear ? clamp01(local / (s.to - s.from)) : ease(local / (s.to - s.from));
    const head = s.heading !== undefined ? s.heading : Math.atan2(b[0] - a[0], b[1] - a[1]);
    ch.place(lerp(a[0], b[0], k), lerp(a[1], b[1], k), head, s.lift || 0);
  } else if (s.at) {
    ch.place(s.at[0], s.at[1], s.heading || 0, s.lift || 0);
  }
  if (s.turnTo !== undefined) {   // turn smoothly to a heading over the first 0.3 s
    const prevHead = ch.root.rotation.y;
    ch.root.rotation.y = lerp(s.turnFrom ?? prevHead, s.turnTo, ease(local / 0.3));
  }
}

// ---------- camera moves (competitor grammar: push-in, snap zoom, tilt-up, orbit, handheld) ----------
export const cam = {
  pushIn(camera, t, dur, from, to, look, fov = 40) {
    camera.fov = fov; camera.position.copy(lerp3(from, to, ease(t / dur))); camera.lookAt(...look); camera.updateProjectionMatrix();
  },
  snapZoom(camera, t, fovFrom, fovTo, pos, look, snap = 0.12) {
    camera.position.set(...pos); camera.lookAt(...look);
    camera.fov = lerp(fovFrom, fovTo, easeOut(t / snap)); camera.updateProjectionMatrix();
  },
  tiltUp(camera, t, dur, pos, lookFrom, lookTo, fov = 50) {
    camera.fov = fov; camera.position.set(...pos); camera.lookAt(lerp3(lookFrom, lookTo, ease(t / dur))); camera.updateProjectionMatrix();
  },
  orbit(camera, t, dur, center, radius, height, angFrom, angTo, fov = 40) {
    const a = lerp(angFrom, angTo, ease(t / dur));
    camera.fov = fov;
    camera.position.set(center[0] + Math.sin(a) * radius, height, center[2] + Math.cos(a) * radius);
    camera.lookAt(...center); camera.updateProjectionMatrix();
  },
  follow(camera, target, offset, lookOffset = [0, 1.2, 0], fov = 40) {
    const p = target.root.position;
    camera.fov = fov;
    camera.position.set(p.x + offset[0], offset[1], p.z + offset[2]);
    camera.lookAt(p.x + lookOffset[0], lookOffset[1], p.z + lookOffset[2]); camera.updateProjectionMatrix();
  },
  shake(camera, t, amount = 0.01) {
    camera.position.x += noise(t, 1) * amount; camera.position.y += noise(t, 2) * amount;
  },
};

// ---------- make a page renderable frame-by-frame by render/render.mjs ----------
// update(t) poses everything for time t (seconds). In a normal browser it also plays live.
export function mountShot({ duration, update, composer }) {
  window.TOTAL_FRAMES = Math.round(duration * FPS);
  window.renderFrame = (f) => { update(f / FPS); composer.render(); };
  window.READY = true;
  if (!new URLSearchParams(location.search).get('headless')) {
    const t0 = performance.now();
    const loop = () => { const t = ((performance.now() - t0) / 1000) % duration; update(t); composer.render(); requestAnimationFrame(loop); };
    loop();
  }
}
