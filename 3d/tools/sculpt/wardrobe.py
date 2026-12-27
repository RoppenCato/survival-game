"""What the hero earns in chapter 1, on his own bones and without clips (the page binds each mesh to his skeleton by the bones' names):
the wolf's hood, tunic and cloak, and the cape of the Old Man, the bear.
blender -b --factory-startup -P tools/sculpt/wardrobe.py -- rig | part <mesh ..> | join <out.glb>
`rig` once before the first join: his own bones, with the capes' chains (capeL1..3, capeM1..3, capeR1..3, man.CAPE), so PEOPLE_CACHE must be a folder that people.py does not use"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import man; man.NEW = True
import people, people_kit
from people import *
people_kit.TUFT[:] = [.33, .40]
GREY, WOLF, BEAR = FURS['grey'], (hx('#3d3833'), hx('#7f7568'), hx('#cbbda5')), (hx('#241c18'), hx('#46362b'), hx('#97836c'))
HIDE, HIDE_D, HIDE_L = hx('#6e4a31'), hx('#38241a'), hx('#97704c'); INNER = hx('#80654b'); SINEW = hx('#d6c39c')
def rooted(P, d): return {k: np.repeat(np.broadcast_to(v, len(P)), 6) for k, v in d.items()}
def cloaked(p):
    """how a cape goes: over the shoulders with the shoulders, from there down with the three chains, each point between its two nearest, the joints soft"""
    x, y, z = p.T; n, W = weights(p); h = ss(1.43, 1.27, z) * ss(-.09, .0, y); o = {a: W[i] * (1 - h) for i, a in enumerate(n)}; wd = np.interp(z, [.52, .79, 1.06, 1.34], [1.32, 1.22, 1.10, 1.0]); a = np.clip(x / (.17 * wd), -1, 1); a = np.sign(a) * ss(0, 1, np.abs(a)); t1, t2 = ss(1.06 + .11, 1.06 - .11, z), ss(.79 + .11, .79 - .11, z); top = ss(1.42, 1.24, z)
    for c, w in (('L', np.maximum(0, a)), ('M', 1 - np.abs(a)), ('R', np.maximum(0, -a))):
        for i, v in ((1, 1 - t1), (2, t1 * (1 - t2)), (3, t1 * t2)): o['cape' + c + str(i)] = h * top * w * v
    o['mixamorig:Spine2'] = o.get('mixamorig:Spine2', 0) + h * (1 - top); return o
SLEEVE = [(.20, 1.446, .080), (.29, 1.438, .074), (.38, 1.430, .066), (.474, 1.421, .061), (.55, 1.419, .055), (.63, 1.418, .049), (.74, 1.417, .043)]
def worn(p): return arms_w(p, skirt(p))
def coat(s, n, ln, wid, cols, R, D, w, where=None, lift=.35, stripe=None):
    """fur on a skin, every tuft going as its root goes"""
    q, i = furred(s, n, ln, wid, cols, R, D, where, lift, stripe); return q, rooted(i, {k: v[i] for k, v in wt_of(w, s.p).items()})
def skirt(p):       # the cloth under the belt goes with the thigh in it (hero.py's)
    n1, W1 = weights(p); n2, W2 = weights(p * V(.62, .60, 1) + V(0, 0, .015), only=('Hips', 'UpLeg', 'Leg')); u = ss(1.02, .95, p[:, 2]); W2 = np.array(W2); hp = [i for i, k in enumerate(n1) if k.endswith('Hips')]; fr = .75 * ss(.98, .88, p[:, 2]) * ss(.03, -.05, p[:, 1]); mv = W2[hp].sum(0) * fr; W2[hp] *= 1 - fr; L_, R_ = n1.index('mixamorig:LeftUpLeg'), n1.index('mixamorig:RightUpLeg'); sd = ss(-.05, .05, p[:, 0]); W2[L_] += mv * sd; W2[R_] += mv * (1 - sd); return {k: W1[i] * (1 - u) + W2[i] * u for i, k in enumerate(n1)}
@mesh
def wolfTunic():
    """leather to the thigh, laced at the breast, the fur turned out at collar, cuff and hem; a broad belt"""
    R = np.random.RandomState(3); lo, hi = (-.76, -.27, .66), (.76, .29, 1.62); f = Field(lo, hi, .0062); torso_cloth(f, .020, .74, .2, .016); [(f.chain([(s * x, .019, z) for x, z, _ in SLEEVE], [r for _, _, r in SLEEVE], .06), f.ell((s * .480, .054, 1.420), (.034, .026, .030), .03)) for s in (-1, 1)]; folds(f, .0062); f.push(lambda X, Y, Z: np.exp(-((np.abs(X) - .474) / .050) ** 2) * ss(.035, -.02, Y) * .0052 * np.sin(np.abs(X) * 190 + 1.5 * np.sin(Z * 40))); f.chain([(0, .018, 1.70), (0, .012, 1.535)], [.070, .082], .008, cut=True)
    g = Field(lo, hi, .0062); torso_cloth(g, -.008, .50, .2, .016, ds=-.013); [g.chain([(s * .50, .019, 1.420), (s * .80, .019, 1.416)], [.043, .032], 0) for s in (-1, 1)]; X, Y, Z = f.grid()[1:]; f.d = np.maximum(f.d, np.where(np.abs(X) < .24, .775 - Z, -1)); f.d = np.maximum(f.d, np.where(np.abs(X) > .3, np.abs(X) - .700, -1)); f.d = np.maximum(f.d, np.where((Z < .92) | (np.abs(X) > .60) | ((Z > 1.30) & (np.abs(X) < .14)), -g.d, -1)); f.d = np.maximum(f.d, -np.maximum(np.maximum(np.abs(X) - .017 * np.clip((Z - 1.29) / .20, 0, 1.2), Y + .03), 1.29 - Z)).astype(F)
    k = whole(f.mesh(0)); k = fewer(k, 9000, lambda p: np.where(g.at(p) < .006, .03, .5), 3.0); cloth_paint(k, f, HIDE, HIDE_D, HIDE_L, (hx('#4a3222'), lambda p: ss(.95, .78, p[:, 2]) * .45 + .10), weave=.02); q = k.p; seam = np.maximum.reduce([np.exp(-((np.abs(q[:, 0]) - .158) / .0035) ** 2) * ss(1.44, 1.36, q[:, 2]) * (q[:, 1] < .02), np.exp(-(q[:, 0] / .0035) ** 2) * (q[:, 1] > .04), np.exp(-((np.abs(q[:, 0]) - .235) / .004) ** 2) * (q[:, 2] > 1.3)]); k.c = lerp(k.c, HIDE_D * .75, np.clip(seam, 0, 1)[:, None] * .8); G = [(k, worn)]
    for i in range(6):     # the lacing
        z = 1.305 + i * .027; w_ = .020 + .0025 * i; A, B = (np.array([rays(f, V(s * w_, .012, h)[None], V(0, -1, 0)[None], .005, .02)[0] for s, h in ((-1, z), (1, z + .022))]), np.array([rays(f, V(s * w_, .012, h)[None], V(0, -1, 0)[None], .005, .02)[0] for s, h in ((1, z), (-1, z + .022))]))
        for a, b in (A, B): G.append((tube([a, (a + b) / 2 + V(0, -.005, 0), b], [.0032, .0032], 5, 4, SINEW * .9), None))
    # the fur: a roll at every edge, then tufts over it
    O = lambda q: V(q[0], q[1] - .012, 0); hem = around(f, .795, 60, .002); a_ = V(0, 0, 0)
    r = lock(hem, [.050, .050], [.014, .014], O, 60, .2, 6); r.paint(WOLF[1] * .75); G.append((r, skirt)); G.append(coat(r, 560, .050, .020, WOLF, R, (0, 0, -1), skirt, lambda p: np.where(np.hypot(p[:, 0], p[:, 1]) > .06, 1, .2), .45))
    for s in (-1, 1): c = cuffline(f, s * .680, 22, .000); r = lock(c, [.046, .046], [.014, .014], lambda q: V(0, q[1] - .02, q[2] - 1.40), 22, .2, 6); r.paint(WOLF[1] * .6); G.append((r, ('ForeArm', 'Hand'))); G.append(coat(r, 210, .038, .015, WOLF, R, (s, 0, -.25), ('ForeArm', 'Hand'), None, .45))
    P = []
    for i in range(41):
        a = lerp(.20, 6.283 - .20, i / 40); d = V(math.sin(a), -math.cos(a), 0); q = V(0, .015, 0) + d * .094; zs = np.arange(1.62, 1.30, -.002); v = f.at(np.stack([zs * 0 + q[0], zs * 0 + q[1], zs], 1)); kk = np.nonzero(v < 0)[0]
        if len(kk): P.append(V(q[0], q[1], zs[kk[0]] + .002))
    P = np.array(P); dn = lambda s: [rays(f, V(s * (.020 + .13 * (z - 1.30)), .012, z)[None], V(0, -1, 0)[None], .004, .02)[0] for z in np.linspace(1.31, P[0][2] - .02, 6)]; P = np.array(dn(1) + list(P) + dn(-1)[::-1]); P[:, 2] = np.convolve(np.pad(P[:, 2], 1, 'edge'), [.25, .5, .25], 'valid')
    r = lock(P, [.026, .046, .046, .026], [.013, .016, .016, .013], lambda p: V(p[0], p[1] - .015, .10), 60, .2, 6); r.paint(WOLF[1] * .75); G.append((r, None)); G.append(coat(r, 420, .044, .018, WOLF, R, lambda P, N: np.stack([P[:, 0], P[:, 1] - .014, P[:, 0] * 0 - .06], 1), None, None, .35))
    B = around(f, 1.035, 60, .010); G += belt(B, .030, '#3b2618', tail=.17) + knife(B, 49) + [(pouch(B[13] + V(.012, .004, -.045), '#4f3524', 1.0), hanging(1.03))]
    return G
def over(): return fields((man_body, .046, dict(r=(.092, .088, .074))))       # his shirt, his tunic or the wolf's under it
def pelt(q, cols, ridge, R, seams=()):
    """a skin's own ground under the tufts: dark along the back of the beast, pale at its flanks"""
    n = fbm(q[:, 0] * 9, q[:, 1] * 9, q[:, 2] * 5); t = np.clip(.62 - .60 * ridge(q) + .7 * (n - .5), 0, 1)[:, None]; return np.where(t < .5, lerp(cols[0], cols[1], t * 2), lerp(cols[1], lerp(cols[1], cols[2], .6), t * 2 - 1))
def flat_paw(P, w, cols, R, wt, claws=None, n=130, ln=.05):
    """the skin of a leg, hanging: a flat tapering strip with its fur and, on a bear, its claws"""
    s = lock(P, [w, w * .72, w * .62, w * .80, w * .5], [.014, .013, .012, .015, .010], lambda p: V(p[0] * .5, -1, .1), 12, .3, 6); s.paint(cols[1] * .8); d = np.array(P[-1]) - np.array(P[0]); d /= np.linalg.norm(d); L = [(s, wt), coat(s, n, ln, .018, cols, R, tuple(d), wt, None, .4)]
    if claws:
        e = np.array(P[-1]); sd = np.cross(d, V(0, -1, 0)); sd /= np.linalg.norm(sd)
        for i in range(5): a = e + sd * (i - 2) * w * .30 - d * .008 * abs(i - 2); q = lock([a - d * .012 + V(0, -.012, 0), a + d * .014 + V(0, -.020, 0), a + d * .040 + V(0, -.010, 0)], [.0075, .0068, .0012], [.0075, .0065, .0012], (0, -1, 0), 5, 0, 5); q.paint(hx(claws)); q.c = q.c * lerp(.7, 1.25, np.clip((q.p @ d - q.p.dot(d).min()) / .05, 0, 1))[:, None]; L.append((q, wt))
    return L
def drape(U, off, hem, shape, cols, ridge, R, n, ln, th=.013, wide=1.24, reach=.262, folds_=(6, .014), flare=.10, legs=.45, columns=64):
    """a pelt over the shoulders and down the back: the net bent to a hide's edge by shape(x, a), its ground and its fur"""
    P, m, A = cape(U, off, hem, columns, 1.22, 2.62, reach, .092, 1.492, wide, flare, folds_, 10, 24, dip=.030); r1 = 10; v = np.linspace(0, 1, 25)[1:]
    x = P[-1, :, 0]; dz = shape(x, A) * ss(1.60, 1.10, np.abs(A)); P[r1:, :, 2] += dz[None] * (v ** 1.5)[:, None]
    k = slab(P, th, cols[1], m); W = cloaked; outer = k.outer; k.c = np.where(outer[:, None], pelt(k.p, cols, ridge, R) * .52, INNER * (.80 + .35 * fbm(k.p[:, 0] * 12, k.p[:, 1] * 12, k.p[:, 2] * 9))[:, None]); T = [(k, W)]
    o = Skin(k.p, k.f[outer[k.f].all(1)]); o.n, o.c = k.n, k.c; dirn = lambda Q, N: np.stack([Q[:, 0] * .5 * ss(1.35, 1.5, Q[:, 2]) * 3, (Q[:, 1] - .02) * 4 * ss(1.38, 1.5, Q[:, 2]), -1 + .75 * ss(1.40, 1.52, Q[:, 2])], 1)
    q, i = furred(o, n, ln, ln * .30, cols, R, dirn, lambda q: 1 + 1.6 * ss(1.36, 1.44, q[:, 2]), .30, lambda Q: .22 - .85 * ridge(Q)); q.c = q.c * (1 - .58 * np.repeat(np.clip(ridge(k.p[i]), 0, 1), 6))[:, None]; w0 = W(k.p); T.append((q, rooted(i, {a: np.broadcast_to(b, len(k.p))[i] for a, b in w0.items()})))
    # a thicker fringe along its lower edge and its sides
    E = [np.stack([P[-1, j] for j in range(columns) if m[-1, j]])]; js = [j for j in range(columns) if m[-1, j]]; E = E + [P[r1:, js[0]], P[r1:, js[-1]], P[r1 - 1, :js[0] + 1], P[r1 - 1, js[-1]:]]; F_ = []
    for e in E:
        c = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(e, axis=0), axis=1))]); cnt = max(6, int(c[-1] / .0135)); t = np.sort(R.uniform(0, c[-1], cnt)); F_.append(np.stack([np.interp(t, c, e[:, a]) for a in range(3)], 1))
    e = np.concatenate(F_); N = e - V(0, .014, 0); N[:, 2] = 0; N /= np.linalg.norm(N, axis=1, keepdims=True); t = np.clip(.62 - .5 * ridge(e) + R.normal(0, .15, len(e)), 0, 1)[:, None]; b = lerp(cols[0], cols[1], t); q = tufts(e + V(0, 0, .012), N, np.broadcast_to(V(0, 0, -1.0), e.shape) + N * .15, ln * 1.05, ln * .42, b * .85, lerp(b, cols[2], .45), R, .12); T.append((q, rooted(e, W(e))))
    return T, P, m, A
@mesh
def wolfCloak():
    """two wolves' pelts side by side over the shoulders, sewn down the back, their forelegs tied at the breast, their tails behind his knees"""
    R = np.random.RandomState(8); U = over(); ridge = lambda q: np.exp(-((np.abs(q[:, 0]) - .125 - .02 * ss(1.0, .6, q[:, 2])) / .036) ** 2) * ss(1.52, 1.40, q[:, 2]) + .35 * ss(1.40, 1.50, q[:, 2])
    T, P, m, A = drape(U, .012, .520, lambda x, a: -.055 * np.exp(-((np.abs(x) - .15) / .07) ** 2) + .060 * np.exp(-(x / .035) ** 2) + .016 * np.sin(x * 60 + 1), WOLF, ridge, R, 2300, .078)
    j0 = len(A) // 2; W = cloaked
    for i in range(12): z = 11 + i * 2 if 11 + i * 2 < len(P) else None; c = P[z, j0] if z else None; (T.append((tube([c + V(-.014, .010, .008), c + V(0, .014, 0), c + V(.014, .010, -.008)], [.0030, .0030], 4, 2, WOLF[0] * 1.2), W)) if z else None)
    for s in (-1, 1):       # tails
        j = int(np.argmin(np.abs(P[-1, :, 0] - s * .150) + 9 * ~m[-1])); a = P[-5, j]; Q = [a + V(0, .012, 0), a + V(s * .006, .034, -.07), a + V(s * .012, .040, -.16), a + V(s * .004, .030, -.25)]; q = lock(Q, [.020, .036, .038, .006], [.018, .032, .034, .006], (0, 1, 0), 9, .2, 6); u = ss(a[2] - .20, a[2] - .26, q.p[:, 2])[:, None]; q.c = lerp(np.broadcast_to(WOLF[1] * .8, q.p.shape), WOLF[0] * .8, u); T.append((q, W)); T.append(coat(q, 170, .060, .020, WOLF, R, (0, .15, -1), W, None, .30, lambda P, z=a[2]: -.7 * ss(z - .17, z - .24, P[:, 2])))
        e = P[4, 0 if s < 0 else -1]; e = e if np.sign(e[0]) == s else P[4, -1 if s < 0 else 0]; b = rays(U, V(s * .052, .012, 1.335)[None], V(0, -1, 0)[None], .020, .02)[0]; T += flat_paw([e + V(s * .012, -.002, .012), lerp(e, b, .5) + V(0, -.012, 0), b, b + V(s * .004, -.006, -.055), b + V(s * .006, -.004, -.095)], .036, WOLF, R, ('Spine2', 'Spine1'), None, 110, .040)
    a, b = (rays(U, V(s * .050, .012, 1.350)[None], V(0, -1, 0)[None], .036, .02)[0] for s in (-1, 1)); T += [(q, ('Spine2', 'Spine1')) for q in rope([a, (a + b) / 2 + V(0, -.008, -.008), b], .0075, 5)]; c = (a + b) / 2 + V(0, -.012, -.006); T += [(bead(c, .012, '#d8c9a4'), ('Spine2', 'Spine1'))]; T += [(q, ('Spine2', 'Spine1')) for s in (-1, 1) for q in rope([c, c + V(s * .010, -.004, -.04), c + V(s * .016, .004, -.085)], .0055, 4)]
    return T
@mesh
def bearCape():
    """the Old Man's hide: long grizzled fur from the shoulders to the calf, the skin of his head over the left shoulder, a clawed paw across the breast"""
    R = np.random.RandomState(21); U = over(); hump = lambda q: ss(1.20, 1.46, q[:, 2]); ridge = lambda q: .75 * np.exp(-(q[:, 0] / .075) ** 2) * ss(1.45, 1.25, q[:, 2]) + .35 * ss(.80, .55, q[:, 2]) - .75 * hump(q) * (.5 + fbm(q[:, 0] * 14, q[:, 1] * 14, q[:, 2] * 14))
    T, P, m, A = drape(U, .022, .455, lambda x, a: .055 * np.exp(-(x / .06) ** 2) - .045 * np.exp(-((np.abs(x) - .20) / .07) ** 2) + .020 * np.sin(x * 34 + 2), BEAR, ridge, R, 2500, .100, .016, 1.40, .280, (5, .018), .115)
    W3 = ('Spine2',); wt = lambda p: {'mixamorig:Spine2': .72 - .0 * p[:, 0], 'mixamorig:LeftShoulder': .28 + .0 * p[:, 0]}
    # the head's skin, built looking along -y on the ground, then laid over the shoulder with its nose to the breast
    h = Field((-.14, -.24, -.06), (.14, .13, .13), .0052); h.ell((0, .015, .022), (.096, .100, .060)); h.ell((0, -.055, .018), (.074, .062, .044), .03); h.chain([(0, -.085, .016), (0, -.130, .008), (0, -.158, .002)], [.047, .043, .037], .022, flat=1.22, up=(1, 0, 0)); h.ell((0, -.190, .016), (.025, .013, .016), .006)
    for s in (-1, 1): h.ell((s * .060, -.030, .030), (.036, .045, .030), .02); h.ell((s * .043, -.082, .044), (.017, .010, .007), .006, rot(0, s * .3, s * .5), cut=True); h.limb((s * .020, -.090, .058), (s * .058, -.066, .056), .010, .008, .012); h.ell((s * .088, .004, .066), (.040, .017, .040), .010, rot(-.25, s * .55, 0)); h.ell((s * .090, -.011, .074), (.027, .013, .027), .006, rot(-.25, s * .55, 0), cut=True); h.ell((s * .013, -.201, .013), (.005, .006, .005), .003, cut=True)
    h.limb((0, -.196, .000), (0, -.184, -.012), .003, .003, .004, cut=True); h.d = np.maximum(h.d, -.030 - h.grid()[3] - .5 * np.maximum(0, h.grid()[2] - .02)).astype(F); b = fewer(whole(h.mesh(0)), 3200); b.normals(); p = b.p; x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; n = fbm(p[:, 0] * 30, p[:, 1] * 30, p[:, 2] * 30); t = np.clip(.35 + .8 * (n - .5), 0, 1)[:, None]; c = lerp(BEAR[0] * 1.1, BEAR[1] * 1.1, t); c = lerp(c, hx('#a88862'), (ss(-.112, -.140, y + .25 * np.maximum(0, .02 - z)) * .9)[:, None]); c = lerp(c, hx('#191412'), (ss(-.176, -.184, y) * ss(-.002, .005, z) * ss(.030, .022, x))[:, None]); c = lerp(c, hx('#14100e'), np.exp(-((x - .043) / .018) ** 2 - ((y + .084) / .011) ** 2 - ((z - .044) / .014) ** 2)[:, None]); c = lerp(c, hx('#8d6f58'), np.exp(-((x - .090) / .022) ** 2 - ((y + .006) / .012) ** 2 - ((z - .072) / .022) ** 2)[:, None] * .9); b.c = c; b.shade(h, .02, (.45, .40, .42), .08)
    fu, i = furred(b, 760, .032, .014, BEAR, R, lambda P, N: np.stack([P[:, 0] * 2.0, P[:, 1] * 0 + .8, P[:, 2] * 0 - .25], 1), lambda q: ss(-.150, -.100, q[:, 1]) * (1 - .99 * np.exp(-((np.abs(q[:, 0]) - .043) / .026) ** 2 - ((q[:, 1] + .088) / .026) ** 2)) * np.where((np.abs(q[:, 0]) > .060) & (q[:, 2] > .055), np.where(q[:, 1] > .006, .5, .0), 1), .30, lambda P: .25 * (P[:, 1] > 0) + .1)
    for s in (-1, 1):       # the eyes, shut and sewn
        e = np.array([rays(h, V(s * x_, y_, .0)[None], V(s * .25, -.12, .95)[None], .0015, .01, .12)[0] for x_, y_ in ((.018, -.098), (.030, -.092), (.042, -.080), (.050, -.066))]); q = lock(e, [.003, .0085, .0085, .003], [.003, .0045, .0045, .003], (s * .25, -.12, .95), 6, 0, 5); q.paint(hx('#0f0b0a')); fu = join([fu, q])
        for t in (.25, .5, .75): c = spline(e, t); q = tube([c + V(0, .009, .002), c + V(0, 0, .006), c + V(0, -.009, .002)], [.0018, .0018], 4, 2, SINEW * .8); q.normals() if q.n is None else None; fu = join([fu, q])
    M_ = rot(0, 0, .16) @ rot(1.16, 0, 0) @ rot(0, .20, 0) @ np.diag([1, 1, .74]); at = rays(U, V(.140, .012, 1.41)[None], V(0, -.88, .48)[None], .016, .02)[0]
    for q in (b, fu): q.p = (q.p * .86) @ M_.T + at; q.n = q.n @ np.linalg.inv(M_); q.n /= np.linalg.norm(q.n, axis=1, keepdims=True) + 1e-9; T.append((q, wt))
    # the paw over the right shoulder, drawn across the breast to a ring of bone under the jaw
    e = P[5, 0]; e = e if e[0] < 0 else P[5, -1]; S = [rays(U, V(x, .012, z)[None], V(0, -1, 0)[None], .030, .02)[0] for x, z in ((-.070, 1.395), (-.022, 1.335), (.018, 1.285), (.040, 1.255))]; T += flat_paw([e + V(-.03, 0, .02)] + S, .056, BEAR, R, ('Spine2', 'Spine1'), '#c9b893', 230, .058)
    c = rays(U, V(-.040, .012, 1.360)[None], V(0, -1, 0)[None], .062, .02)[0]; T.append((tube([c + V(math.cos(t) * .024, -.003 * math.sin(t), math.sin(t) * .024) for t in np.linspace(0, 6.283, 17)], [.0062, .0062], 6, 18, hx('#d9cba6')), ('Spine2', 'Spine1'))); d = c + V(.07, .010, .03); T += [(q, ('Spine2', 'Spine1')) for q in rope([c + V(.018, 0, .012), (c + d) / 2 + V(0, -.012, .004), d], .0075, 4)]
    return T
@mesh
def wolfHood():
    """a wolf's scalp and neck made a hood: roomy enough for his hair and the knot of his braid, the ears left on, the brow of the beast over his own, its neck fur over the shoulders"""
    R = np.random.RandomState(13); C = V(0, .012, 1.5735); cm = lambda x, y, z: V(x, y, z) * .0101 + C; U = over(); lo, hi = (-.27, -.21, 1.34), (.27, .29, 1.93); vx = .0068
    def body(f, o):       # his head, hair, knot and braid, and the shoulders, all with room
        f.ell(cm(0, 1.7, 17.2), V(.1070, .124, .1070) + o); f.ell(cm(0, 9.6, 18.4), V(.070, .074, .062) + o, .05); f.chain([cm(0, 5.6, 10), cm(0, 6.2, 2), cm(0, 5.8, -5)], [.090 + o, .087 + o, .096 + o], .05, flat=1.20, up=(1, 0, 0)); f.chain([cm(0, 12.6, 12), cm(0, 12.2, 3), cm(0, 12.6, -5)], [.040 + o] * 3, .04)
        G = np.stack(np.broadcast_arrays(*f.grid()[1:]), -1); s = U.at(G.reshape(-1, 3)).reshape(G.shape[:3]) + .021 - o; r = np.sqrt((G[..., 0] / 1.22) ** 2 + (G[..., 1] - .025) ** 2); s = np.maximum(s, np.maximum(r - .158 - .018 * np.sin(np.arctan2(G[..., 0], G[..., 1]) * 6 + 1) , 1.42 - G[..., 2])); f.d = smin(f.d, s.astype(F), .035).astype(F); return f
    f = body(Field(lo, hi, vx), .013); g = body(Field(lo, hi, vx), .003); X, Y, Z = f.grid()[1:]
    f.ell(cm(0, -8.4, 22.4), (.062, .046, .022), .03, rot(.55, 0, 0)); f.chain([cm(0, -8.0, 23.6), cm(0, -12.0, 23.0), cm(0, -15.6, 21.9)], [.040, .030, .0215], .028, flat=.80, up=(0, 0, 1)); f.ell(cm(0, -17.0, 22.2), (.015, .010, .011), .006)       # the beast's brow, running to its muzzle and nose, over his own forehead
    for s in (-1, 1): f.limb(cm(s * 1.9, -9.8, 24.3), cm(s * 5.6, -6.4, 24.9), .012, .011, .016); f.ell(cm(s * 3.0, -11.0, 23.9), (.012, .009, .0055), .005, rot(.3, s * .5, s * .5), cut=True)
    f.d = np.maximum(f.d, -g.d); m_ = np.maximum(-(Z - (1.42 + .0)), 0)
    # the opening: from the brow down past the ears, wide below for the beard
    edge = np.interp(((Z - C[2]) / .0101).ravel(), [-14, -8, 0, 6, 12, 17, 20.5, 22], [-1.5, -2.2, -3.2, -3.4, -4.2, -6.5, -9.5, -16]).reshape(Z.shape) * .0101 + C[1]; wd = np.interp(((Z - C[2]) / .0101).ravel(), [-14, -6, 0, 8, 16, 20, 22], [7.5, 9.6, 11.5, 12.5, 12, 10, 7]).reshape(Z.shape) * .0101
    f.d = np.maximum(f.d, -np.maximum(np.maximum(Y - edge, np.abs(X) - wd), Z - (C[2] + .0101 * (21.2 - .10 * (np.abs(X) / .0101) ** 2 * .35)))).astype(F)
    k = whole(f.mesh(0)); inside = lambda p: g.at(p) < .0065; k = fewer(k, 6400, lambda p: np.where(inside(p), .06, .5), 2.5); k.normals(); q = k.p; inn = inside(q); ridge = lambda q: np.exp(-(q[:, 0] / .030) ** 2) * ss(1.55, 1.70, q[:, 2]) * .9 + .45 * np.exp(-((np.abs(q[:, 0]) - .062) / .018) ** 2) * ss(-.03, -.07, q[:, 1]) * ss(1.76, 1.80, q[:, 2]) - .35 * ss(1.55, 1.46, q[:, 2]); k.c = np.where(inn[:, None], INNER * .8, pelt(q, WOLF, ridge, R) * .60); hd = (q - C) / .0101; mz = ss(-10.5, -13.0, hd[:, 1]) * ss(20.5, 21.2, hd[:, 2]) * ~inn; k.c = lerp(k.c, lerp(WOLF[1], WOLF[2], .35), (mz * .8)[:, None]); k.c = lerp(k.c, hx('#1b1614'), np.clip(ss(-16.3, -16.9, hd[:, 1]) + np.exp(-((np.abs(hd[:, 0]) - 3.0) / 1.2) ** 2 - ((hd[:, 1] + 10.9) / .9) ** 2 - ((hd[:, 2] - 23.8) / .7) ** 2) * 1.2, 0, 1)[:, None] * ~inn[:, None]); k.shade(f, .03, (.52, .48, .50), .08)
    def wt(p):
        z = p[:, 2]; e = ss(.075, .125, np.abs(p[:, 0]) + .3 * np.maximum(0, 1.48 - z)) * ss(1.590, 1.545, z); h = ss(1.500, 1.585, z) * (1 - e); lo_ = 1 - h; nk = lo_ * ss(1.455, 1.520, z) * .55 * (1 - e); n_, W_ = weights(p - V(0, 0, .030)); o = {a: W_[i] * (lo_ - nk) * e for i, a in enumerate(n_)}       # its collar lies on the shoulders and goes down with them
        for a, w in (('Head', h), ('Neck', nk), ('Spine2', (lo_ - nk) * (1 - e))): o['mixamorig:' + a] = o.get('mixamorig:' + a, 0) + w
        return o
    T = [(k, wt)]; o = Skin(k.p, k.f[~inn[k.f].any(1)]); o.n, o.c = k.n, k.c
    dirn = lambda P, N: np.stack([P[:, 0] * 1.2, np.where(P[:, 2] > 1.68, .8, (P[:, 1] - .03) * 3), np.where(P[:, 2] > 1.68, .1 - 1.1 * ss(0, .13, P[:, 1]), -1)], 1); fu, i = furred(o, 1900, .060, .0165, WOLF, R, dirn, lambda q: 1 - .97 * ss(-.110, -.128, q[:, 1]), .28, lambda Q: .15 - .85 * ridge(Q)); fu.c = fu.c * (1 - .58 * np.repeat(np.clip(np.exp(-(k.p[i, 0] / .034) ** 2) * ss(-.10, -.05, k.p[i, 1]), 0, 1), 6))[:, None]; w0 = wt(k.p); T.append((fu, rooted(i, {a: b[i] for a, b in w0.items()})))
    # a ruff round the opening
    ring_ = []
    for s in (1, -1): Zc = np.linspace(-6.5, 19.5, 15); y = np.interp(Zc, [-14, -8, 0, 6, 12, 17, 20.5], [-1.5, -2.2, -3.2, -3.4, -4.2, -6.5, -9.0]); ring_.append([rays(f, V(0, C[1] + yy * .0101 + .006, C[2] + zz * .0101)[None], V(s, 0, 0)[None], -.006, .03, .25)[0] for zz, yy in zip(Zc, y)])
    top = [rays(f, V(x, -.02, C[2] + .0101 * 17)[None], V(0, -.80, .60)[None], -.004, .02, .25)[0] for x in np.linspace(.055, -.055, 7)]; E = np.array(ring_[0] + top + ring_[1][::-1]); E = np.stack([np.convolve(np.pad(E[:, a], 1, 'edge'), [.25, .5, .25], 'valid') for a in range(3)], 1); r = lock(E, [.013, .015, .013], [.012, .013, .012], lambda p: V(p[0], -.06, .02), 60, .2, 5); r.paint(WOLF[2] * .72); T.append((r, wt)); T.append(coat(r, 330, .034, .014, (WOLF[1], lerp(WOLF[1], WOLF[2], .6), hx('#e4dccb')), R, lambda P, N: np.stack([P[:, 0] * 6, P[:, 0] * 0 + .55, P[:, 0] * 0 - .25], 1), wt, None, .5))
    for s in (-1, 1):       # the ears, stiff yet
        e = Field((-.05, -.04, -.03), (.05, .04, .13), .0042); e.chain([(0, 0, -.01), (0, .002, .045), (s * .004, .004, .100)], [.037, .030, .004], .01, flat=.42, up=(0, 1, 0)) if False else e.put(lambda X, Y, Z: np.maximum(np.sqrt((X / (.036 * np.clip(1 - (Z / .104).clip(0, 1) ** 1.6, .05, 1))) ** 2 + ((Y - .004) / .014) ** 2) - 1, 0) * .012 + np.minimum(np.sqrt((X / (.036 * np.clip(1 - (Z / .104).clip(0, 1) ** 1.6, .05, 1))) ** 2 + ((Y - .004) / .014) ** 2) - 1, 0) * .012 + np.maximum(np.maximum(Z - .102, -.02 - Z), 0), V(-.045, -.02, -.025), V(.045, .025, .11)); e.put(lambda X, Y, Z: (np.sqrt((X / (.026 * np.clip(1 - ((Z - .012) / .080).clip(0, 1) ** 1.6, .05, 1))) ** 2 + ((Y + .012) / .013) ** 2) - 1) * .010 + np.maximum(np.maximum(Z - .090, .010 - Z), 0), V(-.03, -.03, .01), V(.03, .01, .09), .003, cut=True)
        a = fewer(whole(e.mesh(0)), 620); a.normals(); front_ = np.exp(-((a.p[:, 1] + .001) / .006) ** 2) * ss(.030, .018, np.abs(a.p[:, 0])) * ss(.008, .02, a.p[:, 2]) * (a.n[:, 1] < .3); a.c = lerp(np.broadcast_to(WOLF[1] * .85, a.p.shape), hx('#8d6f5c'), front_[:, None] * .9); a.c = lerp(a.c, WOLF[0] * .8, (ss(.06, .10, a.p[:, 2]) * .8 * (1 - front_))[:, None]); ho = Skin(a.p, a.f[(front_ < .3)[a.f].all(1)]); ho.n, ho.c = a.n, a.c; fu, _ = furred(ho, 120, .026, .011, WOLF, R, (0, .1, 1), None, .22); M_ = rot(-.98, s * .46, -s * .42); at = rays(f, V(s * .030, .004, 1.735)[None], V(s * .74, .02, .66)[None], -.010, .03)[0]
        if s < 0:       # one of them broken, its tip hanging forward
            for q in (a, fu): b = 1.75 * ss(.038, .078, q.p[:, 2]); dz = np.maximum(0, q.p[:, 2] - .046); q.p = np.stack([q.p[:, 0] - .3 * dz * np.sin(b), q.p[:, 1] - dz * np.sin(b), np.minimum(q.p[:, 2], .046) + dz * np.cos(b)], 1)
        for q in (a, fu): q.p = (q.p * .98) @ M_.T + at; q.n = q.n @ M_.T; T.append((q, 'Head'))
    return T
HERS = ['wolfHood', 'wolfTunic', 'wolfCloak', 'bearCape']
if __name__ == '__main__':
    A_ = sys.argv[sys.argv.index('--') + 1:]; people_kit.CACHE = CACHE; os.makedirs(CACHE, exist_ok=True)
    if A_[0] == 'rig': do_rig()
    elif A_[0] == 'part': [keepon(n, M[n]()) for n in A_[1:]]
    else: do_join(A_[1], HERS, False)
