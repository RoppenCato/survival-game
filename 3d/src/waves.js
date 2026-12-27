/* The sea's height at a place and a moment, one sum for everything: the water's shader draws it (WAVE below, the same numbers), and the swimmer, the
   boat, the floating trunks and whatever falls in the water ride on it. A swell out of the west that dies in the shallows, and waves that come in
   along the shore, rise, break and run up the sand and back. Every number is mine. */
import { height, coast, fresh, ss } from './land.js';
export const time = { value: 0 }, sea = { value: 1 };   /* how high the swell runs: the weather's (src/sky.js) */
/* the swell: way (x, z), length, height (metres), where it begins */
const G = 9.81, SW = [[0.94, 0.34, 17, 0.150, 0], [0.77, -0.64, 10.5, 0.085, 1.3], [0.30, 0.95, 6.3, 0.040, 4.1], [0.99, -0.10, 3.9, 0.020, 2.2]].map(([x, z, l, a, p]) => { const k = 6.28318 / l; return { x: x * k, z: z * k, w: Math.sqrt(G * k), a, p }; });
/* the shore's waves: k (7 m from crest to crest), w (one every 4.6 s), how high they stand at 4 m out and at the sand */
export const SURF = { k: 0.8976, w: 1.3659, top: 0.20, sand: 0.32, mid: 0.36 };
const f = n => { const s = n.toFixed(5); return s; };
export const WAVE = `
uniform float uSea;
float surfU(vec2 p,float q,float t){ float lat=1.3*sin(.061*p.x+.047*p.y)+.9*sin(-.083*p.x+.071*p.y+1.7); return fract((max(q,0.)*${f(SURF.k)}+t*${f(SURF.w)}+lat)/6.28318); }
float surfE(vec2 p,float t){ return .76+.24*sin(t*.105+p.x*.05-p.y*.04); }
float surfF(float u){ float s=u<.28?smoothstep(0.,.28,u):1.-smoothstep(.28,1.,u); return s*sqrt(s); }
float surf(vec2 p,float q,float t){ float A=q<4.?mix(${f(SURF.sand)},${f(SURF.top)},smoothstep(0.,4.,q)):${f(SURF.top)}*(1.-smoothstep(4.,17.,q)); return surfE(p,t)*A*(surfF(surfU(p,q,t))-${f(SURF.mid)})-max(0.,-q-3.)*.2; }
float swell(vec2 p,float d,float q,float t){ float k=uSea*smoothstep(.15,3.2,d)*(1.+.7*smoothstep(25.,110.,q)); if(k<.001) return 0.; return k*(${SW.map(s => `${f(s.a)}*sin(p.x*${f(s.x)}+p.y*${f(s.z)}-t*${f(s.w)}+${f(s.p)})`).join('+')}); }
float level(vec2 p,float d,float q,float t){ return swell(p,d,q,t)+surf(p,q,t); }
`;
export const surfU = (x, z, q, t = time.value) => { const u = (Math.max(q, 0) * SURF.k + t * SURF.w + 1.3 * Math.sin(0.061 * x + 0.047 * z) + 0.9 * Math.sin(-0.083 * x + 0.071 * z + 1.7)) / 6.28318; return u - Math.floor(u); };
export function level(x, z, t = time.value) { const fr = fresh(x, z); if (fr != null) return fr; const d = -height(x, z), q = -coast(x, z); let h = 0; const k = sea.value * ss(0.15, 3.2, d) * (1 + 0.7 * ss(25, 110, q)); if (k > 0.001) for (const s of SW) h += k * s.a * Math.sin(x * s.x + z * s.z - t * s.w + s.p);
  if (q < 17) { const u = surfU(x, z, q, t), s = u < 0.28 ? ss(0, 0.28, u) : 1 - ss(0.28, 1, u), A = q < 4 ? SURF.sand + (SURF.top - SURF.sand) * ss(0, 4, q) : SURF.top * (1 - ss(4, 17, q)); h += (0.76 + 0.24 * Math.sin(t * 0.105 + x * 0.05 - z * 0.04)) * A * (s * Math.sqrt(s) - SURF.mid) - Math.max(0, -q - 3) * 0.2; } return h; }
/* how deep the water is there now; under nought, dry */
export const depth = (x, z) => level(x, z) - height(x, z);
