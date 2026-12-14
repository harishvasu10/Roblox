// "Competitor quality" look kit: HDRI lighting, PBR textures, depth of field, ambient occlusion,
// colour grade, film grain and one-word pop captions (Volze/Gneef style).
import * as THREE from 'three';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { W, H } from './roblox.js';

const ASSET = (p) => new URL('../../assets/' + p, import.meta.url).href;
const texLoader = new THREE.TextureLoader();
const loadTex = (p) => new Promise((ok, bad) => texLoader.load(ASSET(p), ok, undefined, bad));

// HDRI sky: lights the whole scene (image-based lighting) and gives a soft, blurred background.
export async function hdriSky(renderer, scene, file, { envIntensity = 1, bgIntensity = 1, blur = 0.25, rotation = 0 } = {}) {
  const hdr = await new Promise((ok, bad) => new RGBELoader().load(ASSET('hdri/' + file), ok, undefined, bad));
  hdr.mapping = THREE.EquirectangularReflectionMapping;
  const pmrem = new THREE.PMREMGenerator(renderer);
  const env = pmrem.fromEquirectangular(hdr).texture;
  scene.environment = env;
  scene.environmentIntensity = envIntensity;
  scene.background = hdr;
  scene.backgroundBlurriness = blur;
  scene.backgroundIntensity = bgIntensity;
  scene.backgroundRotation.y = rotation;
  scene.environmentRotation.y = rotation;
  return env;
}

// PBR material from a Poly Haven texture set in assets/tex: <name>_diff/_nor_gl/_rough_1k.jpg
export async function pbr(name, { repeat = [1, 1], color = 0xffffff, normalScale = 1, roughness = 1 } = {}) {
  const res = globalThis.TEXRES || '1k';   // a page can ask for sharper sets (2k) where they exist; falls back to 1k
  const [map, normalMap, roughnessMap] = await Promise.all(['diff', 'nor_gl', 'rough'].map(k => loadTex(`tex/${name}_${k}_${res}.jpg`).catch(() => loadTex(`tex/${name}_${k}_1k.jpg`))));
  map.colorSpace = THREE.SRGBColorSpace;
  for (const t of [map, normalMap, roughnessMap]) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); t.anisotropy = 8; }
  return new THREE.MeshStandardMaterial({ map, normalMap, roughnessMap, color, roughness,
    normalScale: new THREE.Vector2(normalScale, normalScale) });
}

// Roblox plastic: soft matte with a faint clear coat, like the competitors' character renders.
export function plasticize(root, { roughness = 0.55, clearcoat = 0.2 } = {}) {
  root.traverse(o => {
    if (!o.isMesh || !o.material || o.material.map) return;      // leave face decals alone
    const m = o.material;
    o.material = new THREE.MeshPhysicalMaterial({ color: m.color, roughness, clearcoat, clearcoatRoughness: 0.5,
      emissive: m.emissive, emissiveIntensity: m.emissiveIntensity });
  });
}

// Grass blades as one instanced mesh, with a wind sway driven by uniforms.time.
export function grassField(scene, { count = 30000, area = [-4, 4, -2, 4], height = [0.12, 0.32], colors = [0x5f7a2e, 0x7d8a3a, 0x8a7a3c, 0x4e6a2a], seed = 1 } = {}) {
  const geo = new THREE.BufferGeometry();
  const seg = 4, pos = [], uv = [], idx = [];
  for (let i = 0; i <= seg; i++) {
    const v = i / seg, w = 0.022 * (1 - v * 0.85);
    pos.push(-w, v, 0, w, v, 0); uv.push(0, v, 1, v);
    if (i < seg) { const a = i * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
  }
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  geo.setIndex(idx); geo.computeVertexNormals();
  const uniforms = { time: { value: 0 } };
  const mat = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.8 });
  mat.onBeforeCompile = (sh) => {
    sh.uniforms.time = uniforms.time;
    sh.vertexShader = 'uniform float time;\n' + sh.vertexShader.replace('#include <begin_vertex>',
      `#include <begin_vertex>
       float bend = uv.y * uv.y;
       vec4 wp = instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0);
       transformed.z += bend * (0.06 + 0.035 * sin(time * 1.7 + wp.x * 1.3 + wp.z * 0.9));
       transformed.x += bend * 0.02 * sin(time * 2.3 + wp.z * 2.1);`);
  };
  const mesh = new THREE.InstancedMesh(geo, mat, count);
  let s = seed; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color();
  for (let i = 0; i < count; i++) {
    const x = area[0] + rnd() * (area[1] - area[0]), z = area[2] + rnd() * (area[3] - area[2]);
    const h = height[0] + rnd() * (height[1] - height[0]);
    q.setFromEuler(new THREE.Euler((rnd() - 0.5) * 0.4, rnd() * Math.PI * 2, (rnd() - 0.5) * 0.4));
    m4.compose(new THREE.Vector3(x, 0, z), q, new THREE.Vector3(1, h, 1));
    mesh.setMatrixAt(i, m4);
    mesh.setColorAt(i, c.set(colors[Math.floor(rnd() * colors.length)]).multiplyScalar(0.7 + rnd() * 0.5));
  }
  mesh.receiveShadow = true;
  scene.add(mesh);
  return { mesh, uniforms };
}

// Fallen leaves scattered on the ground.
export function leafLitter(scene, { count = 1500, area = [-4, 4, -2, 4], colors = [0xb5541f, 0x8a3b17, 0xc98a2e, 0x6b3a1c, 0x9c6b2a], seed = 7 } = {}) {
  const shape = new THREE.Shape();
  shape.moveTo(0, -0.04); shape.quadraticCurveTo(0.03, 0, 0, 0.04); shape.quadraticCurveTo(-0.03, 0, 0, -0.04);
  const geo = new THREE.ShapeGeometry(shape, 3); geo.rotateX(-Math.PI / 2);
  const mesh = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.75 }), count);
  let s = seed; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color();
  for (let i = 0; i < count; i++) {
    q.setFromEuler(new THREE.Euler((rnd() - 0.5) * 0.5, rnd() * 6.28, (rnd() - 0.5) * 0.5));
    const k = 0.7 + rnd() * 0.9;
    m4.compose(new THREE.Vector3(area[0] + rnd() * (area[1] - area[0]), 0.012 + rnd() * 0.02, area[2] + rnd() * (area[3] - area[2])), q, new THREE.Vector3(k, k, k));
    mesh.setMatrixAt(i, m4);
    mesh.setColorAt(i, c.set(colors[Math.floor(rnd() * colors.length)]));
  }
  mesh.receiveShadow = true;
  scene.add(mesh);
  return mesh;
}

// Floating dust / spores that catch the light.
export function dustMotes(scene, { count = 220, box = [-2, 2, 0.3, 2.6, -2, 3], color = 0xffd9a0, size = 0.018, seed = 3 } = {}) {
  let s = seed; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const base = [];
  for (let i = 0; i < count; i++) base.push([box[0] + rnd() * (box[1] - box[0]), box[2] + rnd() * (box[3] - box[2]), box[4] + rnd() * (box[5] - box[4]), rnd() * 6.28]);
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(count * 3), 3));
  const pts = new THREE.Points(geo, new THREE.PointsMaterial({ color, size, transparent: true, opacity: 0.7, blending: THREE.AdditiveBlending, depthWrite: false }));
  scene.add(pts);
  pts.update = (t) => {
    const a = geo.attributes.position.array;
    base.forEach(([x, y, z, p], i) => { a[i * 3] = x + Math.sin(t * 0.4 + p) * 0.15; a[i * 3 + 1] = y + Math.sin(t * 0.3 + p * 2) * 0.1; a[i * 3 + 2] = z + Math.cos(t * 0.35 + p) * 0.15; });
    geo.attributes.position.needsUpdate = true;
  };
  return pts;
}

// Post stack: AO -> depth of field -> bloom -> tone map -> grade (contrast, teal/orange split, vignette, grain).
export function cinematicComposer(renderer, scene, camera, scale, { ao = true, dof = true, bloom = 0.35, bloomRadius = 0.55, bloomThreshold = 0.85, aperture = 0.0025, maxblur = 0.012, grade = {} } = {}) {
  const w = W * scale, h = H * scale;
  const composer = new EffectComposer(renderer);
  composer.setSize(w, h);
  composer.addPass(new RenderPass(scene, camera));
  let gtao = null, bokeh = null;
  if (ao) {
    gtao = new GTAOPass(scene, camera, w, h); gtao.output = GTAOPass.OUTPUT.Default; gtao.blendIntensity = 0.85; composer.addPass(gtao);
    // the AO depth/normal pre-pass would draw fog sprites and other see-through things as solid cards -> dark hard-edged
    // slabs in the frame. Hide them for that pre-pass only.
    const aoRender = gtao.render.bind(gtao);
    gtao.render = (...args) => {
      const hidden = []; scene.traverse(o => { if (o.visible && (o.isSprite || o.isPoints || (o.isMesh && o.material && o.material.transparent))) { o.visible = false; hidden.push(o); } });
      aoRender(...args); hidden.forEach(o => { o.visible = true; });   // (the beauty image comes from the composer readBuffer, sprites stay in it)
    };
  }
  if (dof) { bokeh = new BokehPass(scene, camera, { focus: 3, aperture, maxblur }); composer.addPass(bokeh); }
  if (bloom > 0) composer.addPass(new UnrealBloomPass(new THREE.Vector2(w, h), bloom, bloomRadius, bloomThreshold));
  composer.addPass(new OutputPass());
  const g = Object.assign({ contrast: 1.08, saturation: 1.08, shadowTint: [0.92, 0.98, 1.08], highTint: [1.06, 1.0, 0.92], vignette: 1.15, grain: 0.035 }, grade);
  const gradePass = new ShaderPass({
    uniforms: { tDiffuse: { value: null }, seed: { value: 0 }, contrast: { value: g.contrast }, saturation: { value: g.saturation },
      shadowTint: { value: new THREE.Vector3(...g.shadowTint) }, highTint: { value: new THREE.Vector3(...g.highTint) },
      vignette: { value: g.vignette }, grain: { value: g.grain } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: `uniform sampler2D tDiffuse; uniform float seed, contrast, saturation, vignette, grain; uniform vec3 shadowTint, highTint; varying vec2 vUv;
      float hash(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)) + seed) * 43758.5453); }
      void main(){
        vec3 c = texture2D(tDiffuse, vUv).rgb;
        float l = dot(c, vec3(0.2126,0.7152,0.0722));
        c = mix(vec3(l), c, saturation);
        c = (c - 0.5) * contrast + 0.5;
        c *= mix(shadowTint, highTint, smoothstep(0.15, 0.75, l));
        vec2 d = vUv - 0.5; d.x *= 0.5625;
        c *= mix(0.4, 1.0, smoothstep(0.75, 0.18, length(d) * vignette));
        c += (hash(vUv * 1000.0) - 0.5) * grain;
        gl_FragColor = vec4(clamp(c, 0.0, 1.0), 1.0);
      }`
  });
  composer.addPass(gradePass);
  return { composer, gtao, bokeh, grade: gradePass,
    focus(dist) { if (bokeh) bokeh.uniforms.focus.value = dist; },
    tick(t) { gradePass.uniforms.seed.value = t * 7.31; } };
}

// One-word pop captions: yellow fill, thick black outline, drop shadow (competitor style).
// words = [[startSec, 'word', endSec?, colour?], ...]. Returns draw(ctx, t). Needs fonts/LilitaOne-Regular.ttf.
export async function popCaptions(words, { y = 0.62, size = 118, fill = '#ffe600', stroke = '#000', font = 'Lilita One' } = {}) {
  const face = new FontFace(font, `url(${ASSET('fonts/LilitaOne-Regular.ttf')})`);
  await face.load(); document.fonts.add(face);
  return (ctx, t) => {
    let cur = null;
    for (const w of words) if (t >= w[0]) cur = w;
    if (!cur || (cur[2] != null && t > cur[2])) return;
    const age = t - cur[0];
    const k = age < 0.08 ? 0.7 + 0.45 * (age / 0.08) : age < 0.14 ? 1.15 - 0.15 * ((age - 0.08) / 0.06) : 1;
    const s = ctx.canvas.width / W;
    ctx.save();
    ctx.translate(ctx.canvas.width / 2, ctx.canvas.height * y);
    ctx.scale(k * s, k * s);
    ctx.font = `${size}px "${font}"`;
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.lineJoin = 'round';
    ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.fillText(cur[1], 6, 10);
    ctx.lineWidth = size * 0.22; ctx.strokeStyle = stroke; ctx.strokeText(cur[1], 0, 0);
    ctx.fillStyle = cur[3] || fill; ctx.fillText(cur[1], 0, 0);
    ctx.restore();
  };
}

// Like mountShot, but composites 2D overlays (captions) on top of each frame for the renderer.
export function mountCinematic({ duration, update, composer, overlay = null, fps = 30 }) {
  const gl = composer.renderer.domElement;
  const out = document.createElement('canvas'); out.width = gl.width; out.height = gl.height;
  const ctx = out.getContext('2d');
  const q = new URLSearchParams(location.search);
  const overlayOnly = q.get('overlayonly') === '1';     // captions etc. alone on a transparent frame (to composite later)
  const draw = overlayOnly
    ? (t) => { ctx.clearRect(0, 0, out.width, out.height); if (overlay) overlay(ctx, t); }
    : (t) => { update(t); composer.render(); ctx.drawImage(gl, 0, 0); if (overlay) overlay(ctx, t); };
  // ?tmap=file.json : re-time the video to a new voiceover. The file lists, per NEW frame, the OLD video time to draw
  // (a smooth monotone map built from the word timings), so every frame is rendered fresh: no dropped/doubled frames.
  let tmap = null;
  if (q.get('tmap')) { const x = new XMLHttpRequest(); x.open('GET', q.get('tmap'), false); x.send(); tmap = JSON.parse(x.responseText).frames; }
  const at = (f) => tmap ? tmap[Math.min(f, tmap.length - 1)] : f / fps;
  window.TOTAL_FRAMES = tmap ? tmap.length : Math.round(duration * fps);
  window.renderFrame = (f) => draw(at(f));
  window.updateOnly = (f) => update(at(f));             // scene state without rendering (render/probe.mjs checks)
  window.captureFrame = (f) => { draw(at(f)); return out.toDataURL('image/png'); };
  window.READY = true;
  if (!new URLSearchParams(location.search).get('headless')) {
    gl.style.display = 'none'; document.body.appendChild(out);
    out.style.cssText = 'display:block;max-height:100vh;margin:auto';
    const t0 = performance.now();
    const loop = () => { draw(((performance.now() - t0) / 1000) % duration); requestAnimationFrame(loop); };
    loop();
  }
}

// ---------------------------------------------------------------------------
// Environment dressing: foliage, string lights, power lines, flashlight beams, falling leaves, props.
// ---------------------------------------------------------------------------
const rng = (seed) => { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; };

let _leafTex = null;
function leafTexture() {                     // white leaf with a vein on transparent; instance colours tint it
  if (_leafTex) return _leafTex;
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d');
  g.fillStyle = '#fff';
  g.beginPath(); g.moveTo(64, 6);
  g.bezierCurveTo(112, 30, 112, 92, 64, 122); g.bezierCurveTo(16, 92, 16, 30, 64, 6); g.fill();
  g.strokeStyle = 'rgba(120,120,120,0.9)'; g.lineWidth = 3;
  g.beginPath(); g.moveTo(64, 10); g.lineTo(64, 120); g.stroke();
  g.lineWidth = 2;
  for (let y = 30; y < 110; y += 16) { g.beginPath(); g.moveTo(64, y + 8); g.lineTo(40, y); g.moveTo(64, y + 8); g.lineTo(88, y); g.stroke(); }
  _leafTex = new THREE.CanvasTexture(c); _leafTex.colorSpace = THREE.SRGBColorSpace;
  return _leafTex;
}

// A clump of foliage: thousands of leaf cards in an ellipsoid shell around a dark core.
export function foliage(scene, { center = [0, 4, -5], radii = [2, 1.6, 2], count = 2500, colors = [0xc8501e, 0xe07a1f, 0xa8321a, 0xd9a02a, 0x8a2a14], size = [0.16, 0.3], seed = 5, core = 0x3a1a0c } = {}) {
  const geo = new THREE.PlaneGeometry(1, 1);
  const mat = new THREE.MeshStandardMaterial({ map: leafTexture(), alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.7 });
  const mesh = new THREE.InstancedMesh(geo, mat, count);
  const r = rng(seed), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color();
  for (let i = 0; i < count; i++) {
    const u = r() * 2 - 1, th = r() * Math.PI * 2, rad = Math.pow(0.55 + 0.45 * r(), 0.5);
    const s2 = Math.sqrt(1 - u * u);
    const p = new THREE.Vector3(center[0] + s2 * Math.cos(th) * radii[0] * rad, center[1] + u * radii[1] * rad, center[2] + s2 * Math.sin(th) * radii[2] * rad);
    q.setFromEuler(new THREE.Euler(r() * 6.28, r() * 6.28, r() * 6.28));
    const k = size[0] + r() * (size[1] - size[0]);
    m4.compose(p, q, new THREE.Vector3(k, k, k));
    mesh.setMatrixAt(i, m4);
    mesh.setColorAt(i, c.set(colors[Math.floor(r() * colors.length)]).multiplyScalar(0.75 + r() * 0.4));
  }
  mesh.castShadow = true; mesh.receiveShadow = true;
  scene.add(mesh);
  if (core !== null) {                         // dark inner mass so gaps read as deep foliage, not sky
    const blob = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 3), new THREE.MeshStandardMaterial({ color: core, roughness: 1 }));
    blob.scale.set(radii[0] * 0.72, radii[1] * 0.72, radii[2] * 0.72); blob.position.set(...center);
    blob.castShadow = true; scene.add(blob);
  }
  return mesh;
}

// A tree: tapered trunk + a few branches + foliage clumps.
export function tree(scene, barkMat, { x = 0, z = 0, height = 5, trunk = 0.25, crown = [2, 1.6, 2], colors, seed = 9 } = {}) {
  const t = new THREE.Mesh(new THREE.CylinderGeometry(trunk * 0.6, trunk, height, 14), barkMat);
  t.position.set(x, height / 2, z); t.castShadow = true; scene.add(t);
  const r = rng(seed);
  for (let i = 0; i < 4; i++) {
    const len = crown[0] * 0.8, a = r() * 6.28;
    const b = new THREE.Mesh(new THREE.CylinderGeometry(trunk * 0.2, trunk * 0.35, len, 8), barkMat);
    b.position.set(x + Math.cos(a) * len * 0.35, height * 0.8 + r() * 0.5, z + Math.sin(a) * len * 0.35);
    b.rotation.set(Math.sin(a) * 0.9, 0, -Math.cos(a) * 0.9); b.castShadow = true; scene.add(b);
  }
  foliage(scene, { center: [x, height + crown[1] * 0.35, z], radii: crown, colors, seed, count: Math.round(1800 * crown[0] * crown[2] / 4) + 600 });
  for (let i = 0; i < 3; i++) {
    const a = i * 2.1 + r();
    foliage(scene, { center: [x + Math.cos(a) * crown[0] * 0.7, height + crown[1] * (0.1 + 0.3 * r()), z + Math.sin(a) * crown[2] * 0.7],
      radii: crown.map(v => v * 0.55), colors, seed: seed * 7 + i, count: 700 });
  }
  return t;
}

export function catenary(a, b, sag, n = 40) {
  const pts = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n;
    pts.push(new THREE.Vector3(lerpN(a[0], b[0], t), lerpN(a[1], b[1], t) - sag * 4 * t * (1 - t), lerpN(a[2], b[2], t)));
  }
  return pts;
}
const lerpN = (a, b, t) => a + (b - a) * t;

// Party/fairy string lights along a sagging wire. Returns { bulbs, lights, update(t) } (gentle twinkle).
export function stringLights(scene, a, b, { sag = 0.25, spacing = 0.28, colors = [0xffc46b, 0xffc46b, 0xff6b5a, 0x7fd0ff, 0xffe36b, 0x9cff8a], glow = 5, realLights = 2, lightColor = 0xffb565, lightIntensity = 3 } = {}) {
  const pts = catenary(a, b, sag);
  const curve = new THREE.CatmullRomCurve3(pts);
  const wire = new THREE.Mesh(new THREE.TubeGeometry(curve, 80, 0.006, 5), new THREE.MeshStandardMaterial({ color: 0x111111, roughness: 0.6 }));
  scene.add(wire);
  const len = curve.getLength(), n = Math.floor(len / spacing);
  const bulbs = [];
  const geo = new THREE.SphereGeometry(0.028, 12, 8); geo.scale(1, 1.35, 1);
  for (let i = 1; i < n; i++) {
    const p = curve.getPointAt(i / n);
    const col = new THREE.Color(colors[i % colors.length]);
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: glow, roughness: 0.3 }));
    m.position.copy(p).add(new THREE.Vector3(0, -0.045, 0));
    scene.add(m); bulbs.push(m);
  }
  const lights = [];
  for (let i = 0; i < realLights; i++) {
    const p = curve.getPointAt((i + 0.5) / realLights);
    const l = new THREE.PointLight(lightColor, lightIntensity, 4.5, 1.8); l.position.copy(p).add(new THREE.Vector3(0, -0.1, 0.1));
    scene.add(l); lights.push(l);
  }
  return { bulbs, lights, wire, update(t, master = 1) {
    bulbs.forEach((m, i) => { m.material.emissiveIntensity = glow * master * (0.82 + 0.18 * Math.sin(t * 3.1 + i * 1.7)); });
    lights.forEach(l => { l.intensity = lightIntensity * master; });
  } };
}

// Utility pole with wires running off across the sky.
export function powerLine(scene, { x = 2, z = -6, height = 8, to = [[-14, 7.6, -7], [-14, 7.2, -6.2], [-14, 7.9, -7.8]] } = {}) {
  const wood = new THREE.MeshStandardMaterial({ color: 0x3b2c22, roughness: 0.9 });
  const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.16, height, 10), wood);
  pole.position.set(x, height / 2, z); pole.castShadow = true; scene.add(pole);
  const bar = new THREE.Mesh(new THREE.BoxGeometry(2.0, 0.12, 0.12), wood); bar.position.set(x, height - 0.5, z); scene.add(bar);
  const black = new THREE.MeshStandardMaterial({ color: 0x0a0a0a, roughness: 0.5 });
  to.forEach((dst, i) => {
    const a = [x - 0.9 + i * 0.9, height - 0.42, z];
    const curve = new THREE.CatmullRomCurve3(catenary(a, dst, 0.9));
    scene.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 60, 0.012, 4), black));
    const back = new THREE.CatmullRomCurve3(catenary(a, [a[0] + 12, a[1] - 0.2, a[2] - 4], 0.8));
    scene.add(new THREE.Mesh(new THREE.TubeGeometry(back, 60, 0.012, 4), black));
  });
}

// Visible flashlight beam (volumetric-looking cone) + real spotlight. Call aim(from, to) every frame.
export function flashlightBeam(scene, { length = 4.5, radius = 0.75, color = 0xfff2d8, intensity = 40, opacity = 0.16, shadows = true } = {}) {
  const geo = new THREE.ConeGeometry(radius, length, 48, 1, true);
  geo.translate(0, -length / 2, 0); geo.rotateX(-Math.PI / 2);
  const mat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { color: { value: new THREE.Color(color) }, opacity: { value: opacity }, len: { value: length } },
    vertexShader: `varying float vz; varying vec3 vN; varying vec3 vV;
      void main(){ vz = position.z; vec4 mv = modelViewMatrix * vec4(position,1.0); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }`,
    fragmentShader: `uniform vec3 color; uniform float opacity, len; varying float vz; varying vec3 vN; varying vec3 vV;
      void main(){ float along = clamp(vz / len, 0.0, 1.0); float edge = pow(abs(dot(vN, vV)), 1.6);
        gl_FragColor = vec4(color, opacity * pow(1.0 - along, 1.4) * edge); }`
  });
  const cone = new THREE.Mesh(geo, mat); scene.add(cone);
  const spot = new THREE.SpotLight(color, intensity, length * 2.2, Math.atan(radius / length) * 1.15, 0.45, 1.2);
  spot.castShadow = shadows; spot.shadow.mapSize.set(1024, 1024); spot.shadow.bias = -0.002; spot.shadow.normalBias = 0.04;
  scene.add(spot, spot.target);
  return { cone, spot, aim(from, to, power = 1) {
    cone.position.copy(from); cone.lookAt(to);
    spot.position.copy(from); spot.target.position.copy(to);
    spot.intensity = intensity * power; mat.uniforms.opacity.value = opacity * power;
  } };
}

// A few leaves tumbling down through the shot (deterministic).
export function fallingLeaves(scene, { count = 26, box = [-1.6, 1.8, 0.2, 3.6, -1.4, 2.4], colors = [0xc8501e, 0xe07a1f, 0xd9a02a, 0xa8321a], seed = 21 } = {}) {
  const r = rng(seed);
  const mat = new THREE.MeshStandardMaterial({ map: leafTexture(), alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.7 });
  const leaves = [];
  for (let i = 0; i < count; i++) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(0.09, 0.09), mat.clone());
    m.material.color.set(colors[i % colors.length]);
    m.userData = { x: box[0] + r() * (box[1] - box[0]), y0: box[3] + r() * 1.5, z: box[4] + r() * (box[5] - box[4]), ph: r() * 6.28, sp: 0.25 + r() * 0.25, span: box[3] - box[2] + 1.5 };
    m.castShadow = true; scene.add(m); leaves.push(m);
  }
  return { update(t) {
    for (const m of leaves) {
      const d = m.userData; const fall = (t * d.sp + d.ph) % d.span;
      m.position.set(d.x + Math.sin(t * 1.3 + d.ph) * 0.25, d.y0 - fall, d.z + Math.cos(t * 0.9 + d.ph) * 0.15);
      m.rotation.set(t * 2.1 + d.ph, t * 1.4 + d.ph * 2, Math.sin(t * 2 + d.ph));
    }
  } };
}

// Clone a prop from props.glb (built by blender/build_props.py) into the scene.
export async function propKit() {
  const g = await new Promise((ok, bad) => new (THREE.ObjectLoader)() && import('three/addons/loaders/GLTFLoader.js').then(({ GLTFLoader }) =>
    new GLTFLoader().load(ASSET('props.glb'), ok, undefined, bad)));
  const byName = {}; g.scene.children.forEach(o => { byName[o.name] = o; });
  return (scene, name, { at = [0, 0, 0], rotY = 0, scale = 1 } = {}) => {
    const o = byName[name].clone(true);
    o.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
    o.position.set(...at); o.rotation.y = rotY; o.scale.setScalar(scale);
    scene.add(o); return o;
  };
}
