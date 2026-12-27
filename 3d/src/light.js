/* Daylight under a roof. Round the hero lies a small map of how much of the sky each spot sees: all of it in the open, and under a
   roof what runs in through doors, windows and gaps, from square to square, stopped by the walls. The shaders read it (src/shade.js),
   so a room is bright at its door and dark in its corners, in the houses that stand and in what he builds himself. */
import * as THREE from 'three';
import { U } from './shade.js';
import { walls, roofOver } from './houses.js';
import * as B from './build.js';
const N = 112, C = 0.5, S = N * C, px = new Float32Array(N * N * 4), tex = new THREE.DataTexture(px, N, N, THREE.RGBAFormat, THREE.FloatType); tex.minFilter = tex.magFilter = THREE.LinearFilter; for (let i = 0; i < px.length; i++) px[i] = i % 4 === 2 ? 0 : 1; tex.needsUpdate = true;
U.room.value = tex; U.roomAt.value.set(-1e4, -1e4, S);
let bx = 1e9, bz = 1e9, by = 1e9, key = '', wait = 0; const cov = new Uint8Array(N * N), top = new Float32Array(N * N), wx = new Float32Array(N * N), wz = new Float32Array(N * N); let L = new Float32Array(N * N), M = new Float32Array(N * N);
function lay(hx, hy, hz) { bx = hx; by = hy; bz = hz; const ox = (Math.floor(hx / C) - N / 2) * C, oz = (Math.floor(hz / C) - N / 2) * C, at = i => [ox + (i % N + 0.5) * C, oz + ((i / N | 0) + 0.5) * C]; cov.fill(0); top.fill(-99); wx.fill(1); wz.fill(1); let any = 0;
  for (let i = 0; i < N * N; i++) { const [x, z] = at(i), r = roofOver(x, z); if (r < 1e8) { cov[i] = 1; top[i] = r; any++; } }
  const seen = new Set(); for (const p of B.pieces) if (/^(roof|floor|found|ridge)/.test(p.k) && p.y > hy + 1.5 && Math.abs(p.x - hx) < S / 2 - 2 && Math.abs(p.z - hz) < S / 2 - 2) { const ci = Math.floor((p.x - ox) / C), cj = Math.floor((p.z - oz) / C); for (let j = -3; j <= 3; j++) for (let i = -3; i <= 3; i++) { const q = (cj + j) * N + ci + i; if (seen.has(q)) continue; seen.add(q); const [x, z] = at(q), r = B.ceil(x, z, hy + 0.4); if (r < 1e8) { cov[q] = 1; top[q] = r; any++; } } }
  if (any) { /* a wall between two squares lets nothing through; a window about half */
    for (const w of walls) { const y0 = w.y0 ?? -99; if (y0 > hy + 1.2 || w.y < hy + 1.2 || Math.abs(w.ax - hx) > S / 2 || Math.abs(w.az - hz) > S / 2) continue; const dx = w.bx - w.ax, dz = w.bz - w.az, len = Math.hypot(dx, dz), n = Math.ceil(len / 0.12); for (let i = 0; i <= n; i++) { const x = (w.ax + dx * i / n - ox) / C - 0.5, z = (w.az + dz * i / n - oz) / C - 0.5; if (Math.abs(dx) >= Math.abs(dz) * 0.4) { const a = Math.round(x), b = Math.floor(z); if (a >= 0 && a < N && b >= 0 && b < N) wz[b * N + a] = 0; } if (Math.abs(dz) >= Math.abs(dx) * 0.4) { const a = Math.floor(x), b = Math.round(z); if (a >= 0 && a < N && b >= 0 && b < N) wx[b * N + a] = 0; } } }
    const list = []; for (let i = 0; i < N * N; i++) { L[i] = cov[i] ? 0 : 1; const x = i % N, y = i / N | 0; if (cov[i] && x && y && x < N - 1 && y < N - 1) list.push(i); }
    for (let k = 0; k < 34; k++) { for (const i of list) { const a = wx[i - 1], b = wx[i], c = wz[i - N], d = wz[i], n = a + b + c + d; M[i] = n ? 0.955 * (L[i - 1] * a + L[i + 1] * b + L[i - N] * c + L[i + N] * d + (4 - n) * L[i]) / 4 : 0; } for (const i of list) L[i] = M[i]; }
    for (let i = 0; i < N * N; i++) { let t = top[i]; if (!cov[i]) { const x = i % N, y = i / N | 0; for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) { const q = (y + b) * N + x + a; if (x + a >= 0 && x + a < N && y + b >= 0 && y + b < N && cov[q]) t = Math.max(t, top[q]); } } px[i * 4] = L[i]; px[i * 4 + 1] = t; px[i * 4 + 2] = cov[i]; } } else for (let i = 0; i < N * N; i++) { px[i * 4] = 1; px[i * 4 + 1] = -99; px[i * 4 + 2] = 0; }
  tex.needsUpdate = true; U.roomAt.value.set(ox, oz, S); }
/* laid again when he has gone some way, and when a wall, a door or a roof changes */
export function tick(dt, h) { if ((wait -= dt) > 0) return; wait = 0.15; const k = walls.length + ',' + B.pieces.length + ',' + B.pieces.reduce((a, p) => a + (p.open ? p.id : 0), 0); if (k !== key || Math.hypot(h.p.x - bx, h.p.z - bz) > 7 || Math.abs(h.p.y - by) > 1.6) { key = k; lay(h.p.x, h.p.y, h.p.z); } }
export const at = (x, z) => { const i = Math.floor((x - U.roomAt.value.x) / C), j = Math.floor((z - U.roomAt.value.y) / C); return i < 0 || j < 0 || i >= N || j >= N ? 1 : px[(j * N + i) * 4]; };
