/* The sounds of what he does (tools/sounds.js picked them out of the game's own); `say(name, how loud, how high)`. */
import SJ from '../data/sounds.json';
import SB from '../data/sounds.bin';
let AC = null, out = null, vol = 0.8; const bufs = {}, last = {};
export function wake(ac) { AC = ac; out = AC.createGain(); out.gain.value = vol; out.connect(AC.destination); for (const k in SJ) { bufs[k] = []; for (const [o, n] of SJ[k].f) AC.decodeAudioData(SB.buffer.slice(SB.byteOffset + o, SB.byteOffset + o + n)).then(b => bufs[k].push(b)).catch(() => {}); } }
export function loud(v) { vol = v; if (out) out.gain.value = v; }
export const heard = [];   /* what was asked for lately, for the tests */
export function say(name, v = 1, rate = 1) { heard.push(name); if (heard.length > 60) heard.shift(); if (!AC || !vol || !bufs[name] || !bufs[name].length) return; const L = bufs[name]; let i = Math.random() * L.length | 0; if (i === last[name] && L.length > 1) i = (i + 1) % L.length; last[name] = i; const s = AC.createBufferSource(), g = AC.createGain(); s.buffer = L[i]; s.playbackRate.value = rate * (0.95 + Math.random() * 0.1); g.gain.value = Math.min(1.4, v * SJ[name].g); s.connect(g); g.connect(out); s.start(); }
