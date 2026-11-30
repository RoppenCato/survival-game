// Renders south.png: the chart of the south's great island (World.SOUTH), its terraces and slopes.
// Run from the project root:  node tools/visual/south.js [seed]
const { createCanvas } = require('@napi-rs/canvas'); const fs = require('fs');
global.__mk = (w, h) => createCanvas(w, h);
const S = require('../../src/stylelab.js'), World = require('../../src/world.js');
const kit = S.kit; kit.setup(kit.STYLE);
const WHICH = process.argv[3] === 'north' ? 'NORTH' : 'SOUTH', seed = +process.argv[2] || 25, T = 32;   // node tools/visual/south.js 25 north: the north's cold land
const spec = { isle: 160, isle0: 120, noDock: true, count: 2, dir: 0.1, gap: 240, gapVar: 0.3, skerries: 1, rough: 1, beach: 4.5, hue: 0, waves: 0.75, foam: 1.05, seed };
for (const k in World[WHICH].spec) spec[k] = World[WHICH].spec[k]; spec.count = World[WHICH].spec.layout.length; spec.bigGap = null;
const t0 = Date.now(), w = World.make(kit, spec); console.log('made', w.GW + 'x' + w.GH, 'in', Date.now() - t0, 'ms; ramps', w.mt ? w.mt.ramps.map(r => r.n + '@' + Math.round(r.ex / T) + ',' + Math.round(r.ey / T) + (r.street ? ' street' : r.gap ? ' gap' : '')).join(' | ') : 'none');
const PX = 1400, ch = w.chart(PX), sc = PX / Math.max(w.GW, w.GH), cv = createCanvas(Math.ceil(w.GW * sc), Math.ceil(w.GH * sc)), c = cv.getContext('2d');
c.drawImage(ch, 0, 0, w.GW * sc, w.GH * sc);
// the levels, over the chart
for (let ty = 0; ty < w.GH; ty++) for (let tx = 0; tx < w.GW; tx++) { const cell = w.cellAt((tx + 0.5) * T, (ty + 0.5) * T), L = cell & 3; if (!cell) continue; c.fillStyle = (cell & w.M_RAMP) ? 'rgba(255,220,60,0.9)' : (cell & w.M_FACE) ? 'rgba(60,50,45,0.85)' : (cell & w.M_BLOCK) ? 'rgba(90,80,70,0.7)' : L === 2 ? 'rgba(235,235,225,0.55)' : L === 1 ? 'rgba(190,175,140,0.5)' : null; if (c.fillStyle && (L || (cell & 60))) c.fillRect(tx * sc, ty * sc, sc + 0.5, sc + 0.5); }
const q = w.isles[1]; c.strokeStyle = '#fff'; c.lineWidth = 1.5; c.font = '11px sans-serif'; c.fillStyle = '#fff';
(World[WHICH].wards || []).forEach(p => { const A = require('../../src/village.js').ARCH[p.arch].site; c.strokeRect((q.x + p.x - A[0] / 2) * sc, (q.y + p.y - A[1] / 2) * sc, A[0] * sc, A[1] * sc); c.fillText(p.arch, (q.x + p.x - A[0] / 2) * sc + 3, (q.y + p.y) * sc); });
(World[WHICH].places || []).forEach(p => { if (p.isle) return; const A = require('../../src/village.js').ARCH[p.arch].site; c.strokeStyle = '#ffd34d'; c.strokeRect((q.x + p.x - A[0] / 2) * sc, (q.y + p.y - A[1] / 2) * sc, A[0] * sc, A[1] * sc); c.fillText(p.tag, (q.x + p.x - A[0] / 2) * sc + 3, (q.y + p.y) * sc); });
fs.writeFileSync(WHICH.toLowerCase() + '.png', cv.toBuffer('image/png')); console.log('wrote ' + WHICH.toLowerCase() + '.png', cv.width, cv.height, 'cave', w.mt && w.mt.cave ? JSON.stringify(w.mt.cave).slice(0, 160) : 'none');
