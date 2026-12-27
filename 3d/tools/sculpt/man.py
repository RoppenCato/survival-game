"""A man, sculpted: the hero of the 3D island (and, dressed otherwise, its other people). About six and a half heads tall, broad in the
shoulder and big in the hand, a drawn man and not a doll. He keeps the game rig's bones and turns, so every clip still plays: the
bones are only given a grown man's lengths (`rig`), and the clips' feet are set back on the ground (`ground`)."""
from kit import *
NEW = False      # hero.py and wardrobe.py set it: the hero of 2026-12-27 (his face, hands, capes' bones). The other figures are built as they were.
J = {'hips': V(0, .012, .955), 'sp': V(0, .012, 1.045), 'sp1': V(0, .015, 1.165), 'sp2': V(0, .018, 1.30), 'neck': V(0, .022, 1.50), 'head': V(0, .012, 1.575), 'top': V(0, .012, 1.86), 'cl': V(.035, .012, 1.47), 'sh': V(.192, .018, 1.452), 'el': V(.474, .02, 1.420), 'wr': V(.728, .02, 1.417), 'ha': V(.83, .02, 1.416), 'hip': V(.098, .012, .918), 'kn': V(.098, .012, .495), 'an': V(.088, .006, .083), 'ball': V(.118, -.115, .016), 'toe': V(.140, -.185, .012)}
def mir(p, s): return V(p[0] * s, p[1], p[2])
SKIN, SKIN_D, SKIN_R, LIP = hx('#dba47e'), hx('#b8775a'), hx('#cf7f63'), hx('#a9604f')
def head(hair=('#a24a22', '#6d2c12', '#d07a3c'), eyes='#5c6664', beard=True, style='viking', age=0.0, seed=3):
    """the head in centimetres, its chin at nought and its crown at 27; returns the pieces and puts them on the neck"""
    f = Field((-12.5, -16, -9), (12.5, 15, 29.5), .24); L = []
    f.ell((0, 1.6, 17.0), (8.7, 10.6, 9.7)); f.ell((0, -2.6, 11.5), (7.3, 7.6, 9.4), 2.5); f.ell((0, -3.6, 18.6), (7.4, 6.2, 6.6), 3)
    for s in (-1, 1):
        f.limb((s * 6.5, 1.2, 6.2), (s * 1.9, -7.6, 2.2), 2.1, 1.9, 2.4); f.limb((s * 6.7, 1.6, 6.0), (s * 7.1, .6, 11.5), 1.7, 1.5, 2.0); f.ell((s * 5.35, -6.3, 10.6), (2.7, 2.3, 1.55), 1.8, rot(0, s * .35, s * .5))
        f.limb((s * 1.0, -9.75, 15.0), (s * 5.4, -8.2, 15.6), 1.0, .85, 1.3); f.limb((s * 5.4, -8.2, 15.6), (s * 7.2, -5.2, 14.4), .85, .8, 1.3)
    for s in (-1, 1): f.ell((s * 4.9, -5.6, 7.6), (2.7, 2.6, 3.4), 2.2)
    f.ell((0, -8.5, 2.2), (2.7, 1.9, 1.9), 1.6); f.ell((0, -8.2, 6.2), (3.7, 2.4, 3.0), 2.0)
    for s in (-1, 1): f.ell((s * 3.65, -10.4, 13.0), (2.45, 2.0, 1.45), 1.1, rot(0, 0, s * .22), cut=True)
    if NEW:      # the socket's outer edge filled, the temple a shallow hollow, the cheekbone run back to the ear with the cheek hollow under it, the brow a ledge
        for s in (-1, 1):
            f.ell((s * 6.55, -5.4, 13.0), (1.55, 2.2, 1.9), 1.5); f.ell((s * 6.75, -2.9, 11.4), (1.75, 3.4, 4.4), 2.0); f.ell((s * 11.75, -4.0, 17.0), (3.0, 3.0, 2.6), 2.2, cut=True)
            f.chain([(s * 5.4, -6.6, 10.25), (s * 6.9, -5.0, 10.8), (s * 7.75, -2.0, 11.6)], [1.05, 1.05, .75], 1.1); f.ell((s * 8.6, -5.6, 7.4), (2.0, 3.0, 1.7), 2.2, cut=True); f.chain([(s * 1.5, -9.95, 15.25), (s * 3.9, -9.6, 15.85), (s * 6.3, -7.3, 15.4)], [.50, .66, .55], 1.0)
    f.ell((0, -8.9, 11.6), (1.6, 1.8, 3.2), .8)
    nb_ = 1.24 if style == 'smith' else 1.0; f.chain([(0, -9.4, 15.0), (0, -10.6, 12.6), (0, -12.0, 10.2)], [.95 * nb_, .98 * nb_, 1.12 * nb_], .9); f.ell((0, -12.25, 9.75), (1.22, 1.2, 1.02), .6)
    for s in (-1, 1): f.ell((s * 1.35 * nb_, -10.95, 9.35), (.86 * nb_, 1.15, .80 * nb_), .9); f.ell((s * .60, -11.75, 8.52), (.32, .50, .22), .25, cut=True)
    f.chain([(-2.5, -9.5, 6.35), (-.7, -10.55, 6.72), (0, -10.6, 6.6), (.7, -10.55, 6.72), (2.5, -9.5, 6.35)], [.25, .48, .46, .48, .25], .35); f.chain([(-2.1, -9.6, 5.75), (0, -10.6, 5.35), (2.1, -9.6, 5.75)], [.3, .66, .3], .35)
    f.chain([(-2.8, -9.8, 6.15), (0, -11.35, 6.02), (2.8, -9.8, 6.15)], [.10, .16, .10], .12, cut=True); f.limb((0, -9.7, 3.9), (0, -9.7, 3.9), .8, .8, .8, cut=True)
    for s in (-1, 1):   # the ears, the lids round the eye
        T = np.arange(5, 12, .05); ex = T[np.nonzero(f.at(np.stack([T * s, T * 0 + 1.6, T * 0 + 12.4], 1)) > 0)[0][0]]; R = rot(.18, 0, s * .42); f.ell((s * (ex + .45), 1.9, 12.5), (.62, 1.95, 3.0), .45, R); f.ell((s * (ex + .95), 1.55, 12.9), (.55, 1.15, 1.95), .3, R, cut=True); f.ell((s * (ex + .3), .9, 9.9), (.5, .85, .85), .4) if not NEW else (f.ell((s * (ex + .42), 1.25, 9.55), (.50, .92, .92), .55, R), f.chain([(s * (ex + .62), 2.55, 14.2), (s * (ex + .62), 2.35, 12.4), (s * (ex + .55), 1.7, 11.1)], [.20, .26, .22], .25)); f.ell((s * (ex + .35), .35, 12.1), (.4, .45, .7), .3)
        f.ell((s * 3.6, -7.55, 13.05), (2.18, 2.18, 2.0), .45); f.ell((s * 3.68, -9.9, 12.84), (1.66, 1.7, .56 if style != 'smith' else .45), .18, rot(0, s * (-.12 if style != 'smith' else .06), 0), cut=True)
        if style == 'smith':     # an older man's eyes: bags under them, lines at their corners
            f.chain([(s * 2.3, -9.35, 11.75), (s * 3.7, -9.75, 11.35), (s * 5.2, -8.85, 11.75)], [.22, .36, .20], .35); [f.limb((s * 5.95, -8.05, 12.9 + dz * .25), (s * 7.35, -6.55, 12.9 + dz), .10, .05, .12, cut=True) for dz in (.85, .05, -.75)]
    f.chain([(0, 2.9, -8.5), (0, 2.2, 0), (0, 1.4, 6)], [6.4, 6.0, 5.8], 1.6)
    for s in (-1, 1): f.chain([(s * 1.6, -3.6, -8.3), (s * 4.0, -1.0, -1.5), (s * 6.2, 2.2, 6.2)], [1.5, 1.7, 1.3], 1.0)
    f.ell((0, -3.9, -1.4), (.95, .9, 1.3), 1.0)
    if age: f.push(lambda X, Y, Z: -age * .16 * np.maximum(0, np.sin(Z * 3.0 + np.abs(X) * .5)) * ss(17, 18.5, Z) * ss(-5, -7, Y)); [f.limb((s * 2.4, -10.2, 9.6), (s * 4.4, -8.4, 5.6), .22, .3, .5, cut=True) for s in (-1, 1)]
    k = f.mesh(19000); P = k.p; k.normals(); x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    def spot(cx, cy, cz, r): return np.exp(-(((x - cx) / r[0]) ** 2 + ((y - cy) / r[1]) ** 2 + ((z - cz) / r[2]) ** 2))[:, None]
    c = np.broadcast_to(SKIN, P.shape).copy(); c = lerp(c, SKIN_R, np.clip(spot(0, -12.2, 9.8, (1.6, 1.6, 1.6)) * .62 + spot(4.6, -9, 10.6, (2.2, 3, 1.5)) * .26 + spot(9.2, 1, 12, (1.3, 3, 3.4)) * .55, 0, 1)); c = lerp(c, SKIN_D, np.clip(spot(3.5, -9, 14.0, (2.6, 2.4, 1.3)) * .55 + spot(3.6, -9, 11.6, (2.2, 2, .8)) * .28, 0, 1)); c = lerp(c, SKIN * 1.07, spot(0, -10, 19, (4, 5, 3)) * .6)
    lip = (np.clip(1 - np.abs(z - 6.05 - .0 * x) / .95, 0, 1) ** .5 * ss(2.7, 2.0, x) * ss(-9.3, -9.8, y))[:, None]; c = lerp(c, LIP, lip * .8); lid = np.sqrt((x - 3.6) ** 2 + (y + 7.55) ** 2 + (z - 13.05) ** 2); rim = (np.exp(-((lid - 2.12) / .13) ** 2) * ss(13.1, 13.5, z) * ss(-9.0, -9.25, y))[:, None]; edge = (ss(.92, .66, np.abs(z - 12.84) / .60 * .9) * ss(1.95, 1.7, np.abs(x - 3.65)) * ss(-9.0, -9.2, y))[:, None]; c = lerp(c, hx('#4a2a1e'), np.clip(edge * .85, 0, 1))
    if style: d_ = (P - V(0, 1.6, 17.0)) / V(8.7, 10.6, 9.7); d_ /= np.linalg.norm(d_, axis=1, keepdims=True); az_ = np.abs(np.arctan2(P[:, 0], -(y - 1.6))); c = lerp(c, hx(hair[1]) * 1.1, (ss(1.36 + .05 * az_ ** 2, 1.24 + .05 * az_ ** 2 + .05 * np.sin(az_ * 23) * np.sin(az_ * 9 + 1), np.arccos(np.clip(d_[:, 2], -1, 1))) * .9)[:, None])
    if NEW: c = lerp(c, SKIN_D * .92, np.clip(spot(8.0, -4.6, 15.6, (2.4, 2.2, 3.0)) * .40, 0, 1)); tl = -4.3 + 2.9 * ss(18.5, 12.5, z) + .5 * np.sin(z * 2.6) * np.sin(z * 1.1 + 1); c = lerp(c, hx(hair[1]) * 1.12, (ss(tl - .7, tl + .5, y) * ss(1.6, .4, y) * ss(10.0, 12.0, z) * ss(6.0, 7.0, x) * .92)[:, None]); c = lerp(c, SKIN * 1.10, np.clip(spot(5.9, -6.4, 11.4, (1.9, 2.2, .8)) * .55 + spot(4.2, -9.6, 15.9, (2.6, 1.5, .55)) * .35, 0, 1)); c = lerp(c, SKIN_D * .95, np.clip(spot(7.2, -5.6, 8.6, (1.6, 2.4, 1.0)) * .45, 0, 1))
    if beard and NEW:      # no smear: the stubble in strokes that thin out up the cheek
        ed_ = 8.2 + .34 * np.maximum(0, x - 3.2) - .8 * ss(2.6, 1.6, x); sk_ = noise(P[:, 0] * 3.4 + y * 1.3, y * 2.6, z * .45); c = lerp(c, hx(hair[1]) * 1.10, (np.clip(ss(ed_ + .5, ed_ - 2.6, z) * 1.5 - .55 * sk_ * ss(ed_ - 3.4, ed_, z), 0, 1) * ss(3.0, 1.0, y) * ss(-1.5, 1, z) * ss(-11.4, -10.4, y + 6 * ss(3.0, 2.2, x) * ss(4.8, 5.2, z)))[:, None] * .82)
    elif beard: c = lerp(c, hx(hair[1]) * 1.15, (ss(8.6, 6.0, z - .75 * np.maximum(0, x - 3.2)) * ss(-9.0, -7.0, y + .0 * x) * ss(3.0, 1.0, y) * ss(-1.5, 1, z))[:, None] * .8)
    if beard and not NEW: c = lerp(c, SKIN_D * .86, (ss(8.2, 5.0, z - .32 * np.maximum(0, x - 2.5)) * ss(3.5, 1.5, y) * ss(-1.5, 1, z))[:, None] * .7)
    k.c = c; k.shade(f, 1.6, (.60, .44, .42), .05); k.part = 'skin'; L.append(k)
    for s in (-1, 1):   # the eyes: white, iris, pupil, and the light in them
        n, m = 20, 28; p, q, col = [], [], []; a = V(s * .015, -1, -.01); a /= np.linalg.norm(a); u = np.cross(a, V(0, 0, 1)); u /= np.linalg.norm(u); w = np.cross(u, a)
        for i in range(n + 1):
            t = (i / n) ** 1.25 * 1.75
            for j in range(m): g = j / m * 2 * math.pi; d = a * math.cos(t) + (u * math.cos(g) + w * math.sin(g)) * math.sin(t); p.append(V(s * 3.6, -7.55, 13.05) + d * 2.0); lit = (math.cos(g) * .5 + math.sin(g) * .75); e = hx(eyes); r = t / .47; col.append(hx('#17110f') if r < .42 else e * (.98 - .38 * lit) if r < .86 else e * .30 if r < 1.04 else hx('#e2d6c8') * (1 - .26 * max(0, lit)))
        for i in range(n):
            for j in range(m): b, d = i * m + j, i * m + (j + 1) % m; q.append((b, d, d + m, b + m))
        e = Skin.of(np.array(p), q); e.c = np.array(col); e.part = 'eye'; L.append(e); h = lock([V(s * 3.6 - .50, -9.50, 13.30), V(s * 3.6 - .32, -9.50, 13.30)], [.11, .11], [.04, .04], (0, -1, 0), 2, 0, 8); h.paint((1, 1, 1)); h.part = 'eye'; L.append(h)
    H, D, T = (hx(q) for q in hair); R = np.random.RandomState(seed); C0, SR = V(0, 1.6, 17.0), V(8.7, 10.6, 9.7)
    def tint(s, t, base=0): s.c = np.clip(lerp(lerp(D, H, np.clip(t * 2.2 + base, 0, 1)[:, None]), T, (ss(.45, 1.0, t) * .55)[:, None]) * (.88 + .24 * R.rand()), 0, 1); return s
    def along(s, sides, seg): return np.concatenate([np.repeat(np.linspace(0, 1, seg + 1), sides)])
    def strand(P, w, th, up, seg=9): s = lock(P, w, th, up, seg, .55, 6); return tint(s, along(s, 6, seg))
    def out(p): d = (p - C0) / SR ** 2; return d / np.linalg.norm(d)
    def snap(p, lift):
        d = (p - C0) / np.linalg.norm(p - C0); T = np.linspace(5.5, 15, 60); v = f.at(C0 + d * T[:, None]); i = np.nonzero(v > 0)[0]; r = T[i[0]] - .08 if len(i) else 10; return C0 + d * r + out(C0 + d * r) * lift
    def on(th, ph, lift=1.0): d = V(math.sin(th) * math.sin(ph), -math.cos(th) * math.sin(ph), math.cos(ph)); r = 1 / np.linalg.norm(d / SR); return snap(C0 + d * r, lift)
    # brows
    for s in (-1, 1):
        for i in range(3): t = i / 2; B = [snap(V(s * x0, -9.4 + .062 * x0 * x0, 14.75 + (.42 if style == 'smith' else .95) * math.sin(min(1, (x0 - .9) / 5.6) * 2.35) + dz), .16) for x0, dz in ((lerp(.95, 2.2, t), -.22 + .16 * i), (lerp(2.4, 3.6, t), .06 * i), (lerp(4.0, 5.0, t), .04 * i), (lerp(5.6, 6.7, t), -.12 + .05 * i))]; L.append(strand(B, [.16, .40, .34, .05], [.10, .20, .17, .03], (s * .2, -1, .25), 8)); L[-1].part = 'brow'
    if style:
        SM = style == 'smith'; knot = V(0, 12.9, 15.5) if SM else V(0, 12.4, 20.0); kd = (knot - C0) / SR; kd /= np.linalg.norm(kd); ku = np.cross(kd, V(1, 0, 0)); ku /= np.linalg.norm(ku); kw = np.cross(kd, ku)
        cap = Field((-12, -12.5, 5), (12, 15.5, 30.5), .20); cap.ell(C0 + V(0, .2, .1), SR + 1.1); CX = np.stack(np.broadcast_arrays(*cap.grid()[1:]), -1).astype(float); hd = f.at(CX.reshape(-1, 3)).reshape(CX.shape[:3]); cap.d = np.where(CX[..., 2] > 9, np.minimum(cap.d + .35, hd - 1.15 + .9 * ss(4, 0, CX[..., 1] + 9)), cap.d).astype(F)      # one combed mass: every furrow runs from the brow to the knot
        def comb(X, Y, Z):
            d = [(X - C0[0]) / SR[0], (Y - C0[1]) / SR[1], (Z - C0[2]) / SR[2]]; n = np.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2) + 1e-6; d = [q / n for q in d]; a = d[0] * ku[0] + d[1] * ku[1] + d[2] * ku[2]; b = d[0] * kw[0] + d[1] * kw[1] + d[2] * kw[2]; c = np.clip(d[0] * kd[0] + d[1] * kd[1] + d[2] * kd[2], -1, 1); psi = np.arctan2(b, a); th = np.arccos(c); return psi, th
        def grooves(X, Y, Z): psi, th = comb(X, Y, Z); w = noise(psi * 2.2 + 3, th * 1.6, 5.5); return .55 * (np.abs(np.sin(psi * 8.5 + 2.4 * w)) ** .6 - .62) + .24 * (np.abs(np.sin(psi * 21 + 5 * w)) ** .7 - .6), psi, th
        def line(X, Y): az = np.abs(np.arctan2(X, -(Y - 1.6))); return 19.7 + .5 * np.exp(-(X / 1.2) ** 2) * -1 + .7 * np.exp(-((az - .62) / .2) ** 2) - ((3.0 * ss(.80, 1.12, az) + 5.6 * ss(1.80, 2.02, az) + 5.0 * ss(2.0, 2.5, az)) if NEW else (2.2 * ss(.75, 1.05, az) + 6.4 * ss(1.60, 1.85, az) + 5.0 * ss(1.9, 2.5, az)))
        def full(X, Y, Z): g, psi, th = grooves(X, Y, Z); h = Z - line(X, Y) + 1.1 * (noise(psi * 7, 3.3) - .5) + .7 * (np.abs(np.sin(psi * 17)) - .5); return -1.75 * (1 - ss(-.4, 3.4, h)) - 2.2 * ss(.3, -1.2, h) + g * ss(-.2, 2.0, h) * ss(.10, .5, th) * (.45 + .55 * ss(1.1, .8, np.abs(np.arctan2(X, -(Y - 1.6)))))
        cap.push(full); q = cap.mesh(9000); q = trim(q, lambda p: p[:, 2] > line(p[:, 0], p[:, 1]) - 1.6); g, psi, th = grooves(q.p[:, 0], q.p[:, 1], q.p[:, 2]); st = noise(psi * 14, th * 1.2, 2.2); q.c = np.clip(lerp(lerp(D, H, np.clip(.62 + g * .75, 0, 1)[:, None]), T, (ss(.58, .85, st) * .45)[:, None]), 0, 1); q.normals(); L.append(q)
        for i in range(9):       # a few locks laid over it, so it is not one shell
            t0 = lerp(-1.15, 1.15, i / 8) + R.uniform(-.06, .06); p0 = R.uniform(.80, 1.16) - .08 * abs(t0); a = on(t0, p0, 0); Q = [snap(lerp(a, knot, u), h) for u, h in (((.02, .20), (.2, .98), (.45, 1.40), (.7, 1.5)) if NEW else ((.02, .35), (.2, 1.42), (.45, 1.85), (.7, 1.8)))] + [knot + V(R.uniform(-.5, .5), -.4, R.uniform(-.5, .5))]; L.append(strand(Q, [.10, .62, .85, .7, .4], [.05, .22, .34, .32, .25], lambda p: out(p), 14))
        CL = [(-1.0, -5.6), (-.76, -3.0), (-.52, -6.4), (-.28, -4.4), (-.06, -5.8), (.18, -3.6), (.42, -6.8), (.66, -4.0), (.88, -2.2), (1.0, -5.0)]
        if SM: CL = [(u, 1.6 + 1.2 * math.sin(i * 2.4) + 2.2 * abs(u)) for i, (u, _) in enumerate(CL)]
        if NEW:      # the ground under the length: a dark mat close to the neck, so that no skin shows between the locks, its edge in clumps
            nr, na, A_ = 9, 45, np.linspace(-1.12, 1.12, 45); G_ = np.zeros((nr, na, 3)); mat = []
            for j, u in enumerate(A_):
                az = math.pi + u; a = on(az, 1.45, .10); b = on(az, 1.66, .30); o = V(math.sin(az), -math.cos(az), 0); ln = -6.0 + 1.6 * abs(math.sin(u * 7.2 + .6)) + 3.0 * ss(.75, 1.12, abs(u))
                for i in range(nr): t = max(0, (i - 1) / (nr - 2)); r = lerp(1.0, .70, math.sin(min(1, t * 1.15) * 1.7)); q = a if i == 0 else V(b[0] * r, 1.6 + (b[1] - 1.6) * r, lerp(b[2], ln, t)); G_[i, j] = q + o * (.10 * math.sin(u * 26) - .15) * ss(0, .3, t)
            for th in (0, .22): mat.append((G_ - np.stack([np.sin(math.pi + A_), -np.cos(math.pi + A_), A_ * 0], 1)[None] * th).reshape(-1, 3))
            I_ = np.arange(nr * na).reshape(nr, na); qa = np.stack([I_[:-1, :-1], I_[:-1, 1:], I_[1:, 1:], I_[1:, :-1]], -1).reshape(-1, 4); n_ = nr * na; rm = I_[-1]; F_ = [tuple(q) for q in qa] + [tuple(q[::-1] + n_) for q in qa] + [(rm[j + 1], rm[j], rm[j] + n_, rm[j + 1] + n_) for j in range(na - 1)]
            g = Skin.of(np.concatenate(mat), F_); g.normals(); d0 = (g.n[:n_] * np.stack([np.sin(math.pi + A_), -np.cos(math.pi + A_), A_ * 0], 1)[None].repeat(nr, 0).reshape(-1, 3)).sum()
            if d0 < 0: g.f = g.f[:, ::-1]
            g.c = np.clip(D[None] * (.52 + .30 * noise(np.tile(np.repeat(A_[None], nr, 0).ravel() * 14, 2), 3.3))[:, None], 0, 1); g.tag = 'hair'; L.append(g)
            CL = [(-1.0, -5.4), (-.80, -3.4), (-.60, -6.2), (-.40, -4.2), (-.20, -6.0), (0, -3.8), (.20, -6.4), (.40, -4.0), (.60, -6.6), (.80, -3.6), (1.0, -5.0)]
        for ci, (cu, cz) in enumerate(CL):       # the length below, in clumps that gather toward the nape, the outermost lying forward over the shoulders
            for k in range(6):
                u = cu + R.uniform(-.15, .15); u = math.copysign(min(abs(u), .80 + .04 * (k % 3)), u) if NEW else u; az = math.pi + u * 1.46; au = abs(u); r0 = [.35, .6, .9, 1.15, 1.35, 1.0][k]; a = on(az, 1.18 + .10 * au, r0 * .4); b = on(az, 1.62, r0 + .1); azc = math.pi + cu * ((1.22 if abs(cu) > .8 else 1.10) if NEW else (1.46 if abs(cu) > .8 else 1.15)); fw = 1 if abs(cu) > .8 and not SM else 0; wv = ci * 1.7; am = .55 + .2 * (ci % 3); ln = cz + R.uniform(-1.3, 1.3) * (.45 if NEW else 1) + ((.9 if NEW else 1.6) if k == 5 else 0); o = V(math.sin(azc), -math.cos(azc), 0); sd = V(math.cos(azc), math.sin(azc), 0); Q = [a, b]
                for t in (.25, .5, .75, 1.0):
                    aa = lerp(az, azc, ss(0, .8, t)); rad = lerp(1.0, .70 if not fw else .90, math.sin(min(1, t * 1.15) * 1.7)); q = V(0, 1.6, 0) + (V(b[0], b[1] - 1.6, 0) @ np.array(((math.cos(aa - az), math.sin(aa - az), 0), (-math.sin(aa - az), math.cos(aa - az), 0), (0, 0, 1)))) * rad; q[2] = lerp(b[2], ln, t); q += sd * am * math.sin(t * 5.4 + wv) * t + o * (.5 * math.sin(t * 4.2 + wv) * t + .55 * r0 * (1 - (.92 if NEW else .6) * t) + 1.0 * ss(.65, 1, t)); q[1] -= fw * 5.0 * ss(.25, 1.1, t); q[0] += fw * np.sign(cu) * 1.0 * ss(.2, .9, t); Q.append(q)
                g = strand(Q, [1.0, 1.35, 1.3, 1.05, .55, .03] if not NEW else [1.0, 1.35, 1.30, 1.15, .80, .04], [.3, .55, .62, .50, .25, .03] if not NEW else [.3, .55, .62, .56, .40, .04], lambda p, o=o: o, 11); g.tag = 'hair'; L.append(g)
        if NEW:       # short hair combed back from the temple over the ear's top, and a sideburn that hangs from it
            Q_ = np.random.RandomState(11)
            def lay(P, w, th, up, seg): g = lock(P, w, th, up, seg, .55, 6); t = along(g, 6, seg); g.c = np.clip(lerp(lerp(D, H, np.clip(t * 1.8 + .25, 0, 1)[:, None]), T, (ss(.55, 1.0, t) * .35)[:, None]) * (.86 + .24 * Q_.rand()), 0, 1); return g
            for s in (-1, 1):
                for i in range(12):
                    t = i / 11; z0 = lerp(19.0, 12.2, t); y0 = -4.2 + 2.7 * ss(18.5, 12.5, z0) + Q_.uniform(-.3, .3); J_ = Q_.uniform(-.25, .25); w = Q_.uniform(.48, .72)
                    K = [(y0, z0, .06), (y0 + 2.2, z0 - .5 + J_, .44), (2.0, 16.9 + 1.5 * (1 - t * 2.4) + J_, .62), (4.8, 15.4 + 1.2 * (1 - t * 2.4), .20)] if t < .42 else [(y0, z0, .06), (y0 + .9, z0 - 1.1, .40), (min(y0 + 1.5, -.7 + J_), z0 - 2.7, .42), (min(y0 + 1.6, -.9 + J_), z0 - 4.4, .10)]; L.append(lay([snap(V(s * 8.5, y, z), h) for y, z, h in K], [.16, w, w * .95, .06], [.06, .26, .26, .03], lambda p: out(p), 8))
        def braid(P, r, n, tie=True):
            for i in range(n):
                t = i / n; a = spline(P, t); b = spline(P, min(1, t + 1.55 / n)); d = b - a; d /= np.linalg.norm(d); u = out(a) if a[2] > 12 else V(a[0] * .4, (a[1] - 1) or 1, 0); u = u - d * (u @ d); u /= np.linalg.norm(u) + 1e-9; sd = np.cross(d, u) * (1 if i % 2 else -1); rr = r * (1 - .35 * t); L.append(strand([a + sd * rr * .95, (a + b) / 2 + sd * rr * .15 + u * rr * .35, b - sd * rr * .55], [rr * .55, rr * .95, rr * .4], [rr * .5, rr * .8, rr * .3], u, 5))
            e = spline(P, 1.0); d = e - spline(P, .93); d /= np.linalg.norm(d)
            if tie: s = lock([e - d * .5, e + d * .5], [r * .72, r * .72], [r * .72, r * .72], (0, -1, .1), 2, 0, 8); s.paint(hx('#5b3f28')); L.append(s); [L.append(strand([e + d * .4, e + d * 1.6 + V(R.uniform(-.4, .4), R.uniform(-.4, .4), 0), e + d * 2.9 + V(R.uniform(-.8, .8), R.uniform(-.5, .5), 0)], [r * .5, r * .5, .06], [r * .4, r * .4, .05], (0, -1, 0), 4)) for _ in range(4)]
        for s in (-1, 1) if not SM else (): braid([on(s * 1.05, 1.17, .9), on(s * 1.5, 1.22, 1.75), on(s * 2.1, 1.20, 1.9), knot + V(s * 1.0, .2, -.3)], .95, 11, False)
        nb = len(L); [L.append(strand([knot + V(0, .2, .1), knot + V(math.cos(i) * .7, 1.5, -1.0 + math.sin(i) * .5), knot + V(math.cos(i) * 1.1, 1.7, -4.2), knot + V(math.cos(i) * .8 + R.uniform(-.4, .4), .9, -7.5 + R.uniform(-1.2, 1.2))], [.7, .95, .8, .05], [.5, .7, .5, .04], (0, 1, .2), 9)) for i in range(8)] if SM else braid([knot + V(0, .3, .2), knot + V(0, 1.0, -2.5), V(0, 12.7, 11), V(0, 11.3, 4.5), V(.2, 11.6, -2.0), V(.1, 12.6, -9.0)], 2.2, 13)
        for g in L[nb:]: g.tag = 'braid'
        s = lock([knot + V(0, .1, .4), knot + V(0, 1.1, -.9)], [1.75, 1.75], [1.6, 1.6], (0, 0, 1), 3, 0, 10); s.paint(hx('#5b3f28')); L.append(s)
        for s, x0 in ((1, 2.6), (-1, 4.2)) if not SM else ((1, 5.0),): a = on(s * x0 / 9, .98, 1.0); b = snap(a + V(s * 1.6, -1.0, -3.0), .8); c = snap(a + V(s * 3.0, 0, -4.8), .7); L.append(strand([a, snap(a + V(s * .5, -1.0, -1.6), .95), b, c, c + V(s * .4, -.1, -.9)], [.22, .33, .28, .2, .04], [.16, .2, .17, .12, .03], (0, -1, .3), 10))   # what came loose in the sea
    if beard:
        b = Field((-11, -14, -6), (11, 4, 20), .28)
        for s in (-1, 1): b.chain([snap(V(s * 8.7, -1.0, 18.0), -.15), snap(V(s * 8.5, -1.0, 14.5), -.10), snap(V(s * 8.2, -1.0, 11.0), 0), (s * 7.0, -.8, 6.0), (s * 4.6, -5.2, 3.0), (s * 1.6, -8.5, 1.4)], [.75, .75, .95, 1.7, 2.35, 2.6], .9)
        b.ell((0, -8.9, 1.2), (2.9, 2.5, 3.0), 1.6); b.ell((0, -10.8, 5.75), (2.35, 1.5, .85), .4, cut=True); q = b.mesh(2000); q.normals(); q.c = np.clip(lerp(D, H, (.25 + .55 * fbm(q.p[:, 0] * .9, q.p[:, 1] * .5, q.p[:, 2] * .25))[:, None]), 0, 1); L.append(q)
        def bsnap(p, lift): d = p - V(0, 1.6, p[2] + 1.5); d /= np.linalg.norm(d); o = V(0, 1.6, p[2] + 1.5); T = np.linspace(3, 15, 80); v = np.minimum(f.at(o + d * T[:, None]), b.at(o + d * T[:, None])); i = np.nonzero(v > 0)[0]; return o + d * (T[i[0]] + lift) if len(i) else p
        for row, (n, z0, ln, w) in enumerate([(17, 5.4, 6.6, .92), (17, 3.9, 6.8, 1.0), (15, 2.1, 6.2, 1.05), (11, .4, 5.4, 1.0)] if not NEW else [(26, 5.3, 6.4, .60), (19, 3.9, 6.8, .88), (15, 2.1, 6.2, 1.05), (11, .4, 5.4, 1.0)]):
            for i in range(n):
                u = lerp(-1, 1, i / (n - 1)) + R.uniform(-.02, .02); au = abs(u); t = au ** 1.15; a = V(7.75 * math.sin(u * 1.5) * (1 - .07 * row), lerp(-10.9 + row * .3, .2, t ** 1.6), z0 + 5.2 * t ** 1.7 - (1.5 if row == 0 and au < .28 else 0)); a[2] += R.uniform(-.7, .5) if NEW and row == 0 else 0; a = bsnap(a, .05) if row < 3 else a; l = ln * (1 - .42 * t) * R.uniform(.85, 1.15); o = V(math.sin(u * 1.5), -math.cos(u * 1.5), 0); dr = V(-u * .75, -.55 - .75 * au, 0)
                L.append(strand([a - o * 1.3 + V(0, 0, 1.0), a + o * .05 + V(0, 0, -.15 * l), a + o * .50 + dr * .6 + V(0, 0, -.5 * l), a + o * .35 + dr * 1.5 + V(R.uniform(-.25, .25), 0, -.85 * l), a + o * .05 + dr * 2.4 + V(0, 0, -1.15 * l)], [w * .3, w * .8, w, w * .62, .05], [.10, .34, .42, .28, .04], o, 8)); L[-1].part = 'beard' + str(row)
        if NEW:      # the beard's upper edge: short single hairs lying down the cheek, thinner and paler upward
            for i in range(58):
                u = lerp(-1, 1, i / 57) + R.uniform(-.022, .022); au = abs(u); t = au ** 1.15
                if au < .20 or au > 1 or R.rand() < .15: continue
                up_ = 1.1 * R.rand() ** 1.6; a = bsnap(V(7.75 * math.sin(u * 1.5), lerp(-10.9, .2, t ** 1.6), 6.7 + 4.6 * t ** 1.7 + up_), .0); l = R.uniform(1.8, 3.0); o = V(math.sin(u * 1.5), -math.cos(u * 1.5), 0); sw = R.uniform(.7, 1.6); b_ = bsnap(a + V(-u * .4 * sw, -.45 * au * sw, -.5 * l), .10); g = strand([a, b_, bsnap(a + V(-u * .9 * sw, -1.0 * au * sw, -l), .12)], [.05, lerp(.36, .20, up_ / 1.1), .12], [.02, .09, .05], o, 4); g.part = 'beard0'; L.append(g)
        for i in range(11): u = (i - 5) / 5; k_ = [0, .34, .12, .42][i % 4] if NEW else 0; L.append(strand([V(u * 1.7, -8.4 - k_ * .6, 5.2 + k_ * .9), V(u * 1.9, -11.3 + .5 * abs(u) - k_, 1.8), V(u * 1.6 + R.uniform(-.2, .2), -11.7 + .6 * abs(u) + R.uniform(-.2, .2), -1.8), V(u * .8 + R.uniform(-.4, .4), -10.2, -6.0 + abs(u) * 2.2 + R.uniform(-.5, .5))], [.45, .68, .62, .06], [.4, .65, .6, .08], (0, -1, 0), 9))
        for s in (-1, 1):       # the moustache
            for i, (x0, zz, ln) in enumerate([(.15, 7.65, 1), (.55, 7.9, 1.05), (1.2, 7.95, 1.0), (.2, 7.15, .8)]): L.append(strand([V(s * x0, -10.5 + i * .08, zz), V(s * (x0 + 1.3), -11.05 + .15 * x0, zz - .55), V(s * (x0 + 2.7) * ln, -10.4 + .2 * x0, zz - 1.9), V(s * (x0 + 3.2) * ln, -9.7, zz - 4.0)], [.42, .72, .62, .07], [.4, .55, .42, .06], (s * .3, -1, .15), 8)); L[-1].part = 'mo'
    if NEW:      # his teeth, kept behind the lips until he grits them
        T_ = np.linspace(-1, 1, 15); g = lock([V(2.0 * u, -9.15 + 1.15 * u * u, 6.05) for u in T_], [.52, .60, .60, .52], [.10, .10], (0, -1, 0), 28, 0, 6); g.c = np.clip(hx('#cdbd9f') * (1 - .45 * np.exp(-((np.abs((g.p[:, 0] / .50) % 1 - .5) - .5) / .10) ** 2) - .55 * np.exp(-((g.p[:, 2] - 6.05) / .10) ** 2))[:, None], 0, 1); g.part = 'teeth'; L.append(g)
    for q in L: q.p = q.p * .0101 + V(0, .012, 1.5735); q.n = None; q.tag = getattr(q, 'tag', 'head')
    return L
def face_keys(L):
    """what the page can move in his face, for the pieces L: {name: how far each corner goes at one}. lids: the eyes shut; brow: the brows drawn down and together, the eyes narrowed; grit: the lips drawn back from the teeth"""
    o = {k: [] for k in ('lids', 'brow', 'grit')}; E = V(3.6, -7.55, 13.05)
    for q in L:
        p = (q.p - V(0, .012, 1.5735)) / .0101; part = getattr(q, 'part', ''); s = np.sign(p[:, 0]) + (p[:, 0] == 0); x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; Z0 = np.zeros((len(p), 3)); skin = part == 'skin'
        def lid(top, low):
            """the lids' edges drawn over the ball: the upper to `top` and the lower to `low` of the way to where they meet"""
            if not skin: return Z0
            r = np.hypot(y - E[1], z - E[2]); rr = np.linalg.norm(np.stack([x, y, z], 1) - E, axis=1); th = np.arctan2(z - E[2], -(y - E[1])); u = np.clip((x - 3.68) / 1.70, -1, 1); h = .60 * np.sqrt(np.maximum(0, 1 - u * u)) + .02; mid = 12.84 + (x - 3.68) * .12; R_ = np.sqrt(np.maximum(.3, 2.12 ** 2 - (x - E[0]) ** 2)); a1 = np.arcsin(np.clip((mid + h - E[2]) / R_, -.95, .95)); a0 = np.arcsin(np.clip((mid - h - E[2]) / R_, -.95, .95)); am = lerp(a0, a1, .22); up = a1 + .62; dn = a0 - .62; mt = lerp(a1, am, top); mb = lerp(a0, am, low)
            t1 = np.where(th >= a1, lerp(mt, up, np.clip((th - a1) / (up - a1), 0, 1)), np.where(th >= am, lerp(am, mt, np.clip((th - am) / (a1 - am + 1e-6), 0, 1)), np.where(th >= a0, lerp(mb, am, np.clip((th - a0) / (am - a0 + 1e-6), 0, 1)), lerp(dn, mb, np.clip((th - dn) / (a0 - dn), 0, 1))))); t1 = np.where((th > up) | (th < dn), th, t1)
            k = ss(2.25, 1.75, np.abs(x - 3.68)) * ss(-7.6, -8.2, y) * ss(3.1, 2.5, rr); g = (t1 - th) * k; c, n = np.cos(g), np.sin(g); vy, vz = -(y - E[1]), z - E[2]; r1 = np.maximum(1, 2.16 / np.maximum(rr, 1e-6)) ** (np.abs(g) > .02); return np.stack([x * 0, -(vy * c - vz * n) * r1 + vy, (vy * n + vz * c) * r1 - vz], 1)
        bz = np.exp(-((z - 15.2) / 1.9) ** 2) * ss(7.6, 5.6, x) * ss(-5.0, -7.5, y) if skin or part == 'brow' else x * 0; inn = ss(6.5, 1.0, x); fr = np.stack([-s * .34 * bz * inn, -.10 * bz * inn, -(.38 + .62 * inn) * bz], 1); o['brow'].append(fr + lid(.20, .06))
        o['lids'].append(lid(1.0, 1.0) + (np.stack([x * 0, x * 0, -.20 * bz], 1)))
        g = Z0.copy()
        if skin or part in ('mo', 'beard0', 'beard1', 'beard2', 'beard3', 'beard', 'hairs'):
            m = np.exp(-(x / 3.2) ** 4) * ss(-7.0, -8.6, y) * ss(9.2, 7.6, z) * ss(1.2, 3.8, z); hi = ss(5.75, 6.45, z); g[:, 2] = m * lerp(-.62, .62, hi); g[:, 0] = s * m * .30 * ss(.6, 2.6, x); g[:, 1] = m * .10
            if skin: gap = np.exp(-((z - 6.1) / .55) ** 2) * ss(2.7, 2.0, x) * ss(-8.6, -9.4, y); g[:, 1] += gap * .95; ck_ = np.exp(-((x - 4.6) / 1.9) ** 2 - ((z - 9.6) / 1.8) ** 2) * ss(-4, -6.5, y); g[:, 2] += ck_ * .42; g[:, 1] -= ck_ * .22
            elif part == 'mo': g = np.stack([s * .22 * ss(0, 2.5, x), x * 0 - .12, .62 * ss(9, 7.2, z) * 0 + .60 * ss(3.4, 6.8, z)], 1)
            else: g = np.stack([x * 0, x * 0, -.50 * np.exp(-(x / 3.6) ** 4) * ss(-6.5, -8.5, y)], 1)
        elif part == 'teeth': g = np.stack([x * 0, x * 0 - 1.05, x * 0], 1)
        o['grit'].append(g + lid(.0, .15))
    return {k: np.concatenate(v) * .0101 for k, v in o.items()}
def limbs_skin(chest=True, fist=0.0):
    """arms from inside the sleeve to the fingertips, legs from the thigh to the toes, the chest where the shirt is open"""
    out = []; f = Field((.12, -.13, 1.27), (.97, .13, 1.58), .0042); s1, el, wr = J['sh'], J['el'], J['wr']
    f.ell((.212, .016, 1.446), (.060, .050, .053)); f.limb(s1, el, .044, .040, .02); f.ell((.345, -.006, 1.438), (.090, .036, .038), .02); f.ell((.34, .034, 1.434), (.095, .033, .037), .02); f.ell((.474, .028, 1.420), (.036, .036, .036), .02); f.limb(el, wr, .040, .0262, .02, flat=.86); f.ell((.555, -.012, 1.430), (.085, .040, .040), .022); f.ell((.56, .034, 1.415), (.09, .032, .038), .022); f.ell((.735, .036, 1.424), (.014, .012, .012), .012)
    f.box((.782, .008, 1.413), (.047, .045, .0165), rd=.014, k=.022); f.ell((.765, -.030, 1.405), (.036, .020, .020), .015, rot(0, 0, -.5)); f.ell((.77, .034, 1.405), (.035, .015, .017), .012)
    for i, (y, L0, r) in enumerate([(-.031, .036, .0112), (-.0085, .040, .0116), (.0135, .037, .0112), (.0345, .029, .0098)]):   # the fingers, a little curled, as a hand hangs
        p = V(.826 - abs(i - 1.2) * .004, y, 1.414); c = .40 + .11 * i + .25 * fist; d = V(math.cos(c), y * .5, -math.sin(c)); q = p + d * L0; f.limb(p - V(.012, 0, 0), q, r * 1.04, r * .95, .011); c += .60 + .75 * fist; e = q + V(math.cos(c), y * .3, -math.sin(c)) * L0 * .72; f.limb(q, e, r * .97, r * .88, .003); c += .50 + .75 * fist; g = e + V(math.cos(c), 0, -math.sin(c)) * L0 * .50; f.limb(e, g, r * .88, r * .74, .003); f.ell(p + V(-.002, 0, .010), (.010, .009, .006), .008)
    a, b, c = V(.752, -.032, 1.400), V(.788, -.054 + .012 * fist, 1.384 - .010 * fist), V(.824 - .012 * fist, -.052 + .022 * fist, 1.368 - .012 * fist); f.limb(a, b, .0165, .0135, .012); f.limb(b, c, .0132, .0118, .003); f.limb(c, c + V(.024, -.002, -.008), .0118, .0095, .003)
    f.halve(0, .20, 1); arm = f.mesh(6000); arm.normals(); p = arm.p; c = np.broadcast_to(SKIN, p.shape).copy(); kn = np.exp(-((p[:, 0] - .828) / .012) ** 2) * ss(1.412, 1.424, p[:, 2]); tip = ss(.865, .90, p[:, 0]); elb = np.exp(-((p - V(.474, .055, 1.42)) ** 2).sum(1) / .0016); c = lerp(c, hx('#e6bd9c'), (ss(.46, .38, p[:, 0]) * .8)[:, None]); c = lerp(c, SKIN_R, np.clip(kn * .5 + tip * .4 + elb * .5 + (.10 + .42 * noise(p[:, 0] * 9, p[:, 1] * 14, p[:, 2] * 14)) * ss(.48, .56, p[:, 0]) * ss(1.39, 1.43, p[:, 2]), 0, 1)[:, None]); c = lerp(c, SKIN_D, (ss(1.42, 1.385, p[:, 2]) * .22)[:, None]); arm.c = c * (.96 + .08 * fbm(p[:, 0] * 30, p[:, 1] * 30, p[:, 2] * 30))[:, None]; arm.shade(f, .020, (.62, .44, .40), .06); out.append(arm)
    f = Field((-.02, -.24, -.01), (.22, .14, .72), .0045); kn, an = J['kn'], J['an']
    f.limb((.098, .012, .74), kn, .078, .056, .02); f.ell((.098, -.028, .505), (.036, .030, .042), .02); f.limb(kn + V(0, .006, -.02), an + V(0, .010, .005), .050, .029, .02); f.chain([(.080, .024, .475), (.076, .040, .385), (.083, .036, .275), (.088, .032, .15)], [.030, .038, .032, .016], .05); f.chain([(.118, .024, .475), (.122, .036, .400), (.110, .034, .29), (.094, .032, .16)], [.028, .034, .028, .014], .05); f.limb((.104, -.014, .45), (.094, -.008, .08), .030, .020, .05); f.smooth(2); f.ell((.060, .010, .088), (.012, .015, .015), .012); f.ell((.118, .016, .078), (.012, .015, .015), .012); f.limb((.090, .040, .16), (.090, .042, .05), .013, .017, .015)
    f.ell((.092, .036, .034), (.032, .036, .034), .02); f.chain([(.092, .010, .062), (.100, -.045, .048), (.112, -.100, .026)], [.034, .032, .026], .02, flat=1.0); f.ell((.112, -.105, .021), (.047, .042, .022), .02, rot(0, 0, .2)); f.ell((.124, -.020, .022), (.022, .06, .020), .02)
    for x, y, r, l in [(.083, -.170, .0165, .024), (.106, -.176, .0118, .021), (.126, -.170, .0112, .019), (.144, -.158, .0106, .018), (.160, -.140, .0100, .016)]: f.limb((x + (.112 - x) * .25, y + .050, .020), (x, y, .013), r * .95, r, .008); f.ell((x, y - .002, .012), (r * 1.02, r * 1.15, r * .82), .004)
    f.d = np.maximum(f.d, np.broadcast_to(-f.grid()[3], f.d.shape)); f.halve(2, .60, -1); leg = f.mesh(9000); leg.normals(); p = leg.p; c = np.broadcast_to(SKIN * .98, p.shape).copy(); nail = np.zeros(len(p)); kk = np.exp(-((p - V(.098, -.055, .50)) ** 2).sum(1) / .0018); toe = ss(-.13, -.17, p[:, 1]) * ss(.12, .04, p[:, 2]); hl = np.exp(-((p - V(.092, .068, .035)) ** 2).sum(1) / .0012); c = lerp(c, SKIN_R, np.clip(kk * .45 + toe * .5 + hl * .5, 0, 1)[:, None])
    for x, y, r in [(.083, -.181, .0095), (.106, -.184, .0066), (.126, -.177, .0062), (.144, -.164, .0058), (.160, -.146, .0052)]: nail += np.exp(-(((p[:, 0] - x) / r) ** 4 + ((p[:, 1] - y) / (r * 1.1)) ** 4)) * (leg.n[:, 2] > .2)
    c = lerp(c, hx('#efcbb0'), np.clip(nail, 0, 1)[:, None] * .8); c = lerp(c, hx('#e6bd9c'), (ss(.12, .24, p[:, 2]) * ss(.46, .36, p[:, 2]) * .5)[:, None]); dn = fbm(p[:, 0] * 16, p[:, 1] * 16, p[:, 2] * 9); c = lerp(c, hx('#7a5a42'), np.clip(ss(.05, 0, p[:, 2]) * (.35 + .5 * dn) + ss(.30, .06, p[:, 2]) * ss(.40, .62, dn) * .75 + np.exp(-((p - V(.098, -.055, .50)) ** 2).sum(1) / .0022) * ss(.35, .6, dn) * .7, 0, 1)[:, None]); leg.c = c; leg.shade(f, .022, (.62, .44, .40), .05); out.append(leg)
    L = []
    for s in out: m = Skin(s.p * V(-1, 1, 1), s.f[:, ::-1]); m.c = s.c.copy(); m.n = s.n * V(-1, 1, 1); L += [s, m]
    if chest:
        f = Field((-.2, -.13, 1.18), (.2, .15, 1.64), .006); f.ell((0, .02, 1.33), (.142, .088, .15)); f.chain([(0, .035, 1.44), (0, .034, 1.58)], [.075, .062], .04)
        for s in (-1, 1): f.ell((s * .070, -.044, 1.370), (.080, .034, .062), .03); f.limb((s * .020, -.055, 1.462), (s * .16, .0, 1.482), .013, .012, .014); f.chain([(s * .16, .02, 1.440), (s * .085, .042, 1.478), (s * .040, .046, 1.565)], [.028, .032, .032], .03); f.chain([(s * .016, -.045, 1.468), (s * .045, -.005, 1.56), (s * .06, .03, 1.62)], [.013, .015, .012], .012)
        f.ell((0, -.062, 1.468), (.014, .016, .014), .012, cut=True); f.halve(2, 1.612, -1); k = f.mesh(3600); k.normals(); p = k.p; k.paint(SKIN); k.c = lerp(k.c, SKIN_R, (np.exp(-((p - V(0, -.09, 1.42)) ** 2).sum(1) / .004) * .28)[:, None]); k.shade(f, .03, (.60, .42, .38), .05); L.append(k)
    return L
def trim(s, keep):
    k = keep(s.p); f = s.f[k[s.f].all(1)]; u, i = np.unique(f, return_inverse=True); r = Skin(s.p[u], i.reshape(-1, 3)); r.c = s.c[u]; return r
def cloth_paint(k, f, base, dark, light, dirt=None, hem=None, weave=.05, reach=.035):
    k.normals(); p = k.p; n = fbm(p[:, 0] * 9 + 3, p[:, 1] * 9, p[:, 2] * 7); c = lerp(np.broadcast_to(base, p.shape), light, (ss(.5, .8, n) * .5)[:, None]); c = lerp(c, dark, (ss(.52, .25, n) * .45)[:, None]); c = c * (1 + weave * (noise(p[:, 0] * 150, p[:, 1] * 150, p[:, 2] * 150) - .5) * 2)[:, None]
    if dirt is not None: c = lerp(c, dirt[0], np.clip(dirt[1](p) * (.35 + .9 * fbm(p[:, 0] * 22, p[:, 1] * 22, p[:, 2] * 22)), 0, 1)[:, None])
    k.c = c; return k.shade(f, reach, tuple(np.clip(dark / np.maximum(base, .05) * .78, .25, .9)), .10)
def torso_cloth(f, off, z0, sleeve, flare=0.0, waist=1.035, belly=0.0, ds=0.0):
    """a shirt on the field f: loose by `off`, down to z0, its sleeves to `sleeve` along the arm"""
    f.ell((0, .016, 1.335), (.172 + off, .112 + off, .165), 0); f.ell((0, .010 - belly * .5, 1.13), (.160 + off, .105 + off + belly, .19), .06)
    f.ell((0, .036, 1.472), (.118 + off, .064 + off, .070), .05)
    f.chain([(0, .014, 1.06), (0, .014, .93), (0, .014, z0 - .06)], [.107 + off, .112 + off + flare * .6, .120 + off + flare], .05, flat=1.42, up=(1, 0, 0))
    for s in (-1, 1):
        f.ell((s * .075, -.044, 1.368), (.100 + off * .6, .042 + off * .6, .088), .06); f.ell((s * .088, .085, 1.355), (.070 + off * .5, .038 + off * .6, .085), .05); f.chain([(s * .055, .036, 1.500), (s * .180, .018, 1.452)], [.052 + off * .6, .060 + off * .5], .05); f.ell((s * .196, .016, 1.428), (.070, .060 + off * .5, .056 + off * .5), .05)
        if sleeve > .2: f.limb((s * .2, .017, 1.446), (s * sleeve, .02, 1.446 - .11 * (sleeve - .2)), .068 + off * .3 + ds, .070 + off * .55 + ds, .06)
    return f
def folds(f, amp=.008, waist=1.03, sleeve=True):
    """how it hangs: drawn in at the belt, gathered above it, pleated below, creased from the armpit"""
    def g(X, Y, Z):
        a = np.arctan2(X, -(Y - .012)); nz = noise(a * 2.2 + 5, Z * 3.0, 1.7); up = ss(waist + .30, waist + .02, Z) * ss(waist - .01, waist + .03, Z); dn = ss(waist, waist - .10, Z); body = ss(.215, .17, np.abs(X)); arm = 1 - body
        v = body * (up * amp * (np.sin(a * 13 + nz * 7 + Z * 9) * .8 + .5) + dn * amp * 1.35 * np.sin(a * 11 + nz * 5) * ss(waist + .02, waist - .16, Z)); r = np.abs(np.abs(X) - .15) ; cr = np.sin((np.abs(X) * .8 + (Z - 1.2) * 1.1) * 75 + nz * 5); v = v + body * amp * .5 * cr * ss(.06, .15, np.abs(X)) * ss(1.14, 1.24, Z) * ss(1.42, 1.33, Z); v = v - body * .011 * np.exp(-(X / .020) ** 2) * ss(.0, .05, Y) * ss(1.10, 1.18, Z) * ss(1.50, 1.42, Z) + body * .006 * np.exp(-((Z - waist - .055) / .030) ** 2) * (.4 + 1.3 * noise(a * 1.7 + 11, 2.2))
        if sleeve: aa = np.arctan2(Y - .018, Z - 1.44); v = v + arm * amp * .62 * np.sin(np.abs(X) * 62 + aa * 1.3 * np.sign(X) + nz * 9) * ss(.2, .27, np.abs(X)) * (.35 + noise(np.abs(X) * 14, aa * 1.6 + 7, 3.3))
        return v - body * .007 * np.exp(-((Z - waist) / .018) ** 2)
    return f.push(g)
def ring(f, z, r=.0085, off=.004, n=56, twist=22, cols=('#a98a5c', '#7d6240'), tilt=lambda a: 0.0):
    """a rope laid twice twisted round what the field holds at height z"""
    P = []
    for i in range(n + 1):
        a = i / n * 2 * math.pi; d = V(math.sin(a), -math.cos(a), 0); lo, hi = .04, .30
        for _ in range(18): m = (lo + hi) / 2; lo, hi = (m, hi) if f.at(np.array([V(0, .012, z + tilt(a)) + d * m]))[0] < 0 else (lo, m)
        P.append(V(0, .012, z + tilt(a)) + d * (lo + off))
    L = []
    for k in (0, 1):
        Q = []
        for i in range(n * 2 + 1): u = i / (n * 2); p = P[min(int(u * n), n - 1)] + (P[min(int(u * n) + 1, n)] - P[min(int(u * n), n - 1)]) * (u * n - min(int(u * n), n - 1)); a = u * 2 * math.pi; b = u * twist * 2 * math.pi + k * math.pi; Q.append(p + V(math.sin(a), -math.cos(a), 0) * math.cos(b) * r * .55 + V(0, 0, 1) * math.sin(b) * r * .55)
        s = lock(Q, [r * .72] * 2, [r * .72] * 2, (0, 0, 1), n * 2, 0, 5); s.paint(hx(cols[k])); L.append(s)
    return L, P
def rope(P, r=.0085, turns=6, cols=('#a98a5c', '#7d6240')):
    P = [V(*p) for p in P]; L = []; n = max(8, turns * 7)
    for k in (0, 1):
        Q = []
        for i in range(n + 1): u = i / n; p = spline(P, u); d = spline(P, min(1, u + .02)) - spline(P, max(0, u - .02)); d /= np.linalg.norm(d) + 1e-9; a = np.cross(d, V(.31, .2, .93)); a /= np.linalg.norm(a) + 1e-9; b = np.cross(d, a); g = u * turns * 2 * math.pi + k * math.pi; Q.append(p + (a * math.cos(g) + b * math.sin(g)) * r * .55)
        s = lock(Q, [r * .72] * 2, [r * .72] * 2, (0, .2, 1), n, 0, 5); s.paint(hx(cols[k])); L.append(s)
    return L
BONES = [('Hips', 'hips', 'sp', .125, 0), ('Spine', 'sp', 'sp1', .125, 0), ('Spine1', 'sp1', 'sp2', .125, 0), ('Spine2', 'sp2', 'neck', .125, 0), ('Neck', 'neck', 'head', .055, 0), ('Head', 'head', 'top', .085, 0), ('Shoulder', 'cl', 'sh', .062, 1), ('Arm', 'sh', 'el', .048, 1), ('ForeArm', 'el', 'wr', .038, 1), ('Hand', 'wr', 'ha', .032, 1), ('UpLeg', 'hip', 'kn', .078, 1), ('Leg', 'kn', 'an', .046, 1), ('Foot', 'an', 'ball', .034, 1), ('ToeBase', 'ball', 'toe', .024, 1)]
def weights(p, tau=.017, only=None):
    names, D = [], []
    for n, a, b, r, two in BONES:
        for s, t in (((1, 'Left'), (-1, 'Right')) if two else ((1, ''),)):
            A, B = (mir(J[a], s), mir(J[b], s)) if two else (J[a], J[b]); d = B - A; u = np.clip(((p - A) @ d) / (d @ d), 0, 1); q = p - A - u[:, None] * d; k = np.sqrt((q * (V(.72, 1, 1) if not two else V(1, 1, 1)) ** 1 * 1.0) @ np.ones(3) * 0 + (q ** 2 * (V(.55, 1, 1) if not two else V(1, 1, 1))).sum(1)) - r
            if two and n in ('UpLeg', 'Leg', 'Foot', 'ToeBase'): k = k + np.maximum(0, -s * p[:, 0] + .004) * 3.5
            names.append('mixamorig:' + t + n); D.append(np.maximum(k, -.02) if only is None or n in only else np.full(len(p), 9.0))
    D = np.array(D); W = np.exp(-(D - D.min(0)) / tau); W[W < .02] = 0; W /= W.sum(0); return names, W
HANG = [('hairA', (0, .10, 1.655), (0, .115, 1.56), 'mixamorig:Head'), ('hairB', (0, .115, 1.56), (0, .12, 1.47), 'hairA'), ('braidA', (0, .135, 1.72), (0, .13, 1.60), 'mixamorig:Head'), ('braidB', (0, .13, 1.60), (0, .135, 1.47), 'braidA')]
def arms_w(p, d):
    """the weights d of a garment with its sleeves smoothed at the elbow: sharp behind, where the bone stands out, slow in the crook, where the cloth gathers"""
    x = np.abs(p[:, 0]); u = ss(.33, .38, x); f = ss(.02, .05, p[:, 1]); t = ss(.474 - lerp(.085, .040, f), .474 + lerp(.070, .034, f), x); d = {k: np.broadcast_to(v, len(p)) * (1 - u) for k, v in d.items()}
    for s, n in ((1, 'Left'), (-1, 'Right')):
        w = u * (p[:, 0] * s > 0)
        for b, v in (('Arm', 1 - t), ('ForeArm', t)): k = 'mixamorig:' + n + b; d[k] = d.get(k, 0) + w * v
    return d
def hang(a, b, z0, z1, z2):
    """what swings: kept by the head at z0, by the first bone at z1, by the second at z2"""
    def f(p): z = p[:, 2]; u, v = ss(z0, z1, z), ss(z1, z2, z); return {'mixamorig:Head': 1 - u, a: u * (1 - v), b: u * v}
    return f
CAPE = [('cape' + n + str(i + 1), (x * w[i], y[i], z[i]), (x * w[i + 1], y[i + 1], z[i + 1]), 'mixamorig:Spine2' if i == 0 else 'cape' + n + str(i)) for n, x in (('L', .17), ('M', 0), ('R', -.17)) for w, y, z in [((1, 1.10, 1.22, 1.32), (.150, .185, .215, .245), (1.34, 1.06, .79, .52))] for i in range(3)]      # three chains down a cape's back (his left is +x)
FEET = ['mixamorig:' + s + b for s in ('Left', 'Right') for b in ('Foot', 'ToeBase')]
def play(ob, a):
    if not ob.animation_data: ob.animation_data_create()
    ob.animation_data.action = a; sl = getattr(a, 'slots', None)
    if sl: ob.animation_data.action_slot = sl[0]
def lowest(ob):
    z = []
    for n in FEET: b, r = ob.pose.bones[n], ob.data.bones[n]; z += [(ob.matrix_world @ b.head).z - (ob.matrix_world @ r.head_local).z, (ob.matrix_world @ b.tail).z - (ob.matrix_world @ r.tail_local).z]
    return min(z)
LOW = {}
def rig(src, clips=()):
    """the game's armature with a grown man's lengths; every bone keeps its own turn, so the clips hold"""
    bpy.ops.wm.open_mainfile(filepath=src); arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    for n in clips:     # how high the old man's feet were in every frame, before anything is changed
        a = bpy.data.actions.get(n)
        if not a: print('no clip', n); continue
        play(arm, a); f0, f1 = (int(round(v)) for v in a.frame_range); LOW[n] = []
        for f in range(f0, f1 + 1): bpy.context.scene.frame_set(f); LOW[n].append(lowest(arm))
    arm.animation_data.action = None
    for b in arm.pose.bones: b.matrix_basis = Matrix()
    old = {b.name: (b.head_local.copy(), b.matrix_local.to_3x3().copy(), b.length) for b in arm.data.bones}; inv = arm.matrix_world.inverted(); bpy.context.view_layer.objects.active = arm; arm.hide_set(False); arm.hide_viewport = False; bpy.ops.object.mode_set(mode='EDIT'); eb = arm.data.edit_bones
    for b in list(eb):
        if not b.name.startswith('mixamorig:'): eb.remove(b)
    for b in eb: b.use_connect = False
    for n, a, c, up in HANG + (CAPE if NEW else []): b = eb.new(n); b.head = inv @ Vector(a); b.tail = inv @ Vector(c); b.parent = eb[up]
    for n, a, c, r, two in BONES:
        for s, t in (((1, 'Left'), (-1, 'Right')) if two else ((1, ''),)):
            b = eb['mixamorig:' + t + n]; h = inv @ Vector(mir(J[a], s) if two else J[a]); L = float(np.linalg.norm(J[c] - J[a])); M = old[b.name][1]; b.head = h; b.tail = h + (M @ Vector((0, 1, 0))) * L; b.align_roll(M @ Vector((0, 0, 1)))
    bpy.ops.object.mode_set(mode='OBJECT'); return arm, old
def fcurves(a):
    try: return list(a.fcurves), a
    except AttributeError: b = a.layers[0].strips[0].channelbags[0]; return list(b.fcurves), b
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
def dress(arm, parts, name='body', budget=None, keys=None):
    """parts: (Skin, only-these-bones or a bone's name). One skinned mesh, painted."""
    al = join([q for q, _ in parts]); o = to_object(al, name); inv = arm.matrix_world.inverted(); me = o.data; co = np.concatenate([(np.array(inv.to_3x3()) @ al.p.T).T + np.array(inv.translation)]); me.vertices.foreach_set('co', co.ravel()); nn = (np.array(inv.to_3x3()) @ al.n.T).T; me.update(); me.normals_split_custom_set_from_vertices(nn.tolist()); at = 0; gr = {}
    for q, only in parts:
        n = len(q.p)
        if callable(only): d_ = only(q.p); names, W = list(d_), np.array([np.broadcast_to(d_[k], n) for k in d_])
        elif isinstance(only, str): names, W = ['mixamorig:' + only], np.ones((1, n))
        else: names, W = weights(q.p, only=only)
        for k, nm in enumerate(names):
            idx = np.nonzero(W[k])[0]
            if not len(idx): continue
            g = gr.get(nm) or gr.setdefault(nm, o.vertex_groups.new(name=nm)); r = np.round(W[k][idx], 2)
            for v in np.unique(r):
                if v > 0: g.add((idx[r == v] + at).tolist(), float(v), 'REPLACE')
        at += n
    if keys:
        o.shape_key_add(name='Basis', from_mix=False)
        for kn, d in keys.items(): sk = o.shape_key_add(name=kn, from_mix=False); sk.data.foreach_set('co', (co + (np.array(inv.to_3x3()) @ d.T).T * (np.linalg.norm(d, axis=1, keepdims=True) > 2e-5)).ravel()); sk.value = 0
    o.parent = arm; md = o.modifiers.new('a', 'ARMATURE'); md.object = arm; print('PART', name, 'of', len(parts), len(al.p), 'corners', len(al.f), 'faces'); return o
