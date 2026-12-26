"""His own way of going, made for his own bones (2026-12-26): walk, jog, run, the leap and the swim, written as the angles of the
joints round one stride and set on the rig as turns. Angles in degrees; a leg's flexion is forward, an ankle's is toes up. Each clip
is N frames that close on themselves; STRIDE says how many metres one round covers, so the page can match the feet to the ground."""
STRIDE = {}
def RX(d): return rot(math.radians(d), 0, 0)
def RY(d): return rot(0, math.radians(d), 0)
def RZ(d): return rot(0, 0, math.radians(d))
def per(keys):
    """a smooth closed curve through (phase, value)"""
    K = sorted(keys); n = len(K); P = np.array([k[0] - 1 for k in K] + [k[0] for k in K] + [k[0] + 1 for k in K]); Q = np.array([k[1] for k in K] * 3, float); M = np.gradient(Q, P)
    def f(t):
        t = t % 1; i = int(np.searchsorted(P, t, side='right')) - 1; h = P[i + 1] - P[i]; u = (t - P[i]) / h; return (2 * u ** 3 - 3 * u * u + 1) * Q[i] + (u ** 3 - 2 * u * u + u) * h * M[i] + (-2 * u ** 3 + 3 * u * u) * Q[i + 1] + (u ** 3 - u * u) * h * M[i + 1]
    return f
class Poser:
    def __init__(s, arm): s.arm = arm; s.A = np.array(arm.matrix_world.to_3x3()); s.A /= np.linalg.det(s.A) ** (1 / 3); s.B = {b.name.replace('mixamorig:', ''): b for b in arm.data.bones}; s.rest = {k: np.array(b.matrix_local.to_3x3()) for k, b in s.B.items()}; s.par = {k: (b.parent.name.replace('mixamorig:', '') if b.parent else None) for k, b in s.B.items()}; s.head = {k: np.array(arm.matrix_world @ b.head_local) for k, b in s.B.items()}; s.order = [k for k in s.B]
    def fk(s, G, off):
        """where the joints come to: G the turn of each bone from its rest, in the world"""
        P = {}; g = {}
        for k in s.order: p = s.par[k]; g[k] = G.get(k, g[p] if p else np.eye(3)); P[k] = s.head[k] + off if not p else P[p] + g[p] @ (s.head[k] - s.head[p])
        return P, g
    def feet(s, P, g):
        o = {}
        for d, sg in (('Left', 1), ('Right', -1)): an = P[d + 'Foot']; o[d] = [an + g[d + 'Foot'] @ V(0, .055, -.083), P[d + 'ToeBase'] + g[d + 'Foot'] @ V(0, 0, -.016), P[d + 'ToeBase'] + g[d + 'ToeBase'] @ V(sg * .02, -.07, -.012)]
        return o
    def set(s, G, off, f):
        P, g = s.fk(G, off); pose = {k: s.A.T @ g[k] @ s.A @ s.rest[k] for k in s.order}
        for k in s.order:
            p = s.par[k]; pb = s.arm.pose.bones[s.B[k].name]; base = np.linalg.inv(s.rest[p]) @ s.rest[k] if p else s.rest[k]; m = np.linalg.inv(pose[p] @ base if p else base) @ pose[k]; pb.rotation_mode = 'QUATERNION'; q = Matrix(m.tolist()).to_quaternion()
            if f and k in s.last and q.dot(s.last[k]) < 0: q.negate()
            s.last[k] = q; pb.rotation_quaternion = q; pb.keyframe_insert('rotation_quaternion', frame=f)
            if not p: pb.location = Vector((np.linalg.inv(s.rest[k]) @ s.A.T @ off / s.arm.matrix_world.median_scale).tolist()); pb.keyframe_insert('location', frame=f)
def torso(G, hy, hr, hl, cy, cl, head=0.0, cr=0.0):
    """hips' yaw, roll and lean; the chest's; the head kept level"""
    H = RZ(hy) @ RY(hr) @ RX(hl); G['Hips'] = H
    for k, u in (('Spine', .33), ('Spine1', .66), ('Spine2', 1.0)): G[k] = RZ(lerp(hy, cy, u)) @ RY(lerp(hr, cr, u)) @ RX(lerp(hl, cl, u))
    G['Neck'] = RZ(cy * .5) @ RX(cl * .55 + head * .5); G['Head'] = RX(cl * .15 + head)
def armpose(G, d, sw, down, el, inw=0.0, tw=0.0):
    s = 1 if d == 'Left' else -1; C = G['Spine2']; G[d + 'Shoulder'] = C @ RX(-sw * .10) @ RY(s * 4); U = C @ RX(-sw) @ RY(s * down) @ RX(tw); G[d + 'Arm'] = U; F = C @ RX(-sw) @ RZ(-s * inw * .6) @ RX(-el) @ RY(s * (down + inw * .25)); G[d + 'ForeArm'] = F; G[d + 'Hand'] = F @ RY(s * 4)
def leg(G, d, hip, kn, an, out=5.0, toe=0.0, wide=0.0):
    s = 1 if d == 'Left' else -1; Y = RZ(math.degrees(math.atan2(G['Hips'][1, 0], G['Hips'][0, 0])) * .7); T = Y @ RZ(s * out) @ RY(-s * wide) @ RX(-hip); G[d + 'UpLeg'] = T; S = T @ RX(kn); G[d + 'Leg'] = S; G[d + 'Foot'] = S @ RX(-an); G[d + 'ToeBase'] = G[d + 'Foot'] @ RX(-toe)
def new_clip(arm, name):
    a = bpy.data.actions.get(name)
    if a: bpy.data.actions.remove(a)
    a = bpy.data.actions.new(name); a.use_fake_user = True; arm.animation_data_create(); arm.animation_data.action = a; return a
def gait(arm, name, N, c, stance, up, hipA, chestA, lean, clean, armA, armO, el, down, inw, roll=3.0, head=0.0, sway=.0, lag=None):
    S = Poser(arm); S.last = {}; hp, kn, an, toe = (per(c[k]) for k in ('hip', 'knee', 'ankle', 'toe')); fr, zz = [], []
    for i in range(N):
        t = i / N; w = 2 * math.pi * t; cs, sn = math.cos(w), math.sin(w); G = {}; torso(G, -hipA * cs, roll * math.sin(w), lean, chestA * cs, clean, head, -roll * .4 * math.sin(w))
        for d, ph in (('Left', t), ('Right', t + .5)): leg(G, d, hp(ph) + lean * .0, kn(ph), an(ph), 5, toe(ph)); k = -math.cos(2 * math.pi * (ph + .03)); armpose(G, d, armO + armA * k, down, el[0] + el[1] * k, inw * (1 + .5 * k))
        P, g = S.fk(G, V(0, 0, 0)); F = S.feet(P, g); fr.append(G); on = [d for d, ph in (('Left', t), ('Right', (t + .5) % 1)) if ph < stance + 1e-6]; zz.append(-min(q[2] for d in on for q in F[d]) if on else None)
    I = [i for i in range(N) if zz[i] is not None]; z = np.interp(np.arange(N), I + [I[0] + N], [zz[i] for i in I] + [zz[I[0]]]) if len(I) < N else np.array(zz, float); z = np.array([z[i] + (up * math.sin(math.pi * ((i / N % .5) - stance) / (.5 - stance)) if zz[i] is None else 0) for i in range(N)]); z = sum(np.roll(z, k) * q for k, q in ((-1, .22), (0, .56), (1, .22))); z = z if not lag else floor_(z, lag, N)
    if lag:         # the leg that carries him bends as much as the ground asks
        for i in range(N):
            for d, ph in (('Left', i / N), ('Right', (i / N + .5) % 1)):
                near = min(ph, 1 - ph) if ph > stance else 0; w = 1 - ss(0, .08, max(near, 0) if ph > .5 else ph - stance if ph > stance else 0)
                if w <= .01: continue
                a_, b_ = -40.0, 70.0
                for _ in range(16):
                    m = (a_ + b_) / 2; G = dict(fr[i]); leg(G, d, hp(ph) + m * .5, kn(ph) + m, an(ph) + m * .5, 5, toe(ph)); P, g = S.fk(G, V(0, 0, z[i])); low = min(q[2] for q in S.feet(P, g)[d])
                    if low < 0: a_ = m
                    else: b_ = m
                m = max(a_, 6 - kn(ph)) * w; leg(fr[i], d, hp(ph) + m * .5, kn(ph) + m, an(ph) + m * .5, 5, toe(ph))
    a = new_clip(arm, name); tr = []
    for i in range(N): off = V(sway * math.sin(2 * math.pi * i / N), 0, z[i]); S.set(fr[i], off, i); P, g = S.fk(fr[i], off); tr.append((i / N, S.feet(P, g)['Left'][1][1]))
    st = [q for q in tr if .03 < q[0] < stance - .03]; STRIDE[name] = float(np.polyfit([q[0] for q in st], [q[1] for q in st], 1)[0]); print('GAIT', name, N, 'frames, stride', round(STRIDE[name], 2), 'm; hips', round(float(z.min()), 3), round(float(z.max()), 3)); return a
def floor_(z, lag, N):
    """a runner's rise and fall: lowest while the foot carries him, highest in the air; the foot is let into the ground no more than a finger"""
    lo, hi, at = lag; t = np.arange(N) / N; w = lo + (hi - lo) * (.5 - .5 * np.cos(4 * math.pi * (t - at))); return w
def gaits(arm):
    gait(arm, 'walk', 30, dict(hip=[(0, 27), (.12, 21), (.3, 4), (.5, -13), (.62, -4), (.75, 20), (.88, 30)], knee=[(0, 4), (.12, 15), (.3, 6), (.47, 9), (.62, 42), (.73, 60), (.88, 20)], ankle=[(0, 2), (.08, -7), (.3, 6), (.46, 11), (.62, -17), (.78, 0), (.9, 4)], toe=[(0, 6), (.12, 0), (.4, 0), (.55, 24), (.66, 6), (.85, 4)]), .60, 0, 5, 7, 2, 4, 21, 1, (22, 9), 79, 10, 2.5, 1, .018)
    gait(arm, 'jog', 24, dict(hip=[(0, 31), (.16, 9), (.35, -19), (.48, -10), (.62, 20), (.78, 45), (.9, 41)], knee=[(0, 14), (.15, 36), (.34, 15), (.48, 62), (.62, 92), (.78, 66), (.91, 26)], ankle=[(0, 3), (.15, 14), (.35, -24), (.5, -14), (.75, 3), (.9, 5)], toe=[(0, 4), (.15, 0), (.33, 22), (.45, 2), (.8, 0)]), .35, .045, 7, 10, 6, 9, 30, -6, (82, 9), 74, 24, 3, 2, .010, lag=(-.062, .006, .12))
    gait(arm, 'run', 22, dict(hip=[(0, 38), (.13, 9), (.28, -27), (.40, -19), (.55, 20), (.71, 60), (.86, 56)], knee=[(0, 17), (.12, 37), (.28, 13), (.41, 72), (.55, 112), (.71, 92), (.88, 38)], ankle=[(0, 4), (.12, 17), (.28, -28), (.42, -18), (.7, 3), (.9, 6)], toe=[(0, 4), (.12, 0), (.27, 24), (.4, 2), (.8, 0)]), .28, .075, 9, 14, 9, 13, 42, -10, (92, 14), 72, 30, 3, 3, .006, lag=(-.082, .006, .12))
    # the leap: up off one foot, one knee high and one leg trailing, then reaching for the ground
    S = Poser(arm); S.last = {}; new_clip(arm, 'leap'); K = [(0, 66, 78, -22, 34, 40, -46), (.35, 70, 88, -20, 48, 48, -40), (.7, 46, 56, 4, 52, 20, -8), (1, 30, 26, 14, 34, 6, 6)]
    for i in range(13):
        t = i / 12; h1, k1, h2, k2, a1, a2 = (float(np.interp(t, [k[0] for k in K], [k[j] for k in K])) for j in range(1, 7)); G = {}; torso(G, 6, 0, 8, -10, lerp(13, 5, t), 3); leg(G, 'Left', h2, k2, -22 + 26 * t, 5, 6); leg(G, 'Right', h1, k1, -6 + 8 * t, 5, 4); armpose(G, 'Left', a1, 66, 74, 24); armpose(G, 'Right', a2, 58, 62, 6); S.set(G, V(0, 0, .02), i)
    # the swim: arms out ahead, swept wide, drawn in under the chest; the legs' kick after. He is tilted forward by the page
    S = Poser(arm); S.last = {}; new_clip(arm, 'swim'); N = 40; hp, kn, wd = per([(0, 6), (.34, 8), (.56, 58), (.70, 50), (.84, 10)]), per([(0, 6), (.34, 10), (.56, 104), (.70, 70), (.84, 8)]), per([(0, 2), (.36, 5), (.56, 18), (.72, 30), (.86, 8)])
    # where the hand is, from the shoulder: ahead (up along the body), out to the side, before the chest; the elbow is found from it
    ha, ho, hf = per([(0, .56), (.14, .52), (.34, .24), (.55, -.12), (.66, .10), (.78, .46)]), per([(0, -.10), (.14, .10), (.34, .34), (.55, -.12), (.66, -.13), (.78, -.12)]), per([(0, .15), (.14, .18), (.34, .24), (.55, .24), (.66, .24), (.78, .18)])
    for i in range(N):
        t = i / N; G = {}; torso(G, 0, 0, 4, 0, -4 + 5 * math.cos(6.283 * (t - .55)), -38 - 8 * math.cos(6.283 * (t - .55)))
        for d in ('Left', 'Right'):
            s = 1 if d == 'Left' else -1; leg(G, d, hp(t), kn(t), -30, 14, 0, wd(t)); C = G['Spine2']; G[d + 'Shoulder'] = C @ RY(-s * 14 * ss(-.1, .5, np.array(ha(t)))); a, b = (np.linalg.norm(S.head[d + q] - S.head[d + k]) for q, k in (('ForeArm', 'Arm'), ('Hand', 'ForeArm'))); h = V(s * ho(t), -hf(t), ha(t)); L_ = min(np.linalg.norm(h), (a + b) * .985); h = h / np.linalg.norm(h) * L_; e = h / L_; k = (a * a - b * b + L_ * L_) / (2 * L_); m = V(s * 1.0, .10, .35); m = m - e * (m @ e); m /= np.linalg.norm(m); el = e * k + m * math.sqrt(max(0, a * a - k * k))
            def turn(v, w): x = V(s, 0, 0); v = v / np.linalg.norm(v); z = np.cross(v, w); z /= np.linalg.norm(z) + 1e-9; y = np.cross(z, v); B1 = np.stack([v, y, z], 1); w0 = V(0, 0, 1.0); z0 = np.cross(x, w0); B0 = np.stack([x, np.cross(z0, x), z0], 1); return B1 @ B0.T
            bk = V(s * .5, 1.0, 0) * 0 + V(0, .7, 0) + V(s * .7, 0, .2); G[d + 'Arm'] = C @ turn(el, bk); G[d + 'ForeArm'] = C @ turn(h - el, bk); G[d + 'Hand'] = G[d + 'ForeArm']
        S.set(G, V(0, 0, .01 * math.sin(6.283 * t)), i)
    S = Poser(arm); S.last = {}; new_clip(arm, 'tread'); N = 40
    for i in range(N):
        t = i / N; w = 6.283 * t; G = {}; torso(G, 0, 2 * math.sin(w), 6, 0, 5, -4)
        for d, ph in (('Left', 0), ('Right', math.pi)): s = 1 if d == 'Left' else -1; leg(G, d, 32 + 22 * math.sin(w + ph), 46 + 26 * math.cos(w + ph), -16, 12, 0, 8); armpose(G, d, 26 + 10 * math.sin(2 * w), 30 + 9 * math.cos(2 * w), 34 + 12 * math.sin(2 * w + 1), 8)
        S.set(G, V(0, 0, 0), i)
    arm.animation_data.action = None
def feet_in(arm, name, deg):
    """a standing clip's feet turned in from a duck's stand"""
    a = bpy.data.actions[name]; play(arm, a); f0, f1 = (int(round(v)) for v in a.frame_range); sc = bpy.context.scene; K = []
    for f in range(f0, f1 + 1):
        sc.frame_set(f); r = {}
        for d, s in (('Left', 1), ('Right', -1)): pb = arm.pose.bones['mixamorig:' + d + 'UpLeg']; h = pb.head.copy(); ax = (arm.pose.bones['mixamorig:' + d + 'Foot'].head - h).normalized(); m = Matrix.Translation(h) @ Matrix.Rotation(math.radians(deg * s), 4, ax) @ Matrix.Translation(-h) @ pb.matrix; pp = pb.parent; loc = (pp.matrix @ (pp.bone.matrix_local.inverted() @ pb.bone.matrix_local)).inverted() @ m; r[d] = loc.to_quaternion()
        K.append((f, r))
    for f, r in K:
        for d in r: pb = arm.pose.bones['mixamorig:' + d + 'UpLeg']; pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = r[d]; pb.keyframe_insert('rotation_quaternion', frame=f)
def work(arm):
    """what his days ask of him, made here: a beast across his shoulders, the oars, his night's rest (laid flat by the page)"""
    S = Poser(arm); S.last = {}; new_clip(arm, 'carry'); N = 40
    for i in range(N):
        b = math.sin(6.283 * i / N); G = {}; torso(G, 0, 0, 5, 0, 13 + b, 4)
        for d in ('Left', 'Right'): armpose(G, d, 46 + b, 62, 128, -6); leg(G, d, 8, 14, 6, 8, 0, 4)
        P, g = S.fk(G, V(0, 0, 0)); S.set(G, V(0, 0, .088 - min(P['LeftFoot'][2], P['RightFoot'][2])), i)
    S = Poser(arm); S.last = {}; new_clip(arm, 'row'); N = 54; K = {k: per(v) for k, v in dict(l=[(0, 27), (.12, 24), (.42, -14), (.54, -15), (.70, 4), (.88, 25)], sw=[(0, 78), (.14, 76), (.42, 44), (.54, 42), (.70, 60), (.88, 80)], el=[(0, 8), (.18, 14), (.44, 88), (.54, 84), (.70, 40), (.88, 10)], kn=[(0, 88), (.42, 62), (.54, 62), (.88, 86)]).items()}
    for i in range(N):
        t = i / N; G = {}; l = K['l'](t); torso(G, 0, 0, l * .35, 0, l, -l * .5)
        for d in ('Left', 'Right'): armpose(G, d, K['sw'](t) - l * .4, 80, K['el'](t), 6); leg(G, d, 62 + K['kn'](t) * .18, K['kn'](t), 4, 7, 0, 6)
        S.set(G, V(0, 0, -S.head['Hips'][2] + .10), i)
    S = Poser(arm); S.last = {}; new_clip(arm, 'lie'); N = 100
    for i in range(N):
        b = math.sin(6.283 * i / N); G = {}; torso(G, 0, 0, 0, 0, -1 + b * 1.4, 12, 0); armpose(G, 'Left', 6 + b, 74, 78, 52); armpose(G, 'Right', 2 + b, 66, 40, 20); leg(G, 'Left', 4, 6, -26, 8, 0, 3); leg(G, 'Right', 16, 34, -20, 16, 0, 6); S.set(G, V(0, 0, 0), i)
    arm.animation_data.action = None
