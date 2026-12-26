"""blender -b --factory-startup -P tools/sculpt/hero.py -- <out.glb> : the hero as he wakes, in a ragged shirt and ragged shorts"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from man import *
SRC = 'C:/dev/SG/Art Director/work/rags/source/kit_fish_rags.blend'; OUT = sys.argv[sys.argv.index('--') + 1]
CLIPS = ['idle', 'idle_look', 'sneak', 'sneak_walk', 'sit', 'interact']
arm, old = rig(SRC, CLIPS)
H = head(); TAG = {'head': 'Head', 'hair': hang('hairA', 'hairB', 1.70, 1.60, 1.50), 'braid': hang('braidA', 'braidB', 1.74, 1.64, 1.50)}; parts = [(q, TAG[q.tag]) for q in H[1:]]; parts.insert(0, (H[0], ('Head', 'Neck', 'Spine2')))
for q in limbs_skin(): parts.append((q, None))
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
WOOL, WD, WL = hx('#7f6c56'), hx('#4a3e34'), hx('#9c886c')
f = Field((-.25, -.2, .38), (.25, .22, 1.08), .0062); f.ell((0, .016, .955), (.134, .094, .10))
for s in (-1, 1): f.ell((s * .066, .054, .905), (.066, .048, .078), .04); f.chain([(s * .092, .014, .93), (s * .100, .012, .70), (s * .101, .010, .50), (s * .100, .012, .38)], [.078, .083, .078, .078], .03)
f.ell((0, .014, .85), (.055, .075, .075), .04); X, Y, Z = f.grid()[1:]; sx = np.sign(X); a = np.arctan2(X - sx * .1, -Y); f.push(lambda X, Y, Z: .0060 * np.sin(Z * 62 + a * 2 + 4 * noise(a * 2, Z * 8, sx * 3)) * ss(.80, .68, Z) + .005 * np.sin(a * 7 + Z * 6 + sx) * ss(.68, .48, Z))
hem = .455 + .055 * (noise(a * 2.6 + sx * 3, 1.5) - .5) + .034 * np.abs(((a * 2.3 + sx * .3) % 1) - .5) - .018 * sx; f.d = np.maximum(f.d, hem - Z); f.d = np.maximum(f.d, Z - 1.03); g = Field((-.25, -.2, .38), (.25, .22, 1.08), .0062)
for s in (-1, 1): g.chain([(s * .098, .012, .72), (s * .100, .012, .50), (s * .100, .012, .36)], [.066, .059, .059])
f.d = np.maximum(f.d, np.where(Z < .62, -g.d, -1)).astype(F); f.ell((.128, -.082, .60), (.022, .04, .016), .003, rot(0, .3, 0), cut=True); sr = whole(f.mesh(5200)); cloth_paint(sr, f, WOOL, WD, WL, (hx('#57483a'), lambda p: ss(.60, .44, p[:, 2]) * .6)); q = sr.p; wn = ss(.055, .02, np.linalg.norm((np.abs(q[:, :1]) * V(1, 0, 0) + q * V(0, 1, 1) - V(.10, -.075, .54)) * V(1, .6, .8), axis=1) + .04 * noise(q[:, 0] * 25, q[:, 2] * 25)) + ss(.075, .03, np.linalg.norm((q * V(0, 1, 1) + np.abs(q[:, :1]) * V(1, 0, 0) - V(.07, .11, .87)) * V(.9, .6, .7), axis=1) + .04 * noise(q[:, 0] * 25, q[:, 2] * 25)); sr.c = lerp(sr.c, hx('#a8967c'), np.clip(wn, 0, 1)[:, None] * .65); parts.append((sr, ('Hips', 'UpLeg', 'Leg')))
w_ = []
for i, (x0, tilt, r0) in enumerate(((-.590, .14, .0560), (-.613, -.10, .0530), (-.637, .12, .0495), (-.661, -.12, .0460), (-.685, .08, .0425))):
    c0 = V(x0, .022 - .002 * i, 1.4185); Q = [c0 + V(math.cos(t * 1.0 + 1) * tilt * .05 + t / 6.283 * -.006, math.cos(t) * r0 * .98, math.sin(t) * r0) for t in np.linspace(0, 6.4, 19)]; w = lock(Q, [.0200] * 2, [.0040] * 2, lambda p, c=c0: V(0, p[1] - c[1], p[2] - c[2]), 26, 0, 6); w.c = hx('#b9a47e') * (.80 + .3 * noise(w.p[:, 0] * 90, w.p[:, 1] * 60, i))[:, None] * (1 - .05 * (i % 2)); w_.append(w)
w = lock([V(-.690, -.012, 1.392), V(-.700, -.020, 1.375), V(-.704, -.022, 1.350), V(-.712, -.018, 1.332)], [.011, .012, .009], [.003, .003], (0, -1, 0), 6, 0, 4); w.paint(hx('#b9a47e')); w_.append(w); [parts.append((w, ('ForeArm', 'Hand'))) for w in w_]
o = dress(arm, parts)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'finish.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gait.py')).read())
finish(arm, [o], CLIPS, OUT, old, lambda: (gaits(arm), feet_in(arm, 'idle', 20), feet_in(arm, 'idle_look', 20)))
