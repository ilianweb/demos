// Formes de particules. Chaque fonction remplit `out` avec n points (x, y, z) dans un cube d'environ 5 unités.
const R = Math.random;
const jit = (s) => (R() - 0.5) * s;

// ---------- outils ----------
function turn(out, from, ax, ay, az = 0) {
  const cx = Math.cos(ax), sx = Math.sin(ax), cy = Math.cos(ay), sy = Math.sin(ay), cz = Math.cos(az), sz = Math.sin(az);
  for (let i = from; i < out.length; i += 3) {
    let x = out[i], y = out[i + 1], z = out[i + 2], t;
    t = x * cz - y * sz; y = x * sz + y * cz; x = t;
    t = y * cx - z * sx; z = y * sx + z * cx; y = t;
    t = x * cy + z * sy; z = -x * sy + z * cy; x = t;
    out[i] = x; out[i + 1] = y; out[i + 2] = z;
  }
}
function boxEdge(c, w, h, d) {
  const e = Math.floor(R() * 12), t = R() - 0.5, a = e & 1 ? 0.5 : -0.5, b = e & 2 ? 0.5 : -0.5;
  if (e < 4) return [c[0] + t * w, c[1] + a * h, c[2] + b * d];
  if (e < 8) return [c[0] + a * w, c[1] + t * h, c[2] + b * d];
  return [c[0] + a * w, c[1] + b * h, c[2] + t * d];
}
function boxFace(c, w, h, d) {
  const A = [w * h, w * h, w * d, w * d, h * d, h * d], tot = A[0] * 2 + A[2] * 2 + A[4] * 2;
  let r = R() * tot, f = 0; while (r > A[f] && f < 5) { r -= A[f]; f++; }
  const u = R() - 0.5, v = R() - 0.5;
  switch (f) {
    case 0: return [c[0] + u * w, c[1] + v * h, c[2] + d / 2];
    case 1: return [c[0] + u * w, c[1] + v * h, c[2] - d / 2];
    case 2: return [c[0] + u * w, c[1] + h / 2, c[2] + v * d];
    case 3: return [c[0] + u * w, c[1] - h / 2, c[2] + v * d];
    case 4: return [c[0] + w / 2, c[1] + u * h, c[2] + v * d];
    default: return [c[0] - w / 2, c[1] + u * h, c[2] + v * d];
  }
}
const box = (c, w, h, d, edge = 0.45) => (R() < edge ? boxEdge(c, w, h, d) : boxFace(c, w, h, d));
function torus(c, Rr, r, plane = 'xy') {
  const a = R() * Math.PI * 2, b = R() * Math.PI * 2, rr = Rr + r * Math.cos(b), q = r * Math.sin(b);
  const u = rr * Math.cos(a), v = rr * Math.sin(a);
  return plane === 'xy' ? [c[0] + u, c[1] + v, c[2] + q] : plane === 'yz' ? [c[0] + q, c[1] + u, c[2] + v] : [c[0] + u, c[1] + q, c[2] + v];
}
function disc(c, r, plane = 'xy') {
  const a = R() * Math.PI * 2, s = r * Math.sqrt(R()), u = s * Math.cos(a), v = s * Math.sin(a);
  return plane === 'xy' ? [c[0] + u, c[1] + v, c[2]] : plane === 'yz' ? [c[0], c[1] + u, c[2] + v] : [c[0] + u, c[1], c[2] + v];
}
function seg(a, b, j = 0) { const t = R(); return [a[0] + (b[0] - a[0]) * t + jit(j), a[1] + (b[1] - a[1]) * t + jit(j), (a[2] || 0) + ((b[2] || 0) - (a[2] || 0)) * t + jit(j)]; }
function polyLen(p) { let L = 0; for (let i = 0; i < p.length; i++) { const a = p[i], b = p[(i + 1) % p.length]; L += Math.hypot(b[0] - a[0], b[1] - a[1]); } return L; }
function polyEdge(p) {
  let r = R() * polyLen(p);
  for (let i = 0; i < p.length; i++) {
    const a = p[i], b = p[(i + 1) % p.length], l = Math.hypot(b[0] - a[0], b[1] - a[1]);
    if (r <= l) { const t = r / l; return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; } r -= l;
  }
  return p[0];
}
function inside(p, x, y) { let c = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) { const [xi, yi] = p[i], [xj, yj] = p[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c; } return c; }
function polyFill(p) {
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const [x, y] of p) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
  for (let k = 0; k < 60; k++) { const x = x0 + R() * (x1 - x0), y = y0 + R() * (y1 - y0); if (inside(p, x, y)) return [x, y]; }
  return p[0];
}
// volume extrudé d'un profil 2D : contours avant/arrière, faces, tranche
function extruded(p, d, wE = 0.45, wF = 0.35) {
  const r = R(), z = (R() < 0.5 ? -0.5 : 0.5) * d;
  if (r < wE) { const [x, y] = polyEdge(p); return [x, y, z]; }
  if (r < wE + wF) { const [x, y] = polyFill(p); return [x, y, z]; }
  const [x, y] = polyEdge(p); return [x, y, (R() - 0.5) * d];
}
function rrectEdge(w, h, rad) {
  const per = 2 * (w + h); let t = R() * per, x, y;
  if (t < w) { x = -w / 2 + t; y = h / 2; } else if ((t -= w) < h) { x = w / 2; y = h / 2 - t; }
  else if ((t -= h) < w) { x = w / 2 - t; y = -h / 2; } else { t -= w; x = -w / 2; y = -h / 2 + t; }
  const cx = Math.sign(x) * (w / 2 - rad), cy = Math.sign(y) * (h / 2 - rad);
  if (Math.abs(x) > w / 2 - rad && Math.abs(y) > h / 2 - rad) { const dx = x - cx, dy = y - cy, l = Math.hypot(dx, dy) || 1; x = cx + dx / l * rad; y = cy + dy / l * rad; }
  return [x, y];
}
function blocks(list) { // [x, y, w, h, poids] -> point dans un des blocs
  const tw = list.reduce((s, b) => s + b[4], 0); let pick = R() * tw, b = list[0];
  for (const bb of list) { if (pick < bb[4]) { b = bb; break; } pick -= bb[4]; }
  return [b[0] + (R() - 0.5) * b[2], b[1] + (R() - 0.5) * b[3]];
}
const push = (out, p, j = 0) => out.push(p[0] + jit(j), p[1] + jit(j), p[2] + jit(j));

// ---------- formes de la vitrine ----------
export function ring(n, out, ctx) {
  for (let i = 0; i < n; i++) {
    const a = R() * Math.PI * 2, b = R() * Math.PI * 2;
    if (ctx && ctx.stream) ctx.stream[i] = R() < 0.32 ? 1 : 0;
    const Rr = 2.05, r = 0.16 * Math.sqrt(R());
    out.push((Rr + r * Math.cos(b)) * Math.cos(a), (Rr + r * Math.cos(b)) * Math.sin(a), r * Math.sin(b));
  }
}
export function scatter(n, out) { for (let i = 0; i < n; i++) out.push((R() * 2 - 1) * 10, (R() * 2 - 1) * 6, -7 + R() * 9); }
export function phone(n, out) {
  const W = 2.2, H = 4.4, bl = [[0, 1.72, 1.8, 0.18, 1], [-0.25, 1.1, 1.3, 0.5, 2], [0, 0.42, 1.8, 0.14, 1], [-0.35, -0.05, 1.1, 0.34, 2.2],
    [0, -0.7, 1.8, 0.42, 1.5], [0, -1.3, 1.8, 0.42, 1.5], [-0.42, -1.92, 0.9, 0.3, 2.2], [0.5, -1.92, 0.75, 0.3, 1.2]];
  for (let i = 0; i < n; i++) {
    if (i < n * 0.42) { const [x, y] = rrectEdge(W, H, 0.38); out.push(x + jit(0.04), y + jit(0.04), jit(0.22)); continue; }
    const [x, y] = blocks(bl); out.push(x, y, jit(0.06));
  }
}
export function bars(n, out) {
  const hs = [0.7, 1.05, 1.4, 1.95, 2.55, 3.4], w = 0.52, gap = 0.2, total = hs.length * w + (hs.length - 1) * gap;
  for (let i = 0; i < n; i++) {
    if (R() < 0.08) { out.push(jit(total + 0.6), -1.9, jit(0.5)); continue; }
    const k = Math.floor(R() * hs.length), h = hs[k] * (0.9 + R() * 0.1), x0 = -total / 2 + k * (w + gap) + w / 2;
    out.push(x0 + jit(w), -1.9 + R() * h, jit(w));
  }
}
export function star(n, out) {
  const p = []; for (let k = 0; k < 10; k++) { const r = k % 2 ? 1.05 : 2.5, a = Math.PI / 2 + k * Math.PI / 5; p.push([Math.cos(a) * r, Math.sin(a) * r]); }
  for (let i = 0; i < n; i++) push(out, [...(R() < 0.35 ? polyEdge(p) : polyFill(p)), jit(0.4)]);
}
export function globe(n, out) {
  const g = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < n; i++) {
    const y = 1 - (i / (n - 1)) * 2, r = Math.sqrt(1 - y * y), th = g * i, R0 = 2.3 + (R() < 0.12 ? R() * 0.35 : 0);
    out.push(Math.cos(th) * r * R0, y * R0, Math.sin(th) * r * R0);
  }
}

// ---------- formes métier ----------
export function carton(n, out) {
  const c = [0, 0, 0], w = 2.9, h = 2.2, d = 2.4;
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.12) { // ruban adhésif sur le dessus et l'avant
      if (R() < 0.6) push(out, [jit(w), h / 2 + 0.01, jit(0.36)]); else push(out, [(R() < 0.5 ? -1 : 1) * (w / 2 + 0.01), h / 2 - R() * 0.7, jit(0.36)]);
      continue;
    }
    if (r < 0.19) { // étiquette sur la face avant
      const [x, y] = R() < 0.5 ? rrectEdge(0.95, 0.6, 0.05) : [jit(0.6), jit(0.08) + (R() < 0.5 ? 0.1 : -0.1)]; push(out, [0.7 + x, -0.35 + y, d / 2 + 0.01]); continue;
    }
    push(out, box(c, w, h, d, 0.5), 0.02);
  }
  turn(out, out.length - n * 3, 0.45, -0.65);
}
export function camion(n, out) {
  const cab = [[0.95, -0.95], [2.35, -0.95], [2.35, 0.0], [2.0, 0.75], [0.95, 0.75]];
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.46) push(out, box([-0.65, 0.15, 0], 3.1, 2.2, 1.8, 0.5), 0.02);
    else if (r < 0.74) { const p = extruded(cab, 1.7); push(out, p, 0.02); }
    else if (r < 0.79) { const [x, y] = polyFill([[1.55, 0.05], [2.25, 0.05], [1.95, 0.62], [1.55, 0.62]]); push(out, [x, y, 0.86]); }
    else if (r < 0.95) { const k = Math.floor(R() * 4), x = k < 2 ? -1.55 : 1.65, z = k % 2 ? 0.92 : -0.92; push(out, torus([x, -1.12, z], 0.44, 0.12)); }
    else push(out, [-3 + R() * 6.4, -1.58, jit(2.4)]);
  }
  turn(out, out.length - n * 3, 0.28, -0.55);
}
export function maison(n, out) {
  const W = 2.9, D = 2.4, base = [0, -0.65, 0], H = 1.9;
  const gable = [[-1.65, 0.3], [1.65, 0.3], [0, 1.75]];
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.42) push(out, box(base, W, H, D, 0.5), 0.02);
    else if (r < 0.6) { const [x, y] = R() < 0.5 ? polyEdge(gable) : polyFill(gable); push(out, [x, y, (R() < 0.5 ? -1 : 1) * D / 2]); }
    else if (r < 0.76) { const s = R() < 0.5 ? -1 : 1, t = R(); push(out, [s * 1.65 * (1 - t), 0.3 + 1.45 * t, (R() - 0.5) * (D + 0.3)]); }
    else if (r < 0.84) { const [x, y] = rrectEdge(0.75, 1.05, 0.05); push(out, [x, y - 1.07, D / 2 + 0.02]); }
    else if (r < 0.95) { const s = R() < 0.5 ? -1 : 1, [x, y] = R() < 0.6 ? rrectEdge(0.6, 0.55, 0.04) : [jit(0.6), jit(0.55)]; push(out, [s * 0.95 + x, y - 0.45, D / 2 + 0.02]); }
    else push(out, box([0.85, 1.35, -0.3], 0.38, 0.7, 0.38, 0.6));
  }
  turn(out, out.length - n * 3, 0.32, -0.6);
}
export function repere(n, out) {
  const yc = 0.95, Rs = 1.15, y0 = 0.4, tip = -1.85;
  const prof = (y) => (y >= y0 ? Math.sqrt(Math.max(0, Rs * Rs - (y - yc) * (y - yc))) : Math.sqrt(Rs * Rs - (y0 - yc) ** 2) * (y - tip) / (y0 - tip));
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.62) {
      let y, rr; do { y = tip + R() * (yc + Rs - tip); rr = prof(y); } while (R() * 1.2 > rr);
      const a = R() * Math.PI * 2; push(out, [Math.cos(a) * rr, y, Math.sin(a) * rr], 0.02);
    } else if (r < 0.72) push(out, torus([0, yc, Rs * 0.92], 0.42, 0.06));
    else { const k = R() < 0.5 ? 1.25 : 2.1, a = R() * Math.PI * 2; push(out, [Math.cos(a) * k, tip - 0.08, Math.sin(a) * k * 0.9], 0.03); }
  }
  turn(out, out.length - n * 3, 0.18, 0);
}
export function volant(n, out) {
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.58) push(out, torus([0, 0, 0], 2.0, 0.2));
    else if (r < 0.72) push(out, [...disc([0, -0.1, 0], 0.62).slice(0, 2), jit(0.25)]);
    else { const k = Math.floor(R() * 3), ends = [[-1.98, -0.25], [1.98, -0.25], [0, -1.98]][k]; const p = seg([0, -0.1, 0], [ends[0], ends[1], 0]); push(out, p, 0.16); }
  }
  turn(out, out.length - n * 3, -0.42, 0.35);
}
export function route(n, out) {
  const P = (s) => [1.5 * Math.sin(s * Math.PI * 1.5), -1.25 + s * 0.9, 2.6 - s * 14];
  for (let i = 0; i < n; i++) {
    const s = Math.pow(R(), 0.8), c = P(s), c2 = P(Math.min(1, s + 0.01));
    const dx = c2[0] - c[0], dz = c2[2] - c[2], l = Math.hypot(dx, dz) || 1, nx = -dz / l, nz = dx / l, r = R();
    if (r < 0.34) { const side = R() < 0.5 ? -1 : 1; push(out, [c[0] + nx * 1.1 * side, c[1], c[2] + nz * 1.1 * side], 0.03); }
    else if (r < 0.56) { if (((s * 40) % 1) < 0.5) push(out, [c[0], c[1] + 0.01, c[2]], 0.04); else { i--; } }
    else if (r < 0.78) { const u = (R() - 0.5) * 2.2; push(out, [c[0] + nx * u, c[1], c[2] + nz * u]); }
    else { const side = R() < 0.5 ? -1 : 1, u = 1.6 + R() * 5; push(out, [c[0] + nx * u * side, c[1] + (R() < 0.15 ? R() * 0.8 : 0), c[2] + nz * u * side]); }
  }
}
export function voiture(n, out) {
  const body = [[-2.4, -0.5], [2.45, -0.5], [2.5, -0.1], [2.3, 0.2], [1.5, 0.38], [0.85, 1.05], [-0.6, 1.08], [-1.35, 0.4], [-2.3, 0.25], [-2.45, -0.1]];
  const win = [[-0.45, 0.45], [0.7, 0.45], [0.7, 0.92], [-0.4, 0.95], [-1.0, 0.45]];
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.66) push(out, extruded(body, 1.9, 0.42, 0.3), 0.015);
    else if (r < 0.74) { const [x, y] = polyEdge(win); push(out, [x, y, (R() < 0.5 ? -1 : 1) * 0.96]); }
    else { const k = Math.floor(R() * 4), x = k < 2 ? -1.45 : 1.5, z = k % 2 ? 0.97 : -0.97; push(out, R() < 0.75 ? torus([x, -0.5, z], 0.48, 0.13) : [...disc([x, -0.5], 0.22).slice(0, 2), z]); }
  }
  turn(out, out.length - n * 3, 0.22, -0.6);
}
export function permis(n, out) {
  const W = 4.3, H = 2.8, bl = [[-1.25, -0.05, 1.15, 1.45, 2.4], [0.75, 0.75, 2.0, 0.2, 1], [0.55, 0.25, 1.6, 0.16, 0.8], [0.65, -0.2, 1.8, 0.16, 0.8], [0.4, -0.65, 1.3, 0.16, 0.7], [1.55, -1.0, 0.55, 0.36, 0.8]];
  for (let i = 0; i < n; i++) {
    if (R() < 0.4) { const [x, y] = rrectEdge(W, H, 0.3); push(out, [x, y, jit(0.12)], 0.02); continue; }
    const [x, y] = blocks(bl); push(out, [x, y, jit(0.05)]);
  }
  turn(out, out.length - n * 3, 0.28, -0.42, 0.06);
}
export function cle(n, out) {
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.45) push(out, torus([-1.45, 0, 0], 0.9, 0.2));
    else if (r < 0.8) push(out, box([0.9, 0, 0], 3.1, 0.38, 0.24, 0.5), 0.01);
    else { const k = Math.floor(R() * 3), x = [1.6, 2.05, 2.4][k], h = [0.55, 0.38, 0.6][k]; push(out, box([x, -0.19 - h / 2, 0], 0.26, h, 0.24, 0.5)); }
  }
  turn(out, out.length - n * 3, 0.35, -0.45, -0.35);
}
export function immeuble(n, out) {
  const T = [[0.55, 0.1, 0, 1.7, 4.0, 1.6], [-1.15, -0.75, 0.15, 1.35, 2.3, 1.3]];
  for (let i = 0; i < n; i++) {
    const t = T[R() < 0.62 ? 0 : 1], [cx, cy, cz, w, h, d] = t, r = R();
    if (r < 0.62) push(out, box([cx, cy, cz], w, h, d, 0.55), 0.015);
    else { const cols = 3, rows = Math.round(h / 0.45), ci = Math.floor(R() * cols), ri = Math.floor(R() * rows);
      push(out, [cx - w / 2 + (ci + 0.5) * w / cols + jit(w / cols * 0.45), cy - h / 2 + (ri + 0.5) * h / rows + jit(h / rows * 0.4), cz + d / 2 + 0.02]); }
  }
  turn(out, out.length - n * 3, 0.22, -0.55);
}
export function valide(n, out) {
  const a = [-1.25, -0.05, 0], b = [-0.35, -0.95, 0], c = [1.35, 0.95, 0];
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.55) { const p = R() < 0.35 ? seg(a, b) : seg(b, c); const t = R() * Math.PI * 2, q = 0.2 * Math.sqrt(R()); push(out, [p[0] + Math.cos(t) * q * 0.7, p[1] + Math.cos(t) * q * 0.7, Math.sin(t) * q]); }
    else push(out, torus([0, 0, 0], 2.25, 0.1));
  }
  turn(out, out.length - n * 3, -0.15, 0.35);
}

export function bouclier(n, out) {
  const sh = [], q = (p0, p1, p2, t) => [(1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]];
  for (let k = 0; k <= 16; k++) { const t = k / 16; sh.push([-1.75 + 3.5 * t, 1.95 + 0.2 * Math.sin(t * Math.PI)]); }
  sh.push([1.75, 0.5]);
  for (let k = 1; k <= 20; k++) sh.push(q([1.75, 0.5], [1.65, -1.3], [0, -2.35], k / 20));
  for (let k = 19; k >= 0; k--) { const [x, y] = q([1.75, 0.5], [1.65, -1.3], [0, -2.35], k / 20); sh.push([-x, y]); }
  sh.push([-1.75, 0.5]);
  const a = [-0.9, 0.2, 0.16], b = [-0.25, -0.5, 0.16], c = [1.0, 0.95, 0.16];
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.62) push(out, extruded(sh, 0.45, 0.5, 0.22), 0.015);
    else { const p = R() < 0.35 ? seg(a, b) : seg(b, c); const t = R() * Math.PI * 2, q = 0.16 * Math.sqrt(R()); push(out, [p[0] + Math.cos(t) * q * 0.7, p[1] + Math.cos(t) * q * 0.7, 0.26 + Math.sin(t) * q * 0.5]); }
  }
  turn(out, out.length - n * 3, 0.12, -0.4);
}

export function haltere(n, out) {
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.16) { const p = seg([-1.45, 0, 0], [1.45, 0, 0]); const t = R() * Math.PI * 2; push(out, [p[0], p[1] + Math.cos(t) * 0.13, p[2] + Math.sin(t) * 0.13]); }
    else { const side = R() < 0.5 ? -1 : 1, k = R(), x = side * (k < 0.55 ? 1.55 : k < 0.85 ? 1.95 : 2.3), rad = k < 0.55 ? 1.15 : k < 0.85 ? 0.95 : 0.6;
      push(out, R() < 0.55 ? torus([x, 0, 0], rad - 0.12, 0.12, 'yz') : disc([x, 0, 0], rad, 'yz'), 0.02); }
  }
  turn(out, out.length - n * 3, 0.35, -0.55, 0.25);
}
export function chrono(n, out) {
  for (let i = 0; i < n; i++) {
    const r = R();
    if (r < 0.5) push(out, torus([0, -0.2, 0], 1.85, 0.16));
    else if (r < 0.62) push(out, box([0, 2.0, 0], 0.55, 0.45, 0.4, 0.5));
    else if (r < 0.7) push(out, torus([0, 2.45, 0], 0.32, 0.07));
    else if (r < 0.84) { const k = Math.floor(R() * 12), a = k * Math.PI / 6; push(out, seg([Math.cos(a) * 1.35, -0.2 + Math.sin(a) * 1.35, 0], [Math.cos(a) * 1.6, -0.2 + Math.sin(a) * 1.6, 0]), 0.03); }
    else push(out, R() < 0.6 ? seg([0, -0.2, 0], [0.75, 0.75, 0], 0.04) : seg([0, -0.2, 0], [-0.55, -0.55, 0], 0.04));
  }
  turn(out, out.length - n * 3, -0.3, 0.42);
}
export const LIB = { ring, scatter, phone, bars, star, globe, carton, camion, maison, repere, volant, route, voiture, permis, cle, immeuble, valide, bouclier, haltere, chrono };
// part de couleur d'accent par forme
export const TINT = { ring: 0.85, scatter: 0.08, phone: 0.95, bars: 1, star: 1, globe: 0.65, carton: 0.7, camion: 0.6, maison: 0.6, repere: 0.9, volant: 0.7, route: 0.45, voiture: 0.6, permis: 0.7, cle: 0.75, immeuble: 0.5, valide: 1, bouclier: 0.8, haltere: 0.7, chrono: 0.85 };
