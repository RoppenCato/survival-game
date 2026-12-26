/* What the building pieces look like, apart from what they do (src/build.js): each is laid of sculpted parts into a Heap. A side is two metres, a wall
   2.8, its middle line at z 0 and its foot at y 0; a roof rises as much as it runs, its low edge toward +z. DRAW[k](h, v) draws variant v of piece k; VARS[k] says how many
   variants it has (1 where it is not named). */
import * as THREE from 'three';
const WT = 2.8, WH2 = 1.4, V = (x, y, z) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), OUT = V(0, 0, 1), Q = 0.7854;
/* the frame every wall of two metres has: a sill, a plate, two posts */
const frame = (h, H, th = 0.15) => { const b = (a, c, w, t) => h.plank(a, c, w, t, OUT, 0.92, 'hBoard', 5); b(V(-1, 0.07, 0), V(1, 0.07, 0), 0.15, th); b(V(-1, H - 0.07, 0), V(1, H - 0.07, 0), 0.15, th); for (const x of [-0.93, 0.93]) b(V(x, 0, 0), V(x, H, 0), 0.14, th - 0.01); };
const boards = (h, x0, x1, y0, top, n = Math.max(1, Math.round((x1 - x0) / 0.25))) => { const w = (x1 - x0) / n; for (let i = 0; i < n; i++) { const x = x0 + (i + 0.5) * w, y1 = typeof top === 'function' ? top(x) : top; if (y1 - y0 > 0.05) h.plank(V(x, y0, (i % 2 - 0.5) * 0.02), V(x, y1, (i % 2 - 0.5) * 0.02), w * 1.05, 0.055, OUT); } };
const daub = (h, x, y, w, hh) => { const m = new THREE.Matrix4().makeBasis(V(w / 1.5, 0, 0), V(0, hh, 0), OUT); m.setPosition(x, y, 0); h.part('hDaub_' + (1 + (h.R() * 2 | 0)), m, 1, 0.03); };
const thatch = (h, run, wide, top) => { const s = Math.SQRT1_2, L = run / s, n = Math.max(1, Math.round(L / 0.95)), dn = V(0, -s, s), up = V(0, s, s), ax = V(-1, 0, 0); for (let r = n - 1; r >= 0; r--) for (let c = 0; c < 2; c++) { const last = r === n - 1, u = Math.max(0, r / n * L - 0.18), l = L / n + 0.18 + (last ? 0.42 : 0.22), m = new THREE.Matrix4().makeBasis(dn.clone().multiplyScalar(l), up.clone().multiplyScalar(last ? 1.35 : 0.9), ax.clone().multiplyScalar(wide / 2 * 1.06)); m.setPosition((c - 0.5) * wide / 2, top - s * u + 0.10, -run / 2 + s * u + 0.02); h.part('hThatch_' + (1 + (h.R() * 4 | 0)), m, 1, 0.05); } };
const slope = (h, run) => { const a = z => V(0, run / 2 - z, z); thatch(h, run, 2, run); h.box(0, run / 2 + 0.10, 0.08, 2, 0.05, run / Math.SQRT1_2 + 0.24, '#7a6238', 0, 0, Q, 0); for (const x of [-0.92, 0, 0.92]) h.stick('hPost', 3, a(-run / 2).setX(x), a(run / 2 + 0.22).setX(x), 0.62); for (let i = 0; i < run * 3; i++) { const p = a(-run / 2 + (i + 0.5) / 3); h.stick('hPost', 3, V(-1, p.y + 0.085, p.z + 0.085), V(1, p.y + 0.085, p.z + 0.085), 0.24, [1.2, 1.15, 1]); } };
export const VARS = {};
export const DRAW = {
  floor: h => { for (let i = 0; i < 7; i++) { const z = -1 + (i + 0.5) * 2 / 7; h.plank(V(-1, -0.03, z), V(1, -0.03, z), 2 / 7, 0.06, UP); } for (const x of [-0.78, 0.78]) h.stick('hPost', 3, V(x, -0.12, -1), V(x, -0.12, 1), 0.6); },
  floorS: h => { for (let i = 0; i < 4; i++) { const z = -0.5 + (i + 0.5) / 4; h.plank(V(-0.5, -0.03, z), V(0.5, -0.03, z), 0.25, 0.06, UP); } h.stick('hPost', 3, V(0, -0.12, -0.5), V(0, -0.12, 0.5), 0.6); },
  wall: h => { boards(h, -1, 1, 0.05, WT - 0.05); frame(h, WT); },
  daub: h => { daub(h, -0.95, 0.06, 0.95, WT - 0.12); daub(h, 0, 0.06, 0.95, WT - 0.12); frame(h, WT, 0.19); h.plank(V(0, 0.1, 0), V(0, WT - 0.1, 0), 0.13, 0.17, OUT, 0.92); },
  logs: h => { for (let i = 0; i < 11; i++) { const g = WT / 11; h.stick('hLog', 4, V(-1.14, g / 2 + i * g, 0), V(1.14, g / 2 + i * g, 0), 1.0); if (i) h.plank(V(-1, i * g, 0), V(1, i * g, 0), 0.14, 0.16, UP, [0.52, 0.78, 0.34]); } },
  half: h => { boards(h, -1, 1, 0.05, WH2 - 0.05); frame(h, WH2); },
  window: h => { boards(h, -1, 1, 0.05, 1.2); boards(h, -1, 1, 2.0, WT - 0.05); boards(h, -1, -0.45, 1.2, 2.0); boards(h, 0.45, 1, 1.2, 2.0); frame(h, WT); for (const y of [1.2, 2.0]) h.plank(V(-0.56, y, 0), V(0.56, y, 0), 0.11, 0.17, OUT, 0.92); for (const x of [-0.47, 0.47]) h.plank(V(x, 1.2, 0), V(x, 2.0, 0), 0.10, 0.165, OUT, 0.92); },
  door: h => { boards(h, -1, -0.52, 0.05, WT - 0.05); boards(h, 0.52, 1, 0.05, WT - 0.05); boards(h, -0.52, 0.52, 2.24, WT - 0.05); frame(h, WT); for (const x of [-0.53, 0.53]) h.plank(V(x, 0, 0), V(x, 2.26, 0), 0.10, 0.17, OUT, 0.92); h.plank(V(-0.58, 2.26, 0), V(0.58, 2.26, 0), 0.11, 0.17, OUT, 0.92); },
  gable: h => { boards(h, -1, 1, 0.04, x => 1 - x); h.plank(V(-1, 0.07, 0), V(1, 0.07, 0), 0.15, 0.14, OUT, 0.92); h.plank(V(-0.93, 0, 0), V(-0.93, 1.9, 0), 0.14, 0.14, OUT, 0.92); h.plank(V(-1.02, 1.93, 0), V(0.96, -0.05, 0), 0.15, 0.15, OUT, 0.92); },
  post: h => h.stick('hPost', 3, V(0, 0, 0), V(0, WT, 0), 1.05),
  postS: h => h.stick('hPost', 3, V(0, 0, 0), V(0, WH2, 0), 1.05),
  beam: h => h.stick('hPost', 3, V(-1.03, 0, 0), V(1.03, 0, 0), 1.0),
  rake: h => h.stick('hPost', 3, V(-1.02, -0.02, 0), V(1.02, 2.02, 0), 0.95),
  roof: h => slope(h, 2),
  roofS: h => slope(h, 1),
  ridge: h => { h.stick('hPost', 3, V(-1.03, -0.02, 0), V(1.03, -0.02, 0), 0.9); for (const s of [-1, 1]) for (let c = 0; c < 2; c++) { const m = new THREE.Matrix4().makeBasis(V(0, -0.66, s * 0.74).multiplyScalar(0.62), V(0, 0.74, s * 0.66).multiplyScalar(1.05), V(-s * 0.53 * 2, 0, 0)); m.setPosition(c - 0.5, 0.22, -s * 0.04); h.part('hThatch_' + (1 + (h.R() * 4 | 0)), m, 0.9, 0.05); } for (const x of [-0.5, 0.5]) for (const s of [-1, 1]) h.stick('hPost', 3, V(x, 0.62, -s * 0.16), V(x, -0.18, s * 0.60), 0.4); },
  stair: h => { for (const x of [-0.46, 0.46]) h.plank(V(x, -0.10, 1.22), V(x, WT - 0.08, -1.2), 0.26, 0.06, V(1, 0, 0), 0.9); for (let i = 1; i <= 11; i++) { const y = i * WT / 11 - 0.03, z = 1.2 - (i - 0.45) * 2.4 / 11; h.plank(V(-0.45, y, z), V(0.45, y, z), 0.24, 0.05, UP); } },
  fence: h => { for (const x of [-0.98, 0.98]) h.stick('hPost', 3, V(x, -0.25, 0), V(x + 0.02, 1.12, 0.01), 0.66, [1.5, 1.9, 2.4]); for (const y of [0.42, 0.86]) h.stick('hPost', 3, V(-1.12, y, 0.07), V(1.12, y + 0.03, 0.07), 0.44, [1.5, 1.9, 2.4]); },
  found: h => { h.box(0, -0.5, 0, 2, 1, 2, '#8d877f'); }, roofT: h => slope(h, 2), rail: h => { for (const x of [-0.93, 0, 0.93]) h.stick('hPost', 3, V(x, 0, 0), V(x, 1, 0), 0.6); h.stick('hPost', 3, V(-1, 0.98, 0), V(1, 0.98, 0), 0.6); },
  wattle: h => { h.box(0, 0.55, 0, 2, 1.1, 0.06, '#7a6040'); }, stoneW: h => { h.box(0, 0.5, 0, 2, 1, 0.5, '#8d877f'); }, torch: h => { h.stick('hPost', 3, V(0, 0, 0), V(0, 1.55, 0), 0.5); }, seat: h => { h.plank(V(-0.7, 0.46, 0), V(0.7, 0.46, 0), 0.32, 0.06, UP); for (const x of [-0.5, 0.5]) h.stick('hPost', 3, V(x, 0, 0), V(x, 0.44, 0), 0.5); }
};
