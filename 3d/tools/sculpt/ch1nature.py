"""blender -b --factory-startup -P tools/sculpt/ch1nature.py -- data/ch1nature : what grows and lies on the islands round, chapter 1: the wych
elm, the giant old pine with its log and stump, the mountain's and the water's plants, flint, cairns, rune stones and the cave."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ch1kit import *
import stones as ST
TR = borrow('trees', OUT, ['bark', 'roots', 'clump']); PF = borrow('plants', OUT, ['nrm', 'blades', 'lathe', 'berries', 'leaves', 'two'])
nrm, blades, two = PF.nrm, PF.blades, PF.two
O = Set(sys.argv[sys.argv.index('--') + 1])
def add(name, make, **k):
    if want(name): O.put(name, *make(), **k)
# --- bark of the two new trees: about A, along x metres; how it swells and its colour
def pcells(u, v, N, seed=0):
    """cells that close round the trunk: N of them about it"""
    u, v = np.broadcast_arrays(np.asarray(u, float), np.asarray(v, float)); iu, iv = np.floor(u), np.floor(v); d1 = np.full(u.shape, 9.0); d2 = d1.copy(); w = d1 * 0
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            cu, cv = iu + a, iv + b; m = np.mod(cu, N); h = np.sin(m * 127.1 + cv * 311.7 + seed * 7.7) * 43758.5453; h1 = h - np.floor(h); h = np.sin(m * 269.5 + cv * 183.3 + seed * 3.1) * 28001.837; h2 = h - np.floor(h); d = np.hypot(cu + .5 + (h1 - .5) * .75 - u, cv + .5 + (h2 - .5) * .8 - v); n = d < d1; d2 = np.where(n, d1, np.minimum(d2, d)); d1 = np.where(n, d, d1); w = np.where(n, h1, w)
    return d2 - d1, w
def plated(N, seed, tall=.52, thick=.10):
    """an old pine's bark: long plates with dark clefts between, fox-red where they flake, grey on their weathered faces; higher up thin, orange, peeling"""
    def f(A, x, r=None):
        cx, sy = np.cos(A), np.sin(A); e, w = pcells(A / 6.2832 * N + .9 * (noise(cx * 2 + seed, sy * 2, x * 2.3) - .5) + .3 * (noise(cx * 7 + seed, sy * 7, x * 9) - .5), x / tall + 1.1 * noise(cx * 4, sy * 4, x * 1.2 + seed), N, seed); hi = ss(6.0, 12.5, x + 2.2 * (noise(cx * 1.2, sy * 1.2, x * .5 + seed) - .5)); k = ss(.02, .24, e); fl = noise(cx * 7 + w * 9, sy * 7, x * 9); la = noise(cx * 5 + w * 5, sy * 5, x * 26)
        lo = lerp(hx('#94674a'), hx('#8f8072'), (ss(.30, .65, w + .5 * (fl - .5)) * .85)[..., None]); lo = lerp(lo, hx('#b57a4c'), (ss(.55, .8, fl) * .6)[..., None]) * (.76 + .42 * la)[..., None]; lo = lerp(hx('#33211a'), lo, k[..., None]); up = lerp(hx('#c67a3e'), hx('#dd9a58'), fl[..., None]) * (.80 + .30 * la)[..., None]; up = lerp(hx('#8a5230'), up, ss(.0, .16, e)[..., None])
        return 1 + thick * (1 - .85 * hi) * (k - .55) + .018 * (la - .5), lerp(lo, up, hi[..., None])
    return f
def furrowed(N, seed):
    """an elm's bark: grey-brown, in long ridges that part and meet again"""
    def f(A, x, r=None):
        cx, sy = np.cos(A), np.sin(A); t = A / 6.2832 * N; e = np.abs(((t + 1.5 * (noise(cx * 3 + seed, sy * 3, x * 1.5) - .5) + .45 * np.sin(x * 3.1 + np.round(t) * 0)) % 1) - .5) * 2; k = ss(.12, .55, 1 - e) * (.5 + .5 * ss(.20, .34, noise(cx * 4 + 3, sy * 4, x * 3.4))); fl = noise(cx * 8, sy * 8, x * 9 + seed); w = noise(cx * 1.6 + 7, sy * 1.6, x * 1.1 + seed); c = lerp(hx('#3a312b'), lerp(hx('#8c7d6c'), hx('#7a7a66'), ss(.4, .7, w)[..., None]) * (.72 + .48 * fl)[..., None], k[..., None]); return 1 + .11 * (k - .5), c
    return f
_bk = LG.bark; NEW = {'elm': lambda s: furrowed(17, s), 'oldPine': lambda s: plated(20, s)}; LG.bark = lambda kind, seed=0: NEW[kind](seed) if kind in NEW else _bk(kind, seed); LG.WOOD.update({'elm': '#b98d62', 'oldPine': '#dda468'})
def bole(ax, rad, T, na, f, moss=0.0, foot=True, a0=.0):
    """a trunk along ax: its radius at each of T (0..1), skinned in the bark f"""
    ax = np.array(ax, float); Q = np.array([spline(ax, t) for t in T]); D = np.gradient(Q, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True); x = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); A = np.arange(na) / na * 6.283185; AA, XX = np.meshgrid(A, x); k, C = f(AA, XX); u = V(1, 0, 0); C = C if na > 24 else sum(f(AA + i * .11, XX + i * .17)[1] for i in range(-4, 5)) / 9; P = np.zeros((len(T), na, 3))
    for i in range(len(T)): u = u - D[i] * (u @ D[i]); u /= np.linalg.norm(u); w = np.cross(D[i], u); P[i] = Q[i] + (u * np.cos(A)[:, None] + w * np.sin(A)[:, None]) * (np.broadcast_to(rad[i], na) * lerp(1, k[i], min(1, i / 1)))[:, None]
    if moss: g = ss(2.4, .1, P[..., 2]) * ss(-.4, .8, np.sin(AA + 1)) * (.2 + 1.1 * noise(P[..., 0] * 5, P[..., 1] * 5, P[..., 2] * 3)); C = lerp(C, hx('#6d7a35') * (.7 + .5 * noise(P[..., 0] * 9, P[..., 1] * 9, P[..., 2] * 9))[..., None], np.clip(g * moss, 0, .9)[..., None])
    if foot: C = C * (.74 + .26 * ss(0, .9, P[..., 2]))[..., None]
    m = len(T); i, j = np.meshgrid(np.arange(m - 1), np.arange(na), indexing='ij'); a, b = (i * na + j).ravel(), (i * na + (j + 1) % na).ravel(); s = Skin(P.reshape(-1, 3), np.concatenate([np.stack([a, b, b + na], 1), np.stack([a, b + na, a + na], 1)])); s.c = np.clip(C.reshape(-1, 3), 0, 1); s.normals(); return s
def flare(n, seed, r, lift_=1.0, wide=.30, bulge_=.85):
    """how a trunk swells into its roots near the ground"""
    R = np.random.RandomState(seed); a0 = np.arange(n) / n * 6.283 + R.uniform(-.3, .3, n); o = R.uniform(.7, 1.25, n)
    def g(A, z): low = np.clip((1.05 * lift_ - z) / (1.05 * lift_), 0, 1.25); return 1 + .12 * low ** 2 + low ** 2.6 * bulge_ * sum(q * np.exp(-(np.angle(np.exp(1j * (A - a))) / wide) ** 2) for a, q in zip(a0, o))
    return g
# --- wych elm: a short bole parts into limbs that rise steeply and arch out, a vase that ends in a broad dome of drooping sprays
def sprigs(P, D, N, ln, col, m=4, sway=1.0, wd=.46):
    """an elm's spray, flat as a hand: leaves to left and right by turns along a twig, one at its end"""
    P, D, N = (np.asarray(q, float) for q in (P, D, N)); D = nrm(D); S_ = nrm(np.cross(D, N)); U = np.cross(S_, D); ln = np.broadcast_to(ln, (len(P),)); L = []
    for j in range(m + 1):
        u = .10 + .72 * j / m; s = 0 if j == m else (1 if j % 2 else -1); w = [.62, .80, .92, .86, .74, .62, .6][min(j, 6)]; q = P + (D * u - U * .16 * u * u) * ln[:, None]; d = nrm(D * (.62 if s else 1) + S_ * s * .85 - U * .20); L.append(cards(q, d, nrm(N + S_ * s * .16), ln * w * wd * .62, ln * w * wd * 1.18, col * (1 + .05 * s), sway, .14, 1.12))
    return join(L)
def spray(R, c, r, n, col, size, crown, far=False):
    dark, mid, light = col; d = rnd(R, n); d[:, 2] = np.where(d[:, 2] < -.55, -d[:, 2], d[:, 2]); q = c + d * r * (R.uniform(.55, 1.05, n) * (1 + .5 * (noise(d[:, 0] * 2.1 + c[0], d[:, 1] * 2.1 + c[1], d[:, 2] * 2.1 + c[2]) - .5)))[:, None]; gc = nrm(q - crown); N = nrm(d * V(.6, .6, .5) + gc * .45 + V(0, 0, .55)); D = nrm(np.cross(d, rnd(R, n)) * .55 + d * V(.9, .9, .2) + gc * V(.4, .4, 0) + V(0, 0, -.42)); hi = np.clip(N[:, 2] * .45 + .30 + .35 * d[:, 2] + R.uniform(-.2, .2, n), 0, 1); C = lerp(lerp(dark, mid, np.clip(hi * 1.9, 0, 1)[:, None]), light, (ss(.60, 1.0, hi) * .75)[:, None]) * R.uniform(.92, 1.08, (n, 1)); s = size * R.uniform(.75, 1.25, n)
    return cards(q, D, N, s * .62, s * 1.15, np.clip(C, 0, 1), 1, .2, 1.1) if far else sprigs(q, D, N, s, np.clip(C, 0, 1))
def elm(seed, H, W, n, far=False):
    R = np.random.RandomState(seed); f = furrowed(17, seed); r = .037 * H; fork = H * R.uniform(.20, .25); lean = V(R.uniform(-.25, .25), R.uniform(-.25, .25), 0); ax = [V(0, 0, -.15), lean * .2 + V(0, 0, fork * .5), lean * .6 + V(0, 0, fork), lean * 1.6 + V(0, 0, H * .50), lean * 2.2 + V(R.uniform(-.4, .4), R.uniform(-.4, .4), H * .80)]; T = np.concatenate([np.linspace(0, .5, 8 if far else 30), np.linspace(.5, 1, 5 if far else 14)[1:]]); g = flare(6, seed, r); na = 12 if far else 36; A = np.arange(na) / na * 6.283; z = np.array([spline(np.array(ax), t)[2] for t in T]); rad = [np.interp(t, [0, .25, .5, .75, 1], [r * 1.12, r * .98, r * .98, r * .50, .03]) * g(A, zz) for t, zz in zip(T, z)]; L = [bole(ax, rad, T, na, f, .8)]; crown = V(0, 0, H * .52); C = []; ax = np.array(ax); B = TR.bark(hx('#7d7061'), hx('#4a4038'), hx('#a19482'), 11, .12, seed, .2)
    for i in range(n):
        a = i / n * 6.283 + R.uniform(-.22, .22); d = V(math.cos(a), math.sin(a), 0); w = W * R.uniform(.84, 1.06); top = H * R.uniform(.70, .80); st = spline(ax, R.uniform(.40, .56)); Q = np.array([st, st + d * w * .16 + V(0, 0, (top - st[2]) * .36), d * w * .42 + V(0, 0, lerp(st[2], top, .74)), d * w * .72 + V(0, 0, top), d * w * 1.0 + V(0, 0, top - H * R.uniform(.13, .22))]) + rnd(R, 5) * V(.18, .18, .10) * np.array([0, 1, 1, 1, 1])[:, None]; L.append(tube(Q, [r * .62, r * .40, r * .27, r * .13, .015], 5 if far else 9, 5 if far else 16, **B))
        for u, cr, up in ((.36, .80, .2), (.52, 1.12, .3), (.68, 1.30, .55), (.84, 1.28, .10), (.97, 1.12, -.45)): C.append((spline(Q, u) + V(R.uniform(-.35, .35), R.uniform(-.35, .35), up), cr * W / 5.3 * R.uniform(.9, 1.12)))
        for u, s in ((.55, 1), (.68, -1), (.80, 1), (.40, -1)):       # boughs to each side fill the gap toward the next limb, the last hangs low
            o = np.cross(d, Z_) * s; b = spline(Q, u); e = b + o * w * .34 + d * w * (.20 if u < .75 else .04) + V(0, 0, R.uniform(.3, 1.0) if u < .75 and u > .45 else -R.uniform(.7, 1.3) if u > .75 else -.2); L.append(tube([b, lerp(b, e, .5) + V(0, 0, .30), e], [r * .16, r * .10, .012], 4 if far else 6, 2 if far else 6, **B)); C.append((e, 1.12 * W / 5.3 * R.uniform(.9, 1.1)))
    for i in range(7): a = i * 2.4; q = math.sqrt(i / 7) * W * .42; C.append((V(math.cos(a) * q, math.sin(a) * q, H * (.925 - .09 * (q / W / .42) ** 2)) - V(0, 0, .6), 1.45 * W / 5.3))
    for i in range(3): a = i * 2.1 + seed; C.append((V(math.cos(a) * W * .22, math.sin(a) * W * .22, H * .64), 1.3 * W / 5.3))
    col = (hx('#294728'), hx('#4c7731'), hx('#92a945'))
    for c, cr in C:
        Rq = np.random.RandomState(int(abs(c[0] * 911 + c[1] * 577 + c[2] * 131) * 10) % 99991); q = Rq.uniform(.92, 1.07, 3); k = [m * q[i] for i, m in enumerate(col)]; rr = V(cr * 1.1, cr * 1.1, cr * .80)
        if far: L.append(ball(c, rr * .62, 3, lerp(col[0], col[1], .8), 7, 4, .25, .5)); L.append(spray(Rq, c, rr, 95, k, .42, crown, True))
        else: L.append(spray(Rq, c, rr, 88, k, .53, crown)); L.append(spray(Rq, c, rr * .62, 16, [k[0] * .85, k[0], k[1] * .85], .56, crown))
    return join(L)
for i, (H, W, n) in enumerate([(12.2, 4.8, 6), (11.2, 4.5, 5), (13.0, 5.1, 7)]): add('elm_%d' % (i + 1), lambda: (elm(311 + i, H, W, n), elm(311 + i, H, W, n, True)))
def halves(L, k=.25): s = join(L); ao(s, None, .55, 0); return s, far_of(s, max(300, int(len(s.f) * k)))
add('trunk_elm', lambda: halves(trunk('elm', (-.75, 0, .170), (.75, 0, .170), .175, .163, 341, 60, 30))); add('stump_elm', lambda: halves(stump('elm', .195, .30, 343)))
# --- the giant old pine: a bole like a mast, bare to two thirds of its height but for dead stubs, and a flat torn crown over it
def oldpine(seed, H, far=False):
    R = np.random.RandomState(seed); f = plated(20, seed); g = flare(7, seed, .55, 1.0, .26); s1, s2 = R.uniform(-1, 1, 2), R.uniform(-1, 1, 2); ax = np.array([V(0, 0, -.2), V(s1[0] * .10, s1[1] * .10, H * .25), V(s1[0] * .35, s1[1] * .35, H * .5), V(s2[0] * .45, s2[1] * .45, H * .74), V(s2[0] * 1.1, s2[1] * 1.0, H * .95)]); T = np.linspace(0, 1, 26) if far else np.concatenate([np.linspace(0, .45, 118), np.linspace(.45, 1, 34)[1:]]); na = 16 if far else 60; A = np.arange(na) / na * 6.2832; Z = np.array([spline(ax, t)[2] for t in T]); rad = [np.interp(z, [0, 1.3, H * .25, H * .5, H * .74, H * .95], [.66, .57, .50, .40, .27, .07]) * g(A, z) * (1 + .05 * (noise(np.cos(A) * 1.2 + seed, np.sin(A) * 1.2, z * .5) - .5)) for z in Z]; L = [bole(ax, rad, T, na, f, .55)]; at = lambda z: spline(ax, np.clip(np.interp(z, Z, T), 0, 1)); rz = lambda z: float(np.interp(z, [0, 1.3, H * .25, H * .5, H * .74, H * .95], [.66, .57, .50, .40, .27, .07]))
    B = dict(col=lambda t, a, p: lerp(hx('#c67a42'), hx('#8f5a3a'), ss(.35, .75, noise(np.cos(a) * 2 + p[:, 0], np.sin(a) * 2, p[:, 2] * 3))[:, None]) * (.78 + .4 * noise(p[:, 0] * 9, p[:, 1] * 9, p[:, 2] * 9))[:, None], bump=lambda t, a: .12 * (noise(np.cos(a) * 3, np.sin(a) * 3, t * 9) - .5) * 2); GR = dict(col=lambda t, a, p: lerp(hx('#a39a8e'), hx('#6f655c'), noise(np.cos(a) * 3 + seed, np.sin(a) * 3, t * 7)[:, None]))
    pads = []; n = 13
    for i in range(n):       # the living limbs: crooked, out and then up, each with its own flat cloud of needles
        t = i / (n - 1); z = lerp(.66, .93, t ** .9) * H; a = i * 2.39996 + R.uniform(-.35, .35) + seed; d = V(math.cos(a), math.sin(a), 0); l = lerp(4.6, 2.3, t) * R.uniform(.70, 1.12); o = np.cross(d, Z_) * R.uniform(-.5, .5); c = at(z); rise = lerp(.18, .55, t) * l; Q = np.array([c, c + d * l * .30 + V(0, 0, -.10 * l + rise * .3) + o * .3, c + d * l * .62 + o * l * .28 + V(0, 0, rise * .45), c + d * l + o * l * .16 + V(0, 0, rise)]); r0 = max(.05, rz(z) * .50); L.append(tube(Q, [r0, r0 * .66, r0 * .42, .03], 5 if far else 9, 5 if far else 12, sway=0, **B)); pads.append((spline(Q, .98), l * R.uniform(.24, .36) + .45)); pads.append((spline(Q, .50) - np.cross(d, Z_) * R.uniform(-.2, .2) * l + V(0, 0, .30), l * .16 + .40)); pads.append((spline(Q, .70) + np.cross(d, Z_) * R.choice([-1, 1]) * l * .24 + V(0, 0, .25), l * .24 + .40))
        for k in range(0 if far else 4): p = spline(Q, R.uniform(.55, .95)); e = p + V(*(R.uniform(-.9, .9, 2)), R.uniform(.1, .5)); L.append(tube([p, lerp(p, e, .5) + V(0, 0, .08), e], [r0 * .22, r0 * .12, .008], 4, 3, sway=.1, **B))
    top = at(H * .95); pads += [(top + V(0, 0, .15), 1.35), (top + V(1.0, .5, -.35), 1.05), (top + V(-.8, .8, -.25), 1.0), (top + V(-.2, -1.1, -.45), 1.1)]; P, D, Nn, Ln, C = [], [], [], [], []; G0, G1, G2 = hx('#223f36'), hx('#4a7250'), hx('#93a862')
    for c, w in pads:
        k = 60 if far else 140; d = rnd(R, k); d[:, 2] = np.abs(d[:, 2]) * np.where(R.rand(k) < .36, -.8, 1); sz = V(w * R.uniform(.95, 1.3), w * R.uniform(.95, 1.3), w * .46); q = c + d * sz * (R.uniform(.45, 1.03, k) * (1 + .6 * (noise(d[:, 0] * 2 + c[0], d[:, 1] * 2 + c[1], c[2]) - .5)))[:, None]; dd = nrm(d * V(.9, .9, .5) + V(0, 0, 1) * (.45 - .5 * (d[:, 2] < 0))[:, None] + rnd(R, k) * .45); P.append(q); D.append(dd); Nn.append(nrm(d * .5 + V(0, 0, .8))); Ln.append(R.uniform(.38, .62, k) * (1.35 if far else 1.14)); hi = np.clip(.30 + .55 * d[:, 2] + .25 * (np.linalg.norm(d[:, :2], axis=1) - .5) + R.uniform(-.18, .18, k), 0, 1); C.append(lerp(lerp(G0, G1, np.clip(hi * 2, 0, 1)[:, None]), G2, (ss(.55, 1.0, hi) * .85)[:, None]) * R.uniform(.88, 1.1, (k, 1)))
        L.append(ball(c + V(0, 0, w * .04), sz * V(.52, .52, .46), c[0], hx('#2d4c3c'), 7 if far else 9, 4 if far else 5, .45, .4))
    P, D, Nn, Ln, C = (np.concatenate(q) for q in (P, D, Nn, Ln, C)); L.append(combs(P, D, Nn, Ln * .72, Ln, np.clip(C, 0, 1), .8, 2 if far else 3, .06, 1.2))
    for i in range(6 if far else 15):       # dead limbs, grey, snapped
        z = R.uniform(.24, .66) * H if i else .30 * H; a = R.uniform(0, 6.283); d = V(math.cos(a), math.sin(a), 0); l = R.uniform(.35, 1.0) if i % 3 else R.uniform(1.3, 2.5); c = at(z); r0 = rz(z) * (.14 + .05 * (l > 1.2)) + .012; Q = np.array([c + d * rz(z) * .6, c + d * (rz(z) + l * .45) + V(0, 0, -.06 * l), c + d * (rz(z) + l) + V(R.uniform(-.2, .2), R.uniform(-.2, .2), R.uniform(-.34, .05) * l)]); L.append(tube(Q, [r0 * 1.15, r0 * .75, r0 * .42 if l < 1.2 else .010], 4 if far else 7, 2 if far else 6, cap=True, **GR))
        if l > 1.2 and not far:
            for k in range(3): p = spline(Q, R.uniform(.45, .92)); e = p + V(R.uniform(-.4, .4), R.uniform(-.4, .4), R.uniform(-.35, .1)); L.append(tube([p, e], [r0 * .28, .005], 4, 2, **GR))
    return join(L)
for i, H in enumerate([21.4, 20.2]): add('oldPine_%d' % (i + 1), lambda: (oldpine(351 + i, H), oldpine(351 + i, H, True)))
def bigstump(r, h, seed):
    """a stump a man could lie down on: roots like knees, the cut stepped by the axes that met in the middle, a torn ridge between"""
    f = plated(20, seed, .40, .09); g = flare(7, seed, r, .52, .30, .46); na = 96; z0 = -.25; T = np.concatenate([np.linspace(0, .94, 30), [.97, .99, 1]]); A = np.arange(na) / na * 6.2832; R = np.random.RandomState(seed); face_ = lambda x, y: h + np.where(x > .06, -.05 - .20 * (x - .06), .13 * (x - .06)) + .016 * np.floor(noise(x * 9 + seed, y * 5) * 5) / 2 + .010 * noise(x * 30, y * 6)
    P, C = np.zeros((len(T), na, 3)), np.zeros((len(T), na, 3))
    for i, t in enumerate(T):
        z = lerp(z0, h, t); k, c = f(A, np.full(na, z - z0)); rr = r * (1.06 - .06 * t) * g(A, z) * k * (.985 if i == len(T) - 1 else 1); x, y = np.cos(A) * rr, np.sin(A) * rr; P[i] = np.stack([x, y, lerp(z, face_(x, y), ss(.72, 1, t))], 1); m = ss(.50, .70, noise(np.cos(A) * 1.6 + seed, np.sin(A) * 1.6, z * 3) + .3 * (.35 - t)); C[i] = lerp(c, hx('#5f6f33') * (.7 + .6 * noise(np.cos(A) * 9, np.sin(A) * 9, z * 9))[:, None], (m * .75)[:, None]) * (.72 + .28 * ss(0, .3, z))
    m = len(T); i, j = np.meshgrid(np.arange(m - 1), np.arange(na), indexing='ij'); a, b = (i * na + j).ravel(), (i * na + (j + 1) % na).ravel(); s = Skin(P.reshape(-1, 3), np.concatenate([np.stack([a, b, b + na], 1), np.stack([a, b + na, a + na], 1)])); s.c = np.clip(C.reshape(-1, 3), 0, 1); s.normals(); c = face(P[-1], (0, 0, 1), WOOD['oldPine'], seed, 0, 17); c.p[na:, 2] = face_(c.p[na:, 0], c.p[na:, 1]); c.n = None; c.normals(); c.c = np.clip(c.c * (.84 + .30 * noise(c.p[:, 0] * 40, c.p[:, 1] * 9))[:, None], 0, 1); L = [s, c]
    for i in range(34): y = R.uniform(-.82, .82) * r; x = .06 + R.uniform(-.03, .03); q = R.uniform(.05, .17) * (1.2 - abs(y) / r); L.append(lock([V(x, y, h - .05), V(x + R.uniform(-.01, .01), y, h + q * .5), V(x + R.uniform(-.03, .03), y + R.uniform(-.02, .02), h + q)], [.026, .019, .002], [.012, .010, .002], V(1, 0, 0), 3, 0, 5)); L[-1].c = np.tile(hx('#e3b179') * R.uniform(.74, 1.08), (len(L[-1].p), 1))
    return halves(L)
add('stump_oldPine', lambda: bigstump(.60, .55, 361))
def biglog(seed=363):
    """five metres of the old pine, limbed: cut faces with their years, pale ovals where the axe took the limbs"""
    L_, R = 5.0, np.random.RandomState(seed); f = plated(18, seed, .50, .085); T = np.concatenate([[0, .003], np.linspace(.012, .988, 74), [.997, 1]]); sc = [(R.uniform(.10, .92), R.uniform(0, 6.283), R.uniform(.055, .095)) for _ in range(8)]
    def dist(A, u, q): return np.sqrt(((u - q[0]) * L_) ** 2 * .55 + (.42 * np.angle(np.exp(1j * (A - q[1])))) ** 2) / q[2]
    def rad(A, u):
        k = f(A, u * L_)[0]; r = lerp(.425, .395, u) * (1 + .04 * (noise(np.cos(A) * 1.4 + seed, np.sin(A) * 1.4, u * 5) - .5)) * (1 - .03 * (np.minimum(u, 1 - u) < .002))
        for q in sc: d = dist(A, u, q); k = lerp(k, 1.075, ss(1.15, .95, d)); k = k + .045 * ss(1.7, 1.15, d) * ss(.9, 1.1, d)
        return r * k
    def cl(A, u):
        c = f(A, u * L_)[1]
        for q in sc: d = dist(A, u, q); c = lerp(c, lerp(hx('#e0ac70'), hx('#b87c48'), (np.sin(d * 13) * .5 + .5)[..., None]), ss(1.08, .96, d)[..., None])
        return lerp(c, hx('#6d7a35'), (ss(.60, .75, noise(np.cos(A) * 1.5 + 3, np.sin(A) * 1.5, u * 6)) * ss(.0, .6, np.sin(A)) * .5)[..., None])
    s = round_((-L_ / 2, 0, 0), (L_ / 2, 0, 0), rad, cl, 72, 0, T=T, ends=(None, None), seed=seed); L = [s]; n = 72
    for e in (0, len(T) - 1): c = face(s.p[e * n:(e + 1) * n], (-1 if e == 0 else 1, 0, 0), WOOD['oldPine'], seed + e, 0, 15); c.p[n:, 0] += (.030 * (noise(c.p[n:, 1] * 9, c.p[n:, 2] * 9 + e) - .5)); c.n = None; c.normals(); L.append(c)
    s = join(L); s.p *= V(1, 1, 1); ao(s, None, .4, -.42); return s, far_of(s, 2400)
add('bigLog', biglog)
# --- the mountain's and the meadow's plants
rs = np.random.RandomState
def pair(fn, seed): return lambda: (fn(rs(seed), False), fn(rs(seed), True))
def dwarf(sz, high, lean):
    """a birch that the wind keeps down: crooked red-brown stems along the ground, small round leaves, a few of them turned already"""
    def make(R, far):
        L, P, D, N, Wd, C = [], [], [], [], [], []; n = 13; c0, c1, c2, red = hx('#33502a'), hx('#55793a'), hx('#92a952'), hx('#b8662c')
        for i in range(n):
            a = i * 2.4 + R.uniform(-.3, .3); d = V(math.cos(a), math.sin(a), 0); l = sz * R.uniform(.55, 1.0); up = high * R.uniform(.55, .95); Q = np.array([d * .04 + V(0, 0, -.05), d * l * .34 + V(0, 0, up * .24), d * l * .62 + rnd(R, 1)[0] * .07 + V(lean * .3, 0, up * .55), d * l * .84 + V(lean, 0, up)]); L.append(tube(Q, [.017, .012, .008, .003], 3 if far else 6, 3 if far else 9, col=lambda t, A, p: lerp(hx('#6b4636'), hx('#8d6a57'), noise(t * 12, A)[:, None]), sway=.25)); T = [Q]
            for k in range(2 if far else 4):
                u = R.uniform(.34, .82); p = spline(Q, u); e = p + nrm(d * .5 + rnd(R, 1)[0] * V(1, 1, .4) + V(0, 0, .8)) * sz * R.uniform(.22, .40); q = np.array([p, lerp(p, e, .5) + rnd(R, 1)[0] * .03, e]); T.append(q)
                if not far: L.append(tube(q, [.006, .0045, .002], 4, 3, col=hx('#7a5241'), sway=.5))
            for q in T:
                m = (10 if far else 34) if q is Q else (12 if far else 30); t = R.uniform(.30 if q is Q else .12, 1.0, m); g = np.arange(m) * 2.4 + a; p = np.array([spline(q, u) for u in t]); o = np.stack([np.cos(g), np.sin(g), g * 0 + .35], 1); P.append(p); D.append(o); N.append(nrm(o * .5 + p * V(1, 1, .5) / sz * .6 + V(0, 0, .8))); Wd.append(R.uniform(.044, .068, m) * (1.8 if far else 1)); k = np.clip(p[:, 2] / high * .7 + R.uniform(-.1, .45, m), 0, 1); c = lerp(lerp(c0, c1, np.clip(k * 2, 0, 1)[:, None]), c2, (ss(.55, 1, k) * .8)[:, None]); C.append(np.where((R.rand(m) < .045)[:, None], red, c) * R.uniform(.9, 1.1, (m, 1)))
        P, D, N, Wd, C = (np.concatenate(q) for q in (P, D, N, Wd, C)); L.append(cards(P, D, N, Wd * 1.05, Wd * 1.15, np.clip(C, 0, 1), 1, .18, 1.12)); L.append(leaves_(R, 30 if far else 210, (lean * .3, 0, high * .28), (sz * .70, sz * .70, high * .30), .11 if far else .070, (c0 * .75, c0, c1 * .9))); return join(L)
    return make
leaves_ = lambda R, n, c, r, s, col: PF.leaves(R, n, c, r, s, col, .9, .15, .3)
for i, (s, h, l) in enumerate([(.86, .92, .05), (.98, .66, -.16)]): add('dwarfBirch_%d' % (i + 1), pair(dwarf(s, h, l), 401 + i))
def flax(n, h, wide):
    """a clump of flax: many thin stems standing close, narrow grey-green leaves, flowers of clear sky blue, round seed heads on hair-thin stalks"""
    BL, BD, EYE = hx('#7fb0f0'), hx('#4c7fd8'), hx('#f0ecc8')
    def make(R, far):
        L, P, D, N, Ln, C = [], [], [], [], [], []; m_ = n // 2 if far else n; fl = []; pods = []
        for i in range(m_):
            q = math.sqrt((i + .5) / m_); a = i * 2.4 + R.uniform(-.3, .3); d = V(math.cos(a), math.sin(a), 0); hh = h * R.uniform(.78, 1.10) * (1 - .14 * q); b = d * q * wide * .5 + V(0, 0, -.03); Q = np.array([b, b + d * q * .05 + V(0, 0, hh * .5), b + d * (q * wide * .75 + .03) + V(0, 0, hh)]); L.append(tube(Q, [.0052, .0044, .0026], 3, 2 if far else 5, col=lambda t, A, p: lerp(hx('#7d8f4e'), hx('#9fb36a'), t[:, None]) * (.82 + .2 * (np.sin(A) > 0))[:, None], sway=.85)); k = 5 if far else 13
            t = R.uniform(.10, .86, k); g = np.arange(k) * 2.4 + a; P.append(np.array([spline(Q, u) for u in t])); D.append(np.stack([np.cos(g) * .6, np.sin(g) * .6, g * 0 + .9], 1)); N.append(np.stack([np.cos(g) * .5, np.sin(g) * .5, g * 0 + .6], 1)); Ln.append(R.uniform(.055, .095, k)); C.append(lerp(hx('#5f7f48'), hx('#9ab26c'), t[:, None]) * R.uniform(.9, 1.1, (k, 1)))
            for j in range(1 if far else R.randint(1, 4)): s = spline(Q, 1 - .10 * j); o = V(math.cos(a + j * 2.3), math.sin(a + j * 2.3), 0); e = s + o * (.045 if j else .012) + V(0, 0, .055 if j else .03); L.append(tube([s, e], [.0026, .0018], 3, 1, col=hx('#93a862'), sway=1)); (fl if j == 0 and i % 5 or j == 1 and i % 2 else pods).append((e, nrm(o * .55 + d * .35 + V(0, 0, 1))))
        P, D, N, Ln, C = (np.concatenate(q) for q in (P, D, N, Ln, C)); L.append(cards(P, D, N, Ln * (.22 if far else .15), Ln, C, .9, .2, 1.1))
        for e, f in fl:
            u = nrm(np.cross(f, V(0, 1, .1))); w = np.cross(f, u); t = np.arange(5) / 5 * 6.283 + R.uniform(0, 1); O_ = u * np.cos(t)[:, None] + w * np.sin(t)[:, None]; r = R.uniform(.036, .046) * (1.15 if far else 1); s = cards(np.repeat(e[None], 5, 0) + O_ * r * .05, O_ + f * .30, nrm(np.repeat(f[None], 5, 0) + V(0, 0, .5)), r * 1.02, r, np.repeat(lerp(BL, BD, R.uniform(0, .5))[None], 5, 0), 1, -.10, 1.0); s.c[0::4] = lerp(BD, EYE, .35); L.append(s)
            if not far: L.append(ball(e + f * .005, r * .20, 1, EYE, 5, 3, 0, 1))
        for e, f in pods: L.append(ball(e, (.0085, .0085, .0105), 1, lerp(hx('#a7a05c'), hx('#c09a55'), R.rand()), 5, 4, 0, 1))
        return join(L)
    return make
for i, (n, h, w) in enumerate([(38, .70, .25), (32, .62, .29), (44, .74, .27)]): add('wildFlax_%d' % (i + 1), pair(flax(n, h, w), 411 + i))
def angelica(hs, seed):
    """kvann: stout ribbed stems red at the foot, leaves in threes from swollen sheaths, heads round as fists of greenish white"""
    G0, G1, G2 = hx('#3f6b2c'), hx('#6c9440'), hx('#b0c065')
    def leaf(R, L, q, d, l, far):
        up = V(0, 0, 1); Q = np.array([q, q + d * l * .45 + up * l * .22, q + d * l + up * l * .02]); L.append(tube(Q, [.012, .007, .003], 4, 2 if far else 4, col=hx('#8ea64e'), sway=.7)); s0 = np.cross(d, up)
        for u, s, k in ((.45, 1, .55), (.45, -1, .55), (.72, 1, .48), (.72, -1, .48), (1.0, 0, .62)):       # each a frond of its own with toothed leaflets
            p = spline(Q, u); e = nrm(d * (.55 if s else 1) + s0 * s * .95 + up * -.05); ll = l * k * .78; t = np.array([.30, .30, .62, .62, .72]) if not far else np.array([.35, .35, .6]); sd = np.array([1, -1, 1, -1, 0]) if not far else np.array([1, -1, 0]); c = np.cross(e, up); D = e[None] * np.where(sd == 0, 1, .55)[:, None] + c[None] * sd[:, None] * .85 + V(0, 0, -.16); sz = ll * np.where(sd == 0, .62, .52 - .22 * t); L.append(cards(p + e * (ll * t)[:, None], D, np.repeat(nrm(up + d * .25 + s0 * s * .2)[None], len(t), 0), sz * .80, sz * 1.30, lerp(G0, G1, R.uniform(.2, 1.0, (len(t), 1))) * R.uniform(.92, 1.1), .9, .16, 1.18))
            if not far: L.append(tube([p, p + e * ll * .8], [.004, .002], 3, 1, col=hx('#8ea64e'), sway=.8))
    def globe(R, L, e, f, r, far):
        n = 15 if far else 38; i = np.arange(n); z = lerp(1.0, -.42, (i + .5) / n); a = i * 2.39996; h = np.sqrt(1 - z * z); u = nrm(np.cross(f, V(0, 1, .1))); w = np.cross(f, u); d = u * (h * np.cos(a))[:, None] + w * (h * np.sin(a))[:, None] + f * z[:, None]; q = e + d * r * R.uniform(.92, 1.06, (n, 1))
        for k in range(0 if far else n): L.append(tube([e, q[k]], [.0035, .002], 3, 1, col=hx('#a5b465'), sway=1))
        for k in range(n): L.append(ball(q[k], V(1, 1, 1) * r * (.27 if far else .205), k, lerp(hx('#c9cf8e'), hx('#efeed2'), np.clip(.45 + .5 * d[k][2] + R.uniform(-.1, .1), 0, 1)), 5 if far else 6, 3 if far else 4, .30, 1)); L[-1].c = np.clip(L[-1].c * (.80 + .26 * ss(-.5, .8, (L[-1].p - q[k]) @ d[k] / r * 4))[:, None], 0, 1)
    def make(R, far):
        L = []
        for x, y, h in hs:
            lean = rnd(R, 1)[0] * V(.10, .10, 0); b = V(x, y, -.04); Q = np.array([b, b + lean * .4 + V(0, 0, h * .4), b + lean + V(0, 0, h * .78)]); L.append(tube(Q, [.026, .021, .013], 6 if far else 10, 4 if far else 14, col=lambda t, a, p: lerp(lerp(hx('#8a4d4a'), hx('#8f9a52'), ss(.05, .75, t + .15 * np.sin(a * 5))[:, None]), hx('#a9ba68'), ss(.6, 1, t)[:, None]) * (.84 + .22 * (np.sin(a * 5) > 0))[:, None], bump=None if far else lambda t, a: .07 * np.sin(a * 5), sway=.6)); a0 = R.uniform(0, 6.28)
            for k, (u, l) in enumerate(((.05, .66), (.13, .70), (.25, .62), (.41, .50), (.60, .36), (.78, .24))): p = spline(Q, u); a = a0 + k * 2.4; d = V(math.cos(a), math.sin(a), 0); L.append(ball(p + d * .012 + V(0, 0, .02), (.028, .028, .055), k, hx('#a3b063'), 6, 4, .1, .6)); leaf(R, L, p + d * .02 + V(0, 0, .05), nrm(d + V(0, 0, .55 - .25 * (k < 2))) * V(1, 1, .6), l * h / 1.5 * R.uniform(.9, 1.1), far)
            top = Q[-1]; tops = [(top, V(0, 0, 1), h * .22, .118)] + [(spline(Q, u), nrm(V(math.cos(a0 + a) * .75, math.sin(a0 + a) * .75, 1)), h * l, r) for u, a, l, r in ((.84, 1.0, .20, .088), (.84, 3.4, .22, .092), (.66, 5.1, .24, .078))]
            for p, f, l, r in tops: e = p + f * l + V(0, 0, .02); L.append(tube([p, lerp(p, e, .5) + V(0, 0, .015), e], [.013, .010, .007], 4 if far else 7, 2 if far else 4, col=hx('#a3b562'), sway=.9)); globe(R, L, e, nrm(f + V(0, 0, .8)), r * h / 1.5, far)
        L.append(blades(R, 10 if far else 24, .26, .22, .018, .6, hx('#5c7a34'), hx('#8d9a4c'), 2)); return join(L)
    return make
for i, hs in enumerate([[(0, 0, 1.52)], [(-.10, .02, 1.42), (.16, -.06, 1.12)]]): add('angelica_%d' % (i + 1), pair(angelica(hs, 0), 421 + i))
def roseroot(n, kinds):
    """fleshy stems out of one knuckled root, each a rosette pillar of thick blue-green leaves with a flat head of flowers, yellow or red"""
    HD = [(hx('#c9a336'), hx('#ecd66a')), (hx('#9c4030'), hx('#cf7a4a'))]
    def make(R, far):
        L = [ball((.0, 0, .005), (.12, .10, .05), 3, hx('#8b6f58'), 9, 5, .5, 0), ball((.09, .05, .0), (.07, .06, .045), 5, hx('#7c614c'), 7, 5, .5, 0)]
        for i in range(n):
            q = math.sqrt((i + .4) / n); a = i * 2.4 + R.uniform(-.2, .2); d = V(math.cos(a), math.sin(a), 0); h = R.uniform(.22, .33) * (1.05 - .30 * q); b = d * q * .13 + V(0, 0, -.01); Q = np.array([b, b + d * q * .06 + V(0, 0, h * .5), b + d * q * .14 + V(0, 0, h)]); kd = kinds[i % len(kinds)]; L.append(tube(Q, [.0095, .0085, .0075], 3 if far else 5, 1 if far else 3, col=hx('#9aa870'), sway=.4)); m = 11 if far else 32; t = np.linspace(.08, .98, m) + R.uniform(-.02, .02, m); g = np.arange(m) * 2.4 + a; o = np.stack([np.cos(g), np.sin(g), g * 0], 1); p = np.array([spline(Q, u) for u in t]) + o * .006; ln = np.interp(t, [0, .5, 1], [.036, .060, .046]) * R.uniform(.9, 1.1, m) * (1.4 if far else 1); c = lerp(lerp(hx('#557f68'), hx('#8fb193'), t[:, None]), hx('#c07a62'), (R.rand(m) < .10)[:, None] * .7) * R.uniform(.90, 1.1, (m, 1)); L.append(cards(p, o + V(0, 0, .55), nrm(-o * .25 + V(0, 0, 1)), ln * .60, ln, c, .5, .28, 1.12))
            e = Q[-1] + V(0, 0, .004); L.append(ball(e, (.021, .021, .014), i, HD[kd][0] * .85, 6 if far else 8, 3 if far else 4, .2, .6)); k = 8 if far else 22; g = np.arange(k) * 2.4; rr = np.sqrt((np.arange(k) + .5) / k) * .024; L.append(cards(e + np.stack([np.cos(g) * rr, np.sin(g) * rr, .014 - rr * .30], 1), np.stack([np.cos(g) * .4, np.sin(g) * .4, g * 0 + .9], 1), np.stack([np.cos(g) * .4, np.sin(g) * .4, g * 0 + 1], 1), .012 * (1.7 if far else 1), .014, lerp(HD[kd][0], HD[kd][1], R.uniform(0, 1, (k, 1))), .6, .1, 1.1))
        return join(L)
    return make
for i, (n, k) in enumerate([(19, [0, 0, 0, 1]), (15, [1, 1, 0])]): add('roseroot_%d' % (i + 1), pair(roseroot(n, k), 431 + i))
def reeds(n, h, cat):
    """reeds out of the shallows: straight canes, long leaves all combed one way by the wind, brown plumes; some with cattails between"""
    def make(R, far):
        L = []; m = int(n * (.5 if far else 1)); B, La = [], []
        for i in range(m):
            q = math.sqrt((i + .5) / m); a = i * 2.4 + R.uniform(-.4, .4); b = V(math.cos(a) * q * .52, math.sin(a) * q * .36, -.35); hh = h * R.uniform(.72, 1.08); ln = V(.10 + R.uniform(-.05, .09), R.uniform(-.07, .07), 0); Q = np.array([b, b + ln * .3 + V(0, 0, .35 + hh * .5), b + ln * 1.6 + V(0, 0, .35 + hh)]); isc = cat and i % 3 == 0; g = R.uniform(.85, 1.12); L.append(tube(Q, [.0085, .0070, .0036], 3 if far else 5, 2 if far else 4, col=lambda t, A, p: lerp(hx('#7c8443'), hx('#b3a767'), t[:, None]) * g * (.80 + .24 * (np.sin(A) > -.2))[:, None], sway=.8)); k = 3 if far else 5
            if isc:
                e, e0 = Q[-1], spline(Q, .86); L.append(tube([e0, lerp(e0, e, .5), lerp(e0, e, .92)], [.017, .020, .015], 5 if far else 8, 2 if far else 4, col=lambda t, A, p: hx('#6b4128') * (.8 + .4 * noise(A * 3, t * 9))[:, None], cap=True, sway=.8))
            elif i % 4 != 1:
                r = 6 if far else 15; u = np.linspace(.86, 1.02, r); gg = np.arange(r) * 2.4; P = np.array([spline(Q, min(1, x)) for x in u]); w = np.sin(np.linspace(.35, 2.7, r)); L.append(cards(P, np.stack([np.cos(gg) * .45 + .55, np.sin(gg) * .45, gg * 0 + .55], 1), np.stack([np.cos(gg), np.sin(gg), gg * 0 + .7], 1), .030 * (1.5 if far else 1), .070 + .075 * w, lerp(hx('#7a6048'), hx('#b39c76'), R.uniform(0, 1, (r, 1))), 1, .2, 1.2))
            for j in range(k): B.append(spline(Q, lerp(.26, .80, (j + R.uniform(0, .6)) / k))); La.append((-1 if j % 2 else 1) * R.uniform(.35, 1.0) + R.uniform(-.2, .2))
        B, La = np.array(B), np.array(La); k = len(B); d = nrm(np.stack([np.cos(La) * .9 + .25, np.sin(La), La * 0], 1)); l = R.uniform(.34, .58, k) * h / 1.8; w = .020 * (1.5 if far else 1); S_ = np.cross(d, Z_); up = R.uniform(.5, .9, k); T = np.linspace(0, 1, 4 if far else 6); p = []
        for t in T: c = B + d * (l * t * (.55 + .35 * t))[:, None] + V(0, 0, 1) * (l * up * (t - .95 * t * t))[:, None]; ww = w * (.55 + .9 * t) * (1 - t) ** .5 * 1.25; p += [c - S_ * ww, c + S_ * ww]
        P = np.stack(p, 1); m2 = P.shape[1]; f = np.array([z for j in range(len(T) - 1) for z in ((2 * j, 2 * j + 1, 2 * j + 3), (2 * j, 2 * j + 3, 2 * j + 2))]); s = Skin(P.reshape(-1, 3), (np.arange(k)[:, None, None] * m2 + f[None]).reshape(-1, 3)); s.n = np.repeat(nrm(d * .25 + V(0, 0, .8)), m2, 0); c = lerp(hx('#587a35'), hx('#a9b45f'), R.uniform(0, 1, (k, 1))); s.c = np.clip(np.repeat(c, m2, 0) * np.tile(np.repeat(np.linspace(.78, 1.15, len(T)), 2), k)[:, None], 0, 1); s.w = np.tile(np.repeat(np.linspace(.6, 1, len(T)), 2), k); L.append(s); return join(L)
    return make
for i, (n, h, c) in enumerate([(34, 1.95, 0), (28, 1.70, 0), (30, 1.62, 1)]): add('reeds_%d' % (i + 1), pair(reeds(n, h, c), 441 + i))
def pads(spec, fl):
    """water lilies: round leaves cleft to the stalk, lying on the water one over the other, and the white flower open between them"""
    def make(R, far):
        L = []
        for j, (x, y, r, a0) in enumerate(spec):
            n = 14 if far else 30; rs_ = [.0, .55, 1.0] if far else [0, .30, .62, .90, 1.0]; g = .16; A = a0 + g + np.linspace(0, 6.283 - 2 * g, n); z0 = .008 + .009 * (j % 3); P, C = [], []; tone = lerp(hx('#3f6b35'), hx('#6c9142'), R.rand()) * R.uniform(.94, 1.08); wx, wy = R.uniform(-.03, .03, 2)
            for u in rs_:
                rr = r * u * (1 + .03 * np.sin(A * 5 + j)) * (1 - .12 * np.exp(-np.minimum(A - A[0], A[-1] - A) * 6) * u); x_, y_ = np.cos(A) * rr, np.sin(A) * rr; P.append(np.stack([x_, y_, z0 + x_ * wx + y_ * wy + np.maximum(0, u - .88) * r * (.22 + .5 * noise(A * 1.2 + j, j)) + .004 * np.sin(A * 9) * u], 1)); v = (np.arange(n) % 3 == 0) * (u < .95); c = tone * (.90 + .22 * u + .10 * (noise(np.cos(A) * 3 + j, np.sin(A) * 3, u * 3) - .5))[:, None]; c = lerp(c, hx('#a9bb62'), (v * .42 * (1 - .5 * u))[:, None]); C.append(lerp(c, hx('#8f4a35'), (.62 * (u > .95) + .35 * ss(.68, .8, noise(np.cos(A) * 2 + j * 3, np.sin(A) * 2, u * 2)))[:, None] if u > .5 else 0))
            m = len(rs_); f = [q for i in range(m - 1) for k in range(n - 1) for q in ((i * n + k, (i + 1) * n + k, (i + 1) * n + k + 1), (i * n + k, (i + 1) * n + k + 1, i * n + k + 1))]; s = Skin(np.concatenate(P) + V(x, y, 0), f); s.normals(); s.n = nrm(s.n * np.where(s.n[:, 2:] < 0, -1, 1) + V(0, 0, .6)); s.c = np.clip(np.concatenate(C), 0, 1); s.w[:] = 0; L.append(s)
        for x, y, r, open_ in fl:
            c = V(x, y, .012)
            for k, (m, tilt, q, sh) in enumerate(((9, .30, 1.0, .90), (8, .75, .86, .97), (6, 1.5, .66, 1.03))):
                if far and k == 1: continue
                t = np.arange(m) / m * 6.283 + k * .35; tl = tilt if open_ else tilt * 1.5 + 2.2; D = np.stack([np.cos(t), np.sin(t), t * 0 + tl], 1); s = cards(c + np.stack([np.cos(t), np.sin(t), t * 0], 1) * r * .10, D, nrm(np.stack([-np.cos(t) * .25, -np.sin(t) * .25, t * 0 + 1], 1)), r * q * (.50 if open_ else .42), r * q, np.repeat((hx('#f6f1e6') * sh)[None], m, 0), 0, .25, 1.0); s.c[0::4] = hx('#e9c9c4') * .95; s.w[:] = 0; L.append(s)
            if open_: L.append(ball(c + V(0, 0, r * .16), (r * .20, r * .20, r * .16), 1, hx('#e8ae2c'), 7, 4, .3, 0))
        return join(L)
    return make
def scatter(seed, n, rx, ry, r0, r1):
    R = rs(seed); S_ = []
    for _ in range(4000):
        if len(S_) == n: break
        r = R.uniform(r0, r1) * (1 - .25 * len(S_) / n); a = R.uniform(0, 6.283); q = math.sqrt(R.rand()); x, y = math.cos(a) * q * rx, math.sin(a) * q * ry
        if all(math.hypot(x - u, y - v) > (r + w) * .86 for u, v, w, _ in S_): S_.append((x, y, r, R.uniform(0, 6.283)))
    return S_
add('lilyPads_1', pair(pads(scatter(3, 13, .85, .60, .13, .22), [(.10, .06, .105, True), (-.52, -.20, .090, True), (.50, .26, .070, False)]), 451)); add('lilyPads_2', pair(pads(scatter(8, 8, .55, .45, .13, .21), [(-.08, .10, .10, True)]), 452))
# --- flint: a knobbed nodule in its white crust, broken open on black glass
def flint(seed, lobes, bites, r=.15):
    f = Field((-.26, -.24, -.16), (.26, .24, .24), .0062); [f.ell(c, q, .035) for c, q in lobes]; f.push(lambda X, Y, Z: .012 * (fbm(X * 11 + seed, Y * 11, Z * 11) - .5) * 2); d0 = f.d.copy()
    X, Y, Z = f.grid()[1:]
    for c, q in bites: c = V(*c); dd = np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 + (Z - c[2]) ** 2); f.d = np.maximum(f.d, q - dd - .0011 * np.sin(dd * 210)).astype(F)       # a shell-shaped break, rippled out from where it was struck
    m = f.mesh(5200); m.normals(); g = Field((-.26, -.24, -.16), (.26, .24, .24), .0062); g.d = d0; dep = -g.at(m.p); p, n = m.p, m.n; nz = fbm(p[:, 0] * 26, p[:, 1] * 26, p[:, 2] * 26); rind = lerp(hx('#d9d2c0'), hx('#f3eee0'), nz[:, None]) * (.80 + .30 * noise(p[:, 0] * 60, p[:, 1] * 60, p[:, 2] * 60))[:, None]; rind = lerp(rind, hx('#a9957a'), (ss(.55, .75, fbm(p[:, 0] * 9 + 4, p[:, 1] * 9, p[:, 2] * 9)) * .45)[:, None]); gl = lerp(hx('#17191e'), hx('#3a4048'), ss(.35, .75, fbm(p[:, 0] * 8 + seed, p[:, 1] * 8, p[:, 2] * 14))[:, None]); sun = np.clip(n @ unit([-.45, -.40, .80]), 0, 1); rip = 0
    for c, q in bites: rip = rip + np.sin(np.linalg.norm(p - V(*c), axis=1) * 210) * .12
    gl = gl * (1 + rip)[:, None]; gl = lerp(gl, hx('#8ea3b4'), (ss(.80, .97, sun) * .75)[:, None]); gl = lerp(gl, hx('#5d6a78'), (ss(.45, .1, n[:, 2]) * .18)[:, None]); k = ss(.006, .010, dep); m.c = lerp(rind, gl, k[:, None]); m.c = lerp(m.c, hx('#fbf7ea'), (ss(.0045, .0075, dep) * ss(.0125, .0085, dep) * .9)[:, None]); m.c = np.clip(m.c * lerp(.62, 1, ss(-.03, .05, p[:, 2]))[:, None], 0, 1); m.shade(f, .02, (.6, .56, .55), .06); L = [m]; R = rs(seed)
    for i in range(3):       # flakes struck off it, thin and dark, one white edge
        a = R.uniform(0, 6.283); q = R.uniform(.21, .27); c = V(math.cos(a) * q, math.sin(a) * q, .004); s = R.uniform(.020, .034); o = R.uniform(0, 6.28); t = o + np.arange(7) / 7 * 6.283; e = c + np.stack([np.cos(t) * s * R.uniform(.7, 1.3, 7), np.sin(t) * s * R.uniform(.5, .9, 7), t * 0], 1); top = c + V(R.uniform(-.006, .006), 0, .013); k2 = Skin(np.concatenate([e, top[None]]), [(j, (j + 1) % 7, 7) for j in range(7)]); k2.facet(); k2.normals(); k2.c = np.where(np.repeat(np.arange(7) % 3 == 0, 3)[:, None], hx('#6f7d8a'), hx('#23262c')) * 1.0; L.append(k2)
    return join(L), far_of(join(L), 640)
def bite(d, keep, q): d = unit(d); return tuple(d * (keep + q)), q       # struck from the side d: what is left of the lump is `keep` thick there
FL = [([((0, 0, .03), (.140, .105, .095)), ((.10, .04, .07), (.065, .055, .060)), ((-.11, -.01, .02), (.065, .07, .07)), ((.02, .08, .09), (.05, .05, .045))], [bite((-.45, -.75, .50), .082, .50), bite((.55, -.65, .50), .086, .42), bite((.1, -.2, 1), .098, .60), bite((.75, .5, .45), .108, .40), bite((-.6, .45, .65), .088, .45)]),
      ([((0, 0, .06), (.105, .10, .125)), ((.03, .03, .16), (.055, .055, .06)), ((-.10, .04, .02), (.07, .06, .06)), ((.07, .06, .02), (.07, .06, .06))], [bite((.30, -.85, .40), .074, .50), bite((-.80, -.35, .55), .078, .42), bite((.85, .15, .55), .078, .40), bite((-.1, .7, .75), .100, .50), bite((.15, -.15, 1), .142, .55)]),
      ([((-.07, 0, .025), (.10, .09, .085)), ((.08, .02, .04), (.095, .085, .085)), ((.16, .05, .02), (.05, .05, .045)), ((-.02, .05, .09), (.05, .05, .045))], [bite((-.25, -.75, .60), .062, .50), bite((.40, -.65, .60), .066, .55), bite((-.85, -.1, .5), .096, .38), bite((.2, .75, .60), .074, .50), bite((.9, .1, .5), .138, .36), bite((0, -.1, 1), .096, .60)])]
for i, (l, b) in enumerate(FL): add('flint_%d' % (i + 1), lambda: flint(471 + i, l, b))
# --- stones piled by hand
def pile(H, R0, seed, big, pole=None, moss=.7, rough=1.0, slim=.80, cc=('#94918a', '#86857f', '#a29b8d', '#7e8388')):
    """a cairn: course on course of flat stones, each lying across the joint under it, the largest below"""
    R = rs(seed); L = [lathe([(R0 * .80, -.12), (R0 * .70, H * .25), (R0 * (.96 - .62 * slim), H * .6), (R0 * (.86 - .82 * slim), H * .86), (.01, H * .92)], 14, lambda A, z, i: hx('#38363a') * np.ones((len(A), 1)))]; z = -.06; c = 0
    while z < H:
        t = max(0, z / H); h = lerp(big, big * .52, t) * R.uniform(.85, 1.15); rad = R0 * (1 - t ** 1.35 * slim) * R.uniform(.95, 1.04); w = h * R.uniform(1.7, 2.1); n = max(1, int(round(6.283 * max(rad - w * .35, 0) / (w * .98)))); a0 = R.uniform(0, 6.28)
        n = 1 if t > .94 else 2 if t > .86 and slim > .7 else n; rad = w * (.02 if n == 1 else .55) if n < 3 else rad
        for i in range(n):
            a = a0 + (i + R.uniform(-.13, .13)) / n * 6.283; q = max(0, rad - w * .42) * R.uniform(.93, 1.06); ww = w * R.uniform(.88, 1.22); hh = h * R.uniform(.82, 1.12); s = ashlar((0, 0, 0), (ww * .60, w * .62 * R.uniform(.8, 1.1), hh * .58), int(R.randint(9999)), list(cc), 3 if big < .3 else 4, moss * (1 if t < .8 else .4), 5, 3.6, .20); s.move(rot(R.uniform(-.11, .11) * rough, R.uniform(-.05, .16) * rough, 0) if n > 1 else rot(R.uniform(-.06, .06), 0, 0)); s.move(rot(0, 0, a + (1.571 if i % 3 else 0)), (math.cos(a) * q, math.sin(a) * q, z + hh * .5)); L.append(s)
        z += h * .86; c += 1
    for i in range(7): a = i * 2.4 + 1; s = ashlar((0, 0, 0), V(.6, .5, .36) * big * R.uniform(.6, 1.0), 900 + i + seed, list(cc), 3, moss, 5, 3.4, .2); L.append(s.move(rot(R.uniform(-.2, .2), 0, a), (math.cos(a) * R0 * R.uniform(1.06, 1.30), math.sin(a) * R0 * R.uniform(1.06, 1.30), big * .08)))
    return L
def stones(L, far, k=.62):
    s = join(L); ao(s, None, k, 0); p = s.p; n = s.n; q = noise(p[:, 0] * 7, p[:, 1] * 7, p[:, 2] * 7); s.c = lerp(s.c, hx('#c3c6a6') * (.9 + .2 * q)[:, None], (ss(.68, .76, noise(p[:, 0] * 11 + 5, p[:, 1] * 11, p[:, 2] * 11)) * .6)[:, None]); s.c = lerp(s.c, hx('#b98f3f'), (ss(.80, .86, noise(p[:, 0] * 8 + 15, p[:, 1] * 8, p[:, 2] * 8)) * .7)[:, None]); return s, far_of(s, far)
add('cairn_1', lambda: stones(pile(1.14, .50, 481, .20), 1500)); add('cairn_2', lambda: stones(pile(1.22, .44, 486, .17, rough=1.5), 1500))
def rag(a, b, w, seed):
    """a strip of old red wool, frayed at its end"""
    U_ = np.linspace(0, 1, 9); W_ = np.linspace(-.5, .5, 5); D = b - a; P = np.zeros((9, 5, 3)); C = np.zeros((9, 5, 3))
    for i, u in enumerate(U_):
        for j, v in enumerate(W_): e = u * (1 - .22 * (noise(j * 1.7 + seed, 3.3) if u > .9 else 0)); P[i, j] = a + D * e + V(0, 0, -.10 * math.sin(e * 3.1)) + V(0, .05 * math.sin(e * 7 + v * 2 + seed), v * w * (.35 + .65 * min(1, u * 3))); C[i, j] = lerp(hx('#8d3a2a'), hx('#a8674c'), noise(u * 6 + seed, v * 6)) * (.85 + .25 * math.cos(u * 7 + v * 2 + seed))
    return sheet(P, C, .007)
def varde():
    """the lookout's cairn, tall enough to be seen from the sea, a weathered pole stood in its top with a cross-peg and an old cord"""
    L = pile(2.26, .96, 491, .33, moss=.55, slim=.62); f = LG.bark('oak', 3); L.append(log((.02, .01, 1.7), (.10, -.03, 3.42), .050, .034, ['#a39a8c'], 12, 10, 14, .07, knots=4, bend=.02)); L.append(cord([V(.088 + .046 * math.cos(t * 1.4), -.024 + .046 * math.sin(t * 1.4), 3.16 + .008 * t) for t in range(14)], .010, '#a08a62')); L += [rag(V(.13, -.03, 3.22), V(.62, -.10, 3.02), .15, 1), rag(V(.13, -.02, 3.19), V(.40, .05, 2.74), .10, 2)]; return stones(L, 3600)
add('varde', varde)
# --- rune stones: a slab set on end, a band cut along its edge and painted red, the runes left pale in it. The rows mean nothing
RU = {'s': [((0, 1), (0, .52)), ((0, .52), (.3, .40)), ((.3, .5), (.3, 0))], 't': [((0, 0), (0, 1)), ((0, 1), (-.32, .74))], 'a': [((0, 0), (0, 1)), ((0, .62), (.30, .46))], 'i': [((0, 0), (0, 1))], 'n': [((0, 0), (0, 1)), ((-.02, .60), (-.30, .44)), ((0, .58), (.26, .44))], 'th': [((-.1, 0), (-.1, 1)), ((-.1, .74), (.2, .50)), ((.2, .50), (-.1, .26))], 'f': [((-.1, 0), (-.1, 1)), ((-.1, .36), (.28, .84)), ((-.1, .62), (.16, .98))], 'u': [((-.2, 0), (-.2, 1)), ((-.2, 1), (.2, .62)), ((.2, .62), (.2, 0))], 'r': [((-.15, 0), (-.15, 1)), ((-.15, 1), (.17, .74)), ((.17, .74), (-.12, .5)), ((-.12, .5), (.2, 0))], 'k': [((-.1, 0), (-.1, 1)), ((-.1, .46), (.24, .94))], 'm': [((0, 0), (0, 1)), ((0, .70), (-.26, 1)), ((0, .70), (.26, 1))], 'l': [((-.08, 0), (-.08, 1)), ((-.08, 1), (.24, .72))], ':': [((-.05, .30), (.05, .30)), ((-.05, .70), (.05, .70))]}
def runestone(seed, shape, bands, lines, H=1.92, moss=.45):
    RED, DEEP_, PALE_ = hx('#a5402c'), hx('#6d2419'), hx('#e6dcc6'); f = Field((-.72, -.34, -.45), (.72, .34, H + .2), .020); X, Y, Z = f.grid()[1:]; shape(f, X, Y, Z); f.push(lambda X, Y, Z: .016 * (fbm(X * 4 + seed, Y * 4, Z * 4) - .5) * 2 * ss(.0, .06, Y) + .008 * (fbm(X * 8 + seed, Y * 8, Z * 8) - .5) * 2); s = f.mesh(15000); ST.paint(s, f, seed, .8, moss, .6, 0, None, .020); L = [s]; ys = np.arange(-.32, .06, .004)
    def on(P, up):       # laid on the stone's face
        P = np.array(P, float); q = np.stack([np.repeat(P[:, 0], len(ys)), np.tile(ys, len(P)), np.repeat(P[:, 1], len(ys))], 1); v = f.at(q).reshape(len(P), -1); k = (v < 0).argmax(1); return np.stack([P[:, 0], ys[np.maximum(k, 0)] - up + np.where(k > 0, v[np.arange(len(P)), k] * -1 * 0, 0), P[:, 1]], 1)
    def ribbon(P, hw, c, up=.0035, m=4):       # a strip of paint, thin as paint, following the face
        P = np.array(P, float); G = np.gradient(P, axis=0); G /= np.linalg.norm(G, axis=1, keepdims=True) + 1e-9; N = np.stack([G[:, 1], -G[:, 0]], 1); hw = np.broadcast_to(hw, len(P)); u = np.linspace(-1, 1, m + 1); Q = np.concatenate([on(P + N * (hw * w)[:, None], up) for w in u]).reshape(m + 1, len(P), 3).transpose(1, 0, 2); n = len(P); i, k = np.meshgrid(np.arange(n - 1), np.arange(m), indexing='ij'); a = (i * (m + 1) + k).ravel(); s = Skin(Q.reshape(-1, 3), np.concatenate([np.stack([a, a + 1, a + m + 2], 1), np.stack([a, a + m + 2, a + m + 1], 1)])); g = s.normals()
        if g[:, 1].mean() > 0: s.f = s.f[:, ::-1]; s.normals()
        q = s.p; wear = noise(q[:, 0] * 14 + seed, q[:, 2] * 14, 3.1); s.c = np.clip(c * (.78 + .40 * noise(q[:, 0] * 30, q[:, 2] * 30, 1.0))[:, None], 0, 1); s.c = lerp(s.c, hx('#8b8c88'), (ss(.66, .80, wear) * .55)[:, None]); return s
    def dense(P, step=.022): P = np.array(P, float); T = np.linspace(0, 1, 160); Q = np.array([spline(P, t) for t in T]) if len(P) > 2 else lerp(P[0][None], P[1][None], T[:, None]); l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); n = max(2, int(l[-1] / step)); t = np.linspace(0, l[-1], n + 1); return np.stack([np.interp(t, l, Q[:, k]) for k in (0, 1)], 1), l[-1]
    for P, hw, row in bands:
        Q, ln = dense(P); L.append(ribbon(Q, hw, RED, .0045)); G = np.gradient(Q, axis=0); G /= np.linalg.norm(G, axis=1, keepdims=True); N = np.stack([G[:, 1], -G[:, 0]], 1); [L.append(ribbon(Q + N * hw * sd, .0085, DEEP_, .0075, 1)) for sd in (-1, 1)]; W_ = row.split(); hg = hw * 1.42
        for k, ch in enumerate(W_):
            d = lerp(.07, ln - .07, k / (len(W_) - 1)); x = d / ln * (len(Q) - 1); q = np.array([np.interp(x, np.arange(len(Q)), Q[:, a]) for a in (0, 1)]); g = np.array([np.interp(x, np.arange(len(Q)), G[:, a]) for a in (0, 1)]); g /= np.linalg.norm(g); up = -np.array([g[1], -g[0]])
            for a, b in RU[ch]: e = [q + g * u[0] * hg * .8 + up * (u[1] - .5) * hg for u in (a, b)]; L.append(ribbon([lerp(e[0], e[1], t) for t in (0, .5, 1)], .0088, PALE_, .0095, 1))
    for P, w in lines: Q, _ = dense(P, .03); L.append(ribbon(Q, w, RED, .006, 1))
    s = join(L); n1 = len(L[0].p)
    for i in range(6): a = i * 1.05 + .3; L.append(ashlar((math.cos(a) * .50, math.sin(a) * .27, .03), (.13, .10, .09), 950 + i + seed, ['#8f8c85', '#807f7a'], 4, .8, 5, 3.4, .2))
    s = join(L); L0 = join([L[0]] + L[-6:]); return s, join([far_of(L0, 1500)] + [x for x in L[1:-6] ])
def slab1(f, X, Y, Z): f.box((0, 0, .78), (.47, .115, 1.22), rd=.05); f.d = ST.smax(f.d, (X * .55 + (Z - 1.80)) * .87, .10).astype(F); f.d = ST.smax(f.d, (-X * 1.3 + (Z - 2.02)) * .62, .10).astype(F); f.d = ST.smax(f.d, np.abs(X) - .47 + .07 * ss(1.5, .2, Z) * (X > 0) + .05 * ss(.6, 1.7, Z) * (X < 0), .03).astype(F)
def slab2(f, X, Y, Z): f.box((0, 0, .75), (.40, .13, 1.25), rd=.06); f.d = ST.smax(f.d, (np.abs(X - .05) * .75 + (Z - 2.0)) * .80, .12).astype(F); f.d = ST.smax(f.d, np.abs(X) - .40 + .06 * ss(.9, 0, Z) * (X < 0), .03).astype(F)
SHIP = [([(-.27, 1.60), (-.235, 1.50), (-.14, 1.43), (0, 1.41), (.14, 1.43), (.235, 1.50), (.27, 1.60)], .017), ([(-.215, 1.50), (0, 1.475), (.215, 1.50)], .008), ([(-.27, 1.60), (-.30, 1.66), (-.27, 1.70), (-.235, 1.67)], .011), ([(.27, 1.60), (.30, 1.66), (.27, 1.70), (.235, 1.67)], .011), ([(0, 1.47), (0, 1.80)], .012), ([(-.16, 1.755), (.16, 1.755)], .011), ([(-.16, 1.755), (-.175, 1.64), (-.145, 1.55)], .010), ([(.16, 1.755), (.175, 1.64), (.145, 1.55)], .010), ([(-.145, 1.55), (0, 1.565), (.145, 1.55)], .010), ([(-.15, 1.70), (-.02, 1.57)], .006), ([(-.09, 1.75), (.10, 1.56)], .006), ([(.02, 1.75), (.155, 1.62)], .006)]
PLAIT = [([(s_ * .062 * math.sin(t * 1.0), .24 + t * .101) for t in np.linspace(0, 9.42, 26)], .015) for s_ in (-1, 1)] + [([(0, 1.19), (-.05, 1.24), (0, 1.29), (.05, 1.24), (0, 1.19)], .010)]
add('runestone_1', lambda: runestone(501, slab1, [([(-.335, .22), (-.345, .70), (-.335, 1.20), (-.27, 1.52), (-.08, 1.68), (.13, 1.58), (.25, 1.32), (.285, .90), (.265, .46), (.255, .22)], .070, 'f i m u : r a t l i : s u th a : k n i m : u l a r : t i s a')], [([(-.02, .20), (.09, .34), (-.02, .50), (-.13, .66), (-.02, .82), (.09, .98), (.0, 1.13), (-.10, 1.20), (-.14, 1.11), (-.08, 1.05)], .017), ([(-.02, .20), (-.13, .34), (-.02, .50), (.09, .66), (-.02, .82), (-.13, .98), (-.10, 1.05)], .013), ([(.0, 1.13), (.06, 1.28), (-.02, 1.38), (-.09, 1.33)], .013)]))
add('runestone_2', lambda: runestone(506, slab2, [([(-.225, .20), (-.235, .60), (-.225, 1.05), (-.20, 1.34)], .075, 'th i l : k u r a : n u f'), ([(.215, 1.34), (.235, 1.05), (.235, .60), (.215, .20)], .075, 'm a t i : l u f : r u n k')], SHIP + PLAIT, moss=.35))
# --- the cave: an outcrop of leaning slabs with a black mouth a man walks upright into, and what lines the dark inside
def slabs(f, L, seed, k=.10):
    """broken bedrock: blocks that all lean one way, their corners knocked off, laid into each other"""
    X, Y, Z = f.grid()[1:]; R = rs(seed); f.d[...] = f.far
    for c, h, tl, tw in L:
        M = rot(tl[0], tl[1], tw); p = [(X - c[0]) * M[0, a] + (Y - c[1]) * M[1, a] + (Z - c[2]) * M[2, a] for a in range(3)]; d = np.maximum(p[2] - h[2], -p[2] - h[2])
        for i in range(7): a = i / 7 * 6.283 + R.uniform(-.28, .28); d = ST.smax(d, (math.cos(a) * p[0] / h[0] + math.sin(a) * p[1] / h[1] - R.uniform(.82, 1.0)) * min(h[0], h[1]) + p[2] * R.uniform(-.22, .22), .10)
        for i in range(2): n = unit(R.normal(size=3) * V(1, 1, .6) + V(0, -.3, .5)); d = ST.smax(d, n[0] * p[0] + n[1] * p[1] + n[2] * p[2] - R.uniform(.70, .88) * np.linalg.norm(n * np.array(h)), .08)
        f.d = np.minimum(f.d, d).astype(F)
def cavemouth(seed=521):
    f = Field((-5.1, -2.0, -.7), (5.1, 5.6, 6.5), .066); lean = (-.10, .09)
    slabs(f, [((-2.75, 1.5, 1.2), (1.75, 1.95, 2.35), lean, .15), ((2.85, 1.7, 1.0), (1.75, 1.95, 2.1), lean, -.20), ((0, 2.3, 4.05), (2.9, 1.9, 1.10), lean, .05), ((-1.0, 2.7, 4.9), (1.9, 1.5, .95), lean, .4), ((1.9, 2.6, 3.7), (1.9, 1.7, 1.2), lean, -.3), ((.1, 4.0, 1.8), (2.7, 1.3, 2.3), lean, .1), ((-3.6, 1.8, .4), (1.05, 1.5, 1.2), lean, .5), ((3.75, 2.0, .2), (.95, 1.4, 1.1), lean, -.5), ((-2.1, -.35, -.1), (.75, .55, .75), (.1, .3), .3), ((2.2, -.30, -.2), (.70, .50, .62), (-.1, -.2), .8), ((0.3, .42, 3.35), (1.95, .80, .52), (-.16, .05), .03)], seed); f.box((0, 1.5, -.42), (2.0, 2.3, .52), rd=.12, k=.10); f.ell((0, -.5, -.30), (1.7, 1.15, .32), .15)
    f.push(lambda X, Y, Z: .13 * (fbm(X * .9 + 3, Y * .9, Z * .9) - .5) * 2 + .022 * (fbm(X * 3.1 + seed, Y * 3.1, Z * 3.1) - .5) * 2 + .045 * (np.abs(((X * .09 + Y * .10 + Z) * 1.55 + 1.2 * noise(X * .5, Y * .5, 3)) % 1 - .5) - .25) * 2)
    def tun(X, Y, Z):       # the hollow: wider at the foot, leaning a little, narrowing and sinking as it goes in
        w = np.clip(Y / 3.4, 0, 1); cx = .10 * np.sin(Y * 1.2) + .05 * Z; hw, hh = 1.46 - .22 * w - .30 * ss(-.2, -1.6, Y) * 0, 3.0 - .55 * w ** 1.5; k = (np.abs((X - cx) / hw) ** 2.6 + (np.maximum(Z, 0) / hh) ** 2.4 + 1e-9) ** (1 / 2.5); return np.maximum((k - 1) * 1.25 + .13 * (fbm(X * 1.3 + 8, Y * 1.3, Z * 1.3) - .5) * 2, Y - 3.15 + .30 * (fbm(X * 1.1, Z * 1.1, 5) - .5) * 2)
    X, Y, Z = f.grid()[1:]; t = tun(X, Y, Z); fl = .03 + .05 * (fbm(X * 2.2, Y * 2.2, 1) - .5) - .16 * ss(.1, -.9, Y); f.d = ST.smax(f.d, -np.maximum(t, fl - Z), .05).astype(F); X = Y = Z = None
    s = f.mesh(30000, keep=lambda p: ((np.abs(p[:, 0]) < 1.9) & (p[:, 2] < 3.4) & (p[:, 1] < .8) & (p[:, 2] > -.1)) * .8); ck = ST.cracks(seed, 2.6, 5); ST.paint(s, f, seed, 1.7, .85, 1.4, 0, ck, .066); p, n = s.p, s.n; q = fbm(p[:, 0] * 1.4, p[:, 1] * 1.4, p[:, 2] * 1.4)
    s.c = lerp(s.c, hx('#5c5a58') * (.8 + .4 * q)[:, None], (ss(.55, .72, noise(p[:, 0] * 2.4 + 6, p[:, 1] * 2.4, p[:, 2] * .35)) * ss(.45, .1, np.abs(n[:, 2])) * .55)[:, None])       # where water runs down the face
    lit = np.minimum(np.abs(tun(p[:, 0], p[:, 1], p[:, 2])), 9); ins = ss(.30, .10, lit) * ss(-.35, .15, p[:, 1]) * (np.abs(p[:, 0]) < 1.8) * (p[:, 2] < 3.5); floor_ = ss(.6, .85, n[:, 2]) * (p[:, 2] < .22) * (np.abs(p[:, 0]) < 1.7) * ss(-1.3, -.5, p[:, 1]); earth = lerp(hx('#5d4c3b'), hx('#7a6650'), q[:, None]); s.c = lerp(s.c, earth, (floor_ * .9)[:, None]); dk = ss(.05, 2.7, p[:, 1]) ** .8 * np.maximum(ins, floor_ * (p[:, 1] > 0)); s.c = lerp(s.c, hx('#4a4a4e') * (.8 + .4 * q)[:, None], (ins * (1 - floor_) * .6)[:, None]); s.c = np.clip(s.c * (1 - .92 * dk)[:, None], 0, 1); L = [s]
    for i, (x, y, r) in enumerate([(-1.75, -.95, .30), (-1.35, -1.25, .17), (1.85, -.85, .24), (1.45, -1.05, .13), (2.75, -.75, .34), (-3.1, -.65, .40), (-1.15, .55, .15), (1.05, 1.5, .18)]): b = ashlar((0, 0, 0), V(1.15, .95, .75) * r, 530 + i, ['#8f8c85', '#82827e'], 5, .7 if y < 0 else 0, 6, 3.4, .22); b.c *= 1 if y < 0 else .55 if y < 1 else .22; L.append(b.move(rot(.1, .12, i), (x, y, r * .35)))
    s = join(L); return s, far_of(s, 4200)
add('caveMouth', cavemouth)
def caverock(seed, r, z):
    a, b = ST.rock('', seed, r, 13, (.62, .95), .03, .055, .045, (0, 0, z), .030, moss=0, lichen=0, fis=3, far=2.6)
    for s in (a, b): p = s.p; wet = ss(.52, .70, noise(p[:, 0] * 1.9 + seed, p[:, 1] * 1.9, p[:, 2] * .4)) * ss(.6, .1, np.abs(s.n[:, 2])); s.c = lerp(s.c * V(.74, .73, .74), hx('#3b4046'), (wet * .55)[:, None]); s.c = lerp(s.c, hx('#8a7d6a'), (ss(.62, .74, fbm(p[:, 0] * 1.3 + 9, p[:, 1] * 1.3, p[:, 2] * 1.3)) * .30)[:, None])
    return a, b
for i, (r, z) in enumerate([((1.95, 1.25, 1.75), 1.25), ((1.55, 1.30, 2.05), 1.55), ((2.05, 1.45, 1.35), .85)]): add('caveRock_%d' % (i + 1), lambda: caverock(541 + i, r, z))
def stalag(L_, seed):
    """stone grown drop by drop: tapering, ringed and rippled, wet and pale at the tips, on one flowed foot"""
    f = Field((-.75, -.70, -.15), (.75, .70, max(q[2] for q in L_) + .15), .020); f.ell((0, 0, -.06), (.62, .52, .16), .05)
    for x, y, h, r in L_: a = V(x, y, 0); P = [a + V(0, 0, -.05), a + V(.02, .01, h * .14), a + V(.01, .02, h * .42), a + V(.03, 0, h * .74), a + V(.025, .01, h)]; f.chain(P, [r * 1.45, r, r * .74, r * .46, r * .20], .07)
    X, Y, Z = f.grid()[1:]; f.push(lambda X, Y, Z: .013 * np.sin(Z * 21 + 9 * noise(X * 3 + seed, Y * 3, Z * 2.6)) * ss(.05, .3, Z) * noise(X * 4, Y * 4 + seed, Z * 3) + .045 * (fbm(X * 9 + seed, Y * 9, Z * 1.6) - .5) * 2); s = f.mesh(7000); s.normals(); p, n = s.p, s.n; q = fbm(p[:, 0] * 5 + seed, p[:, 1] * 5, p[:, 2] * 1.6); b = noise(p[:, 0] * 14, p[:, 1] * 14, p[:, 2] * 3); s.c = lerp(hx('#8c7f6e'), hx('#b9a98f'), ss(.35, .65, q)[:, None]); s.c = lerp(s.c, hx('#9a6f4c'), (ss(.60, .74, b) * .45)[:, None]); s.c = lerp(s.c, hx('#6a645e'), (ss(.35, 0, p[:, 2]) * .65)[:, None])
    top = np.max([ss(h * .70, h, p[:, 2]) * (np.hypot(p[:, 0] - x, p[:, 1] - y) < r) for x, y, h, r in L_], axis=0); s.c = lerp(s.c, hx('#d9cdb4'), (top * .7)[:, None]); s.c = s.c * (1 + .12 * np.sin(p[:, 2] * 21 + 9 * noise(p[:, 0] * 3 + seed, p[:, 1] * 3, p[:, 2] * 2.6)))[:, None]; s.c = np.clip(s.c, 0, 1); s.shade(f, .06, (.5, .47, .5), .12); return s, far_of(s, 900)
add('stalag_1', lambda: stalag([(-.10, .02, 1.25, .17), (.28, -.10, .72, .12), (.10, .26, .48, .11), (-.38, -.16, .36, .10), (.44, .16, .24, .08)], 551)); add('stalag_2', lambda: stalag([(.05, .05, 1.85, .21), (-.30, -.10, .95, .13), (.33, -.16, .42, .11), (-.22, .30, .30, .09)], 552))
# --- bones, long gnawed: brown-white, broken ends dark, tooth marks
def boned(f, n, seed, dark=None):
    m = f.mesh(n); m.normals(); p = m.p; q = fbm(p[:, 0] * 14 + seed, p[:, 1] * 14, p[:, 2] * 14); m.c = lerp(hx('#b3a27e'), hx('#ece2c8'), ss(.30, .62, q)[:, None]); m.c = lerp(m.c, hx('#7d6a4c'), (ss(.60, .78, noise(p[:, 0] * 24 + seed, p[:, 1] * 24, p[:, 2] * 24)) * .5)[:, None]); m.c = lerp(m.c, hx('#6f7440'), (ss(.35, .05, p[:, 2] / .10) * .35 * ss(.4, .7, q))[:, None])
    if dark is not None: m.c = lerp(m.c, hx('#2f251c'), np.clip(dark(p), 0, 1)[:, None])
    m.c = np.clip(m.c, 0, 1); return m.shade(f, .02, (.50, .43, .42), .10)
def longbone(L, r, seed, broken=False, n=520):
    f = Field((-L / 2 - .05, -.06, -.05), (L / 2 + .05, .06, .05), .0055); f.chain([(-L / 2, 0, 0), (-L * .3, .006, 0), (0, .010, 0), (L * .3, .004, 0), (L / 2, 0, 0)], [r * 1.35, r * .85, r * .75, r * .85, r * 1.30], .015)
    for sx in ((-1,) if broken else (-1, 1)): f.ell((sx * L / 2, r * .95, 0), (r * 1.25, r * 1.1, r * 1.15), .012); f.ell((sx * L / 2, -r * .95, .004), (r * 1.15, r * 1.05, r * 1.1), .012)
    if broken: X, Y, Z = f.grid()[1:]; f.d = np.maximum(f.d, X - L * .36 + Y * 1.4 + .02 * np.sin(Z * 190)).astype(F); f.limb((L * .22, .004, 0), (L * .5, .004, 0), r * .42, r * .5, .003, cut=True)
    return boned(f, n, seed, (lambda p: ss(L * .33, L * .37, p[:, 0] + p[:, 1] * 1.4) * .7) if broken else None)
def rib(R_, a0, a1, w, seed): T = np.linspace(a0, a1, 9); P = [V(math.cos(t) * R_, math.sin(t) * R_ * .82, .02 * math.sin(t * 2)) for t in T]; s = lock(P, [w * .7, w, w * 1.05, w * .9, w * .75], [w * .5, w * .45, w * .4, w * .35, w * .3], Z_, 12, .1, 6); p = s.p; s.c = np.clip(lerp(hx('#a8966f'), hx('#e9dfc4'), noise(p[:, 0] * 30 + seed, p[:, 1] * 30, p[:, 2] * 30)[:, None]), 0, 1); return s
def skull(kind):
    """a deer's: long, the eye a ring, the brow with what is left of an antler; or a boar's, a wedge with its tusk"""
    f = Field((-.22, -.13, -.05), (.24, .13, .20), .0060); d = kind == 'deer'; f.ell((-.105, 0, .075), (.075, .055, .058), .02); f.ell((-.05, 0, .085), (.075, .062, .045), .03); f.chain([(-.02, 0, .075), (.08, 0, .055), (.185, 0, .032)], [.050, .036, .022] if d else [.054, .040, .027], .03, flat=.85); f.ell((-.165, 0, .040), (.030, .030, .028), .02)
    for s in (-1, 1):
        f.chain([(-.115, s * .055, .050), (-.045, s * .072, .055), (.025, s * .048, .045)], [.012, .012, .014], .012); f.ell((-.022, s * .062, .088), (.031, .026, .026), .006, cut=True); f.ell((-.085, s * .070, .085), (.028, .018, .022), .008, cut=True); f.ell((.182, s * .014, .040), (.028, .010, .012), .004, cut=True); f.box((.060, s * .026, .018), (.050, .009, .014), rd=.004, k=.004)
        if d: f.chain([(-.075, s * .040, .120), (-.090, s * .050, .150)] + ([(-.115, s * .085, .185)] if s > 0 else []), [.015, .012, .010], .012)
    m = boned(f, 3400, 3, lambda p: np.maximum(np.maximum(ss(.030, .018, np.linalg.norm((p - V(-.022, 0, .088)) * V(1, 0, 1), axis=1)) * ss(.062, .048, np.abs(p[:, 1])), ss(.022, .010, np.linalg.norm((p - V(.182, 0, .040)) * V(.5, 0, 1), axis=1)) * ss(.016, .010, np.abs(np.abs(p[:, 1]) - .014))) * .9, ss(.024, .004, p[:, 2]) * .3)); L = [m]
    for s in (-1, 1):
        for j in range(6): L.append(ball((.022 + j * .016, s * .026, .008), (.0075, .008, .011), j, hx('#e9dfc6') * (.9 if j % 2 else 1.02), 5, 4, .1, 0))
        if not d: L.append(lock([V(.140, s * .028, .022), V(.165, s * .050, .038), V(.160, s * .058, .068)], [.008, .007, .001], [.008, .006, .001], X_, 5, 0, 5)); L[-1].c = np.tile(hx('#efe6cf'), (len(L[-1].p), 1))
    return join(L)
def vert(c, a, s): f = Field((-.045, -.055, -.03), (.045, .055, .06), .0065); f.ell((0, 0, 0), (.026, .022, .020), .008); f.limb((0, 0, .01), (-.012, 0, .048), .010, .006, .008, .6); [f.limb((0, q * .012, .004), (0, q * .046, .010), .010, .006, .008) for q in (-1, 1)]; return boned(f, 260, s).move(rot(.3 * math.sin(s), .3 * math.cos(s), a), c)
def bones(k):
    L = []
    if k == 0:
        L.append(skull('deer').move(rot(.12, .05, -2.0), (-.16, -.20, .03))); L += [rib(.17, .3, 2.7, .015, i).move(rot(.15 * (i % 2), .12, .25 * i), (.22 + .055 * i, .10 - .05 * i, .022 + .010 * i)) for i in range(4)]; L += [longbone(.30, .017, 4).move(rot(0, .03, .5), (-.05, .24, .022)), longbone(.26, .016, 5, True).move(rot(0, .02, -.9), (.10, -.30, .020)), longbone(.20, .012, 6, n=360).move(rot(0, .04, 2.0), (-.36, .10, .016))]; L += [vert((-.10 + .075 * i, .05 + .012 * i * i, .022), .2 + i * .25, i + 1) for i in range(4)]
    else:
        L.append(skull('boar').move(rot(-.05, .04, -.9), (.18, -.14, .03))); L += [longbone(.36, .021, 7).move(rot(0, .05, .15), (-.14, -.02, .028)), longbone(.33, .019, 8, True).move(rot(0, .10, 1.1), (-.18, .02, .060)), longbone(.24, .015, 9).move(rot(0, .02, -.5), (.06, .26, .020)), longbone(.22, .014, 10, True).move(rot(0, .02, 2.4), (-.34, .22, .018))]; L += [rib(.15, .2, 2.4, .014, 9 + i).move(rot(.1, .15 * i, 2.2 + .5 * i), (-.05 + .12 * i, -.30 + .03 * i, .020)) for i in range(2)]; L += [vert(c, a, i + 9) for i, (c, a) in enumerate([((-.40, -.12, .02), .4), ((-.30, -.24, .02), 1.6), ((.34, .14, .02), 2.7)])]
    s = join(L); s.w[:] = 0; ao(s, .012, .6, 0); return s, far_of(s, 1300)
for i in range(2): add('bones_%d' % (i + 1), lambda: bones(i))
def cavemush(kind):
    """pale mushrooms of the dark: ivory caps with a brown eye on long stems, or shells grown in tiers from a rotten log's end"""
    def make(R, far):
        L = []; S_ = 9 if far else 18; lt, dk = hx('#efe6d3'), hx('#b89a78')
        if kind == 0:
            for i in range(11):
                a = i * 2.4 + R.uniform(-.3, .3); d = .025 + .17 * math.sqrt(i / 11); c = V(math.cos(a) * d, math.sin(a) * d, -.015); s = R.uniform(.62, 1.25) * (1.1 - .3 * i / 11); tl = .28 * d / .19; M = rot(-math.sin(a) * tl, math.cos(a) * tl, 0); h = .13 * s
                L.append(PF.lathe([(.015 * s, 0), (.0105 * s, h * .4), (.0095 * s, h)], S_ // 2 + 2, lambda t: lerp(hx('#b8a78e'), lt, ss(0, .5, t)), c, M)); L.append(PF.lathe([(.009 * s, h - .004), (.030 * s, h - .010 * s), (.052 * s, h - .016 * s), (.056 * s, h - .008 * s), (.046 * s, h + .012 * s), (.026 * s, h + .026 * s), (.002, h + .031 * s)], S_, lambda t: lerp(hx('#c9b69a'), hx('#dccbb0'), t / .3) if t < .3 else lerp(lt, dk, ss(.62, 1, t) * .75), c, M))
        else:
            L.append(ball((0, .03, .03), (.13, .09, .085), 5, hx('#64503f'), 18, 12, .16, 0))
            for i in range(12):
                a = -1.57 + R.uniform(-1.35, 1.35); z = .008 + .092 * (i / 12); s = R.uniform(.75, 1.25) * (1 - .25 * i / 12); r0 = .80 * (1 - ((z - .03) / .10) ** 2) ** .5; c = V(math.cos(a) * r0 * .13, .03 + math.sin(a) * r0 * .09, z); d = V(math.cos(a), math.sin(a), 0); w = np.cross(Z_, d); m = 7 if far else 13; t = np.linspace(-1.75, 1.75, m); rr = .075 * s * (1 + .08 * np.sin(t * 5 + i)); e = c + (d * np.cos(t)[:, None] + w * np.sin(t)[:, None]) * rr[:, None] + d * .020 * s + V(0, 0, 1) * (.018 * s + .006 * np.sin(t * 6 + i))[:, None]; mi = lerp(c, e, .6) + V(0, 0, .010 * s); un = lerp(c, e, .55) - V(0, 0, .012 * s); P = np.concatenate([c[None] + V(0, 0, .010), mi, e, un, c[None] - V(0, 0, .020 * s)]); q = len(P) - 1; f = [x for j in range(m - 1) for x in ((0, 1 + j, 2 + j), (1 + j, 1 + m + j, 2 + m + j), (1 + j, 2 + m + j, 2 + j), (1 + m + j, 1 + 2 * m + j, 2 + 2 * m + j), (1 + m + j, 2 + 2 * m + j, 2 + m + j), (1 + 2 * m + j, q, 2 + 2 * m + j))]; k = Skin(P, f); k.normals()
                if k.n[1:m + 1, 2].mean() < 0: k.f = k.f[:, ::-1]; k.normals()
                k.c = np.concatenate([[dk * .85], np.repeat(lerp(dk, lt, .75)[None], m, 0), np.repeat(lt[None], m, 0) * 1.03, np.repeat(hx('#d8c7aa')[None], m, 0) * np.where(np.arange(m) % 2, .86, 1.0)[:, None], [hx('#a89478')]]); L.append(k)
        s = join(L); s.w[:] = 0; s.c = np.clip(s.c * (.86 + .30 * noise(s.p[:, 0] * 60, s.p[:, 1] * 60, s.p[:, 2] * 25))[:, None], 0, 1); ao(s, .010, .5, 0); return s
    return pair(make, 561 + kind)
for i in range(2): add('caveMush_%d' % (i + 1), cavemush(i))
O.save()
