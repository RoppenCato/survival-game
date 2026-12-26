"""blender -b --factory-startup -P tools/sculpt/trees.py -- data/trees : spruce (the game's `pine`), oak and birch, three of each, at
their true size (spruce to 13 m, oak 10, birch 12). A trunk that grew, limbs that carry, and leaves laid as leaves."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from out import *
O = Out(sys.argv[sys.argv.index('--') + 1])
def bark(base, dark, light, ridges=9, amp=.10, seed=0, mossy=.0):
    def bump(t, a): return amp * (noise(np.cos(a) * ridges / 3 + seed, np.sin(a) * ridges / 3, t * 5) - .5) * 2
    def col(t, a, p):
        n = noise(np.cos(a) * ridges / 2 + seed, np.sin(a) * ridges / 2, p[:, 2] * 1.1); c = lerp(np.broadcast_to(base, p.shape), dark, ss(.52, .32, n)[:, None] * .75); c = lerp(c, light, ss(.60, .8, n)[:, None] * .6)
        fu = noise(a * ridges / 2.4 + seed + 1.5 * noise(p[:, 2] * 1.7, a), p[:, 2] * .9 + seed); c = lerp(c, dark * .75, (ss(.44, .34, fu) * .8)[:, None]); c = lerp(c, light * 1.05, (ss(.60, .72, fu) * .55)[:, None])
        if mossy: m = ss(1.7, .1, p[:, 2]) * ss(-.3, .7, np.sin(a + 1)) * (.35 + .8 * noise(p[:, 0] * 5, p[:, 1] * 5, p[:, 2] * 3)); c = lerp(c, hx('#6d7a35'), np.clip(m * mossy, 0, 1)[:, None])
        return c * (.80 + .2 * ss(0, .6, p[:, 2]))[:, None]
    return dict(bump=bump, col=col)
def roots(R, r, B, n=6, reach=1.0):
    L = []; R = np.random.RandomState(int(r * 1e4))
    for i in range(n):
        a = i / n * 6.283 + R.uniform(-.3, .3); d = V(math.cos(a), math.sin(a), 0); L.append(tube([d * r * .52 + V(0, 0, 1.15 * reach + r * .5), d * r * .78 + V(0, 0, .55 * reach), d * r * 1.22 + V(0, 0, .16 * reach), d * r * (2.0 + R.uniform(0, .5)) + V(0, 0, -.02), d * r * (3.0 + R.uniform(0, .9)) + V(0, 0, -.20)], [r * .20, r * .40, r * .42, r * .24, r * .06], 8, 9, **B))
    return L
# --- spruce
def spruce(seed, H, W, lean, far=False):
    R = np.random.RandomState(seed); L = []; B = bark(hx('#7d6653'), hx('#554539'), hx('#a28d78'), 11, .12, seed, .5); top = V(lean[0], lean[1], H - .25); ax = [V(0, 0, -.15), V(lean[0] * .05, 0, H * .3), V(lean[0] * .4, lean[1] * .5, H * .65), top]; rb = .021 * H
    L.append(tube(ax, [rb * (1.75 if far else 1.30), rb * .74, rb * .42, .012], 7 if far else 18, 9 if far else 56, **B)); L += [] if far else roots(R, rb * 1.12, B, 6, .8)
    z0 = .19 * H; z = z0; G0, G1, G2 = hx('#24492f'), hx('#3d6e3a'), hx('#7d9d4d'); k = 0; P, D, Nn, Wd, Ln, C = [], [], [], [], [], []
    while z < H - .32:
        t = (z - z0) / (H - z0); LL = min(W * (1 - t) ** .82 * (.62 + .38 * min(1, t * 6 + .4)) + .10, .04 + .25 * (H - z)); n = max(4, int(round(lerp(8.4, 5, t)))) - (1 if far else 0); c0 = spline(np.array(ax), min(1, max(0, z / (H - .25))))
        for i in range(n):
            a = (i + (k % 2) * .5) / n * 6.283 + R.uniform(-.28, .28); l = LL * R.uniform(.74, 1.24); d = V(math.cos(a), math.sin(a), 0); drop = lerp(.46, -.95, t ** 1.15) + R.uniform(-.12, .12); lift = R.uniform(-.10, .10) * (1 - t); c1 = c0 + V(0, 0, lift); Q = [c1, c1 + d * l * .35 + V(0, 0, -.12 * l * drop * 1.2 + .03), c1 + d * l * .72 + V(0, 0, -.42 * l * drop), c1 + d * l + V(0, 0, -.50 * l * drop + .05 * l)]
            if not far or t < .5: L.append(tube(Q, [.020 * l + .008, .010 * l + .006, .004], 3 if far else 4, 2 if far else 4, col=hx('#54443a'), sway=.35))
            m = 4 if far else max(4, int(round(3 + l * 3.4))); br = R.uniform(.84, 1.16)
            for j in range(m):
                u = lerp(.16, 1.0, (j + .3) / m); q = spline(np.array(Q), u); e = spline(np.array(Q), min(1, u + .08)) - spline(np.array(Q), u - .06); e /= np.linalg.norm(e); s0 = np.cross(e, V(0, 0, 1)); s0 /= np.linalg.norm(s0); w = l * (.40 * math.sin(min(1, u * 1.15) * 2.75) + .10) * (1.15 if far else 1)
                for s in ((-1, 1) if j < m - 1 else (-1, 0, 1)):
                    dd = e * (.62 if s else 1) + s0 * s * .86 + V(0, 0, -.24 - .42 * abs(s) * R.uniform(.5, 1.3)); ll = w * R.uniform(.85, 1.2) + .10; P.append(q); D.append(dd); up = V(0, 0, 1.0) + d * .55 + s0 * s * .22; Nn.append(up); Ln.append(ll); Wd.append(ll * (.58 if far else .50) + .04); g = lerp(G0, G1, min(1, u * 1.1)) if u < .75 else lerp(G1, G2, (u - .75) * 1.5); C.append(g * br * R.uniform(.88, 1.12) * lerp(.86, 1.10, t))
        z += min(lerp(.56, .20, t), max(.17, (H - z) * .22)) * R.uniform(.72, 1.30) * (1.35 if far else 1); k += 1
    nC = np.clip(C, 0, 1); L.append(combs(P, D, Nn, Wd, Ln, nC, .8, 2) if far else combs(P, D, Nn, Wd, Ln, nC, .8, 4)); a = np.arange(15) * 2.4; zz = np.repeat([.42, .18, -.04], 5); L.append(combs(top + np.outer(zz, V(0, 0, 1)), np.stack([np.cos(a), np.sin(a), a * 0 + .75], 1), np.stack([np.cos(a) * .5, np.sin(a) * .5, a * 0 + 1], 1), .045, np.repeat([.11, .17, .25], 5), np.repeat(G2[None], 15, 0), .8, 2)); L.append(tube([top - V(0, 0, .5), top + V(0, 0, .75)], [.020, .005], 4, 2, col=lerp(G1, G2, .4), sway=.8))
    if not far:
        for i in range(9): z = R.uniform(.9, z0 + .5); a = R.uniform(0, 6.28); d = V(math.cos(a), math.sin(a), R.uniform(-.25, .1)); l = R.uniform(.3, .9); L.append(tube([d * rb * .5 + V(0, 0, z), d * (rb + l * .5) + V(0, 0, z), d * (rb + l) + V(R.uniform(-.15, .15), R.uniform(-.15, .15), z - .08)], [.018, .012, .003], 4, 3, col=hx('#6d5a4a')))
    return join(L)
# --- leaf trees
def clump(R, c, r, n, col, size, crown, core=True, droop=0.0, far=False, lob=False):
    """a cushion of leaves round a branch's end: a dark heart and leaves standing off it, lit as one soft mass"""
    L = []; r = np.array(r, float); dark, mid, light = col; R = np.random.RandomState(int(abs(c[0] * 911 + c[1] * 577 + c[2] * 131) * 10) % 99991)
    if core: L.append(ball(c, r * (core if core is not True else .78), R.uniform(0, 50), lerp(dark, mid, .85) if far else dark * .95, 7 if far else 9, 4 if far else 6, .22, .5))
    d = rnd(R, n); q = c + d * r * (R.uniform(.84 if core else .40, 1.03, n) * (1 + .22 * (noise(d[:, 0] * 2.2 + c[0], d[:, 1] * 2.2 + c[1], d[:, 2] * 2.2 + c[2]) - .5) * 2))[:, None]; out = d * V(1, 1, .85); gc = q - crown; gc /= np.linalg.norm(gc, axis=1, keepdims=True) + 1e-9; N = out * .75 + gc * .55 + V(0, 0, .28); N /= np.linalg.norm(N, axis=1, keepdims=True); tan = np.cross(out, rnd(R, n)); D = tan * .85 + out * .35 + V(0, 0, -.22 - droop); s = size * R.uniform(.7, 1.3, n); hi = np.clip(N[:, 2] * .55 + .42 + R.uniform(-.24, .24, n), 0, 1); C = lerp(lerp(dark, mid, np.clip(hi * 2, 0, 1)[:, None]), light, (ss(.62, 1.05, hi) * .8)[:, None]); L.append((lobed if lob else cards)(q - N * .03, D, N, s * .74, s * 1.25, np.clip(C * R.uniform(.93, 1.07, (n, 1)), 0, 1), 1.0, .22, 1.08)); return L
def grow(R, p, d, l, r, depth, ends, tubes, B, bend, spread, kids, far):
    q1 = p + d * l * .5 + rnd(R, 1)[0] * l * .10; q2 = p + d * l + V(0, 0, bend * l) + rnd(R, 1)[0] * l * .08; tubes.append(tube([p - d * r * .6, q1, q2], [r, r * .76, r * .56], (4 if far else 7 if depth else 5), 2 if far else 4, sway=0, **B)); e = q2 - q1; e /= np.linalg.norm(e)
    if depth == 0: ends.append((q2, r)); return
    ends.append((lerp(q1, q2, .75) + V(0, 0, .1), -r))
    for i in range(kids):
        a = i / kids * 6.283 + R.uniform(-.5, .5); u = np.cross(e, V(.3, .5, .81)); u /= np.linalg.norm(u); w = np.cross(e, u); dd = e + (u * math.cos(a) + w * math.sin(a)) * spread * R.uniform(.75, 1.25); dd /= np.linalg.norm(dd); grow(R, q2, dd, l * R.uniform(.62, .84), r * .60, depth - 1, ends, tubes, B, bend, spread, kids, far)
def oak(seed, H, W, far=False):
    """a broad dome, wider than it is tall, of leaf masses each carried by its own limb"""
    R = np.random.RandomState(seed); B = bark(hx('#83735c'), hx('#574d41'), hx('#a89880'), 13, .18, seed, .75); r = .042 * H; fork = H * R.uniform(.22, .26); tw = np.array([V(0, 0, -.15), V(R.uniform(-.1, .1), R.uniform(-.1, .1), fork * .55), V(R.uniform(-.2, .2), R.uniform(-.2, .2), fork * 1.15), V(R.uniform(-.5, .5), R.uniform(-.5, .5), H * .46), V(R.uniform(-.7, .7), R.uniform(-.7, .7), H * .66)]); T = [tube(tw, [r * 1.34, r * .92, r * .86, r * .46, .012], 9 if far else 18, 7 if far else 26, **B)] + roots(R, r * 1.1, B, 5 if far else 7, 1.0); crown = V(0, 0, H * .50); C, main = [], []; n = 15
    for i in range(n):
        q = (i + .55) / n; rho = W * .80 * math.sqrt(q) * R.uniform(.90, 1.08); a = i * 2.39996 + R.uniform(-.2, .2); cr = lerp(1.62, 1.22, q) * W / 5.2 * R.uniform(.88, 1.14); z = H * .40 + (H * .60 - cr * .82) * (1 - (rho / (W * .92)) ** 2.3) + R.uniform(-.4, .4); C.append((V(math.cos(a) * rho, math.sin(a) * rho, z), cr))
    for i in range(4): a = i / 4 * 6.283 + R.uniform(-.4, .4); C.append((V(math.cos(a) * W * .46, math.sin(a) * W * .46, H * .50), 1.3 * W / 5.2))
    for i, (c, cr) in enumerate(C):
        big = 8 <= i < 15; h0 = lerp(.42, .72, R.uniform()) if big else lerp(.60, .95, R.uniform()); st = spline(tw, h0) - V(0, 0, .1); o = c - st; h = V(o[0], o[1], 0); mid = st + h * .48 + V(0, 0, max(.25, o[2] * (.30 if big else .6))) + rnd(R, 1)[0] * V(.16, .16, .08); r0 = r * (.44 if big else .24); E = c + V(0, 0, -.10 * cr); T.append(tube([st, lerp(st, mid, .5) + V(0, 0, .16 if big else .05), mid, lerp(mid, E, .5) + rnd(R, 1)[0] * .12, E], [r0 * 1.25, r0 * .84, r0 * .62, r0 * .40, .03], 4 if far else 8, 4 if far else 11, sway=0, **B))
        for k in range(0 if far else 4): d = rnd(R, 1)[0] * V(1, 1, .7); T.append(tube([lerp(mid, E, .6), E + d * cr * .35, E + d * cr * .85], [.045, .028, .008], 4, 3, col=hx('#5d5244'), sway=.2))
    col = (hx('#2c4a2a'), hx('#55802f'), hx('#9ab146')); L = T
    for c, cr in C: q = R.uniform(.93, 1.07, 3); L += clump(R, c, (cr * 1.12, cr * 1.12, cr * .84), 250 if far else 560, [m * q[i] for i, m in enumerate(col)], .27 if far else .20, crown, core=.62 if far else 0, far=far, lob=not far); L += [] if far else clump(R, c + V(0, 0, .01), (cr * .72, cr * .72, cr * .55), 130, [col[0] * .92, col[0] * 1.15, col[1]], .40, crown, core=0, lob=True)
    return join(L)
def birch(seed, H, W, two=False, far=False):
    R = np.random.RandomState(seed); L, ends = [], []; crown = V(0, 0, H * .62)
    for st in range(2 if two else 1):
        lean = V(R.uniform(-.5, .5), R.uniform(-.4, .4), 0) + (V(.8, .3, 0) * (1 if st else -1) if two else 0); h = H * (1 if not st else .84); r = .0135 * h; b0 = V(.22 * (1 if st else -1), 0, 0) if two else V(0, 0, 0); ax = np.array([b0 + V(0, 0, -.15), b0 + lean * .16 + V(0, 0, h * .3), b0 + lean * .55 + V(R.uniform(-.2, .2), R.uniform(-.2, .2), h * .65), b0 + lean + V(0, 0, h * .97)])
        def col(t, a, p): c = lerp(np.broadcast_to(hx('#e8e4d8'), p.shape), hx('#a9b4bd'), (ss(.50, .66, noise(np.cos(a) * 2, np.sin(a) * 2, p[:, 2] * 1.4 + seed)) * .8)[:, None]); foot = ss(.62, .48, p[:, 2] * .55 + .75 * (noise(np.cos(a) * 3, np.sin(a) * 3, p[:, 2] * 3) - .5) + .12); c = lerp(c, lerp(hx('#332c27'), hx('#7a6a5b'), ss(.35, .7, noise(np.cos(a) * 4 + seed, np.sin(a) * 4, p[:, 2] * 5))[:, None]), foot[:, None] * .92); return lerp(c, hx('#8a7360'), ss(.72, .95, t)[:, None])
        L.append(tube(ax, [r * 1.30, r * .86, r * .52, .014], 8 if far else 12, 9 if far else 34, col=col, bump=(lambda t, a: .30 * ss(.045, 0, t) + .16 * ss(.10, 0, t) * np.sin(a * 5 + seed)) if not far else None))
        M = np.random.RandomState(seed + st)
        for i in range(12 if far else 64):       # the dark marks across the bark
            t = M.uniform(.08, .80) ** 1.15; c = spline(ax, t); rr = np.interp(t, [0, 1 / 3, 2 / 3, 1], [r * 1.25, r * .86, r * .52, .014]) * 1.045 + .004; a0 = M.uniform(0, 6.28); w = M.uniform(.35, 1.25); hh = (M.uniform(.05, .10) if i % 7 == 0 else M.uniform(.008, .022)); m = 3 if far else 5; p, f = [], []
            for j in range(m + 1): a = a0 + (j / m - .5) * w; k = math.sin(max(.06, min(.94, j / m)) * math.pi); p += [c + V(math.cos(a) * rr, math.sin(a) * rr, hh * k), c + V(math.cos(a) * rr, math.sin(a) * rr, -hh * k * .8)]
            for j in range(m): f += [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2)]
            s = Skin(np.array(p), [q for g in f for q in ((g[0], g[1], g[2]), (g[0], g[2], g[3]))]); s.n = np.array(p) - c; s.n[:, 2] = 0; s.n /= np.linalg.norm(s.n, axis=1, keepdims=True); s.paint(hx('#2e2824') if i % 3 else hx('#5a4a3e')); L.append(s)
        for i in range(20):
            t = lerp(.30, .985, (i + .5) / 20); c = spline(ax, t); a = i * 2.4 + R.uniform(-.3, .3); u = 1 - (t - .32) / .68; l = W * (.42 + .75 * math.sin(min(1, u * 1.15) * 1.9)) * .60; d = V(math.cos(a), math.sin(a), .95); d /= np.linalg.norm(d); e = c + d * l; Q = [c, c + d * l * .55 + V(0, 0, .12 * l), e, e + V(d[0] * .18, d[1] * .18, -.42) * l]; L.append(tube(Q, [.030 * u + .012, .018, .010, .004], 3 if far else 5, 3 if far else 6, col=hx('#6f5a4c'), sway=.3)); ends.append((spline(np.array(Q), .72), l, d))
    col = (hx('#4d7030'), hx('#86a83f'), hx('#c3cf62')); n = 90 if far else 340
    for p, l, d in ends: q = R.uniform(.92, 1.08, 3); rad = .30 + l * .30; L += clump(R, p + V(0, 0, -.16 * rad), (rad * 1.05, rad * 1.05, rad * 1.30), n, [c * q[i] for i, c in enumerate(col)], .25 if far else .155, crown, core=0, droop=.7, far=far)
    for i in range(0 if far else 26):       # the weeping twigs
        p, l, d = ends[R.randint(len(ends))]; a = R.uniform(0, 6.28); rad = .30 + l * .30; q = p + V(math.cos(a) * rad * .8, math.sin(a) * rad * .8, -.2 * rad); h = R.uniform(.6, 1.0); Q = np.array([q, q + V(math.cos(a) * .10, math.sin(a) * .10, -h * .5), q + V(math.cos(a) * .12, math.sin(a) * .12, -h)]); L.append(tube(Q, [.006, .004, .002], 3, 3, col=hx('#5a463c'), sway=1)); m = 12; T = np.array([spline(Q, u) for u in np.linspace(.12, 1, m)]); g = np.arange(m) * 2.4 + a; D = np.stack([np.cos(g) * .7, np.sin(g) * .7, g * 0 - .8], 1); L.append(cards(T, D, D * V(1, 1, 0) + V(0, 0, .5), .085, .14, lerp(col[1], col[2], R.uniform(0, .7, (m, 1))), 1, .2, 1.08))
    return join(L)
for i, (H, W, lean) in enumerate([(12.2, 2.6, (.1, .05)), (13.4, 2.45, (-.15, .1)), (11.4, 2.35, (.2, -.1))]): O.add('pine_%d' % (i + 1), spruce(11 + i, H, W, lean), spruce(11 + i, H, W, lean, True))
for i, (H, W) in enumerate([(9.8, 5.2), (9.2, 5.0), (10.6, 5.7)]): O.add('oak_%d' % (i + 1), oak(31 + i, H, W), oak(31 + i, H, W, True))
for i, (H, W, two) in enumerate([(11.6, 2.4, False), (12.4, 2.3, True), (10.8, 2.5, False)]): O.add('birch_%d' % (i + 1), birch(51 + i, H, W, two), birch(51 + i, H, W, two, True))
O.save()
