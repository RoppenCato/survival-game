"""The four-legged beasts' own rig, coat and way of going (2026-12-27), after the studio's (art/build/quad_build.py: the same bones by the same
names, the same two-bone legs whose feet stay where they are put), with what a beast seen close needs besides: a jaw, ears, a tail of
two joints, and a paw that stays flat while the leg goes over it. beasts1.py builds on it."""
from kit import *
from man import whole
from out import tube, ball
RX = lambda d: Matrix.Rotation(math.radians(d), 3, 'X'); RY = lambda d: Matrix.Rotation(math.radians(d), 3, 'Y'); RZ = lambda d: Matrix.Rotation(math.radians(d), 3, 'Z'); TWO = 2 * math.pi
def ang(p, q): return math.atan2(-(q[0] - p[0]), -(q[1] - p[1]))
def K(p, *k):
    """a value along keys (time, value), eased from one to the next"""
    if p <= k[0][0]: return k[0][1]
    for (a, u), (b, v) in zip(k, k[1:]):
        if p <= b: t = (p - a) / (b - a); return u + (v - u) * t * t * (3 - 2 * t)
    return k[-1][1]
def per(keys):
    """a smooth closed curve through (phase, value)"""
    k = sorted(keys); n = len(k); P = np.array([q[0] - 1 for q in k] + [q[0] for q in k] + [q[0] + 1 for q in k]); Q = np.array([q[1] for q in k] * 3, float); M = np.gradient(Q, P)
    def f(t):
        t = t % 1; i = int(np.searchsorted(P, t, side='right')) - 1; h = P[i + 1] - P[i]; u = (t - P[i]) / h; return (2 * u ** 3 - 3 * u * u + 1) * Q[i] + (u ** 3 - 2 * u * u + u) * h * M[i] + (-2 * u ** 3 + 3 * u * u) * Q[i + 1] + (u ** 3 - u * u) * h * M[i + 1]
    return f
class Quad:
    """spec: body, hips, chest: pivots (y, z); neck, head, jaw, tail: points (y, z); hind, front: hip, knee, ankle, ball, toe; hx, fx: how far out; ears, eyes: (x, y, z) root [and tip]"""
    def __init__(s, S):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.S = S; s.sc = bpy.context.scene; s.sc.render.fps = 30; a = bpy.data.armatures.new('rig'); s.arm = bpy.data.objects.new('rig', a); s.sc.collection.objects.link(s.arm); bpy.context.view_layer.objects.active = s.arm; s.arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); E = a.edit_bones
        def bone(n, h, t, par=None):
            b = E.new(n); b.head = Vector(h); b.tail = Vector(t)
            if par: b.parent = E[par]
        q = lambda p, x=0.0: (x, p[0], p[1]); s.piv = {k: Vector(q(S[k])) for k in ('body', 'hips', 'chest')}
        bone('root', (0, 0, 0), (0, .2, 0)); bone('body', s.piv['body'], s.piv['body'] + Vector((0, 0, .15)), 'root'); bone('hips', s.piv['hips'], s.piv['hips'] + Vector((0, .25, 0)), 'body'); bone('chest', s.piv['chest'], s.piv['chest'] + Vector((0, -.25, 0)), 'body'); bone('neck', q(S['neck'][0]), q(S['neck'][1]), 'chest'); bone('head', q(S['head'][0]), q(S['head'][1]), 'neck')
        if 'jaw' in S: bone('jaw', q(S['jaw'][0]), q(S['jaw'][1]), 'head')
        T = S['tail']; bone('tail', q(T[0]), q(T[1]), 'hips'); s.tail2 = len(T) > 2
        if s.tail2: bone('tail2', q(T[1]), q(T[2]), 'tail')
        for d, sx in (('L', 1), ('R', -1)):
            for nm in ('ear', 'eye'):
                if nm in S: h, t = S[nm]; bone(nm + '.' + d, (h[0] * sx, h[1], h[2]), (t[0] * sx, t[1], t[2]), 'head')
            if 'wing' in S: h, t = S['wing']; bone('wing.' + d, (h[0] * sx, h[1], h[2]), (t[0] * sx, t[1], t[2]), 'chest')
        s.legs = {}
        for d, sx in (('L', 1), ('R', -1)):
            for kind, J, x, par in (('h', S.get('hind'), S.get('hx'), 'hips'), ('f', S.get('front'), S.get('fx'), 'chest')):
                if not J: continue
                n = kind + d; P = [q(p, sx * x) for p in J]; bone(n + '_up', P[0], P[1], par); bone(n + '_lo', P[1], P[2], n + '_up'); bone(n + '_ft', P[2], P[3], n + '_lo')
                if len(J) > 4: bone(n + '_to', P[3], P[4], n + '_ft')
                s.legs[n] = {'kind': kind, 'x': sx * x, 'J': J, 'parent': par, 'len': [math.hypot(J[i + 1][0] - J[i][0], J[i + 1][1] - J[i][1]) for i in range(3)], 'rest': [ang(J[i], J[i + 1]) for i in range(3)]}
        bpy.ops.object.mode_set(mode='OBJECT'); s.last = {}; s.rest = {b.name: b.matrix_local.to_3x3() for b in a.bones}; s.JB = {b.name: (np.array(b.head_local), np.array(b.tail_local)) for b in a.bones}
        for pb in s.arm.pose.bones: pb.rotation_mode = 'QUATERNION'
    # ---- posing
    def turn(s, n, R, f):
        if n not in s.rest: return
        pb = s.arm.pose.bones[n]; B = s.rest[n]; q = (B.inverted() @ R @ B).to_quaternion()
        if n in s.last and q.dot(s.last[n]) < 0: q.negate()
        s.last[n] = q; pb.rotation_quaternion = q; pb.keyframe_insert('rotation_quaternion', frame=f)
    def solve(s, L, t, can, bend):
        """the leg in its own plane: where the ball of the foot is to be, how the cannon stands; gives the three bones' turns (degrees, forward over nought)"""
        l1, l2, l3 = L['len']; r1, r2, r3 = L['rest']; J = L['J'][0]; ay, az = t[0] + math.sin(can) * l3, t[1] + math.cos(can) * l3; dy, dz = ay - J[0], az - J[1]; d = max(abs(l1 - l2) + .004, min((l1 + l2) * .998, math.hypot(dy, dz))); a = math.atan2(-dy, -dz)
        t1 = a + bend * math.acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))); ky, kz = J[0] - math.sin(t1) * l1, J[1] - math.cos(t1) * l1; ey, ez = J[0] - math.sin(a) * d, J[1] - math.cos(a) * d; t2 = math.atan2(-(ey - ky), -(ez - kz))
        W = lambda x: (x + 180) % 360 - 180; return [W(math.degrees(v)) for v in (t1 - r1, (t2 - r2) - (t1 - r1), (can - r3) - (t2 - r2))]
    def pose(s, f, P):
        """P: loc, pitch (front down), roll, yaw of the body; hips, chest (pitch; _yaw); neck, head (pitch; _yaw, head_roll); reach (the neck put out, metres); jaw (open), ears (back), tail, tail2 (up over nought: + lifts), wag;
        legs {n: ('w', y, z, cannon off its rest, paw's pitch in the world) or ('l', ...) the same in the body's own space, or ('fk', d1, d2, d3, paw), or ('mix', one, an fk, how far over)}; splay {n: how far the leg swings out, held ahead; hung down}"""
        g = P.get; loc = Vector(g('loc', (0, 0, 0))); bp = g('pitch', 0.); Rb = RZ(g('yaw', 0.)) @ RY(g('roll', 0.)) @ RX(bp); pb = s.arm.pose.bones['body']; pb.location = s.rest['body'].inverted() @ loc; pb.keyframe_insert('location', frame=f); s.turn('body', Rb, f)
        ab = lambda p, R, l=Vector((0, 0, 0)): Matrix.Translation(l) @ Matrix.Translation(p) @ R.to_4x4() @ Matrix.Translation(-p); Mb = ab(s.piv['body'], Rb, loc); Mp = {}
        for n in ('hips', 'chest'): R = RZ(g(n + '_yaw', 0.)) @ RY(g(n + '_roll', 0.)) @ RX(g(n, 0.)); s.turn(n, R, f); Mp[n] = Mb @ ab(s.piv[n], R)
        if 'reach' in P: nb = s.arm.pose.bones['neck']; nb.location = (0, P['reach'], 0); nb.keyframe_insert('location', frame=f)
        s.turn('neck', RZ(g('neck_yaw', 0.)) @ RX(g('neck', 0.)), f); s.turn('head', RZ(g('head_yaw', 0.)) @ RY(g('head_roll', 0.)) @ RX(g('head', 0.)), f); s.turn('jaw', RX(g('jaw', 0.)), f)
        for d, sx in (('L', 1), ('R', -1)): s.turn('ear.' + d, RX(-g('ears', 0.)) @ RY(sx * g('ears', 0.) * .35), f); s.turn('eye.' + d, RX(0), f); s.turn('wing.' + d, RY(-sx * g('wings', 0.)) @ RX(g('wings', 0.) * .3), f)
        s.turn('tail', RZ(g('wag', 0.)) @ RX(g('tail', 0.)), f); s.turn('tail2', RZ(g('wag2', g('wag', 0.) * .8)) @ RX(g('tail2', 0.)), f)
        for n, L in s.legs.items():
            q = g('legs', {}).get(n) or ('w', L['J'][3][0], L['J'][3][1], 0, 0); pp = bp + g(L['parent'], 0.); bend = 1 if L['kind'] == 'h' else -1
            mix = None
            if q[0] == 'mix': mix, q = q[2:], q[1]
            if q[0] == 'fk': D = list(q[1:4])
            else:
                can = L['rest'][2] + math.radians(q[3])
                if q[0] == 'w': tl = Mp[L['parent']].inverted() @ Vector((L['x'], q[1], q[2])); D = s.solve(L, (tl.y, tl.z), can + math.radians(pp), bend)
                else: D = s.solve(L, (q[1], q[2]), can, bend)
            if mix: D = [lerp(a, b, mix[1]) for a, b in zip(D, mix[0][1:4])]; q = ('fk', *D, mix[0][4] * mix[1])
            sp = g('splay', {}).get(n, (0, 0)); sx = 1 if L['x'] > 0 else -1
            for sf, dd in zip(('_up', '_lo', '_ft'), D): s.turn(n + sf, RZ(sx * sp[0]) @ RY(-sx * sp[1]) @ RX(-dd) if sf == '_up' and n in g('splay', {}) else RX(-dd), f)
            s.turn(n + '_to', RX(q[4] if q[0] in ('fk', 'l') else q[4] - pp + sum(D)), f)
    def fold(s, n, *a):
        """an fk from how the three bones are to stand by the body: degrees forward from straight down"""
        d = [x - math.degrees(q) for x, q in zip(a, s.legs[n]['rest'])]; return d[0], d[1] - d[0], d[2] - d[1]
    def clip(s, name, N, fn, loop=True):
        for pb in s.arm.pose.bones: pb.location = (0, 0, 0)
        a = bpy.data.actions.new(name); a.use_fake_user = True; a.use_frame_range = True; a.frame_start, a.frame_end = 1, N; ad = s.arm.animation_data or s.arm.animation_data_create(); ad.action = a; s.last = {}
        for i in range(N): s.pose(i + 1, fn(i / N if loop else i / (N - 1)))
        return a
    def step(s, n, u, G, off=0.0):
        """a foot's round: planted and carried back under him, then lifted, folded and swung ahead"""
        L = s.legs[n]; y0, z0 = L['J'][3]; b = G['beta']; S = G['S']; u %= 1.0; y0 += off; sw = 1 - b; h = L['kind'] == 'h'; c0, c1, lift = (G.get('hc') if h else G.get('fc')) or ((14, -26, 46) if h else (10, -30, 62))
        can = per([(0, c0), (b * .5, c0 * .25), (b, c1), (b + sw * .38, -lift), (b + sw * .85, c0 * .9)])(u); paw = 0 if u < b * .8 else per([(b * .8, 0), (b, 20), (b + sw * .3, 62), (b + sw * .7, 12), (.999, 0), (b * .4, 0)])(u) * G.get('paw', 1)
        if u < b: return ('w', y0 - S / 2 + S * u / b, z0, can, paw)
        v = (u - b) / sw; e = .5 - .5 * math.cos(math.pi * v); H = G['h'] * (G.get('hh', 1) if h else 1); return ('w', y0 + S / 2 - S * e, z0 + H * math.sin(math.pi * v ** .85), can, paw)
    # ---- the skin on the bones, by numbers: to find where the ground is, and what tears
    def mats(s): return {b.name: np.array(s.arm.pose.bones[b.name].matrix @ b.matrix_local.inverted()) for b in s.arm.data.bones}
    def deform(s, p, names, W, M): o = np.zeros_like(p); [o.__iadd__(W[i][:, None] * (p @ M[n][:3, :3].T + M[n][:3, 3])) for i, n in enumerate(names)]; return o
    def settle(s, name, p, names, W, only=None, at=0.0, both=True):
        """the clip's body moved up or down on each frame until what is lowest of it lies on the ground"""
        a = bpy.data.actions[name]; s.arm.animation_data.action = a; pb = s.arm.pose.bones['body']; N = int(a.frame_end)
        for f in range(1, N + 1):
            if only and not only((f - 1) / max(1, N - 1)): continue
            s.sc.frame_set(f); z = s.deform(p, names, W, s.mats())[:, 2]; dz = (at((f - 1) / max(1, N - 1)) if callable(at) else at) - np.partition(z, 12)[12]
            if dz < 0 and not both: continue
            loc = pb.location.copy(); loc += s.rest['body'].inverted() @ Vector((0, 0, float(dz))); pb.location = loc; pb.keyframe_insert('location', frame=f)
    def check(s, p, names, W, paws):
        for a in bpy.data.actions:
            s.arm.animation_data.action = a; lo = []
            for f in range(1, int(a.frame_end) + 1): s.sc.frame_set(f); q = s.deform(p, names, W, s.mats()); lo.append(q[:, 2].min())
            print('CLIP %-8s %3d frames, lowest %.3f..%.3f' % (a.name, a.frame_end, min(lo), max(lo)), flush=True)
def smooth_w(k, W, n=6, keep=.4):
    """the weights let run into one another over the skin"""
    W = W.copy(); deg = np.zeros(len(k.p)); E = [(i, j) for i in range(3) for j in range(3) if i != j]
    for i, j in E: np.add.at(deg, k.f[:, i], 1)
    for _ in range(n):
        o = np.zeros_like(W)
        for i, j in E: np.add.at(o.T, k.f[:, i], W.T[k.f[:, j]])
        W = keep * W + (1 - keep) * o / np.maximum(deg, 1)
    return W / W.sum(0)
def weigh(rig, p, rad, tau=.022, ramp=None, pick=None):
    """each corner to the bones it lies nearest; the trunk's share goes to the hips or the chest by how far back it lies; a leg only with its own side"""
    N, D = [], []; JB = rig.JB
    for n, r in rad.items():
        if n == 'trunk': a, b = V(0, *rig.S['trunk'][0]), V(0, *rig.S['trunk'][1])
        else: a, b = JB[n]
        d = b - a; u = np.clip(((p - a) @ d) / (d @ d), 0, 1); q = (p - a - u[:, None] * d); q[:, 0] *= .75 if n in ('trunk', 'neck') else 1; k = np.linalg.norm(q, axis=1) - (r if np.isscalar(r) else lerp(r[0], r[1], u))
        if n[1:3] in ('L_', 'R_'): k = k + np.maximum(0, -np.sign(a[0]) * p[:, 0] + .008) * 6
        N.append(n); D.append(np.maximum(k, -.02))
    D = np.array(D); W = np.exp(-(D - D.min(0)) / tau); W[W < .02] = 0; W /= W.sum(0); A = [b.name for b in rig.arm.data.bones]; O = np.zeros((len(A), len(p))); y0, y1 = ramp or (rig.S['chest'][0], rig.S['hips'][0]); t = ss(y0, y1, p[:, 1])
    for n, w in zip(N, W):
        if n == 'trunk': O[A.index('hips')] += w * t; O[A.index('chest')] += w * (1 - t)
        else: O[A.index(n)] += w
    return O
def solo(rig, n, p): A = [b.name for b in rig.arm.data.bones]; O = np.zeros((len(A), len(p))); O[A.index(n)] = 1; return O
def coat(k, W, R, n, where, flow, ln, wd, col, lift=.25, bend=.25, mids=1, sink=.012, soft=.7, root=.86, stray=.22, thick=.35, tap=0):
    """locks of hair laid on the skin k the way it grows, each going whole with the skin it grows from (so it never swims). where, flow, ln, wd, lift: of the
    places and their outward ways; col(p, n, c): the tip's colour. Returns the skin and its weights."""
    k.normals(); w = np.clip(where(k.p, k.n), 0, None); ar = np.zeros(len(k.p)); a_ = np.linalg.norm(np.cross(k.p[k.f[:, 1]] - k.p[k.f[:, 0]], k.p[k.f[:, 2]] - k.p[k.f[:, 0]]), axis=1); [np.add.at(ar, k.f[:, i], a_) for i in range(3)]; w = w * ar
    # even over the skin: many tried, the crowded thrown out
    j = R.choice(len(k.p), n * 3, True, w / w.sum()); tri = {}; 
    P0 = k.p[j] + (k.p[k.f[R.randint(0, len(k.f), len(j)) * 0, 0]] * 0); order = []; cell = {}; W0 = np.broadcast_to(np.asarray(wd(P0) if callable(wd) else wd, float), (len(j),)); gap = 1.0
    for i in range(len(j)):
        g = W0[i] * gap; c = tuple(np.floor(P0[i] / g).astype(int)); near = False
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    for q in cell.get((c[0] + dx, c[1] + dy, c[2] + dz, round(g * 500)), ()):
                        if ((P0[q] - P0[i]) ** 2).sum() < (g * .8) ** 2: near = True
        if near: continue
        cell.setdefault((*c, round(g * 500)), []).append(i); order.append(i)
        if len(order) >= n: break
    j = j[order]; P, N = k.p[j], k.n[j]; m = len(j); D = flow(P, N); D = D / (np.linalg.norm(D, axis=1, keepdims=True) + 1e-9); D = D - N * (D * N).sum(1)[:, None] * .92; D /= np.linalg.norm(D, axis=1, keepdims=True) + 1e-9; S = np.cross(N, D); cl = (noise(P[:, 0] * 14, P[:, 1] * 14, P[:, 2] * 14) - .5) * 1.4; D = D + S * (cl * stray * 2 + R.uniform(-stray, stray, m) * .5)[:, None]; D /= np.linalg.norm(D, axis=1, keepdims=True); S = np.cross(N, D)
    L = (ln(P) if callable(ln) else np.full(m, ln)) * R.uniform(.72, 1.22, m); B = (wd(P) if callable(wd) else np.full(m, wd)) * R.uniform(.8, 1.15, m) * .5; H = (lift(P) if callable(lift) else np.full(m, lift)) * R.uniform(.7, 1.3, m); st = mids + 1; V_, C_, N_ = [], [], []; c0 = k.c[j]; ct = np.clip(col(P, N, c0), 0, 1) * R.uniform(.88, 1.12, m)[:, None]; bw = R.uniform(-1, 1, m) * bend
    base = P - N * sink - D * (L * .12)[:, None]
    for i in range(st + 1):
        t = i / st; q = base + D * (L * t * (1 - .12 * H * t))[:, None] + N * (L * H * (t * 1.35 - .62 * t * t) + sink * min(1, t * 2.5) * .6)[:, None] + S * (bw * L * t * t * .5)[:, None]; w_ = B * (.50 if i == 0 else 1.12 - .92 * i / st if tap else 1.08 - .62 * (i / st) ** 1.5); c = c0 * (root + (1.02 - root) * min(1, t * 1.6)) * (1 - t * t) + ct * t * t; tn = N * soft + (N - D * H[:, None] * .8) * (1 - soft)
        if i < st: V_ += [q - S * w_[:, None], q + N * (w_ * thick)[:, None], q + S * w_[:, None]]; C_ += [c * .90, c * 1.05, c * .90]; N_ += [tn - S * .38, tn, tn + S * .38]
        else: V_.append(q); C_.append(c); N_.append(tn)
    nv = len(V_); p = np.stack(V_, 1).reshape(-1, 3); F_ = []
    for i in range(st - 1): a, b = i * 3, i * 3 + 3; F_ += [(a, a + 1, b + 1), (a, b + 1, b), (a + 1, a + 2, b + 2), (a + 1, b + 2, b + 1), (a + 2, a, b), (a + 2, b, b + 2)]
    a = (st - 1) * 3; T = st * 3; F_ += [(a, a + 1, T), (a + 1, a + 2, T), (a + 2, a, T)]; f = (np.arange(m)[:, None, None] * nv + np.array(F_)[None]).reshape(-1, 3)
    # which way round: the ridge faces out
    e = p[f[0]]; s = Skin(p, f if np.cross(e[1] - e[0], e[2] - e[0]) @ N[0] > 0 else f[:, ::-1]); s.c = np.clip(np.stack(C_, 1).reshape(-1, 3), 0, 1); nn = np.stack(N_, 1).reshape(-1, 3); s.n = nn / (np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9); return s, np.repeat(W[:, j], nv, 1)
def bind(rig, parts, name='body'):
    """parts: (skin, weights over all the bones); one skinned, painted mesh. Returns the corners, the bones' names and the weights"""
    A = [b.name for b in rig.arm.data.bones]; al = join([q for q, _ in parts]); W = np.concatenate([w for _, w in parts], 1); top = np.sort(W, 0)[-4]; W = np.where(W >= np.maximum(top, .02), W, 0); W /= W.sum(0); o = to_object(al, name); me = o.data; me.validate(clean_customdata=False)
    for i, n in enumerate(A):
        ix = np.nonzero(W[i] > .004)[0]
        if not len(ix): continue
        g = o.vertex_groups.new(name=n); r = np.round(W[i][ix], 2)
        for v in np.unique(r):
            if v > 0: g.add(ix[r == v].tolist(), float(v), 'REPLACE')
    o.parent = rig.arm; m = o.modifiers.new('rig', 'ARMATURE'); m.object = rig.arm; print('BODY', len(al.f), 'triangles,', len(al.p), 'corners, box', al.p.min(0).round(3), al.p.max(0).round(3), flush=True); return al, A, W
def export(rig, out):
    for q in bpy.data.objects: q.select_set(True)
    rig.arm.animation_data.action = bpy.data.actions['idle']; rig.sc.frame_set(1); rig.sc.render.fps = 30
    bpy.ops.export_scene.gltf(filepath=os.path.abspath(out), export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS', export_force_sampling=True, export_optimize_animation_size=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_apply=False, export_yup=True, export_skins=True, export_def_bones=False); print('FIGURE', out, os.path.getsize(out), sorted(a.name for a in bpy.data.actions))
def place(s, M, t, k=.01): s.p = (s.p * k) @ np.asarray(M).T + np.asarray(t); s.n = None if s.n is None else s.n @ np.asarray(M).T; return s
def paw(f, x, y, z, w, l, claws=None, col='#2a2420', toes=4, k=.006):
    """a dog's or a bear's foot: a pad, its toes side by side; claws: how long. y is where the ball stands"""
    f.ell((x, y + l * .05, z + w * .10), (w * .43, l * .36, w * .34), .012); L = []
    for i in range(toes):
        u = (i - (toes - 1) / 2) / ((toes - 1) / 2); cx = x + u * w * .33; cy = y - l * (.40 - .13 * abs(u) ** 1.5); f.ell((cx, cy, z + w * .05), (w * .155, l * .21, w * .21), k)
        if claws: a = V(cx + u * w * .02, cy - l * .15, z + w * .12); L.append(tube([a, a + V(u * claws * .1, -claws * .55, -claws * .02), a + V(u * claws * .15, -claws * .92, -claws * .38)], [claws * .20, claws * .16, claws * .02], 6, 4, lambda t, a_, p: lerp(hx(col), hx(col) * 1.6 + .08, t[:, None])))
    return L
def teeth(L, side, zs, col='#e6dcc0'):
    """(x, y, z, length, thick) cones, one pair each"""
    o = []
    for x, y, z, l, r in L:
        for s in (-1, 1): a = V(s * x, y, z); o.append(tube([a, a + V(s * .02 * abs(l), -.10 * abs(l), l * .6), a + V(0, .12 * abs(l), l)], [r, r * .7, r * .08], 6, 4, lambda t, a_, p: lerp(hx('#b59f74'), hx(col), ss(0, .5, t)[:, None])))
    return o
def beye(c, r, look, iris, pupil=.42, n=9, m=16, bar=0):
    """a beast's eye in its own cell of the head: iris, round pupil, a dark rim, the light in it; bar: a goat's lying slot for a pupil"""
    a = V(*look); a /= np.linalg.norm(a); u = np.cross(a, V(0, 0, 1)); u /= np.linalg.norm(u); w = np.cross(u, a); p, q, col = [], [], []
    for i in range(n + 1):
        t = (i / n) * 1.7
        for j in range(m): g = j / m * TWO; d = a * math.cos(t) + (u * math.cos(g) + w * math.sin(g)) * math.sin(t); p.append(V(*c) + d * r); rr = t / .92; rp = rr * (math.hypot(math.cos(g) * .8, math.sin(g) * 2.4) if bar else 1); col.append(hx('#120d0a') if rp < pupil else hx(iris) * (1.12 - .35 * math.sin(g)) if rr < .84 else hx('#1a120e'))
    for i in range(n):
        for j in range(m): b, d = i * m + j, i * m + (j + 1) % m; q.append((b, d, d + m, b + m))
    e = Skin.of(np.array(p), q); e.c = np.clip(np.array(col), 0, 1); h = ball(V(*c) + (a * .93 + w * .26 + u * .16) * r, r * .17, 1, (1, 1, 1), 6, 4, 0, 0); h.c[:] = 1; return [e, h]
def st_noise(p, a=40, b=7): return noise(p[:, 0] * a, p[:, 1] * b, p[:, 2] * a * .7 + p[:, 1] * b * 1.6)
def nose3(p): return fbm(p[:, 0] * 6 + 5, p[:, 1] * 5, p[:, 2] * 6)
