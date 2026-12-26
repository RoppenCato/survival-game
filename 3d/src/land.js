/* The land: the starter island's coast and painted ground out of the game's world, raised into hills. Metres; x east, z south, y up;
   the middle of the island is 0,0. The flat game has no heights, so every height here is mine: beaches that rise a tenth, hills of up
   to about seven metres inland, the steading on a level shelf, and one lookout knoll in the north-west. */
import J from '../data/island.json';
import B from '../data/island.bin';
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
/* the sea and the islands round it, four tiles a step */
const F = J.far, FX0 = (F.x0 - CX) * 1.5, FZ0 = (F.y0 - CY) * 1.5, FS = F.s * 1.5, FE1 = blur(Float32Array.from(FE), F.w, F.h, 1), Fh = new Float32Array(F.w * F.h);
for (let j = 0; j < F.h; j++) for (let i = 0; i < F.w; i++) { const k = j * F.w + i, x = FX0 + i * FS, z = FZ0 + j * FS, s = FE1[k] / 100 * 1.5, m = FM[k] / 60; let h; if (s <= 0) h = s * 0.1 - 0.016 * s * s - 0.3; else h = Math.min(s, 9) * 0.16 + ss(6, 45, s) * (3 + Math.pow(fbm(x / 120, z / 120, 71), 1.4) * 30) + (m > 0 ? Math.pow(m, 1.1) * 19 + Math.min(1.2, m) * ((1 - Math.abs(noise(x / 52, z / 52, 81) * 2 - 1)) * 30 + (1 - Math.abs(noise(x / 19, z / 19, 83) * 2 - 1)) * 11 - 6) : 0); Fh[k] = h; }
blur(Fh, F.w, F.h, 1);
export const near = { E: Ef, H: Hm, N }, far = { H: Fh, w: F.w, h: F.h, x0: FX0, z0: FZ0, s: FS, E: FE1, M: FM };
export const inNear = (x, z) => x > X0 + 1 && z > Z0 + 1 && x < X0 + SPAN - 1 && z < Z0 + SPAN - 1;
export function height(x, z) { return inNear(x, z) ? bil(Hm, N, N, (x - X0) / STEP, (z - Z0) / STEP) : bil(Fh, F.w, F.h, (x - FX0) / FS, (z - FZ0) / FS); }
export function coast(x, z) { return inNear(x, z) ? bil(Ef, N, N, (x - X0) / STEP, (z - Z0) / STEP) / 100 * 1.5 : -20; }   /* metres from the water's edge */
export function normal(x, z, out) { const d = 0.4, a = height(x + d, z) - height(x - d, z), b = height(x, z + d) - height(x, z - d); return out.set(-a, 2 * d, -b).normalize(); }
/* the painted ground as weights, four to a tile: r earth, g gravel, b ash and soot, a the woods' moss */
export const PG = J.G;
export function splat() { const n = PG * PG, L = [0, 1, 2, 3].map(() => new Float32Array(n)), o = new Uint8Array(n * 4); for (let k = 0; k < n; k++) { const v = PAINT[k], gx = (k % PG) >> 2, gy = (k / PG | 0) >> 2, w = GRID[gy * J.n + gx]; if (v === 2) L[0][k] = 1; if (v === 1) L[1][k] = 1; if (v === 7 || v === 8) L[2][k] = v === 8 ? 1 : 0.85; if (v === 3) L[3][k] = 1; else if (w === 3) L[3][k] = 0.55; const x = X0 + (k % PG + 0.5) * SPAN / PG, z = Z0 + ((k / PG | 0) + 0.5) * SPAN / PG; if (x > -24.6 && x < -8.4 && z > 7 && z < 18.4) { const ash = x > -23.6 && x < -9.4 && z > HALL[0] + 0.4 && z < HALL[1] - 0.4; if (ash || z < HALL[0] || z > HALL[1]) L[0][k] = L[1][k] = L[3][k] = 0; L[2][k] = ash ? 0.9 : 0; } } L.forEach((A, i) => { blur(A, PG, PG, i === 3 ? 6 : 2); for (let k = 0; k < n; k++) o[k * 4 + i] = Math.round(A[k] * 255); }); return o; }
