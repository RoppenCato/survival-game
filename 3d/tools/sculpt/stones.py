"""blender -b --factory-startup -P tools/sculpt/stones.py -- data/rocks : Norwegian grey stone, broken on its planes and worn round
again, lichen in rosettes and moss where the rain stays; loose stones, boulders, standing formations, the graves, the way stones"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from out import *
O = Out(sys.argv[sys.argv.index('--') + 1])
def unit(v): v = np.array(v, float); return v / np.linalg.norm(v)
def smax(a, b, k): return -smin(-a, -b, k)
GREY, DEEP, PALE, LICH, OCHRE, MOSS = hx('#8b8c88'), hx('#56606c'), hx('#b5ae9e'), hx('#c3c6a6'), hx('#b98f3f'), hx('#56602f')
def cracks(seed, S, n):
    """n long cracks through a stone: planes that wander, each only part of the way"""
    R = np.random.RandomState(seed * 3 + 5); K = [(unit(R.normal(size=3) * V(1, 1, .5)), R.uniform(-.35, .35), R.uniform(0, 9), unit(R.normal(size=3))) for _ in range(n)]
    def near(X, Y, Z):
        d = 9.0
        for u, h, q, w in K: e = np.abs((u[0] * X + u[1] * Y + u[2] * Z) / S - h + .10 * (noise(X / S * 3 + q, Y / S * 3, Z / S * 3) - .5) + .04 * (noise(X / S * 9 + q, Y / S * 9, Z / S * 9) - .5)); d = np.minimum(d, e + ss(-.05, -.25, (w[0] * X + w[1] * Y + w[2] * Z) / S) * .2)
        return d * S
    return near
def paint(k, f, seed, scale, moss=.5, lichen=1.0, wet=0.0, crack=None, vox=.05):
    """grey granite: patches with an edge to them, worn light along the ridges, dark in the cracks; lichen in small clusters; moss on top"""
    k.normals(); p, n = k.p / scale, k.n; a = fbm(p[:, 0] * 1.6 + seed, p[:, 1] * 1.6, p[:, 2] * 2.6); b = noise(p[:, 0] * 6 + seed, p[:, 1] * 6, p[:, 2] * 6); c = lerp(np.broadcast_to(GREY, k.p.shape), DEEP, (ss(.47, .42, a) * .42)[:, None]); c = lerp(c, PALE, (ss(.58, .62, a * .7 + b * .3) * .32 + ss(.5, 1, n[:, 2]) * .18)[:, None]); c = c * (1 + .10 * (b - .5))[:, None]
    dd = max(.05 * scale, vox * 1.6); rid = ss(.16, .42, 1 + f.at(k.p - n * dd) / dd); c = lerp(c, PALE * 1.06, (rid * .75)[:, None])
    if crack is not None: c = lerp(c, hx('#383c42'), (ss(vox * .85, vox * .25, crack(k.p[:, 0], k.p[:, 1], k.p[:, 2])) * .85)[:, None])
    R = np.random.RandomState(seed * 7 + 1); m = len(p)
    for i in range(int(7 * lichen)):      # a cluster of small spots, one in five of them orange
        q = k.p[R.randint(m)]; o = i % 5 == 0
        for j in range(4 if o else 9): u = q + R.normal(size=3) * (.05 if o else .09) * max(.6, scale); d = np.linalg.norm(k.p - u, axis=1) / max(R.uniform(.02, .05) * (1.2 if o else 1.6) * max(.7, scale), vox * .8); c = lerp(c, OCHRE if o else LICH, (ss(1.0, .72, d) * .72)[:, None])
    if moss: mm = ss(.62, .70, n[:, 2] + .55 * (fbm(p[:, 0] * 2.4 + seed + 9, p[:, 1] * 2.4, p[:, 2] * 2.4) - .5) + .26 * (noise(p[:, 0] * 11, p[:, 1] * 11, p[:, 2] * 11) - .5)) * min(1, moss * 1.5); c = lerp(c, MOSS * (.78 + .5 * b)[:, None], np.clip(mm, 0, .82)[:, None])
    z = k.p[:, 2]; z = (z - z.min()) / (np.ptp(z) + 1e-9); c = lerp(c, DEEP * .8, (ss(.22, .0, z) * .55)[:, None]); k.c = np.clip(c, 0, 1); return k.shade(f, .10 * scale, (.52, .50, .54), .10)
def rock(name, seed, r, planes=12, cut=(.55, .95), k=.03, rough=.045, vox=.05, c=(0, 0, 0), strata=0.0, up=.35, moss=.5, lichen=1.0, extra=None, R0=None, fis=0, far=3.4):
    r = np.array(r, float); S = float(r.max()); out = []
    for lod in (0, 1):
        vx = vox * S * (1 if lod == 0 else far); R = np.random.RandomState(seed); f = Field(-r * 1.35 + c, r * 1.35 + c, vx); f.ell(c, r * 1.12); X, Y, Z = f.grid()[1:]
        for i in range(planes): n = unit(R.normal(size=3) * V(1, 1, .8)); h = R.uniform(*cut) * np.linalg.norm(n * r); f.d = smax(f.d, (n[0] * (X - c[0]) + n[1] * (Y - c[1]) + n[2] * (Z - c[2]) - h), k * S).astype(F)
        if extra: extra(f)
        t = unit([.3, .15, 1]); f.push(lambda X, Y, Z: (rough * S * (fbm(X / S * 2.6 + seed, Y / S * 2.6, Z / S * 2.6) - .5) * 2) + (strata * S * (np.abs(((X * t[0] + Y * t[1] + Z * t[2]) / S * 5.5 + noise(X / S * 2, Y / S * 2, seed)) % 1 - .5) - .25) if strata else 0)); ck = cracks(seed, S, fis) if fis else None; f.push(lambda X, Y, Z: -vx * .55 * ss(vx * .9, vx * .2, ck(X, Y, Z))) if ck else None; q = f.mesh(None); paint(q, f, seed, S, moss, 0 if lod else lichen, 0, ck, vx); out.append(q)
    return out
def cutfloor(L, z=-.12): return L
if __name__ == '__main__':
    for i, (r, z) in enumerate([((.50, .42, .34), .12), ((.52, .55, .17), .05), ((.36, .30, .42), .18), ((.44, .37, .31), .12), ((.54, .39, .26), .10), ((.55, .34, .36), .15)]): O.add('rock_%d' % (i + 1), *rock('', 101 + i, r, c=(0, 0, z), vox=.075, moss=.45, planes=11))
    for i, r in enumerate([(1.20, .95, .78), (1.10, .76, .80), (1.02, .84, .72), (1.05, .74, .70), (1.10, .84, .62), (1.22, 1.05, .84)]): O.add('boulder_%d' % (i + 1), *rock('', 201 + i, r, c=(0, 0, .10 if i in (0, 5) else .22), vox=.044, fis=2 + i % 3, planes=13, rough=.05, strata=.018 if i % 2 else 0, moss=.8))
    # outcrops: the bedrock itself, three to five slabs lying to one tilt, stepping up out of the turf (the page stands them 1.75 times as large)
    for i, (n, len_, tl, tw_) in enumerate([(4, 1.10, .26, .1), (3, .92, -.32, .3), (5, 1.25, .22, -.2), (4, 1.0, -.24, -.4), (3, 1.15, .34, .2), (5, 1.05, -.28, .5)]):
        def slabs(f, i=i, n=n, len_=len_, tl=tl, tw_=tw_):
            X, Y, Z = f.grid()[1:]; f.d[...] = f.far; Rr = np.random.RandomState(400 + i); M = rot(.10, tl, tw_)
            for s in range(n):
                t = s / (n - 1); th = Rr.uniform(.15, .23); c = V(lerp(-.42, .42, t) * len_ * (1 if tl > 0 else -1), Rr.uniform(-.16, .16), [.04, .20, .40, .26, .10][s] + (.10 if n < 5 else 0)); h = V(len_ * Rr.uniform(.36, .52), Rr.uniform(.36, .56), th); p = [(X - c[0]) * M[0, a] + (Y - c[1]) * M[1, a] + (Z - c[2]) * M[2, a] for a in range(3)]; d = np.maximum(p[2] - h[2], -p[2] - h[2] - c[2] - .25)
                for k in range(7): a = k / 7 * 6.283 + Rr.uniform(-.3, .3); d = smax(d, (math.cos(a) * p[0] / h[0] + math.sin(a) * p[1] / h[1] - Rr.uniform(.80, 1.05)) * min(h[0], h[1]) + p[2] * Rr.uniform(-.25, .25), .035)
                f.d = np.minimum(f.d, d).astype(F)
            f.d = np.minimum(f.d, d_ell(X, Y, Z, V(0, 0, -.12), V(len_ * .80, .52, .30))).astype(F)
        O.add('rockFormation_%d' % (i + 1), *rock('', 301 + i, (1.30, .95, .85), c=(0, 0, .30), vox=.034, planes=0, rough=.022, strata=.014, moss=.75, fis=3, far=1.9, extra=slabs))
    # --- the graves: an earth mound ringed with stones, a head stone; Thorgunna's taller and carved
    def stone(seed, c, r, vox=.17, moss=.4): q = rock('', seed, r, c=(0, 0, 0), vox=vox, planes=9, moss=moss, lichen=.5)[0]; return q.move(t=c)
    def mound(rx, ry, h, seed):
        f = Field((-rx - .2, -ry - .2, -.35), (rx + .2, ry + .2, h + .2), .085); f.ell((0, 0, -.12), (rx, ry, h + .12)); f.push(lambda X, Y, Z: .05 * (fbm(X * 4 + seed, Y * 4, Z * 4) - .5) * 2); k = f.mesh(None); k.normals(); g = fbm(k.p[:, 0] * 5, k.p[:, 1] * 5, seed); k.c = lerp(lerp(hx('#54772f'), hx('#6d9240'), ss(.4, .7, g)[:, None]), hx('#6d5238'), (ss(.35, .0, k.p[:, 2] / h) * .8)[:, None]); k.shade(f, .1); return k
    def blades(seed, n, rx, ry, h):
        R = np.random.RandomState(seed); a = R.uniform(0, 6.28, n); d = np.sqrt(R.uniform(0, .8, n)); x, y = np.cos(a) * d * rx, np.sin(a) * d * ry; z = h * np.sqrt(np.maximum(0, 1 - d ** 2)) - .03; D = np.stack([np.cos(a) * .4 + R.normal(size=n) * .3, np.sin(a) * .4 + R.normal(size=n) * .3, np.ones(n)], 1); return cards(np.stack([x, y, z], 1), D, np.stack([np.cos(a) * .3, np.sin(a) * .3, np.ones(n)], 1), .022, R.uniform(.09, .22, n), lerp(hx('#5c8534'), hx('#97bb58'), R.uniform(0, 1, (n, 1))), 0, .1, 1.15)
    for i, (rx, ry, h, hs) in enumerate([(.62, 1.02, .56, .92), (.66, 1.10, .62, 1.08)]):
        L = [mound(rx, ry, h, 5 + i), blades(i, 620, rx, ry, h)]; m = 23
        for j in range(m): a = j / m * 6.283 + .1; R = np.random.RandomState(40 * i + j); L.append(stone(500 + j + 20 * i, (math.cos(a) * rx * 1.02, math.sin(a) * ry * 1.02, .04), (R.uniform(.12, .17), R.uniform(.11, .15), R.uniform(.10, .16))))
        L.append(rock('', 540 + i, (.21, .10, hs * .72), c=(0, ry * .98, hs * .42), vox=.07, planes=9, moss=.3)[0]); O.add('graveMound_%d' % (i + 1), join(L))
    # Thorgunna's: a slab taller than a man, a serpent laid along its edge with the runes between its two lines, as the stones of the time
    f = Field((-.62, -.28, -.45), (.62, .28, 2.24), .026); f.box((0, 0, .78), (.44, .095, 1.30), rd=.05); X, Y, Z = f.grid()[1:]; f.d = smax(f.d, np.abs(X + .06) * .62 + (Z - 2.02) * .9 - .06, .06).astype(F); f.d = smax(f.d, np.abs(X) - .455 + .05 * ss(1.4, .0, Z) * (X > 0), .03).astype(F); f.push(lambda X, Y, Z: .016 * (fbm(X * 5, Y * 5, Z * 5) - .5) * 2 * ss(.02, -.06, -Y) + .006 * (fbm(X * 9, Y * 9, Z * 9) - .5)); s = f.mesh(None); paint(s, f, 77, .8, .30, .5, 0, None, .026); ST = [s]; RED = hx('#8c3b2a')
    ys = np.arange(-.20, .02, .003)
    def on(x, z, up=.0022): v = f.at(np.stack([ys * 0 + x, ys, ys * 0 + z], 1)); k = np.nonzero(v < 0)[0]; return V(x, (ys[k[0]] if len(k) else -.095) - up, z)
    def cut(P, w=.011, n=None): P = [V(q[0], 0, q[1] * .86 + .30) for q in P]; n = n or max(2, int(sum(np.linalg.norm(P[k + 1] - P[k]) for k in range(len(P) - 1)) / .035)); Q = [spline(np.array(P), t) if len(P) > 2 else lerp(P[0], P[1], t) for t in np.linspace(0, 1, n + 1)]; b = lock([on(q[0], q[2]) for q in Q], [w] * 2, [.0016] * 2, (0, -1, 0), n, 0, 5); b.paint(RED); b.c *= (.86 + .28 * noise(b.p[:, 0] * 40, b.p[:, 1], b.p[:, 2] * 40))[:, None]; ST.append(b)
    PT = np.array([V(-.335, 0, .40), V(-.340, 0, .75), V(-.340, 0, 1.15), V(-.325, 0, 1.48), V(-.215, 0, 1.75), V(-.03, 0, 1.86), V(.165, 0, 1.74), V(.285, 0, 1.46), V(.305, 0, 1.12), V(.300, 0, .78), V(.270, 0, .52)]); T = np.linspace(0, 1, 60); Q = np.array([spline(PT, t) for t in T]); G = np.gradient(Q, axis=0); G /= np.linalg.norm(G, axis=1, keepdims=True); Nn = np.stack([G[:, 2], G[:, 1] * 0, -G[:, 0]], 1); hw = .066
    for sd in (-1, 1): e = Q + Nn * hw * sd; cut([(q[0], q[2]) for q in e], .011, 60)
    # the head, looking out, with its eye, its jaw and its ear; the tail comes in over itself and curls in the middle
    cut([(-.401, .40), (-.415, .33), (-.395, .26), (-.325, .215), (-.262, .235), (-.275, .28), (-.255, .315), (-.269, .40)]); cut([(-.318, .22), (-.30, .275), (-.335, .30)], .009); cut([(-.365, .315), (-.345, .338), (-.325, .315), (-.345, .295), (-.365, .315)], .008, 10)
    cut([(.336, .52), (.315, .33), (.16, .24), (-.02, .32), (-.135, .52), (-.10, .76), (.05, .86), (.130, .99), (.10, 1.19), (-.03, 1.27), (-.165, 1.15), (-.15, 1.0)]); cut([(.204, .52), (.19, .42), (.115, .355), (.02, .42), (-.055, .55), (-.02, .69), (.09, .77), (.195, .95), (.180, 1.20), (.07, 1.345), (-.10, 1.345), (-.22, 1.22), (-.15, 1.0)]); cut([(-.15, 1.0), (-.10, .95), (-.05, 1.0), (-.10, 1.06), (-.165, 1.09)], .009)
    for a, b in (((-.026, 1.40), (-.026, 1.58)), ((.026, 1.40), (.026, 1.58)), ((-.026, 1.40), (.026, 1.40)), ((-.026, 1.58), (-.105, 1.58)), ((.026, 1.58), (.105, 1.58)), ((-.105, 1.58), (-.105, 1.655)), ((.105, 1.58), (.105, 1.655)), ((-.105, 1.655), (0, 1.70)), ((.105, 1.655), (0, 1.70))): cut([a, b], .009)      # a hammer, as on the stones raised by those who kept to the old ways
    # LORE? the words are the Lore Director's to give; till then: "this stone after Thorgunna" (stain thisi aft thurkunu), in the short row's runes
    RU = {'s': [((0, 1), (0, .52)), ((0, .52), (.3, .40)), ((.3, .5), (.3, 0))], 't': [((0, 0), (0, 1)), ((0, 1), (-.32, .74))], 'a': [((0, 0), (0, 1)), ((0, .62), (.30, .46))], 'i': [((0, 0), (0, 1))], 'n': [((0, 0), (0, 1)), ((-.02, .60), (-.30, .44)), ((0, .58), (.26, .44))], 'th': [((-.1, 0), (-.1, 1)), ((-.1, .74), (.2, .50)), ((.2, .50), (-.1, .26))], 'f': [((-.1, 0), (-.1, 1)), ((-.1, .36), (.28, .84)), ((-.1, .62), (.16, .98))], 'u': [((-.2, 0), (-.2, 1)), ((-.2, 1), (.2, .62)), ((.2, .62), (.2, 0))], 'r': [((-.15, 0), (-.15, 1)), ((-.15, 1), (.17, .74)), ((.17, .74), (-.12, .5)), ((-.12, .5), (.2, 0))], 'k': [((-.1, 0), (-.1, 1)), ((-.1, .46), (.24, .94))], ':': [((-.05, .34), (.05, .34)), ((-.05, .64), (.05, .64))]}
    W_ = 's t a i n : th i s i : a f t : th u r k u n u'.split(); Ls = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); hgt = .100
    for k, ch in enumerate(W_):
        d = lerp(.07, Ls[-1] - .06, k / (len(W_) - 1)); q = np.array([np.interp(d, Ls, Q[:, a]) for a in range(3)]); g = np.array([np.interp(d, Ls, G[:, a]) for a in range(3)]); m = V(g[2], 0, -g[0]) * -1
        for a, b in RU[ch]: P2 = [q + g * u[0] * hgt + m * (u[1] - .5) * hgt for u in (a, b)]; cut([(e[0], e[2]) for e in P2], .0085, 3)
    s = join(ST); s.move(t=(0, 1.16, -.02))
    L = [mound(.68, 1.12, .62, 9), blades(9, 700, .68, 1.12, .62), s]
    for j in range(26): a = j / 26 * 6.283; R = np.random.RandomState(900 + j); L.append(stone(600 + j, (math.cos(a) * .69, math.sin(a) * 1.13, .04), (R.uniform(.13, .19), R.uniform(.11, .16), R.uniform(.10, .16))))
    O.add('graveThorgunna', join(L))
    def chip(f, i, r):      # split off a ledge: widest at the ground, flat faces, a slanting top
        X, Y, Z = f.grid()[1:]; R = np.random.RandomState(60 + i)
        for k in range(6): a = k / 6 * 6.283 + R.uniform(-.35, .35); f.d = smax(f.d, math.cos(a) * X + math.sin(a) * Y + .10 * Z - r[1] * R.uniform(.82, 1.0) * (1 + .2 * abs(math.cos(a))), .012).astype(F)
        f.d = smax(f.d, .35 * X * (1 if i else -1) + .2 * Y + Z - r[2] * .84, .015).astype(F)
    for i, (r, h) in enumerate([((.21, .18, .72), .02), ((.23, .17, .84), .02)]): q = rock('', 701 + i, r, c=(0, 0, h), vox=.045, planes=0, moss=.35, extra=lambda f, i=i, r=r: chip(f, i, r)); O.add('trailStone_%d' % (i + 1), join([q[0]] + [stone(720 + i * 5 + j, (math.cos(j * 1.3 + i) * .24, math.sin(j * 1.3 + i) * .22, .02), (.10, .08, .07)) for j in range(5)]))
    O.save()
