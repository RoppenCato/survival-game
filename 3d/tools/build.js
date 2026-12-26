/* One self-contained page, dist/island3d.html: it opens from disk with a double click (no server, nothing fetched). The data (models,
   the land, the sound) lies in it packed, a block of text each, and is unpacked before the page's own script runs. */
const fs = require('fs'), path = require('path'), zlib = require('zlib'), R = path.join(__dirname, '..');
require('./bake.js');
const packs = {}, pack = { name: 'pack', setup(b) { b.onLoad({ filter: /\.(bin|glb|mp3)$/ }, a => { const n = path.basename(a.path); packs[n] = a.path; return { contents: 'export default globalThis.__DATA[' + JSON.stringify(n) + '];', loader: 'js' }; }); } };
require('esbuild').build({ entryPoints: [path.join(R, 'src/main.js')], bundle: true, write: false, format: 'iife', minify: !process.argv.includes('--dev'), target: 'es2022', legalComments: 'eof', plugins: [pack], loader: { '.json': 'json' } }).then(r => {
  const page = fs.readFileSync(path.join(R, 'src/page.html'), 'utf8'), out = path.join(R, '..', 'dist', 'island3d.html'), app = r.outputFiles[0].text;
  const block = (n, b) => '<script type="text/plain" data-pack="' + n + '">' + zlib.gzipSync(b, { level: 9 }).toString('base64') + '</script>\n';
  const blocks = Object.keys(packs).sort().map(n => block(n, fs.readFileSync(packs[n]))).join('') + block('app', Buffer.from(app));
  const load = `globalThis.__DATA = {}; (async () => { const L = [...document.querySelectorAll('script[data-pack]')]; await Promise.all(L.map(async s => { const t = atob(s.textContent), b = new Uint8Array(t.length); for (let i = 0; i < t.length; i++) b[i] = t.charCodeAt(i); s.remove(); __DATA[s.dataset.pack] = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); })); const a = document.createElement('script'); a.textContent = new TextDecoder().decode(__DATA.app); delete __DATA.app; document.body.append(a); })();`;
  const at = page.lastIndexOf('<script', page.indexOf('/*APP*/')); fs.writeFileSync(out, page.slice(0, at) + blocks + page.slice(at).replace('/*APP*/', () => load));
  console.log(out, (fs.statSync(out).size / 1e6).toFixed(1), 'MB');
}).catch(e => { console.error(e); process.exit(1); });
