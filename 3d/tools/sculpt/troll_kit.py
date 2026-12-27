"""The trolls' own kit (2026-12-27, Robin: "update the trolls in 3D"), after the family Colin, AD drew for the flat game: one people, the same heavy nose hanging from the
brow, small hooded eyes, big ears, huge three-fingered hands with black nails; the kinds differ in age and size. Here is what they share: the bones (a stooped body, long arms
whose hands go where they are put, planted feet), the head, the hand, the foot, hair and cloth. trolls.py makes each of them. Lengths are in a design measure (each stands about two units
high) and scaled last to the troll's true size. +x is his left, the front is toward -y."""
from kit import *
from man import whole, trim
from out import tube, ball, cards
from quad import per, smooth_w, coat, bind, export, beye, TWO, nose3
import quad
def E(p=0, r=0, y=0): return rot(math.radians(p), math.radians(r), math.radians(y))      # pitch (top forward), roll, yaw
def unit(v): return v / (np.linalg.norm(v) + 1e-9)
def about(ax, deg): return np.array(Matrix.Rotation(math.radians(deg), 3, Vector(ax.tolist())))
def mirx(p, s): return V(p[0] * s, p[1], p[2])
def hframe(d, palm): z = -unit(V(*d)); pn = -V(*palm); x = unit(pn - z * (pn @ z)); return np.stack([x, np.cross(z, x), z], 1)
def frame(d, side): d = unit(d); z = unit(np.cross(d, side)); return np.stack([d, np.cross(z, d), z], 1)
def pchip(T, Y, t):
    """a smooth way through keys that never swings past them"""
    T, Y = np.asarray(T, float), np.asarray(Y, float)
    if t <= T[0]: return Y[0]
    if t >= T[-1]: return Y[-1]
    h = np.diff(T); hh = h.reshape((-1,) + (1,) * (Y.ndim - 1)); d = np.diff(Y, axis=0) / hh; m = np.zeros_like(Y)
    for i in range(1, len(T) - 1):
        a, b = d[i - 1], d[i]; w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]; same = a * b > 0; m[i] = np.where(same, (w1 + w2) / (w1 / np.where(same, a, 1) + w2 / np.where(same, b, 1)), 0)
    i = int(np.searchsorted(T, t, side='right')) - 1; u = (t - T[i]) / h[i]; return (2 * u ** 3 - 3 * u * u + 1) * Y[i] + (u ** 3 - 2 * u * u + u) * h[i] * m[i] + (3 * u * u - 2 * u ** 3) * Y[i + 1] + (u ** 3 - u * u) * h[i] * m[i + 1]
def keyed(base, *K):
    """poses at times; a part not named at a key goes on from the keys that name it, and what no key names stays as in base"""
    names = {n for _, d in K for n in d}; tr = {n: ([t for t, d in K if n in d], [d[n] for t, d in K if n in d]) for n in names}
    def f(t): o = dict(base); o.update({n: pchip(T, Y, t) for n, (T, Y) in tr.items()}); return o
    return f
class Troll:
    """J: joints in design units, the left side's: pel, sp, ch, nk, hd, hdt, cl, sh, el, wr, hip, kne, ank, ball, toe [, tail (three points)]; hand: its size, hdir: which way it points, palm: which way the left palm looks"""
    def __init__(s, J, scale, hand=.45, hdir=(.05, -.1, -1), palm=(-1, .15, 0)):
        M = hframe(hdir, palm); J = dict(J, **{k: tuple(V(*J["wr"]) + (V(*q) * hand) @ M.T) for k, q in dict(kn=(.01, 0, -.34), tip=(-.17, .01, -.84), th0=(-.02, -.11, -.07), th1=(-.095, -.30, -.40)).items()}); s.hand, s.hm = hand, M
        bpy.ops.wm.read_factory_settings(use_empty=True); s.J = J = {k: ([V(*q) for q in v] if k == 'tail' else V(*v)) for k, v in J.items()}; s.scale = scale; s.sc = bpy.context.scene; s.sc.render.fps = 30; a = bpy.data.armatures.new('rig'); s.arm = bpy.data.objects.new('rig', a); s.sc.collection.objects.link(s.arm); bpy.context.view_layer.objects.active = s.arm; s.arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); s.seg = {}; s.par = {}; s.order = []; s.palm = V(*palm)
        def bone(n, h, t, par=None): b = a.edit_bones.new(n); b.head = Vector(h * scale); b.tail = Vector(t * scale); s.seg[n] = (h, t); s.par[n] = par; s.order.append(n); b.parent = a.edit_bones[par] if par else None
        bone('hips', J['pel'], J['sp']); bone('spine', J['sp'], J['ch'], 'hips'); bone('chest', J['ch'], J['nk'], 'spine'); bone('neck', J['nk'], J['hd'], 'chest'); bone('head', J['hd'], J['hdt'], 'neck'); bone('jaw', J['hd'] + V(0, -.02, -.03), J['hd'] + V(0, -.16, -.12), 'head'); bone('belly', J['sp'] + V(0, -.05, .05), J['sp'] + V(0, -.35, -.05), 'spine')
        if 'tail' in J: bone('tail', J['tail'][0], J['tail'][1], 'hips'); bone('tail2', J['tail'][1], J['tail'][2], 'tail')
        for d, q in (('L', 1), ('R', -1)):
            m = lambda k: mirx(J[k], q); bone('clav' + d, m('cl'), m('sh'), 'chest'); bone('arm' + d, m('sh'), m('el'), 'clav' + d); bone('fore' + d, m('el'), m('wr'), 'arm' + d); bone('hand' + d, m('wr'), m('kn'), 'fore' + d); mid = lerp(J['kn'], J['tip'], .52); bone('fing' + d, m('kn'), mirx(mid, q), 'hand' + d); bone('fing2' + d, mirx(mid, q), m('tip'), 'fing' + d); bone('thumb' + d, m('th0'), m('th1'), 'hand' + d); bone('thigh' + d, m('hip'), m('kne'), 'hips'); bone('shin' + d, m('kne'), m('ank'), 'thigh' + d); bone('foot' + d, m('ank'), m('ball'), 'shin' + d); bone('toe' + d, m('ball'), m('toe'), 'foot' + d)
        bpy.ops.object.mode_set(mode='OBJECT'); s.rest = {b.name: np.array(b.matrix_local.to_3x3()) for b in a.bones}; s.last = {}; s.order = [b.name for b in a.bones]      # as the armature keeps them, which is not the order they were made in
        for pb in s.arm.pose.bones: pb.rotation_mode = 'QUATERNION'
        j = J; s.BASE = dict(loc=V(0, 0, 0), hip=V(0, 0, 0), sp=V(0, 0, 0), ch=V(0, 0, 0), nk=V(0, 0, 0), hd=V(0, 0, 0), jaw=0., belly=0., tail=V(0, 0, 0), tail2=V(0, 0, 0))
        for d, q in (('L', 1), ('R', -1)): s.BASE.update({'cl' + d: V(0, 0, 0), 'h' + d: mirx(j['wr'], q), 'w' + d: 1., 'ep' + d: V(.45, .85, .0), 'ho' + d: V(0, 0, 0), 'hw' + d: V(0, 0, 0), 'hk' + d: 0., 'fg' + d: 14., 'th' + d: 8., 'f' + d: mirx(j['ball'], q), 'fp' + d: 0., 'fy' + d: 0., 'kp' + d: V(.35, -1, 0)})
    def solve(s, a0, j0, e0, a, t, pole):
        """two bones from a to t: the turn of each from its rest a0 j0 e0, the middle joint toward the pole"""
        l1, l2 = np.linalg.norm(j0 - a0), np.linalg.norm(e0 - j0); d = t - a; L = np.clip(np.linalg.norm(d), abs(l1 - l2) + .02, (l1 + l2) * .997); u = unit(d); m = unit(pole - u * (pole @ u)); c = (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L); j = a + u * l1 * c + m * l1 * math.sqrt(max(0, 1 - c * c)); e = a + u * L; r0 = unit(e0 - a0); m0 = j0 - a0; m0 = unit(m0 - r0 * (m0 @ r0)); return frame(j - a, m) @ frame(j0 - a0, m0).T, frame(e - j, m) @ frame(e0 - j0, m0).T
    def at(s, D):
        """the turns of all the bones in the world, and where their heads are, for a pose"""
        J, G, P = s.J, {}, {}; g = D.get
        def fk(n): p = s.par[n]; P[n] = s.seg[n][0] + g('loc') if not p else P[p] + G[p] @ (s.seg[n][0] - s.seg[p][0])
        G['hips'] = E(*g('hip')); fk('hips'); fk('spine'); G['spine'] = G['hips'] @ E(*g('sp')); fk('chest'); G['chest'] = G['spine'] @ E(*g('ch')); fk('neck'); G['neck'] = G['chest'] @ E(*g('nk')); fk('head'); G['head'] = G['neck'] @ E(*g('hd')); fk('jaw'); G['jaw'] = G['head'] @ E(g('jaw')); fk('belly'); G['belly'] = G['spine'] @ E(g('belly'))
        if 'tail' in J: fk('tail'); G['tail'] = G['hips'] @ E(*g('tail')); fk('tail2'); G['tail2'] = G['tail'] @ E(*g('tail2'))
        for d, q in (('L', 1), ('R', -1)):
            m = lambda k: mirx(J[k], q); C = G['chest']; fk('clav' + d); c = g('cl' + d); G['clav' + d] = C @ E(0, -q * c[0], -q * c[1]); fk('arm' + d); t = np.asarray(g('h' + d), float); t = lerp(t, P['chest'] + C @ (t - s.seg['chest'][0]), g('w' + d)); G['arm' + d], G['fore' + d] = s.solve(m('sh'), m('el'), m('wr'), P['arm' + d], t, C @ mirx(np.asarray(g('ep' + d)), q)); fk('fore' + d); h = g('ho' + d); Q = G['fore' + d] @ E(h[0], q * h[1], q * h[2]); k = g('hk' + d)
            if k > 0: w = g('hw' + d); W = E(w[0], q * w[1], q * w[2]); Q = np.array(Matrix(Q.tolist()).to_quaternion().slerp(Matrix(W.tolist()).to_quaternion(), float(min(k, 1))).to_matrix())
            G['hand' + d] = Q; fk('hand' + d); n = mirx(s.palm, q); u = unit(m('tip') - m('kn')); ax = unit(np.cross(u, n)); fg = g('fg' + d); G['fing' + d] = Q @ about(ax, fg); fk('fing' + d); G['fing2' + d] = G['fing' + d] @ about(ax, fg * 1.15); fk('fing2' + d); v = unit(m('th1') - m('th0')); G['thumb' + d] = Q @ about(unit(np.cross(v, n)), g('th' + d)); fk('thumb' + d)
            fk('thigh' + d); F = E(g('fp' + d), 0, q * g('fy' + d)); b = np.asarray(g('f' + d), float); an = b + F @ (m('ank') - m('ball')); kp = E(0, 0, q * g('fy' + d) * .6 + g('hip')[2] * .4) @ mirx(np.asarray(g('kp' + d)), q); G['thigh' + d], G['shin' + d] = s.solve(m('hip'), m('kne'), m('ank'), P['thigh' + d], an, kp); fk('shin' + d); fk('foot' + d); G['foot' + d] = F; fk('toe' + d); G['toe' + d] = E(min(0, g('fp' + d)) * .2, 0, q * g('fy' + d))
        return G, P
    def pose(s, f, D):
        G, P = s.at(D); s.now = (G, P); pose = {k: G[k] @ s.rest[k] for k in s.order}
        for k in s.order:
            p = s.par[k]; pb = s.arm.pose.bones[k]; base = s.rest[p].T @ s.rest[k] if p else s.rest[k]; m = (pose[p] @ base).T @ pose[k] if p else base.T @ pose[k]; q = Matrix(m.tolist()).to_quaternion()
            if k in s.last and q.dot(s.last[k]) < 0: q.negate()
            s.last[k] = q; pb.rotation_quaternion = q; pb.keyframe_insert('rotation_quaternion', frame=f)
            if not p: pb.location = Vector((s.rest[k].T @ (np.asarray(D['loc'], float) * s.scale)).tolist()); pb.keyframe_insert('location', frame=f)
    def clip(s, name, N, fn, loop=True):
        a = bpy.data.actions.new(name); a.use_fake_user = True; a.use_frame_range = True; a.frame_start, a.frame_end = 1, N; ad = s.arm.animation_data or s.arm.animation_data_create(); ad.action = a; s.last = {}; low = 9
        for i in range(N): D = fn(i / N if loop else i / (N - 1)); s.pose(i + 1, D); low = min(low, min(s.now[1]['hand' + d][2] for d in 'LR'))
        print('CLIP', name, N, 'lowest wrist %.2f' % low, flush=True); return a
    # ---- ways of going
    def step(s, d, u, S, b, H, wide=0.0, heel=26, toe=12, out=8, y=0.0):
        """a foot's round: set down heel first, carried back, lifted off its toes and swung ahead"""
        q = 1 if d == 'L' else -1; B = mirx(s.J['ball'], q); u %= 1.0; yy = B[1] + y; x = B[0] + q * wide
        if u < b: v = u / b; p = lerp(-toe, 0, ss(0, .16, v)) + heel * ss(.68, 1, v); return {'f' + d: V(x, yy - S / 2 + S * v, B[2] + .02 * ss(.8, 1, v)), 'fp' + d: float(p), 'fy' + d: float(out)}
        v = (u - b) / (1 - b); e = .5 - .5 * math.cos(math.pi * v); p = lerp(heel, -toe, ss(.15, .95, v)) + heel * .5 * math.sin(math.pi * min(1, v * 1.8)); return {'f' + d: V(x + q * .02 * math.sin(math.pi * v), yy + S / 2 - S * e, B[2] + .02 * (1 - v) + H * math.sin(math.pi * v ** .8)), 'fp' + d: float(p), 'fy' + d: float(out)}
def quat_ok(): pass
# ---- the skin
def raw(f, disp=None):
    """the field's skin before it is thinned, its corners pushed by disp(p, n)"""
    g = openvdb.FloatGrid(f.far); g.copyFromArray(np.clip(f.d, -f.far, f.far).astype(F)); p, q = g.convertToQuads(0.0); s = whole(Skin.of(p * f.vox + f.lo, [tuple(t) for t in q]))
    if disp: s.normals(); s.p = s.p + s.n * np.asarray(disp(s.p, s.n))[:, None]; s.n = None
    return s
def skin(f, tris, disp=None, keep=None, smooth=0): k = raw(f, disp).thin(tris, keep); (smooth and k.relax(smooth, .3)); k.normals(); return k
def seg_d(p, P):
    """how far corners lie from a broken line, and how far along it the nearest place is"""
    P = np.asarray(P, float); best = np.full(len(p), 9e9); at = np.zeros(len(p)); n = len(P) - 1
    for i in range(n): a, d = P[i], P[i + 1] - P[i]; u = np.clip(((p - a) @ d) / (d @ d + 1e-12), 0, 1); r = np.linalg.norm(p - a - u[:, None] * d, axis=1); m = r < best; best[m] = r[m]; at[m] = (i + u[m]) / n
    return best, at
def crease(p, L):
    """furrows: (line, width, depth), deepest at their middle, a lip raised beside"""
    o = np.zeros(len(p))
    for P, w, h in L: r, u = seg_d(p, P); o += (-h * np.exp(-(r / w) ** 2) + h * .42 * np.exp(-((r - w * 1.9) / (w * 1.1)) ** 2)) * (.25 + .75 * np.sin(np.pi * np.clip(u, .02, .98)) ** .6)
    return o
def both(L): return [(q[0], *q[1:]) for q in L] + [([V(-a[0], a[1], a[2]) for a in np.asarray(q[0], float)], *q[1:]) for q in L]
def rings(p, a, b, n, w, h, seed=0, span=(0., 1.)):
    """the folds a limb has about a joint: rings across the line a to b, uneven"""
    d = b - a; L = np.linalg.norm(d); u = ((p - a) @ d) / (L * L); r = np.linalg.norm(p - a - np.clip(u, 0, 1)[:, None] * d, axis=1); wob = (noise(p[:, 0] * 9 + seed, p[:, 1] * 9, p[:, 2] * 5) - .5) * .5 / n; m = (u > span[0] - .2) & (u < span[1] + .2) & (r < L * .8); t = (u + wob - span[0]) / (span[1] - span[0]) * n; return np.where(m, -h * np.maximum(0, np.cos((t % 1) * TWO)) ** (1 / max(.05, w)) * ss(-.1, .15, t / n) * ss(1.1, .85, t / n), 0)
class Hide:
    """his skin's colours: laid like a wash, darker at its edges, with what grows and sticks on it"""
    def __init__(s, base, dark, light, warm, seed=1, k=1.0): s.b, s.d, s.l, s.w, s.seed, s.k = hx(base), hx(dark), hx(light), hx(warm), seed, k
    def __call__(s, p, n):
        o, k = s.seed * 3.7, s.k; g = fbm(p[:, 0] * 3.1 * k + o, p[:, 1] * 3.1 * k, p[:, 2] * 3.1 * k); h = fbm(p[:, 0] * 9 * k + o, p[:, 1] * 9 * k, p[:, 2] * 7 * k); c = lerp(np.broadcast_to(s.b, p.shape), s.l, (ss(.50, .60, g) * .55 + ss(.1, .9, n[:, 2]) * .22)[:, None]); c = lerp(c, s.d, (ss(.46, .36, g) * .50 + ss(-.1, -.8, n[:, 2]) * .30)[:, None]); edge = np.exp(-((g - .535) / .011) ** 2) + np.exp(-((g - .42) / .010) ** 2); c = lerp(c, s.d, (edge * .34)[:, None]); c = lerp(c, s.w, (ss(.56, .70, h) * .30)[:, None]); return c * (1 + .10 * (noise(p[:, 0] * 48 * k, p[:, 1] * 48 * k, p[:, 2] * 48 * k) - .5))[:, None]
def lichen(c, p, amt=.5, col=('#b9bd9a', '#cbb765'), k=1.0, seed=0, where=None):
    """pale crusts in round spots"""
    cell = p * 7.0 * k + seed; q = np.floor(cell); f = cell - q; best = np.full(len(p), 9.0); hue = np.zeros(len(p))
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            for l in (-1, 0, 1): a = q + V(i, j, l); r = [noise(a[:, 0] * 7.13 + e, a[:, 1] * 5.77 + e, a[:, 2] * 6.31) for e in (3.3, 17.7, 41.1)]; d = np.linalg.norm(f - V(i, j, l) - np.stack(r, 1), axis=1) + np.where(noise(a[:, 0] * 3.17 + 9.1, a[:, 1] * 4.9, a[:, 2] * 8.3) < 1 - amt, 9, 0); m = d < best; best[m] = d[m]; hue[m] = r[0][m]
    e = best + .5 * (noise(p[:, 0] * 60 * k, p[:, 1] * 60 * k, p[:, 2] * 60 * k) - .5); m = ss(.34, .26, e) * (1 if where is None else where); c = lerp(c, np.where((hue > .56)[:, None], hx(col[1]), hx(col[0])), (m * .75)[:, None]); return c
def weigh(T, p, rad, tau=.035, legs=.0):
    """each corner to the bones it lies nearest, less each bone's thickness"""
    N = T.order; D = []
    for n in N:
        if n not in rad: D.append(np.full(len(p), 9.)); continue
        a, b = T.seg[n]; d = b - a; u = np.clip(((p - a) @ d) / (d @ d), 0, 1); q = p - a - u[:, None] * d; r = rad[n]; k = np.linalg.norm(q, axis=1) - (r if np.isscalar(r) else lerp(r[0], r[1], u))
        if n[-1] in 'LR' and n[:4] != 'clav': k = k + np.maximum(0, -np.sign(a[0]) * p[:, 0] + .01) * (6 if n[:3] in ('thi', 'shi', 'foo', 'toe') else 3)
        D.append(np.maximum(k, -.025))
    D = np.array(D); W = np.exp(-(D - D.min(0)) / tau); W[W < .02] = 0; return W / W.sum(0)
def solo(T, n, p): O = np.zeros((len(T.order), len(p))); O[T.order.index(n)] = 1; return O
def mixw(T, p, **w): O = np.zeros((len(T.order), len(p))); [O.__setitem__(T.order.index(n), v) for n, v in w.items()]; return O / O.sum(0)
class Body:
    """the parts gathered: skins with their weights"""
    def __init__(s, T, seed=7): s.T, s.parts, s.R = T, [], np.random.RandomState(seed)
    def add(s, k, W): s.parts.append((k, W if not isinstance(W, str) else solo(s.T, W, k.p))); return k
    def fur(s, k, W, *a, **q): h = coat(k, W, s.R, *a, **q); s.parts.append(h); print('  fur', len(h[0].f)); return h[0]
    def done(s, out, clips):
        for q, _ in s.parts: q.p = q.p * s.T.scale
        print('parts', ' '.join(str(len(q.f)) for q, _ in s.parts)); al, A, W = bind(s.T, s.parts); [s.T.clip(*c) for c in clips]; export(s.T, out)
        import troll_pack; troll_pack.pack(os.path.abspath(out))
def sm(T, k, rad, n=5, tau=.035): return smooth_w(k, weigh(T, k.p, rad, tau), n)
# ---- the head, in centimetres from where it sits on the neck; the family's face
def head(o, hide, R):
    """o: how this one's face differs. sw, sh: skull wide, high; nose: how long; nw: how thick; ear: how big; er: how far they stand out; jow: how his cheeks hang; gaunt; age: furrows; iris; ring: a copper ring in the ear; bald. Returns [(skin, 'head' or a jaw-share)]"""
    g = lambda k, d: o.get(k, d); sw, sh, nl, nw, jo, ga, age = g('sw', 1.), g('sh', 1.), g('nose', 1.), g('nw', 1.), g('jow', 1.), g('gaunt', 0.), g('age', .6); f = Field((-27, -31, -23), (27, 17, 23 * max(1, sh)), .46); H = f.ell; out = []
    H((0, -1.5, 5.5), (11.8 * sw, 13.0, 12.0 * sh)); H((0, 2.5, -2), (9.5 * sw, 10, 10), 4); H((0, -9.0, 9.0), (9.2 * sw, 5.6, 5.4 * sh), 3)
    for s in (-1, 1):
        f.chain([(s * 11.2 * sw, -4.5, 5.6), (s * 8.2 * sw, -11.0, 7.0), (s * 3.6, -14.3, 6.0), (0, -14.2, 5.0)], [1.7, 2.7, 3.0, 2.5], 2.2)      # the brow, a hood over the eyes
        H((s * 7.6 * sw, -9.4, -.6), (4.3 - ga * .8, 4.6 - ga, 3.6), 2.6); H((s * 8.0 * sw, -6.4, -7.6), (3.9 * jo - ga, 5.4, 5.4 * jo), 3)
        f.chain([(s * 10.2 * sw, -1.0, -4.5), (s * 8.4 * sw, -7.0, -11.0), (s * 3.8, -12.8, -13.2), (0, -14.0, -13.6)], [2.9, 3.1 * jo, 3.0, 2.8], 2.6)
    H((0, -10.2, -6.0), (8.0 * sw, 5.8, 4.8), 2.6)
    if ga: [H((s * 9.4 * sw, -8.6, -5.0), (2.4, 4.5, 3.0), 2.4, None, True) for s in (-1, 1)]
    for s in (-1, 1): H((s * 5.5 * sw, -14.6, 2.7), (3.1, 3.4, 2.1), 1.3, rot(0, 0, s * .35), True)
    N = [(0, -13.2, 6.4), (0, -17.4 - .7 * nl, 3.6), (0, -19.6 - 1.0 * nl, -1.6 * nl), (0, -19.6 - 1.2 * nl, -6.6 * nl)]; tip = V(0, -18.9 - 1.3 * nl, -9.2 * nl); f.chain(N, [2.3 * nw, 2.15 * nw, 2.2 * nw, 2.7 * nw], 1.4); H((0, -18.6 - .9 * nl, 2.6), (2.5 * nw, 2.0, 2.4), 1.2); H(tip, (3.7 * nw, 3.5 * nw, 3.9 * nw), 1.3); H(tip + V(.5, -1.4, 1.0) * nw, (2.3 * nw, 2.1 * nw, 2.2 * nw), 1.0)
    H((0, -15.4, -1.2), (2.3 * nw, 4.8, 5.4), 2.0)
    for s in (-1, 1): H(tip + V(s * 3.0, 1.9, .9) * nw, (1.9 * nw, 2.7 * nw, 2.1 * nw), .7); H(tip + V(s * 2.2, .6, -3.3) * nw, (1.0 * nw, 1.6 * nw, 1.5 * nw), .5, None, True)
    M = [(-8.6 * sw, -9.4, -10.4), (-5.6, -14.2, -8.6), (-2, -16.0, -7.9), (2, -16.0, -7.9), (5.6, -14.2, -8.6), (8.6 * sw, -9.4, -10.4)]; f.chain([V(*q) + V(0, .3, -1.7) for q in M], [.6, 1.25, 1.45, 1.45, 1.25, .6], 1.0); f.chain([V(*q) + V(0, .6, 1.4) for q in M], [.5, 1.1, 1.2, 1.2, 1.1, .5], 1.1); f.chain([V(*q) + V(0, -.5, 0) for q in M], [.30, .62, .70, .70, .62, .30], .45, cut=True)
    for s in (-1, 1): H((s * 5.15 * sw, -11.7, 2.75), (2.55, 2.45, 2.35), .5); H((s * 5.3 * sw, -14.1, 2.35), (2.0, 1.7, .60), .22, rot(0, s * .20, s * .28), True)      # the lids, and the slit between them
    es, eo, dr = g('ear', 1.), g('er', 1.), g('droop', 0.)
    for s in (-1, 1):
        P = [V(s * 10.2 * sw, 0, 2.6), V(s * (12.6 * sw + 2.6 * eo), 1.6, 4.4), V(s * (13.2 * sw + 6.2 * eo * es), 3.6, 4.6 + 2.4 * es - dr * 4), V(s * (13.4 * sw + 9.6 * eo * es), 5.6, 3.6 + 5.0 * es - dr * 12)]; f.chain(P, [2.4, 4.3 * es, 3.7 * es, .7], 1.5, flat=.34, up=(s * -.25, -1, .05)); f.chain([P[1] + V(s * .6, -1.6 * es, -.4), P[2] + V(-s * .3, -1.35 * es, -.6), lerp(P[2], P[3], .55) + V(0, -.8, -.6)], [1.7 * es, 2.0 * es, .5], .7, flat=.5, up=(0, -1, 0), cut=True); f.chain([P[0] + V(s * .9, .2, -1), P[1] + V(-s * .4, .2, -4.6 * es), P[1] + V(-s * .9, 0, -6.6 * es)], [1.5, 1.35, 1.25], 1.2, flat=.6, up=(0, -1, 0))
    for _ in range(int(g('warts', 9))): a, b = R.uniform(-1.35, 1.35), R.uniform(-.75, .95); q = V(math.sin(a) * 13 * sw * math.cos(b), -math.cos(a) * 15 * math.cos(b) - 1, 4 + 13 * math.sin(b)); r = R.uniform(.45, 1.05); t = np.linspace(.35, 1.25, 80)[:, None] * (q - V(0, 0, 2)) + V(0, 0, 2); v = f.at(t); i = np.nonzero(v > 0)[0]; len(i) and f.ell(t[i[0]], (r, r, r * .9), .35)
    Fz = [([(-9 * sw, -9.0, 10.6 + i * 2.2 * sh), (-4, -13.2 + i * .9, 10.2 + i * 2.3 * sh), (0, -14.0 + i * .95, 9.5 + i * 2.35 * sh), (4, -13.2 + i * .9, 10.2 + i * 2.3 * sh), (9 * sw, -9.0, 10.6 + i * 2.2 * sh)], .62, .62 * age) for i in range(3)]
    L = [([(3.4, -15.4, -3.6), (6.6, -12.8, -6.6), (9.0, -9.4, -11.6)], .75, .95 * age), ([(3.0, -14.4, .2), (5.8, -13.6, -.5), (8.8 * sw, -10.4, .8)], .55, .62 * age), ([(3.2, -13.9, -1.0), (6.0, -13.1, -2.1), (8.6 * sw, -10.4, -1.2)], .5, .45 * age), ([(8.6 * sw, -9.8, 2.6), (10.8 * sw, -6.4, 3.4)], .42, .5 * age), ([(8.6 * sw, -9.8, 2.0), (10.9 * sw, -6.2, 1.2)], .42, .5 * age), ([(1.5, -14.2, 9.6), (1.2, -15.9, 5.8)], .5, .7 * age), ([(10.6 * sw, -3.4, -3), (9.8 * sw, -5.5, -9)], .8, .8 * age), ([(5.2, -13.6, -13.0), (7.6, -10.6, -13.4)], .6, .6 * age), ([(9.8 * sw, -7.2, -2.6), (9.4 * sw, -8.0, -7.4), (8.2 * sw, -9.6, -11)], .7, .7 * age)]
    def disp(p, n):
        z = p[:, 2]; x = np.abs(p[:, 0]); d = crease(p, Fz + both(L)); nose = np.exp(-(p[:, 0] / 3.6) ** 2) * ss(-16.2, -18.0, p[:, 1]); d -= .30 * age * nose * np.maximum(0, np.sin(z * 2.3 + p[:, 0] * .4)) ** 2 * ss(5, 2, z) * ss(-7 * nl, -3 * nl, z); return d + .34 * (fbm(p[:, 0] * .33, p[:, 1] * .33, p[:, 2] * .33) - .5) * 2 + .10 * (noise(p[:, 0] * 1.9, p[:, 1] * 1.9, p[:, 2] * 1.9) - .5)
    front = lambda p: ss(-6, -12, p[:, 1]) * .8 + ss(12 * sw, 15 * sw, np.abs(p[:, 0])) * .3
    k = skin(f, g('tris', 5400), disp, front); p, n = k.p, k.n; x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; c = hide(p * .02 + 5, n); spot = lambda cx, cy, cz, r: np.exp(-(((x - cx) / r[0]) ** 2 + ((y - cy) / r[1]) ** 2 + ((z - cz) / r[2]) ** 2))[:, None]
    ruddy = hx(g('ruddy', '#9a6a52')); c = lerp(c, ruddy, spot(0, tip[1] - 1, tip[2], (4.6 * nw, 4.4, 5.0 * nw)) * .62); c = lerp(c, ruddy, spot(7.6, -11, -1.5, (3, 4, 2.4)) * .30); ea = (ss(13.4 * sw, 15.5 * sw, x) * ss(.1, -.6, n[:, 1]))[:, None]; c = lerp(c, ruddy * .9, ea * .5); c = lerp(c, hide.d * .62, spot(5.3 * sw, -13.6, 2.6, (3.1, 2.6, 2.1)) * .85)
    md = seg_d(p, [V(*q) + V(0, -.5, 0) for q in M])[0]; mz = np.interp(x, [0, 2, 5.6, 8.6 * sw], [-7.9, -7.9, -8.6, -10.4]); lip = ss(2.4, 1.2, md) * ss(8.8 * sw, 7, x); c = lerp(c, ruddy * .72, (lip * .45)[:, None]); c = lerp(c, hx('#1e1110'), (ss(1.0, .62, md) * .9)[:, None]); fd = np.clip(-crease(p, [(P, w * 1.15, h) for P, w, h in Fz + both(L)]) / .6, 0, 1); c = lerp(c, hide.d * .7, (fd * .62)[:, None]); k.c = c; k.shade(f, 2.4, (.50, .44, .47), .10); far = f
    # the jaw: what lies under the mouth's line and before the ears
    jaw = ss(1.0, -1.2, z - mz) * ss(-1.0, -5.5, y) * np.where((x < 5.2 * nw) & (y < -17.4), 0, 1); out.append((k, jaw))
    for s in (-1, 1): L_ = beye((s * 5.15 * sw, -11.95, 2.55), 2.05, (s * .10, -1, -.05), g('iris', '#4a3018'), .50, 6, 10); out += [(q, None) for q in L_]
    for q, l, r in ((5.0, 2.3, .62), (-3.4, 1.9, .55), (-6.6, 1.5, .5), (2.4, 1.2, .5)): a = V(q, -14.8 + abs(q) * .18, -9.5); out.append((tube([a, a + V(.15, -.45, l * .55), a + V(.05, -.2, l)], [r, r * .82, r * .25], 6, 4, lambda t, _, p: lerp(hx('#7b6a45'), hx('#c9bb92'), ss(0, .7, t)[:, None])), 1.0))
    if g('ring', 0):
        for s in (-1, 1): c0 = V(s * (12.2 * sw + 2.6 * eo - .9), 1.4, 4.4 - 6.4 * es - 1.0); a = np.linspace(0, TWO, 15); out.append((tube([c0 + V(math.sin(u) * .5 * s, math.sin(u) * 1.5, math.cos(u) * 1.7) for u in a], [.32, .32], 6, 14, lambda t, _, p: lerp(hx('#8a4a22'), hx('#e29a58'), ss(.45, .9, noise(p[:, 0] * 2, p[:, 1] * 2, p[:, 2] * 2))[:, None])), None))
    # the brows: rough tufts that hang over the eyes
    bc = g('brow', (hx('#4a3d30'), hx('#8d7c62'))); bl = g('browl', 1.)
    for s in (-1, 1):
        for i in range(26): u = i / 25; q = V(s * lerp(2.4, 10.8 * sw, u), np.interp(u, [0, .35, .7, 1], [-16.2, -16.6, -13.6, -7.0]), np.interp(u, [0, .5, 1], [5.6, 7.6, 6.2]) + R.uniform(-.7, .7)); e = V(s * (.25 + u * 1.0) + R.uniform(-.3, .3), -.65 + u * .35, -.62 - .35 * R.rand()) * bl * R.uniform(2.6, 5.0) * (1 - .38 * math.exp(-((u - .36) / .16) ** 2)); h = lock([q + V(0, 1.2, .5), q + e * .35 + V(0, -.7, .5), q + e * .75, q + e + V(0, .5, -.6)], [.35, .62, .42, .04], [.2, .26, .18, .03], (0, -1, .4), 4, .4, 4); h.paint(lerp(bc[0], bc[1], R.uniform(0, 1))); out.append((h, None))
    return out, far, dict(tip=tip, ear=[V(s * (12.6 * sw + 2.6 * eo), 1.6, 4.4) for s in (1, -1)])
def set_head(B, H, at, k, tilt=0.0, keep=None):
    """the head's pieces laid on the neck: k metres a centimetre"""
    T = B.T; M = E(tilt); r = []
    for q, w in H: q.n = None if q.n is None else q.n @ M.T; q.p = (q.p * k) @ M.T + np.asarray(at, float); jw = np.zeros(len(q.p)) if w is None else np.broadcast_to(np.asarray(w, float), (len(q.p),)); r.append(B.add(q, mixw(T, q.p, head=1 - jw + 1e-6, jaw=jw + 1e-6)))
    return r, (lambda p: (np.asarray(p, float) * k) @ M.T + np.asarray(at, float))
def mane(B, roots, fall, ln, w, col, bone='head', R=None, seg=7, up=None, sag=.5, wav=.10, th=.45, wt=None):
    """long locks from roots, along fall, sinking as they go; col: two colours. roots, w and ln in metres"""
    seg = max(3, seg - 2)
    R = R or B.R; T = B.T; a = [np.asarray(q, float) for q in roots]; L = []
    for i, p in enumerate(a):
        d = unit(np.asarray(fall(p) if callable(fall) else fall, float)); l = ln * R.uniform(.7, 1.2); s = unit(np.cross(d, V(.1, .9, .3))); x = R.uniform(-1, 1) * wav * l; P = [p - d * l * .06, p + d * l * .30 + s * x * .5, p + d * l * .62 + V(0, 0, -sag * l * .14) - s * x, p + d * l * .85 + V(0, 0, -sag * l * .36) + s * x * .3, p + d * l + V(0, 0, -sag * l * .55)]; u = up(p) if up else unit(V(p[0], p[1] * .6, .15)); q = lock(P, [w * .5, w, w * .85, w * .5, w * .04], [w * th * .6, w * th, w * th * .8, w * th * .5, .002], u, seg, .4, 5); t = np.repeat(np.linspace(0, 1, seg + 1), 5)[:, None]; q.c = np.clip(lerp(col[0], col[1], np.clip(t * .8 + R.uniform(-.25, .35), 0, 1)) * R.uniform(.88, 1.1), 0, 1); L.append(q)
    k = join(L); B.parts.append((k, wt(k.p) if wt else solo(T, bone, k.p))); return k
# ---- the hand: huge, three fingers and a thumb, knotted joints, black nails. Built hanging, thumb forward, its back outward
def hand(B, hide, fat=1.0, nail='#1d1714', tris=2100, hairy=None, cuff=1.0, spread=1.0, tone=1.0):
    T, J, size = B.T, B.T.J, B.T.hand; f = Field((-.34, -.52, -1.24), (.34, .42, .34), .0135); H = f.ell; w = fat
    f.limb((0, 0, .26), (0, 0, -.02), .060 * cuff, .110 * cuff, .0, flat=.88, up=(1, 0, 0)); f.box((.004, .0, -.20), (.078 * w, .165 * w, .17), None, .07, .07); H((.022, .0, -.33), (.075 * w, .175 * w, .085), .05); H((-.055, .11 * w, -.17), (.062, .07, .13), .05); H((-.05, -.10 * w, -.13), (.072, .08, .11), .05)
    Fg, nails = [], []
    for i, (y, L, r) in enumerate([(-.118, .92, .070), (.006, 1.0, .073), (.126, .84, .064)]):
        y *= spread; r *= w; a = V(.012, y * .92, -.34); d1, d2, d3 = (unit(V(-c, (y * .32 - .012) * e, -1)) for c, e in ((.10, 1), (.34, .6), (.62, .2))); b = a + d1 * .235 * L; c = b + d2 * .175 * L; e = c + d3 * .115 * L; f.limb(a, b, r * 1.06, r * .92, .035); f.limb(b, c, r * .96, r * .88, .010); f.limb(c, e, r * .94, r * .80, .010); H(a + V(.036 * w, 0, .008), (r * .80, r * .98, r * .95), .022); H(b + V(.020 * w, 0, 0), (r * .92, r * 1.08, r * .80), .016); H(c + V(.014 * w, 0, 0), (r * .86, r * 1.02, r * .70), .014); H(b + V(-.05, 0, .10 * L), (r * .55, r * .80, r * 1.1), .02); f.limb((.05 * w, y * .35, -.06), a + V(.055 * w, 0, .03), .014, .024, .03); Fg.append((a, b, c, e)); nails.append((e, d3, r))
    t0, t1, t2, t3 = V(-.02, -.11 * w, -.07), V(-.055, -.245 * w, -.19), V(-.085, -.300 * w, -.345), V(-.105, -.305 * w, -.455); r = .072 * w; f.limb(t0, t1, r * 1.15, r, .05); f.limb(t1, t2, r, r * .92, .012); f.limb(t2, t3, r * .96, r * .80, .010); H(t2 + V(.012, -.014, 0), (r * .95, r * .95, r * .78), .014); nails.append((t3, unit(t3 - t2), r))
    j = [q for g in Fg for q in g[1:3]] + [t2]
    def disp(p, n):
        d = .008 * (fbm(p[:, 0] * 11, p[:, 1] * 11, p[:, 2] * 11) - .5) * 2
        for q in j: r = np.linalg.norm(p - q, axis=1); d -= .0085 * np.maximum(0, np.cos((p[:, 2] - q[2]) * 95)) * np.exp(-(r / .085) ** 2) * ss(-.2, .5, n[:, 0])
        for z in (-.215, -.262): d -= .012 * np.exp(-((p[:, 2] - z - .06 * p[:, 1]) / .012) ** 2) * ss(-.3, -.8, n[:, 0])
        return d - .010 * np.exp(-((p[:, 2] - .02) / .014) ** 2) - .008 * np.exp(-((p[:, 2] - .075) / .013) ** 2)
    k = skin(f, tris, disp); p, n = k.p, k.n; kn = sum(np.exp(-(np.linalg.norm(p - q - V(.03, 0, 0), axis=1) / .062) ** 2) for q in j + [g[0] for g in Fg]); hd = hide(p * .30 + 11, n); hd = lerp(hd, hide.w, (np.clip(kn, 0, 1) * .45)[:, None]); hd = lerp(hd, hide.d, (ss(-.40, -1.0, p[:, 2]) * .38)[:, None]); hd = lerp(hd, hide.l, (ss(-.2, -.8, n[:, 0]) * .20)[:, None]); k.c = np.clip(hd * tone, 0, 1); k.shade(f, .06, (.48, .43, .46), .06); P = [k]
    fing = np.zeros((3, len(p))); m1 = lerp(Fg[1][0], Fg[1][3], .52)[2]; th = ss(.055, -.02, seg_d(p, [t1, t2, t3])[0] - .055 * w) * ss(-.05, -.16, p[:, 2]); fing[0] = ss(-.32, -.42, p[:, 2]) * (1 - th); fing[1] = fing[0] * ss(m1 + .05, m1 - .05, p[:, 2]); fing[0] -= fing[1]; fing[2] = th; WW = [(k, fing)]
    for i, (e, d, r) in enumerate(nails):
        up_ = unit(V(1, 0, 0) - d * d[0]) if i < 3 else unit(V(.75, -.6, 0) - d * (V(.75, -.6, 0) @ d)); sd = np.cross(d, up_); q = ball((0, 0, 0), (1, 1, 1), 3 + i, hx(nail), 7, 5, .05, 0); q.p = e + np.outer(q.p[:, 0], sd) * r * .74 + np.outer(q.p[:, 1], d) * r * .92 + np.outer(q.p[:, 2], up_) * r * .42 + up_ * r * .48 + d * r * .42; q.n = None; q.c = np.clip(lerp(hx(nail), hx('#5b4a3a'), (ss(-.2, -1, (q.p - e) @ d / r) * .8)[:, None]), 0, 1); q.normals(); u = np.zeros((3, len(q.p))); u[1 if i < 3 else 2] = 1; WW.append((q, u))
    M = T.hm; res = []
    for q, fg in WW:
        for sd, d in ((1, 'L'), (-1, 'R')):
            m = Skin((q.p * size) @ M.T + J['wr'], q.f.copy()); m.c = q.c.copy(); m.n = q.n @ M.T
            if sd < 0: m.p = m.p * V(-1, 1, 1); m.n = m.n * V(-1, 1, 1); m.f = m.f[:, ::-1]
            a, b, t = fg; W = mixw(T, m.p, **{'hand' + d: np.clip(1 - a - b - t, 0, 1), 'fing' + d: a, 'fing2' + d: b, 'thumb' + d: t}); B.add(m, W); res.append((m, W))
    if hairy:       # hair on the back of the hand and the wrist
        for m, W in res[:2]: B.fur(m, W, *hairy)
    return res
def foot(B, hide, size, w=1.0, nail='#1d1714', tris=1300):
    """a broad flat foot, three thick toes, folds over the instep. size: its length; it lies from the heel to the toes under the ankle"""
    T, J = B.T, B.T.J; f = Field((-.42, -.72, -.02), (.42, .46, .62), .0165); H = f.ell; ank = J['ank']; fw = unit((J['toe'] - ank) * V(1, 1, 0)); H((0, .16, .13), (.17 * w, .20, .15)); f.chain([(0, .03, .50), (0, .02, .30), (0, -.08, .20), (0, -.25, .13)], [.165 * w, .170 * w, .17 * w, .13], .06, flat=1.05); H((0, -.27, .085), (.255 * w, .20, .105), .06); toes = [(-.165, -.50, .098), (.018, -.53, .092), (.180, -.46, .080)]
    for x, y, r in toes: f.limb((x * .75 * w, -.27, .09), (x * w, y, r * .86), r * .95, r, .03); H((x * w, y - .02, r * .95), (r * 1.04, r * 1.05, r * .90), .02)
    f.d = np.maximum(f.d, np.broadcast_to(-f.grid()[3], f.d.shape)).astype(F); disp = lambda p, n: .012 * (fbm(p[:, 0] * 8, p[:, 1] * 8, p[:, 2] * 8) - .5) * 2 - .014 * np.maximum(0, np.cos((p[:, 2] + p[:, 1] * .55) * 62)) ** 2 * np.exp(-(((p[:, 1] + .10) / .16) ** 2 + ((p[:, 2] - .26) / .13) ** 2)) - .012 * np.maximum(0, np.cos(p[:, 1] * 80)) ** 3 * ss(-.36, -.40, p[:, 1]) * ss(.05, .5, n[:, 2]) * (p[:, 2] > .05)
    k = skin(f, tris, lambda p, n: disp(p, n) * ss(0, .03, p[:, 2])); p, n = k.p, k.n; c = hide(p * .4 + 21, n); c = lerp(c, hx('#4b3c2e'), (ss(.12, .0, p[:, 2]) * (.45 + .5 * fbm(p[:, 0] * 9, p[:, 1] * 9, p[:, 2] * 9)))[:, None]); k.c = c; k.shade(f, .07, (.50, .45, .46), .05); P = [k]
    for x, y, r in toes: q = ball((x * w, y - r * .78, r * 1.22), (r * .72, r * .62, r * .34), 5, hx(nail), 7, 4, .05, 0); q.c = np.broadcast_to(hx(nail) * 1.25, q.p.shape).copy(); q.normals(); P.append(q)
    y = -fw; M = np.stack([np.cross(y, V(0, 0, 1)), y, V(0, 0, 1)], 1); res = []
    for q in P:
        for sd, d in ((1, 'L'), (-1, 'R')):
            m = Skin((q.p * size) @ M.T + V(ank[0], ank[1], 0), q.f.copy()); m.c = q.c.copy(); m.n = q.n @ M.T
            if sd < 0: m.p = m.p * V(-1, 1, 1); m.n = m.n * V(-1, 1, 1); m.f = m.f[:, ::-1]
            t = ss(-.30, -.42, q.p[:, 1]); a = ss(.30, .46, q.p[:, 2]) * (1 - t); W = mixw(T, m.p, **{'foot' + d: 1 - t - a, 'toe' + d: t, 'shin' + d: a}); B.add(m, W); res.append((m, W))
    return res
# ---- cloth and hide worn: a shell over the body where region(X, Y, Z) is under nought
def shell(f, off, region, tris, paint, folds=None, rag=0.0, ragf=9.0, seed=0, keep=None):
    g = Field.__new__(Field); g.__dict__.update(f.__dict__); X, Y, Z = np.meshgrid(*f.ax, indexing='ij', sparse=True); r = region(X, Y, Z)
    if rag: a = np.arctan2(X, -Y); r = r + rag * (np.abs(noise(a * ragf + seed, 1.7) - .5) * 2 + .35 * noise(a * ragf * 3.1 + seed, 5.1))
    g.d = np.maximum(f.d - off, r).astype(F); k = skin(g, tris, folds, keep); k.c = np.clip(paint(k.p, k.n), 0, 1); k.shade(g, .06, (.50, .44, .46), .08); return k, g
def moss(k, c, where, cols=('#303f1f', '#59692f')):
    """moss on what faces up, in cushions"""
    p, n = k.p, k.n; h = fbm(p[:, 0] * 8 + 2, p[:, 1] * 8, p[:, 2] * 8); m = np.clip(where(p, n) * ss(.52, .60, h + .16 * n[:, 2]), 0, 1); return lerp(c, lerp(hx(cols[0]), hx(cols[1]), ss(.40, .66, fbm(p[:, 0] * 22, p[:, 1] * 22, p[:, 2] * 22))[:, None]), m[:, None]), m
def birch(at, h, R, lean=(.10, .05), n=70):
    """a little birch grown out of him"""
    a = V(*at); P = [a - V(0, 0, h * .08), a + V(lean[0] * .3, lean[1] * .3, .35) * h, a + V(lean[0] * .8, lean[1], .7) * h, a + V(lean[0] * 1.2, lean[1] * 1.6, 1.0) * h]; bark = lambda t, _, p: lerp(hx('#e8e2d2'), hx('#3a322b'), (ss(.60, .66, noise(p[:, 0] * 30, p[:, 1] * 30, p[:, 2] * 260 / (h * 6))) * .8 + ss(.12, 0, t) * .5).clip(0, 1)[:, None]); L = [tube(P, [h * .032, h * .024, h * .016, h * .006], 6, 8, bark)]; tips = []
    for i in range(7): u = .42 + .55 * i / 6; q = spline(P, u); g = i * 2.4; e = q + V(math.cos(g), math.sin(g), .55) * h * (.34 - .20 * u); L.append(tube([q, lerp(q, e, .5) + V(0, 0, .02 * h), e], [h * .010, h * .007, h * .003], 4, 3, hx('#5a4636'))); tips += [(lerp(q, e, v), unit(e - q)) for v in (.45, .7, .9, 1)]
    j = R.randint(0, len(tips), n); Q = np.array([tips[i][0] for i in j]) + R.normal(size=(n, 3)) * h * .045; D = np.array([tips[i][1] for i in j]) + R.normal(size=(n, 3)) * .8 + V(0, 0, -.3); N = R.normal(size=(n, 3)) * .5 + V(0, 0, 1); L.append(cards(Q, D, N, h * .085, h * .12, lerp(hx('#5f8a2c'), hx('#a9c752'), R.rand(n)[:, None]), 0)); return join(L)
# ---- what the kinds have alike below the head
def limbs(f, T, ua=(.20, .17, .14), fo=(.14, .165, .085), th=(.20, .15), ca=(.145, .10), bony=0.0):
    """arms and legs on the field, along the bones; returns how thick each bone is, for the weights"""
    J = T.J
    for s in (-1, 1):
        m = lambda k: mirx(J[k], s); sh, el, wr, hi, kn, an = (m(k) for k in ('sh', 'el', 'wr', 'hip', 'kne', 'ank')); H = f.ell; bk = V(0, 1, 0); f.chain([sh, lerp(sh, el, .5) + V(0, -.012, 0), el], ua, .07); H(lerp(sh, el, .42) + V(0, ua[1] * .35, 0), (ua[1] * .62, ua[1] * .75, ua[1] * 1.25), .06); H(el + bk * ua[2] * .25, (ua[2] * .84, ua[2] * .92, ua[2] * .88), .04)
        f.chain([el, lerp(el, wr, .36), lerp(el, wr, .7), wr], [fo[0], fo[1], lerp(fo[1], fo[2], .55), fo[2]], .05); f.chain([hi, lerp(hi, kn, .5), kn], [th[0], lerp(th[0], th[1], .45), th[1]], .08); H(kn + V(0, -th[1] * .34, .01), (th[1] * .80, th[1] * .66, th[1] * .82), .04); f.chain([kn, lerp(kn, an, .4) + bk * ca[0] * .30, an], [th[1] * .92, ca[0], ca[1]], .05)
    r = {}
    for d in 'LR': r.update({'arm' + d: (ua[0], ua[2]), 'fore' + d: (fo[1], fo[2]), 'hand' + d: fo[2] * .9, 'thigh' + d: (th[0], th[1]), 'shin' + d: (ca[0], ca[1]), 'foot' + d: ca[1], 'clav' + d: ua[0] * .8})
    return r
def creases(T, h=.010, legs=True):
    """the folds at his elbows, wrists and knees"""
    return lambda p: sum(rings(p, mirx(T.J[a], s), mirx(T.J[b], s), n, .5, h, i, sp) for s in (-1, 1) for i, (a, b, n, sp) in enumerate((('sh', 'el', 3, (.72, 1.05)), ('el', 'wr', 3, (.70, 1.0)), ('hip', 'kne', 2, (.72, 1.0)))[:3 if legs else 2]))
def two(a, b, g=1.6): return lambda R: lambda P, N, c: lerp(hx(a), hx(b), (R.rand(len(P)) ** g)[:, None])
def beard(B, head_at, n, ln, w, col, R, x=(-8.5, 8.5), sag=.4, wav=.12, low=None):
    """locks from the jaw's edge and the chin, hanging"""
    L = []
    for i in range(n): u = R.uniform(-1, 1); v = R.rand(); L.append(head_at((u * 9.2, -14.6 + 6.5 * abs(u) ** 1.7 + v * 2.5, -11.6 + 3.4 * abs(u) ** 1.5 - v * 1.5)))
    return mane(B, L, lambda p: V(p[0] * .2, .20, -1), ln, w, col, 'jaw', R, 6, lambda p: V(p[0] * .6, -1, .1), sag, wav, .42)
