"""What the things of chapter 1's village and its ship are made with (2026-12-27), on top of the kit: the helpers of gear.py and build.py as they
stand, marks that lie on a surface (runes, knife cuts, stains), cloth patterns cut as shapes, furs, sacks, carved faces, and a far mesh for all."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from logs import *
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
from mathutils.geometry import tessellate_polygon
ARG = sys.argv[sys.argv.index('--') + 1:]; STEM = os.path.abspath(ARG[0]); NAMES = set(ARG[1].split(',')) if len(ARG) > 1 and ARG[1] else None
def _head(f, a, b):      # the helpers of another script, without the things it makes
    s = open(os.path.join(HERE, f), encoding='utf8').read().replace('\r\n', '\n'); return s[s.index(a):s.index(b)]
exec(_head('gear.py', 'def clipz', '# --- the furniture').replace('def want', 'def _want')); exec(_head('build.py', 'PINE =', '# ---- walls').replace('def want', 'def _want').replace('def out(', 'def _out('))
IR = '#3f4144'; X_, Y_, Z_ = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1); RED, BONE, OCHRE, BLUE, GREEN, TAR = '#96392c', '#d8ccb0', '#c08a35', '#4c6478', '#5f6f45', '#3a2d25'; WOOL = '#cdbf9f'
def parts(s):
    """which corners hang together"""
    n = len(s.p); lab = np.arange(n)
    while True:
        m = np.minimum(np.minimum(lab[s.f[:, 0]], lab[s.f[:, 1]]), lab[s.f[:, 2]]); new = lab.copy()
        for i in range(3): np.minimum.at(new, s.f[:, i], m)
        new = new[new]
        if (new == lab).all(): return np.unique(lab, return_inverse=True)[1]
        lab = new
def sub(s, keep): k = keep[s.f].all(1); u, i = np.unique(s.f[k], return_inverse=True); r = Skin(s.p[u], i.reshape(-1, 3)); r.c, r.w, r.n = s.c[u], s.w[u], s.n[u]; return r
def distant(s, tris, small=.030, thin_=4):
    """the same thing from afar: leaves and straws a quarter as many and wider, small bits left out, the rest thinned, its paint kept"""
    lab = parts(s); nl = lab.max() + 1; lo, hi = np.full((nl, 3), 9e9), np.full((nl, 3), -9e9); np.minimum.at(lo, lab, s.p); np.maximum.at(hi, lab, s.p); size = np.linalg.norm(hi - lo, axis=1); nf = np.bincount(lab[s.f[:, 0]], minlength=nl); D = np.linalg.norm(s.p.max(0) - s.p.min(0)); leaf = nf <= thin_; keep = ~leaf & (size > small * D) if (~leaf).any() else ~leaf; L = []
    if leaf.sum() > 60: k = leaf & (np.arange(nl) * 7919 % 100 < 26); q = sub(s, k[lab]); lq = parts(q); m = np.bincount(lq); cen = np.stack([np.bincount(lq, q.p[:, i]) / m for i in range(3)], 1); q.p = cen[lq] + (q.p - cen[lq]) * 1.75; L.append(q); tris = max(300, tris - len(q.f))
    elif leaf.any(): L.append(sub(s, leaf[lab]))
    if keep.any():
        b = sub(s, keep[lab]); me = b.thin(tris) if len(b.f) > tris else b
        if me is not b:
            me.normals(); T = KDTree(len(b.p)); [T.insert(p, i) for i, p in enumerate(b.p)]; T.balance(); ix = np.zeros(len(me.p), int)
            for i, (p, n) in enumerate(zip(me.p, me.n)): c = T.find_n(p, 5); e = [j for _, j, d in c if d <= c[0][2] + .004 * D] or [c[0][1]]; ix[i] = max(e, key=lambda j: b.n[j] @ n)
            me.c, me.w = b.c[ix], b.w[ix]; me.n = b.n[ix] + me.n * .6; me.n /= np.linalg.norm(me.n, axis=1, keepdims=True) + 1e-9
        L.append(me)
    return join(L)
class Set(Out):
    """a set that keeps what was made before when only some of it is made again"""
    def __init__(s, stem):
        super().__init__(stem); s.old = {}
        if NAMES is not None or os.environ.get('KEEP'):
            if os.path.exists(stem + '.json'): J = json.load(open(stem + '.json')); B = open(stem + '.bin', 'rb').read(); s.old = {k: (v, [(B[l['vo']:l['vo'] + l['v'] * 16], B[l['io']:l['io'] + l['t'] * 12]) for l in v['lods']]) for k, v in J.items()}
    def save(s):
        for k, (v, bl) in s.old.items():
            if k in s.o: continue
            for l, (a, b) in zip(v['lods'], bl): l['vo'] = len(s.b); s.b += a; l['io'] = len(s.b); s.b += b
            s.o[k] = v
        super().save()
O = Set(STEM)
def want(*n): return NAMES is None or any(k in NAMES for k in n)
INKS = {}
def ink(s, c): s.w[:] = -1 - INKS.setdefault(str(c), len(INKS)); return s          # what is laid on a surface: thinned by itself, colour by colour, so no paint runs from one to the other
def add(name, L, vox=None, k=.62, ground=0.0, far=None, sway=False, share=.17, shadow=True):
    if not want(name): return
    s = join(L) if isinstance(L, list) else L
    if s.n is None: s.normals()
    tag = np.where(s.w < 0, s.w, 0).round(); s.w = np.maximum(s.w, 0)
    if not sway: s.w[:] = 0
    if shadow: ao(s, vox, k, ground)
    if isinstance(far, list):          # a far one made by hand
        q = join(far); q.normals() if q.n is None else 0
        if not sway: q.w[:] = 0
        if shadow: ao(q, vox, k, ground)
        O.add(name, s, q); return
    if (tag < 0).any():
        G = [(g, sub(s, tag == g)) for g in np.unique(tag)]; O.add(name, s, join([distant(q, max(200, int(len(q.f) * share))) if g == 0 else distant(q, max(24, int(len(q.f) * max(.5, share))), 0, 0) for g, q in G])); return
    O.add(name, s, distant(s, far or max(260, int(len(s.f) * share))))
# --- marks on a surface
class Surf:
    def __init__(s, *L): q = join(list(L)); s.t = BVHTree.FromPolygons(q.p.tolist(), q.f.tolist()); s.s = q
    def on(s, P, d, lift=.0022, far=2.0):
        """points sent along d until they meet the thing: where, and which way its skin faces"""
        d = unit(d); out, N = [], []
        for p in np.atleast_2d(P):
            h, n, _, _ = s.t.ray_cast(Vector(p), Vector(d), far)
            if h is None: h, n, _, _ = s.t.find_nearest(Vector(p))
            n = np.array(n); n = -n if n @ d > 0 else n; out.append(np.array(h) + n * lift); N.append(n)
        return np.array(out), np.array(N)
def mark(sf, P, w, c, d, lift=.0022, step=.022, taper=(.35, .35), vary=.12, seed=0):
    """a stroke laid on a thing along the points P, looked at along d"""
    P = np.array(P, float); seg = [0] + list(np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))); n = max(2, int(math.ceil(seg[-1] / step)) + 1); T = np.linspace(0, seg[-1], n); Q = np.stack([np.interp(T, seg, P[:, i]) for i in range(3)], 1); d = unit(d); D = np.gradient(Q, axis=0); S = np.cross(D, d); S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-9; u = T / (seg[-1] + 1e-9); W = w * .5 * np.minimum(1, np.minimum(taper[0] + u * 5, taper[1] + (1 - u) * 5)) * (1 + vary * 2 * (noise(T * 60 + seed, seed * 3.1) - .5)); a, na = sf.on(Q - S * W[:, None], d, lift); b, nb = sf.on(Q + S * W[:, None], d, lift); p = np.stack([a, b], 1).reshape(-1, 3); N = np.stack([na, nb], 1).reshape(-1, 3); f = np.array([t for i in range(n - 1) for t in ((2 * i, 2 * i + 1, 2 * i + 3), (2 * i, 2 * i + 3, 2 * i + 2))]); s = Skin(p, f); g = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]]); bad = (g * N[f[:, 0]]).sum(1) < 0; f[bad] = f[bad][:, ::-1]; s.f = f; s.n = N; s.c = np.tile(hx(c) if isinstance(c, str) else c, (len(p), 1)); return ink(s, c)
def cutline(sf, P, w, d, dark='#2a2320', edge=None, **q): return ([mark(sf, P, w * 1.7, edge, d, .0016, **q)] if edge is not None else []) + [mark(sf, P, w, dark, d, .0028, **q)]
RUNE = {'f': [((0, 0), (0, 1)), ((0, .5), (.42, .98)), ((0, .24), (.42, .72))], 'u': [((0, 0), (0, 1)), ((0, 1), (.38, .62), (.38, 0))], 'th': [((0, 0), (0, 1)), ((0, .80), (.36, .52), (0, .24))], 'a': [((0, 0), (0, 1)), ((-.28, .38), (.28, .62))], 'r': [((0, 0), (0, 1)), ((0, 1), (.36, .76), (0, .5), (.36, 0))], 'k': [((0, 0), (0, 1)), ((0, .45), (.38, .95))], 'h': [((0, 0), (0, 1)), ((-.30, .72), (.30, .30)), ((-.30, .30), (.30, .72))], 'n': [((0, 0), (0, 1)), ((-.28, .62), (.28, .38))], 'i': [((0, 0), (0, 1))], 's': [((-.18, 1), (-.18, .46), (.18, .62), (.18, 0))], 't': [((0, 0), (0, 1)), ((-.34, .70), (0, 1), (.34, .70))], 'b': [((0, 0), (0, 1)), ((0, 1), (.32, .76), (0, .52)), ((0, .50), (.32, .26), (0, 0))], 'm': [((0, 0), (0, 1)), ((-.34, 1), (0, .62), (.34, 1))], 'l': [((0, 0), (0, 1)), ((0, 1), (.34, .68))], 'o': [((0, 0), (0, 1)), ((-.28, .76), (.28, .60)), ((-.28, .46), (.28, .30))], ':': [((0, .28), (0, .34)), ((0, .66), (0, .72))]}
# --- shapes cut out and laid on cloth or wood: poly in (u, v), at(u, v) -> point, normal
def patch(poly, at, c, cell=.05, tone=.10, seed=0):
    Q = [tuple(p) for p in poly]; T = [[Q[i] for i in t] for t in tessellate_polygon([[Vector((x, y, 0)) for x, y in Q]])]; out = []
    while T:
        t = T.pop(); e = [math.hypot(t[i][0] - t[(i + 1) % 3][0], t[i][1] - t[(i + 1) % 3][1]) for i in range(3)]; j = int(np.argmax(e))
        if e[j] > cell: a, b, c_ = t[j], t[(j + 1) % 3], t[(j + 2) % 3]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); T += [[a, m, c_], [m, b, c_]]
        else: out.append(t)
    U, f = np.unique(np.round(np.array(out).reshape(-1, 2), 6), axis=0, return_inverse=True); f = np.asarray(f).reshape(-1, 3).copy(); P, N = at(U[:, 0], U[:, 1]); g = np.cross(P[f[:, 1]] - P[f[:, 0]], P[f[:, 2]] - P[f[:, 0]]); bad = (g * N[f[:, 0]]).sum(1) < 0; f[bad] = f[bad][:, ::-1]; s = Skin(P, f); s.n = N.copy(); cc = hx(c) if isinstance(c, str) else c; s.c = np.clip(cc * (1 - tone / 2 + tone * noise(U[:, 0] * 23 + seed, U[:, 1] * 23) + .10 * (noise(U[:, 0] * 90, U[:, 1] * 260) - .5))[:, None], 0, 1); return ink(s, c)
def strokepoly(P, w):
    """an open line given a width, as an outline in the plane"""
    P = np.array(P, float); D = np.gradient(P, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True) + 1e-9; S = np.stack([-D[:, 1], D[:, 0]], 1); W = (np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(w)), w) if isinstance(w, (list, tuple)) else np.full(len(P), w))[:, None] / 2; return np.concatenate([P + S * W, (P - S * W)[::-1]])
def surface(f, m, n, eps=.004):
    """f(u, v) -> points; gives the net and at(u, v) with its normals"""
    def at(u, v, lift=.003): u, v = np.asarray(u, float), np.asarray(v, float); p = f(u, v); a, b = f(u + eps, v) - f(u - eps, v), f(u, v + eps) - f(u, v - eps); N = np.cross(a, b); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-12; return p + N * lift, N
    return at
# --- stuff
def strip(P, w, h, up, c, seg, seed=0, sides=5, amp=.44): k = lock(P, w if isinstance(w, (list, tuple)) else [w] * 2, h if isinstance(h, (list, tuple)) else [h] * 2, up, seg, 0, sides); k.c = np.clip((hx(c) if isinstance(c, str) else c) * (1 - amp / 2 + amp * noise(k.p[:, 0] * 9 + seed, k.p[:, 1] * 9, k.p[:, 2] * 12))[:, None], 0, 1); k.normals(); return k
def fleece(P, cf, tufts, ln, along, seed=0, th=.02, wid=.02, lift=.006, out_=.25, face=None):
    """a pelt: the net P [m, n, 3] with wool or hair lying one way over it and out over its edge. cf(u, v) its colour, along(u, v) the way of the hair in the net's own (u, v)"""
    m, n = P.shape[:2]; u, v = np.meshgrid(np.linspace(0, 1, m), np.linspace(0, 1, n), indexing='ij'); C = cf(u, v); li = float(C.mean()); li = float(np.clip((li - .16) / .25, 0, 1)); base = sheet(P, C * (.8 + .16 * li), th); R = np.random.RandomState(seed); a, b = R.rand(tufts), R.rand(tufts); e = R.rand(tufts) < .22; q = R.randint(0, 4, tufts); a = np.where(e & (q == 0), .01, np.where(e & (q == 1), .99, a)); b = np.where(e & (q == 2), .01, np.where(e & (q == 3), .99, b))
    x, y = a * (m - 1), b * (n - 1); i, j = np.minimum(x.astype(int), m - 2), np.minimum(y.astype(int), n - 2); fx, fy = (x - i)[:, None], (y - j)[:, None]; p = P[i, j] * (1 - fx) * (1 - fy) + P[i + 1, j] * fx * (1 - fy) + P[i, j + 1] * (1 - fx) * fy + P[i + 1, j + 1] * fx * fy; du, dv = P[i + 1, j] - P[i, j], P[i, j + 1] - P[i, j]; du /= np.linalg.norm(du, axis=1, keepdims=True) + 1e-9; dv /= np.linalg.norm(dv, axis=1, keepdims=True) + 1e-9; N = np.cross(du, dv); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    if N[:, 2].mean() < 0 and abs(N[:, 2].mean()) > .2: N = -N
    if face is not None: N = N * np.where((N * V(*face)).sum(1) < 0, -1, 1)[:, None]
    A = along(a, b); D = du * A[0][:, None] + dv * A[1][:, None]; ed = np.where((e & (q == 0))[:, None], -du, np.where((e & (q == 1))[:, None], du, np.where((e & (q == 2))[:, None], -dv, np.where((e & (q == 3))[:, None], dv, 0)))); D = D * np.where(e, .35, 1)[:, None] + ed + N * out_ * np.where(e, .1, 1)[:, None] + R.normal(0, .18, (tufts, 3)); c = cf(a, b) * R.uniform(.78 + .10 * li, 1.22 - .14 * li, tufts)[:, None]; k = cards(p + N * lift, D, N, wid * R.uniform(.7, 1.4, tufts), ln * R.uniform(.6, 1.3, tufts), np.clip(c, 0, 1), 0, .2, 1.12 - .08 * li); bk = Skin(k.p.copy(), k.f[:, ::-1].copy()); bk.c, bk.w, bk.n = k.c * .8, k.w, k.n; ek = np.repeat(e, 4); bk = sub(bk, ek); return join([base, k, bk])
def sack(c, r, h, seed, cc='#b5a27e', tied=True, lean=(0, 0), fat=1.0, tris=900, mouth=None):
    """a full sack that has sat down: broad at its foot, folds drawn up to the neck. mouth: a colour, and it stands open with that in it"""
    R = np.random.RandomState(seed); c = V(*c); top = c + V(lean[0], lean[1], h); vx = max(.010, r / 18); f = Field(c - V(r * 1.5, r * 1.5, .06), c + V(r * 1.5 + abs(lean[0]), r * 1.5 + abs(lean[1]), h + .20), vx); mid = c + V(lean[0] * .4, lean[1] * .4, h * .40); f.ell(mid, (r * 1.02 * fat, r * .96, h * .52)); f.ell(c + V(0, 0, h * .20), (r * 1.06 * fat, r, h * .26), r * .35); f.limb(mid + V(0, 0, h * .25), top, r * .62, r * .30, r * .3)
    if tied: f.limb(top - V(0, 0, .01), top + V(0, 0, .09), r * .20, r * .40, .015)
    f.halve(2, c[2] + .004, 1); fold = lambda X, Y, Z: ss(c[2] + h * .35, c[2] + h * .95, Z) * .016 * np.sin(np.arctan2(Y - c[1] - lean[1] * .7, X - c[0] - lean[0] * .7) * 9 + 3 * noise(X * 5 + seed, Y * 5, Z * 3)) + .022 * (noise(X * 5 + seed, Y * 5, Z * 7) - .5); f.push(fold)
    if mouth: f.d = np.maximum(f.d, f.ax[2][None, None, :] - (c[2] + h * .93)).astype(F); f.ell(top + V(0, 0, .0), (r * .30, r * .30, h * .12), 0, cut=True)
    s = f.mesh(tris); s.normals(); w = noise(s.p[:, 0] * 14 + seed, s.p[:, 1] * 14, s.p[:, 2] * 30); q = np.clip(-fold(s.p[:, 0], s.p[:, 1], s.p[:, 2]) * 30, 0, 1); s.c = np.clip(hx(cc) * R.uniform(.9, 1.08) * (.84 + .28 * w)[:, None] * (1 - .34 * q)[:, None] * (1 - .22 * ss(c[2] + .10, c[2], s.p[:, 2]))[:, None], 0, 1); s.shade(f, .05); L = [s]
    if tied: L.append(cord([top + V(math.cos(a) * r * .27, math.sin(a) * r * .27, .0 + .004 * math.sin(a * 2)) for a in np.linspace(0, 12.4, 24)], .008, '#7d6542')); L.append(cord([top + V(r * .27, 0, 0), top + V(r * .38, .02, -.04), top + V(r * .46, .03, -.12)], .007, '#7d6542'))
    if mouth: g = ball(top - V(0, 0, h * .06), (r * .36, r * .36, h * .09), seed, hx(mouth), 12, 6, .1, 0); L.append(g)
    return L
def ring(c, r, th, c_='#3f4144', D=(0, 0, 1), sides=6, n=18): D = unit(D); S = unit(np.cross(D, V(.13, .3, .9))); U = np.cross(D, S); return tube([V(*c) + (S * math.cos(a) + U * math.sin(a)) * r for a in np.linspace(0, 6.2832, n + 1)], [th], sides, n, hx(c_))
def basket(c, r, h, cc=HAZEL, r0=.75, rows=9, n=22, seed=0, handle=False):
    """woven of withies: stakes with rods going in and out"""
    c = V(*c); R = np.random.RandomState(seed); L = []; rr = lambda t: r * lerp(r0, 1, t ** .7); A = np.arange(n) / n * 6.2832; L.append(lathe([(.001, .008), (rr(0) * .97, .006), (rr(.5) * .93, h * .5), (rr(1) * .95, h * .98), (rr(1) * .90, h * .98), (rr(.5) * .88, h * .5), (rr(0) * .9, .03), (.001, .03)], n, lambda A_, z, i: hx('#4d3a28') * (.8 + .3 * noise(A_ * 5, z * 20))[:, None], c))
    for j in range(rows): t = (j + .5) / rows; P = [c + V(math.cos(a) * (rr(t) + (.008 if (i + j) % 2 else -.004)), math.sin(a) * (rr(t) + (.008 if (i + j) % 2 else -.004)), t * h) for i, a in enumerate(np.append(A, A[:1] + 6.2832))]; L.append(tube(P, [h / rows * .52], 5, n * 2, hx(cc[R.randint(len(cc))]) * R.uniform(.92, 1.25)))
    L.append(cord([c + V(math.cos(a) * rr(1), math.sin(a) * rr(1), h + .004) for a in np.linspace(0, 6.2832, 26)], .014, '#9a7c52'))
    if handle: L.append(cord([c + V(math.cos(a) * r, 0, h + math.sin(a) * r * .95) for a in np.linspace(0, math.pi, 12)], .012, '#8a6d48'))
    return L
def bowl(c, r, h=.45, cc='#8a6844', inside=None, sides=18): L = [pot(c, r, [(.01, 0), (.45, 0), (.82, h * .5), (1, h), (.93, h), (.7, h * .48), (.01, h * .28)], cc)]; return L + ([lathe([(r * .86, h * .80 * r), (.001, h * .86 * r)], 14, inside, c)] if inside else [])
def horn(p, d, up, L_=.34, r=.036, seed=0, open_='#5a2f24'):
    """a drinking horn: a cow's, pale with a dark tip, a rim of bronze"""
    p, d, up = V(*p), unit(d), unit(up); P = [p + d * (L_ * t) + up * (.42 * L_ * t * t) for t in np.linspace(0, 1, 7)]; s = tube(P, [r, r * .92, r * .78, r * .6, r * .4, r * .2, r * .05], 10, 14, lambda t, a, q: lerp(hx('#d9c69c'), hx('#3d2f26'), ss(.45, .95, t + .10 * (noise(np.cos(a) * 2 + seed, t * 6) - .5))[:, None]) * (.82 + .3 * noise(np.cos(a) * 4, np.sin(a) * 4, t * 9))[:, None], cap=False); m = lathe([(r * .9, -.002), (.001, -.004)], 12, open_); T = np.stack([unit(np.cross(up, d)), unit(np.cross(d, np.cross(up, d))), -d], 1); m.move(T, p); m.normals(); return [s, m, ring(p, r * 1.03, .0045, '#a9803d', d, 5, 14)]
def loaf(c, r, seed, cc='#b98a4e', cross=True):
    b = ball((0, 0, 0), (r, r * .92, r * .42), seed, hx(cc), 16, 9, .08, 0); g = noise(b.p[:, 0] * 40, b.p[:, 1] * 40, seed); b.c = np.clip(lerp(hx('#8a5a2c'), hx('#d6aa68'), g[:, None]) * (.86 + .2 * ss(-.2, .8, b.n[:, 2]))[:, None], 0, 1); b.p[:, 2] = np.maximum(b.p[:, 2], -r * .2); b.p[:, 2] += r * .2; b.p += V(*c); b.normals(); sf = Surf(b); c = V(*c) + V(0, 0, .3); a = seed * 1.3
    return [b] + ([mark(sf, [c + V(math.cos(a + k) * -r * .6, math.sin(a + k) * -r * .6, 0), c + V(math.cos(a + k) * r * .6, math.sin(a + k) * r * .6, 0)], r * .09, '#e4c58c', -Z_, .002, r * .2) for k in (0, 1.57)] if cross else [])
def bones(p, d, L_, r=.012, c='#d6cbb0'): p, d = V(*p), unit(d); q = p + d * L_; S = unit(np.cross(d, V(.1, .2, 1))); return [tube([p, (p + q) / 2, q], [r * 1.3, r, r * 1.3], 6, 6, hx(c))] + [ball(e + S * k * r, r * 1.35, 3, hx(c), 6, 4, .1, 0) for e in (p, q) for k in (-1, 1)]
def plant(c, R, leaves, ln, wid, cols, up=.6, droop=0.0, n0=0):
    """a rosette of leaves"""
    A = np.arange(leaves) * 2.4 + R.uniform(0, 6); e = R.uniform(.6, 1.2, leaves) * up; D = np.stack([np.cos(A), np.sin(A), e], 1); N = np.stack([-np.cos(A) * e, -np.sin(A) * e, np.ones(leaves)], 1); cc = np.array([hx(cols[R.randint(len(cols))]) for _ in A]) * R.uniform(.8, 1.15, leaves)[:, None]; k = cards(np.tile(V(*c), (leaves, 1)), D, N, wid, ln * R.uniform(.7, 1.15, leaves), cc, .5, .25, 1.15); b = Skin(k.p.copy(), k.f[:, ::-1].copy()); b.c, b.w, b.n = k.c * .85, k.w, k.n; return join([k, b])
# --- heads cut in wood
def godface(f, c, s=1.0, cap_=True):
    """a stern old face in the front of a post at c, looking toward -y: brow, long nose, hooded eyes, moustache, a beard that runs into the post"""
    c = V(*c); q = lambda x, y, z: c + V(x, y, z) * s; f.ell(q(0, .035, -.01), V(.130, .135, .19) * s, .05 * s)
    for k in (-1, 1):
        f.limb(q(k * .016, -.108, .052), q(k * .116, -.056, .084), .030 * s, .022 * s, .016 * s); f.ell(q(k * .058, -.112, .022), V(.040, .034, .023) * s, .008 * s, cut=True); f.ell(q(k * .058, -.066, .020), V(.030, .026, .0165) * s, .003 * s); f.limb(q(k * .026, -.092, -.004), q(k * .096, -.066, -.004), .010 * s, .008 * s, .008 * s); f.ell(q(k * .080, -.052, -.046), V(.034, .034, .030) * s, .03 * s)
        f.chain([q(k * .010, -.138, -.066), q(k * .060, -.128, -.086), q(k * .104, -.094, -.124), q(k * .118, -.074, -.176)], [.020 * s, .021 * s, .016 * s, .005 * s], .010 * s)
    f.chain([q(0, -.092, .060), q(0, -.110, .004), q(0, -.128, -.036)], [.022 * s, .026 * s, .033 * s], .014 * s); f.chain([q(0, -.070, .05), q(0, -.080, -.05)], [.03 * s, .034 * s], .01 * s); f.ell(q(0, -.128, -.106), V(.040, .030, .008) * s, .004 * s, cut=True); f.limb(q(-.026, -.112, -.122), q(.026, -.112, -.122), .013 * s, .013 * s, .008 * s)
    f.chain([q(0, -.070, -.14), q(0, -.074, -.24), q(0, -.060, -.38)], [.078 * s, .066 * s, .018 * s], .03 * s); f.push(lambda X, Y, Z: -.0065 * s * np.clip(np.sin((X - c[0]) / s * 230 * (1 + .9 * np.clip(-(Z - c[2]) / s - .13, 0, .3))), 0, 1) * ss(-.125, -.150, (Z - c[2]) / s) * ss(-.42, -.30, (Z - c[2]) / s) * (Y < c[1]), q(-.13, -.2, -.42), q(.13, 0, -.10))
    if cap_: f.chain([q(0, .035, .125), q(0, .035, .19), q(0, .035, .27), q(0, .035, .36)], [.112 * s, .104 * s, .066 * s, .010 * s], .02 * s); f.box(q(0, .035, .120), V(.138, .140, .022) * s, None, .012 * s, .01 * s)
def beasthead(f, H, s=1.0, D=(0, -1, 0), up=(0, 0, 1), mouth=.9):
    """the head of the beast carved on posts and stems, its throat at H, its muzzle along D: round eyes under a ridge, open jaws, curled lips"""
    H, D, U = V(*H), unit(D), unit(up); U = unit(U - D * (U @ D)); S = np.cross(D, U); q = lambda x, y, z: H + (S * x + D * y + U * z) * s
    f.ell(q(0, .02, .05), V(.13, .13, .13) * s, .06 * s); f.chain([q(0, .08, .075), q(0, .24, .085), q(0, .36, .055), q(0, .42, .085)], [.100 * s, .072 * s, .058 * s, .034 * s], .05 * s); f.chain([q(0, .40, .080)] + [q(0, .375 + math.cos(a) * (.075 - .010 * a), .150 + math.sin(a) * (.075 - .010 * a)) for a in np.linspace(-.7, 4.6, 10)], list(np.linspace(.040, .013, 11) * s), .02 * s); f.chain([q(0, .05, -.045), q(0, .22, -.105 * mouth - .02), q(0, .34, -.105 * mouth - .01), q(0, .385, -.075 * mouth)], [.070 * s, .045 * s, .036 * s, .018 * s], .035 * s)
    for k in (-1, 1):
        f.ell(q(k * .082, .115, .112), V(1, 1, 1) * .050 * s, .02 * s); f.ell(q(k * .122, .125, .114), V(1, 1, 1) * .036 * s, .004 * s, cut=True); f.chain([q(k * .046, .215, .128), q(k * .100, .150, .142), q(k * .124, .060, .176), q(k * .110, -.03, .190)], [.016 * s, .027 * s, .026 * s, .014 * s], .010 * s); f.limb(q(k * .100, .175, .086), q(k * .118, .080, .078), .012 * s, .010 * s, .010 * s); f.chain([q(k * .095, .02, .13), q(k * .150, -.06, .165), q(k * .175, -.15, .150)], [.036 * s, .026 * s, .008 * s], .02 * s); f.ell(q(k * .030, .405, .098), V(1, 1, 1) * .012 * s, .004 * s, cut=True); f.chain([q(k * .058, .30, .02), q(k * .064, .20, .012), q(k * .060, .12, -.012)], [.013 * s, .015 * s, .012 * s], .008 * s)
    return q
def teeth(q, s, n=5, mouth=.9):
    L = []
    for k in (-1, 1):
        for i in range(n):
            y = .20 + .17 * i / (n - 1); big = 1.7 if i == n - 2 else 1
            for sg, z in ((-1, .020), (1, -.078 * mouth)): t = lock([q(k * .043, y, z - sg * .012), q(k * .044, y, z + sg * .014 * big), q(k * .043, y + .004, z + sg * .034 * big)], [.0095 * s, .007 * s, .0012 * s], [.0095 * s, .007 * s, .0012 * s], (1, .2, 0), 3, 0, 5); t.c = np.tile(hx('#ded2b2'), (len(t.p), 1)); L.append(t)
        e = q(k * .096, .121, .110); o = unit(q(k * .15, .15, .108) - e); L += [ball(e, .031 * s, 3, hx('#a87a2f'), 12, 8, 0, 0), lock([e + o * .0305 * s + (q(0, 0, 1) - q(0, 0, 0)) * z for z in (-.020, 0, .020)], [.001 * s, .008 * s, .001 * s], [.004 * s] * 2, o, 5, 0, 4).paint(hx('#120d0a')), ring(e + o * .006 * s, .035 * s, .0050 * s, '#4d3322', o, 5, 16)]
    return L
def redmouth(s, q, k=1.0, mouth=.9):
    """the inside of its jaws reddened"""
    o = q(0, 0, 0); D = (q(0, 1, 0) - o); L = np.linalg.norm(D); D = D / L; U = unit(q(0, 0, 1) - o); r = (s.p - o) / L; y, z = r @ D, r @ U; x = np.linalg.norm(r - np.outer(y, D) - np.outer(z, U), axis=1); nz = s.n @ U; m = -.035 * mouth; hit = (y > .10) & (y < .40) & (x < .060) & ((nz * np.sign(m - z)) > .35) & (np.abs(z - m) < .062); s.c = np.where(hit[:, None], hx('#7b2720') * k, s.c); return s
def woodskin(s, base='#8a6a48', dark='#5b432e', f=None, reach=.05, seed=0, ax=2):
    """grain that runs along an axis, laid on a carved thing"""
    p = s.p; q = [p[:, i] * (5 if i == ax else 46) + seed for i in range(3)]; g = noise(*q); g2 = noise(*[p[:, i] * (1.2 if i == ax else 9) + seed for i in range(3)]); s.c = np.clip(lerp(np.broadcast_to(hx(base), p.shape), hx(dark), (ss(.52, .80, g) * .55 + ss(.55, .8, g2) * .28)[:, None]) * (.90 + .20 * g2)[:, None], 0, 1)
    return s.shade(f, reach, (.40, .32, .30), .12) if f is not None else s
def clinker(hull, NS, w, LN, nailn=40, cols=PL, tar=.35, top=None, m=40, R=None, th=.018, u_=.96, nails=True, upto=None, ta=.985):
    """strakes, each lapping over the one beneath, their nails along the lap; w the lap's width in u"""
    L = []; R = R or np.random.RandomState(4)
    for s in (-1, 1):
        for i in range(NS):
            if upto is not None and i >= upto: continue
            u0, u1 = i / NS * u_ + .02, (i + 1) / NS * u_ + .02 + w; T = np.linspace(-ta, ta, m); r = np.stack([hull(T, np.full(m, u0), th), hull(T, np.full(m, u1), th * .35), hull(T, np.full(m, u1), -.004), hull(T, np.full(m, u0), -.003)], 1); r[:, :, 0] *= s; base = lerp(col(cols, R) * .92, hx(TAR), tar * (1.3 - i / NS)) * R.uniform(.92, 1.08) if top is None or i < NS - 1 else hx(top)
            g = noise(T[:, None] * LN * 5 + i * 7, np.array([0, .4, 0, .4])[None] + i, 3.0 + s); cc = base[None, None] * (.74 + .5 * g)[..., None] * np.array([.72, 1.06, 1.0, .78])[None, :, None]; L.append(loft(r, cc, V(0, 1, 0), V(0, -1, 0), base, i))
            if nails:
                for t in np.linspace(-.95, .95, nailn): q = hull(t, u0 + w * .45, th + .001) * V(s, 1, 1); L.append(stud(q, unit(V(s, 0, -.25)), .0085, .005, '#55524e'))
    return L
