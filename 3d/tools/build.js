/* One self-contained page, dist/island3d.html: it opens from disk with a double click (no server, nothing fetched). */
const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..');
require('./bake.js');
const r = require('esbuild').buildSync({ entryPoints: [path.join(R, 'src/main.js')], bundle: true, write: false, format: 'iife', minify: !process.argv.includes('--dev'), target: 'es2022', legalComments: 'eof', loader: { '.bin': 'binary', '.glb': 'binary', '.mp3': 'binary', '.json': 'json' } });
const html = fs.readFileSync(path.join(R, 'src/page.html'), 'utf8'), out = path.join(R, '..', 'dist', 'island3d.html');
fs.writeFileSync(out, html.replace('/*APP*/', () => r.outputFiles[0].text.replace(/<\/script/gi, '<\\/script')));
console.log(out, (fs.statSync(out).size / 1e6).toFixed(1), 'MB');
