// The frame's profile (2026-11-30): writes dist/game-prof.html (not committed, in .gitignore), the built game with every
// function of its page's own scope, and the methods of the modules it draws with, wrapped in a timer. Run `npm run build`
// first, then `node tools/prof.js`.
//
// In the pane (the workbench server, 1920 by 1080, ?mute=1 and any ?scene=):
//   1. open http://localhost:8765/dist/game-prof.html?scene=south&mute=1 and wait for it
//   2. window.__rnow = performance.now.bind(performance);          (the real clock: drive.js fakes performance.now)
//      load tools/visual/drive.js, wait 150 ms, H2.drop(), then document.write the page again (as drive.js says)
//   3. __wrapW()                                                    (the world's own methods, once it exists)
//   4. go where it is slow, H2.step(200) to let the ground bake, wait real seconds for the people's sheets, then:
//      for (k in __PR) __PR[k].n = __PR[k].t = __PR[k].s = 0; H2.step(120);
//      and read __PR: n calls, t the time with what it calls, s its own time (all over the 120 frames, in ms).
// The wrapper costs a little a call, so a function called ten thousand times a frame reads dearer than it is: check a
// fix on the plain page (time H2.step(150) with __rnow). The things drawn in the y-sorted list are closures with no
// name: wrap Combat.api.scene.items in the page and time each item's f by the first words of its source.
// A Battle or a reset reloads the page: do not press those rows while driving.
const fs = require('fs'), path = require('path');
const R = path.join(__dirname, '..');
const tpl = fs.readFileSync(path.join(R, 'templates/game.html'), 'utf8').replace(/\r\n/g, '\n');
const names = Array.from(new Set(Array.from(tpl.matchAll(/function\s+([A-Za-z_$][\w$]*)\s*\(/g)).map(m => m[1])));
let page = fs.readFileSync(path.join(R, 'dist/game.html'), 'utf8');
const tail = '  requestAnimationFrame(frame);\n})();';
const at = page.lastIndexOf(tail);
if (at < 0) throw new Error('the end of the game page was not found: has its last line changed?');
const skip = new Set(['frame', 'frame1']);
let code = '\n  window.__PR = {}; var __now = window.__rnow || function () { return performance.now(); };\n' +
  '  window.__wrap = function (n, f) { if (typeof f !== "function" || f.__w) return f; var r = __PR[n] = { n: 0, t: 0, s: 0 }; var wf = function () { var t0 = __now(), up = window.__cur; window.__cur = r; var c0 = r.c || 0; r.c = 0; try { return f.apply(this, arguments); } finally { var dt = __now() - t0; r.n++; r.t += dt; r.s += dt - r.c; r.c = c0; window.__cur = up; if (up) up.c = (up.c || 0) + dt; } }; wf.prototype = f.prototype; wf.__w = 1; for (var k in f) if (Object.prototype.hasOwnProperty.call(f, k)) wf[k] = f[k]; return wf; };\n';
// a name that is only an inner function throws on the read and is left alone; one the window has (open, focus) is left alone too
names.forEach(n => { if (skip.has(n)) return; code += '  try { if (typeof window.' + n + ' === "undefined") ' + n + ' = __wrap("' + n + '", ' + n + '); } catch (e) {}\n'; });
code += '  window.__wrapObj = function (nm, o) { if (!o) return; for (var k in o) { try { if (typeof o[k] === "function" && !/^[A-Z]/.test(k)) o[k] = __wrap(nm + "." + k, o[k]); } catch (e) {} } };\n';
code += '  [' + ['Build', 'Gather', 'Sprites', 'Sea', 'Ruin', 'Weather', 'Sun', 'Hird', 'Nav', 'kit', 'Ambient'].map(m => '["' + m + '", typeof ' + m + ' !== "undefined" && ' + m + ']').join(', ') + ', ["Combat", Combat], ["scene", Combat.api.scene], ["api", Combat.api]].forEach(function (q) { __wrapObj(q[0], q[1]); });\n';
code += '  window.__wrapW = function () { __wrapObj("w", w); };\n';
page = page.slice(0, at) + code + page.slice(at);
fs.writeFileSync(path.join(R, 'dist/game-prof.html'), page);
console.log('dist/game-prof.html written: ' + names.length + ' names wrapped');
