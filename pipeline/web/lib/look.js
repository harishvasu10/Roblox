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
  const [map, normalMap, roughnessMap] = await Promise.all(['diff', 'nor_gl', 'rough'].map(k => loadTex(`tex/${name}_${k}_1k.jpg`)));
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
export function cinematicComposer(renderer, scene, camera, scale, { ao = true, dof = true, bloom = 0.35, aperture = 0.0025, maxblur = 0.012, grade = {} } = {}) {
  const w = W * scale, h = H * scale;
  const composer = new EffectComposer(renderer);
  composer.setSize(w, h);
  composer.addPass(new RenderPass(scene, camera));
  let gtao = null, bokeh = null;
  if (ao) { gtao = new GTAOPass(scene, camera, w, h); gtao.output = GTAOPass.OUTPUT.Default; gtao.blendIntensity = 0.85; composer.addPass(gtao); }
  if (dof) { bokeh = new BokehPass(scene, camera, { focus: 3, aperture, maxblur }); composer.addPass(bokeh); }
  if (bloom > 0) composer.addPass(new UnrealBloomPass(new THREE.Vector2(w, h), bloom, 0.55, 0.85));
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
// words = [[startSec, 'word'], ...]. Returns draw(ctx, t). Needs fonts/LilitaOne-Regular.ttf.
export async function popCaptions(words, { y = 0.62, size = 118, fill = '#ffe600', stroke = '#000', font = 'Lilita One' } = {}) {
  const face = new FontFace(font, `url(${ASSET('fonts/LilitaOne-Regular.ttf')})`);
  await face.load(); document.fonts.add(face);
  return (ctx, t) => {
    let cur = null;
    for (const w of words) if (t >= w[0]) cur = w;
    if (!cur || (cur[2] !== undefined && t > cur[2])) return;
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
    ctx.fillStyle = fill; ctx.fillText(cur[1], 0, 0);
    ctx.restore();
  };
}

// Like mountShot, but composites 2D overlays (captions) on top of each frame for the renderer.
export function mountCinematic({ duration, update, composer, overlay = null, fps = 30 }) {
  const gl = composer.renderer.domElement;
  const out = document.createElement('canvas'); out.width = gl.width; out.height = gl.height;
  const ctx = out.getContext('2d');
  const draw = (t) => { update(t); composer.render(); ctx.drawImage(gl, 0, 0); if (overlay) overlay(ctx, t); };
  window.TOTAL_FRAMES = Math.round(duration * fps);
  window.renderFrame = (f) => draw(f / fps);
  window.captureFrame = (f) => { draw(f / fps); return out.toDataURL('image/png'); };
  window.READY = true;
  if (!new URLSearchParams(location.search).get('headless')) {
    gl.style.display = 'none'; document.body.appendChild(out);
    out.style.cssText = 'display:block;max-height:100vh;margin:auto';
    const t0 = performance.now();
    const loop = () => { draw(((performance.now() - t0) / 1000) % duration); requestAnimationFrame(loop); };
    loop();
  }
}
