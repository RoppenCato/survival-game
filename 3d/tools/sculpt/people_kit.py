"""What the people of chapter 1 are made with (tools/sculpt/people.py): a face by its numbers, hair and beards laid as combed shells over it,
bands and belts that follow a garment, cloth that hangs from the hips, fur, and pieces kept on disk between runs. Lengths of a head in centimetres."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from man import *
from out import tube
from mathutils.kdtree import KDTree
import pickle
def near(src, p):
    k = KDTree(len(src)); [k.insert(q, i) for i, q in enumerate(src.tolist())]; k.balance(); return np.array([k.find(q)[1] for q in p.tolist()])
def fewer(s, tris, keep=None, hard=1.0):
    """fewer faces, more of them left where keep(p) is near 1; what is painted stays"""
    if len(s.f) <= tris: return s
    me = bpy.data.meshes.new('t'); me.from_pydata(s.p.tolist(), [], s.f.tolist()); o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = tris / len(s.f); m.use_collapse_triangulate = True
    if keep is not None:
        g = o.vertex_groups.new(name='k'); w = np.round(np.clip(keep(s.p), .02, 1), 2); [g.add(np.nonzero(w == q)[0].tolist(), float(q), 'REPLACE') for q in np.unique(w)]; m.vertex_group = 'k'; m.invert_vertex_group = True; m.vertex_group_factor = hard
    ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); e = ev.to_mesh(); e.calc_loop_triangles(); p = np.zeros(len(e.vertices) * 3); e.vertices.foreach_get('co', p); f = np.zeros(len(e.loop_triangles) * 3, int); e.loop_triangles.foreach_get('vertices', f); ev.to_mesh_clear(); bpy.data.objects.remove(o); r = Skin(p, f); r.c = s.c[near(s.p, r.p)]; return r
def az(X, Y): return np.abs(np.arctan2(X, -(Y - 1.6)))
C0, SR = V(0, 1.6, 17.0), V(8.7, 10.6, 9.7)
def comb(kd):
    """the way the hair is drawn: every strand runs from the pole kd; gives which strand (psi) and how far along (th)"""
    kd = V(*kd) / np.linalg.norm(kd); ku = np.cross(kd, V(1, 0, 0)); ku /= np.linalg.norm(ku); kw = np.cross(kd, ku)
    def f(X, Y, Z): d = [(X - C0[0]) / SR[0], (Y - C0[1]) / SR[1], (Z - C0[2]) / SR[2]]; n = np.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2) + 1e-6; d = [q / n for q in d]; return np.arctan2(d[0] * kw[0] + d[1] * kw[1] + d[2] * kw[2], d[0] * ku[0] + d[1] * ku[1] + d[2] * ku[2]), np.arccos(np.clip(d[0] * kd[0] + d[1] * kd[1] + d[2] * kd[2], -1, 1))
    return f
def furrow(psi, th, n=8.5, seed=5.5): w = noise(psi * 2.2 + 3, th * 1.6, seed); return .60 * (np.abs(np.sin(psi * n + 2.4 * w)) ** .6 - .62) + .26 * (np.abs(np.sin(psi * n * 2.5 + 5 * w)) ** .7 - .6)
def curve(pts): a, b = zip(*pts); return lambda t: np.interp(t, a, b)
FACE = dict(skin='#dba47e', deep='#b8775a', red='#cf7f63', lip='#a9604f', iris='#5c6664', brow=('#6d2c12', '#a24a22'), jw=1.0, jr=1.0, chin=1.0, cb=1.0, ck=0.0, br=1.0, nb=1.0, nl=0.0, hump=0.0, nz=0.0, lf=1.0, lw=1.0, mc=0.0, eo=.56, et=-.12, es=1.0, hood=0.0, bag=0.0, age=0.0, sunk=0.0, neck=1.0, browup=0.0, browth=1.0, browin=0.0, line=None, scalp=None, stubble=None, stub=0.0, lash=False, tris=4300, w=1.0, wj=1.0, size=.0101, rosy=0.0, pit=1.0, soft=0, cx=1.0, squash=0.0)
class Head:
    def __init__(s, seed=1, **k): s.a = dict(FACE, **k); s.R = np.random.RandomState(seed); s.L = []; s.H = []; s.build()
    def build(s):
        A = s.a; f = s.f = Field((-12.5, -16, -9), (12.5, 15, 29.5), .24); jw, jr, br, nb = A['jw'], A['jr'], A['br'], A['nb']; mz = A['mc']
        f.ell((0, 1.6, 17.0), (8.7, 10.6, 9.7)); f.ell((0, -2.6, 11.5), (7.3 * lerp(1, jw, .6), 7.6, 9.4), 2.5); f.ell((0, -3.6, 18.6), (7.4, 6.2, 6.6), 3)
        for q in (-1, 1):
            f.limb((q * 6.5 * jw, 1.2, 6.2), (q * 1.9 * A['chin'], -7.6, 2.2), 2.1 * jr, 1.9 * jr, 2.4); f.limb((q * 6.7 * jw, 1.6, 6.0), (q * 7.1, .6, 11.5), 1.7 * jr, 1.5, 2.0); f.ell((q * 5.35, -6.3, 10.6), (2.7, 2.3 * A['cb'], 1.55 * A['cb']), 1.8, rot(0, q * .35, q * .5))
            f.limb((q * 1.0, -9.75 + (1 - br) * .9, 15.0), (q * 5.4, -8.2 + (1 - br) * .7, 15.6), 1.0, .85, 1.3); f.limb((q * 5.4, -8.2 + (1 - br) * .7, 15.6), (q * 7.2, -5.2, 14.4), .85, .8, 1.3)
        for q in (-1, 1): f.ell((q * 4.9 * A['cx'], -5.6, 7.6), (2.7 * A['cx'], 2.6, 3.4), 2.2)
        f.ell((0, -8.5, 2.2), (2.7 * A['chin'], 1.9, 1.9 * jr), 1.6); f.ell((0, -8.2, 6.2), (3.7, 2.4, 3.0), 2.0)
        if A['soft']: f.smooth(A['soft'])
        for q in (-1, 1): f.ell((q * 3.65, -10.4, 13.0), (2.45, 2.0, 1.45), 1.1, rot(0, 0, q * .22), cut=True)
        f.ell((0, -8.9, 11.6), (1.6, 1.8, 3.2), .8); nl, nz = A['nl'], A['nz']
        f.chain([(0, -9.4, 15.0), (0, -10.6 - A['hump'], 12.6), (0, -12.0 - nl, 10.2 + nz)], [.95 * nb, .98 * nb, 1.12 * nb], .9); f.ell((0, -12.25 - nl, 9.75 + nz), (1.22 * nb, 1.2, 1.02), .6)
        for q in (-1, 1): f.ell((q * 1.35 * nb, -10.95 - nl * .5, 9.35 + nz * .7), (.86 * nb, 1.15, .80 * nb), .9); f.ell((q * .60 * nb, -11.75 - nl * .7, 8.52 + nz), (.32, .50, .22), .25, cut=True)
        lf, lw = A['lf'], A['lw']; f.chain([(-2.5 * lw, -9.5, 6.35 + mz), (-.7, -10.55, 6.72), (0, -10.6, 6.6), (.7, -10.55, 6.72), (2.5 * lw, -9.5, 6.35 + mz)], [.25, .48 * lf, .46 * lf, .48 * lf, .25], .35); f.chain([(-2.1 * lw, -9.6, 5.75 + mz * .5), (0, -10.6, 5.35), (2.1 * lw, -9.6, 5.75 + mz * .5)], [.3, .66 * lf, .3], .35)
        f.chain([(-2.8 * lw, -9.8, 6.15 + mz), (0, -11.35, 6.02), (2.8 * lw, -9.8, 6.15 + mz)], [.10, .16, .10], .12, cut=True); A['pit'] and f.limb((0, -9.7 - (1 - A['pit']) * .7, 3.9), (0, -9.7 - (1 - A['pit']) * .7, 3.9), .8, .8, .8, cut=True)
        es = A['es']; s.ec = lambda q: V(q * 3.6, -7.55 + 1.3 * (es - 1), 13.05)
        for q in (-1, 1):
            T = np.arange(5, 12, .05); ex = T[np.nonzero(f.at(np.stack([T * q, T * 0 + 1.6, T * 0 + 12.4], 1)) > 0)[0][0]]; R = rot(.18, 0, q * .42); f.ell((q * (ex + .45), 1.9, 12.5), (.62, 1.95, 3.0), .45, R); f.ell((q * (ex + .95), 1.55, 12.9), (.55, 1.15, 1.95), .3, R, cut=True); f.ell((q * (ex + .3), .9, 9.9), (.5, .85, .85), .4); f.ell((q * (ex + .35), .35, 12.1), (.4, .45, .7), .3)
            e = s.ec(q); f.ell(e, (2.18 * es, 2.18 * es, 2.0 * es), .45); f.ell((q * 3.68, -9.9, 12.84), (1.66 * es, 1.7, A['eo']), .18, rot(0, q * A['et'], 0), cut=True)
            if A['bag']: f.chain([(q * 2.6, -9.45, 11.70), (q * 3.8, -9.62, 11.35), (q * 5.1, -8.80, 11.75)], [.14, .24 * A['bag'], .16], .9)
            if A['hood']: f.chain([(q * 1.9, -9.3, 14.0), (q * 3.7, -9.75, 14.05 - .1 * A['hood']), (q * 5.7, -8.5, 13.5 - .5 * A['hood'])], [.2, .36 * A['hood'], .34 * A['hood']], .3)
        n_ = A['neck']; f.chain([(0, 2.9, -8.5), (0, 2.2, 0), (0, 1.4, 6)], [6.4 * n_, 6.0 * n_, 5.8 * lerp(1, n_, .7)], 1.6)
        for q in (-1, 1): f.chain([(q * 1.6, -3.6 * n_ + (n_ < .9) * .9, -9.5), (q * 4.0 * n_, -1.0, -1.5), (q * 6.2 * n_, 2.2, 6.2)], [1.5 * n_, 1.7 * n_, 1.3 * n_], 1.0 if n_ > .9 else 1.8)
        if n_ > .94: f.ell((0, -3.9, -1.4), (.95, .9, 1.3), 1.0)
        ck, sk, ag = A['ck'], A['sunk'], A['age']; f.push(lambda X, Y, Z: (ck * np.exp(-((np.abs(X) - 4.6) / 2.6) ** 2 - ((Z - 8.2) / 2.6) ** 2) - sk * np.exp(-((np.abs(X) - 5.6) / 1.9) ** 2 - ((Z - 7.6) / 2.2) ** 2)) * ss(0, -4, Y))
        if ag: f.push(lambda X, Y, Z: -ag * .17 * np.maximum(0, np.sin(Z * 3.0 + np.abs(X) * .5)) * ss(16.6, 18, Z) * ss(-5, -7, Y) - ag * .22 * np.exp(-((np.abs(X) - .75) / .28) ** 2) * np.exp(-((Z - 15.4) / 1.0) ** 2) * ss(-7, -9, Y)); [f.limb((q * 2.3, -10.3, 9.4), (q * 4.3, -8.5, 5.4), .22 * ag, .30 * ag, .5, cut=True) for q in (-1, 1)]
        k = f.mesh(0); line = A['line'] or (lambda a: 99 + 0 * a)
        if A['line'] is not None and A['scalp'] is None: k = trim(k, lambda p: p[:, 2] < line(az(p[:, 0], p[:, 1])) + 2.4)
        def kp(p): x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; fr = ss(-4, -7, y); g = lambda cx, cz, a, b: np.exp(-((x - cx) / a) ** 2 - ((z - cz) / b) ** 2); return .03 + fr * (.10 + .95 * g(3.7, 13, 2.6, 1.5) + .75 * g(0, 6.2, 3.2, 1.6) + .55 * g(0, 9.8, 2.6, 1.6) + .2 * g(3.5, 9, 4, 6)) + .22 * ss(8, 9, x) * ss(8, 10, z) * ss(17, 15, z)
        k = fewer(k, A['tris'], kp, 4.0); P = k.p; k.normals(); x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; SK, SD, SRd = hx(A['skin']), hx(A['deep']), hx(A['red'])
        def spot(cx, cy, cz, r): return np.exp(-(((x - cx) / r[0]) ** 2 + ((y - cy) / r[1]) ** 2 + ((z - cz) / r[2]) ** 2))[:, None]
        ro = A['rosy']; c = np.broadcast_to(SK, P.shape).copy(); c = lerp(c, SRd, np.clip(spot(0, -12.2, 9.8, (1.6, 1.8, 1.6)) * (.55 + ro * .4) + spot(4.6, -9, 10.0, (2.3, 3, 1.8)) * (.26 + ro) + spot(9.2, 1, 12, (1.3, 3, 3.4)) * .55 + spot(0, -10, 2.4, (2, 3, 1.6)) * .2, 0, 1)); c = lerp(c, SD, np.clip(spot(3.5, -9, 14.0, (2.6, 2.4, 1.3)) * .55 + spot(3.6, -9, 11.6, (2.2, 2, .8)) * (.24 + .3 * A['bag']) + spot(6.6, -6, 7.8, (2.0, 4, 2.6)) * (.18 + .5 * sk) + spot(7.4, -3.5, 15.5, (1.6, 3, 2.6)) * .28, 0, 1)); c = lerp(c, SK * 1.07, spot(0, -10, 19, (4, 5, 3)) * .6 + spot(3.9, -9, 10.9, (1.6, 3, .9)) * .3)
        if ag: c = lerp(c, SD * .9, (np.maximum(0, np.sin(z * 3.0 + x * .5)) ** 3 * ss(16.6, 18, z) * ss(-5, -7, y) * .30 * ag)[:, None])
        mzz = 6.05 + mz * np.clip(x / 2.6, 0, 1); lip = (np.clip(1 - np.abs(z - mzz) / (.80 + .18 * lf), 0, 1) ** .5 * ss(2.7 * lw, 2.0 * lw, x) * ss(-9.3, -9.8, y))[:, None]; c = lerp(c, hx(A['lip']), lip * .85); c = lerp(c, hx(A['lip']) * .45, (np.exp(-((z - mzz) / .16) ** 2) * ss(2.9 * lw, 2.4 * lw, x) * ss(-9.3, -9.7, y) * .8)[:, None])
        ey = s.ec(1); lid = np.sqrt((x - 3.6) ** 2 + (y - ey[1]) ** 2 + (z - 13.05) ** 2); zz = z - 12.84 + A['et'] * (x - 3.68); edge = (ss(1.62, 1.18, np.abs(zz) / A['eo']) * ss(1.95 * es, 1.6 * es, np.abs(x - 3.65)) * ss(-8.7, -9.0, y) * (.6 + .4 * ss(-.1, .1, zz)))[:, None]; c = lerp(c, hx('#3f241b'), np.clip(edge * .9, 0, 1))
        if A['line'] is not None and A['scalp'] is None or A['scalp']: j = .5 * np.sin(np.arctan2(P[:, 0], -(y - 1.6)) * 23) * np.sin(az(P[:, 0], y) * 9 + 1); c = lerp(c, hx(A['scalp'] or A['brow'][0]) * 1.05, (ss(-.9, .5, z - line(az(P[:, 0], y)) + j) * ss(-2, 0, z) * .92)[:, None])
        if A['stubble'] is not None: b = s.zone(P[:, 0], y, z); c = lerp(c, hx(A['stubble']), (np.clip(b, 0, 1) * A['stub'] * (.8 + .4 * noise(P[:, 0] * 6, y * 6, z * 6)))[:, None])
        k.c = c; k.shade(f, 1.6, (.62, .46, .44), .05); s.face = k; s.L.append(k)
        for q in (-1, 1):       # the eyes
            es = A['es']; m = 16; T = [0, .19, .21, .32, .41, .425, .49, .505, .85, 1.7]; a = V(q * .015, -1, -.01); a /= np.linalg.norm(a); u = np.cross(a, V(0, 0, 1)); u /= np.linalg.norm(u); w = np.cross(u, a); p, F_, col = [], [], []; e = hx(A['iris'])
            for i, t in enumerate(T):
                for j in range(m): g = j / m * 6.2832; d = a * math.cos(t) + (u * math.cos(g) + w * math.sin(g)) * math.sin(t); p.append(s.ec(q) + d * 2.0 * es); lit = math.cos(g) * .5 + math.sin(g) * .75; col.append(hx('#17110f') if t < .2 else e * (1.0 - .38 * lit) if t < .42 else e * .30 if t < .5 else hx('#e2d6c8') * (1 - .26 * max(0, lit)) * (1 if t < .9 else .8))
            for i in range(len(T) - 1):
                for j in range(m): b, d = i * m + j, i * m + (j + 1) % m; F_.append((b, d, d + m, b + m))
            e = Skin.of(np.array(p), F_); e.c = np.array(col); s.L.append(e); yy = s.ec(q)[1] - 2.0 * es + .03; h = lock([V(q * 3.6 - .52, yy, 13.32), V(q * 3.6 - .34, yy, 13.32)], [.11, .11], [.04, .04], (0, -1, 0), 1, 0, 6); h.paint((1, 1, 1)); s.L.append(h)
            if A['lash']: T_ = np.linspace(-1, 1, 6); Q = [V(q * (3.68 + t * 1.66 * es), -9.62 - .03 + .16 * t * t * 1.6 * (1.7 if t * 1 > 0 else 1.0) - .10, 12.86 - A['et'] * t * 1.66 * es + A['eo'] * math.sqrt(max(0, 1 - t * t)) * .98) for t in T_]; Q = [s.touch(v, .06) for v in Q]; g = lock(Q, [.05, .13, .16, .14, .05], [.05, .09, .10, .09, .04], (0, -1, .5), 6, 0, 4); g.paint(hx('#2b1a14')); s.L.append(g)
        D, H = hx(A['brow'][0]), hx(A['brow'][1]); th = A['browth']
        for q in (-1, 1):
            for i in range(3): t = i / 2; B = [s.touch(V(q * x0, -9.4 + .062 * x0 * x0, 14.75 + A['browup'] + (.95 if A['et'] < 0 else .5) * math.sin(min(1, (x0 - .9) / 5.6) * 2.35) + dz * th + A['browin'] * (1 - x0 / 6.5)), .14 + .05 * th) for x0, dz in ((lerp(1.0, 2.2, t), -.22 + .16 * i), (lerp(2.4, 3.6, t), .06 * i), (lerp(4.0, 5.0, t), .04 * i), (lerp(5.6, 6.6, t), -.12 + .05 * i))]; g = lock(B, [.16 * th, .40 * th, .34 * th, .05], [.10 * th, .20 * th, .17 * th, .03], (q * .2, -1, .25), 6, .5, 4); s.L.append(s.tint(g, D, H, H * 1.2))
    def zone(s, X, Y, Z):
        """where a beard grows, 1 inside: under a line from the lip to the ear, down over the jaw"""
        a = az(X, Y); up = curve([(0, 8.9), (.22, 8.3), (.42, 6.9), (.85, 6.6), (1.15, 8.2), (1.36, 11.5), (1.46, 15.5), (1.72, 15.5), (1.80, 9), (1.95, 2), (2.2, -9)])(a); lo = curve([(0, -1.6), (.5, -1.2), (.95, .6), (1.3, 3.2), (1.6, 6.5), (3.2, 9)])(a); m = ss(-.1, 1.0, up - Z) * ss(-1.0, 1.1, Z - lo); lips = ss(1.0, .62, np.sqrt((X / (2.55 * s.a['lw'])) ** 2 + ((Z - 6.1) / 1.12) ** 2)) * ss(-8, -9, Y); return m * (1 - lips) * (1 - ss(.75, .35, np.abs(X)) * ss(7.6, 8.0, Z))
    def tint(s, g, D, H, T, base=0):
        n = len(g.p); t = np.linspace(0, 1, n); g.c = np.clip(lerp(lerp(D, H, np.clip(t * 2.2 + base, 0, 1)[:, None]), T, (ss(.45, 1.0, t) * .55)[:, None]) * (.86 + .28 * s.R.rand()), 0, 1); return g
    def touch(s, p, lift=0.0, fields=()):
        """the point set on the skin, lifted"""
        d = (p - C0) / np.linalg.norm(p - C0); T = np.linspace(4.5, 18, 90); q = C0 + d * T[:, None]; v = s.f.at(q)
        for g in fields: v = np.minimum(v, g.at(q))
        i = np.nonzero(v > 0)[0]; o = d / SR; o /= np.linalg.norm(o); return C0 + d * (T[i[0]] - .08 if len(i) else 10) + o * lift
    def on(s, th, ph, lift=0.0): d = V(math.sin(th) * math.sin(ph), -math.cos(th) * math.sin(ph), math.cos(ph)); return s.touch(C0 + d * 12, lift)
    def shell(s, t, tris, col, keep=None, dest=None, bury=.45, clean=False):
        """a skin laid t(X, Y, Z) centimetres over the head; what would lie under it is left out"""
        g = Field.__new__(Field); g.lo, g.vox, g.n, g.far, g.ax = s.f.lo, s.f.vox, s.f.n, s.f.far, s.f.ax; X, Y, Z = s.f.grid()[1:]; g.d = (s.f.d - t(X, Y, Z)).astype(F); q = trim(g.mesh(0), lambda p: s.f.at(p) > -bury); q = whole(q, .02); q = fewer(q, tris, keep); q.normals(); q.c = np.clip(col(q), 0, 1); q.shade(g, 1.2, (.55, .48, .5), .06); (s.L if dest is None else dest).append(q); s.g = g; return q
    def hair(s, cols, pole, thick, line, tris=1800, n=8.5, amp=1.0, part=0.0, edge=1.0, extra=None, seed=5.5):
        """a head of hair combed from its pole: thick(a, Z) over the skull, none under the hairline"""
        cb = comb(pole); D, H, T = (hx(q) for q in cols); s.cols = (D, H, T)
        def t(X, Y, Z):
            psi, th = cb(X, Y, Z); a = az(X, Y); h = Z - line(a) + (1.0 * (noise(psi * 7, 3.3) - .5) + .5 * (np.abs(np.sin(psi * 17)) - .5)) * edge; g = furrow(psi, th, n, seed) * amp * ss(.10, .5, th); v = thick(a, Z) * ss(-.3, 2.2, h) - 2.4 * ss(.3, -1.2, h) + g * ss(-.2, 2.0, h)
            if part: v = v - part * np.exp(-(X / .42) ** 2) * ss(4, 0, Y) * ss(16, 20, Z)
            return v + (extra(X, Y, Z) if extra else 0)
        def col(q): psi, th = cb(q.p[:, 0], q.p[:, 1], q.p[:, 2]); g = furrow(psi, th, n, seed); st = noise(psi * 14, th * 1.2, 2.2); return lerp(lerp(D, H, np.clip(.62 + g * .8, 0, 1)[:, None]), T, (ss(.55, .85, st) * .5)[:, None])
        return s.shell(t, tris, col, dest=s.H)
    def strand(s, P, w, th, up, seg=6, sides=4, cols=None, dest=None): D, H, T = cols or s.cols; g = lock(P, w, th, up, seg, .55, sides); s.tint(g, D, H, T); (s.H if dest is None else dest).append(g); return g
    def braid(s, P, r, n, cols=None, dest=None, tie='#5b3f28', up=None, seg=4, taper=.35):
        L = []
        for i in range(n):
            t = i / n; a = spline(P, t); b = spline(P, min(1, t + 1.55 / n)); d = b - a; d /= np.linalg.norm(d); u = up(a) if up else V(a[0] * .4, (a[1] - 1) or 1, 0); u = u - d * (u @ d); u /= np.linalg.norm(u) + 1e-9; sd = np.cross(d, u) * (1 if i % 2 else -1); rr = r * (1 - taper * t); L.append(s.strand([a + sd * rr * .95, (a + b) / 2 + sd * rr * .15 + u * rr * .35, b - sd * rr * .55], [rr * .55, rr * .95, rr * .4], [rr * .5, rr * .8, rr * .3], u, seg, 5, cols, dest))
        if tie:
            e = spline(P, 1.0); d = e - spline(P, .93); d /= np.linalg.norm(d); g = lock([e - d * .5, e + d * .6], [r * .66] * 2, [r * .66] * 2, (0, -1, .1), 2, 0, 7); g.paint(hx(tie)); (s.H if dest is None else dest).append(g); L.append(g); L += [s.strand([e + d * .4, e + d * 1.6 + V(s.R.uniform(-.4, .4), s.R.uniform(-.4, .4), 0), e + d * 3.0 + V(s.R.uniform(-.8, .8), s.R.uniform(-.5, .5), 0)], [r * .5, r * .5, .06], [r * .4, r * .4, .05], (0, -1, 0), 3, 4, cols, dest) for _ in range(3)]
        return L
    def beardshell(s, cols, thick, tris=1300, grow=0.0):
        """a short beard: a combed shell over where it grows"""
        D, H, T = (hx(q) for q in cols); gr = lambda X, Y, Z: .16 * (np.abs(np.sin((np.arctan2(X, -(Y - 1.6)) * 26 + 2 * noise(X * .8, Z * .7, 4.0)))) ** .7 - .5) + .10 * (noise(X * 2.2, Y * 2.2, Z * .9) - .5)
        def t(X, Y, Z): m = s.zone(X, Y, Z); return -.55 + (thick + .55 + grow * ss(7, 1, Z)) * m + gr(X, Y, Z) * m
        def col(q): v = gr(q.p[:, 0], q.p[:, 1], q.p[:, 2]); st = noise(np.arctan2(q.p[:, 0], -(q.p[:, 1] - 1.6)) * 20, q.p[:, 2] * .5, 1.0); return lerp(lerp(D, H, np.clip(.55 + v * 3.0, 0, 1)[:, None]), T, (ss(.55, .85, st) * .5)[:, None])
        return s.shell(t, tris, col, bury=.35)
    def done(s):
        """[(piece, weights)] of the head, and of the hair that can be put away under a helm; in metres on the neck"""
        A = s.a; k = A['size']; out = []
        def place(q):
            p = q.p; wz = ss(16, 10, p[:, 2]); wj = ss(9, 3, p[:, 2]) * ss(-4, 0, p[:, 2]); q.p = p * V(1, 1, 1); q.p[:, 2] = p[:, 2] + A['squash'] * ss(12, 0, p[:, 2]) * (p[:, 2] > -30) * ss(-26, -4, p[:, 2]); q.p[:, 0] = p[:, 0] * (1 + (A['w'] - 1) * wz) * (1 + (A['wj'] - 1) * wj); q.p = q.p * k + V(0, .012, 1.5735 + (.0101 - k) * 0); q.n = None; q.normals(); return q
        for i, q in enumerate(s.L): out.append((place(q), getattr(q, 'wt', None) or (('Head', 'Neck', 'Spine2') if i == 0 else 'Head')))
        s.L_ = out; return out, [(place(q), getattr(q, 'wt', None) or 'Head') for q in s.H]
def chestskin(col, dx=.115, z=1.415):
    """what shows inside a collar"""
    f = Field((-.16, -.11, 1.30), (.16, .13, 1.55), .007); w = dx < .11; f.ell((0, .016 if w else .022, z), (dx, .050 if w else .066, .070 if w else .085)); f.chain([(0, .022 if w else .035, 1.44), (0, .026 if w else .034, 1.53)], [.046 if w else .060, .044 if w else .052], .04); k = f.mesh(260); k.paint(hx(col)); k.normals(); return (k, None)
def blend(*st):
    """bones by height: ((z, bone), ...) from the top down, one running into the next; '=' the common weights"""
    def f(p):
        z = p[:, 2]; o = {}
        for i, (h, b) in enumerate(st): w = (1 - ss(h, st[i + 1][0], z) if i + 1 < len(st) else np.ones(len(z))) * (ss(st[i - 1][0], h, z) if i else 1); o[b] = o.get(b, 0) + w
        t = sum(o.values()); return {('mixamorig:' + b if b[0].isupper() else b): w / t for b, w in o.items()}
    return f
# ---- cloth
def around(f, z, n=48, off=.004, c=(0, .012), lo=.04, hi=.42, a0=0.0, a1=2 * math.pi):
    """points on the outside of what the field holds, at height z (a number or z(angle)), from the front round by his left"""
    P = []; T = np.arange(lo, hi, .002)
    for i in range(n + 1): a = lerp(a0, a1, i / n); d = V(math.sin(a), -math.cos(a), 0); h = z(a) if callable(z) else z; v = f.at(V(c[0], c[1], h) + d * T[:, None]); k = np.nonzero(v < 0)[0]; P.append(V(c[0], c[1], h) + d * ((T[k[-1]] if len(k) else lo) + off))
    return np.array(P)
def cuffline(f, x, n=18, off=.003, c=(.02, 1.42)):
    P = []; T = np.arange(.008, .16, .0015)
    for i in range(n + 1): a = i / n * 2 * math.pi; d = V(0, math.cos(a), math.sin(a)); o = V(x, c[0], c[1]); v = f.at(o + d * T[:, None]); k = np.nonzero(v < 0)[0]; P.append(o + d * ((T[k[-1]] if len(k) else .03) + off))
    return np.array(P)
def band(P, W, out_, col, rows=3, th=.004, close=True):
    """a woven band along the points P: W its width direction (an array or one vector) times its width, out_ which way it faces; col(u, v)->colours, u in metres along"""
    P = np.array(P, float); n = len(P); W = np.broadcast_to(np.array(W, float), P.shape); O = np.array([out_(q) for q in P], float); O /= np.linalg.norm(O, axis=1, keepdims=True); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); vs = list(np.linspace(-.5, .5, rows + 1)); p, c = [], []
    for j, v in enumerate([-.5] + vs + [.5]): e = -1 if j == 0 or j == len(vs) + 1 else 1; p.append(P + W * v + O * (th * .5 if e > 0 else -th * .8)); c.append(col(u, np.full(n, v)))
    m = len(p); p = np.concatenate(p); f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)]; s = Skin.of(p, f); s.c = np.clip(np.concatenate(c), 0, 1)
    a = s.f[len(s.f) // 2]; N = np.cross(s.p[a[1]] - s.p[a[0]], s.p[a[2]] - s.p[a[0]])
    if N @ O[int(a[0]) % n] < 0: s.f = s.f[:, ::-1]
    s.n = None; s.normals()
    if getattr(col, 'crisp', False):       # every stitch its own colour
        q = np.array([(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(1, m - 2) for i in range(n - 1)]); uu, vv = (u[q[:, 0] % n] + u[q[:, 1] % n]) / 2, np.repeat([(vs[j] + vs[j + 1]) / 2 for j in range(rows)], n - 1); cc = np.clip(col(uu, vv), 0, 1); g = Skin(s.p[q].reshape(-1, 3), np.concatenate([np.arange(len(q))[:, None] * 4 + [0, 1, 2], np.arange(len(q))[:, None] * 4 + [0, 2, 3]])); g.n = s.n[q].reshape(-1, 3); g.c = np.repeat(cc, 4, 0); a = g.f[0]
        if np.cross(g.p[a[1]] - g.p[a[0]], g.p[a[2]] - g.p[a[0]]) @ g.n[a[0]] < 0: g.f = g.f[:, ::-1]
        e = Skin(s.p, s.f[((s.f < n) | (s.f >= (m - 1) * n)).any(1)]); e.c, e.n = s.c, s.n; k = np.unique(e.f); t = np.zeros(len(e.p), int); t[k] = np.arange(len(k)); e2 = Skin(e.p[k], t[e.f]); e2.c, e2.n = e.c[k], e.n[k]; return join([g, e2])
    return s
def weave(kind, cols, step=.030):
    """patterns a tablet weaver knows: zigzag, diamonds, checks, plain"""
    C = [hx(q) for q in cols]
    def f(u, v):
        k = (u / step) % 1; t = np.abs(k - .5) * 2; a = np.abs(v) * 2; r = np.broadcast_to(C[0], (len(u), 3)).copy()
        if kind == 'zig': m = np.abs(v * 1.5 + .5 - t) < .28
        elif kind == 'dia': m = np.abs(t - a) < .30
        elif kind == 'chk': m = ((np.floor(u / step * 2) + np.floor((v + .5) * 3)) % 2) < 1
        else: m = np.zeros(len(u), bool)
        if m.any(): r[m] = C[1]
        if len(C) > 2: r[a > .8] = C[2]
        return r * (.88 + .24 * noise(u * 70, v * 3, 2.0))[:, None]
    f.crisp = kind != 'plain'; return f
def belt(P, w=.021, col='#4b3020', seg=None, bronze='#c0a05c', tail=.15, wt=('Hips', 'Spine', 'Spine1')):
    q = lock(P, [w, w], [.0050, .0050], lambda p: V(p[0], p[1] - .012, 0), seg or len(P) - 1, 0, 4); q.c = np.broadcast_to(hx(col), q.p.shape) * (.8 + .4 * noise(q.p[:, 0] * 40, q.p[:, 1] * 40, q.p[:, 2] * 60))[:, None]; L = [(q, wt)]; c = P[0] + V(.008, -.006, 0)
    L.append((tube([c + V(math.cos(t) * w * 1.15, 0, math.sin(t) * w * 1.15) for t in np.linspace(0, 6.283, 13)], [.0048, .0048], 5, 16, hx(bronze)), wt))
    if tail: q = lock([c + V(.020, .002, 0), c + V(.040, -.008, -.02), c + V(.045, -.006, -tail * .55), c + V(.041, .002, -tail)], [w * .8, w * .8, w * .75, w * .4], [.0035, .0035], (0, -1, 0), 6, 0, 4); q.paint(hx(col) * 1.1); L.append((q, hanging())); q = lock([c + V(.041, .000, -tail + .014), c + V(.041, .001, -tail - .012)], [w * .6, w * .45], [.005, .004], (0, -1, 0), 1, 0, 6); q.paint(hx(bronze)); L.append((q, hanging()))
    return L
def hanging(top=1.03, long=False, w=.10, stiff=.06):
    """cloth below the belt: it leaves the hips little by little, each side going with its own leg; a long one goes half with the shin, more of it behind"""
    def f(p):
        z = p[:, 2]; n, W = weights(p, only=('Hips', 'Spine', 'Spine1', 'Spine2')); u = ss(top - .01, top - .11, z); hp = 1 - (1 - stiff) * ss(top - .02, .74, z); sd = ss(-w, w, p[:, 0]); k = ss(.60, .36, z) * (lerp(.80, .90, ss(-.05, .12, p[:, 1])) if long else .35); o = {a: W[i] * (1 - u) for i, a in enumerate(n)}; q = lambda a, v: o.__setitem__('mixamorig:' + a, o.get('mixamorig:' + a, 0) + v)
        q('Hips', u * hp); q('LeftUpLeg', u * (1 - hp) * sd * (1 - k)); q('RightUpLeg', u * (1 - hp) * (1 - sd) * (1 - k)); q('LeftLeg', u * (1 - hp) * sd * k); q('RightLeg', u * (1 - hp) * (1 - sd) * k); return o
    return f
def garment(top=1.03, long=False, w=.10):
    """a whole garment: the body's own weights above the belt, `hanging` under it"""
    h = hanging(top, long, w)
    def f(p):
        n, W = weights(p); u = ss(top, top - .08, p[:, 2]) * (np.abs(p[:, 0]) < .40); d = h(p); o = {a: W[i] * (1 - u) for i, a in enumerate(n)}
        for a, v in d.items(): o[a] = o.get(a, 0) + v * u
        return o
    return f
# ---- fur
TUFT = [.42, .5]      # half a tuft's width at its middle and how far out that lies (wardrobe.py makes his furs' tufts more pointed)
def tufts(P, N, D, ln, wid, col, tip, R, lift=.35, bend=.5):
    """many tufts of fur at once: at P on a skin facing N, lying along D; each four faces, folded, its light the skin's own"""
    n = len(P); D = D - N * (D * N).sum(1, keepdims=True); D /= np.linalg.norm(D, axis=1, keepdims=True) + 1e-9; S = np.cross(D, N); ln = ln * R.uniform(.7, 1.3, n)[:, None]; wid = wid * R.uniform(.7, 1.3, n)[:, None]; D = D + S * R.normal(0, .22, n)[:, None]; mid = P + D * ln * TUFT[1] + N * ln * lift * .5; end = P + D * ln + N * ln * lift * bend
    p = np.stack([P - S * wid * .5 - N * ln * .08, P + S * wid * .5 - N * ln * .08, mid - S * wid * TUFT[0], mid + N * wid * .22, mid + S * wid * TUFT[0], end], 1).reshape(-1, 3); b = np.arange(n)[:, None] * 6; f = np.concatenate([b + [0, 1, 3], b + [0, 3, 2], b + [1, 4, 3], b + [2, 3, 5], b + [3, 4, 5]]); s = Skin(p, f); nn = N[:, None, :] + np.stack([-S * .45, S * .45, -S * .5, S * 0, S * .5, D * .3], 1); s.n = (nn / np.linalg.norm(nn, axis=2, keepdims=True)).reshape(-1, 3); c = np.repeat(np.asarray(col, float), 6, 0); c[5::6] = np.asarray(tip, float) if np.ndim(tip) > 1 else tip; c[0::6] *= .78; c[1::6] *= .78; s.c = np.clip(c, 0, 1); return s
def scatter(s, n, R, where=None):
    """n points on a skin, evenly by area (more where `where` is high): places, facings, the corner nearest"""
    if s.n is None: s.normals()
    a, b, c = (s.p[s.f[:, i]] for i in range(3)); w = np.linalg.norm(np.cross(b - a, c - a), axis=1)
    if where is not None: w = w * np.clip(where((a + b + c) / 3), 0, None)
    i = R.choice(len(w), n, p=w / w.sum()); u, v = R.rand(n), R.rand(n); m = u + v > 1; u[m], v[m] = 1 - u[m], 1 - v[m]; nn = s.n[s.f[i, 0]] * (1 - u - v)[:, None] + s.n[s.f[i, 1]] * u[:, None] + s.n[s.f[i, 2]] * v[:, None]; return a[i] + (b[i] - a[i]) * u[:, None] + (c[i] - a[i]) * v[:, None], nn / np.linalg.norm(nn, axis=1, keepdims=True), s.f[i, 0]
def wt_of(only, p):
    if callable(only): d = only(p); return {k: np.broadcast_to(v, len(p)) for k, v in d.items()}
    if isinstance(only, str): return {'mixamorig:' + only: np.ones(len(p))}
    n, W = weights(p, only=only); return {a: W[i] for i, a in enumerate(n)}
def ride(s, at, d): return {k: v[at] for k, v in d.items()}
CACHE = os.environ.get('PEOPLE_CACHE') or os.path.join(os.environ.get('TEMP', '/tmp'), 'people_parts')
def keepon(name, parts):
    """a finished mesh put on disk: its pieces joined, its weights worked out"""
    os.makedirs(CACHE, exist_ok=True); L = []
    for q, w in parts:
        if q.n is None: q.normals()
        fs = np.sort(q.f, 1); ok = (fs[:, 0] != fs[:, 1]) & (fs[:, 1] != fs[:, 2]); q.f = q.f[ok]; _, i = np.unique(np.sort(q.f, 1), axis=0, return_index=True); q.f = q.f[np.sort(i)]
        d = w if isinstance(w, dict) else wt_of(w, q.p); L.append((q, {k: np.asarray(v, np.float32) for k, v in d.items() if np.max(v) > .015}))
    pickle.dump([(q.p, q.f, q.c, q.n, d) for q, d in L], open(os.path.join(CACHE, name + '.pkl'), 'wb')); a = join([q for q, _ in L]); print('MESH', name, len(a.p), 'corners', len(a.f), 'faces', a.p.min(0).round(3), a.p.max(0).round(3), flush=True)
def takeout(arm, name):
    parts = []
    for p, f, c, n, d in pickle.load(open(os.path.join(CACHE, name + '.pkl'), 'rb')): q = Skin(p, f); q.c, q.n = c, n; parts.append((q, lambda _, d=d: d))
    return dress(arm, parts, name=name)
# ---- garments by fields and by sheets
def man_body(f, off, hem=.56, sleeve=.715, r=(.068, .060, .046), belly=0.0, flare=0.0):
    """a man's shirt on the field: loose by `off`, wide enough at its hem for a stride, sleeves to `sleeve`"""
    torso_cloth(f, off, 1.0, 0, belly=belly); f.chain([(0, .014, 1.06), (0, .014, .93), (0, .014, .76), (0, .014, hem - .10)], [.107 + off, .118 + off + flare * .4, .140 + off + flare * .7, .152 + off + flare], .05, flat=1.42, up=(1, 0, 0))
    if sleeve: [f.chain([(s * .2, .017, 1.446), (s * .474, .020, 1.424), (s * (sleeve + .03), .020, 1.418)], [q + off * .5 for q in r], .06) for s in (-1, 1)]
    return f
def woman_body(f, off, hem=.10, sleeve=.705, r=(.050, .045, .036), flare=0.0):
    f.ell((0, .015, 1.330), (.136 + off, .090 + off, .165)); f.ell((0, .028, 1.462), (.105 + off, .054 + off, .066), .05); f.ell((0, .010, 1.13), (.115 + off, .084 + off, .16), .07)
    f.chain([(0, .012, 1.03), (0, .016, .93), (0, .014, .60), (0, .014, hem - .14)], [.090 + off, .116 + off + flare * .15, .146 + off + flare * .6, .178 + off + flare], .06, flat=1.34, up=(1, 0, 0)); f.ell((0, .062, .955), (.110 + off, .078 + off, .10), .06)
    for s in (-1, 1):
        f.ell((s * .064, -.064, 1.312), (.064 + off * .7, .058 + off * .7, .062 + off * .5), .035); f.chain([(s * .045, .030, 1.488), (s * .165, .018, 1.450)], [.042 + off * .6, .050 + off * .5], .05); f.ell((s * .182, .016, 1.430), (.056, .046 + off * .5, .044 + off * .5), .05)
        if sleeve: f.chain([(s * .19, .017, 1.444), (s * .474, .020, 1.424), (s * (sleeve + .03), .020, 1.418)], [q + off * .5 for q in r], .05)
    return f
def tailored(body, off, hem, tris, sleeve=.715, neck=((0, .018, 1.70), (0, .012, 1.535), .070, .080), amp=.0085, waist=1.03, wall=.021, pleats=(13, .006), jag=.0, more=None, lo=None, hi=None, vox=.0062, **k):
    """cut, hollowed, folded and thinned; gives the skin and its field"""
    x = (sleeve or .24) + .06; lo, hi = lo or (-x, -.36, hem - .05), hi or (x, .38, 1.64); f = Field(lo, hi, vox); body(f, off, hem, sleeve, **k); folds(f, amp, waist, bool(sleeve)); X, Y, Z = f.grid()[1:]; an = np.arctan2(X, -(Y - .012)); n_, a_ = pleats
    f.push(lambda X, Y, Z: a_ * np.sin(an * n_ + 3.5 * noise(an * 1.6 + 5, 1.0)) * ss(waist - .06, waist - .40, Z) * (1 + 1.1 * ss(.6, .2, Z)))
    if more: more(f, X, Y, Z, an)
    if neck: f.chain([neck[0], neck[1]], [neck[2], neck[3]], .008, cut=True)
    g = Field(lo, hi, vox); body(g, off - wall, hem - .1, sleeve and sleeve + .06, **dict(k, r=tuple(q - .008 for q in k.get('r', (.068, .060, .046) if body is man_body else (.050, .045, .036))))); g.push(lambda X, Y, Z: a_ * .8 * np.sin(an * n_ + 3.5 * noise(an * 1.6 + 5, 1.0)) * ss(waist - .06, waist - .40, Z) * (1 + 1.1 * ss(.6, .2, Z)))
    f.d = np.maximum(f.d, np.where(np.abs(X) < .30, hem + jag * np.sin(an * 9 + 1) - Z, -1)); f.d = np.maximum(f.d, np.where((Z < .96) | (np.abs(X) > .20) | (Z > 1.42), -g.d, -1))
    if sleeve: f.d = np.maximum(f.d, np.where(np.abs(X) > .33, np.abs(X) - sleeve, -1))
    f.d = f.d.astype(F); m = whole(f.mesh(0)); m = fewer(m, tris, lambda p: np.where(g.at(p) < .007, .03, .42 + .25 * ss(.05, .02, np.abs(p[:, 2] - hem)) + .2 * ss(.55, .70, np.abs(p[:, 0]))), 3.0); return m, f
CLOTH = (hx('#cbc3b3'), hx('#887f72'), hx('#ece5d6'))
def slab(P, th, col, mask=None, flip=False, N=None, wrap=False):
    """a cloth from a net of points (rows, columns), as thick as th, its rims closed"""
    r, c = P.shape[:2]
    if N is None: N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-12
    if flip: N = -N
    I = np.arange(r * c).reshape(r, c); a, b, d, e = I[:-1, :-1].ravel(), I[:-1, 1:].ravel(), I[1:, 1:].ravel(), I[1:, :-1].ravel(); ok = np.ones(len(a), bool) if mask is None else (mask.ravel()[a] & mask.ravel()[b] & mask.ravel()[d] & mask.ravel()[e]); a, b, d, e = a[ok], b[ok], d[ok], e[ok]
    f = np.concatenate([np.stack([a, b, d], 1), np.stack([a, d, e], 1)]); p0 = P.reshape(-1, 3); n0 = N.reshape(-1, 3); k = r * c; t = f[:1]; u = np.cross(p0[f[:, 1]] - p0[f[:, 0]], p0[f[:, 2]] - p0[f[:, 0]]); out = (u * n0[f[:, 0]]).sum(1).sum() > 0; f = f if out else f[:, ::-1]
    ed = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); key = ed[:, 0] * k + ed[:, 1]; rev = ed[:, 1] * k + ed[:, 0]; bd = ed[~np.isin(key, rev)]; F2 = [f, f[:, ::-1] + k, np.stack([bd[:, 1], bd[:, 0], bd[:, 0] + k], 1), np.stack([bd[:, 1], bd[:, 0] + k, bd[:, 1] + k], 1)]
    s = Skin(np.concatenate([p0, p0 - n0 * th]), np.concatenate(F2)); s.n = np.concatenate([n0, -n0]); s.c = np.concatenate([np.broadcast_to(col, p0.shape), np.broadcast_to(col, p0.shape) * .55]); u_, i_ = np.unique(s.f, return_inverse=True); q = Skin(s.p[u_], i_.reshape(-1, 3)); q.c, q.n = np.clip(s.c[u_], 0, 1), s.n[u_]; q.outer = u_ < k; q.at = u_ % k; return q
def rays(f, O, D, off=0.0, lo=.02, hi=.45, miss=None):
    T = np.arange(lo, hi, .0025); O, D = np.broadcast_arrays(O, D); P = O[:, None] + D[:, None] * T[None, :, None]; v = f.at(P.reshape(-1, 3)).reshape(len(O), -1); inside = v < 0; last = np.where(inside.any(1), len(T) - 1 - np.argmax(inside[:, ::-1], 1), 0); return O + D * (T[last] + off)[:, None]
def cape(U, off, hem, cols=60, side=1.22, front=2.62, reach=.275, neckr=.088, neckz=1.505, wide=1.12, flare=.10, folds_=(9, .016), r1=10, r2=22, drop=1.335, dip=0.0, back=None):
    """a cloak that lies over the shoulders and hangs down the back, laid over the body U: the net, and where it is cloth.
    Columns go round from the throat over one shoulder, the back and the other; the rows down"""
    A = np.linspace(-front, front, cols); R_ = []; C = V(0, .014, 1.33); rows = r1 + r2; P = np.zeros((rows, cols, 3)); mask = np.ones((rows, cols), bool); ysurf = []
    for j, a in enumerate(A):
        d = V(math.sin(a), math.cos(a), 0); fr = ss(1.5, 2.3, abs(a)); nz = neckz - .045 * fr - dip * (1 - fr) * ss(1.2, .2, abs(a)); n0 = V(0, .016, nz) + d * neckr; v0 = n0 - C; ph0 = math.atan2(np.hypot(v0[0], v0[1]), v0[2]); hang = abs(a) < side; ph1 = math.pi / 2 - (0 if hang else 0.0)
        L = [n0]; T = np.linspace(ph0, ph1, 40)[1:]; Q = rays(U, C[None], d[None] * np.sin(T)[:, None] + V(0, 0, 1)[None] * np.cos(T)[:, None], off, .03, .60); lim = reach * (1 if abs(a) < 2.0 else lerp(1, .40, ss(1.70, front, abs(a))))
        for q in Q:
            if np.hypot(q[0], q[1] - .014) > reach * 1.5: break
            L.append(q)
        L = np.array(L); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); rh = np.maximum.accumulate(np.hypot(L[:, 0], L[:, 1] - .014)); R_.append([L, s, float(np.interp(lim, rh + np.arange(len(rh)) * 1e-6, s))])
    e_ = np.array([q[2] for q in R_])
    for _ in range(6): e_ = np.convolve(np.pad(e_, 2, 'edge'), [.12, .22, .32, .22, .12], 'valid')
    for j, (L, s, _) in enumerate(R_): t = np.linspace(0, min(e_[j], s[-1]), r1); P[:r1, j] = np.stack([np.interp(t, s, L[:, i]) for i in range(3)], 1)
    for j, a in enumerate(A):
        if abs(a) >= side + .42: mask[r1:, j] = False; P[r1:, j] = P[r1 - 1, j]; continue
        e = P[r1 - 1, j]; g_ = ss(side + .46, side - .10, abs(a)); z = np.linspace(e[2], lerp(e[2] - .02, hem, g_), r2 + 1)[1:]; v = np.linspace(0, g_, r2 + 1)[1:]; yb = rays(U, np.stack([np.full(r2, np.clip(e[0], -.12, .12)), np.full(r2, .014), np.maximum(z, .60)], 1), V(0, 1, 0)[None], off + .012); y = np.maximum.accumulate(np.maximum(yb[:, 1] - .30 * max(0, abs(e[0]) - .10), e[1])); y = np.maximum(y, lerp(e[1], .115, ss(0, .12, v))) + flare * ss(.25, 1, v); x = e[0] * lerp(1, wide, v) + .022 * math.copysign(1, e[0]) * abs(e[0]) / .25 * np.sin(v * 7 + e[0] * 4) * v; n_, am = folds_; w = np.sin(a * n_ + 2.2 * noise(a * 1.3 + 7, v * 1.2)) * am * ss(.05, .7, v); P[r1:, j] = np.stack([x + w * .35 * np.sin(a), y + w, z + .012 * np.sin(a * 4 + 1) * ss(.8, 1, v)], 1)
    for _ in range(2):      # let it settle
        Q = P.copy(); m = mask[:, :]; Q[1:-1, 1:-1] = (P[1:-1, 1:-1] * 2 + P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:]) / 6; ok = mask.copy(); ok[1:-1, 1:-1] &= m[2:, 1:-1] & m[1:-1, 2:] & m[1:-1, :-2]; P = np.where(ok[..., None], Q, P)
    return P, mask, A
def caped(p, legs=.45):
    """how a cloak goes: its shoulders with the shoulders, its back with the back, its length half after the legs"""
    q = p.copy(); n, W = weights(q); u = ss(1.40, 1.27, p[:, 2]) * ss(.0, .06, p[:, 1]); z = p[:, 2]; b = [(1.32, 'Spine2'), (1.18, 'Spine1'), (1.06, 'Spine'), (.95, 'Hips')]; o = {a: W[i] * (1 - u) for i, a in enumerate(n)}
    for i, (h, k) in enumerate(b): w = (1 - ss(h, b[i + 1][0], z) if i + 1 < 4 else 1) * (ss(b[i - 1][0], h, z) if i else 1); lg = legs * ss(.95, .55, z) if k == 'Hips' else 0; o['mixamorig:' + k] = o.get('mixamorig:' + k, 0) + w * u * (1 - lg)
    lg = legs * ss(.95, .55, z) * u; sd = ss(-.12, .12, p[:, 0])
    for t, m in (('Left', sd), ('Right', 1 - sd)): o['mixamorig:' + t + 'UpLeg'] = o.get('mixamorig:' + t + 'UpLeg', 0) + lg * m * .72; o['mixamorig:' + t + 'Leg'] = o.get('mixamorig:' + t + 'Leg', 0) + lg * m * .28
    return o
def rimof(f, r=.0875, n=48, gap=0.0, c=.015, up=.002, th=(.0085, .0065), col=(.8, .78, .7), lo=1.30, zmin=None, sides=5):
    """the turned hem round a neck"""
    P = []; zs = np.arange(1.66, lo, -.002)
    for i in range(n + 1):
        a = lerp(gap, 6.2832 - gap, i / n); q = V(0, c, 0) + V(math.sin(a), -math.cos(a), 0) * r; v = f.at(np.stack([zs * 0 + q[0], zs * 0 + q[1], zs], 1)); k = np.nonzero(v < 0)[0]
        if len(k): P.append(V(q[0], q[1], max(zs[k[0]], zmin or 0) + up))
    s = lock(np.array(P), [th[0]] * 2, [th[1]] * 2, lambda p: V(p[0], p[1] - c, .10), n + 12, .1, sides); s.paint(np.array(col)); s.c *= (.86 + .28 * noise(s.p[:, 0] * 90, s.p[:, 1] * 90, s.p[:, 2] * 90))[:, None]; return s
