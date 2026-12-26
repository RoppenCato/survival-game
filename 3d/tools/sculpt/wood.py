"""What people make: boards, logs, split wood, rope, iron, cloth, straw and laid stone, each a real solid with worn edges, grain painted
along it and pale end wood; `ao` lays the soft dark where things meet."""
from out import *
from kit import _G
PL = ['#9a7b59', '#8b6d4e', '#a68763', '#7f6349']; GREY = ['#9c9183', '#8b8072', '#aca192', '#7d7265']; DARK = ['#6b523c', '#5d4733', '#775d45']; END, BARK, IRON, STRAW = '#c9a77c', '#64503f', '#4b4d50', ['#d3b566', '#c2a253', '#dfc67d', '#b08f45']; CH = ['#26211f', '#2b2623', '#221d1b']
def trim(s, keep):
    k = keep(s.p); f = s.f[k[s.f].all(1)]; u, i = np.unique(f, return_inverse=True); r = Skin(s.p[u], i.reshape(-1, 3)); r.c = s.c[u]; return r
def whole(s, least=.04):
    """without the crumbs a torn edge leaves"""
    n = len(s.p); lab = np.arange(n)
    while True:
        m = np.minimum(np.minimum(lab[s.f[:, 0]], lab[s.f[:, 1]]), lab[s.f[:, 2]]); new = lab.copy()
        for i in range(3): np.minimum.at(new, s.f[:, i], m)
        new = new[new]
        if (new == lab).all(): break
        lab = new
    c = np.bincount(lab, minlength=n); return trim(s, lambda p: c[lab] > least * n)
def unit(v): v = np.array(v, float); return v / (np.linalg.norm(v) + 1e-12)
def col(c, R=None): c = c if not isinstance(c, (list, tuple)) else c[R.randint(len(c)) if R is not None else 0]; return hx(c) if isinstance(c, str) else np.array(c, float)
def frame(a, b, up): D = unit(np.array(b, float) - a); S = np.cross(D, np.array(up, float)); S = unit(S) if np.linalg.norm(S) > 1e-6 else unit(np.cross(D, V(.1, 1, .2))); return D, S, np.cross(S, D)
def cap(ring, c, D, cc, dark=.72, rings=((.62, .80), (.3, 1.0)), seed=0):
    """end wood: the ring closed in steps, light and dark by turns, a crack or two"""
    n = len(ring); cen = ring.mean(0); p = [ring]; cl = [np.full(n, dark)]; R = np.random.RandomState(seed); w = R.randint(n)
    for u, k in rings: p.append(cen + (ring - cen) * u); q = np.full(n, k); q[w] *= .55; cl.append(q)
    p.append(cen[None]); cl.append(np.array([.62])); P = np.concatenate(p); f = []
    for i in range(len(rings)):
        for k in range(n): a, b = i * n + k, i * n + (k + 1) % n; f += [(a, b, b + n), (a, b + n, a + n)]
    m = len(rings) * n; f += [(m + k, m + (k + 1) % n, m + n) for k in range(n)]; f = np.array(f); v = np.cross(P[f[0, 1]] - P[f[0, 0]], P[f[0, 2]] - P[f[0, 0]]) @ D
    if v < 0: f = f[:, ::-1]
    s = Skin(P, f); s.c = np.clip(cc[None] * np.concatenate(cl)[:, None], 0, 1); s.n = np.broadcast_to(D, P.shape).copy(); return s
def loft(rings, colr, D0, D1, cc, seed=0, caps=True, rng_=((.62, .85), (.3, 1.0))):
    """rings of points [m, n, 3] skinned, capped at both ends"""
    m, n = rings.shape[:2]; i, k = np.meshgrid(np.arange(m - 1), np.arange(n), indexing='ij'); a, b = (i * n + k).ravel(), (i * n + (k + 1) % n).ravel(); f = np.concatenate([np.stack([a, b, b + n], 1), np.stack([a, b + n, a + n], 1)]); s = Skin.of(rings.reshape(-1, 3), f.tolist()); s.c = np.clip(colr.reshape(-1, 3), 0, 1); s.normals(); return join([s] + ([cap(rings[0], None, -np.array(D0), cc, rings=rng_, seed=seed), cap(rings[-1], None, np.array(D1), cc, rings=rng_, seed=seed + 1)] if caps else []))
_n = [0]
def seed_(s): _n[0] += 1; return _n[0] * 7 + 3 if s is None else s
def board(a, b, w, t, up=(0, 0, 1), c=PL, seed=None, seg=4, rag=.0, bow=0.0, end=END, wear=1.0, dirt=0.0, taper=1.0, crack=1.0):
    seed = seed_(seed); R = np.random.RandomState(seed); a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); D, S, U = frame(a, b, up); e = min(.18 * t, .010) + .0015; hw, ht = w / 2, t / 2; ins = np.sort(R.uniform(-.75, .75, 3)); xs = np.array([-hw, -hw + e, *(ins * (hw - e)), hw - e, hw, hw, hw - e, *(ins[::-1] * (hw - e)), -hw + e, -hw]); ys = np.array([ht - e] + [ht] * 5 + [ht - e, -ht + e] + [-ht] * 5 + [-ht + e]); n = len(xs); ed = np.array([1, .8, 0, 0, 0, .8, 1, 1, .8, 0, 0, 0, .8, 1]); g = 2 + R.randint(3)
    T = np.concatenate([[0, min(.012, .2 * L)], np.linspace(0, L, seg + 1)[1:-1], [L - min(.012, .2 * L), L]]) / L; m = len(T); P = np.zeros((m, n, 3)); C = np.zeros((m, n, 3)); base = col(c, R) * R.uniform(.90, 1.10); jag = R.uniform(-1, 1, (2, n)); st = .5 + .35 * (noise(np.arange(n) * 2.7 + seed, seed * .37) - .5)
    for i, u in enumerate(T):
        x = xs * lerp(1, taper, u) * (.955 if i in (0, m - 1) else 1) + (noise(u * L * 2.2 + seed, 5.5) - .5) * .06 * w; y = ys * (.86 if i in (0, m - 1) else 1) + (noise(u * L * 1.7 + seed, 9.1) - .5) * .12 * t; cr = crack * ss(.42, .62, noise(u * L * 2 + seed * 1.3, 2.2)); y[g] -= t * .20 * cr; off = np.zeros(n)
        if rag and i < 2: off = -jag[0] * rag * (1 if i == 0 else .9)
        if rag and i > m - 3: off = jag[1] * rag * (1 if i == m - 1 else .9)
        P[i] = a + D * (u * L) + D * off[:, None] + S * x[:, None] + U * (y + bow * 4 * u * (1 - u))[:, None]; k = .93 + .14 * noise(np.arange(n) * 1.9 + seed, u * L * 1.4 + seed) + .10 * (noise(u * L * .9 + seed, 3.3) - .5); k = k * (1 + .16 * wear * ed) * (.5 + .5 * st + .25); k[g] *= 1 - .45 * cr; C[i] = base * k[:, None]
    if dirt: C *= (1 - .42 * ss(dirt, 0, P[..., 2]))[..., None]
    s = loft(P, C, D, D, col(end) * .92, seed, rng_=((.5, 1.0),)); s.tag = 'board'; return s
def log(a, b, r, r2=None, c=BARK, seed=None, sides=11, seg=None, bark=.05, end=END, knots=0, moss=0.0, up=(0, 0, 1), bend=0.0, char=False, squeeze=1.0, peel=0.0):
    seed = seed_(seed); R = np.random.RandomState(seed); a, b = np.array(a, float), np.array(b, float); r2 = r if r2 is None else r2; L = np.linalg.norm(b - a); D, S, U = frame(a, b, up); seg = seg or max(3, int(L / (.10 if char else .28))); T = np.concatenate([[0, min(.01, .1 * L) / L], np.linspace(0, 1, seg + 1)[1:-1], [1 - min(.01, .1 * L) / L, 1]]); m = len(T); A = np.arange(sides) / sides * 2 * math.pi; base = col(c, R) * R.uniform(.92, 1.08); P, C = np.zeros((m, sides, 3)), np.zeros((m, sides, 3)); kn = [(R.uniform(.1, .9), R.uniform(0, 6.28)) for _ in range(knots)]
    for i, u in enumerate(T):
        q = noise(np.cos(A) * 2.2 + seed, np.sin(A) * 2.2, u * L * .9) - .5; h = noise(np.cos(A) * 5 + seed, np.sin(A) * 5, u * L * 2.4); rr = lerp(r, r2, u) * (1 + bark * 2 * (h - .5) + .10 * q) * (.94 if i in (0, m - 1) else 1); k = .74 + .5 * h
        if char: ci, ck = i // 2, (np.arange(sides) + (i // 2) % 2) // 2; ce = _G[(ci * 37 + ck * 11 + seed) % 256]; gr = np.where((np.arange(sides) + (i // 2) % 2) % 2, 1.0, .0) * (i % 2); rr = rr * (1 - .10 * ce) * (1 + .05 * gr) * (1 - .10 * noise(u * L * 3 + seed, A * 1.2)); k = (.86 + .26 * ce) * (.78 + .44 * h) * np.where(noise(np.cos(A) * 3 + seed, np.sin(A) * 3, u * L * 9) > .60, .45, 1.0)
        cc = (lerp(base, hx('#2b2623'), .6) if char else base) * k[:, None]
        if char: cc = lerp(cc, hx('#6f6b66'), (ss(.58, .74, noise(np.cos(A) * 1.4 + seed, np.sin(A) * 1.4, u * L * 1.1)) * ss(.35, .7, h) * .45)[:, None]); cc = lerp(cc, hx('#4a3628') * (.8 + .4 * h)[:, None], (ss(.70, .80, noise(np.cos(A) * 1.1 + seed + 7, np.sin(A) * 1.1, u * L * .7)) * .8)[:, None])
        if peel: cc = lerp(cc, col(PL, R) * 1.05, (ss(.52, .60, noise(np.cos(A) * 1.3 + seed + 4, np.sin(A) * 1.3, u * L * .8)) * peel)[:, None])
        for (ku, ka) in kn: d = np.sqrt(((u - ku) * L) ** 2 + (r * np.angle(np.exp(1j * (A - ka)))) ** 2) / (r * .45); rr = rr * (1 + .14 * np.exp(-d * d)); cc = lerp(cc, base * .5, np.exp(-d * d * 1.5)[:, None] * .8)
        W = S * np.cos(A)[:, None] + U * np.sin(A)[:, None] * squeeze
        if moss: cc = lerp(cc, hx('#6d7f33') * (.8 + .5 * h)[:, None], np.clip(ss(.35, .8, W[:, 2] + .6 * (noise(np.cos(A) * 2 + seed + 5, np.sin(A) * 2, u * L * 1.4) - .5)) * moss, 0, 1)[:, None])
        P[i] = a + D * (u * L) + U * bend * 4 * u * (1 - u) + W * rr[:, None]; C[i] = cc
    return loft(P, C, D, D, col('#4a3a2e' if char else end), seed, rng_=((.88, 1.05), (.6, .84), (.3, 1.0)))
def split(a, b, r, ang, spread=1.35, seed=None):
    """a stick of firewood riven from a round: bark on its back, two pale split faces"""
    seed = seed_(seed); R = np.random.RandomState(seed); a, b = np.array(a, float), np.array(b, float); D, S, U = frame(a, b, (0, 0, 1)); t = np.linspace(-spread / 2, spread / 2, 4) + ang; o = -V(math.cos(ang), math.sin(ang), 0) * r * .55; q = [(math.cos(x) * r, math.sin(x) * r) for x in t] + [(math.cos(t[-1]) * r * .5, math.sin(t[-1]) * r * .5), (0.0, 0.0), (math.cos(t[0]) * r * .5, math.sin(t[0]) * r * .5)]; q = np.array(q) + o[:2]; w = np.array([1, 1, 1, 1, 0, 0, 0]); P, C = np.zeros((4, 7, 3)), np.zeros((4, 7, 3)); bk, fc = hx('#6d5846') * R.uniform(.85, 1.15), hx('#c39f73') * R.uniform(.85, 1.08)
    for i, u in enumerate((0, .04, .96, 1)): k = .95 if i in (0, 3) else 1; P[i] = a + (b - a) * u + (S * q[:, :1] + U * q[:, 1:]) * k + D * 0; C[i] = np.where(w[:, None], bk, fc) * (.85 + .3 * R.rand(7))[:, None]
    s = loft(P, C, D, D, hx('#d2b083') * R.uniform(.85, 1.05), seed, rng_=((.6, 1.0),)); return s
def cord(P, r, c='#a98a5c', turns=None, sides=5):
    P = [V(*p) for p in P]; L = sum(np.linalg.norm(P[i + 1] - P[i]) for i in range(len(P) - 1)); seg = max(len(P) * 3, int(L / (r * 3.2))); cc = hx(c) if isinstance(c, str) else c; return tube(P, [r], sides, min(seg, 90), lambda t, a, p: cc * (.70 + .42 * (np.sin(a + t * L / r * .9) > 0))[:, None], cap=True)
def lathe(prof, sides=20, colf=None, c=(0, 0, 0), bump=None, sq=(1, 1)):
    """turned about z: (radius, height) pairs from the bottom up, both skins if the line comes back down inside"""
    prof = np.array(prof, float); A = np.arange(sides) / sides * 2 * math.pi; m = len(prof); P = np.zeros((m, sides, 3))
    for i, (r, z) in enumerate(prof): rr = max(r, 1e-4) * (1 + (bump(A, z) if bump else 0)); P[i] = np.stack([np.cos(A) * rr * sq[0], np.sin(A) * rr * sq[1], np.broadcast_to(z, A.shape)], 1)
    i, k = np.meshgrid(np.arange(m - 1), np.arange(sides), indexing='ij'); a, b = (i * sides + k).ravel(), (i * sides + (k + 1) % sides).ravel(); s = Skin(P.reshape(-1, 3), np.concatenate([np.stack([a, b, b + sides], 1), np.stack([a, b + sides, a + sides], 1)])); s.normals(); AA = np.tile(A, m); q = colf(AA, s.p[:, 2], np.repeat(np.arange(m), sides)) if callable(colf) else col(colf); s.c = np.clip(np.broadcast_to(q, s.p.shape), 0, 1).copy(); s.p = s.p + np.array(c, float); return s
def sheet(P, C, th=.008):
    """cloth: a net of points [m, n, 3] given two sides and a hem"""
    m, n = P.shape[:2]; du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1); N = np.cross(du, dv); bad = np.linalg.norm(N, axis=2) < 1e-7; N[bad] = N[~bad].mean(0); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9; i, k = np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij'); a = (i * n + k).ravel(); f = np.concatenate([np.stack([a, a + n, a + n + 1], 1), np.stack([a, a + n + 1, a + 1], 1)]); s1 = Skin((P + N * th / 2).reshape(-1, 3), f); s2 = Skin((P - N * th / 2).reshape(-1, 3), f[:, ::-1]); C = np.clip(C.reshape(-1, 3), 0, 1)
    for s, sg in ((s1, 1), (s2, -1)): s.c = C * (1 if sg > 0 else .82); s.n = N.reshape(-1, 3) * sg
    e = [(x * n, (x + 1) * n) for x in range(m - 1)] + [(x * n + n - 1, (x + 1) * n + n - 1) for x in range(m - 1)] + [(x, x + 1) for x in range(n - 1)] + [((m - 1) * n + x, (m - 1) * n + x + 1) for x in range(n - 1)]; q = m * n; h = Skin(np.concatenate([s1.p, s2.p]), [t for a, b in e for t in ((a, b, b + q), (a, b + q, a + q), (b, a, b + q), (a, a + q, b + q))]); h.c = np.concatenate([C, C]) * .8; h.n = np.concatenate([s1.n, s2.n]); return join([s1, s2, h])
def cobble(c, r, seed=None, cc='#928b84', sides=9, rows=6, sq=3.2, flat=.0, moss=.0):
    """a stone laid by hand: squarish, worn"""
    seed = seed_(seed); R = np.random.RandomState(seed); s = ball((0, 0, 0), 1, seed, (1, 1, 1), sides, rows, 0); q = s.p; k = (np.abs(q) ** sq).sum(1) ** (-1 / sq); p = q * k[:, None]; p = p * (1 + .30 * (noise(p[:, 0] * 1.3 + seed, p[:, 1] * 1.3, p[:, 2] * 1.3) - .5))[:, None]; b = noise(p[:, 0] * 2 + seed + 3, p[:, 1] * 2, p[:, 2] * 2); s.c = np.clip(col(cc, R) * R.uniform(.80, 1.14) * (.82 + .36 * b)[:, None] * (1 + .10 * np.clip(p[:, 2:3], -1, 1)), 0, 1)
    if moss: s.c = lerp(s.c, hx('#6b7c33') * (.8 + .5 * b)[:, None], np.clip(ss(.3, .9, p[:, 2] + 1.2 * (b - .5)) * moss, 0, 1)[:, None])
    s.p = p * np.broadcast_to(np.array(r, float), 3) @ rot(R.uniform(-.1, .1), R.uniform(-.1, .1), R.uniform(-.25, .25)).T + np.array(c, float); s.normals(); s.w[:] = 0; return s
def straws(P, D, N, L, w=.012, seed=0, cols=STRAW, k=(.75, 1.12)):
    R = np.random.RandomState(seed); n = len(P); c = np.array([hx(x) for x in cols])[R.randint(len(cols), size=n)] * R.uniform(*k, n)[:, None]; s = cards(P, D, N, w * R.uniform(.7, 1.4, n), np.asarray(L) * R.uniform(.7, 1.25, n), c, 0, .15); s.w[:] = 0; b = Skin(s.p.copy(), s.f[:, ::-1].copy()); b.c, b.w, b.n = s.c * .8, s.w, s.n; return join([s, b])
def ao(s, vox=None, k=.62, ground=0.0, tint=(.30, .22, .26)):
    """the soft dark where things meet and where they stand"""
    lo, hi = s.p.min(0), s.p.max(0); vox = vox or float((hi - lo).max()) / 64; lo = lo - vox * 6; n = np.ceil((hi - lo) / vox).astype(int) + 7; G = np.zeros(n, F); a, b, c = (s.p[s.f[:, i]] for i in range(3)); A = np.linalg.norm(np.cross(b - a, c - a), axis=1) / 2; R = np.random.RandomState(1); m = np.minimum(np.ceil(A / vox ** 2 * 2.5).astype(int), 400); i = np.repeat(np.arange(len(A)), m); u, v = R.rand(len(i)), R.rand(len(i)); q = u + v > 1; u, v = np.where(q, 1 - u, u), np.where(q, 1 - v, v); P = a[i] + (b - a)[i] * u[:, None] + (c - a)[i] * v[:, None]; I = ((P - lo) / vox).astype(int); G[I[:, 0], I[:, 1], I[:, 2]] = 1
    if ground is not None: g = int((ground - lo[2]) / vox); G[:, :, :max(0, g)] = 1
    def blur(X, t):
        for _ in range(t):
            for ax in range(3): X = (np.roll(X, 1, ax) + X + np.roll(X, -1, ax)) / 3
        return X
    if s.n is None: s.normals()
    def at(X, p): J = np.clip((p - lo) / vox - .5, 0, np.array(n) - 1.01); j = J.astype(int); f = J - j; o = 0; return sum(X[j[:, 0] + x, j[:, 1] + y, j[:, 2] + z] * (f[:, 0] if x else 1 - f[:, 0]) * (f[:, 1] if y else 1 - f[:, 1]) * (f[:, 2] if z else 1 - f[:, 2]) for x in (0, 1) for y in (0, 1) for z in (0, 1))
    B1 = blur(G, 1); B2 = blur(B1, 4); o = np.clip((at(B1, s.p + s.n * vox * 2.0) - .06) * 1.0 + (at(B2, s.p + s.n * vox * 3.6) - .10) * 1.5, 0, 1); s.c = np.clip(s.c * (1 - k * o[:, None] * (1 - np.array(tint))), 0, 1); return s
def grain(s, amt=.10, f=40): s.c = np.clip(s.c * (1 + amt * (noise(s.p[:, 0] * f, s.p[:, 1] * f, s.p[:, 2] * f) - .5) * 2)[:, None], 0, 1); return s
def disc(c, D, r, seed=0, cc=END, sides=18):
    """sawn end wood: year rings and two or three cracks from the heart"""
    D = unit(D); S = unit(np.cross(D, V(.1, .3, 1))); U = np.cross(D, S); R = np.random.RandomState(seed); rs = np.linspace(1, .12, 9); A = np.arange(sides) / sides * 6.2832; off = V(R.uniform(-.1, .1), R.uniform(-.1, .1), 0); p, k = [], []; ck = R.choice(sides, 3, False)
    for i, q in enumerate(rs): x, y = np.cos(A) * q * r + off[0] * r * (1 - q), np.sin(A) * q * r + off[1] * r * (1 - q); p.append(np.array(c, float) + np.outer(x, S) + np.outer(y, U)); kk = np.full(sides, .84 if i % 2 else 1.04); kk[ck] = np.where(q > np.array([.2, .45, .6]), .42, kk[ck]); k.append(kk)
    p.append(np.array(c, float)[None] + S * off[0] * r + U * off[1] * r); k.append(np.array([.6])); P = np.concatenate(p); f = [t for i in range(8) for j in range(sides) for t in ((i * sides + j, i * sides + (j + 1) % sides, (i + 1) * sides + (j + 1) % sides), (i * sides + j, (i + 1) * sides + (j + 1) % sides, (i + 1) * sides + j))] + [(8 * sides + j, 8 * sides + (j + 1) % sides, 9 * sides) for j in range(sides)]; s = Skin(P, f); s.normals()
    if (s.n @ D).mean() < 0: s.f = s.f[:, ::-1]
    s.n = np.tile(D, (len(P), 1)); s.c = np.clip(hx(cc) * np.concatenate(k)[:, None], 0, 1); return s
