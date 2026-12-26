import * as THREE from 'three';
import { cam, place, shake, kf, easeInOut, ikArm } from './anim.js';
import { agent, force, forceOn, STAND, skyColors, noGround, water, burst, arrow3, pop, mesh, mat, rng, car, V, lerp, clamp, range, smooth, easeOut } from './world.js';
import { lerpPose } from './human.js';

export const FADES = [[13.2, 13.32, 13.38, 13.54]];   // the dip before "the movies lied"
// sink = how far the boots are below the surface, in metres (0.5 knees, 0.95 waist)
const KNEE = .5, THIGH = .74, WAIST = .98;
const panic = (h, t, k = 1) => { const a = Math.sin(t * 13), b = Math.cos(t * 11); h.setPose({ spine: [.12 * b * k, .3 * a * k, .12 * a * k], neck: [-.1, .15 * b, 0], head: [-.1, .1 * a, 0], lSh: [-1.5 - .9 * a * k, 0, .7 + .3 * b * k], rSh: [-1.5 + .9 * a * k, 0, -.7 + .3 * b * k], lEl: [-.6 - .3 * b * k, 0, 0], rEl: [-.6 + .3 * b * k, 0, 0], lHip: [-.12 * a * k, 0, .1], rHip: [.12 * a * k, 0, -.1] }); };
const CALM = { ...STAND, lSh: [-.35, 0, .75], rSh: [-.35, 0, -.75], lEl: [-.9, 0, 0], rEl: [-.9, 0, 0] };
const sinkAt = (a, s, lean = 0) => { a.tilt.position.set(0, .95 - s, 0); a.tilt.rotation.set(lean, 0, 0); };

function sandTex(rep = 40) { const n = 256, cv = document.createElement('canvas'); cv.width = cv.height = n; const x = cv.getContext('2d'), im = x.createImageData(n, n), r = rng(11); for (let i = 0; i < n * n; i++) { const v = 205 + r() * 50; im.data.set([v, v, v, 255], i * 4); } x.putImageData(im, 0, 0); const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); return t; }
function beach(makeStage, o = {}) {
  const s = makeStage({ shadowSize: 4, sunDir: [-3, 6, 4], ...o }), tx = sandTex(60), wet = sandTex(9); noGround(s);
  s.add(mesh(new THREE.RingGeometry(1.75, 60, 60, 1), mat(0xd9b981, { roughness: 1, map: tx, bumpMap: tx, bumpScale: 2 }), [0, 0, 0], [-Math.PI / 2, 0, 0]));
  const r = rng(4); for (let i = 0; i < 16; i++) { const a = r() * 6.283, d = 2.4 + r() * 5; s.add(mesh(new THREE.IcosahedronGeometry(.05 + r() * .11, 1), mat(0x9a8468, { roughness: .95 }), [Math.cos(a) * d, .02, Math.sin(a) * d - 1], [r() * 3, r() * 3, 0], [1.3, .7, 1])); }
  const g2 = new THREE.RingGeometry(0, 1.95, 72, 26); g2.rotateX(-Math.PI / 2);
  const q = mesh(g2, new THREE.MeshPhysicalMaterial({ color: 0x9c7a4d, map: wet, bumpMap: wet, bumpScale: 1.2, roughness: .42, clearcoat: .45, clearcoatRoughness: .35, envMapIntensity: .7 }), [0, .005, 0]), P = g2.attributes.position; s.add(q);
  s.sand = (t, k = .3) => { for (let i = 0; i < P.count; i++) { const d = Math.hypot(P.getX(i), P.getZ(i)); P.setY(i, (.012 + .035 * k) * Math.sin(d * 15 - t * (3 + 6 * k)) * clamp(1.95 - d) * k - .035 * Math.exp(-d * d * 9)); } P.needsUpdate = true; g2.computeVertexNormals(); };
  s.sand(0); return s;
}
// the ground sliced open: glass in front, sand behind, him in between
function slice(makeStage, { wet = 0 } = {}) {
  const s = makeStage({ shadowSize: 3.5, sunDir: [-2, 5, 6] }); noGround(s);
  s.add(mesh(new THREE.BoxGeometry(9, 4, 1.2), mat(0xb98747, { roughness: 1 }), [0, -2, -1.05]), mesh(new THREE.BoxGeometry(9, .1, 2.6), mat(0xe8c27a, { roughness: 1 }), [0, -.06, -2.0]));
  const r = rng(6), n = 4200, I = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 7, 5), mat(0xffffff, { roughness: .9 }), n), m = new THREE.Matrix4(), c = new THREE.Color(), q = new THREE.Quaternion(), pts = [];
  for (let i = 0; i < n; i++) { pts.push([(r() - .5) * 4.4, -r() * 2.7, -.42 + r() * .1,   .012 + r() ** 2 * .024]); I.setColorAt(i, c.set([0xd9a75c, 0xc08c46, 0xe6bd78, 0xa97738][i % 4])); } I.frustumCulled = false; s.add(I);
  s.grains = fn => { for (let i = 0; i < n; i++) { const [x, y, z, k] = pts[i], d = fn ? fn(x, y, i) : [0, 0]; m.compose(V(x + d[0], Math.min(-.03, y + d[1]), z), q, V(k, k, k)); I.setMatrixAt(i, m); } I.instanceMatrix.needsUpdate = true; }; s.grains();
  s.add(mesh(new THREE.BoxGeometry(9, 4, .04), new THREE.MeshPhysicalMaterial({ color: 0xc79450, transparent: true, opacity: .15, roughness: .2, depthWrite: false }), [0, -2, .42], [0, 0, 0], [1, 1, 1], false), mesh(new THREE.BoxGeometry(9, .035, .05), mat(0xffe9b8, { emissive: 0xffe2a0, emissiveIntensity: .4 }), [0, 0, .44], [0, 0, 0], [1, 1, 1], false));
  return s;
}

// 1  already going under
function sink0({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const b = burst(40, 0x9a6d38, { speed: 2.2, size: .05 }); b.position.y = .05; s.add(b); const c = cam(42);
  return { scene: s, camera: c, update(t) { panic(a, t + .3, 1); sinkAt(a, KNEE - .12 + t * .13, .06 * Math.sin(t * 7)); a.tilt.rotation.z = .08 * Math.sin(t * 9); a.setMouth(.9); a.look(0, -.9); s.sand(t, .8); b.update((t + .12) % .75); const k = shake(t * 4, 4); place(c, [.55 + k[0], 1.55 + k[1], 4.3 - t * .45], [0, .72, 0], .04); return {}; } }; }
function sink1({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const c = cam(38);
  return { scene: s, camera: c, update(t) { const f = t < .95; if (f) panic(a, t, .8); else a.setPose({ ...CALM, lSh: [-.1, 0, .25], rSh: [-.1, 0, -.25] }); sinkAt(a, KNEE + .06 + t * .02); a.setMouth(f ? .8 : .08); a.look(f ? Math.sin(t * 9) : Math.sin(t * 6) * .9, 0); s.sand(t, f ? .8 : .15); const k = shake(t * 3, f ? 4 : 1); place(c, [-.35 + k[0], 1.5 + k[1], 3.1 - t * .1], [0, 1.0, 0]); return {}; } }; }
// 2  fighting turns it to liquid
function liquid({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const bs = [0, .37, .74, 1.1, 1.5, 1.9].map((q, i) => { const b = burst(34, i % 2 ? 0x9a6d38 : 0xb98547, { speed: 3.2, size: .055, seed: i + 3 }); b.position.y = .03; s.add(b); return [q, b]; }), c = cam(44);
  return { scene: s, camera: c, update(t) { panic(a, t * 1.15, 1.25); sinkAt(a, KNEE + .04); a.tilt.rotation.z = .12 * Math.sin(t * 12); a.setMouth(1); a.look(0, -.5); s.sand(t, 1 + t * .8); bs.forEach(([q, b]) => b.update(t - q - .1, -.02)); const k = shake(t * 7, 5); const m = t > 1.0; if (m) place(c, [-.6 + k[0], .95 + k[1], 2.25 - .2 * t], [0, .3, 0]); else place(c, [lerp(-1.3, -.9, t) + k[0], 1.0 + k[1], 3.3], [0, .72, 0], -.05); return {}; } }; }
// 3  knees, thighs, waist
function drop({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const T = [1.04, 1.5, 2.06], bs = T.map((q, i) => { const b = burst(44, 0x9a6d38, { speed: 3, size: .055, seed: i + 13 }); b.position.y = .03; s.add(b); return b; }), c = cam(38);
  return { scene: s, camera: c, update(t) { const d = kf(t, [[0, .5], [1.0, .52], [1.12, .6], [1.46, .61], [1.58, THIGH], [2.02, THIGH + .01], [2.14, WAIST]], easeOut); panic(a, t, .7); sinkAt(a, d); a.setMouth(.85); a.look(0, -1); s.sand(t, .9); bs.forEach((b, i) => b.update(t - T[i], -.02)); const n = T.filter(q => t >= q).length, j = n ? Math.exp(-(t - T[n - 1]) * 8) : 0, k = shake(t * 8, 1.5 + 8 * j); place(c, [.2 + k[0], .95 + k[1], 3.9 - n * .28], [0, .62, 0]); return {}; } }; }
function stop({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const c = cam(34);
  return { scene: s, camera: c, update(t) { const f = 1 - range(t, .35, .6); if (f > .5) panic(a, t, .5); else a.setPose({ ...CALM, head: [.1, .25 * Math.sin(t * 4), 0] }); sinkAt(a, WAIST + .02 * Math.sin(t * 3)); a.setMouth(f > .5 ? .7 : .05); a.look(f > .5 ? 0 : Math.sin(t * 5), f > .5 ? -.8 : -.3); s.sand(t, .5 * f + .08); const k = shake(t * 2, 1.5); place(c, [k[0], 1.02 + k[1], 3.0 - t * .18], [0, .55, 0]); return {}; } }; }
// 4  why: you float
function floats({ makeStage }) { const s = slice(makeStage), a = agent(); s.add(a.tilt); const c = cam(44);
  return { scene: s, camera: c, update(t) { a.setPose({ ...CALM, lHip: [.06 * Math.sin(t * 2), 0, .1], rHip: [-.06 * Math.sin(t * 2), 0, -.1] }); const b = .04 * Math.sin(t * 4), push = 1 - easeOut(range(t, 2.6, 3.1)) * .1; sinkAt(a, WAIST * push + b); a.setMouth(t > 2.7 ? .3 : .08); a.look(0, t < 2 ? -.9 : .1); s.grains((x, y, i) => [.01 * Math.sin(t * 2 + i), .012 * Math.cos(t * 2.3 + i)]);
    const k = shake(t, 1.5); place(c, [.25 - t * .1 + k[0], .05 + k[1], 4.7 - t * .1], [0, -.12, 0]);
    return {}; } }; }
// 5  the movie version
function movie({ makeStage }) { const s = beach(makeStage, { sunDir: [4, 3, 3] }), a = agent(); s.add(a.tilt); const c = cam(36), hat = new THREE.Group(); hat.add(mesh(new THREE.CylinderGeometry(.3, .3, .025, 32), mat(0x5b3a20)), mesh(new THREE.CylinderGeometry(.14, .17, .17, 28), mat(0x5b3a20), [0, .09, 0]), mesh(new THREE.CylinderGeometry(.172, .176, .04, 28), mat(0x23170e), [0, .03, 0])); s.add(hat); hat.position.set(.3, .04, .3); hat.rotation.z = .12;
  return { scene: s, camera: c, update(t) { a.setPose({ lSh: [-3.0, 0, .1], rSh: [0, 0, -.1], lEl: [-.1, 0, 0], lWr: [.3 * Math.sin(t * 12), 0, .2 * Math.sin(t * 9)] }); sinkAt(a, 1.6 + t * .06); s.sand(t, .5); const k = shake(t, 1); place(c, [k[0], .85 + k[1], 2.5 - t * .12], [.12, .22, 0]); const x = pop(t, 1.1);
    return {}; } }; }
// 6  but it holds
function hold({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const c = cam(40);
  return { scene: s, camera: c, update(t) { const p = Math.max(0, Math.sin(t * 9)); a.setPose({ ...CALM, spine: [-.1 - .15 * p, 0, 0], head: [-.3 * p, 0, 0], lSh: [.2, 0, .55], rSh: [.2, 0, -.55], lEl: [-.5, 0, 0], rEl: [-.5, 0, 0] }); sinkAt(a, WAIST - .035 * p); a.setMouth(.35 + .4 * p); a.look(0, .2); s.sand(t, .25); const k = shake(t * 4, 2); place(c, [-.9 + k[0], 1.25 + k[1], 3.2], [0, .5, 0]); return {}; } }; }
function cement({ makeStage }) { const s = slice(makeStage), a = agent(); s.add(a.tilt); const c = cam(36), F = ['l', 'r'].flatMap(q => [a.j[q + 'Hip'], a.j[q + 'Kn']].map((n, i) => forceOn(n.children.find(o => o.geometry?.type === 'CapsuleGeometry'), [0, i ? .05 : -.08, i ? .05 : .07])));
  return { scene: s, camera: c, update(t) { const k = smooth(range(t, .3, 1.7)); F.forEach((f, i) => f(k, .05 + .3 * k, t, { rings: 150, spot: .06, spotAmp: .8 })); const q = Math.sin(t * 16) * .02 * k; a.setPose({ ...CALM, lHip: [0, 0, .08 + q], rHip: [0, 0, -.08 + q] }); sinkAt(a, WAIST); a.setMouth(.3); a.look(0, -1); s.grains((x, y, i) => { const side = Math.sign(x) || 1, d = Math.abs(x); return y > -1.05 && d < 1.6 ? [-side * k * Math.max(0, d - .2) * .55, 0] : [0, 0]; }); const z = shake(t * 2, 1); place(c, [.3 + z[0], lerp(-.05, -.5, easeInOut(range(t, .4, 1.8))) + z[1], lerp(4.9, 3.0, easeInOut(range(t, .4, 1.8)))], [0, lerp(-.12, -.52, easeInOut(range(t, .4, 1.8))), 0]);
    return {}; } }; }
// 7  one foot = one car
function lift({ makeStage }) { const s = makeStage({ shadowSize: 5 }); const c = cam(42), S = new THREE.MeshPhysicalMaterial({ color: 0x8b9097, metalness: 1, roughness: .32 }), O = mat(0x2f4a70, { roughness: .9 }), Y = mat(0xd8b46a, { roughness: .9 }), beam = new THREE.Group(), cr = car(); s.add(beam);
  s.add(mesh(new THREE.CylinderGeometry(.09, .16, 2.6, 20), S, [0, 1.3, -.5]), mesh(new THREE.BoxGeometry(1.3, .14, 1), S, [0, .07, -.5])); beam.position.set(0, 2.6, -.5); beam.add(mesh(new THREE.BoxGeometry(2.7, .1, .14), S), mesh(new THREE.SphereGeometry(.14, 20, 14), S));
  const mk = () => mesh(new THREE.CylinderGeometry(.016, .016, 1, 8), Y), r1 = mk(), r2 = mk(), boot = new THREE.Group(); boot.add(mesh(new THREE.SphereGeometry(.2, 28, 20), mat(0xe4e4e0, { roughness: .55 }), [0, 0, .12], [0, 0, 0], [.9, .62, 1.7]), mesh(new THREE.CylinderGeometry(.16, .16, .42, 24), mat(0xe4e4e0, { roughness: .55 }), [0, .22, 0]), mesh(new THREE.CylinderGeometry(.13, .15, .4, 24), O, [0, .6, 0])); boot.rotation.y = -.7;
  s.add(r1, r2, boot, cr, mesh(new THREE.CylinderGeometry(.62, .66, .34, 40), mat(0xa87a42, { roughness: .5 }), [-1.2, .17, -.3])); cr.rotation.y = .5; cr.scale.setScalar(.62);
  return { scene: s, camera: c, update(t) { const k = smooth(range(t, 2.6, 4.2)), a = lerp(.26, 0, k) + .012 * Math.sin(t * 9) * (t > 2 ? 1 : 0); beam.rotation.z = -a; const L = V(-1.2, 2.6 + 1.2 * a, -.4), R = V(1.2, 2.6 - 1.2 * a, -.4); boot.position.set(L.x, .33 + .012 * Math.sin(t * 25) * range(t, 1, 2), -.3); cr.position.set(R.x, R.y - 2.18, -.3); cr.rotation.z = .03 * Math.sin(t * 3) * k;
    const seg = (m, A, B) => { m.position.copy(A).add(B).multiplyScalar(.5); m.scale.y = A.distanceTo(B); m.quaternion.setFromUnitVectors(V(0, 1, 0), B.clone().sub(A).normalize()); }; seg(r1, L, V(L.x, boot.position.y + .8, -.3)); seg(r2, R, V(R.x, cr.position.y + .69, -.3)); const z = shake(t * 2, 1.5); place(c, [.3 - t * .1 + z[0], 1.75 + z[1], 10.3 - t * .1], [.2, 1.35, 0]);
    return {}; } }; }
// 8  a friend pulling is worse
function friend({ makeStage }) { const s = beach(makeStage), a = agent(), f = agent({ top: 0x2f6f5e, pants: 0x3a3a40, hair: 0x8a5a2c }); s.add(a.tilt, f.tilt); const c = cam(44), fo = force(a, [0, .4, .08]);
  return { scene: s, camera: c, update(t) { const p = Math.max(0, Math.sin(t * 5.2)), hurt = range(t, 2.1, 2.7); a.tilt.position.set(-.55, .95 - WAIST, 0); a.tilt.rotation.set(0, Math.PI / 2 - .35, 0); a.setPose({ spine: [.35 + .12 * p, 0, 0], neck: [-.25, 0, 0], head: [-.25 - .15 * p, .35, 0] }); a.setMouth(.3 + .7 * hurt * (.6 + .4 * p)); a.look(0, .2);
    f.tilt.position.set(.45 + .04 * p, .85, 0); f.tilt.rotation.set(0, -Math.PI / 2 + .3, 0); f.setPose({ spine: [-.38 - .14 * p, 0, 0], neck: [.2, 0, 0], head: [.1, -.35, 0], lHip: [-.65, 0, .15], rHip: [-.35, 0, -.15], lKn: [.45, 0, 0], rKn: [.5, 0, 0], lAn: [.2, 0, 0], rAn: [-.1, 0, 0] }); f.setMouth(.35 + .3 * p); f.look(0, 0);
    s.updateMatrixWorld(true); for (const [sd, z] of [['l', -.1], ['r', .1]]) { const T = V(.2 + .04 * p, .94, z); ikArm(a, sd, T, V(-.1, 0, z * 9), V(0, 1, 0)); ikArm(f, sd === 'l' ? 'r' : 'l', T, V(.9, 0, z * 9), V(0, 1, 0)); }
    fo(hurt * (.6 + .4 * p), .1 + .4 * hurt, t, { rings: 200, spot: .07 }); s.sand(t, .35); const k = shake(t * 4, 2 + 2 * p); place(c, [.15 + k[0], 1.35 + k[1], 5.1 - t * .12], [.15, .72, 0]);
    return {}; } }; }
// 9  the tide
function tide({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const w = water(40, 90, 0x1c86c8), wave = mesh(new THREE.CylinderGeometry(.55, .55, 26, 26, 1), new THREE.MeshPhysicalMaterial({ color: 0x2f9ad8, roughness: .3, clearcoat: .4, envMapIntensity: .5 }), [0, 0, 0], [0, 0, Math.PI / 2]), foam = new THREE.Group(), r = rng(7); for (let i = 0; i < 420; i++) foam.add(mesh(new THREE.SphereGeometry(.035 + r() ** 2 * .1, 8, 6), mat(0xffffff, { roughness: 1 }), [(r() - .5) * 13, .34 + r() * .24, .2 + r() * .34])); s.add(w, wave, foam); const c = cam(44);
  return { scene: s, camera: c, update(t) { const z = lerp(-9.5, -2.5, range(t, 0, 3.2)), look = smooth(range(t, .9, 1.4)), back = range(t, 2.2, 2.4); w.position.set(0, .14, z - 20); w.update(t, .06); wave.position.set(0, -.02 + .04 * Math.sin(t * 5), z); foam.position.copy(wave.position); foam.children.forEach((o, i) => { o.scale.setScalar(.85 + .25 * Math.sin(t * 7 + i)); });
    a.setPose({ ...CALM, spine: [0, .55 * look, 0], neck: [0, .7 * look * (1 - back * .9), 0], head: [0, .55 * look * (1 - back * .9), 0] }); if (back > .5) { a.setPose({ ...CALM, lSh: [-2.7, 0, .4], rSh: [-2.7, 0, -.4] }); } sinkAt(a, WAIST); a.setMouth(back > .5 ? 1 : .12); a.look(back > .5 ? 0 : look, 0); s.sand(t, .15); const k = shake(t * 3, 1 + 3 * back); place(c, [.35 + k[0], 1.55 + k[1], 3.9 - t * .15], [0, .72, -1]);
    return {}; } }; }
// 10  lean back
function lean({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const c = cam(42);
  return { scene: s, camera: c, update(t) { const k = easeInOut(range(t, .1, 1.1)), w = smooth(range(t, .8, 1.5)); a.setPose(lerpPose(CALM, { lSh: [0, 0, 1.6], rSh: [0, 0, -1.6], spine: [-.45, 0, 0], chest: [-.25, 0, 0], neck: [.3, 0, 0], head: [.25, 0, 0], lHip: [-.35, 0, .12], rHip: [-.35, 0, -.12] }, Math.max(k * .6, w))); sinkAt(a, WAIST - .1 * k, -.62 * k); a.tilt.position.z = -.12 * k; a.setMouth(.05); a.look(0, .2); s.sand(t, .12); const z = shake(t * 2, 1.5); place(c, [lerp(1.9, 2.4, t / 2.2) + z[0], 1.9 + z[1], 2.9], [0, .35, -.25]); return {}; } }; }
const LEAN = { spine: [-.35, 0, 0], chest: [-.2, 0, 0], neck: [.3, 0, 0], head: [.25, 0, 0], lSh: [0, 0, 1.45], rSh: [0, 0, -1.45], rHip: [-.1, 0, -.12] };
// 11 & 12  wiggle, and the water does the work
function wiggle(flow) { return ({ makeStage }) => { const s = slice(makeStage), a = agent(); s.add(a.tilt); const c = cam(40), D = [], r = rng(15), B = new THREE.MeshPhysicalMaterial({ color: 0x35b4ff, roughness: .2, emissive: 0x1a78d8, emissiveIntensity: .5 }); if (flow) for (let i = 0; i < 230; i++) { const m = mesh(new THREE.SphereGeometry(.013 + r() * .014, 8, 6), B); s.add(m); D.push([m, r(), r(), r()]); }
  return { scene: s, camera: c, update(t) { const q = t * 8, wx = Math.cos(q) * .2, wz = Math.sin(q) * .13; a.setPose({ ...LEAN, lHip: [-.25 + wx, 0, .2 + wz], lKn: [.22 + .15 * Math.sin(q), 0, 0] }); a.tilt.position.set(0, .95 - WAIST + .06 + (flow ? .12 * smooth(range(t, 1.9, 3.4)) : 0), -.05); a.tilt.rotation.set(-.3, -.35, 0); a.setMouth(.08); a.look(0, -.6); const g = flow ? 1 : smooth(range(t, .3, 1.6));
      s.grains((x, y, i) => { const d = x - .24, k = Math.exp(-((Math.abs(d) - .05) ** 2) * 14) * (y > -1.15 ? 1 : 0) * g; return [Math.sign(d || 1) * .13 * k + .03 * k * Math.cos(q + i), .03 * k * Math.sin(q + i)]; });
      D.forEach(([m, o, x, sp], i) => { const k = (t * (.45 + sp * .3) + o) % 1, on = range(t, .25, 1.0); m.position.set(.24 + (x - .5) * (.62 - .2 * k) + .03 * Math.sin(q + i), .12 - k * 1.25, .12 + .16 * sp); m.scale.setScalar(on * (k > .92 ? (1 - k) / .08 : 1) * (k < 1.25 * on ? 1 : 0) + .001); });
      const z = shake(t * 2, 1.2); place(c, [.3 + z[0], .02 + z[1], 4.2 - t * .15], [.05, -.32, 0]);
      return {}; } }; }; }
// 13  out
function free({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const c = cam(46), b = burst(30, 0x9a6d38, { speed: 2, size: .05, seed: 2 }), b2 = burst(30, 0x9a6d38, { speed: 2, size: .05, seed: 8 }); b.position.set(-.1, .05, .5); b2.position.set(.15, .05, .5); s.add(b, b2);
  return { scene: s, camera: c, update(t) { const l = easeOut(range(t, .05, .5)), r = easeOut(range(t, .75, 1.15)), roll = easeInOut(range(t, 1.5, 2.7)); a.setPose({ lSh: [0, 0, 1.6 - .9 * roll], rSh: [0, 0, -1.6 + .9 * roll], neck: [.25, 0, 0], head: [.2, 0, 0], lHip: [lerp(.75, -.35 * (1 - roll), l), 0, .14], rHip: [lerp(.75, -.35 * (1 - roll), r), 0, -.14], lKn: [.55 * l * (1 - roll), 0, 0], rKn: [.55 * r * (1 - roll), 0, 0] });
    a.tilt.rotation.set(-Math.PI / 2 + .12 * (1 - roll), roll * Math.PI * 2, 0, 'XYZ'); if (roll >= 1) { const b = Math.sin(t * 7); a.setPose({ lSh: [0, 0, 1.0 + .25 * b], rSh: [0, 0, -1.0 + .25 * b], neck: [.25, 0, 0], head: [.2, .3 * b, 0], spine: [.04 * b, 0, 0], lHip: [0, 0, .14], rHip: [0, 0, -.14] }); }
    a.tilt.position.set(roll * 2.35, .16 + .12 * Math.sin(roll * Math.PI) + .02, .1); a.setMouth(roll > .02 && roll < 1 ? .5 : .15); a.look(0, .3); b.update(t - .1, -.02); b2.update(t - .8, -.02); s.sand(t, .3 * (1 - roll)); const z = shake(t * 2, 2), px = roll * 1.9; place(c, [px * .8 + .5 + z[0], 2.9 + z[1], 3.9], [px, .1, -.05]); return {}; } }; }
// 14  so?
function answer({ makeStage }) { const s = beach(makeStage), a = agent(); s.add(a.tilt); const c = cam(38);
  return { scene: s, camera: c, update(t) { const y = t > 1.65, q = t * 9; a.tilt.position.set(0, .95, 2.2); if (y) a.setPose({ ...STAND, pelvis: [0, .22 * Math.sin(q), .1 * Math.cos(q)], spine: [0, -.3 * Math.sin(q), -.12 * Math.cos(q)], lSh: [-1.2, 0, .5 + .3 * Math.sin(q)], rSh: [-1.2, 0, -.5 + .3 * Math.sin(q)], lEl: [-1.4, 0, 0], rEl: [-1.4, 0, 0], lHip: [0, 0, .12], rHip: [0, 0, -.12] }); else a.setPose({ ...STAND, lSh: [-.3, 0, .55], rSh: [-.3, 0, -.55], lEl: [-1.5, 0, .5], rEl: [-1.5, 0, -.5], head: [0, .25 * Math.sin(t * 4), .1 * Math.sin(t * 4)] }); a.setMouth(y ? .3 : .08); a.look(y ? 0 : Math.sin(t * 4), 0); s.sand(t, .15); const z = shake(t, 1.5); place(c, [-.25 + z[0], 1.45 + z[1], 6.4 - t * .12], [0, 1.36, 2.2]);
    return {}; } }; }
const list = [[0, sink0], [1.5, sink1], [3.34, liquid], [5.6, drop], [8.28, stop], [9.78, floats], [13.36, movie], [15.76, hold], [17.0, cement], [20.36, lift], [25.74, friend], [30.18, tide], [33.42, lean], [35.6, wiggle(0)], [38.3, wiggle(1)], [41.96, free], [45.3, answer]];
export const SHOTS = list.map(([start, build], i) => ({ start, end: list[i + 1]?.[0] ?? 999, build }));
