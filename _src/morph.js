// Moteur commun : un nuage de particules fixé derrière la page, qui prend une forme différente selon la section à l'écran.
// <canvas data-morph data-shapes="carton,camion,maison" data-theme="dark|light" data-a="#..." data-b="#..." data-bg="#...">
// Sections : data-shape="i" (index dans data-shapes), data-side="r|l|c", data-dim="0..1",
// ou data-seq="i,j,k" : la forme avance avec la progression du scroll dans l'élément (récit épinglé).
import {
  WebGLRenderer, Scene, PerspectiveCamera, Color, BufferGeometry, BufferAttribute, Points, ShaderMaterial,
  AdditiveBlending, NormalBlending, Vector3, SRGBColorSpace,
} from 'three';
import { LIB, TINT } from './shapes.js';

const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const R = Math.random;

export function mount(canvas) {
  const names = (canvas.dataset.shapes || 'ring,scatter,phone,bars,star,globe').split(',').map((s) => s.trim()).filter((s) => LIB[s]).slice(0, 8);
  const K = names.length;
  const light = canvas.dataset.theme === 'light';
  const small = innerWidth < 760;
  const N = small ? (light ? 7000 : 9000) : (light ? 14000 : 18000);
  let renderer;
  try { renderer = new WebGLRenderer({ canvas, antialias: false, alpha: false, powerPreference: 'high-performance' }); }
  catch (e) { canvas.classList.add('gl-off'); return; }
  const bg = new Color(canvas.dataset.bg || '#0C100D');
  renderer.setClearColor(bg, 1);
  renderer.outputColorSpace = SRGBColorSpace;
  const scene = new Scene();
  const camera = new PerspectiveCamera(40, 1, 0.1, 100);
  camera.position.set(0, 0, 10);

  const geo = new BufferGeometry();
  geo.setAttribute('position', new BufferAttribute(new Float32Array(N * 3), 3));
  const stream = new Float32Array(N);
  names.forEach((name, k) => {
    const arr = []; LIB[name](N, arr, { stream: k === 0 && name === 'ring' ? stream : null });
    const a = new Float32Array(N * 3); a.set(arr.slice(0, N * 3));
    if (k > 0) for (let i = N - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); for (let c = 0; c < 3; c++) { const t = a[i * 3 + c]; a[i * 3 + c] = a[j * 3 + c]; a[j * 3 + c] = t; } }
    geo.setAttribute('p' + k, new BufferAttribute(a, 3));
  });
  geo.setAttribute('aStream', new BufferAttribute(stream, 1));
  const seed = new Float32Array(N * 4); for (let i = 0; i < seed.length; i++) seed[i] = R();
  geo.setAttribute('seed', new BufferAttribute(seed, 4));

  const dpr = Math.min(devicePixelRatio, small ? 1.5 : 1.6);
  const attrs = names.map((_, k) => 'p' + k).join(', ');
  const sum = names.map((_, k) => (k === 0 ? 'q0' : 'p' + k) + '*uW[' + k + ']').join(' + ');
  const mat = new ShaderMaterial({
    transparent: true, depthWrite: false, blending: light ? NormalBlending : AdditiveBlending,
    uniforms: {
      uTime: { value: 0 }, uW: { value: new Array(K).fill(0) }, uLime: { value: 0.8 }, uDim: { value: 1 }, uScatter: { value: 0 },
      uIntro: { value: REDUCE ? 0 : 1 }, uVel: { value: 0 }, uMorph: { value: 0 },
      uSize: { value: (small ? 46 : 40) * dpr * (light ? 0.8 : 1) }, uMouse: { value: new Vector3(99, 99, 0) },
      uA: { value: new Color(canvas.dataset.a || '#E8EBE1') }, uB: { value: new Color(canvas.dataset.b || '#C8F53A') },
    },
    vertexShader: `
      uniform float uTime, uW[${K}], uSize, uLime, uIntro, uVel, uMorph; uniform vec3 uMouse;
      attribute vec3 ${attrs}; attribute vec4 seed; attribute float aStream;
      varying float vLime; varying float vA;
      void main(){
        vec3 q0 = p0;
        if (aStream > 0.5) {
          float t = fract(seed.x + uTime*(0.05 + seed.w*0.05));
          float ang = seed.y*6.2831853 + (1.0-t)*2.0*(seed.z-0.5);
          float r = mix(5.0 + seed.z*6.0, 0.15 + seed.w*1.7, smoothstep(0.0, 0.72, t));
          q0 = vec3(cos(ang)*r, sin(ang)*r, mix(-14.0, 4.0, t));
        }
        vec3 p = ${sum};
        vec3 wob = vec3(sin(uTime*0.9 + seed.x*40.0), cos(uTime*0.8 + seed.y*40.0), sin(uTime*0.7 + seed.z*40.0));
        p += wob*(0.04 + uVel*0.5) + (seed.xyz - 0.5)*uMorph*3.2;
        vec3 far = vec3((seed.x-0.5)*22.0, (seed.y-0.5)*13.0, (seed.z-0.5)*12.0 - 3.0);
        float e = uIntro * (0.6 + 0.4*seed.w);
        p = mix(p, far, e*e*(3.0-2.0*e));
        vec4 world = modelMatrix*vec4(p,1.0);
        vec2 d = world.xy - uMouse.xy; float dl = length(d);
        world.xy += normalize(d + 1e-4) * smoothstep(1.4, 0.0, dl) * 0.55;
        vec4 mv = viewMatrix*world;
        gl_Position = projectionMatrix*mv;
        float s = uSize*(0.45 + seed.y*0.75) / -mv.z;
        gl_PointSize = clamp(s, 0.0, 14.0);
        vLime = clamp(uLime + (seed.z - 0.5)*0.5, 0.0, 1.0);
        vA = 0.75 + 0.5*seed.w;
        if (aStream > 0.5) { float f = fract(seed.x + uTime*(0.05 + seed.w*0.05)); vA *= mix(1.0, smoothstep(0.0, 0.2, f)*(1.0 - smoothstep(0.85, 1.0, f)), uW[0]); }
      }`,
    fragmentShader: light ? `
      uniform vec3 uA, uB; uniform float uDim; varying float vLime; varying float vA;
      void main(){
        float d = length(gl_PointCoord - 0.5);
        float a = (smoothstep(0.3, 0.05, d) + smoothstep(0.5, 0.0, d)*0.25) * vA * uDim * 0.85;
        if (a < 0.01) discard;
        gl_FragColor = vec4(mix(uA, uB, vLime), a);
      }` : `
      uniform vec3 uA, uB; uniform float uDim, uScatter; varying float vLime; varying float vA;
      void main(){
        float d = length(gl_PointCoord - 0.5);
        float a = (smoothstep(0.22, 0.0, d) + smoothstep(0.5, 0.0, d)*0.5) * vA * uDim * (1.0 - 0.55*uScatter);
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

  const tint = names.map((n) => TINT[n] ?? 0.6);
  const scatterK = names.indexOf('scatter');
  const secs = [...document.querySelectorAll('[data-shape],[data-seq]')];
  const target = new Array(K).fill(0), cur = new Array(K).fill(0); cur[0] = 1;
  const mobY = +(canvas.dataset.mobileY ?? 1.55), mobS = +(canvas.dataset.mobileScale ?? 0.68), sideX = +(canvas.dataset.side ?? 3.3);
  let tx = 0, cx = 0, tDim = 1, cDim = 1;
  const ox = +(canvas.dataset.ox || 0), oy = +(canvas.dataset.oy || 0), os = +(canvas.dataset.os || 1);
  const read = () => {
    target.fill(0); let sx = 0, sd = 0, tot = 0;
    const vh = innerHeight, mid = vh * (small ? 0.62 : 0.5);
    for (const s of secs) {
      const r = s.getBoundingClientRect();
      if (r.bottom < -vh * 0.3 || r.top > vh * 1.3) continue;
      const top = Math.max(r.top, mid - vh * 0.35), bot = Math.min(r.bottom, mid + vh * 0.35);
      const w = Math.max(0, bot - top) / (vh * 0.7);
      if (w <= 0) continue;
      if (s.dataset.seq) {
        const seq = s.dataset.seq.split(',').map(Number), p = Math.min(0.999, Math.max(0, -r.top / Math.max(1, r.height - vh)));
        const f = p * seq.length, i = Math.floor(f), fr = f - i, blend = Math.min(1, Math.max(0, (fr - 0.86) / 0.14));
        target[seq[i]] += w * (1 - blend); if (seq[i + 1] !== undefined) target[seq[i + 1]] += w * blend; else target[seq[i]] += w * blend;
      } else target[+s.dataset.shape] += w;
      tot += w;
      const side = s.dataset.side || 'c';
      sx += w * (small ? 0 : side === 'r' ? sideX : side === 'l' ? -sideX : 0);
      sd += w * (s.dataset.dim && !(small && 'stage' in s.dataset) ? +s.dataset.dim : 1);
    }
    if (tot > 0) { for (let k = 0; k < K; k++) target[k] /= tot; tx = sx / tot; tDim = sd / tot; }
    else if (!secs.length) { target[0] = 1; }
  };

  const mouse = new Vector3(99, 99, 0), mTarget = new Vector3(99, 99, 0);
  if (!small) addEventListener('pointermove', (e) => {
    const v = new Vector3(e.clientX / innerWidth * 2 - 1, -(e.clientY / innerHeight) * 2 + 1, 0.5).unproject(camera);
    const dir = v.sub(camera.position).normalize(); const dd = -camera.position.z / dir.z;
    mTarget.copy(camera.position).add(dir.multiplyScalar(dd));
  }, { passive: true });

  let lastY = scrollY, vel = 0, spin = 0;
  let t = 0, last = performance.now(), running = false, intro = REDUCE ? 0 : 1;
  const frame = (now) => {
    if (document.hidden) { running = false; return; }
    const dt = Math.min(0.05, (now - last) / 1000); last = now; t += dt;
    read();
    const dy = scrollY - lastY; lastY = scrollY;
    vel += (Math.min(1, Math.abs(dy) / 60) - vel) * Math.min(1, dt * 4);
    spin += dy * 0.0011;
    intro = Math.max(0, intro - dt / 1.9);
    const k = REDUCE ? 1 : Math.min(1, dt * 2.2);
    let lime = 0, top = 0;
    for (let i = 0; i < K; i++) { cur[i] += (target[i] - cur[i]) * k; lime += cur[i] * tint[i]; top = Math.max(top, cur[i]); }
    cx += (tx - cx) * k; cDim += (tDim - cDim) * k;
    mouse.lerp(mTarget, Math.min(1, dt * 6));
    const u = mat.uniforms;
    u.uTime.value = t; u.uW.value = cur; u.uScatter.value = scatterK >= 0 ? cur[scatterK] : 0; u.uLime.value = lime; u.uDim.value = cDim; u.uMouse.value.copy(mouse);
    u.uIntro.value = intro; u.uVel.value = REDUCE ? 0 : vel; u.uMorph.value = REDUCE ? 0 : Math.pow(Math.max(0, 1 - top), 1.2) * (scatterK >= 0 ? 1 - cur[scatterK] : 1);
    pts.position.x = cx + ox;
    pts.position.y = (small ? mobY : 0) + oy;
    pts.scale.setScalar((small ? mobS : 1) * os);
    pts.rotation.y = Math.sin(t * 0.2) * 0.3 + (REDUCE ? 0 : Math.sin(spin) * 0.45);
    pts.rotation.x = Math.sin(t * 0.15) * 0.1;
    renderer.render(scene, camera);
    if (!REDUCE) requestAnimationFrame(frame); else running = false;
  };
  const start = () => { if (running) return; running = true; last = performance.now(); requestAnimationFrame(frame); };
  document.addEventListener('visibilitychange', () => { if (!document.hidden) start(); });
  if (REDUCE) addEventListener('scroll', () => requestAnimationFrame(frame), { passive: true });
  start();
  canvas.classList.add('gl-on');
}
