/* Packs what the page needs: the island out of the game's own world (data/world-raw.json, a dump of the real game's world of
   2026-12-26) and the chosen models (tools/export_props.py's files) into data/island.json, data/island.bin and data/models.*. */
const fs = require('fs'), path = require('path'), D = path.join(__dirname, '..', 'data');
const raw = JSON.parse(fs.readFileSync(path.join(D, 'world-raw.json'))), n = raw.n, G = 720;
const e = Int16Array.from(raw.e), g = new Uint8Array(G * G);
for (const k in raw.ground) { const [x, y] = k.split(',').map(Number), i = x - raw.x0 * 4, j = y - raw.y0 * 4; if (i >= 0 && j >= 0 && i < G && j < G) g[j * G + i] = raw.ground[k]; }
const grid = Uint8Array.from(raw.g), fe = Int16Array.from(raw.far.e), fm = Uint8Array.from(raw.far.mt, v => Math.round(v * 60));
const parts = [e, fe, grid, g, fm], offs = []; let o = 0; const bufs = parts.map(p => { const b = Buffer.from(p.buffer, p.byteOffset, p.byteLength); offs.push([o, p.length]); o += b.length; const pad = (4 - o % 4) % 4; o += pad; return Buffer.concat([b, Buffer.alloc(pad)]); });
fs.writeFileSync(path.join(D, 'island.bin'), Buffer.concat(bufs));
/* Arnor's words and the quests' pages, by the lore's own ids */
const LORE = JSON.parse(fs.readFileSync(path.join(D, '../../assets/lore/lore.json'))), lore = {}; for (const e of LORE.entries) if (/^line\.arnor\.(meet|deer|supper|teach|taught|shore|graves|evening|wait\.(meat|deer|no-walls))$|^line\.(arnor\.(arrive|settle|home|stone|loom)|aslak|hogni|cave|folk|year|rune|blot|fisherman|jorunn|eadric|ruin|gamli|altar)|^rumour\.(old-man|flint|flax|aslak|saltvik|tangholm|ulfarstad|roseroot|almey|troll-cave)|^quest\.(shore|sail-east|arnor\.(house|meat|deer|boat)|aslak|village)/.test(e.id)) lore[e.id] = e.lines ? e.lines.map(q => q.replace(/ᛘ/g, '')) : { title: e.title, book: e.book, more: e.book_more };
const m = v => Math.round((v) * 1000) / 1000, X = u => m((u / 32 - 1176) * 1.5), Z = u => m((u / 32 - 1597) * 1.5);
fs.writeFileSync(path.join(D, 'island.json'), JSON.stringify({ offs, n, G, x0: raw.x0, y0: raw.y0, far: { s: raw.far.s, x0: raw.far.x0, y0: raw.far.y0, w: raw.far.w, h: raw.far.h }, P: [X(raw.P[0]), Z(raw.P[1])],
  props: raw.props.map(p => [p.name, X(p.x), Z(p.y), p.v || 0, p.s]), items: raw.items.map(p => [p.name, X(p.x), Z(p.y), p.cold ? 1 : 0]), H: raw.H, V: raw.V, floors: raw.floors, posts: raw.posts, lore }));
const WANT = { trees: /./, plants: /./, rocks: /./, cliffs: /./, gear: /./, frame: /./, kraken: /./, ship: /./, hand: /./, build: /./, ch1nature: /./, ch1gear: /./, ch1village: /./, ch1ship: /./ }; for (const f in WANT) if (!fs.existsSync(path.join(D, f + '.json')) || !fs.existsSync(path.join(D, f + '.bin'))) delete WANT[f];
const LOW = fs.existsSync(path.join(D, 'low.json')) ? JSON.parse(fs.readFileSync(path.join(D, 'low.json'))) : {}, LOWB = LOW && fs.existsSync(path.join(D, 'low.bin')) ? fs.readFileSync(path.join(D, 'low.bin')) : null;
const out = {}, blobs = []; let at = 0;
/* TRY = a folder with some models made anew: they take the place of their like, to be looked at before the whole set is made */
const TRY = process.env.TRY, SETS = Object.keys(WANT).map(f => [D, f]).concat(TRY ? Object.keys(WANT).filter(f => fs.existsSync(path.join(TRY, f + '.json'))).map(f => [TRY, f]) : []), isNew = {}; if (TRY) for (const [d, f] of SETS) if (d === TRY) for (const k in JSON.parse(fs.readFileSync(path.join(d, f + '.json')))) isNew[k] = 1;
for (const [d, f] of SETS) { const J = JSON.parse(fs.readFileSync(path.join(d, f + '.json'))), B = fs.readFileSync(path.join(d, f + '.bin')); if (d === D) for (const k in J) if (isNew[k]) delete J[k];
  for (const k in J) { if (!WANT[f].test(k)) continue; const P = J[k], L = P.lods[0].t === (P.lods[1] || {}).t ? P.lods.slice(0, 1) : P.lods;
    /* the light copy of one that has only its full one (tools/sculpt/low.py), as long as it is of this very model */ const lw = L.length === 1 && LOW[k] && LOW[k].of === L[0].t ? LOW[k] : null; if (lw) L.push({ ...lw, B: LOWB });
    out[k] = { box: P.box, ...(lw ? { low: 1 } : {}), lods: L.map(l => { const S = l.B || B, v = S.subarray(l.vo, l.vo + l.v * 16), ix = new Uint32Array(l.t * 3); for (let i = 0; i < ix.length; i++) ix[i] = S.readUInt32LE(l.io + i * 4); const ib = l.v < 65536 ? Buffer.from(Uint16Array.from(ix).buffer) : Buffer.from(ix.buffer);
      const r = { v: l.v, t: l.t, q: l.q, vo: at, io: at + v.length, w: l.v < 65536 ? 2 : 4 }; const pad = (4 - (v.length + ib.length) % 4) % 4; blobs.push(v, ib, Buffer.alloc(pad)); at += v.length + ib.length + pad; return r; }) }; } }
fs.writeFileSync(path.join(D, 'models.bin'), Buffer.concat(blobs)); fs.writeFileSync(path.join(D, 'models.json'), JSON.stringify(out));
console.log('pieces', Object.keys(out).length, 'models', (at / 1e6).toFixed(2), 'MB; lore', Object.keys(lore).length);

/* the pictures and letters of the screens, as text the page can use at once */
const A = path.join(D, '../../assets'), uri = (f, m) => 'data:' + m + ';base64,' + fs.readFileSync(path.join(A, f)).toString('base64'), ui = { ico: {}, hud: {}, font: {} };
for (const k of ['angelica', 'angelicaBroth', 'boarStew', 'cookedMeat', 'fish', 'fishSoup', 'flax', 'flint', 'grilledFish', 'healingDrink', 'meat', 'mushroom', 'rope', 'roseroot', 'sailcloth', 'salt', 'smokedFish', 'snakeBlood', 'venisonBerries', 'wolfPelt', 'wood', 'stone', 'fiber', 'berries', 'leather', 'sinew', 'antler', 'boarMeat', 'venison', 'roastBoar', 'roastVenison']) ui.ico[k] = uri('sprites/icons/' + k + '.png', 'image/png');
for (const k of ['plaque', 'slot_square', 'slot_square_chosen', 'vellum_tile', 'wood_tile', 'map_rim', 'map_hero', 'button', 'button_hover', 'sketch_head', 'sketch_cloak', 'sketch_chest', 'sketch_legs', 'sketch_feet', 'sketch_shield', 'sketch_quiver', 'stat_heart']) ui.hud[k] = uri('hud/' + k + '.png', 'image/png');
ui.font.n = uri('fonts/alegreya-latin.woff2', 'font/woff2'); ui.font.i = uri('fonts/alegreya-italic-latin.woff2', 'font/woff2'); fs.writeFileSync(path.join(D, 'ui.json'), JSON.stringify(ui));
