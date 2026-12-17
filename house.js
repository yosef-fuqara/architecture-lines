/* ── Opening: a house arrives from the right, evening falls, its lights come on, and we walk in through the front door ── */
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const root = document.getElementById('house');
if (root && window.__houseOn && !window.__houseAborted) {
  try { start(); } catch (err) { console.error(err); window.__houseFail && window.__houseFail(); }
}

function start() {
  const gsap = window.gsap;
  const canvas = root.querySelector('canvas');
  const mobile = innerWidth < 760;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, mobile ? 1.5 : 2));
  renderer.setSize(innerWidth, innerHeight, false);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NoToneMapping;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  /* ── colours: the site's white, its ink, and the logo's orange for the lights ── */
  const DAY = new THREE.Color('#ffffff'), NIGHT = new THREE.Color('#0d0d0f');
  const INK = new THREE.Color('#111111'), CHALK = new THREE.Color('#d9d4cb');
  const WARM = new THREE.Color('#ff9a52'), ORANGE = new THREE.Color('#E0502A'), WHITE = new THREE.Color('#ffffff');

  const scene = new THREE.Scene();
  scene.background = DAY.clone();
  scene.fog = new THREE.Fog(DAY.clone(), 60, 150);

  const camera = new THREE.PerspectiveCamera(30, innerWidth / innerHeight, 0.05, 400);

  const hemi = new THREE.HemisphereLight('#ffffff', '#cfc9bf', 2.4);
  scene.add(hemi);
  const sun = new THREE.DirectionalLight('#fff6ea', 2.7);
  sun.position.set(-16, 24, 18);
  sun.castShadow = true;
  sun.shadow.mapSize.set(mobile ? 1024 : 2048, mobile ? 1024 : 2048);
  Object.assign(sun.shadow.camera, { left: -20, right: 20, top: 20, bottom: -20, near: 1, far: 80 });
  sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02; sun.shadow.radius = 4;
  scene.add(sun);

  /* ── materials ── */
  const M = {
    plaster: new THREE.MeshStandardMaterial({ color: '#f3f1ec', roughness: 0.95 }),
    plinth: new THREE.MeshStandardMaterial({ color: '#e7e3dc', roughness: 1 }),
    dark: new THREE.MeshStandardMaterial({ color: '#2f2c29', roughness: 0.85 }),
    stone: new THREE.MeshStandardMaterial({ color: '#d4cbbd', roughness: 1 }),
    wood: new THREE.MeshStandardMaterial({ color: '#2a231e', roughness: 0.7 }),
    ground: new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: 1 }),
    glass: new THREE.MeshStandardMaterial({ color: '#20252b', roughness: 0.12, metalness: 0.2, transparent: true, opacity: 0.62 }),
    rail: new THREE.MeshStandardMaterial({ color: '#9fb0b8', roughness: 0.1, transparent: true, opacity: 0.22 }),
    tree: new THREE.MeshStandardMaterial({ color: '#ece9e3', roughness: 1, flatShading: true }),
    trunk: new THREE.MeshStandardMaterial({ color: '#cfc8bd', roughness: 1 }),
  };
  // push the faces back a hair so the drawn lines sit cleanly on top of them
  Object.values(M).forEach(m => Object.assign(m, { polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }));
  const lineMat = new THREE.LineBasicMaterial({ color: INK.clone(), transparent: true, opacity: 0.5 });
  const glowMats = [];   // everything that lights up, each with its own switch
  const glow = (color, k = 1) => { const m = new THREE.MeshStandardMaterial({ color: '#141414', emissive: color, emissiveIntensity: 0, roughness: 1 }); m.userData.k = k; glowMats.push(m); return m; };

  const house = new THREE.Group();
  scene.add(house);
  const edges = (mesh, angle = 25) => { const l = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, angle), lineMat); mesh.add(l); return mesh; };
  const add = (mesh, parent = house, line = true) => { mesh.castShadow = true; mesh.receiveShadow = true; if (line) edges(mesh); parent.add(mesh); return mesh; };
  const box = (x0, x1, y0, y1, z0, z1, mat, line = true) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), mat);
    m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
    return add(m, house, line);
  };
  // a wall with real openings: drawn as a shape with holes, then given thickness
  function wall(u0, u1, y0, y1, holes, mat, t = 0.25) {
    const s = new THREE.Shape();
    s.moveTo(u0, y0); s.lineTo(u1, y0); s.lineTo(u1, y1); s.lineTo(u0, y1); s.closePath();
    holes.forEach(([a, b, c, d]) => { const h = new THREE.Path(); h.moveTo(a, b); h.lineTo(a, d); h.lineTo(c, d); h.lineTo(c, b); h.closePath(); s.holes.push(h); });
    return new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: t, bevelEnabled: false }), mat);
  }
  const front = (z, ...a) => { const m = wall(...a); m.position.z = z - 0.25; return add(m); };             // face at z
  const back = (z, ...a) => { const m = wall(...a); m.position.z = z; return add(m); };
  const side = (x, outward, ...a) => { const m = wall(...a); m.rotation.y = -Math.PI / 2; m.position.x = outward > 0 ? x : x + 0.25; return add(m); };
  const pane = (w, h, x, y, z, ry = 0) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), M.glass); m.position.set(x, y, z); m.rotation.y = ry; house.add(m); return m; };

  /* ── the house: a white ground floor, a dark upper box that reaches over the entrance, a stone blade wall ── */
  box(-7.2, 8, 0, 0.15, -4.8, 6.4, M.plinth);                                   // terrace and plinth
  // ground floor, front openings: living-room glazing, the front door, a tall slot, a kitchen window
  const A = [-5.4, 0.45, -1.2, 2.85], D = [0.2, 0.15, 1.45, 2.65], B = [2.6, 0.45, 3.2, 2.85], Cw = [4.0, 1.05, 5.4, 2.6];
  front(4, -6, 6, 0.15, 3.2, [A, D, B, Cw], M.plaster);
  back(-4, -6, 6, 0.15, 3.2, [], M.plaster);
  side(6, 1, -4, 4, 0.15, 3.2, [[-1.2, 0.9, 2.2, 2.6]], M.plaster);
  side(-6, -1, -4, 4, 0.15, 3.2, [], M.plaster);
  box(-6.3, 7.35, 3.2, 3.5, -4.3, 5.35, M.plaster);                              // slab between the floors
  // upper floor: dark box, a long ribbon window to the front, one to the side
  const E = [-1.3, 4.0, 5.3, 5.95];
  front(5, -2, 7, 3.5, 6.5, [E], M.dark);
  back(-4, -2, 7, 3.5, 6.5, [], M.dark);
  side(7, 1, -4, 5, 3.5, 6.5, [[0.2, 4.1, 3.6, 5.95]], M.dark);
  side(-2, -1, -4, 5, 3.5, 6.5, [[-3, 3.6, 3.8, 6.1]], M.dark);
  box(-2.4, 7.5, 6.5, 6.78, -4.4, 5.45, M.plaster);                              // roof
  box(-6.75, -6.3, 0, 4.7, -4.8, 6.4, M.stone);                                  // stone blade wall
  for (let z = -3.4; z <= 4.4; z += 0.75) box(-6.3, -2, 6.05, 6.17, z - 0.06, z + 0.06, M.plaster, false); // pergola
  box(-6.3, -2, 3.5, 4.55, 5.18, 5.22, M.rail, false);                           // glass railing
  // glass in every opening
  pane(A[2] - A[0], A[3] - A[1], (A[0] + A[2]) / 2, (A[1] + A[3]) / 2, 3.87);
  pane(B[2] - B[0], B[3] - B[1], (B[0] + B[2]) / 2, (B[1] + B[3]) / 2, 3.87);
  pane(Cw[2] - Cw[0], Cw[3] - Cw[1], (Cw[0] + Cw[2]) / 2, (Cw[1] + Cw[3]) / 2, 3.87);
  pane(E[2] - E[0], E[3] - E[1], (E[0] + E[2]) / 2, (E[1] + E[3]) / 2, 4.87);
  pane(3.4, 1.7, 5.87, 1.75, 0.5, Math.PI / 2);
  pane(6.8, 2.5, -1.87, 4.85, 0.4, Math.PI / 2);
  pane(3.4, 1.85, 6.87, 5.02, 1.9, Math.PI / 2);
  for (let x = -4.0; x < -1.3; x += 1.4) box(x - 0.03, x + 0.03, A[1], A[3], 3.84, 3.9, M.dark, false);   // mullions
  for (let x = 0.3; x < 5.3; x += 1.6) box(x - 0.03, x + 0.03, E[1], E[3], 4.84, 4.9, M.plaster, false);

  // the front door, hinged on its left so it can swing open into the house
  const doorPivot = new THREE.Group();
  doorPivot.position.set(D[0], 0.15, 3.85);
  house.add(doorPivot);
  const door = new THREE.Mesh(new THREE.BoxGeometry(D[2] - D[0], D[3] - D[1], 0.07), M.wood);
  door.position.set((D[2] - D[0]) / 2, (D[3] - D[1]) / 2, 0);
  add(door, doorPivot);
  const handle = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.9, 0.05), glow(ORANGE, 0.8));
  handle.position.set((D[2] - D[0]) - 0.14, 1.05, 0.06);
  doorPivot.add(handle);

  /* ── inside: warm rooms that glow through the glass, and a bright hall behind the door ── */
  const roomTex = (() => {
    const c = document.createElement('canvas'); c.width = 64; c.height = 64; const g = c.getContext('2d');
    const lin = g.createLinearGradient(0, 0, 0, 64); lin.addColorStop(0, '#ffffff'); lin.addColorStop(0.55, '#b9b9b9'); lin.addColorStop(1, '#6a6a6a');
    g.fillStyle = lin; g.fillRect(0, 0, 64, 64);
    const rad = g.createRadialGradient(32, 18, 2, 32, 18, 40); rad.addColorStop(0, 'rgba(255,255,255,.55)'); rad.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = rad; g.fillRect(0, 0, 64, 64);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  })();
  const inGF = glow(WARM, 1), inUF = glow(WARM, 0.9);
  inGF.emissiveMap = inUF.emissiveMap = roomTex;
  inGF.side = inUF.side = THREE.BackSide;
  const roomGF = new THREE.Mesh(new THREE.BoxGeometry(11.4, 3.0, 7.4), inGF); roomGF.position.set(0, 1.68, 0); house.add(roomGF);
  const roomUF = new THREE.Mesh(new THREE.BoxGeometry(8.4, 2.95, 8.4), inUF); roomUF.position.set(2.5, 5.0, 0.5); house.add(roomUF);
  const sofa = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.75, 0.9), M.dark); sofa.position.set(-3.6, 0.52, 1.9); house.add(sofa);
  const table = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.08, 1), M.dark); table.position.set(3.8, 1.05, 1.5); house.add(table);
  [[-3.6, 2.55, 1.6], [3.8, 2.6, 1.5], [1.2, 2.75, 2.6]].forEach(([x, y, z]) => {             // pendant lamps
    const l = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 12), glow(WARM, 2.2)); l.position.set(x, y, z); house.add(l);
  });
  [[0.82, 3.18, 4.7], [3.4, 3.18, 4.7], [-1.0, 3.18, 4.7]].forEach(([x, y, z]) => {               // downlights under the overhang
    const l = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.03, 16), glow(WARM, 3)); l.position.set(x, y, z); house.add(l);
  });

  /* ── garden: a stone path to the door with small lights, three model trees ── */
  for (let i = 0; i < 9; i++) box(0.25, 1.4, 0.15, 0.2, 6.0 + i * 0.9, 6.45 + i * 0.9, M.plinth, false);
  for (let i = 0; i < 4; i++) [-0.35, 2.0].forEach(x => {
    const b = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.55, 12), M.dark); b.position.set(x, 0.42, 7 + i * 2.1); add(b, house, false);
    const c = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.075, 0.08, 12), glow(WARM, 2.4)); c.position.set(x, 0.66, 7 + i * 2.1); house.add(c);
  });
  // tall cypresses, the way they stand by houses in the Negev
  [[9.6, 4.6, 0.85], [10.7, 2.6, 1.0], [-9.2, -1.8, 0.95]].forEach(([x, z, s]) => {
    const c = new THREE.Mesh(new THREE.ConeGeometry(0.5 * s, 5 * s, 9), M.tree); c.position.set(x, 2.6 * s + 0.15, z); add(c, house, false);
    c.add(new THREE.LineSegments(new THREE.EdgesGeometry(c.geometry, 40), lineMat));
  });
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), M.ground);
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);

  // light that spills out of the windows onto the terrace and the path
  const spills = [[-3.3, 2.2, 3.2, -3.3, 0, 8], [0.8, 3.0, 4.6, 0.8, 0, 9], [2.5, 5.2, 4.3, 2.5, 0, 9.5]].map(([x, y, z, tx, ty, tz]) => {
    const s = new THREE.SpotLight(WARM, 0, 18, 0.9, 0.85, 1.4);
    s.position.set(x, y, z); s.target.position.set(tx, ty, tz); house.add(s, s.target); return s;
  });

  house.updateMatrixWorld(true);
  const doorWorld = new THREE.Vector3(); doorPivot.localToWorld(doorWorld.set((D[2] - D[0]) / 2, 1.25, 0.2));
  const doorNormal = new THREE.Vector3(0, 0, 1);

  /* ── camera: frames the house in the middle of the screen, leaving room for the name below ── */
  const CAM = mobile ? new THREE.Vector3(16, 8.5, 40) : new THREE.Vector3(17.5, 5.3, 25.5);
  const AIM = mobile ? new THREE.Vector3(-0.2, 0.4, 0) : new THREE.Vector3(0.6, 1.6, 0);
  const START = CAM.clone().add(new THREE.Vector3(-38, 0.6, 3)), AIM0 = AIM.clone().add(new THREE.Vector3(-38, 0, 0));
  camera.fov = mobile ? 42 : 30;
  const cam = { p: START.clone(), a: AIM0.clone() };
  const look = new THREE.Vector3();

  /* ── post: a soft bloom that only wakes up at night, so the windows glow ── */
  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new THREE.Vector2(innerWidth / 2, innerHeight / 2), 0, 0.55, 0.7);
  composer.addPass(bloom);
  composer.addPass(new OutputPass());

  /* ── state driven by the timeline ── */
  const S = { night: 0, lights: [0, 0, 0, 0, 0, 0], inside: 0, white: 0, mx: 0, my: 0, drift: 1 };
  const groups = {                                     // which lights switch on together, in order
    0: glowMats.filter(m => m.userData.k === 3),                     // the entrance
    1: [inGF], 2: glowMats.filter(m => m.userData.k === 2.2),        // living room, then its lamps
    3: [inUF], 4: glowMats.filter(m => m.userData.k === 2.4),        // upstairs, then the path
    5: glowMats.filter(m => m.userData.k === 0.8),                   // the door handle, in orange
  };
  const tmp = new THREE.Color();
  function apply() {
    const n = S.night;
    scene.background.copy(DAY).lerp(NIGHT, n);
    scene.fog.color.copy(scene.background);
    hemi.intensity = 2.4 - 2.2 * n;
    hemi.color.set('#ffffff').lerp(tmp.set('#a3a6ad'), n);
    hemi.groundColor.set('#cfc9bf').lerp(tmp.set('#141414'), n);
    sun.intensity = 2.7 * (1 - n) + 0.05;
    lineMat.color.copy(INK).lerp(CHALK, n); lineMat.opacity = 0.5 - 0.22 * n;
    M.glass.opacity = 0.62 - 0.3 * n;
    bloom.strength = 0.95 * n;
    Object.entries(groups).forEach(([g, mats]) => mats.forEach(m => {
      const on = S.lights[g], room = m === inGF || m === inUF;
      m.emissiveIntensity = on * m.userData.k * (room ? 0.8 : 1) + (room ? S.inside * 3 : 0);
      if (room) m.emissive.copy(WARM).lerp(WHITE, S.inside);
    }));
    spills.forEach((s, i) => { s.intensity = 22 * S.lights[[1, 0, 3][i]]; });
  }

  let raf = 0, t0 = performance.now(), alive = true;
  function frame(now) {
    if (!alive) return;
    const k = (now - t0) / 1000;
    // a slow breath of the camera and a little parallax with the pointer, so the still frame feels alive
    const b = S.drift;
    look.copy(cam.a);
    camera.position.copy(cam.p).add(new THREE.Vector3(Math.sin(k * 0.25) * 0.5 * b + S.mx * 1.2 * b, Math.sin(k * 0.33) * 0.15 * b - S.my * 0.5 * b, 0));
    camera.lookAt(look);
    camera.updateProjectionMatrix();
    apply();
    composer.render();
    if (!window.__HOUSE_TEST) raf = requestAnimationFrame(frame);
  }
  function resize() {
    renderer.setSize(innerWidth, innerHeight, false); composer.setSize(innerWidth, innerHeight);
    camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix();
  }
  addEventListener('resize', resize);
  addEventListener('pointermove', e => { S.mx = (e.clientX / innerWidth - 0.5); S.my = (e.clientY / innerHeight - 0.5); }, { passive: true });

  resize(); apply(); composer.render();
  window.__houseStarted = true;
  raf = requestAnimationFrame(frame);

  /* ── the film ── */
  const ui = root.querySelector('.h-ui');
  const letters = root.querySelectorAll('.h-name i');
  const film = gsap.timeline();
  gsap.set(canvas, { autoAlpha: 0 });
  film.to(canvas, { autoAlpha: 1, duration: 0.4 }, 0)
    // 1. the house arrives from the right and settles
    .to(cam.p, { x: CAM.x, y: CAM.y, z: CAM.z, duration: 3.8, ease: 'expo.out' }, 0.1)
    .to(cam.a, { x: AIM.x, y: AIM.y, z: AIM.z, duration: 3.8, ease: 'expo.out' }, 0.1)
    // 2. evening falls
    .to(S, { night: 1, duration: 1.6, ease: 'power2.inOut' }, 3.1)
    // 3. the lights come on, room by room; the living room flickers once like a real lamp
    .to(S.lights, { 0: 1, duration: 0.5, ease: 'power2.out' }, 3.9)
    .to(S.lights, { 1: 0.6, duration: 0.08 }, 4.25).to(S.lights, { 1: 0.15, duration: 0.07 }, 4.33).to(S.lights, { 1: 1, duration: 0.5, ease: 'power2.out' }, 4.42)
    .to(S.lights, { 2: 1, duration: 0.6 }, 4.7)
    .to(S.lights, { 3: 1, duration: 0.7, ease: 'power2.out' }, 4.95)
    .to(S.lights, { 4: 1, duration: 0.9 }, 5.2)
    .to(S.lights, { 5: 1, duration: 0.6 }, 5.6)
    // 4. the words
    .fromTo(root.querySelector('.h-top'), { autoAlpha: 0, y: -10 }, { autoAlpha: 1, y: 0, duration: 0.9, ease: 'power2.out' }, 5.4)
    .set(root.querySelector('.h-name'), { autoAlpha: 1 }, 5.45)
    .fromTo(letters, { yPercent: 110 }, { yPercent: 0, duration: 1.2, stagger: 0.025, ease: 'expo.out' }, 5.5)
    .fromTo(root.querySelector('.h-line'), { autoAlpha: 0, y: 16 }, { autoAlpha: 1, y: 0, duration: 1, ease: 'power2.out' }, 6.0)
    .fromTo(root.querySelector('.h-enter'), { autoAlpha: 0, y: 16 }, { autoAlpha: 1, y: 0, duration: 1, ease: 'power2.out' }, 6.3)
    .add(() => { ready = true; }, 6.4);

  /* ── walking in: up the path, the door opens, through it into the light, and the site is there ── */
  let ready = false, going = false;
  function enter() {
    if (going) return; going = true;
    film.progress(1);                                              // if someone is in a hurry, finish the evening first
    ready = true;
    gsap.to(S, { drift: 0, duration: 0.6 });
    gsap.to(ui, { autoAlpha: 0, duration: 0.5, ease: 'power2.in' });
    const n = doorNormal, d = doorWorld;
    const P = new THREE.CatmullRomCurve3([
      cam.p.clone(),
      d.clone().addScaledVector(n, 9).add(new THREE.Vector3(1.2, 0.6, 0)),
      d.clone().addScaledVector(n, 2.2).setY(1.65),
      d.clone().addScaledVector(n, -3.5).setY(1.6),
    ], false, 'centripetal');
    const T = new THREE.CatmullRomCurve3([
      cam.a.clone(), d.clone().setY(1.5), d.clone().addScaledVector(n, -2).setY(1.55), d.clone().addScaledVector(n, -12).setY(1.55),
    ], false, 'centripetal');
    const w = root.querySelector('.h-white');
    const go = { u: 0 };
    gsap.timeline({ onComplete: finish })
      .to(go, { u: 1, duration: 3.6, ease: 'power2.inOut', onUpdate() { P.getPoint(go.u, cam.p); T.getPoint(go.u, cam.a); camera.fov = (mobile ? 42 : 30) + 22 * Math.pow(go.u, 3); } }, 0)
      .to(doorPivot.rotation, { y: 1.75, duration: 1.4, ease: 'power3.inOut' }, 0.7)
      .to(S, { inside: 1, duration: 1.0, ease: 'power2.in' }, 1.5)
      .to(w, { autoAlpha: 1, duration: 0.75, ease: 'power1.in' }, 2.55);
  }
  function finish() {
    window.__siteIn && window.__siteIn();
    gsap.to(root, { autoAlpha: 0, duration: 0.6, delay: 0.2, onComplete: cleanup });
  }
  function skip() {
    if (going) return; going = true;
    gsap.to(root, { autoAlpha: 0, duration: 0.6, onComplete: cleanup });
    window.__siteIn && window.__siteIn();
  }
  function cleanup() {
    alive = false; cancelAnimationFrame(raf);
    removeEventListener('wheel', onWheel); removeEventListener('keydown', onKey); removeEventListener('resize', resize);
    composer.dispose(); renderer.dispose(); renderer.forceContextLoss();
    root.remove();
  }
  const onWheel = e => { if (Math.abs(e.deltaY) > 4) enter(); };
  const onKey = e => { if (['Enter', ' ', 'ArrowDown', 'PageDown'].includes(e.key)) { e.preventDefault(); enter(); } if (e.key === 'Escape') skip(); };
  addEventListener('wheel', onWheel, { passive: true });
  addEventListener('keydown', onKey);
  let ty = null;
  root.addEventListener('touchstart', e => { ty = e.touches[0].clientY; }, { passive: true });
  root.addEventListener('touchmove', e => { if (ty !== null && ty - e.touches[0].clientY > 30) enter(); }, { passive: true });
  root.querySelector('.h-enter').addEventListener('click', enter);
  canvas.addEventListener('click', enter);
  root.querySelector('.h-skip').addEventListener('click', skip);
  window.__houseDebug = { S, film, enter, cam, camera, draw: () => frame(performance.now()) };
}
