// Vitrine : un seul nuage de particules, fixé derrière la page, qui change de forme selon la section.
// Sections : data-shape (0 anneau, 1 dispersion, 2 téléphone, 3 graphique, 4 étoile, 5 globe),
// data-side (r | l | c), data-dim (0 à 1 : visibilité des particules).
import {
  WebGLRenderer, Scene, PerspectiveCamera, Color, BufferGeometry, BufferAttribute, Points, ShaderMaterial,
  AdditiveBlending, Vector2, Vector3, MathUtils, SRGBColorSpace,
} from 'three';

const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const R = Math.random;
const SHAPES = 6;
const LIME = [0.85, 0.08, 0.95, 1, 1, 0.65]; // part de couleur vive par forme

// ---------- Formes ----------
function ring(n, out, stream) {
  for (let i = 0; i < n; i++) {
    const a = R() * Math.PI * 2, b = R() * Math.PI * 2;
    const isStream = R() < 0.32; stream[i] = isStream ? 1 : 0;
    const Rr = 2.05, r = 0.16 * Math.sqrt(R());
    out.push((Rr + r * Math.cos(b)) * Math.cos(a), (Rr + r * Math.cos(b)) * Math.sin(a), r * Math.sin(b));
  }
}
function scatter(n, out) {
  for (let i = 0; i < n; i++) out.push((R() * 2 - 1) * 10, (R() * 2 - 1) * 6, -7 + R() * 9);
}
function rrectEdge(w, h, rad) {
  // point au hasard sur le contour d'un rectangle arrondi centré
  const per = 2 * (w + h); let t = R() * per, x, y;
  if (t < w) { x = -w / 2 + t; y = h / 2; } else if ((t -= w) < h) { x = w / 2; y = h / 2 - t; }
  else if ((t -= h) < w) { x = w / 2 - t; y = -h / 2; } else { t -= w; x = -w / 2; y = -h / 2 + t; }
  const cx = Math.sign(x) * (w / 2 - rad), cy = Math.sign(y) * (h / 2 - rad);
  if (Math.abs(x) > w / 2 - rad && Math.abs(y) > h / 2 - rad) {
    const dx = x - cx, dy = y - cy, l = Math.hypot(dx, dy) || 1; x = cx + dx / l * rad; y = cy + dy / l * rad;
  }
  return [x, y];
}
function phone(n, out) {
  const W = 2.2, H = 4.4;
  const blocks = [ // zones de l'écran : [x, y, w, h, poids]
    [0, 1.72, 1.8, 0.18, 1], [-0.25, 1.1, 1.3, 0.5, 2], [0, 0.42, 1.8, 0.14, 1], [-0.35, -0.05, 1.1, 0.34, 2.2],
    [0, -0.7, 1.8, 0.42, 1.5], [0, -1.3, 1.8, 0.42, 1.5], [-0.42, -1.92, 0.9, 0.3, 2.2], [0.5, -1.92, 0.75, 0.3, 1.2]];
  const tw = blocks.reduce((s, b) => s + b[4], 0);
  for (let i = 0; i < n; i++) {
    if (i < n * 0.42) { const [x, y] = rrectEdge(W, H, 0.38); out.push(x + (R() - 0.5) * 0.04, y + (R() - 0.5) * 0.04, (R() - 0.5) * 0.22); continue; }
    let pick = R() * tw, b = blocks[0];
    for (const bb of blocks) { if (pick < bb[4]) { b = bb; break; } pick -= bb[4]; }
    out.push(b[0] + (R() - 0.5) * b[2], b[1] + (R() - 0.5) * b[3], (R() - 0.5) * 0.06);
  }
}
function bars(n, out) {
  const hs = [0.7, 1.05, 1.4, 1.95, 2.55, 3.4], w = 0.52, gap = 0.2, total = hs.length * w + (hs.length - 1) * gap;
  for (let i = 0; i < n; i++) {
    if (R() < 0.08) { out.push((R() - 0.5) * (total + 0.6), -1.9, (R() - 0.5) * 0.5); continue; }
    const k = Math.floor(R() * hs.length), h = hs[k] * (0.9 + R() * 0.1);
    const x0 = -total / 2 + k * (w + gap) + w / 2;
    out.push(x0 + (R() - 0.5) * w, -1.9 + R() * h, (R() - 0.5) * w);
  }
}
function star(n, out) {
  const pts = []; for (let k = 0; k < 10; k++) { const r = k % 2 ? 1.05 : 2.5, a = Math.PI / 2 + k * Math.PI / 5; pts.push([Math.cos(a) * r, Math.sin(a) * r]); }
  const inside = (x, y) => { let c = false; for (let i = 0, j = 9; i < 10; j = i++) { const [xi, yi] = pts[i], [xj, yj] = pts[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; };
  for (let i = 0; i < n; i++) {
    if (R() < 0.35) { const k = Math.floor(R() * 10), [a, b] = [pts[k], pts[(k + 1) % 10]], t = R(); out.push(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, (R() - 0.5) * 0.4); continue; }
    let x, y; do { x = (R() * 2 - 1) * 2.5; y = (R() * 2 - 1) * 2.5; } while (!inside(x, y));
    out.push(x, y, (R() - 0.5) * 0.4);
  }
}
function globe(n, out) {
  const g = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < n; i++) {
    const y = 1 - (i / (n - 1)) * 2, r = Math.sqrt(1 - y * y), th = g * i, R0 = 2.3 + (R() < 0.12 ? R() * 0.35 : 0);
    out.push(Math.cos(th) * r * R0, y * R0, Math.sin(th) * r * R0);
  }
}

function mount(canvas) {
  const small = innerWidth < 760;
  const N = small ? 9000 : 18000;
  let renderer;
  try { renderer = new WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' }); }
  catch (e) { canvas.classList.add('gl-off'); return; }
  const bg = new Color('#0C100D');
  renderer.setClearColor(bg, 1);
  renderer.outputColorSpace = SRGBColorSpace;
  const scene = new Scene();
  const camera = new PerspectiveCamera(40, 1, 0.1, 100);
  camera.position.set(0, 0, 10);

  // géométrie : une position par forme
  const geo = new BufferGeometry();
  geo.setAttribute('position', new BufferAttribute(new Float32Array(N * 3), 3));
  const stream = new Float32Array(N);
  const fns = [(o) => ring(N, o, stream), (o) => scatter(N, o), (o) => phone(N, o), (o) => bars(N, o), (o) => star(N, o), (o) => globe(N, o)];
  fns.forEach((f, k) => {
    const arr = []; f(arr);
    // mélange pour que chaque particule voyage loin entre deux formes
    const a = new Float32Array(arr);
    if (k > 0) for (let i = N - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); for (let c = 0; c < 3; c++) { const t = a[i * 3 + c]; a[i * 3 + c] = a[j * 3 + c]; a[j * 3 + c] = t; } }
    geo.setAttribute('p' + k, new BufferAttribute(a, 3));
  });
  geo.setAttribute('aStream', new BufferAttribute(stream, 1));
  const seed = new Float32Array(N * 4); for (let i = 0; i < seed.length; i++) seed[i] = R();
  geo.setAttribute('seed', new BufferAttribute(seed, 4));

  const dpr = Math.min(devicePixelRatio, small ? 1.5 : 1.6);
  const mat = new ShaderMaterial({
    transparent: true, depthWrite: false, blending: AdditiveBlending,
    uniforms: {
      uTime: { value: 0 }, uW: { value: new Array(SHAPES).fill(0) }, uLime: { value: 0.8 }, uDim: { value: 1 }, uScatter: { value: 0 },
      uSize: { value: (small ? 46 : 40) * dpr }, uMouse: { value: new Vector3(99, 99, 0) },
      uA: { value: new Color('#E8EBE1') }, uB: { value: new Color('#C8F53A') },
    },
    vertexShader: `
      uniform float uTime, uW[${SHAPES}], uSize, uLime; uniform vec3 uMouse;
      attribute vec3 p0, p1, p2, p3, p4, p5; attribute vec4 seed; attribute float aStream;
      varying float vLime; varying float vA;
      void main(){
        vec3 q0 = p0;
        if (aStream > 0.5) {
          float t = fract(seed.x + uTime*(0.05 + seed.w*0.05));
          float ang = seed.y*6.2831853 + (1.0-t)*2.0*(seed.z-0.5);
          float r = mix(5.0 + seed.z*6.0, 0.15 + seed.w*1.7, smoothstep(0.0, 0.72, t));
          float z = mix(-14.0, 4.0, t);
          q0 = vec3(cos(ang)*r, sin(ang)*r, z);
        }
        vec3 p = q0*uW[0] + p1*uW[1] + p2*uW[2] + p3*uW[3] + p4*uW[4] + p5*uW[5];
        p += 0.045*vec3(sin(uTime*0.9 + seed.x*40.0), cos(uTime*0.8 + seed.y*40.0), sin(uTime*0.7 + seed.z*40.0));
        p += uW[1]*0.35*vec3(sin(uTime*0.25 + seed.y*9.0), cos(uTime*0.22 + seed.x*9.0), 0.0);
        vec4 world = modelMatrix*vec4(p,1.0);
        vec2 d = world.xy - uMouse.xy; float dl = length(d);
        world.xy += normalize(d + 1e-4) * smoothstep(1.4, 0.0, dl) * 0.55;
        vec4 mv = viewMatrix*world;
        gl_Position = projectionMatrix*mv;
        float s = uSize*(0.45 + seed.y*0.75) / -mv.z;
        gl_PointSize = clamp(s, 0.0, 14.0);
        vLime = clamp(uLime + (seed.z - 0.5)*0.5, 0.0, 1.0);
        vA = 0.75 + 0.5*seed.w;
        if (aStream > 0.5) vA *= mix(1.0, smoothstep(0.0, 0.2, fract(seed.x + uTime*(0.05 + seed.w*0.05))) * (1.0 - smoothstep(0.85, 1.0, fract(seed.x + uTime*(0.05 + seed.w*0.05)))), uW[0]);
      }`,
    fragmentShader: `
      uniform vec3 uA, uB; uniform float uDim, uScatter; varying float vLime; varying float vA;
      void main(){
        float d = length(gl_PointCoord - 0.5);
        float core = smoothstep(0.22, 0.0, d); float halo = smoothstep(0.5, 0.0, d)*0.5;
        float a = (core + halo) * vA * uDim * (1.0 - 0.55*uScatter);
        vec3 c = mix(uA*0.7, uB*1.35, vLime);
        gl_FragColor = vec4(c*a, a);
      }`,
  });
  const pts = new Points(geo, mat); pts.frustumCulled = false; scene.add(pts);

  const resize = () => {
    const w = innerWidth, h = innerHeight;
    renderer.setPixelRatio(dpr); renderer.setSize(w, h, false);
    camera.aspect = w / h; camera.updateProjectionMatrix();
  };
  addEventListener('resize', resize); resize();

  // cibles venant des sections
  const secs = [...document.querySelectorAll('[data-shape]')];
  const target = new Array(SHAPES).fill(0), cur = new Array(SHAPES).fill(0); cur[0] = 1;
  let tx = 0, cx = 0, tDim = 1, cDim = 1;
  const read = () => {
    target.fill(0); let sx = 0, sd = 0, tot = 0;
    const vh = innerHeight, mid = vh * 0.5;
    for (const s of secs) {
      const r = s.getBoundingClientRect();
      if (r.bottom < -vh * 0.3 || r.top > vh * 1.3) continue;
      // poids : part de la section dans une fenêtre centrée sur l'écran
      const top = Math.max(r.top, mid - vh * 0.35), bot = Math.min(r.bottom, mid + vh * 0.35);
      const w = Math.max(0, bot - top) / (vh * 0.7);
      if (w <= 0) continue;
      target[+s.dataset.shape] += w; tot += w;
      const side = s.dataset.side || 'c';
      sx += w * (small ? 0 : side === 'r' ? 3.3 : side === 'l' ? -3.3 : 0);
      sd += w * (s.dataset.dim ? +s.dataset.dim : 1);
    }
    if (tot > 0) { for (let k = 0; k < SHAPES; k++) target[k] /= tot; tx = sx / tot; tDim = sd / tot; }
  };

  const mouse = new Vector3(99, 99, 0), mTarget = new Vector3(99, 99, 0);
  if (!small) addEventListener('pointermove', (e) => {
    const v = new Vector3(e.clientX / innerWidth * 2 - 1, -(e.clientY / innerHeight) * 2 + 1, 0.5).unproject(camera);
    const dir = v.sub(camera.position).normalize(); const d = -camera.position.z / dir.z;
    mTarget.copy(camera.position).add(dir.multiplyScalar(d));
  }, { passive: true });

  let t = 0, last = performance.now(), running = false;
  const frame = (now) => {
    if (document.hidden) { running = false; return; }
    const dt = Math.min(0.05, (now - last) / 1000); last = now; t += dt;
    read();
    const k = REDUCE ? 1 : Math.min(1, dt * 2.2);
    let lime = 0;
    for (let i = 0; i < SHAPES; i++) { cur[i] += (target[i] - cur[i]) * k; lime += cur[i] * LIME[i]; }
    cx += (tx - cx) * k; cDim += (tDim - cDim) * k;
    mouse.lerp(mTarget, Math.min(1, dt * 6));
    const u = mat.uniforms;
    u.uTime.value = t; u.uW.value = cur; u.uScatter.value = cur[1]; u.uLime.value = lime; u.uDim.value = cDim; u.uMouse.value.copy(mouse);
    pts.position.x = cx;
    pts.position.y = small ? 1.2 : 0;
    pts.scale.setScalar(small ? 0.72 : 1);
    pts.rotation.y = Math.sin(t * 0.2) * 0.35 + (cur[5] * t * 0.25);
    pts.rotation.x = Math.sin(t * 0.15) * 0.12;
    renderer.render(scene, camera);
    if (!REDUCE) requestAnimationFrame(frame); else running = false;
  };
  const start = () => { if (running) return; running = true; last = performance.now(); requestAnimationFrame(frame); };
  document.addEventListener('visibilitychange', () => { if (!document.hidden) start(); });
  if (REDUCE) addEventListener('scroll', () => requestAnimationFrame(frame), { passive: true });
  start();
  canvas.classList.add('gl-on');
}

const c = document.querySelector('canvas[data-story]');
if (c) mount(c);
