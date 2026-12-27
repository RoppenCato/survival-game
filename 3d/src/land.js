/* The land: the starter island's coast and painted ground out of the game's world, raised into hills. Metres; x east, z south, y up;
   the middle of the island is 0,0. The flat game has no heights, so every height here is mine: beaches that rise a tenth, hills of up
   to about seven metres inland, the steading on a level shelf, and one lookout knoll in the north-west. */
import J from '../data/island.json';
import B from '../data/island.bin';
import IJ from '../data/isles.json';
import IB from '../data/isles.bin';
export { J };
const at = (i, T) => new T(B.buffer.slice(B.byteOffset + J.offs[i][0], B.byteOffset + J.offs[i][0] + J.offs[i][1] * T.BYTES_PER_ELEMENT));
const E = at(0, Int16Array), FE = at(1, Int16Array), GRID = at(2, Uint8Array), PAINT = at(3, Uint8Array), FM = at(4, Uint8Array);
export const X0 = -132, Z0 = -133.5, SPAN = 270, N = 541, STEP = 0.5, CX = 1176, CY = 1597;
export function hash(x, y, s = 0) { let h = Math.imul((x | 0) * 374761393 + (y | 0) * 668265263 + (s | 0) * 2147483647 | 0, 1274126177); h = Math.imul(h ^ (h >>> 13), 1103515245); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; }
export function rng(seed) { let a = seed | 0; return () => { a = a + 0x6d2b79f5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export function noise(x, y, s = 0) { const i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b); const p = hash(i, j, s), q = hash(i + 1, j, s), r = hash(i, j + 1, s), t = hash(i + 1, j + 1, s); return p + (q - p) * u + (r - p) * v + (p - q - r + t) * u * v; }
export const fbm = (x, y, s = 0) => noise(x, y, s) * 0.55 + noise(x * 2.1, y * 2.1, s + 1) * 0.28 + noise(x * 4.3, y * 4.3, s + 2) * 0.17;
export const ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const mix = (a, b, t) => a + (b - a) * t;
function bil(A, w, h, x, y) { x = Math.min(w - 1.001, Math.max(0, x)); y = Math.min(h - 1.001, Math.max(0, y)); const i = x | 0, j = y | 0, u = x - i, v = y - j, k = j * w + i; return (A[k] * (1 - u) + A[k + 1] * u) * (1 - v) + (A[k + w] * (1 - u) + A[k + w + 1] * u) * v; }
function blur(A, w, h, r) { const t = new Float32Array(A.length); for (let pass = 0; pass < r; pass++) { for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const k = y * w + x; t[k] = (A[x ? k - 1 : k] + 2 * A[k] + A[x < w - 1 ? k + 1 : k]) / 4; } for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const k = y * w + x; A[k] = (t[y ? k - w : k] + 2 * t[k] + t[y < h - 1 ? k + w : k]) / 4; } } return A; }
/* E: how far a place is from the coast, in hundredths of a tile (under nought at sea) */
const E1 = blur(Float32Array.from(E), J.n, J.n, 1), Ef = new Float32Array(N * N);
for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = X0 + i * STEP, z = Z0 + j * STEP; Ef[j * N + i] = bil(E1, J.n, J.n, i * STEP / 1.5 - 0.5, j * STEP / 1.5 - 0.5) + (fbm(x / 7, z / 7, 5) - 0.5) * 130; }
blur(Ef, N, N, 4);
const FLAT = [{ x: -9, z: 17, a: 25, b: 46, h: 3.1 }];
/* the houses' scale: the game's tiles make them half as wide again as houses were, so each keeps its length and is drawn in across it (Robin,
   2026-12-26: "the houses will need to have a better scale"); what stands in them and along their walls moves with them */
export const HS = 0.80, HW = 4.5 * HS, HALL = [12.75 - 5.25 * HS, 12.75 + 5.25 * HS];
export function sit(x, z) { if (x > -24.7 && x < -8.4 && z > 6.9 && z < 18.6) return [x, 12.75 + (z - 12.75) * HS]; if (z > 7 && z < 29) { if (Math.abs(x) < 4.61) return [x * HS, z]; if (Math.abs(x) < 6.2) return [x - Math.sign(x) * (4.5 - HW), z]; } return [x, z]; }
export const KNOLL = { x: -46, z: -44, r: 21, h: 11.5 };
const Hm = new Float32Array(N * N);
for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
  const x = X0 + i * STEP, z = Z0 + j * STEP, s = Ef[j * N + i] / 100 * 1.5; let h;
  if (s < 0) h = s * 0.1 - 0.016 * s * s - 0.02; else {
    h = 0.105 * Math.min(s, 7) + ss(5, 13, s) * 0.8; const hill = fbm(x / 46, z / 46, 11), rg = 1 - Math.abs(noise(x / 34, z / 34, 21) * 2 - 1); h += ss(8, 38, s) * (Math.pow(hill, 1.5) * 9 + rg * 1.8) + ss(4, 12, s) * (fbm(x / 9, z / 9, 31) - 0.5) * 0.7;
    const kd = Math.hypot(x - KNOLL.x, (z - KNOLL.z) * 1.15), kk = Math.exp(-Math.pow(kd / KNOLL.r, 2.6) * 1.2); if (kk > 0.01) { const steps = Math.floor(kk * 4 + noise(x / 6, z / 6, 41) * 0.9) / 4, kv = mix(kk, Math.min(1, steps), 0.34); h += KNOLL.h * kv * ss(4, 20, s); }
    for (const f of FLAT) h = mix(f.h + (fbm(x / 8, z / 8, 61) - 0.5) * 0.05, h, ss(f.a, f.b, Math.hypot(x - f.x, z - f.z))); }
  Hm[j * N + i] = h; }
blur(Hm, N, N, 1);
/* no hollow in the beach lies lower than its own way down to the sea: the waves welled up in one behind the dry sand. Lowest ground first, inwards from the water; what was a hollow is filled a little over its rim */
{ const top = 0.45, B = 90, q = Array.from({ length: B + 1 }, () => []), lv = new Float32Array(N * N).fill(9), put = (k, v) => { if (v < lv[k]) { lv[k] = v; q[Math.min(B, Math.floor(v / top * B))].push(k); } }; for (let k = 0; k < N * N; k++) if (Hm[k] <= 0) put(k, 0);
  for (let b = 0; b < B; b++) for (let n = 0; n < q[b].length; n++) { const k = q[b][n], v = lv[k], i = k % N, j = k / N | 0; if (Math.min(B, Math.floor(v / top * B)) !== b) continue; if (i > 0) put(k - 1, Math.max(v, Hm[k - 1])); if (i < N - 1) put(k + 1, Math.max(v, Hm[k + 1])); if (j > 0) put(k - N, Math.max(v, Hm[k - N])); if (j < N - 1) put(k + N, Math.max(v, Hm[k + N])); }
  const up = new Float32Array(N * N); for (let k = 0; k < N * N; k++) if (Hm[k] > 0 && lv[k] < 1 && lv[k] - Hm[k] > 0.004) up[k] = lv[k] - Hm[k] + 0.07 * Math.min(1, (lv[k] - Hm[k]) / 0.04); blur(up, N, N, 1); for (let k = 0; k < N * N; k++) Hm[k] += up[k]; }
/* the other islands of home water (tools/bake_isles.js): each its own square of heights and shore, a metre a step. Land 0 is the starter island */
const cut = ([o, n], T) => new T(IB.buffer.slice(IB.byteOffset + o, IB.byteOffset + o + n)), sum = (A, W, k) => { const o = new Float32Array(A.length); let v = 0; for (let i = 0; i < A.length; i++) { v = i % W ? v + A[i] : A[i]; o[i] = v * k; } return o; };
export const names = IJ.names, lands = [{ id: 0, name: 'Thorgunnastad', role: 'starter', cx: 0, cz: 0, r: 90, x0: X0, z0: Z0, step: STEP, W: N, H: N, h: Hm, c: Ef.map(v => v * 0.015), water: [], lots: [], fences: [], items: [], vill: [], fields: [], plots: [], ramps: [] }, ...IJ.lands.map(l => { const r = { ...l, step: 1 }; r.h = sum(cut(l.h, Int16Array), l.W, 0.01); r.c = sum(cut(l.c, Int16Array), l.W, 0.05); r.p = cut(l.p, Uint8Array); r.y = cut(l.y, Uint8Array).slice(); r.o = new DataView(cut(l.o, Uint8Array).buffer); return r; })];
for (const l of lands) { l.x1 = l.x0 + (l.W - 1) * l.step; l.z1 = l.z0 + (l.H - 1) * l.step; }
/* the land under a place: of two whose squares lie over each other, the one whose shore is nearer */
let _l = lands[0]; const inside = (l, x, z) => x > l.x0 + 1 && z > l.z0 + 1 && x < l.x1 - 1 && z < l.z1 - 1, cAt = (l, x, z) => bil(l.c, l.W, l.H, (x - l.x0) / l.step, (z - l.z0) / l.step);
/* under the ground (src/cave.js) lies far off to the east, with a floor and edges of its own; solid: whether a spot is rock; way: which way a beast goes to him when it cannot go straight */ export const UNDER = { x: 2500, h: null, c: null, solid: null, way: null };
export function landAt(x, z) { if (x > UNDER.x) return null; if (inside(_l, x, z) && cAt(_l, x, z) > 0) return _l; let b = null, m = -19.5; for (const l of lands) if (inside(l, x, z)) { const c = cAt(l, x, z); if (c > m) { m = c; b = l; } } if (b) _l = b; return b; }
/* the whole of home water, five metres a step: what the sea is told far from the land he is at, and what lies beyond every square */
export const far = (() => { const s = 5, x0 = -760, z0 = -1200, w = 492, h = 510, H = new Float32Array(w * h).fill(NaN), E = new Float32Array(w * h).fill(-1e3); for (const l of lands) for (let j = Math.max(0, Math.ceil((l.z0 - z0) / s)); j <= Math.min(h - 1, (l.z1 - z0) / s); j++) for (let i = Math.max(0, Math.ceil((l.x0 - x0) / s)); i <= Math.min(w - 1, (l.x1 - x0) / s); i++) { const x = x0 + i * s, z = z0 + j * s, c = cAt(l, x, z), k = j * w + i; if (c > -20 && c > E[k]) { E[k] = c; H[k] = bil(l.h, l.W, l.H, (x - l.x0) / l.step, (z - l.z0) / l.step); } }
  const D = s, G = s * 1.414, go = (k, q, d) => { if (E[q] - d > E[k]) E[k] = E[q] - d; }; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const k = j * w + i; if (E[k] > -20) continue; if (i) go(k, k - 1, D); if (j) { go(k, k - w, D); if (i) go(k, k - w - 1, G); if (i < w - 1) go(k, k - w + 1, G); } } for (let j = h - 1; j >= 0; j--) for (let i = w - 1; i >= 0; i--) { const k = j * w + i; if (E[k] > -20) continue; if (i < w - 1) go(k, k + 1, D); if (j < h - 1) { go(k, k + w, D); if (i < w - 1) go(k, k + w + 1, G); if (i) go(k, k + w - 1, G); } }
  /* where no square reached the ground is made from how far out it lies: left at nought it stood as a row of sandbars in deep water */ for (let k = 0; k < w * h; k++) if (E[k] <= -20 || H[k] !== H[k]) { E[k] = Math.max(E[k], -260); const e = Math.max(E[k], -40); H[k] = e * 0.1 - 0.016 * e * e - 0.02; } return { H, E, w, h, x0, z0, s }; })();
export const near = { E: Ef, H: Hm, N };
export const inNear = (x, z) => x > X0 + 1 && z > Z0 + 1 && x < X0 + SPAN - 1 && z < Z0 + SPAN - 1;
export function height(x, z) { if (x > UNDER.x && UNDER.h) return UNDER.h(x, z); const l = landAt(x, z); return l ? bil(l.h, l.W, l.H, (x - l.x0) / l.step, (z - l.z0) / l.step) : bil(far.H, far.w, far.h, (x - far.x0) / far.s, (z - far.z0) / far.s); }
export function coast(x, z) { if (x > UNDER.x && UNDER.c) return UNDER.c(x, z); const l = landAt(x, z); return l ? cAt(l, x, z) : bil(far.E, far.w, far.h, (x - far.x0) / far.s, (z - far.z0) / far.s); }   /* metres from the water's edge, under nought at sea */
/* fresh water: how high it stands where he is, or nothing. Lakes are round; a river is a chain of points */
const WATER = lands.flatMap(l => l.water.map(q => { if (q.k === 'lake') return { ...q, x0: q.x - q.r - 3, x1: q.x + q.r + 3, z0: q.z - q.r - 3, z1: q.z + q.r + 3 }; const X = q.pts.map(p => p[0]), Z = q.pts.map(p => p[1]); return { ...q, x0: Math.min(...X) - 4, x1: Math.max(...X) + 4, z0: Math.min(...Z) - 4, z1: Math.max(...Z) + 4 }; }));
export function fresh(x, z) { for (const q of WATER) { if (x < q.x0 || x > q.x1 || z < q.z0 || z > q.z1) continue; if (q.k === 'lake') { if (Math.hypot(x - q.x, z - q.z) < q.r * 1.14 + 1) return q.y; continue; } let m = q.w * 1.6, y = null; for (let i = 0; i + 1 < q.pts.length; i++) { const a = q.pts[i], b = q.pts[i + 1], dx = b[0] - a[0], dz = b[1] - a[1], u = Math.min(1, Math.max(0, ((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz || 1))), d = Math.hypot(x - a[0] - dx * u, z - a[1] - dz * u); if (d < m) { m = d; y = a[2] + (b[2] - a[2]) * u; } } if (y != null && y > 0.12) return y; } return null; }
export function normal(x, z, out) { const d = 0.4, a = height(x + d, z) - height(x - d, z), b = height(x, z + d) - height(x, z - d); return out.set(-a, 2 * d, -b).normalize(); }
/* the painted ground as weights, four to a tile: r earth, g gravel, b ash and soot, a the woods' moss */
export const PG = J.G;
export function splat() { const n = PG * PG, L = [0, 1, 2, 3].map(() => new Float32Array(n)), o = new Uint8Array(n * 4); for (let k = 0; k < n; k++) { const v = PAINT[k], gx = (k % PG) >> 2, gy = (k / PG | 0) >> 2, w = GRID[gy * J.n + gx]; if (v === 2) L[0][k] = 1; if (v === 1) L[1][k] = 1; if (v === 7 || v === 8) L[2][k] = v === 8 ? 1 : 0.85; if (v === 3) L[3][k] = 1; else if (w === 3) L[3][k] = 0.55; const x = X0 + (k % PG + 0.5) * SPAN / PG, z = Z0 + ((k / PG | 0) + 0.5) * SPAN / PG; if (x > -24.6 && x < -8.4 && z > 7 && z < 18.4) { const ash = x > -23.6 && x < -9.4 && z > HALL[0] + 0.4 && z < HALL[1] - 0.4; if (ash || z < HALL[0] || z > HALL[1]) L[0][k] = L[1][k] = L[3][k] = 0; L[2][k] = ash ? 0.9 : 0; } } L.forEach((A, i) => { blur(A, PG, PG, i === 3 ? 6 : 2); for (let k = 0; k < n; k++) o[k * 4 + i] = Math.round(A[k] * 255); }); return o; }

/* the same for another island, two to a tile */
export function splatOf(l) { const n = l.pw * l.ph, o = new Uint8Array(n * 4), A = new Float32Array(n); for (const [v, c, r, q] of [[2, 0, 1, 1], [1, 1, 1, 1], [4, 2, 1, 0.9], [3, 3, 3, 1]]) { for (let k = 0; k < n; k++) A[k] = l.p[k] === v ? q : 0; blur(A, l.pw, l.ph, r); for (let k = 0; k < n; k++) o[k * 4 + c] = Math.round(A[k] * 255); } /* and how trodden it is (tools/ways.js) */ for (let k = 0; k < n; k++) o[k * 4] = Math.max(o[k * 4], l.y[k]); return o; }
/* how trodden the ground is at a place, 0 to 1 */
export function worn(l, x, z) { const i = Math.floor((x - l.x0) / 0.75), j = Math.floor((z - l.z0) / 0.75); return !l.y || i < 0 || j < 0 || i >= l.pw || j >= l.ph ? 0 : l.y[j * l.pw + i] / 255; }
/* a way trodden from a to b, before the land's pictures are made */
export function tread(l, ax, az, bx, bz, w = 0.6, v = 0.9) { const ex = bx - ax, ez = bz - az, L = ex * ex + ez * ez || 1; for (let j = Math.floor((Math.min(az, bz) - 3 - l.z0) / 0.75); j < (Math.max(az, bz) + 3 - l.z0) / 0.75; j++) for (let i = Math.floor((Math.min(ax, bx) - 3 - l.x0) / 0.75); i < (Math.max(ax, bx) + 3 - l.x0) / 0.75; i++) { const x = l.x0 + (i + 0.5) * 0.75, z = l.z0 + (j + 0.5) * 0.75, t = Math.min(1, Math.max(0, ((x - ax) * ex + (z - az) * ez) / L)), bow = Math.sin(t * 3.1416) * (noise(ax * 0.3, az * 0.3, 71) - 0.5) * Math.sqrt(L) * 0.25, d = Math.hypot(x - ax - ex * t + ez / Math.sqrt(L) * bow, z - az - ez * t - ex / Math.sqrt(L) * bow) + (noise(x / 3, z / 3, 72) - 0.5) * 0.6, k = j * l.pw + i; if (k >= 0 && k < l.y.length) l.y[k] = Math.max(l.y[k], 255 * v * (1 - ss(w * 0.7, w * 0.7 + 1, d))); } }
