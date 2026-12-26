// The survival channel's own cast, places and props. Everything is a function of time t: no state between frames.
import * as THREE from 'three';
import { makeHuman, torsoShell } from './human.js';
import { rippleOverlay } from './props.js';
import { materials } from './materials.js';
import { V, lerp, clamp, range, smooth, easeOut } from './anim.js';

export const rng = (s = 1) => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const mat = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.75, ...o });
export function mesh(geo, m, pos = [0, 0, 0], rot = [0, 0, 0], scl = [1, 1, 1], sh = true) {
  const o = new THREE.Mesh(geo, m); o.position.set(...pos); o.rotation.set(...rot); o.scale.set(...scl); o.castShadow = o.receiveShadow = sh; return o;
}
const box = (x, y, z) => new THREE.BoxGeometry(x, y, z), ball = (r, s = 24) => new THREE.SphereGeometry(r, s, Math.round(s * .7)), cyl = (a, b, h, s = 20) => new THREE.CylinderGeometry(a, b, h, s);

// ---------- cast ----------
// An ordinary person in the zach-d-films style: t-shirt or jacket, jeans, trainers, open hands. `tilt` pivots the body at the hips.
function hand(m, s) {
  const g = new THREE.Group(); g.add(mesh(ball(.04), m, [0, -.045, 0], [0, 0, 0], [.9, 1.15, .5]));
  for (let i = 0; i < 4; i++) g.add(mesh(new THREE.CapsuleGeometry(.0095, .05 - Math.abs(i - 1.5) * .008, 4, 10), m, [(i - 1.5) * .0195, -.112 + Math.abs(i - 1.5) * .006, .004], [-.18, 0, (i - 1.5) * .13]));
  g.add(mesh(new THREE.CapsuleGeometry(.0115, .034, 4, 10), m, [-s * .045, -.052, .014], [-.3, 0, -s * .75])); return g;
}
export function agent({ top = 0xb8402f, pants = 0x2f4a70, shoes = 0xe9e9e6, long = false, cap = null, hair = 0x3a2618 } = {}) {
  const M = materials(), h = makeHuman('hero'), J = h.j;
  const T = M.cloth.clone(), P = M.cloth.clone(), H = M.hair.clone(), S = mat(shoes, { roughness: .55 }), W = mat(0xffffff, { roughness: .6 });
  T.color.set(top); T.roughness = .85; T.bumpScale = .8; P.color.set(pants); P.bumpScale = 1.6; H.color.set(hair);
  const own = (g, m, deep = true) => g.children.forEach(o => { if (o.isMesh) o.material = m; });
  J.upper.material = J.lower.material = T;
  for (const [k, s] of [['l', 1], ['r', -1]]) {
    own(J[k + 'Sh'], T); own(J[k + 'El'], long ? T : M.skin); own(J[k + 'Hip'], P); own(J[k + 'Kn'], P);
    if (!long) J[k + 'Sh'].add(mesh(cyl(.06, .066, .1, 28), T, [0, -.2, 0])), J[k + 'Sh'].children.forEach(o => { if (o.geometry?.type === 'CapsuleGeometry') o.scale.set(1.04, 1, 1.04); });
    J[k + 'Wr'].children.forEach(o => { o.visible = false; }); J[k + 'Wr'].add(hand(M.skin, s));
    J[k + 'An'].children.forEach(o => { o.visible = false; });
    J[k + 'An'].add(mesh(ball(.056, 30), S, [0, -.018, .045], [0, 0, 0], [.95, .82, 2.05]), mesh(ball(.058, 30), W, [0, -.052, .046], [0, 0, 0], [1, .34, 2.1]), mesh(cyl(.058, .062, .1, 28), P, [0, .045, 0]));
  }
  J.spine.add(mesh(torsoShell(-.18, -.06, .007), P), mesh(new THREE.TorusGeometry(.168, .011, 8, 60), mat(0x3b2a1e), [0, -.062, 0], [Math.PI / 2, 0, 0], [1.13, .68, 1]));
  // clean-shaven, brows that lift when frightened, eyes that can look around
  const hd = J.head, brows = [], eyes = [];
  hd.traverse(o => {
    if (!o.isMesh) return;
    if (o.material === M.hair) { o.material = H; if (o.geometry.type === 'CapsuleGeometry') brows.push(o); }
    else if (o.material === M.beard || o.material.opacity === .2) o.visible = false;
    else if (o.material === M.iris || (o.material === M.mouth && Math.abs(o.position.y - .11) < .001)) eyes.push([o, o.position.clone()]);
    if (o.material === M.eyeWhite) o.scale.set(1.12, 1.2, 1);
  });
  hd.scale.setScalar(1.16);
  const mouth0 = h.setMouth;
  h.setMouth = v => { mouth0(v); brows.forEach(b => { const s = Math.sign(b.position.x); b.position.y = .137 + v * .009; b.position.z = .092; b.rotation.z = Math.PI / 2 - s * (.02 + v * .32); }); };
  h.setMouth(0);
  h.look = (x = 0, y = 0) => eyes.forEach(([o, p]) => o.position.set(p.x + x * .0065, p.y + y * .0055, p.z - Math.abs(x) * .001));
  // hair blown upward while falling
  const strands = [], r = rng(5);
  for (let i = 0; i < 26; i++) { const a = r() * 6.283, d = Math.sqrt(r()) * .075, m = mesh(new THREE.ConeGeometry(.013, .1 + r() * .05, 6), H, [Math.cos(a) * d, .2 - d * .35, Math.sin(a) * d - .008]); m.visible = false; hd.add(m); strands.push([m, r() * 6, Math.cos(a) * d * 5, Math.sin(a) * d * 5]); }
  h.wind = t => strands.forEach(([m, o, x, z]) => { m.visible = true; m.rotation.set(z + .22 * Math.sin(t * 23 + o), 0, -x + .22 * Math.cos(t * 19 + o)); });
  if (cap != null) hd.add(mesh(new THREE.SphereGeometry(.112, 40, 20, 0, Math.PI * 2, 0, 1.55), mat(cap, { roughness: .8 }), [0, .108, -.006], [-.25, 0, 0], [.95, 1.12, 1.08]), mesh(ball(.03), mat(cap, { roughness: .8 }), [.088, .07, 0], [0, 0, 0], [.4, 1.5, .9]), mesh(ball(.03), mat(cap, { roughness: .8 }), [-.088, .07, 0], [0, 0, 0], [.4, 1.5, .9]));
  h.tilt = new THREE.Group(); h.root.position.y = -.95; h.tilt.add(h.root);
  return h;
}
// red force rings on the body: at = [x, y, z] in torso space (hips 0, chest .3, front +z)
export function force(h, at = [0, .24, .11]) {
  const a = rippleOverlay(h.j.lower), b = rippleOverlay(h.j.upper);
  a.material.uniforms.uCenter.value.set(...at); b.material.uniforms.uCenter.value.set(at[0], at[1] - .2, at[2]);
  return (amp, radius, t, { rings = 260, spot = .035, spotAmp = 1, blot = 0 } = {}) => { for (const m of [a, b]) { const u = m.material.uniforms; u.uAmp.value = amp; u.uRadius.value = radius; u.uTime.value = t; u.uRings.value = rings; u.uSpot.value = spot; u.uSpotAmp.value = spotAmp; u.uBlot.value = blot; m.visible = amp > .003 || blot > .003; } };
}
// the same rings on any mesh, or on an invisible disc (water, ground) when no mesh is given
export function forceOn(target, center = [0, 0, 0]) {
  const o = rippleOverlay(target); o.material.uniforms.uCenter.value.set(...center);
  return (amp, radius, t, { rings = 60, spot = .1, spotAmp = 1 } = {}) => { const u = o.material.uniforms; u.uAmp.value = amp; u.uRadius.value = radius; u.uTime.value = t; u.uRings.value = rings; u.uSpot.value = spot; u.uSpotAmp.value = spotAmp; o.visible = amp > .003; };
}
export function forceDisc(R = 3) {
  const g = new THREE.CircleGeometry(R, 64); g.rotateX(-Math.PI / 2);
  const m = mesh(g, new THREE.MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false }), [0, 0, 0], [0, 0, 0], [1, 1, 1], false); m.ring = forceOn(m); return m;
}
// arms and legs flailing while falling
export function flail(h, t, k = 1, sp = 9) {
  h.wind(t);
  const a = Math.sin(t * sp), b = Math.cos(t * sp * 1.13), c = Math.sin(t * sp * .87 + 1);
  h.setPose({
    lSh: [-0.5 * a * k, 0, 1.9 + 0.45 * b * k], rSh: [0.5 * b * k, 0, -1.9 - 0.45 * a * k], lEl: [-0.5 - 0.35 * b * k, 0, 0], rEl: [-0.5 - 0.35 * a * k, 0, 0],
    lHip: [-0.35 - 0.4 * a * k, 0, 0.28], rHip: [-0.35 + 0.4 * a * k, 0, -0.28], lKn: [0.7 + 0.35 * b * k, 0, 0], rKn: [0.7 - 0.35 * b * k, 0, 0],
    neck: [-0.15, 0.1 * c, 0], head: [-0.15, 0.12 * c, 0], spine: [-0.15, 0.08 * a, 0],
  });
}
// flat skydiving arch
export const ARCH = { lSh: [-0.35, 0, 1.5], rSh: [-0.35, 0, -1.5], lEl: [-0.9, 0, 0.2], rEl: [-0.9, 0, -0.2], lHip: [0.2, 0, 0.35], rHip: [0.2, 0, -0.35], lKn: [0.75, 0, 0], rKn: [0.75, 0, 0], neck: [-0.4, 0, 0], head: [-0.35, 0, 0], spine: [-0.15, 0, 0], chest: [-0.1, 0, 0] };
export const DIVE = { lSh: [0.25, 0, 0.12], rSh: [0.25, 0, -0.12], neck: [-0.15, 0, 0], head: [-0.2, 0, 0] };
export const STAND = { lSh: [0.05, 0, 0.16], rSh: [0.05, 0, -0.16], lEl: [-0.25, 0, 0], rEl: [-0.25, 0, 0], lHip: [0, 0, 0.07], rHip: [0, 0, -0.07] };

// ---------- sky ----------
export function skyColors(scene, top, mid, horizon, floor = horizon) {
  const u = scene.userData.sky.material.uniforms; u.top.value.set(top); u.mid.value.set(mid); u.horizon.value.set(horizon); u.floorC.value.set(floor);
}
export const noGround = scene => scene.children.filter(o => o.material?.isShadowMaterial).forEach(o => { o.visible = false; });
export function cloud(seed = 1, s = 1, color = 0xffffff) {
  const r = rng(seed), g = new THREE.Group(), m = mat(color, { roughness: 1, emissive: color, emissiveIntensity: 0.22 });
  for (let i = 0; i < 9; i++) g.add(mesh(ball(1, 20), m, [(r() - .5) * 3.4, (r() - .4) * .8, (r() - .5) * 1.5], [0, 0, 0], [.6 + r() * .6, .45 + r() * .4, .6 + r() * .5], false));
  g.scale.setScalar(s); return g;
}
// things rushing upward past a falling body: wraps by time, so any frame can be drawn on its own
export function rush(n = 60, { R = 4, H = 16, len = 0.9, color = 0xffffff, op = 0.55, seed = 4, inner = 0.9, w = 0.008 } = {}) {
  const r = rng(seed), g = new THREE.Group(), it = [], m = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: op, depthWrite: false });
  for (let i = 0; i < n; i++) { const a = r() * 6.283, d = inner + r() * R, o = mesh(box(w, len, w), m, [Math.cos(a) * d, 0, Math.min(.7, Math.sin(a) * d)], [0, 0, 0], [1, .5 + r(), 1], false); g.add(o); it.push([o, r() * H, .8 + r() * .4]); }
  g.update = (t, v = 14, o = op) => { m.opacity = o; for (const [q, y0, k] of it) q.position.y = ((y0 + t * v * k) % H + H) % H - H / 2; };
  return g;
}

// ---------- vehicles ----------
export function plane({ body = 0xf2f4f7, accent = 0x2c5f9e, props = 0, tail = accent } = {}) {
  const g = new THREE.Group(), B = mat(body, { roughness: .35 }), A = mat(accent, { roughness: .4 }), D = mat(0x222831, { roughness: .4 });
  g.add(mesh(new THREE.CapsuleGeometry(.62, 5.2, 10, 28), B, [0, 0, 0], [Math.PI / 2, 0, 0]));
  g.add(mesh(box(9, .13, 1.25), B, [0, .1, .3]), mesh(box(3.2, .1, .75), B, [0, .3, -2.9]), mesh(box(.12, 1.35, .95), mat(tail), [0, .95, -2.9], [-.25, 0, 0]));
  g.add(mesh(box(1.28, .16, 4.6), A, [0, -.12, 0], [0, 0, 0], [1, 1, 1]));
  g.add(mesh(ball(.42), D, [0, .3, 2.75], [0, 0, 0], [1, .6, 1]));
  for (let i = 0; i < 6; i++) for (const s of [-1, 1]) g.add(mesh(ball(.12, 12), D, [s * .6, .18, 1.8 - i * .62], [0, 0, 0], [.25, 1, 1], false));
  g.add(mesh(box(.06, .95, .62), D, [.62, -.02, -1.75]));   // the open door
  g.spin = [];
  for (const x of props ? (props > 2 ? [-3, -1.7, 1.7, 3] : [-2, 2]) : []) {
    g.add(mesh(new THREE.CapsuleGeometry(.22, .8, 6, 16), B, [x, .05, .75], [Math.PI / 2, 0, 0]));
    const p = new THREE.Group(); p.position.set(x, .05, 1.4); p.add(mesh(box(1.3, .09, .03), D), mesh(box(.09, 1.3, .03), D)); g.add(p); g.spin.push(p);
  }
  return g;
}
export function car(color = 0x9c1f1f) {
  const g = new THREE.Group(), M = materials(), C = new THREE.MeshPhysicalMaterial({ color, roughness: .28, metalness: .35, clearcoat: 1, clearcoatRoughness: .08 }), G = new THREE.MeshPhysicalMaterial({ color: 0x10151c, roughness: .08, clearcoat: 1 }), K = mat(0x17181b, { roughness: .8 });
  const prof = (pts, w, m, b = .05) => { const s = new THREE.Shape(); s.moveTo(...pts[0]); s.splineThru(pts.slice(1).map(p => new THREE.Vector2(...p))); s.closePath(); const e = new THREE.ExtrudeGeometry(s, { depth: w, bevelSize: b, bevelThickness: b, bevelSegments: 5, curveSegments: 40 }); e.translate(0, 0, -w / 2); return mesh(e, m); };
  g.add(prof([[-1.3, .3], [-1.32, .52], [-1.25, .68], [-.7, .74], [.35, .72], [1.0, .64], [1.3, .52], [1.32, .32], [1.2, .27], [-1.2, .27]], .96, C));
  g.add(prof([[-1.0, .72], [-.62, 1.02], [-.2, 1.09], [.15, 1.03], [.62, .7]], .82, G, .04), prof([[-.72, 1.01], [-.5, 1.09], [-.15, 1.125], [.1, 1.08], [.16, 1.04], [-.2, 1.06]], .8, C, .03));
  for (const x of [-.8, .82]) for (const z of [-.5, .5]) { g.add(mesh(cyl(.235, .235, .17, 36), K, [x, .235, z], [Math.PI / 2, 0, 0]), mesh(cyl(.15, .15, .18, 30), M.steelBright, [x, .235, z], [Math.PI / 2, 0, 0])); for (let i = 0; i < 5; i++) g.add(mesh(box(.035, .24, .185), M.steelDark, [x, .235, z], [0, 0, i * 1.2566])); }
  for (const z of [-.36, .36]) g.add(mesh(ball(.09, 16), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .1, clearcoat: 1, emissive: 0xfff3d0, emissiveIntensity: .35 }), [1.27, .52, z], [0, 0, 0], [.6, .6, 1.3]), mesh(ball(.08, 16), mat(0xc01818, { roughness: .2 }), [-1.32, .56, z], [0, 0, 0], [.5, .7, 1.4]));
  return g;
}

// ---------- nature ----------
export function pine(h = 6, seed = 1, { snow = 0, color = 0x2f7d46 } = {}) {
  const g = new THREE.Group(), r = rng(seed), L = mat(color, { roughness: .95 }), S = mat(0xf5faff, { roughness: .9 }), T = mat(0x6b4427);
  g.add(mesh(cyl(h * .018, h * .034, h, 10), T, [0, h / 2, 0]));
  for (let i = 0; i < 6; i++) { const k = i / 5, y = h * (.24 + .7 * k), w = h * lerp(.26, .07, k); g.add(mesh(new THREE.ConeGeometry(w, h * .24, 11), L, [0, y, 0], [(r() - .5) * .08, r() * 6, (r() - .5) * .08])); if (snow) g.add(mesh(new THREE.ConeGeometry(w * .72, h * .15, 11), S, [0, y + h * .052, 0], [0, r() * 6, 0])); }
  return g;
}
// many trees in one draw call, for seeing a forest from above
export function forest(n, place, seed = 3, color = 0x2c7a43) {
  const g = new THREE.Group(), r = rng(seed), m = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color();
  const A = new THREE.InstancedMesh(new THREE.ConeGeometry(1, 2.6, 8), mat(0xffffff, { roughness: 1 }), n);
  for (let i = 0; i < n; i++) { const [x, z] = place(r), s = .7 + r() * .8; m.compose(V(x, 1.3 * s, z), q, V(s, s, s)); A.setMatrixAt(i, m); A.setColorAt(i, c.set(color).offsetHSL(0, 0, (r() - .5) * .12)); }
  A.castShadow = A.receiveShadow = true; A.frustumCulled = false; g.add(A); return g;
}
export function branch(len = 2, seed = 1, snow = false, color = 0x2f7d46) {
  const g = new THREE.Group(), r = rng(seed), L = mat(color, { roughness: .95 }), S = mat(0xf5faff);
  g.add(mesh(cyl(.028, .055, len, 8), mat(0x6b4427), [len / 2, 0, 0], [0, 0, -Math.PI / 2 + Math.PI]));
  for (let i = 0; i < 9; i++) { const x = len * (.2 + .8 * i / 8), w = .34 * (1 - .4 * i / 8); g.add(mesh(new THREE.ConeGeometry(w * .5, w * 2.2, 7), L, [x, -.03, 0], [(i % 2 ? 1 : -1) * (1.1 + r() * .3), 0, -.7], [1, 1, .55])); if (snow) g.add(mesh(ball(.13, 10), S, [x, .07, 0], [0, 0, 0], [1.3, .5, 1])); }
  return g;
}
// water with moving waves
export function water(size = 60, seg = 70, color = 0x1f7fc4, o = {}) {
  const geo = new THREE.PlaneGeometry(size, size, seg, seg); geo.rotateX(-Math.PI / 2);
  const m = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ color, roughness: .32, clearcoat: .35, envMapIntensity: .4, flatShading: true, ...o })), P = geo.attributes.position; m.receiveShadow = true;
  m.update = (t, a = .06, rings = null) => {
    for (let i = 0; i < P.count; i++) { const x = P.getX(i), z = P.getZ(i); let y = a * (Math.sin(x * 1.3 + t * 1.6) + Math.cos(z * 1.7 + t * 1.2) * .7 + Math.sin((x + z) * 2.6 - t * 2) * .4);
      if (rings) { const d = Math.hypot(x - rings.x, z - rings.z), f = rings.t * 5; if (rings.t > 0) y += rings.amp * Math.sin((d - f) * 4) * Math.exp(-((d - f) ** 2) * .5) * Math.exp(-rings.t * .8); }
      P.setY(i, y); }
    P.needsUpdate = true; };
  m.update(0); return m;
}
// a burst of solid drops/clumps from a point; k = seconds since the burst
export function burst(n, color, { speed = 5, up = 1.4, size = .07, seed = 5, g = 9.8, spread = 1, dir = null } = {}) {
  n = Math.round(n * 3.2); size *= .42;
  const r = rng(seed), I = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 10, 8), new THREE.MeshPhysicalMaterial({ color, roughness: .25, clearcoat: .6 }), n), it = [], m = new THREE.Matrix4(), q = new THREE.Quaternion(), Y = V(0, 1, 0), d = V(), S = V();
  for (let i = 0; i < n; i++) { const a = r() * 6.283, s = speed * (.3 + r()), v = V(Math.cos(a) * s * .5 * spread, s * up * (.35 + r() * .75), Math.sin(a) * s * .5 * spread); if (dir) v.add(dir); it.push([size * (.35 + r() ** 2 * 1.3), v]); }
  I.castShadow = true; I.frustumCulled = false;
  I.update = (k, floor = -1e3) => { I.visible = k > 0; if (k <= 0) return; it.forEach(([z, v], i) => { const y = v.y * k - .5 * g * k * k; d.set(v.x, v.y - g * k, v.z); const L = 1 + Math.min(1.4, d.length() * .16); q.setFromUnitVectors(Y, d.normalize()); S.set(z / Math.sqrt(L), z * L, z / Math.sqrt(L)).multiplyScalar(y > floor ? 1 : 0); I.setMatrixAt(i, m.compose(V(v.x * k, y, v.z * k), q, S)); }); I.instanceMatrix.needsUpdate = true; };
  I.update(-1); return I;
}
export function arrow3(color, len = 1) {
  const g = new THREE.Group(), m = mat(color, { roughness: .4, emissive: color, emissiveIntensity: .35 });
  g.add(mesh(cyl(.075, .075, len, 16), m, [0, len / 2, 0]), mesh(new THREE.ConeGeometry(.19, .36, 20), m, [0, len + .16, 0])); return g;
}
export const pop = (t, a, d = .22) => { const k = range(t, a, a + d); return k <= 0 ? 0 : k >= 1 ? 1 : easeOut(k) * (1 + .25 * Math.sin(k * Math.PI)); };
export { V, lerp, clamp, range, smooth, easeOut };
