/* a small house laid with the building pieces, for pictures and the test: gives what stands and how firmly */
(() => { const B = I3.B, X = window.HX ?? 14, Z = window.HZ ?? 20, H = Math.PI / 2, bad = []; B.clear(); let y = -9; for (let i = -3; i <= 3; i++) for (let j = -4; j <= 4; j++) y = Math.max(y, I3.height(X + i, Z + j)); y += 0.16;
const P = (k, x, h, z, a = 0) => { const p = B.place(k, X + x, y + h, Z + z, a); if (!p) bad.push([k, x, h, z]); return p; };
for (const x of [-1, 1]) for (const z of [-2, 0, 2]) P('floor', x, 0, z);
P('door', -1, 0, 3); P('window', 1, 0, 3); P('daub', -1, 0, -3); P('daub', 1, 0, -3);
for (const s of [-1, 1]) [-2, 0, 2].forEach((z, i) => P(i === 1 && s === 1 ? 'window' : 'daub', 2 * s, 0, z, H));
for (const z of [-3, 3]) { P('gable', 1, 2, z, 0); P('gable', -1, 2, z, Math.PI); }
P('post', 0, 0, -1); P('post', 0, 2, -1); P('beam', 0, 4, -2, H); P('beam', 0, 4, 0, H); P('beam', 0, 4, 2, H);
for (const z of [-2, 0, 2]) { P('roof', 1, 2, z, H); P('roof', -1, 2, z, -H); P('ridge', 0, 4, z, H); }
P('bed', 1.3, 0, -1.9, 0); P('table', 1.1, 0, 1.6, H); P('chest', -1.4, 0, -2.4, 0); P('barrel', -1.5, 0, -0.6, 0); P('hearth', 1.5, -0.12, 6, 0);
for (let i = 0; i < 3; i++) P('fence', -3 + i * 2, -0.16, 9, 0); P('stair', -1, -2, 4.0);
if (window.DOOR) B.swing(B.pieces.find(p => p.k === 'door'));
return { y, n: B.pieces.length, bad, hold: Object.fromEntries(B.pieces.map(p => [p.k, Math.round(p.h)])) }; })()
