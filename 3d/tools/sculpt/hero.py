"""blender -b --factory-startup -P tools/sculpt/hero.py -- <out.glb> : the hero as he wakes, in a ragged shirt and ragged shorts; and the leather he makes
himself (tunic, trousers, shoes), each a mesh of its own on the same bones, shown by the page as he wears them. What the page shows by name:
armL armR (hands open), looseL looseR (half closed), fistL fistR (round a shaft), each from above the wrist; bare (the arms above that), legs, feet: skin that a
garment covers is not shown, so nothing can come through it; face (his skin, eyes, brows and beard, with the keys lids, brow, grit); wrap (the linen at his right
wrist); baldric (the quiver's strap); loop (the leather ring at his left hip)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import man; man.NEW = True
from man import *
from people_kit import around, cuffline, band, weave, fewer, rays
from out import tube
SRC = 'C:/dev/SG/Art Director/work/rags/source/kit_fish_rags.blend'; OUT = sys.argv[sys.argv.index('--') + 1]
CLIPS = ['idle', 'idle_look', 'sneak', 'sneak_walk', 'sit', 'interact', 'attack1', 'attack2', 'chop', 'mine', 'overhead', 'block', 'hit', 'death', 'bow_draw', 'bow_shoot', 'pickup', 'standup', 'dodge']; ONCE = ['leap', 'dodge', 'sit', 'interact', 'attack1', 'attack2', 'chop', 'mine', 'overhead', 'hit', 'death', 'bow_draw', 'bow_shoot', 'pickup', 'standup']
arm, old = rig(SRC, CLIPS)
H = head(); TAG = {'head': 'Head', 'hair': hang('hairA', 'hairB', 1.70, 1.60, 1.50), 'braid': hang('braidA', 'braidB', 1.74, 1.64, 1.50)}; FACE = [q for q in H if hasattr(q, 'part')]; OBJ = {'face': [(q, ('Head', 'Neck', 'Spine2') if q.part == 'skin' else 'Head') for q in FACE]}; parts = [(q, TAG[q.tag]) for q in H if not hasattr(q, 'part')]
def sliced(q, h):
    """what lies where h(p) > 0, the triangles cut clean along the edge (trim leaves teeth where they are long)"""
    v = h(q.p); T = v[q.f]; out = [q.f[(T > 0).all(1)]]; P, C, n, new = [], [], len(q.p), {}
    def at(a, b):
        k = (min(a, b), max(a, b))
        if k not in new: t = v[k[0]] / (v[k[0]] - v[k[1]]); new[k] = n + len(P); P.append(q.p[k[0]] * (1 - t) + q.p[k[1]] * t); C.append(q.c[k[0]] * (1 - t) + q.c[k[1]] * t)
        return new[k]
    F2 = []
    for t in q.f[(T > 0).any(1) & (T <= 0).any(1)]:
        L = []
        for i in range(3):
            a, b = int(t[i]), int(t[(i + 1) % 3])
            if v[a] > 0: L.append(a)
            if (v[a] > 0) != (v[b] > 0): L.append(at(a, b))
        F2 += [(L[0], L[i], L[i + 1]) for i in range(1, len(L) - 1)]
    f = np.concatenate(out + [np.array(F2, int).reshape(-1, 3)]); p = np.concatenate([q.p] + ([np.array(P)] if P else [])); c = np.concatenate([q.c] + ([np.array(C)] if C else [])); u, i = np.unique(f, return_inverse=True); r = Skin(p[u], i.reshape(-1, 3)); r.c = c[u]; return r
def sleeve_under(q, lo, hi): return inset(sliced(sliced(q, lo), hi), .0022, lambda p: np.ones(len(p)))       # a cuff of the same skin just below the surface, under a joint between two parts
def inset(q, d, f_): q.p = q.p - (q.n if q.n is not None else q.normals()) * d * f_(q.p)[:, None]; q.n = None; return q
sk = limbs_skin(); parts.append((sk[4], None)); hand = lambda q: fewer(sliced(q, lambda p: np.abs(p[:, 0]) - .645), 3000, lambda p: np.where(np.abs(p[:, 0]) < .712, 1.0, .15 + .85 * ss(.72, .77, np.abs(p[:, 0]))), 2.0)
for nm, fi in (('arm', 0.0), ('loose', .52), ('fist', 1.0)): h_ = sk if fi == 0 else limbs_skin(False, fi); OBJ[nm + 'L'], OBJ[nm + 'R'] = ([(hand(q), None)] for q in h_[:2])
OBJ['bare'] = [(inset(fewer(sliced(q, lambda p: .645 - np.abs(p[:, 0])), 2600, lambda p: np.where(np.abs(p[:, 0]) > .655, 1.0, .1 + .7 * ss(.36, .42, np.abs(p[:, 0]))), 2.0), 1, lambda p: .006 * ss(.40, .34, np.abs(p[:, 0]))), None) for q in sk[:2]] + [(sleeve_under(q, lambda p: np.abs(p[:, 0]) - .625, lambda p: .665 - np.abs(p[:, 0])), None) for q in sk[:2]]
OBJ['legs'] = [(inset(fewer(sliced(q, lambda p: p[:, 2] - .172), 3200, lambda p: np.where(p[:, 2] < .190, 1.0, .2 + .6 * ss(.56, .50, p[:, 2])), 2.0), 1, lambda p: .007 * ss(.47, .54, p[:, 2])), None) for q in sk[2:4]] + [(sleeve_under(q, lambda p: p[:, 2] - .150, lambda p: .200 - p[:, 2]), None) for q in sk[2:4]]; OBJ['feet'] = [(sliced(q, lambda p: .172 - p[:, 2]), None) for q in sk[2:4]]; n0 = len(parts)
LINEN, LD, LL, DIRT = hx('#d5c7a6'), hx('#8f7d60'), hx('#e9dfc6'), hx('#75604a')
lo, hi = (-.52, -.24, .74), (.52, .26, 1.60); f = Field(lo, hi, .0062); torso_cloth(f, .012, .82, .425, .010); folds(f, .0085)
f.chain([(0, .018, 1.70), (0, .012, 1.535)], [.068, .078], .008, cut=True)      # the neck
g = Field(lo, hi, .0062); torso_cloth(g, -.016, .60, .60, .012, ds=-.013); inner = g.d; X, Y, Z = f.grid()[1:]
hem = .835 + .030 * np.sin(np.arctan2(X, -Y) * 3 + 1) + .055 * (noise(np.arctan2(X, -Y) * 5.5, 2.2) - .5) + .040 * np.abs(((np.arctan2(X, -Y) * 4.1) % 1) - .5); cuff = .405 + .040 * (noise(np.arctan2(Y, Z - 1.43) * 2.2 + np.sign(X) * 4, 5.5) - .5) + .026 * np.abs(((np.arctan2(Y, Z - 1.43) * 2.7) % 1) - .5) + .022 * (X > 0)
f.d = np.maximum(f.d, np.where(np.abs(X) < .22, hem - Z, -1)); f.d = np.maximum(f.d, np.where(np.abs(X) > .3, np.abs(X) - cuff, -1)); f.d = np.maximum(f.d, np.where((Z < .99) | (np.abs(X) > .19) | (Z > 1.24), -inner, -1)).astype(F)
slit = np.maximum(np.maximum(np.abs(X + .004 * np.sin(Z * 60)) - .019 * np.clip((Z - 1.385) / .125, 0, 1.3), Y + .03), 1.385 - Z); f.d = np.maximum(f.d, -slit).astype(F)
for c, r, a in (((.155, -.135, .905), (.010, .05, .032), .3), ((-.335, -.01, 1.480), (.020, .05, .008), .25), ((-.10, .15, .85), (.007, .05, .030), -.15)): f.ell(c, r, .003, rot(0, a, 0), cut=True)
DEEP = lambda p: p * V(.62, .60, 1) + V(0, 0, .015)
def skirt(p):       # below the belt the cloth goes with the thigh under it, as the shorts do
    n1, W1 = weights(p); n2, W2 = weights(DEEP(p), only=('Hips', 'UpLeg', 'Leg')); u = ss(1.02, .95, p[:, 2]); W2 = np.array(W2); hp = [i for i, k in enumerate(n1) if k.endswith('Hips')]; th = 1 - .42 * ss(.99, .86, p[:, 2]) * 0; fr = .75 * ss(.98, .88, p[:, 2]) * ss(.03, -.05, p[:, 1]); mv = W2[hp].sum(0) * fr; W2[hp] *= 1 - fr; L_, R_ = n1.index('mixamorig:LeftUpLeg'), n1.index('mixamorig:RightUpLeg'); sd = ss(-.05, .05, p[:, 0]); W2[L_] += mv * sd; W2[R_] += mv * (1 - sd); return {k: W1[i] * (1 - u) + W2[i] * u for i, k in enumerate(n1)}
sh = whole(f.mesh(10000)); cloth_paint(sh, f, LINEN, LD, LL, (DIRT, lambda p: ss(.92, .82, p[:, 2]) * .22 + ss(.33, .42, np.abs(p[:, 0])) * .45 + .10)); q = sh.p; big = fbm(q[:, 0] * 5 + 4, q[:, 1] * 5, q[:, 2] * 4); st = ss(.09, .035, np.abs((q[:, 0] - .02) * .75 + (q[:, 2] - 1.30) * -.66) + .10 * (big - .5)) * ss(-.02, .05, q[:, 1]) * ss(1.08, 1.18, q[:, 2]) + ss(.10, .05, np.linalg.norm(q - V(-.10, .11, 1.12), axis=1) + .06 * (big - .5)) * .8
sh.c = lerp(sh.c, sh.c * V(.74, .67, .58), (np.clip(st, 0, 1) * .5)[:, None]); sh.c = lerp(sh.c, sh.c * V(.74, .68, .60), (ss(.94, .84, q[:, 2] + .16 * (big - .5)) * .35)[:, None]); parts.append((sh, skirt))
rim = []
for i in range(61):     # the neck's hem, turned over and sewn: down one side of the slit, round, and up again
    a = lerp(.17, 6.283 - .17, i / 60); d = V(math.sin(a), -math.cos(a), 0); q = V(0, .015, 0) + d * .0875; zs = np.arange(1.62, 1.30, -.002); v = f.at(np.stack([zs * 0 + q[0], zs * 0 + q[1], zs], 1)); k = np.nonzero(v < 0)[0]
    if len(k): rim.append(V(q[0], q[1], max(zs[k[0]], 1.482 if abs(a - 3.14) < 1.9 else 0) + .002 + .002 * (noise(a * 6, 1.1) - .5)))
def down(sx): 
    L_ = []
    for z in np.arange(1.40, rim[0][2] - .012, .012): ys = np.arange(-.25, 0, .002); x = sx * (.004 + .019 * (z - 1.385) / .125); v = f.at(np.stack([ys * 0 + x + sx * .006, ys, ys * 0 + z], 1)); k = np.nonzero(v < 0)[0]; L_.append(V(x + sx * .003, ys[k[0]] - .001, z)) if len(k) else None
    return L_
rim = np.array(down(1) + rim + down(-1)[::-1]); r_ = lock(rim, [.0080, .0080], [.0062, .0062], lambda p: V(p[0], p[1] - .015, .10), 90, .1, 7); r_.paint(LINEN * .92); r_.c *= (.84 + .3 * noise(r_.p[:, 0] * 120, r_.p[:, 1] * 120, r_.p[:, 2] * 120))[:, None]; parts.append((r_, None))
belt, P = ring(f, 1.032, .0095, .004); [parts.append((q, ('Hips', 'Spine', 'Spine1'))) for q in belt]; k = P[4]
for a in ([k, k + V(.012, -.016, .010), k + V(-.004, -.020, -.012), k + V(-.016, -.012, .004), k + V(.004, -.014, .004)], [k, k + V(.018, -.022, -.05), k + V(.026, -.032, -.12), k + V(.022, -.034, -.195)], [k, k + V(-.012, -.022, -.045), k + V(-.020, -.034, -.10), k + V(-.030, -.036, -.150)]): [parts.append((q, skirt)) for q in rope(a, .0085, 5)]
OBJ['shirt'] = parts[n0:]; del parts[n0:]
WOOL, WD, WL = hx('#7f6c56'), hx('#4a3e34'), hx('#9c886c')
f = Field((-.25, -.2, .38), (.25, .22, 1.08), .0062); f.ell((0, .016, .955), (.134, .094, .10))
for s in (-1, 1): f.ell((s * .066, .054, .905), (.066, .048, .078), .04); f.chain([(s * .092, .014, .93), (s * .100, .012, .70), (s * .101, .010, .50), (s * .100, .012, .38)], [.078, .083, .078, .078], .03)
f.ell((0, .014, .85), (.055, .075, .075), .04); X, Y, Z = f.grid()[1:]; sx = np.sign(X); a = np.arctan2(X - sx * .1, -Y); f.push(lambda X, Y, Z: .0060 * np.sin(Z * 62 + a * 2 + 4 * noise(a * 2, Z * 8, sx * 3)) * ss(.80, .68, Z) + .005 * np.sin(a * 7 + Z * 6 + sx) * ss(.68, .48, Z))
hem = .455 + .055 * (noise(a * 2.6 + sx * 3, 1.5) - .5) + .034 * np.abs(((a * 2.3 + sx * .3) % 1) - .5) - .018 * sx; f.d = np.maximum(f.d, hem - Z); f.d = np.maximum(f.d, Z - 1.03); g = Field((-.25, -.2, .38), (.25, .22, 1.08), .0062)
for s in (-1, 1): g.chain([(s * .098, .012, .72), (s * .100, .012, .50), (s * .100, .012, .36)], [.066, .059, .059])
f.d = np.maximum(f.d, np.where(Z < .62, -g.d, -1)).astype(F); f.ell((.128, -.082, .60), (.022, .04, .016), .003, rot(0, .3, 0), cut=True); sr = whole(f.mesh(5200)); cloth_paint(sr, f, WOOL, WD, WL, (hx('#57483a'), lambda p: ss(.60, .44, p[:, 2]) * .6)); q = sr.p; wn = ss(.055, .02, np.linalg.norm((np.abs(q[:, :1]) * V(1, 0, 0) + q * V(0, 1, 1) - V(.10, -.075, .54)) * V(1, .6, .8), axis=1) + .04 * noise(q[:, 0] * 25, q[:, 2] * 25)) + ss(.075, .03, np.linalg.norm((q * V(0, 1, 1) + np.abs(q[:, :1]) * V(1, 0, 0) - V(.07, .11, .87)) * V(.9, .6, .7), axis=1) + .04 * noise(q[:, 0] * 25, q[:, 2] * 25)); sr.c = lerp(sr.c, hx('#a8967c'), np.clip(wn, 0, 1)[:, None] * .65); parts.append((sr, ('Hips', 'UpLeg', 'Leg')))
OBJ['shorts'] = parts[n0:]; del parts[n0:]
w_ = []
for i, (x0, tilt, r0) in enumerate(((-.590, .14, .0560), (-.613, -.10, .0530), (-.637, .12, .0495), (-.661, -.12, .0460), (-.685, .08, .0425))):
    c0 = V(x0, .022 - .002 * i, 1.4185); Q = [c0 + V(math.cos(t * 1.0 + 1) * tilt * .05 + t / 6.283 * -.006, math.cos(t) * r0 * .98, math.sin(t) * r0) for t in np.linspace(0, 6.4, 19)]; w = lock(Q, [.0200] * 2, [.0040] * 2, lambda p, c=c0: V(0, p[1] - c[1], p[2] - c[2]), 26, 0, 6); w.c = hx('#b9a47e') * (.80 + .3 * noise(w.p[:, 0] * 90, w.p[:, 1] * 60, i))[:, None] * (1 - .05 * (i % 2)); w_.append(w)
w = lock([V(-.690, -.012, 1.392), V(-.700, -.020, 1.375), V(-.704, -.022, 1.350), V(-.712, -.018, 1.332)], [.011, .012, .009], [.003, .003], (0, -1, 0), 6, 0, 4); w.paint(hx('#b9a47e')); w_.append(w); OBJ['wrap'] = [(w, ('ForeArm', 'Hand')) for w in w_]
OBJ['body'] = parts
def bands(u, v):      # a woven band: dark, with a pale thread in and out along its middle
    c = np.broadcast_to(hx('#553226'), (len(u), 3)).copy(); m = (np.abs(v) < .2) & ((u / .034) % 1 < .5); c[m] = hx('#a98f62'); return c
bands.crisp = True
# what he makes: a tunic of undyed wool under a yoke of leather sewn to it, laced at the breast, woven bands at hem and cuff, a broad belt with what hangs on it; wool trousers, low shoes
WO, WOd, WOl, TH_ = hx('#8f7f62'), hx('#5d4f3b'), hx('#aa9a7c'), hx('#d8c39a'); YO, YOd, YOl = hx('#5a3d28'), hx('#2f1e13'), hx('#7a5638'); BND = bands; G = OBJ['tunic'] = []
def worn(p): return arms_w(p, skirt(p))
lo, hi = (-.74, -.25, .70), (.74, .27, 1.62); f = Field(lo, hi, .0062); torso_cloth(f, .018, .78, .2, .012); SL = [(.20, 1.446, .076), (.29, 1.438, .070), (.38, 1.430, .062), (.474, 1.421, .0575), (.55, 1.419, .052), (.63, 1.418, .046), (.72, 1.417, .042)]
for s in (-1, 1): f.chain([(s * x, .019, z) for x, z, _ in SL], [r for _, _, r in SL], .06); f.ell((s * .480, .052, 1.420), (.034, .026, .030), .03)      # the sleeve narrows to the wrist; its elbow a point behind
folds(f, .0060); elbow = lambda X, Y, Z: np.exp(-((np.abs(X) - .474) / .050) ** 2) * ss(.035, -.02, Y) * .0052 * np.sin(np.abs(X) * 190 + 1.5 * np.sin(Z * 40)); f.push(elbow, None, None); f.chain([(0, .018, 1.70), (0, .012, 1.535)], [.070, .080], .008, cut=True); f0 = Field(lo, hi, .0062); f0.d = f.d.copy()
g = Field(lo, hi, .0062); torso_cloth(g, -.010, .50, .2, .012, ds=-.013); X, Y, Z = f.grid()[1:]; an = np.arctan2(X, -Y); [g.chain([(s * .50, .019, 1.420), (s * .80, .019, 1.416)], [.040, .031], 0) for s in (-1, 1)]
f.d = np.maximum(f.d, np.where(np.abs(X) < .24, .800 + .010 * np.sin(an * 9) - Z, -1)); f.d = np.maximum(f.d, np.where(np.abs(X) > .3, np.abs(X) - np.where(X > 0, .694, .622), -1)); f.d = np.maximum(f.d, np.where((Z < .92) | (np.abs(X) > .56) | ((Z > 1.33) & (np.abs(X) < .12)), -g.d, -1)).astype(F)
sl = np.maximum(np.maximum(np.abs(X) - .015 * np.clip((Z - 1.33) / .16, 0, 1.2), Y + .03), 1.33 - Z); f.d = np.maximum(f.d, -sl).astype(F); k = whole(f.mesh(0)); k = fewer(k, 10500, lambda p: np.where(g.at(p) < .006, .05, .5 + .4 * np.exp(-((np.abs(p[:, 0]) - .474) / .08) ** 2)), 2.5); cloth_paint(k, f, WO, WOd, WOl, (hx('#6d5b42'), lambda p: ss(.92, .80, p[:, 2]) * .4 + ss(.60, .70, np.abs(p[:, 0])) * .3 + .06), weave=.05); q = k.p
seam = np.maximum(np.exp(-((np.abs(q[:, 0]) - .158) / .0045) ** 2) * ss(1.30, 1.24, q[:, 2]) * ss(.80, .86, q[:, 2]), np.exp(-((q[:, 1] - .019) / .006) ** 2) * ss(.24, .28, np.abs(q[:, 0])) * (q[:, 2] < 1.42)); k.c = lerp(k.c, WOd * .9, np.clip(seam, 0, 1)[:, None] * .6); G.append((k, worn))
# the yoke: a skin of its own over the shoulders, cut round, its edge standing off the wool and sewn down
def yk(X, Y, Z): b_ = ss(-.02, .05, Y); return np.sqrt((X / .262) ** 2 + ((1.505 - Z) / lerp(.182, .235, b_)) ** 2) - 1
y_ = Field(lo, hi, .0062); y_.d = np.maximum(f.d - .0058, yk(X, Y, Z) * .16).astype(F); yo = whole(y_.mesh(0)); yo = trim(yo, lambda p: f.at(p) > -.0045); yo = fewer(yo, 3000, lambda p: .3 + .7 * ss(.09, .02, np.abs(yk(*p.T))), 2.0); cloth_paint(yo, y_, YO, YOd, YOl, (hx('#3f2a1c'), lambda p: ss(.20, .27, np.abs(p[:, 0])) * .3 + .06), weave=.02); e_ = np.abs(yk(*yo.p.T)); yo.c = lerp(yo.c, YOl * 1.15, (ss(.05, .012, e_) * .5)[:, None]); yo.c = lerp(yo.c, YOd, (np.exp(-((e_ - .085) / .018) ** 2) * .45)[:, None]); G.append((yo, worn))
def on_y(phi, back, k_=.955, off=.0016): x, z = .262 * k_ * math.sin(phi), 1.505 - (.235 if back else .182) * k_ * math.cos(phi); return rays(y_, V(x, .012, z)[None], V(0, 1 if back else -1, 0)[None], off, .02)[0]
for back in (0, 1):
    for i in range(-15, 16):
        ph = i / 15 * 1.18; a, b = on_y(ph - .020, back), on_y(ph + .020, back)
        if np.linalg.norm(a - b) < .05: G.append((lock([a, (a + b) / 2 + V(0, .0012 if back else -.0012, 0), b], [.0022, .0022], [.0018, .0018], (0, 1 if back else -1, 0), 2, 0, 4).paint(TH_ * .92), worn))
def front(x, z, off=.004): ys = np.arange(-.30, .05, .002); v = y_.at(np.stack([ys * 0 + x, ys, ys * 0 + z], 1)); k = np.nonzero(v < 0)[0]; return V(x, ys[k[0]] - off, z) if len(k) else None
for i in range(5):     # the lacing
    z = 1.345 + i * .026; a, b = front(-.030, z), front(.030, z + .026)
    for u, v in ((a, b), (front(.030, z), front(-.030, z + .026))):
        if u is not None and v is not None: w = tube([u, (u + v) / 2 + V(0, -.004, 0), v], [.0032, .0032], 5, 4, TH_ * .85); G.append((w, None))
rim = []
for i in range(49): a = i / 48 * 6.283; d = V(math.sin(a), -math.cos(a), 0); q = V(0, .015, 0) + d * .089; zs = np.arange(1.62, 1.30, -.002); v = y_.at(np.stack([zs * 0 + q[0], zs * 0 + q[1], zs], 1)); kk = np.nonzero(v < 0)[0]; rim.append(V(q[0], q[1], zs[kk[0]] + .003)) if len(kk) and abs((a + 3.1416) % 6.2832 - 3.1416) > .16 else None
r_ = lock(np.array(rim), [.011, .011], [.008, .008], lambda p: V(p[0], p[1] - .015, .10), 72, .1, 7); r_.paint(YOl * .95); G.append((r_, None))
O_ = lambda q: V(q[0], q[1] - .012, 0); hb = around(f0, lambda a: .819 + .010 * math.sin(a * 9), 96, .0012); G.append((band(hb, (0, 0, .030), O_, BND, 3, .003), worn)); c_ = cuffline(f0, .680, 28, .0008); G.append((band(c_, (.026, 0, 0), lambda q: V(0, q[1] - .02, q[2] - 1.42), BND, 2), worn))
for s in (-1, 1):      # a patch of the yoke's leather sewn on each elbow
    pd = Field((s * .474 - .09, -.03, 1.33), (s * .474 + .09, .13, 1.51), .0050); GX = np.stack(np.broadcast_arrays(*pd.grid()[1:]), -1); pd.d = np.maximum(f0.at(GX.reshape(-1, 3)).reshape(GX.shape[:3]) - .0035, np.maximum((np.sqrt(((GX[..., 0] - s * .478) / .040) ** 2 + ((GX[..., 2] - 1.420) / .033) ** 2) - 1) * .033, .038 - GX[..., 1])).astype(F); q = whole(pd.mesh(0)); q = trim(q, lambda p: f0.at(p) > -.003); q = fewer(q, 420); cloth_paint(q, pd, hx('#735539'), YOd * 1.3, hx('#8f6f4c'), weave=.02); G.append((q, worn))
P = around(f0, 1.035, 60, .005); BELT = ('Hips', 'Spine', 'Spine1'); q = lock(P, [.024, .024], [.0055, .0055], lambda p: V(p[0], p[1] - .012, 0), 72, 0, 6); q.c = np.broadcast_to(hx('#3a2417'), q.p.shape) * (.8 + .4 * noise(q.p[:, 0] * 40, q.p[:, 1] * 40, q.p[:, 2] * 60))[:, None]; G.append((q, BELT)); c = P[0] + V(.012, -.006, 0); G.append((tube([c + V(math.cos(t) * .026, 0, math.sin(t) * .026) for t in np.linspace(0, 6.283, 17)], [.0052, .0052], 7, 26, hx('#b9964f')), BELT)); q = lock([c + V(.024, .002, 0), c + V(.045, -.010, -.02), c + V(.050, -.006, -.08), c + V(.046, .002, -.135)], [.017, .017, .016, .008], [.004, .004], (0, -1, 0), 8, 0, 4); q.paint(hx('#452c1d')); G.append((q, BELT))
def at_belt(a): return min(P, key=lambda p: abs((math.atan2(p[0], -(p[1] - .012)) - a + math.pi) % (2 * math.pi) - math.pi))
c = at_belt(2.08); d = V(c[0], c[1] - .012, 0); d /= np.linalg.norm(d); m = c + d * .026 + V(0, 0, -.042); q = Field(m - .085, m + .085, .0048); R_ = rot(0, 0, math.atan2(d[0], -d[1])); q.ell(m, (.046, .027, .046), 0, R_); q.ell(m + V(0, 0, .024) + d * .004, (.049, .026, .026), .003, R_); w = q.mesh(420); cloth_paint(w, q, hx('#6b4830'), hx('#3a2518'), hx('#8f6643'), weave=.02); w.c = lerp(w.c, hx('#2c1b12'), (np.exp(-((w.p[:, 2] - m[2] - .004) / .0045) ** 2) * ((w.p - m) @ d > 0) * .7)[:, None]); G.append((w, ('Hips', 'Spine'))); w = lock([m + d * .030 + V(0, 0, .010), m + d * .034 + V(0, 0, -.006)], [.006, .006], [.005, .005], d, 1, 0, 6); w.paint(hx('#d2c094')); G.append((w, ('Hips', 'Spine')))      # the pouch, its peg of bone
c = at_belt(-2.75); d = V(c[0], c[1] - .012, 0); d /= np.linalg.norm(d); t = V(-d[1], d[0], 0) * .55 + V(0, 0, -.83); t /= np.linalg.norm(t); o = c + d * .012 + V(0, 0, -.004)
for p_, wd, th, col in (([-.02, .05, .16, .20], [.018, .019, .014, .004], [.0075, .0075, .006, .003], '#4f3320'), ([-.115, -.07, -.015], [.0125, .0135, .011], [.010, .011, .009], '#b99a6c'), ([-.024, -.010], [.016, .016], [.012, .012], '#b9964f'), ([.188, .204], [.007, .005], [.006, .005], '#b9964f')): w = lock([o + t * u for u in p_], wd, th, d, max(1, len(p_) * 2 - 2), 0, 6); w.paint(hx(col)); G.append((w, ('Hips', 'Spine')))      # the knife in its sheath
# the quiver's strap, from the right shoulder to the left hip, over whatever he wears
G = OBJ['baldric'] = []; U_ = Field(lo, hi, .0062); U_.d = y_.d.copy(); U_.d = np.minimum(U_.d, f0.d); n_ = V(.60, 0, .80); Q = []
for a in np.linspace(0, 2 * math.pi, 65): e1, e2 = V(.80, 0, -.60), V(0, -1, 0); d = e1 * math.cos(a) + e2 * math.sin(a); o = V(.0, .014, 1.262); Q.append(rays(U_, o[None], d[None], .006, .03, .40)[0])
Q = np.array(Q); Q = np.stack([np.convolve(np.pad(Q[:-1, i], 2, 'wrap'), [.1, .22, .36, .22, .1], 'valid') for i in range(3)], 1); Q = np.concatenate([Q, Q[:1]]); w = lock(Q, [.019, .019], [.0042, .0042], lambda p: p - V(0, .014, 1.262) - n_ * ((p - V(0, .014, 1.262)) @ n_), 72, 0, 6); w.c = hx('#6f482d') * (.82 + .36 * noise(w.p[:, 0] * 40, w.p[:, 1] * 40, w.p[:, 2] * 40))[:, None]; G.append((w, None)); b_ = Q[int(np.argmin(np.abs(Q[:, 2] - 1.30) + 9 * (Q[:, 1] > 0)))]; G.append((tube([b_ + V(math.cos(t) * .024 * .8 - math.sin(t) * .018 * .6, -.007, -math.cos(t) * .024 * .6 - math.sin(t) * .018 * .8) for t in np.linspace(0, 6.283, 13)], [.0038, .0038], 5, 14, hx('#b9964f')), None))
# the ring of leather at his left hip that an axe or a sword hangs in
G = OBJ['loop'] = []; c = at_belt(1.50); c = c + V(.018, 0, -.030); G.append((tube([c + V(.026 * math.cos(t), .032 * math.sin(t), .004 * math.cos(t)) for t in np.linspace(0, 6.283, 15)], [.0062, .0062], 6, 18, hx('#3a2417')), 'Hips')); G.append((lock([c + V(-.022, 0, .044), c + V(-.018, 0, .012), c + V(-.022, 0, -.012)], [.015, .015], [.004, .004], (1, 0, 0), 3, 0, 4).paint(hx('#3a2417')), 'Hips'))
G = OBJ['trousers'] = []; f2 = Field((-.25, -.2, .08), (.25, .22, 1.02), .0065); f2.ell((0, .016, .93), (.130, .092, .09))
for s in (-1, 1): f2.chain([(s * .092, .014, .92), (s * .100, .012, .70), (s * .100, .008, .50), (s * .096, .018, .34), (s * .092, .018, .20), (s * .090, .014, .10)], [.080, .083, .073, .064, .054, .050], .03)
f2.push(lambda X, Y, Z: .0060 * np.sin(Z * 60 + 5 * noise(np.arctan2(np.abs(X) - .1, -Y) * 2, Z * 8, np.sign(X))) * (ss(.62, .42, Z) * ss(.33, .40, Z) + ss(.24, .16, Z)) + .004 * np.sin(np.arctan2(np.abs(X) - .1, -Y) * 6 + Z * 7) * ss(.80, .55, Z)); f2.d = np.maximum(f2.d, .105 - f2.grid()[3]).astype(F); g = Field((-.25, -.2, .08), (.25, .22, 1.02), .0065)
for s in (-1, 1): g.chain([(s * .092, .014, .30), (s * .090, .014, .04)], [.040, .034])
f2.d = np.maximum(f2.d, np.where(f2.grid()[3] < .17, -g.d, -1)).astype(F); tr = whole(f2.mesh(5600)); cloth_paint(tr, f2, hx('#7f7462'), hx('#4b4337'), hx('#998e79'), (hx('#5a5042'), lambda p: ss(.55, .15, p[:, 2]) * .55), weave=.05); kn = ss(.07, .02, np.linalg.norm((np.stack([np.abs(tr.p[:, 0]), tr.p[:, 1], tr.p[:, 2]], 1) - V(.10, -.07, .52)) * V(1, .5, .8), axis=1)); tr.c = lerp(tr.c, hx('#988d78'), (kn * .5)[:, None]); sm_ = np.exp(-((np.arctan2(np.abs(tr.p[:, 0]) - .095, -(tr.p[:, 1] - .012)) - 1.57) / .07) ** 2) * ss(.85, .75, tr.p[:, 2]); tr.c = lerp(tr.c, hx('#403a30'), (sm_ * .55)[:, None]); G.append((tr, ('Hips', 'UpLeg', 'Leg')))
G = OBJ['shoes'] = []; BT, BD, BL = hx('#5a3b27'), hx('#2e1d13'), hx('#7d5839'); f3 = Field((-.02, -.25, -.01), (.22, .16, .24), .0050); f3.chain([(.092, .016, .165), (.090, .014, .13), (.090, .012, .075)], [.060, .054, .050], .02); f3.ell((.092, .036, .042), (.044, .050, .044), .02); f3.chain([(.092, -.005, .066), (.104, -.075, .052), (.117, -.145, .036)], [.048, .047, .041], .025); f3.ell((.119, -.156, .033), (.054, .051, .034), .02, rot(0, 0, .2)); f3.push(lambda X, Y, Z: .004 * np.sin(Z * 95 + Y * 22 + 3 * noise(X * 20, Y * 20)) * ss(.05, .08, Z) + .003 * (noise(X * 40, Y * 40, Z * 40) - .5)); f3.put(lambda X, Y, Z: np.sqrt((np.sqrt((X - .092) ** 2 + (Y - .016) ** 2) - .062) ** 2 + ((Z - .158) * .5) ** 2) - .010, V(0, -.09, .12), V(.2, .12, .20), .004); f3.ell((.105, -.062, -.006), (.066, .170, .016), .004, rot(0, 0, .16)); f3.d = np.maximum(f3.d, -f3.grid()[3]).astype(F); f3.halve(2, .172, -1)
g = Field((-.02, -.25, -.01), (.22, .16, .24), .0050); g.chain([(.092, .016, .22), (.090, .014, .12)], [.050, .040]); f3.d = np.maximum(f3.d, -g.d).astype(F); bt = f3.mesh(3600); cloth_paint(bt, f3, BT, BD, BL, (hx('#6b5a47'), lambda p: ss(.10, .01, p[:, 2]) * .6), weave=.02); bt.c = lerp(bt.c, BL * 1.1, (ss(.145, .165, bt.p[:, 2]) * .5)[:, None]); bt.c = lerp(bt.c, BD * .8, (ss(.020, .010, bt.p[:, 2]) * .8)[:, None]); bt.c = lerp(bt.c, BD, (np.exp(-((bt.p[:, 0] - .108) / .004) ** 2) * ss(.03, .05, bt.p[:, 2]) * (bt.p[:, 1] < -.03) * .7)[:, None]); bt.normals()
TT = [lock([V(.091 + (.058) * math.sin(a), .013 - .058 * math.cos(a), z + .008 * math.sin(a + i)) for a in np.linspace(0, 6.283, 20)], [.007, .007], [.004, .004], lambda p: V(p[0] - .091, p[1] - .013, 0), 20, 0, 5) for i, z in enumerate((.112, .128))] + [lock([V(.105, -.052, .120), V(.125, -.075, .105), V(.130, -.080, .070)], [.007, .006], [.003, .003], (0, -1, 0), 5, 0, 4)]
for q in TT: q.paint(TH_ * .8)
for q in [bt] + TT: m = Skin(q.p * V(-1, 1, 1), q.f[:, ::-1]); m.c = q.c.copy(); m.normals(); G += [(q, ('Leg', 'Foot', 'ToeBase')), (m, ('Leg', 'Foot', 'ToeBase'))]
for L_ in OBJ.values():
    for q, _ in L_:
        if q.n is None: q.normals()
obs = [dress(arm, L_, name=k, keys=face_keys([q for q, _ in L_]) if k == 'face' else None) for k, L_ in OBJ.items()]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'finish.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gait.py')).read())
finish(arm, obs, CLIPS, OUT, old, lambda: (gaits(arm), work(arm), feet_in(arm, 'idle', 20), feet_in(arm, 'idle_look', 20)))
