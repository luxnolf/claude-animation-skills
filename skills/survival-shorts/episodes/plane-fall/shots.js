import * as THREE from 'three';
import { cam, place, shake, kf, easeIn, easeInOut } from './anim.js';
import { glowSprite, sparks } from './props.js';
import { agent, force, forceOn, forceDisc, flail, ARCH, DIVE, STAND, skyColors, noGround, cloud, rush, plane, pine, forest, branch, water, burst, arrow3, pop, mesh, mat, rng, V, lerp, clamp, range, smooth, easeOut } from './world.js';
import { lerpPose } from './human.js';

export const FADES = [[22.0, 22.14, 22.2, 22.36]];   // the dip before the lake turns out to be hard
const FALL = [Math.PI / 2 - .12, 0, 0];

function sky(makeStage, opt = {}) { const s = makeStage({ shadowSize: 4, ...opt }); noGround(s); return s; }
function clouds(scene, list) { const c = list.map(([x, y, z, s], i) => { const o = cloud(i + 3, s); o.position.set(x, y, z); scene.add(o); return o; }); return c; }
// the ground far below: lake on the left, forest on the right
function land(scene, y = -60) {
  const g = new THREE.Group(); g.position.y = y; scene.add(g);
  g.add(mesh(new THREE.PlaneGeometry(260, 260), mat(0x86b65a, { roughness: 1 }), [0, -.3, 0], [-Math.PI / 2, 0, 0]));
  const r = rng(8);
  for (let i = 0; i < 26; i++) g.add(mesh(new THREE.PlaneGeometry(12 + r() * 16, 10 + r() * 14), mat([0xa9c765, 0xc9bd62, 0x74a84e, 0x9dbd58][i % 4], { roughness: 1 }), [(r() - .5) * 190, -.2 + i * .004, (r() - .5) * 190], [-Math.PI / 2, 0, r() * .5]));
  const sh = new THREE.Shape(); for (let i = 0; i <= 48; i++) { const a = i / 48 * 6.2832, d = 15.5 + 2.4 * Math.sin(a * 3 + 1) + 1.3 * Math.sin(a * 5); sh[i ? 'lineTo' : 'moveTo'](Math.cos(a) * d * .8, Math.sin(a) * d * 1.45); }
  const geo = new THREE.ShapeGeometry(sh, 40);
  g.add(mesh(geo, mat(0xe6d79c, { roughness: 1 }), [-14.5, .02, 0], [-Math.PI / 2, 0, 0], [1.1, 1.06, 1]), mesh(geo, new THREE.MeshPhysicalMaterial({ color: 0x1d83d4, roughness: .15, clearcoat: 1 }), [-14.5, .1, 0], [-Math.PI / 2, 0, 0]));
  g.add(forest(620, r => { const a = r() * 6.283, d = Math.sqrt(r()); return [15.5 + Math.cos(a) * d * 13, Math.sin(a) * d * 24]; }));
  return g;
}

// 1  out of the plane, frame one is already mid-scream
function out({ makeStage }) {
  const scene = sky(makeStage), a = agent(), p = plane({ props: 2 }); scene.add(a.tilt, p); const ru = rush(46, { R: 3 }); scene.add(ru);
  clouds(scene, [[-9, 7, -22, 2.6], [9, 12, -26, 3], [3, -6, -20, 2.4]]); const c = cam(46);
  return { scene, camera: c, update(t) {
    p.position.set(.4 - t * .5, 4.6 + t * 1.7, -5.2 - t * .4); p.rotation.set(-.12, 1.15, .1); p.spin.forEach(s => { s.rotation.z = t * 40; });
    flail(a, t + .4, 1.1, 11); a.setMouth(1); a.look(0, -.3);
    a.tilt.position.set(.05, .1 - t * .2, 0); a.tilt.rotation.set(-.5 + t * .5, .25, .35 - t * .45); ru.update(t, 11, .25);
    const s = shake(t * 3, 5); place(c, [s[0] - .2, -1.05 + s[1], 3.15], [0, .55, 0], .06);
  } };
}
// 2  looking down past him: it is a very long way
function down({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const L = land(scene, -58), ru = rush(50, { R: 3 }); scene.add(ru); clouds(scene, [[-7, -24, 5, 2], [9, -30, -9, 2.4]]); const c = cam(52);
  return { scene, camera: c, update(t) {
    flail(a, t * 1.1, 1, 10); a.setMouth(.9); a.look(0, .6);
    a.tilt.position.set(0, -.5 - t * .35, 0); a.tilt.rotation.set(-Math.PI / 2 + .55, .25 * Math.sin(t * 2), t * .5); L.position.y = -58 + t * 2; ru.update(t, 15, .22);
    const s = shake(t * 3, 4, 2); place(c, [s[0], 2.5 + s[1], .5], [0, -3, -.1]); return { focus: 3.0, aperture: .0012 };
  } };
}
// 3  face, with the clock on it
function face({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const ru = rush(50, { R: 2.4, w: .006, inner: .7 }); scene.add(ru); clouds(scene, [[-6, 1, -15, 2], [7, -3, -17, 2.2]]); const c = cam(28);
  return { scene, camera: c, update(t) {
    flail(a, t + 2, .8, 10); a.setMouth(.55 + .4 * Math.sin(t * 19) ** 2); a.look(Math.sin(t * 7), -.5, .8);
    a.tilt.position.set(0, -.55, 0); a.tilt.rotation.set(.28, .1 * Math.sin(t * 5), .12 * Math.sin(t * 4)); ru.update(t, 17, .24);
    const s = shake(t * 4, 4, 5); place(c, [.1 + s[0], .1 + s[1], 2.45 - t * .28], [0, .13, .1]);
  } };
}
// 4  pick one: drift towards the lake, then swing to the forest
function pick({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const L = land(scene, -46), ru = rush(26, { R: 3 }); scene.add(ru); const c = cam(56);
  return { scene, camera: c, update(t, T = 5) {
    const s1 = smooth(range(T, 5.2, 5.7)), s2 = smooth(range(T, 6.0, 6.6)), side = -1 * s1 + 2 * s2;
    a.wind(t); a.setPose({ ...ARCH, lSh: [-.35, 0, 1.6 + .2 * Math.sin(t * 7)], rSh: [-.35, 0, -1.6 + .2 * Math.sin(t * 6 + 1)], neck: [-.2, -.5 * side, 0] }); a.tilt.position.set(side * .25, -.9, .75); a.tilt.rotation.set(FALL[0], .3 * side, Math.PI, 'YXZ');
    L.position.set(-side * 5, -46 + t * 2.2, 0); ru.update(t, 15, .22); const s = shake(t * 2, 3, 3); place(c, [s[0], 3.4, .05 + s[1]], [side * 2.4, -10, 0]); return { focus: 4.3, aperture: .0008 };
  } };
}
// 5  speeding up
function fast({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const ru = rush(70, { R: 3.4, len: 1.5 }); scene.add(ru); const cl = clouds(scene, [[-4, 0, -9, 1.3], [5, -9, -11, 1.6], [-5, -18, -10, 1.5], [4, -27, -9, 1.3]]); const c = cam(38);
  return { scene, camera: c, update(t) {
    const v = 120 * Math.tanh((t + .25) * .85); flail(a, t, 1 - .5 * range(t, 2, 4), 9); a.setMouth(.8); a.look(0, -.8); a.tilt.position.set(0, .05, 0); a.tilt.rotation.set(.5 + t * .22, -.7 + t * .3, .25 * Math.sin(t * 2.2));
    cl.forEach((o, i) => { o.position.y = ((i * 9 + t * v * .11) % 36) - 18; }); ru.update(t * (.4 + t * .16), 19, .1 + v / 480);
    const s = shake(t * 4, 1 + v / 30, 4), k = easeInOut(range(t, 0, 4.2)); place(c, [lerp(1.3, -.5, k) + s[0], lerp(-.5, .2, k) + s[1], lerp(4.3, 3.0, k)], [0, .12, 0], .12 * Math.sin(t)); return {};
  } };
}
// 6  the strange part: everything goes steady
function steady({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const ru = rush(60, { R: 2.6, len: 1.4, w: .005 }); scene.add(ru); clouds(scene, [[-6, 1, -14, 2], [6, -3, -16, 2.2]]); const c = cam(32);
  return { scene, camera: c, update(t) {
    const k = smooth(range(t, .7, 1.7)); if (k < 1) flail(a, t, 1 - k, 8); a.wind(t); const p = lerpPose(ARCH, { ...ARCH, neck: [-.3, .25 * Math.sin(t * 2), 0] }, 1); if (k > 0) a.setPose(p); a.setMouth(.7 * (1 - k) + .04); a.look(Math.sin(t * 3) * k, -.4);
    a.tilt.position.set(0, 0, 0); a.tilt.rotation.set(lerp(.4, .95, k), -.3 + t * .1, .15 * Math.sin(t * 5) * (1 - k)); ru.update(t, 19, .2); const s = shake(t * 4, 4 - 3 * k, 4); place(c, [.35 + s[0], .1 + s[1], 2.6 - t * .28], [0, .36, .36]); return {};
  } };
}
// 7  air pushing back: red force rings spread over the chest
function forces({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const fo = force(a, [0, .27, .11]), c = cam(36), ru = rush(50, { R: 2.4, len: 1.2, w: .005 }); scene.add(ru);
  return { scene, camera: c, update(t) {
    a.wind(t); a.setPose(ARCH); a.setMouth(.1 + .2 * range(t, .3, 1)); a.look(0, -.9); a.tilt.position.set(0, .03 * Math.sin(t * 9), 0); a.tilt.rotation.set(1.18, 0, .04 * Math.sin(t * 4)); ru.update(t, 19, .22);
    fo(Math.min(1, t * 3) * .95, .05 + easeOut(range(t, .05, 2.4)) * .46, t * .8, { rings: 230, spot: .05, blot: .5 * smooth(range(t, 1.2, 2.2)) });
    const k = easeInOut(range(t, 0, 3.2)), s = shake(t * 4, 1.6, 6); place(c, [lerp(-.75, .55, k) + s[0], lerp(-1.25, -1.0, k) + s[1], lerp(1.75, 1.55, k)], [0, .02, .25]); return { bloom: .5 };
  } };
}
// 8  flat is slow, headfirst is fast
function flat({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const c = cam(42), ru = rush(90, { R: 3, len: 1.6 }); scene.add(ru); const cl = clouds(scene, [[-5, 0, -11, 1.4], [5, -12, -12, 1.6], [0, -24, -13, 1.5]]);
  return { scene, camera: c, update(t) {
    const k = easeInOut(range(t, 1.3, 1.95)); a.wind(t); a.setPose(lerpPose(ARCH, DIVE, k)); a.setMouth(k * .85); a.look(0, -.4);
    a.tilt.rotation.set(lerp(1.35, Math.PI - .12, k), lerp(.7, .5, k), 0, 'YXZ'); a.tilt.position.set(0, .1 - k * .1 + .04 * Math.sin(t * 8), 0);
    cl.forEach((o, i) => { o.position.y = ((i * 12 + t * (13 + k * 14)) % 36) - 18; }); ru.update(t, 17 + 9 * k, .14 + .24 * k);
    const s = shake(t * 4, 2 + 5 * k, 7); place(c, [lerp(-.6, .5, k) + s[0], .15 + s[1], 3.9 - .4 * k], [0, -.05, 0]); return {};
  } };
}
function lakeSet(makeStage, o = {}) {
  const scene = makeStage({ shadowSize: 4, ...o }); noGround(scene); const w = water(46, 90, 0x2a83bd); scene.add(w); const r = rng(5);
  for (let i = 0; i < 30; i++) { const p = pine(3 + r() * 2.5, i, { color: 0x2b5f3c }); p.position.set(-18 + i * 1.25, 0, -19 - r() * 4); scene.add(p); } scene.add(mesh(new THREE.BoxGeometry(80, .5, 12), mat(0x7f8f5a, { roughness: 1 }), [0, 0, -24])); return { scene, w };
}
// 9  the soft-looking lake, right up to the shoes
function lake({ makeStage }) {
  const { scene, w } = lakeSet(makeStage), a = agent(); scene.add(a.tilt); const d = forceDisc(2.6); d.position.y = .07; scene.add(d); const b = burst(80, 0xe4f6ff, { speed: 2.4, up: 1.3, size: .028, spread: 1.5 }); scene.add(b); const c = cam(34), TI = 1.72;
  return { scene, camera: c, update(t) {
    const k = t - TI, sl = k > 0 ? k * .35 : k; w.update(t, .022, { x: 0, z: 0, t: Math.max(0, sl), amp: .16 }); a.setPose({ lHip: [-.03, 0, .02], rHip: [.03, 0, -.02], lAn: [.12, 0, 0], rAn: [.12, 0, 0] }); a.tilt.position.set(0, .99 + (k < 0 ? -k * 3.4 : -.05 * easeOut(k * 2)), 0); a.tilt.rotation.set(0, .5, 0);
    b.update(sl, 0); d.ring(k > 0 ? Math.min(1, k * 9) : 0, .15 + easeOut(range(k, 0, .7)) * 1.7, t, { rings: 34, spot: .28 });
    const s = shake(t * (k > 0 ? 8 : 1), k > 0 ? 9 * Math.exp(-k * 3) + .6 : .6, 2); place(c, [.55 + s[0], .42 + s[1] - .05 * t, 2.5 - t * .28], [0, .3, 0]); return { bloom: .5 };
  } };
}
// 10  hitting water at the limit
function limit({ makeStage }) {
  const { scene, w } = lakeSet(makeStage, { shadowSize: 6 }), a = agent({ top: 0x55606b, pants: 0x23272e, long: true }); scene.add(a.tilt); const fo = force(a, [0, -.16, .08]), TI = 3.35, d = forceDisc(3); d.position.y = .08; scene.add(d);
  const b = burst(150, 0xe4f6ff, { speed: 4.6, up: 1.5, size: .05 }), b2 = burst(60, 0xffffff, { speed: 2.6, up: 2.1, size: .06, seed: 9 }); scene.add(b, b2); const c = cam(40), ru = rush(40, { R: 2.2, len: 1.1, w: .006 }); scene.add(ru);
  return { scene, camera: c, update(t) {
    const k = t - TI, sl = k > 0 ? k * .42 : k, y = k < 0 ? .97 - k * 5.2 : .97 - .62 * easeOut(range(k, 0, 2.1)); a.wind(t); a.setPose({ lSh: [-.75, 0, -.15], rSh: [-.75, 0, .15], lEl: [-1.9, 0, -.4], rEl: [-1.9, 0, .4], lHip: [0, 0, -.02], rHip: [0, 0, .02], lAn: [.4, 0, 0], rAn: [.4, 0, 0], head: [.1 + (k > 0 ? -.35 * easeOut(k * 2) : 0), 0, 0] });
    a.setMouth(k > 0 ? .9 * smooth(range(k, .05, .4)) : .12); a.look(0, -.9); a.tilt.position.set(0, y, 0); a.tilt.rotation.set(0, .35, 0); w.update(t, .03, { x: 0, z: 0, t: Math.max(0, sl), amp: .4 }); b.update(sl, 0); b2.update(sl - .05, 0); ru.visible = k < 0; ru.position.y = y; ru.update(t, 17, .25);
    fo(k > 0 ? Math.min(1, k * 6) : 0, .04 + easeOut(range(k, 0, 1.5)) * .6, t * .8, { rings: 220, spot: .07 }); d.ring(k > 0 ? Math.min(1, k * 8) * (1 - .6 * range(k, .8, 2)) : 0, .2 + easeOut(range(k, 0, 1.2)) * 2.4, t, { rings: 26, spot: .3 });
    const s = shake(t * 5, k > 0 ? 9 * Math.exp(-k * 2.5) + 1 : 2, 2), cy = Math.max(y + .1, .95); place(c, [lerp(1.4, .55, range(t, 0, 5)) + s[0], cy + .3 + s[1], k > 0 ? lerp(4, 3.1, easeOut(k / 2)) : 4], [0, cy, 0]); return { bloom: .5 };
  } };
}
// 10b  and he is going much faster than that
function toofast({ makeStage }) {
  const scene = sky(makeStage), a = agent(); scene.add(a.tilt); const ru = rush(110, { R: 3, len: 2.4, inner: .8 }); scene.add(ru); clouds(scene, [[-7, 26, 4, 3], [8, 32, -5, 3.4]]); const c = cam(58);
  return { scene, camera: c, update(t) { flail(a, t, .8, 11); a.setMouth(1); a.look(0, -.6); a.tilt.position.set(0, 9.5 - 7.6 * easeInOut(range(t, 0, 2.15)), 0); a.tilt.rotation.set(Math.PI / 2 + .12, .15 * Math.sin(t * 5), .3 + t * .25); ru.update(t, 30, .34); const s = shake(t * 6, 3 + 5 * t, 5); place(c, [.25 + s[0], 0, .45 + s[1]], [0, 3, .35]); return { focus: Math.max(1.2, a.tilt.position.y - .3), aperture: .0025 }; } };
}
// 11  the few who do: down through the branches, slower at every one
function trees({ makeStage }) {
  const scene = makeStage({ shadowSize: 5 }); noGround(scene); const a = agent(); scene.add(a.tilt); const fo = force(a, [0, .2, .11]), c = cam(42), r = rng(12);
  for (let i = 0; i < 16; i++) { const p = pine(13 + r() * 4, i, { color: i % 2 ? 0x2f7d46 : 0x3a8c50 }); p.position.set((i % 8 - 3.5) * 2.6 + r(), 0, -4 - Math.floor(i / 8) * 3 - r() * 2); scene.add(p); }
  const trunk = mesh(new THREE.CylinderGeometry(.2, .42, 26, 14), mat(0x6b4427), [-1.5, 8, -.7]); scene.add(trunk, mesh(new THREE.PlaneGeometry(60, 60), mat(0x5b8a48, { roughness: 1 }), [0, 0, 0], [-Math.PI / 2, 0, 0]));
  const H = [[2.35, 9.6], [2.95, 7.9], [3.6, 6.4], [4.3, 5.1]], V0 = [120, 88, 58, 33, 14];
  const br = H.map(([t0, y], i) => { const L = new THREE.Group(), A = branch(2.7, i + 1); L.add(A); L.position.set(-1.45, y - .75, -.35); L.rotation.y = -.12; scene.add(L); const b = burst(26, i % 2 ? 0x2f7d46 : 0x7a5230, { speed: 3, up: 1.1, size: .055, seed: 20 + i }); b.position.set(.1, y - .5, 0); scene.add(b); return { t0, L, b }; });
  const path = [[0, 24], [2.35, 9.6], [2.95, 7.9], [3.6, 6.4], [4.3, 5.1], [5.6, 4.1]];
  return { scene, camera: c, update(t) {
    const y = kf(t, path, x => x), n = H.filter(h => t >= h[0]).length, k = n ? t - H[n - 1][0] : 9, j = Math.exp(-k * 7);
    flail(a, t, n ? .8 : 1, n ? 7 : 10); a.setMouth(n ? .4 + .6 * j : .9); a.look(0, -.5); fo(j * (n > 0), .08 + .3 * (1 - j), t, { rings: 200, spot: .06 }); a.tilt.position.set(.15, y, 0); a.tilt.rotation.set(.9 + .45 * Math.sin(n * 2.2 + k * 2), -.25, .5 * Math.sin(n * 1.9 + k * 1.5));
    br.forEach(({ t0, L, b }) => { const q = t - t0; L.rotation.z = q > 0 ? -1.5 * easeOut(q / .5) : 0; b.update(q); });
    const s = shake(t * 9, 1 + 8 * j * (n > 0), 3); place(c, [.75 + s[0], y + .35 + s[1], 4.6], [0, y - .1, 0]); const v = n ? lerp(V0[n], V0[n - 1], j) : 120;
  } };
}
// 12  1944
function night(makeStage, o = {}) { const s = makeStage({ sun: 1.5, sunDir: [3, 6, 3], ...o }); noGround(s); skyColors(s, 0x0b1c42, 0x1c3d73, 0x3f6699, 0x274468); s.environmentIntensity = .5; const st = new THREE.Group(), r = rng(3), m = new THREE.MeshBasicMaterial({ color: 0xdfe9ff }); for (let i = 0; i < 90; i++) { const a = r() * 6.283, e = r() * 1.4; st.add(mesh(new THREE.SphereGeometry(.09 + r() * .1, 6, 5), m, [Math.cos(a) * Math.cos(e) * 60, Math.sin(e) * 60, Math.sin(a) * Math.cos(e) * 60], [0, 0, 0], [1, 1, 1], false)); } s.add(st, mesh(new THREE.SphereGeometry(3.4, 30, 20), new THREE.MeshBasicMaterial({ color: 0xfff3cf }), [-9, 21, -48], [0, 0, 0], [1, 1, 1], false)); return s; }
const airman = () => agent({ top: 0x6b4a2c, pants: 0x4a4f45, shoes: 0x2a211b, cap: 0x4b3423, long: true });
function fire(scene, parent, pts) { const r = rng(9), f = []; pts.forEach(p => { for (let i = 0; i < 12; i++) { const g = glowSprite(i % 3 ? 0xff7a1c : 0xffc040, 1); parent.add(g); f.push([g, p, r(), .7 + r() * .6, r() * 6]); } }); return t => f.forEach(([g, p, o, s, a]) => { const k = (t * 1.5 * s + o) % 1; g.position.set(p[0] + Math.sin(a) * .22 * k, p[1] + .15 + Math.cos(a) * .25 * k, p[2] - k * 2.9); g.scale.setScalar(lerp(1.5, .3, k)); g.material.opacity = (1 - k) * .8; }); }
function bomber({ makeStage }) {
  const scene = night(makeStage, { shadowSize: 7 }), p = plane({ body: 0x55604f, accent: 0x2b3029, tail: 0x47513f, props: 4 }); scene.add(p); const fl = fire(scene, p, [[1.7, .2, 0], [.1, .55, -1.2], [-1.7, .2, 0]]); const li = new THREE.PointLight(0xff7a2a, 40, 16); scene.add(li); clouds(scene, []);
  const a = airman(); scene.add(a.tilt); const c = cam(46);
  return { scene, camera: c, update(t) {
    p.position.set(-.9 + t * .3, .9 - t * .06, -7.5); p.rotation.set(.05, .95, -.1 + .02 * Math.sin(t * 5)); p.spin.forEach(s => { s.rotation.z = t * 40; }); fl(t); li.position.set(p.position.x, 2, -6); li.intensity = 40 + 14 * Math.sin(t * 23);
    const k = t - 2.8; a.tilt.visible = k > 0; if (k > 0) { flail(a, t, .8, 8); a.setMouth(.6); a.tilt.scale.setScalar(lerp(.55, 1, range(k, 0, .7))); a.tilt.position.set(p.position.x + .4 - k * .25, .5 - k * 1.5, -3 + k * 2.1); a.tilt.rotation.set(k * 1.7, .4, k); }
    const s = shake(t * 3, 4); place(c, [.6 + s[0], .2 + s[1], 6.4 - t * .3], [0, .6, -2]); return { aperture: .0008 };
  } };
}
function nightFall({ makeStage }) {
  const scene = night(makeStage), a = airman(); scene.add(a.tilt); const ru = rush(60, { R: 3, color: 0x9fbbe8 }); scene.add(ru); const cl = [[-4, 0, -9, 1.2], [5, -14, -10, 1.4]].map(([x, y, z, s], i) => { const o = cloud(i + 4, s, 0x4a6796); o.position.set(x, y, z); scene.add(o); return o; }), c = cam(42);
  return { scene, camera: c, update(t) {
    a.wind(t); a.setPose(ARCH); a.setMouth(.1); a.look(0, -.6); a.tilt.rotation.set(1.0, -.5 + t * .15, .1 * Math.sin(t * 2)); ru.update(t, 17, .2); cl.forEach((o, i) => { o.position.y = ((i * 14 + t * 14) % 30) - 15; });
    const s = shake(t * 3, 3, 4); place(c, [s[0], -.1 + s[1], 4 - t * .15], [0, .1, 0]);
  } };
}
function pines({ makeStage }) {
  const scene = night(makeStage, { sun: 2.1, shadowSize: 5 }), a = airman(); scene.add(a.tilt); const c = cam(46), r = rng(31);
  scene.add(mesh(new THREE.SphereGeometry(40, 60, 30), mat(0xdce9fb, { roughness: 1 }), [0, -40.1, 0])); for (let i = 0; i < 16; i++) { const p = pine(8 + r() * 4, i, { snow: 1, color: 0x24583c }); p.position.set((i % 8 - 3.5) * 2.5 + r(), -.4, -3.5 - Math.floor(i / 8) * 3 - r() * 2); scene.add(p); }
  scene.add(mesh(new THREE.CylinderGeometry(.2, .4, 20, 14), mat(0x563823), [-1.5, 8, -.7])); const TI = 2.0, drift = mesh(new THREE.SphereGeometry(1.6, 40, 20), mat(0xf4f9ff, { roughness: 1 }), [.2, -.25, 0], [0, 0, 0], [1.4, .42, 1.1]); scene.add(drift);
  const H = [[.3, 7], [.85, 5.2], [1.4, 3.4]], br = H.map(([t0, y], i) => { const L = new THREE.Group(); L.add(branch(2.6, i + 5, true, 0x2a6644)); L.position.set(-1.45, y - .7, -.35); scene.add(L); const b = burst(34, i % 2 ? 0xf4f9ff : 0x2a6644, { speed: 3, up: 1.1, size: .06, seed: 40 + i }); b.position.set(.1, y - .5, 0); scene.add(b); return { t0, L, b }; });
  const puff = burst(130, 0xffffff, { speed: 5, up: 1.05, size: .11, seed: 77 }); puff.position.set(.15, .3, 0); scene.add(puff);
  return { scene, camera: c, update(t) {
    const y = kf(t, [[0, 9.4], [.3, 7], [.85, 5.2], [1.4, 3.4], [TI, .42], [9, .42]], x => x), q = t - TI, n = H.filter(h => t >= h[0]).length, k = q > 0 ? q : n ? t - H[n - 1][0] : 9, j = Math.exp(-k * 6);
    flail(a, Math.min(t, TI), .8, 8); a.setMouth(.7); a.look(0, .4); a.tilt.position.set(.15, y, 0); a.tilt.rotation.set(-1.1 + .3 * Math.sin(n * 2), -.3, .5 * Math.sin(n * 1.9)); a.tilt.visible = q < .05;
    br.forEach(({ t0, L, b }) => { const e = t - t0; L.rotation.z = e > 0 ? -1.4 * easeOut(e / .5) : 0; b.update(e); }); puff.update(q, -.1);
    const s = shake(t * 9, 1 + (q > 0 ? 12 : 7) * j, 3), cy = Math.max(y, 1.1); place(c, [.7 + s[0], cy + .5 + s[1], 4.8], [.1, cy - .1, 0]); return {};
  } };
}
function leg({ makeStage }) {
  const scene = night(makeStage, { sun: 2.3, shadowSize: 3 }), a = airman(); scene.add(a.tilt); const c = cam(36), r = rng(31); scene.add(mesh(new THREE.SphereGeometry(40, 60, 30), mat(0xdce9fb, { roughness: 1 }), [0, -40.1, 0]), mesh(new THREE.TorusGeometry(.95, .3, 16, 40), mat(0xf4f9ff, { roughness: 1 }), [0, -.27, .1], [Math.PI / 2, 0, 0], [1, 1.1, .8]));
  for (let i = 0; i < 9; i++) { const p = pine(5 + r() * 3, i, { snow: 1, color: 0x24583c }); p.position.set((i - 4) * 1.9, -.4, -5 - r() * 3); scene.add(p); }
  const shin = a.j.lAn.children.filter(o => o.visible).pop(), ank = forceOn(shin, [0, 0, .06]);
  return { scene, camera: c, update(t) {
    const k = smooth(range(t, .9, 1.35)); a.setPose({ spine: [.15 + .1 * k, 0, 0], neck: [.05, .2 * Math.sin(t * 2), 0], head: [.12 * k, .2 * k, 0], lHip: [-1.5, 0, .22], rHip: [-1.5, 0, -.3], lKn: [.15, 0, 0], rKn: [.7, 0, 0], lSh: [-.55, 0, .3], rSh: [-.55, 0, -.3], lEl: [-.5, 0, 0], rEl: [-.5, 0, 0] });
    a.tilt.position.set(0, .22, -.15); a.tilt.rotation.set(0, .45, 0); a.look(k * .7, -.9 * k); a.setMouth(k > .5 ? .05 : .3); ank(k * (.8 + .2 * Math.sin(t * 9)), .12, t, { rings: 200, spot: .05 });
    const s = shake(t, 1.2), z = easeInOut(range(t, .95, 1.9)); place(c, [lerp(.1, .75, z) + s[0], lerp(1.15, .62, z) + s[1], lerp(3.3, 2.15, z)], [lerp(.12, .38, z), lerp(.5, .3, z), lerp(0, .5, z)]); return {};
  } };
}
// 15  back to the start
function ask({ makeStage }) { const p = pick({ makeStage }); return { ...p, update: t => p.update(t * .8, 5.1 + t * .62) }; }
const list = [[0, out], [1.5, down], [2.86, face], [4.6, pick], [7.66, fast], [11.88, steady], [15.0, forces], [18.2, flat], [22.18, lake], [24.54, limit], [30.06, toofast], [32.2, trees], [37.68, bomber], [41.75, nightFall], [44.72, pines], [47.8, leg], [50.1, ask]];
export const SHOTS = list.map(([start, build], i) => ({ start, end: list[i + 1]?.[0] ?? 999, build }));
