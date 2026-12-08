// Moteur 3D partagé : vitrine Ilian Web Express + sites clients.
// Usage : <canvas data-scene="flux|cartons|route|maisons" data-accent="#..." data-bg="#..." data-ink="#...">
import {
  WebGLRenderer, Scene, PerspectiveCamera, Color, Fog, BufferGeometry, BufferAttribute, Points,
  ShaderMaterial, AdditiveBlending, TorusGeometry, Mesh, MeshStandardMaterial, MeshBasicMaterial,
  AmbientLight, DirectionalLight, PointLight, BoxGeometry, EdgesGeometry, LineSegments,
  LineBasicMaterial, Group, PlaneGeometry, ConeGeometry, CylinderGeometry, CircleGeometry, Shape,
  ExtrudeGeometry, MathUtils, SRGBColorSpace, ACESFilmicToneMapping, DoubleSide,
} from 'three';

const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const rand = (a, b) => a + Math.random() * (b - a);

function lights(scene, accent, k = 1) {
  scene.add(new AmbientLight(0xffffff, 0.55 * k));
  const key = new DirectionalLight(0xffffff, 1.7 * k); key.position.set(4, 7, 6); scene.add(key);
  const rim = new DirectionalLight(accent, 1.1 * k); rim.position.set(-6, -2, -4); scene.add(rim);
}

// Place un groupe selon le format : à droite sur ordinateur, en haut sur téléphone.
function frame(group, ctx, desk, mob) {
  const wide = ctx.aspect > 1.05;
  const p = ctx.pos || (wide ? desk : mob);
  group.position.set(p[0], p[1], p[2] || 0);
  group.scale.setScalar(p[3] || 1);
}

const MOTIFS = {
  // Flux : des visiteurs (points gris) traversent un anneau (votre site) et en ressortent clients (couleur).
  flux(ctx) {
    const { scene, camera, accent, ink, small } = ctx;
    camera.position.set(0, 0, 9);
    lights(scene, accent);
    const g = new Group(); scene.add(g);

    const body = new Mesh(new TorusGeometry(1.42, 0.17, 48, 220),
      new MeshStandardMaterial({ color: ctx.bg.clone().offsetHSL(0, 0, 0.1), metalness: 0.85, roughness: 0.32 }));
    const edge = new Mesh(new TorusGeometry(1.42, 0.028, 16, 260), new MeshBasicMaterial({ color: accent }));
    edge.position.z = 0.17;
    const halo = new Mesh(new TorusGeometry(1.78, 0.008, 8, 260),
      new MeshBasicMaterial({ color: ink, transparent: true, opacity: 0.35 }));
    g.add(body, edge, halo);
    const glow = new PointLight(accent, 9, 7, 1.6); glow.position.z = 0.6; g.add(glow);

    const N = small ? 3600 : 7000;
    const geo = new BufferGeometry();
    geo.setAttribute('position', new BufferAttribute(new Float32Array(N * 3), 3));
    const s = new Float32Array(N * 4); for (let i = 0; i < s.length; i++) s[i] = Math.random();
    geo.setAttribute('seed', new BufferAttribute(s, 4));
    const mat = new ShaderMaterial({
      transparent: true, depthWrite: false, blending: AdditiveBlending,
      uniforms: { uTime: { value: 0 }, uPx: { value: 40 * Math.min(devicePixelRatio, 2) }, uMax: { value: 7 * Math.min(devicePixelRatio, 2) }, uA: { value: ink }, uB: { value: accent } },
      vertexShader: `
        uniform float uTime, uPx, uMax; attribute vec4 seed; varying float vMix; varying float vA;
        void main(){
          float t = fract(seed.x + uTime*(0.05 + seed.w*0.045));
          float a = seed.y*6.2831853, b = seed.z*6.2831853;
          vec3 s = vec3(cos(a)*(5.0+seed.z*11.0), sin(a)*(3.0+seed.w*8.0), -24.0 - seed.w*6.0);
          float r = 1.18*sqrt(seed.w);
          vec3 m = vec3(cos(b)*r, sin(b)*r, 0.0);
          vec3 e = vec3(m.xy*0.1, 4.2);
          float k = 0.74; vec3 p;
          if (t < k) {
            float u = pow(t/k, 1.7);
            float ang = (1.0-u)*2.2*(seed.y-0.5);
            vec3 q = mix(s, m, u);
            p = vec3(q.x*cos(ang)-q.y*sin(ang), q.x*sin(ang)+q.y*cos(ang), q.z);
          } else {
            p = mix(m, e, (t-k)/(1.0-k));
          }
          vMix = smoothstep(k-0.02, k+0.04, t);
          vA = smoothstep(0.0, 0.14, t) * (1.0 - smoothstep(0.84, 0.98, t));
          vec4 mv = modelViewMatrix*vec4(p,1.0);
          gl_PointSize = min(uMax, uPx*(0.35+seed.w*0.65)*(1.0+vMix*0.5) / -mv.z);
          gl_Position = projectionMatrix*mv;
        }`,
      fragmentShader: `
        uniform vec3 uA, uB; varying float vMix; varying float vA;
        void main(){
          float d = length(gl_PointCoord-0.5);
          float a = smoothstep(0.5, 0.05, d) * vA;
          vec3 c = mix(uA*0.55, uB*1.25, vMix);
          gl_FragColor = vec4(c*a, a);
        }`,
    });
    const pts = new Points(geo, mat); pts.frustumCulled = false; g.add(pts);

    return (t, dt, p, scroll) => {
      frame(g, ctx, [2.9, 0.2, 0, 1.05], [0.15, 1.85, 0, 0.6]);
      mat.uniforms.uTime.value = t * (1 + scroll * 1.5);
      g.rotation.y = -0.38 + p.x * 0.22;
      g.rotation.x = 0.08 - p.y * 0.14;
      edge.rotation.z = t * 0.4;
      halo.rotation.z = -t * 0.15;
      camera.position.z = 9 - scroll * 2.2;
      camera.position.x = p.x * 0.25;
      camera.lookAt(0, 0, 0);
    };
  },

  // Cartons : des cartons de déménagement qui flottent et s'éloignent au scroll.
  cartons(ctx) {
    const { scene, camera, accent, small } = ctx;
    camera.position.set(0, 0, 11);
    lights(scene, accent, 1.05);
    const g = new Group(); scene.add(g);
    const cardboard = new Color('#B98A5E').lerp(accent, 0.12);
    const mat = new MeshStandardMaterial({ color: cardboard, roughness: 0.88 });
    const tape = new MeshStandardMaterial({ color: accent, roughness: 0.45, metalness: 0.05 });
    const lineMat = new LineBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.18 });
    const boxes = [];
    const n = small ? 10 : 15;
    for (let i = 0; i < n; i++) {
      const w = rand(1.1, 1.9), h = rand(0.8, 1.35), d = rand(0.9, 1.5);
      const b = new Group();
      const geo = new BoxGeometry(w, h, d);
      b.add(new Mesh(geo, mat), new LineSegments(new EdgesGeometry(geo), lineMat));
      const strip = new Mesh(new BoxGeometry(w + 0.012, 0.012, d * 0.2), tape); strip.position.y = h / 2 + 0.001; b.add(strip);
      const strip2 = new Mesh(new BoxGeometry(0.012, h * 0.55, d * 0.2), tape); strip2.position.set(w / 2 + 0.001, h * 0.22, 0); b.add(strip2);
      const ang = i * 0.95, rad = rand(2.2, 3.8);
      b.userData = { base: [Math.cos(ang) * rad, (i - n / 2) * 0.62, Math.sin(ang) * rad - 1.5], sp: [rand(-0.25, 0.25), rand(-0.3, 0.3)], ph: rand(0, 6) };
      b.rotation.set(rand(0, 6), rand(0, 6), rand(0, 6));
      g.add(b); boxes.push(b);
    }
    return (t, dt, p, scroll) => {
      frame(g, ctx, [3.1, 0, 0, 1], [0, 2.4, 0, 0.5]);
      for (const b of boxes) {
        const u = b.userData;
        b.position.set(u.base[0], u.base[1] + Math.sin(t * 0.7 + u.ph) * 0.18 + scroll * 3, u.base[2]);
        b.rotation.x += u.sp[0] * dt; b.rotation.y += u.sp[1] * dt;
      }
      g.rotation.y = t * 0.06 + p.x * 0.35;
      g.rotation.x = p.y * 0.12;
    };
  },

  // Route : une route qui défile vers l'horizon, des plots qui passent.
  route(ctx) {
    const { scene, camera, accent, ink, bg } = ctx;
    scene.fog.near = 12; scene.fog.far = 70;
    camera.position.set(0, 1.5, 6);
    lights(scene, accent, 0.9);
    const curve = (z) => Math.sin(z * 0.045) * 3.2 * MathUtils.smoothstep(-z, 4, 50);
    const road = new Mesh(new PlaneGeometry(5, 90, 1, 260), new ShaderMaterial({
      uniforms: { uT: { value: 0 }, uBg: { value: bg }, uInk: { value: ink }, uAcc: { value: accent } },
      vertexShader: `
        varying vec2 vUv; varying float vZ;
        void main(){
          vUv = uv; vec3 p = position;
          float z = -(p.y + 45.0) + 6.0;
          p.x += sin(z*0.045)*3.2*smoothstep(4.0, 50.0, -z);
          vZ = -z;
          gl_Position = projectionMatrix*modelViewMatrix*vec4(p,1.0);
        }`,
      fragmentShader: `
        uniform float uT; uniform vec3 uBg, uInk, uAcc; varying vec2 vUv; varying float vZ;
        void main(){
          vec3 c = uBg*1.9 + 0.035;
          float edge = step(vUv.x, 0.035) + step(0.965, vUv.x);
          float dash = step(abs(vUv.x-0.5), 0.012) * step(0.45, fract(vUv.y*36.0 - uT*0.9));
          c = mix(c, uInk*0.9, clamp(edge,0.0,1.0));
          c = mix(c, uAcc, dash);
          float f = smoothstep(10.0, 72.0, vZ);
          gl_FragColor = vec4(mix(c, uBg, f), 1.0);
        }`,
    }));
    road.rotation.x = -Math.PI / 2; road.position.set(0, 0, -39); scene.add(road);
    const ground = new Mesh(new PlaneGeometry(400, 400), new MeshStandardMaterial({ color: bg.clone().offsetHSL(0, 0, 0.03), roughness: 1 }));
    ground.rotation.x = -Math.PI / 2; ground.position.y = -0.02; scene.add(ground);
    const sun = new Mesh(new CircleGeometry(6, 64), new MeshBasicMaterial({ color: accent, fog: false, transparent: true, opacity: 0.85 }));
    sun.position.set(0, 1.2, -78); scene.add(sun);
    const coneMat = new MeshStandardMaterial({ color: accent, roughness: 0.5 });
    const bandMat = new MeshStandardMaterial({ color: 0xffffff, roughness: 0.4 });
    const cones = [];
    for (let i = 0; i < 12; i++) {
      const c = new Group();
      c.add(new Mesh(new ConeGeometry(0.2, 0.62, 28), coneMat));
      const band = new Mesh(new CylinderGeometry(0.115, 0.14, 0.09, 28), bandMat); band.position.y = 0.02; c.add(band);
      c.userData = { z: -i * 5.5, side: i % 2 ? 1 : -1 };
      scene.add(c); cones.push(c);
    }
    return (t, dt, p, scroll) => {
      const speed = 9 + scroll * 14;
      road.material.uniforms.uT.value = t * speed * 0.11;
      for (const c of cones) {
        c.userData.z += speed * dt; if (c.userData.z > 7) c.userData.z -= 66;
        const z = c.userData.z;
        c.position.set(curve(z) + c.userData.side * 2.95, 0.31, z);
      }
      camera.position.x = p.x * 0.7;
      camera.position.y = 1.5 - p.y * 0.25;
      camera.lookAt(p.x * 0.4, 0.9, -12);
    };
  },

  // Maisons : un quartier de petites maisons, les fenêtres s'allument (logements occupés, clients servis).
  maisons(ctx) {
    const { scene, camera, accent, ink, small } = ctx;
    camera.position.set(0, 4.2, 10.5);
    lights(scene, accent, 1.1);
    const g = new Group(); scene.add(g);
    const s = new Shape();
    s.moveTo(-0.5, 0); s.lineTo(0.5, 0); s.lineTo(0.5, 0.7); s.lineTo(0, 1.15); s.lineTo(-0.5, 0.7); s.lineTo(-0.5, 0);
    const geo = new ExtrudeGeometry(s, { depth: 0.9, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 2 });
    geo.translate(0, 0, -0.45);
    const wall = new MeshStandardMaterial({ color: ink.clone().lerp(ctx.bg, 0.45), roughness: 0.75 });
    const edges = new EdgesGeometry(geo, 20);
    const edgeMat = new LineBasicMaterial({ color: accent, transparent: true, opacity: 0.55 });
    const winGeo = new PlaneGeometry(0.26, 0.26);
    const houses = [];
    const cols = small ? 4 : 6, rows = 4;
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const h = new Group();
      h.add(new Mesh(geo, wall), new LineSegments(edges, edgeMat));
      const wm = new MeshBasicMaterial({ color: accent, transparent: true, opacity: 0.08, side: DoubleSide });
      const w1 = new Mesh(winGeo, wm); w1.position.set(-0.2, 0.38, 0.481);
      const w2 = new Mesh(winGeo, wm); w2.position.set(0.2, 0.38, 0.481);
      h.add(w1, w2);
      const sc = rand(0.75, 1.15); h.scale.set(sc, sc * rand(0.85, 1.3), sc);
      h.position.set((c - (cols - 1) / 2) * 1.75 + rand(-0.2, 0.2), 0, (r - (rows - 1) / 2) * 1.9 + rand(-0.2, 0.2));
      h.rotation.y = rand(-0.25, 0.25);
      h.userData = { wm, on: rand(0, 1), ph: rand(0, 6) };
      g.add(h); houses.push(h);
    }
    return (t, dt, p, scroll) => {
      frame(g, ctx, [2.6, -0.4, 0, 0.82], [0, 2.3, -1, 0.5]);
      for (const h of houses) {
        const u = h.userData;
        const lit = Math.sin(t * 0.5 + u.ph * 3.0) > 0.15 - u.on * 0.5;
        u.wm.opacity += ((lit ? 0.95 : 0.08) - u.wm.opacity) * Math.min(1, dt * 3);
        h.position.y = Math.sin(t * 0.8 + u.ph) * 0.05;
      }
      g.rotation.y = -0.5 + t * 0.035 + p.x * 0.3;
      g.rotation.x = 0.05 + p.y * 0.08 - scroll * 0.2;
      camera.lookAt(0, 0.5, 0);
    };
  },
};

function mount(canvas) {
  const accent = new Color(canvas.dataset.accent || '#C8F53A');
  const bg = new Color(canvas.dataset.bg || '#0C100D');
  const ink = new Color(canvas.dataset.ink || '#E8EBE1');
  let renderer;
  try {
    renderer = new WebGLRenderer({ canvas, antialias: devicePixelRatio < 2, powerPreference: 'high-performance' });
  } catch (e) { canvas.classList.add('gl-off'); return; }
  renderer.setClearColor(bg, 1);
  renderer.outputColorSpace = SRGBColorSpace;
  renderer.toneMapping = ACESFilmicToneMapping;
  const scene = new Scene(); scene.fog = new Fog(bg, 10, 34);
  const camera = new PerspectiveCamera(42, 1, 0.1, 120);
  const small = innerWidth < 700;
  const pos = canvas.dataset.pos ? canvas.dataset.pos.split(',').map(Number) : null;
  const ctx = { scene, camera, accent, bg, ink, small, renderer, aspect: 1, pos };
  const update = (MOTIFS[canvas.dataset.scene] || MOTIFS.flux)(ctx);
  const ptr = { x: 0, y: 0 }, cur = { x: 0, y: 0 };
  let scroll = 0, visible = true, running = false, last = 0, t = 1.5;
  const host = canvas.closest('[data-scene-host]') || canvas.parentElement;

  const draw = () => { update(t, 0, cur, scroll); renderer.render(scene, camera); };
  const resize = () => {
    const w = canvas.clientWidth || innerWidth, h = canvas.clientHeight || innerHeight;
    renderer.setPixelRatio(Math.min(devicePixelRatio, small ? 1.6 : 1.75));
    renderer.setSize(w, h, false);
    camera.aspect = ctx.aspect = w / h; camera.updateProjectionMatrix();
    if (!running) draw();
  };
  new ResizeObserver(resize).observe(canvas);

  addEventListener('pointermove', (e) => { ptr.x = e.clientX / innerWidth * 2 - 1; ptr.y = e.clientY / innerHeight * 2 - 1; }, { passive: true });
  addEventListener('deviceorientation', (e) => {
    if (e.gamma == null) return;
    ptr.x = MathUtils.clamp(e.gamma / 30, -1, 1); ptr.y = MathUtils.clamp((e.beta - 50) / 30, -1, 1);
  }, { passive: true });
  const onScroll = () => { const r = host.getBoundingClientRect(); scroll = MathUtils.clamp(-r.top / Math.max(1, r.height), 0, 1); };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const loop = (now) => {
    if (!visible || document.hidden) { running = false; return; }
    const dt = Math.min(0.05, (now - last) / 1000); last = now; t += dt;
    const k = Math.min(1, dt * 2.6);
    cur.x += (ptr.x - cur.x) * k; cur.y += (ptr.y - cur.y) * k;
    update(t, dt, cur, scroll);
    renderer.render(scene, camera);
    requestAnimationFrame(loop);
  };
  const start = () => { if (running || REDUCE) return; running = true; last = performance.now(); requestAnimationFrame(loop); };
  new IntersectionObserver(([en]) => { visible = en.isIntersecting; if (visible) start(); }).observe(canvas);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) start(); });
  resize();
  start();
  canvas.classList.add('gl-on');
}

document.querySelectorAll('canvas[data-scene]').forEach(mount);
