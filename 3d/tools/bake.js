/* Packs what the page needs: the island out of the game's own world (data/world-raw.json, a dump of the real game's world of
   2026-12-26) and the chosen models (tools/export_props.py's files) into data/island.json, data/island.bin and data/models.*. */
const fs = require('fs'), path = require('path'), D = path.join(__dirname, '..', 'data');
const raw = JSON.parse(fs.readFileSync(path.join(D, 'world-raw.json'))), n = raw.n, G = 720;
const e = Int16Array.from(raw.e), g = new Uint8Array(G * G);
for (const k in raw.ground) { const [x, y] = k.split(',').map(Number), i = x - raw.x0 * 4, j = y - raw.y0 * 4; if (i >= 0 && j >= 0 && i < G && j < G) g[j * G + i] = raw.ground[k]; }
const grid = Uint8Array.from(raw.g), fe = Int16Array.from(raw.far.e), fm = Uint8Array.from(raw.far.mt, v => Math.round(v * 60));
const parts = [e, fe, grid, g, fm], offs = []; let o = 0; const bufs = parts.map(p => { const b = Buffer.from(p.buffer, p.byteOffset, p.byteLength); offs.push([o, p.length]); o += b.length; const pad = (4 - o % 4) % 4; o += pad; return Buffer.concat([b, Buffer.alloc(pad)]); });
fs.writeFileSync(path.join(D, 'island.bin'), Buffer.concat(bufs));
let arnor = []; (function f(q) { if (q && typeof q === 'object') { if (q.id === 'line.arnor.meet' && q.lines) arnor = q.lines; for (const k in q) f(q[k]); } })(JSON.parse(fs.readFileSync(path.join(D, '../../assets/lore/lore.json'))));
const m = v => Math.round((v) * 1000) / 1000, X = u => m((u / 32 - 1176) * 1.5), Z = u => m((u / 32 - 1597) * 1.5);
fs.writeFileSync(path.join(D, 'island.json'), JSON.stringify({ offs, n, G, x0: raw.x0, y0: raw.y0, far: { s: raw.far.s, x0: raw.far.x0, y0: raw.far.y0, w: raw.far.w, h: raw.far.h }, P: [X(raw.P[0]), Z(raw.P[1])],
  props: raw.props.map(p => [p.name, X(p.x), Z(p.y), p.v || 0, p.s]), items: raw.items.map(p => [p.name, X(p.x), Z(p.y), p.cold ? 1 : 0]), H: raw.H, V: raw.V, floors: raw.floors, posts: raw.posts, arnor }));
const WANT = { trees: /./, plants: /^(bush|berryBush|juniper|heather|fern|tallGrass|mushrooms|reeds)/, rocks: /./, wreck: /./, steading: /^(graveMound|graveThorgunna|trailStone|charredBeam|burntHeap|brokenDoor|haystack_1|fishWeir)/, camp: /^(dryingRack|woodpile|choppingBlock|logSeat|cart|well|trough)/,
  furniture: /^(chest|table|bench|barrel|crate)$/, benches: /^workbench/, yard: /^quern/, strawbed: /^strawBed$/, butcher: /./, ch1b: /^(fallenTree_1|wildHerbs|driftwood|kelpHeap)/, ch1fix: /^(netTangle|char|roofTree|ashHeap)/, campfire: /./, hearth: /./ };
const out = {}, blobs = []; let at = 0;
for (const f in WANT) { const J = JSON.parse(fs.readFileSync(path.join(D, f + '.json'))), B = fs.readFileSync(path.join(D, f + '.bin'));
  for (const k in J) { if (!WANT[f].test(k)) continue; const P = J[k], L = P.lods[0].t === (P.lods[1] || {}).t ? P.lods.slice(0, 1) : P.lods;
    out[k] = { box: P.box, lods: L.map(l => { const v = B.subarray(l.vo, l.vo + l.v * 16), ix = new Uint32Array(l.t * 3); for (let i = 0; i < ix.length; i++) ix[i] = B.readUInt32LE(l.io + i * 4); const ib = l.v < 65536 ? Buffer.from(Uint16Array.from(ix).buffer) : Buffer.from(ix.buffer);
      const r = { v: l.v, t: l.t, q: l.q, vo: at, io: at + v.length, w: l.v < 65536 ? 2 : 4 }; const pad = (4 - (v.length + ib.length) % 4) % 4; blobs.push(v, ib, Buffer.alloc(pad)); at += v.length + ib.length + pad; return r; }) }; } }
fs.writeFileSync(path.join(D, 'models.bin'), Buffer.concat(blobs)); fs.writeFileSync(path.join(D, 'models.json'), JSON.stringify(out));
console.log('pieces', Object.keys(out).length, 'models', (at / 1e6).toFixed(2), 'MB; arnor', arnor.length, 'lines');
