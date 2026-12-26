"""Wood seen close: trunks with the bark of their kind and rings in the end, stumps with roots and the marks of the axe, riven firewood, and
burnt timbers (blue-black, cracked into squares, grey along the cracks, brown where the fire did not reach, broken off in splinters)."""
from wood import *
def cells(u, v, seed=0):
    """broken into cells: how near the crack between two (nought in it), and a number for each cell"""
    u, v = np.broadcast_arrays(np.asarray(u, float), np.asarray(v, float)); iu, iv = np.floor(u), np.floor(v); d1 = np.full(u.shape, 9.0); d2 = d1.copy(); w = d1 * 0
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            cu, cv = iu + a, iv + b; h = np.sin(cu * 127.1 + cv * 311.7 + seed * 7.7) * 43758.5453; h1 = h - np.floor(h); h = np.sin(cu * 269.5 + cv * 183.3 + seed * 3.1) * 28001.837; h2 = h - np.floor(h); d = np.hypot(cu + .5 + (h1 - .5) * .8 - u, cv + .5 + (h2 - .5) * .7 - v)
            n = d < d1; d2 = np.where(n, d1, np.minimum(d2, d)); d1 = np.where(n, d, d1); w = np.where(n, h1, w)
    return d2 - d1, w
def round_(a, b, rad, colf, na=30, nl=24, up=(0, 0, 1), T=None, jag=None, ends=('#caa06c', '#caa06c'), seed=0, cx=None, cut=None):
    """a round of wood from a to b: rad(A, u) its radius and colf(A, u) its colour all over; jag: how far each end is torn out along it"""
    a, b = V(*a), V(*b); D, S, U = frame(a, b, up); L = np.linalg.norm(b - a); T = np.linspace(0, 1, nl + 1) if T is None else np.asarray(T); A = np.arange(na) / na * 2 * math.pi; AA, UU = np.meshgrid(A, T); R = np.broadcast_to(rad(AA, UU), AA.shape); X = UU * L
    if jag is not None: X = X - jag[0](A)[None] * np.clip(1 - UU * 6, 0, 1) + jag[1](A)[None] * np.clip(1 - (1 - UU) * 6, 0, 1)
    P = a + D * X[..., None] + S * (np.cos(AA) * R)[..., None] + U * (np.sin(AA) * R)[..., None]
    if cx is not None: P = P + cx(UU)
    if cut is not None: P = cut(P, UU)
    C = np.clip(colf(AA, UU), 0, 1); m = len(T); i, k = np.meshgrid(np.arange(m - 1), np.arange(na), indexing='ij'); p, q = (i * na + k).ravel(), (i * na + (k + 1) % na).ravel(); s = Skin.of(P.reshape(-1, 3), np.concatenate([np.stack([p, q, q + na], 1), np.stack([p, q + na, p + na], 1)]).tolist()); s.c = C.reshape(-1, 3); s.normals(); out = [s]
    for e, (ring, d) in enumerate(((P[0], -D), (P[-1], D))):
        if ends[e]: out.append(face(ring, d, ends[e], seed + e, deep=.06 if jag is not None else 0))
    return join(out)
def face(ring, D, c, seed=0, deep=0.0, k=9):
    """an end: the rings of its years, wider toward the heart, two cracks out of it, the bark a dark line round it"""
    n = len(ring); cen = ring.mean(0) + (ring[seed % n] - ring.mean(0)) * .12 - np.array(D) * deep; R = np.random.RandomState(seed + 5); A = np.arange(n); ck = R.choice(n, 3, False); p, cc = [], []; q0 = 1.0
    for i, u in enumerate(np.concatenate([[1, .93], np.linspace(.86, .10, k)])):
        p.append(cen + (ring - cen) * u); v = np.full(n, .55 if i == 0 else .80 if i % 2 else 1.06) * (1 + .12 * (noise(np.cos(A / n * 6.283) * 2 + seed, np.sin(A / n * 6.283) * 2, u * 6) - .5)); far = np.array([.2, .45, .62]); v[ck] = np.where(u > far, .46, v[ck]); cc.append(v)
    p.append(cen[None]); cc.append(np.array([.62])); P = np.concatenate(p); m = len(p) - 1; f = [t for i in range(m - 1) for j in range(n) for t in ((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n), (i * n + j, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))] + [((m - 1) * n + j, (m - 1) * n + (j + 1) % n, m * n) for j in range(n)]; f = np.array(f); g = np.cross(P[f[:, 1]] - P[f[:, 0]], P[f[:, 2]] - P[f[:, 0]]).sum(0)
    if g @ np.array(D) < 0: f = f[:, ::-1]
    s = Skin(P, f); s.normals()
    if not deep: s.n = np.tile(np.array(D, float), (len(P), 1))
    s.c = np.clip(hx(c) * np.concatenate(cc)[:, None], 0, 1); return s
# --- bark of each kind: how it swells and how it is coloured, about A and along x (metres), on a round of radius r
def bark(kind, seed=0):
    def pine(A, x, r): e, w = cells(A / 6.2832 * round(6.2832 * r / .055), x / .13 + .4 * noise(np.cos(A) * 3, np.sin(A) * 3, x * 3), seed); k = ss(.02, .26, e); fl = noise(np.cos(A) * 9 + w * 9, np.sin(A) * 9, x * 22); c = lerp(hx('#352a25'), lerp(hx('#7b604f'), hx('#867a6e'), ss(.25, .7, w)[..., None]) * (.78 + .40 * fl)[..., None], k[..., None]); return 1 + .075 * (k - .6) + .02 * (fl - .5), c
    def oak(A, x, r): t = A / 6.2832 * round(6.2832 * r / .058); w = noise(np.cos(A) * 2, np.sin(A) * 2, x * 2.6 + seed); e = np.abs(((t + 1.1 * (noise(np.cos(A) * 4, np.sin(A) * 4, x * 5 + seed) - .5)) % 1) - .5) * 2; k = ss(.14, .52, 1 - e) * (.45 + .55 * ss(.22, .34, noise(np.cos(A) * 5 + 3, np.sin(A) * 5, x * 7))); fl = noise(np.cos(A) * 9, np.sin(A) * 9, x * 26); c = lerp(hx('#2b2420'), lerp(hx('#85745f'), hx('#75715e'), w[..., None]) * (.74 + .46 * fl)[..., None], k[..., None]); return 1 + .10 * (k - .5), c
    def birch(A, x, r): fl = noise(np.cos(A) * 3 + seed, np.sin(A) * 3, x * 14); w = noise(np.cos(A) * 1.6 + 5, np.sin(A) * 1.6, x * 2 + seed); c = lerp(hx('#e4dfd2'), hx('#c3b8a6'), ss(.50, .72, w)[..., None]) * (.88 + .20 * fl)[..., None]; return 1 + .015 * (fl - .5), c
    return {'pine': pine, 'oak': oak, 'birch': birch}[kind]
def marks(a, b, r, n, seed, up=(0, 0, 1), big=3, keep=lambda x, A: True):
    """birch: thin dark lines across it, and black scars where branches were"""
    a, b = V(*a), V(*b); D, S, U = frame(a, b, up); L = np.linalg.norm(b - a); R = np.random.RandomState(seed); out = []; r0 = r(0) if callable(r) else r
    for i in range(n + big):
        x, A = R.uniform(.03, .97) * L, R.uniform(0, 6.283); B = i >= n; w = R.uniform(.045, .085) / r0 if B else R.uniform(.022, .090) / r0; h = R.uniform(.016, .030) if B else R.uniform(.0028, .0062); t = np.linspace(-1, 1, 9 if B else 7); e = np.sqrt(1 - t ** 2) * (1 + .5 * (R.rand(len(t)) - .5)); q = r(x / L) if callable(r) else r
        if not keep(x, A): continue
        P = np.array([[a + D * (x + s * h * k) + (S * math.cos(A + tt * w / 2) + U * math.sin(A + tt * w / 2)) * q * (1.012 if B else 1.010) for tt, k in zip(t, e)] for s in ((-1, -.4, .4, 1) if B else (-1, 1))]); m, k = P.shape[:2]; f = [z for i_ in range(m - 1) for j in range(k - 1) for z in ((i_ * k + j, i_ * k + j + 1, i_ * k + k + j + 1), (i_ * k + j, i_ * k + k + j + 1, i_ * k + k + j))]; s = Skin(P.reshape(-1, 3), f); s.n = np.concatenate([[S * math.cos(A + tt * w / 2) + U * math.sin(A + tt * w / 2) for tt in t] for _ in range(m)]); g = np.cross(s.p[f[4][1]] - s.p[f[4][0]], s.p[f[4][2]] - s.p[f[4][0]])
        if g @ s.n[f[4][0]] < 0: s.f = s.f[:, ::-1]
        s.c = np.tile(hx('#2c2623') * R.uniform(.8, 1.25), (len(s.p), 1)); out.append(s)
    return out
WOOD = {'pine': '#dcb27a', 'birch': '#dcc59c', 'oak': '#c19a6a'}
def trunk(kind, a, b, r, r2, seed, na=42, nl=56):
    if kind == 'oak' and na == 42: na, nl = 76, 32
    f = bark(kind, seed); L = np.linalg.norm(V(*b) - V(*a)); T = np.concatenate([[0, .006], np.linspace(.02, .98, nl), [.994, 1]]); bulge = lambda A, u: 1 + .05 * (noise(np.cos(A) * 1.4 + seed, np.sin(A) * 1.4, u * L * 1.3) - .5); s = [round_(a, b, lambda A, u: lerp(r, r2, u) * bulge(A, u) * f(A, u * L, r)[0] * (1 - .05 * (np.minimum(u, 1 - u) < .003)), lambda A, u: f(A, u * L, r)[1], na, 0, T=T, ends=(WOOD[kind],) * 2, seed=seed)]
    return s + (marks(a, b, lambda u: lerp(r, r2, u) * 1.012, 120, seed + 2, big=5) if kind == 'birch' else [])
def stump(kind, r, h, seed, roots=5):
    """the foot of a tree: roots that run out into the ground, the cut face stepped by the axe, and the torn strip where it broke"""
    f = bark(kind, seed); R = np.random.RandomState(seed); RA = np.arange(roots) / roots * 6.283 + R.uniform(-.35, .35, roots); W, O = R.uniform(.22, .36, roots), R.uniform(.75, 1.25, roots); z0 = -.12; H = h - z0
    def rad(A, u):
        z = z0 + u * H; g = sum(o * np.exp(-(np.angle(np.exp(1j * (A - a))) / w) ** 2) for a, w, o in zip(RA, W, O)); low = np.clip((h * .62 - z) / (h * .62), 0, 1.4); return r * (1 - .10 * ss(0, 1, u) + .16 * low ** 2 + g * (.62 * low ** 2.2 + .07)) * f(A, z, r)[0]
    face_ = lambda x, y: h + .020 * np.sin(x * 9 + 1) + np.where(x > .02, -.03 - .20 * (x - .02), .10 * x) + .012 * np.floor(noise(x * 14 + seed, y * 9) * 4) / 2
    def cut(P, u): q = P.copy(); k = ss(.80, 1, u); q[..., 2] = np.where(u > .8, lerp(P[..., 2], np.minimum(face_(P[..., 0], P[..., 1]), 9), k), P[..., 2]); return q
    T = np.concatenate([np.linspace(0, .94, 24), [.975, 1]]); foot = lambda A, u: lerp(f(A, z0 + u * H, r)[1], bark('oak', seed)(A, z0 + u * H, r)[1], (ss(.72, .40, u + .3 * (noise(np.cos(A) * 4 + seed, np.sin(A) * 4, u * 4) - .5)) * .9)[..., None]) if kind == 'birch' else f(A, z0 + u * H, r)[1]; col_ = lambda A, u: lerp(foot(A, u), hx('#5f6f33') * (.7 + .6 * noise(np.cos(A) * 7, np.sin(A) * 7, u * 9))[..., None], (ss(.52, .70, noise(np.cos(A) * 1.6 + seed, np.sin(A) * 1.6, u * 2) + .25 * (.5 - u)) * (.75 if kind != 'birch' else .5))[..., None]); s = round_((0, 0, z0), (0, 0, h), rad, col_, 60, 0, T=T, cut=cut, ends=(None, None), seed=seed, up=(0, 1, 0)); L = [s]; n = 60; ring = s.p[(len(T) - 1) * n:len(T) * n]
    c = face(ring, (0, 0, 1), WOOD[kind], seed, 0, 11); c.p[:, 2] = np.where(np.arange(len(c.p)) < n, c.p[:, 2], face_(c.p[:, 0], c.p[:, 1])); c.n = None; c.normals(); c.c *= (.86 + .28 * noise(c.p[:, 0] * 60, c.p[:, 1] * 12))[:, None]; L.append(c)
    for i in range(26): y = R.uniform(-.8, .8) * r; x = .02 + R.uniform(-.018, .018); q = R.uniform(.025, .085) * (1.2 - abs(y) / r); L.append(lock([V(x, y, h - .02), V(x + R.uniform(-.006, .006), y, h + q * .6), V(x + R.uniform(-.014, .014), y + R.uniform(-.008, .008), h + q)], [.010, .008, .001], [.006, .005, .001], V(1, 0, 0), 3, 0, 4)); L[-1].c = np.tile(hx('#e2bd86') * R.uniform(.78, 1.08), (len(L[-1].p), 1))
    if kind == 'birch': L += marks((0, 0, .02), (0, 0, h - .03), lambda u: r * (1.10 - .13 * u), 16, seed + 4, (0, 1, 0), 2, keep=lambda x, A: min(abs(np.angle(np.exp(1j * (A - a)))) for a in RA) > .45 or x > h * .5)
    return L
def riven(a, b, r, ang, spread, kind, seed, nl=16):
    """a stick riven from a round: bark on its back, two rough split faces with the grain standing up in them"""
    R = np.random.RandomState(seed); a, b = V(*a), V(*b); D, S, U = frame(a, b, (0, 0, 1)); L = np.linalg.norm(b - a); f = bark(kind, seed); nb, ns = 9, 7; t = ang + np.linspace(-spread / 2, spread / 2, nb); arc = np.stack([np.cos(t), np.sin(t)], 1) * r; o = np.array([math.cos(ang), math.sin(ang)]) * r * .06; e = np.linspace(0, 1, ns + 1)[1:, None]; Q = np.concatenate([arc, arc[-1] * (1 - e) + o * e, (o * (1 - e) + arc[0] * e)[:-1]]); n = len(Q); back = np.arange(n) < nb; mid = np.array([math.cos(ang), math.sin(ang)]) * r * .58; T = np.concatenate([[0, .012], np.linspace(.03, .97, nl), [.988, 1]]); P, C = np.zeros((len(T), n, 3)), np.zeros((len(T), n, 3)); g = R.uniform(0, 1, n); tl = R.uniform(-1, 1, n)
    for i, u in enumerate(T):
        x = u * L; w = .060 * r * (noise(np.arange(n) * 1.1 + seed, x * 7) - .5) * ~back + (g - .5) * r * .030 * ~back; dr = Q - mid; dr = dr / np.linalg.norm(dr, axis=1, keepdims=True); q = Q + dr * w[:, None]; rb, cb = f(np.full(n, 0) + np.concatenate([t, np.zeros(n - nb)]), np.full(n, x), r); q = np.where(back[:, None], Q * rb[:, None], q); q = mid + (q - mid) * (.93 if i in (0, len(T) - 1) else 1); k = .78 + .34 * noise(np.arange(n) * 2.3 + seed, x * 2.5) + .16 * (g - .5); fc = hx(WOOD[kind]) * k[:, None]; fc = lerp(fc, hx('#a06f42'), (ss(.70, .85, noise(np.arange(n) * 1.3 + seed + 9, x * 3.5)) * .55)[:, None]); P[i] = a + D * (x + (tl * .010 if i in (0, len(T) - 1) else 0))[..., None] + S * q[:, :1] + U * q[:, 1:]; C[i] = np.where(back[:, None], cb, fc)
    return loft(P, C, D, D, hx(WOOD[kind]) * .94, seed, rng_=((.80, .70), (.6, 1.02), (.4, .78), (.2, 1.0)))
def burnt(a, b, r, seed, tip=.62, na=26, sq=1.0, brown=.0, heel=.0):
    """a burnt timber. tip: what is left of it at its end; brown: how far from a the fire did not reach; heel: a torn end there too"""
    a, b = V(*a), V(*b); L = np.linalg.norm(b - a); nl = max(10, int(L / .034)); R = np.random.RandomState(seed); g = [R.uniform(0, 1, na) for _ in range(2)]; per_ = round(6.2832 * r / .062)
    def sp(j): h = np.array([np.sin(np.arange(na) * 12.9898 + j * 78 + seed) * 43758.5453]).ravel(); h = h - np.floor(h); s = noise(np.cos(np.arange(na) / na * 6.283) * 1.5 + seed, np.sin(np.arange(na) / na * 6.283) * 1.5, j * 3.0); return h, s
    def tear(j, k):
        h, s = sp(j); d = np.where(np.arange(na) % 2 == 0, .35 + .65 * h, -.25 - .2 * h) * k * (.4 + 1.5 * s); return lambda A: d
    def rad(A, u):
        x = u * L; e, w = cells(A / 6.2832 * per_, x / .060, seed); ch = ss(brown * .9 - .05, brown + .10, u + .10 * (noise(np.cos(A) * 2 + seed, np.sin(A) * 2, 3) - .5)) if brown else 1.0; k = ss(.03, .30, e); t = u ** 1.6; thin = 1 - (1 - tip) * t - .22 * ss(.80, 1.0, u) - (.24 * ss(.14, 0, u) if heel else 0); eaten = .24 * (noise(np.cos(A) * 1.5 + seed, np.sin(A) * 1.5, x * 1.9) - .5) * (.25 + u); return r * np.maximum(.2, thin + eaten + .10 * (k - .7) * ch + .04 * (w - .5) * ch)
    def cl(A, u):
        x = u * L; e, w = cells(A / 6.2832 * per_, x / .060, seed); k = ss(.02, .22, e)[..., None]; fl = noise(np.cos(A) * 7 + seed, np.sin(A) * 7, x * 20); c = lerp(hx('#0f0d0e'), lerp(hx('#2b2a2f'), hx('#383338'), w[..., None]) * (.70 + .55 * fl)[..., None], k); gy = ss(.56, .74, noise(np.cos(A) * 1.7 + seed + 3, np.sin(A) * 1.7, x * 2.2) + .10 * u); edge = ss(.34, .10, e) * ss(.0, .07, e); c = lerp(c, hx('#8f8a86'), np.clip(gy * (.30 + .70 * edge) * .85, 0, 1)[..., None]); q = ss(brown + .06, brown - .16, u + .20 * (noise(np.cos(A) * 2.4 + seed, np.sin(A) * 2.4, x * 3) - .5)) if brown else u * 0; wd = hx('#7a5a40') * (.66 + .50 * noise(np.cos(A) * 6 + 2, np.sin(A) * 6, x * 1.6))[..., None]; sc = np.clip(4 * q * (1 - q), 0, 1); c = lerp(lerp(c, wd, q[..., None]), hx('#3b2417'), (sc * .6)[..., None]); raw = ss(.90, 1.0, u); return lerp(c, hx('#4c3425'), (raw * .55)[..., None])
    s = round_(a, b, lambda A, u: rad(A, u) * (1 if sq == 1 else 1 - (1 - sq) * np.abs(np.sin(A))), cl, na, nl, jag=(tear(0, r * (1.0 if heel else .06)), tear(1, min(r, .11) * 1.5)), ends=('#4a352a' if heel else '#6b4c35', '#3a2a22'), seed=seed); return s
# --- stone laid dry
_CUBE = {}
def cube(n):
    if n in _CUBE: return _CUBE[n]
    t = np.linspace(-1, 1, n + 1); t = np.sign(t) * np.abs(t) ** .72; P, F, at = [], [], {}
    for ax in range(3):
        for sg in (-1, 1):
            g = np.zeros((n + 1, n + 1), int)
            for i, u in enumerate(t):
                for j, v in enumerate(t):
                    q = [0, 0, 0]; q[ax], q[(ax + 1) % 3], q[(ax + 2) % 3] = sg, u, v; k = tuple(np.round(q, 5))
                    if k not in at: at[k] = len(P); P.append(q)
                    g[i, j] = at[k]
            for i in range(n):
                for j in range(n): a, b, c, d = g[i, j], g[i + 1, j], g[i + 1, j + 1], g[i, j + 1]; F += [(a, b, c), (a, c, d)] if sg > 0 else [(a, c, b), (a, d, c)]
    _CUBE[n] = np.array(P, float), np.array(F); return _CUBE[n]
def ashlar(c, r, seed, cc, n=4, moss=0.0, cuts=3, sq=6.0, lump=.12, back=None):
    """a stone as a waller picks it: broad flat faces, its corners knocked off and worn round. back: a way its hidden side looks (left out)"""
    R = np.random.RandomState(seed); p, f = cube(n); p = p * ((np.abs(p) ** sq).sum(1) ** (-1 / sq))[:, None]
    for i in range(cuts): d = unit(R.choice([-1, 1], 3) * R.uniform(.25, 1, 3)); h = (p @ d).max() * R.uniform(.74, .92); p = p - np.maximum(0, p @ d - h)[:, None] * d
    p = p * (1 + lump * (noise(p[:, 0] * 1.2 + seed * .37, p[:, 1] * 1.2, p[:, 2] * 1.2) - .5))[:, None]; s = Skin(p * np.broadcast_to(np.array(r, float), 3) @ rot(R.uniform(-.05, .05), R.uniform(-.05, .05), R.uniform(-.05, .05)).T, f); s.normals(); w = s.p * 9 + seed; b = fbm(w[:, 0], w[:, 1], w[:, 2])
    s.c = col(cc, R) * R.uniform(.80, 1.14) * (.74 + .52 * b)[:, None] * (1 + .13 * s.n[:, 2:3]); s.c = lerp(s.c, hx('#b9b8a2'), (ss(.66, .74, noise(w[:, 0] * .9 + 4, w[:, 1] * .9, w[:, 2] * .9)) * .45)[:, None])
    if moss: s.c = lerp(s.c, hx('#5f6a37') * (.72 + .55 * b)[:, None], np.clip(ss(.45, .62, s.n[:, 2] * .75 + .55 * (noise(w[:, 0] * .35, w[:, 1] * .35, w[:, 2] * .35) - .35)) * moss, 0, 1)[:, None])
    s.c = np.clip(s.c, 0, 1); nn = s.n.copy()
    if back is not None: k = (nn[s.f].mean(1) @ np.array(back, float)) < .45; s.f = s.f[k]
    s.p = s.p + np.array(c, float); s.w[:] = 0; return s
def rubble(x0, x1, z0, z1, seed, big=.115, small=.024, lo=.13):
    """a wall's face broken into stones of many sizes, no course running through"""
    R = np.random.RandomState(seed); out = []
    def cut(a, b, c, d):
        w, h = b - a, d - c; A = w * h
        if A < small or A < big and R.rand() < .42 and w / h < 2.4 and h / w < 1.5: out.append((a, b, c, d)); return
        v = w > h * R.uniform(.85, 1.5); L = w if v else h
        if L < lo * 2: out.append((a, b, c, d)); return
        k = np.clip(R.uniform(.32, .68), lo / L, 1 - lo / L) * L; [cut(*q) for q in (((a, a + k, c, d), (a + k, b, c, d)) if v else ((a, b, c, c + k), (a, b, c + k, d)))]
    cut(x0, x1, z0, z1); return out
def wrap(L, r, k, wd, turns, a0, seed, colf, pitch=1.0): # a strip of cloth wound about z over a lump: r(z) its radius
    n = int(turns * 12); T = np.linspace(0, 1, n + 1); A = a0 + T * turns * 6.283 * pitch; z = lerp(L[0], L[1], T); P = [V(math.cos(a) * r(q), math.sin(a) * r(q), q) for a, q in zip(A, z)]; i = np.arange(n + 1); t = np.gradient(np.array(P), axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); N = np.stack([np.cos(A), np.sin(A), A * 0], 1); B = np.cross(t, N); W = wd * (1 + .3 * (noise(i * .5 + seed, i * 0) - .5)); S = np.stack([np.array(P) + B * (w * W)[:, None] + N * h for w, h in ((-1, .0), (-.6, k), (.6, k), (1, .0))], 1); C = colf(S); m = 4; f = [q for x in range(n) for y in range(m - 1) for q in ((x * m + y, x * m + y + 1, x * m + m + y + 1), (x * m + y, x * m + m + y + 1, x * m + m + y))]; s = Skin(S.reshape(-1, 3), f); g = np.cross(s.p[s.f[0, 1]] - s.p[s.f[0, 0]], s.p[s.f[0, 2]] - s.p[s.f[0, 0]])
    if g @ N[0] < 0: s.f = s.f[:, ::-1]
    s.normals(); s.c = np.clip(C.reshape(-1, 3), 0, 1); return s
