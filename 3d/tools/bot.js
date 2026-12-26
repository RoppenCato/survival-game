/* hands for the page: real key and mouse events, frames stepped by hand (see tools/play0.js) */
window.BOT = (() => { const G = window.I3, h = () => G.hero, v = () => G.view, P = G.Play, F = 1 / 30, C = G.R.domElement; let n = 0; const wait = ms => new Promise(r => setTimeout(r, ms)), log = [];
  const key = (code, t = 'keydown') => window.dispatchEvent(new KeyboardEvent(t, { code, bubbles: true, cancelable: true })), tap = c => { key(c); key(c, 'keyup'); }, btn = (b, t = 'mousedown') => (t === 'mousedown' ? C : window).dispatchEvent(new MouseEvent(t, { button: b, bubbles: true, cancelable: true }));
  const step = async (k = 1, dt = F) => { for (let i = 0; i < k; i++) { G.frame(dt); if (++n % 40 === 0) await wait(0); } }, secs = s => step(Math.round(s / F)), S = () => P.S, D = (x, z) => Math.hypot(h().p.x - x, h().p.z - z), look = (x, z) => { v().yaw = Math.atan2(x - h().p.x, z - h().p.z); };
  /* runs to a place, round what is in the way */
  const go = async (x, z, r = 1.2, o = {}) => { let was = 1e9, stuck = 0, side = 1, t = 0; key('KeyW'); if (o.run) key('ShiftLeft'); while (D(x, z) > r && t < (o.max || 40)) { look(x, z); if (stuck > 0) { v().yaw += side * 1.25; stuck -= F; } await step(); t += F; if (Math.round(t / F) % 12 === 0) { const d = D(x, z); if (d > was - 0.35 && stuck <= 0) { stuck = 0.5 + Math.random() * 1.1; if (Math.random() < 0.45) side = -side; if (Math.random() < 0.3) tap('Space'); } was = d; } if (o.until && o.until()) break; } key('KeyW', 'keyup'); key('ShiftLeft', 'keyup'); await step(2); return D(x, z) <= r; };
  /* E on what the prompt says, if it says it */
  const use = async re => { const a = P.what(); if (!a || !re.test(a.label)) { return false; } tap('KeyE'); await step(2); return true; };
  const idle = async (m = 6) => { let t = 0; while (h().one && t < m) { await step(); t += F; } };
  const near = f => G.T.grow.filter(g => !g.off && f(g)).sort((a, b) => D(a.x, a.z) - D(b.x, b.z));
  return { key, tap, btn, step, secs, S, D, look, go, use, idle, near, wait, log, P, h, v, F }; })();
