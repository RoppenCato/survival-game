"""What the people wear (read by people.py): every garment a mesh of its own, its cloth pale so that the page can dye it, its belts and bands apart (<name>_trim)."""
BR, BRL = '#b98f4a', hx('#d9b568')
def wool(m, f, dirt=None, weave=.045, cols=CLOTH, reach=.03): return cloth_paint(m, f, cols[0], cols[1], cols[2], dirt, weave=weave, reach=reach)
DUST = lambda z0, z1, k=.35: (hx('#8d7d68'), lambda p: ss(z1, z0, p[:, 2]) * k + .05)
def pouch(c, col='#6d4a31', s=1.0):
    f = Field(c - V(.07, .07, .10), c + V(.07, .07, .06), .005); f.ell(c + V(0, 0, -.035 * s), (.040 * s, .026 * s, .042 * s), 0); f.ell(c + V(0, -.006, -.012 * s), (.043 * s, .024 * s, .026 * s), .004); q = f.mesh(320); cloth_paint(q, f, hx(col), hx(col) * .5, hx(col) * 1.35, weave=.02); return q
def knife(P, i, side=1):
    a = P[i]; d = V(a[0], a[1] - .012, 0); d /= np.linalg.norm(d); t = V(-d[1], d[0], 0) * .25 + V(0, 0, -1); t /= np.linalg.norm(t); o = a + d * .014; L = [(lock([o - t * .02, o + t * .05, o + t * .15, o + t * .19], [.017, .018, .013, .004], [.007, .007, .006, .003], d, 5, .1, 5), '#4a2f20'), (lock([o - t * .10, o - t * .06, o - t * .015], [.011, .012, .010], [.009, .010, .008], d, 3, 0, 6), '#b99a6c'), (lock([o - t * .022, o - t * .012], [.015, .015], [.011, .011], d, 1, 0, 6), BR)]
    for q, c in L: q.paint(hx(c))
    return [(q, ('Hips', 'Spine')) for q, _ in L]
def cuffs(f, x, W, pat, n=20, off=.003):
    L = []
    for s in (-1, 1): P = cuffline(f, s * x, n, off); L.append((band(P, (W, 0, 0), lambda q: V(0, q[1] - .02, q[2] - 1.42), pat, 3), ('ForeArm', 'Hand')))
    return L
def bodyrow(f, a, z, off): return rays(f, np.stack([z * 0, z * 0 + .012, z], 1), np.stack([np.sin(a), -np.cos(a), a * 0], 1), off, .03, .42)
@mesh
def arms():
    L = limbs_skin(False); return [(fewer(trim(q, lambda p: np.abs(p[:, 0]) > .60), 2300, lambda p: .1 + .9 * ss(.70, .76, np.abs(p[:, 0])), 3.0), None) for q in L[:2]]
@mesh
def fists():
    L = limbs_skin(False, 1.0); return [(fewer(trim(q, lambda p: np.abs(p[:, 0]) > .60), 2300, lambda p: .1 + .9 * ss(.70, .76, np.abs(p[:, 0])), 3.0), None) for q in L[:2]]
@mesh
def armsF():
    """a woman's hands: the same, finer"""
    o = []
    for q in limbs_skin(False)[:2]:
        q = fewer(trim(q, lambda p: np.abs(p[:, 0]) > .60), 2000, lambda p: .1 + .9 * ss(.70, .76, np.abs(p[:, 0])), 3.0); x = np.abs(q.p[:, 0]); k = lerp(.80, .84, ss(.70, .78, x)); q.p[:, 1] = .02 + (q.p[:, 1] - .02) * k; q.p[:, 2] = 1.416 + (q.p[:, 2] - 1.416) * k; q.p[:, 0] = np.sign(q.p[:, 0]) * (x - np.maximum(0, x - .74) * .08); q.c = np.clip(lerp(q.c, hx('#e6b594'), .45), 0, 1); q.n = None; q.normals(); o.append((q, None))
    return o
@mesh
def tunicA():
    """a wool tunic to the knee, belted, a knife at the belt"""
    k, f = tailored(man_body, .016, .545, 8600, pleats=(11, .007)); wool(k, f, DUST(.55, .75)); X = k.p; k.c = k.c * (1 - .22 * np.exp(-((np.abs(X[:, 2] - .566)) / .004) ** 2))[:, None]
    B = around(f, 1.032, 56, .003); T = belt(B) + knife(B, 47); T.append((rimof(f, .084, col=hx('#a89a80')), None)); T += cuffs(f, .704, .018, weave('plain', ['#a89a80'])); return {'': [(k, garment())], '_trim': T}
@mesh
def tunicB():
    """a longer one, its hem, cuffs, neck and breast edged with woven bands"""
    k, f = tailored(man_body, .018, .425, 9400, pleats=(12, .008), flare=.012, r=(.070, .062, .050)); wool(k, f, DUST(.42, .55, .2)); Z1 = weave('zig', ['#7e2f26', '#e0c07a', '#d8b25e'], .034); T = []
    P = around(f, .452, 84, .0035); T.append((band(P, (0, 0, .042), lambda q: V(q[0], q[1] - .012, 0), Z1), garment())); T += cuffs(f, .692, .036, Z1)
    n = 26; a = np.linspace(-2.9, 2.9, n) * 0; z = np.linspace(1.475, 1.24, 12); 
    for x in (0,): D = np.stack([z * 0 + x, z * 0 - 1, z * 0], 1); Q = rays(f, np.stack([z * 0, z * 0 + .012, z], 1), np.stack([z * 0, z * 0 - 1, z * 0], 1), .0045, .02); T.append((band(Q, (.052, 0, 0), lambda q: V(0, -1, .15), Z1), None))
    T.append((rimof(f, .086, col=hx('#d8b25e'), th=(.016, .006), sides=6), None)); B = around(f, 1.03, 56, .003); T += belt(B, .019, '#3f2a1d', tail=.22); T.append((pouch(B[46] + V(-.030, -.006, -.030)), ('Hips', 'Spine'))); return {'': [(k, garment(long=False))], '_trim': T}
def bronze(c, r, R=None, ridge=True):
    f = Field(np.array(c) - .05, np.array(c) + .05, .0028); f.ell(c, r, 0, R); q = f.mesh(230); q.normals(); q.c = np.broadcast_to(hx(BR), q.p.shape) * (.75 + .5 * noise(q.p[:, 0] * 260, q.p[:, 1] * 200, q.p[:, 2] * 260))[:, None]; e = np.sqrt((((q.p - c) / r) ** 2)[:, [0, 2]].sum(1)); q.c = lerp(q.c, BRL * 1.1, (np.exp(-((e - .55) / .12) ** 2) * .8)[:, None]); q.c = lerp(q.c, hx('#6a4a22'), (np.exp(-((e - .80) / .08) ** 2) * .7)[:, None]); return q
def bead(c, r, col): from out import ball; q = ball(c, r, 1, hx(col), 7, 5, 0.0); return q
def beads(a, b, sag, n, cols, R, f=None):
    L = []
    for i in range(n): t = i / (n - 1); p = lerp(a, b, t) + V(0, 0, -sag * 4 * t * (1 - t)); p = rays(f, V(p[0], .012, p[2])[None], V(0, -1, 0)[None], .006, .02)[0] if f is not None else p; r = .0055 * R.uniform(.8, 1.35); L.append((bead(p, (r, r, r * .85), cols[R.randint(len(cols))]), ('Spine1', 'Spine2')))
    return L
FNECK = ((0, .010, 1.66), (0, .000, 1.520), .056, .064)
@mesh
def dress():
    """a strap dress over a linen shift, two oval brooches and a string of beads between them"""
    R = np.random.RandomState(3); s, f = tailored(woman_body, .006, 1.20, 3600, sleeve=.700, neck=FNECK, amp=.006, waist=1.06, pleats=(0, 0)); s = trim(s, lambda p: (p[:, 2] > 1.262)); s = fewer(s, 3300); wool(s, f, weave=.06, cols=(hx('#d9d2c0'), hx('#9b917e'), hx('#f2ecdd')))
    top = lambda a: 1.348 + .012 * np.cos(a * 2) - .030 * ss(.9, 1.5, np.abs(a)) * ss(2.3, 1.7, np.abs(a)); d, g = tailored(woman_body, .017, .125, 9000, sleeve=0, neck=None, amp=.0075, waist=1.075, pleats=(12, .010), flare=.010, more=lambda f, X, Y, Z, an: setattr(f, 'd', np.maximum(f.d, Z - top(np.arctan2(X, -(Y - .012)))).astype(F)))
    wool(d, g, DUST(.12, .38, .3)); T = []; O = lambda q: V(q[0], q[1] - .012, 0); P1 = weave('dia', ['#8a3a2b', '#ead9a6', '#d9b25c'], .026); P2 = weave('chk', ['#33506a', '#d9b25c', '#d9b25c'], .026); n = 72; A = np.linspace(0, 6.2832, n + 1); A = (A + np.pi) % (2 * np.pi) - np.pi
    z = top(A) - .016; T.append((band(bodyrow(g, A, z, .0035), (0, 0, .026), O, P1), garment(1.03, True))); T.append((band(around(g, .165, 84, .0035), (0, 0, .034), O, P2), garment(1.03, True)))
    for x in (-1, 1):        # the straps, over the shoulders
        t = np.linspace(-.06, math.pi + .10, 22); c = V(x * .088, .014, 1.340); D = np.stack([t * 0 + x * -.10 * np.sin(t), -np.cos(t), np.sin(t)], 1); D /= np.linalg.norm(D, axis=1, keepdims=True); Q = rays(f, c[None], D, .007, .02, .30); Q[0], Q[1] = lerp(Q[0], rays(g, Q[0:1] * V(1, 0, 1) + V(0, .012, 0), V(0, -1, 0)[None], .004, .02)[0], 1), Q[1]; T.append((band(Q, (.026, 0, 0), lambda q, c=c: V(0, q[1] - c[1], q[2] - c[2] + .02), weave('plain', ['#8a3a2b']), 2), None))
    bz = 1.345; b = [rays(g, V(x * .088, .012, bz)[None], V(0, -1, 0)[None], .007, .02)[0] for x in (-1, 1)]; T += [(bronze(q, (.021, .013, .031)), None) for q in b]; cc = ['#c98a2e', '#2f5f86', '#a83a2a', '#e6d9b4', '#3f7a5a', '#c98a2e']; T += beads(b[0] + V(.018, 0, -.012), b[1] + V(-.018, 0, -.012), .020, 11, cc, R, f if False else g) + beads(b[0] + V(.016, 0, -.026), b[1] + V(-.016, 0, -.026), .040, 13, cc, R, g)
    T.append((rimof(f, .069, 36, col=hx('#e9e2cf'), c=.006, sides=4), None)); T += cuffs(f, .690, .014, weave('plain', ['#e9e2cf']), 16); u = Field((-.36, -.34, .02), (.36, .38, .30), .0062); woman_body(u, .008, .06, 0, flare=.010); an = lambda X, Y: np.arctan2(X, -(Y - .012)); u.push(lambda X, Y, Z: .010 * 2.1 * np.sin(an(X, Y) * 12 + 3.5 * noise(an(X, Y) * 1.6 + 5, 1.0)))
    H = around(u, .120, 84, .0); s2 = band(H, (0, 0, .10), O, weave('plain', ['#d9d2c0']), 2, .006); s2.c *= (.80 + .3 * np.abs(np.sin(np.arctan2(s2.p[:, 0], -s2.p[:, 1]) * 40)))[:, None]; return {'': [(d, garment(1.03, True))], '_shift': [(s, None), (s2, garment(1.03, True))], '_trim': T}
@mesh
def trousers():
    """wool trousers, bound below the knee"""
    lo, hi = (-.25, -.2, .07), (.25, .22, 1.03); f = Field(lo, hi, .0058); f.ell((0, .016, .935), (.130, .092, .092))
    for s in (-1, 1): f.ell((s * .062, .050, .905), (.064, .046, .078), .04); f.chain([(s * .092, .014, .92), (s * .100, .012, .70), (s * .100, .008, .50), (s * .096, .020, .36), (s * .092, .018, .20), (s * .090, .014, .06)], [.080, .080, .066, .057, .045, .043], .03)
    X, Y, Z = f.grid()[1:]; a = np.arctan2(np.abs(X) - .095, -(Y - .014)); f.push(lambda X, Y, Z: .0055 * np.sin(Z * 62 + 5 * noise(a * 2, Z * 8, np.sign(X))) * ss(.68, .52, Z) * ss(.425, .45, Z) + .004 * np.sin(a * 6 + Z * 7) * ss(.80, .60, Z) * ss(.44, .5, Z) + .005 * ss(.43, .445, Z) * ss(.49, .455, Z)); w = lambda a, Z: ((Z * 1.0 / .040 + a / 6.2832) % 1); f.push(lambda X, Y, Z: .0055 * (ss(0, .25, w(a, Z)) * (1 - .5 * w(a, Z)) - .4) * ss(.44, .425, Z)); f.d = np.maximum(np.maximum(f.d, .085 - Z), Z - 1.0).astype(F)
    k = whole(f.mesh(0)); k = fewer(k, 6400, lambda p: .30 + .6 * ss(.46, .42, p[:, 2]) * ss(.12, .16, p[:, 2]), 2.0); wool(k, f, DUST(.1, .5, .3)); p = k.p; aa = np.arctan2(np.abs(p[:, 0]) - .095, -(p[:, 1] - .014)); v = w(aa, p[:, 2]); bd = ss(.44, .425, p[:, 2]); k.c = lerp(k.c, k.c * V(1.06, 1.02, .92), bd[:, None]); k.c = k.c * (1 - .38 * bd * np.maximum(ss(.16, .0, v), ss(.93, 1, v)))[:, None]; kn = np.exp(-((np.stack([np.abs(p[:, 0]), p[:, 1], p[:, 2]], 1) - V(.10, -.06, .52)) ** 2).sum(1) / .003); k.c = lerp(k.c, k.c * 1.16, kn[:, None] * .7); return [(k, ('Hips', 'UpLeg', 'Leg'))]
@mesh
def boots():
    """turned shoes of brown hide, up over the ankle, tied with a thong and a bone toggle"""
    BT, BD, BL = hx('#74502f'), hx('#38241a'), hx('#a67c50'); f = Field((-.03, -.25, -.01), (.22, .17, .27), .0048); f.chain([(.092, .018, .215), (.090, .015, .14), (.090, .012, .075)], [.060, .052, .050], .02); f.ell((.092, .036, .042), (.044, .050, .044), .02); f.chain([(.092, -.005, .066), (.104, -.075, .052), (.117, -.145, .036)], [.048, .047, .041], .025); f.ell((.119, -.156, .033), (.054, .051, .034), .02, rot(0, 0, .2)); f.push(lambda X, Y, Z: .0042 * np.sin(Z * 88 + Y * 22 + 3 * noise(X * 20, Y * 20)) * ss(.05, .09, Z) + .003 * (noise(X * 40, Y * 40, Z * 40) - .5))
    f.put(lambda X, Y, Z: np.sqrt((np.sqrt((X - .092) ** 2 + (Y - .018) ** 2) - .060) ** 2 + ((Z - .212 - .008 * np.sin(np.arctan2(X - .092, Y) * 2)) * .45) ** 2) - .011, V(0, -.09, .16), V(.2, .13, .26), .004); f.ell((.105, -.062, -.006), (.066, .170, .016), .004, rot(0, 0, .16)); f.d = np.maximum(f.d, -f.grid()[3]).astype(F); f.halve(2, .235, -1); g = Field((-.03, -.25, -.01), (.22, .17, .27), .0048); g.chain([(.092, .018, .28), (.090, .014, .15)], [.050, .040]); f.d = np.maximum(f.d, -g.d).astype(F)
    k = f.mesh(0); k = fewer(k, 2300, lambda p: np.where(g.at(p) < .006, .03, .5), 3.0); cloth_paint(k, f, BT, BD, BL, (hx('#6b5a47'), lambda p: ss(.10, .01, p[:, 2]) * .6), weave=.02); z = k.p[:, 2]; k.c = lerp(k.c, BL * 1.1, (ss(.195, .215, z) * .5)[:, None]); k.c = lerp(k.c, BD * .7, (ss(.020, .010, z) * .85)[:, None]); k.c = lerp(k.c, BD, (np.exp(-((k.p[:, 0] - .108) / .004) ** 2) * ss(.03, .05, z) * (k.p[:, 1] < -.03) * .7)[:, None]); k.normals(); TT = [k]
    for i, z in enumerate((.112, .130)): q = lock([V(.091 + .058 * math.sin(a), .014 - .058 * math.cos(a), z + .008 * math.sin(a + i)) for a in np.linspace(0, 6.283, 15)], [.007, .007], [.004, .004], lambda p: V(p[0] - .091, p[1] - .014, 0), 15, 0, 4); q.paint(hx('#c9b68c')); TT.append(q)
    q = lock([V(.140, -.012, .120), V(.150, -.040, .121)], [.007, .006], [.006, .005], (1, 0, 0), 2, 0, 5); q.paint(hx('#e2d6b8')); TT.append(q); o = []
    for q in TT: q.n is None and q.normals(); m = Skin(q.p * V(-1, 1, 1), q.f[:, ::-1]); m.c = q.c.copy(); m.normals(); o += [(q, ('Leg', 'Foot', 'ToeBase')), (m, ('Leg', 'Foot', 'ToeBase'))]
    return o
def fields(*names):
    """what a cloak or an apron must lie over"""
    lo, hi = (-.62, -.36, .40), (.62, .40, 1.64); u = Field(lo, hi, .0075)
    for b, off, k in names: b(u, off, .42, .60, **k); 
    return u
def under(): return fields((man_body, .034, dict(r=(.080, .080, .070))), (woman_body, .022, {}))
@mesh
def cloak():
    """a wool cloak to the thigh over the shoulders, pinned at the breast"""
    U = under(); P, m, A = cape(U, .020, .60, front=2.85, reach=.268, wide=1.36, flare=.12, folds_=(10, .022)); k = slab(P, .009, CLOTH[0], m); q = k.p; n = fbm(q[:, 0] * 7, q[:, 1] * 7, q[:, 2] * 5); fo = (np.sin(np.arctan2(q[:, 0], q[:, 1] + .02) * 9 + 2.2 * noise(np.arctan2(q[:, 0], q[:, 1] + .02) * 1.3 + 7, .5)) * ss(1.25, .8, q[:, 2])); k.c = np.clip(k.c * (1 + .16 * fo + .30 * (n - .5))[:, None] * (.95 + .1 * noise(q[:, 0] * 140, q[:, 1] * 140, q[:, 2] * 140))[:, None] * lerp(1.0, .86, ss(.75, .62, q[:, 2]))[:, None], 0, 1); T = []
    r1 = 10; B = P[-1][(np.abs(A) < 1.20)]; T.append((band(B[::-1] + V(0, .004, .022), (0, 0, .034), lambda q: V(q[0] * .6, 1, 0), weave('chk', ['#d9cdb0', '#7a3a2c', '#7a3a2c'], .034)), caped)); c = (P[2, 0] + P[2, -1]) / 2 + V(0, -.016, .004); a, b = P[1, 0], P[1, -1]
    for u, v in ((P[1, 0], P[1, -1]),): w = tube([u + V(.012 * np.sign(u[0]), 0, 0), (u + v) / 2 + V(0, -.014, -.006), v + V(.012 * np.sign(v[0]), 0, 0)], [.006, .006], 5, 8, hx('#8a6a42')); T.append((w, ('Spine2', 'Spine1')))
    c = P[1, -1] + V(-.006 * np.sign(P[1, -1][0]), -.013, 0); T.append((tube([c + V(math.cos(t) * .026, -.002, math.sin(t) * .026) for t in np.linspace(.35, 5.93, 16)], [.0056, .0050], 6, 18, hx('#cfcabd')), ('Spine2', 'Spine1'))); T.append((tube([c + V(-.012, -.008, .044), c + V(.012, -.008, -.056)], [.0040, .0022], 5, 1, hx('#cfcabd')), ('Spine2', 'Spine1'))); T += [(bead(c + V(math.cos(t) * .026, -.004, math.sin(t) * .026), .0095, '#cfcabd'), ('Spine2', 'Spine1')) for t in (.35, 5.93)]
    return {'': [(k, caped)], '_trim': T}
@mesh
def apronF(): return apron(True)
@mesh
def apron(fem=False):
    """an apron with a bib, tied behind"""
    U = fields(*((woman_body, .024, dict(flare=.014)),) if fem else ((man_body, .022, {}),)); R1, C_ = 26, 25; z = np.linspace(1.300, .600, R1); w = np.interp(z, [.6, .95, 1.03, 1.10, 1.30], [1.02, .98, .92, .66, .56]); P = np.zeros((R1, C_, 3)); u = np.linspace(-1, 1, C_)
    for i in range(R1): P[i] = bodyrow(U, u * w[i], np.full(C_, z[i] - .012 * (1 - u ** 2).max() * 0), .013 + .010 * np.exp(-((z[i] - 1.035) / .05) ** 2))
    P[:, :, 1] = np.minimum(P[:, :, 1], np.maximum.accumulate(P[::-1, :, 1], axis=0)[::-1] * 0 + 9); y = P[:, :, 1]
    for i in range(15, R1): y[i] = np.minimum(y[i], y[14] - (i - 14) * .0012) - .012 * ss(14, 20, i) + .0035 * np.sin(u * 9 + 1) * (i - 14) / 11
    Q = P.copy(); Q[1:-1, 1:-1] = (P[1:-1, 1:-1] * 2 + P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:]) / 6; k = slab(Q, .006, CLOTH[0], flip=True); q = k.p; n = fbm(q[:, 0] * 10, q[:, 1] * 6, q[:, 2] * 8); k.c = lerp(k.c, hx('#9b8a70'), (ss(.52, .75, fbm(q[:, 0] * 14 + 3, 2.0, q[:, 2] * 12)) * ss(1.2, .8, q[:, 2]) * .45)[:, None]); k.c = k.c * (.90 + .3 * (n - .35))[:, None]; e = np.minimum(np.abs(q[:, 2] - .612), np.abs(q[:, 2] - 1.288)); k.c = k.c * (1 - .25 * np.exp(-((e - .004) / .004) ** 2))[:, None]; W = garment(); L = [(k, W)]; T = []
    B = around(U, 1.045, 48, .009 + .012); T.append((band(B, (0, 0, .024), lambda q: V(q[0], q[1] - .012, 0), weave('plain', ['#a08a66']), 1), ('Hips', 'Spine', 'Spine1'))); m = B[24]
    for s, l in ((1, .26), (-1, .21)): g = lock([m + V(0, .006, 0), m + V(s * .02, .018, -.05), m + V(s * .035, .020, -l * .6), m + V(s * .04, .024, -l)], [.010, .012, .013, .012], [.003] * 4, (0, 1, 0), 5, 0, 4); g.paint(hx('#a08a66')); T.append((g, hanging()))
    for s in (-1, 1):
        t = np.linspace(.05, math.pi - .62, 16); c = V(s * .100, .014, 1.290); D = np.stack([-s * .30 * ss(.6, 2.4, t), -np.cos(t), np.sin(t)], 1); D /= np.linalg.norm(D, axis=1, keepdims=True); Q = rays(U, c[None], D, .008, .02, .36); e = Q[-1]; v = np.linspace(0, 1, 8)[1:]; zz = lerp(e[2], m[2] + .004, v); Q2 = rays(U, np.stack([lerp(e[0], m[0] - s * .012, v), v * 0 + .012, zz], 1), V(0, 1, 0)[None], .008, .02); Q2[-1, 1] = m[1] + .003; Q = np.concatenate([Q, Q2]); T.append((band(Q, (.018, 0, 0), lambda q: V(0, q[1] - .014, max(0, q[2] - 1.36) * 1.5), weave('plain', ['#a08a66']), 1), None))
    return {'': L, '_trim': T}

FURS = dict(grey=(hx('#6d675f'), hx('#b9b2a4'), hx('#e6e0d2')), wolf=(hx('#4f4a44'), hx('#8b8377'), hx('#c9c0ae')), bear=(hx('#2a211c'), hx('#4b3b30'), hx('#8d7a66')))
def furred(s, n, ln, wid, cols, R, D=(0, 0, -1), where=None, lift=.35, stripe=None):
    """tufts all over a skin, lying along D (a direction, or one by place), dark at the root and pale at the tip"""
    P, N, i = scatter(s, n, R, where); d = D(P, N) if callable(D) else np.broadcast_to(np.array(D, float), P.shape); t = np.clip(fbm(P[:, 0] * 16, P[:, 1] * 16, P[:, 2] * 12) * 1.5 - .25 + R.normal(0, .12, n) + (stripe(P) if stripe else 0), 0, 1)[:, None]; b = lerp(cols[0], cols[1], t); return tufts(P, N, d + N * .02, ln, wid, b * .92, lerp(b, cols[2], .30 + .45 * t), R, lift), i
@mesh
def robe():
    """Hallveig's, for the rites: heavy wool to the ground, wide sleeves, bands down its front, a collar of grey fur, a broad belt with what she needs hung from it"""
    R = np.random.RandomState(5); k, f = tailored(woman_body, .026, .075, 9600, sleeve=.655, r=(.056, .064, .082), neck=((0, .010, 1.66), (0, .000, 1.520), .060, .070), amp=.0075, waist=1.07, pleats=(10, .011), flare=.014, hi=(.715, .40, 1.64)); wool(k, f, DUST(.07, .30, .3)); T = []; O = lambda q: V(q[0], q[1] - .012, 0); GL = weave('dia', ['#6d2a24', '#e2c684', '#caa253'], .075); GZ = weave('zig', ['#6d2a24', '#e2c684', '#caa253'], .040); LW = garment(1.05, True)
    T.append((band(around(f, .125, 112, .004), (0, 0, .062), O, GL), LW)); T += cuffs(f, .632, .040, GZ, 22, .004)
    for x in (-.026, .026): z = np.linspace(1.43, .165, 40); Q = rays(f, np.stack([z * 0 + x, z * 0 + .012, z], 1), V(0, -1, 0)[None], .0045, .02); T.append((band(Q, (.030, 0, 0), lambda q: V(0, -1, .05), GZ), LW))
    B = around(f, 1.066, 56, .006); q = band(B, (0, 0, .056), O, weave('dia', ['#3d2a20', '#c9a35a', '#c9a35a'], .05)); T.append((q, ('Hips', 'Spine', 'Spine1'))); c = B[0] + V(0, -.004, 0); T.append((bronze(c, (.032, .010, .034)), ('Hips', 'Spine', 'Spine1'))); T.append((pouch(B[48] + V(-.018, -.006, -.040), '#5d4634', 1.1), hanging(1.06)))
    m = B[5] + V(.004, -.008, -.028)
    for dx, l, col in ((0, .16, '#c9a35a'), (.022, .20, '#d9cdb2'), (.044, .14, '#c9a35a')): a = m + V(dx, dx * .25, 0); q = tube([a, a + V(.002, -.004, -l * .5), a + V(.004, -.002, -l)], [.0030, .0030], 4, 3, hx('#4a3626')); T.append((q, hanging(1.06))); q = lock([a + V(.004, -.002, -l), a + V(.004, -.004, -l - .030), a + V(.004, -.002, -l - .058)], [.005, .010, .004], [.004, .006, .003], (0, -1, 0), 3, 0, 6); q.paint(hx(col)); T.append((q, hanging(1.06)))
    P = []; zs = np.arange(1.62, 1.20, -.002)       # the fur
    for a in np.linspace(.10, 6.2832 - .10, 40): fr = ss(1.1, .1, min(a, 6.2832 - a)); d = V(math.sin(a), -math.cos(a), 0) * lerp(.100, .112, fr) * V(lerp(1.16, .55, fr), 1, 0); q = V(0, .014, 0) + d; v = f.at(np.stack([zs * 0 + q[0], zs * 0 + q[1], zs], 1)); j = np.nonzero(v < 0)[0]; P.append(V(q[0], q[1], zs[j[0]] if len(j) else 1.40) + V(0, 0, .010))
    P = np.array(P); P[:, 2] = np.convolve(np.pad(P[:, 2], 2, 'edge'), [.1, .2, .4, .2, .1], 'valid'); col = tube(P, [.020, .032, .034, .034, .032, .020], 9, 40, FURS['grey'][0] * 1.1, cap=True); fu, _ = furred(col, 420, .046, .017, FURS['grey'], R, lambda P, N: np.stack([P[:, 0], P[:, 1] - .014, P[:, 2] * 0 - .05], 1)); T += [(col, None), (fu, None)]; T += beads(V(.050, -.135, 1.40), V(-.050, -.135, 1.40), .10, 13, ['#c98a2e', '#a83a2a', '#e6d9b4', '#c98a2e'], R, f)
    return {'': [(k, LW)], '_trim': T}
def quilt(f, X, Y, Z, an):
    b = ss(.24, .20, np.abs(X)); a2 = np.arctan2(Y - .02, Z - 1.43); f.push(lambda X, Y, Z: .0058 * (np.abs(np.sin(an * 11)) ** .55 - .55) * b * ss(1.50, 1.44, Z) + .0050 * (np.abs(np.sin(a2 * 5)) ** .55 - .55) * (1 - b))
@mesh
def gambeson():
    """a fighter's quilted coat: channels stuffed with wool, a standing collar, a broad belt"""
    k, f = tailored(man_body, .026, .600, 10500, r=(.070, .062, .050), amp=.0035, pleats=(4, .003), more=quilt, wall=.026, neck=((0, .018, 1.70), (0, .012, 1.535), .072, .080)); wool(k, f, DUST(.6, .8, .3), cols=(hx('#c9bfa8'), hx('#7d7160'), hx('#ebe3cf'))); p = k.p; an = np.arctan2(p[:, 0], -(p[:, 1] - .012)); b = ss(.24, .20, np.abs(p[:, 0])); a2 = np.arctan2(p[:, 1] - .02, p[:, 2] - 1.43); g = np.where(b > .5, np.abs(np.sin(an * 11)), np.abs(np.sin(a2 * 5))); k.c = k.c * (1 - .38 * ss(.35, .02, g))[:, None]; T = []
    B = around(f, 1.03, 56, .004); T += belt(B, .025, '#3d291d', tail=.20) + knife(B, 47); T.append((rimof(f, .090, col=hx('#a4977c'), th=(.012, .010), sides=6), None))
    for z in (1.43, 1.36, 1.29, 1.22, 1.15): a, b_ = (rays(f, V(x, .012, z)[None], V(0, -1, 0)[None], .005, .02)[0] for x in (-.030, .030)); q = lock([a, (a + b_) / 2 + V(0, -.004, 0), b_], [.0045] * 2, [.004] * 2, (0, -1, 0), 3, 0, 4); q.paint(hx('#5a4231')); T.append((q, None)); T.append((bead((a + b_) / 2 + V(.010, -.008, 0), .009, '#d8c9a4'), None))
    T += cuffs(f, .698, .022, weave('plain', ['#8f8166'])); return {'': [(k, garment())], '_trim': T}
@mesh
def mail():
    """a mail shirt to the thigh with short sleeves, over a wool one"""
    lo, hi = (-.49, -.36, .60), (.49, .38, 1.64); f = Field(lo, hi, .0062); man_body(f, .026, .66, .435, (.078, .078, .078)); folds(f, .0055, 1.03, True); X, Y, Z = f.grid()[1:]; an = np.arctan2(X, -(Y - .012)); f.push(lambda X, Y, Z: .006 * np.sin(an * 9 + 3.5 * noise(an * 1.6 + 5, 1.0)) * ss(.97, .63, Z)); f.chain([(0, .018, 1.70), (0, .012, 1.535)], [.074, .082], .008, cut=True)
    f.d = np.maximum(f.d, np.where(np.abs(X) < .30, .672 + .016 * np.abs(((an * 3.2) % 1) - .5) * 2 - Z, np.abs(X) - .425 - .012 * np.abs(((np.arctan2(Y - .02, Z - 1.42) * 1.6) % 1) - .5) * 2)).astype(F)
    v_ = .0178; q = Field(lo, hi, v_); G = np.stack(np.broadcast_arrays(*q.grid()[1:]), -1).reshape(-1, 3); q.d = f.at(G).reshape(q.d.shape).astype(F); k = q.mesh(0)     # a net as even as rings are, every other knot bright
    k.normals(); p = k.p; ij = np.round((p - q.lo) / v_ - .5).astype(int); up = np.abs(k.n[:, 2]) > .75; par = ((ij[:, 0] + ij[:, 1] + ij[:, 2]) % 2).astype(float); R = np.random.RandomState(2); S0, S1, S2 = hx('#26282c'), hx('#62676c'), hx('#b9bebe'); t = np.clip(.16 + .52 * par + R.normal(0, .06, len(p)) + .22 * (fbm(p[:, 0] * 9, p[:, 1] * 9, p[:, 2] * 9) - .5), 0, 1); k.c = np.where(t[:, None] < .5, lerp(S0, S1, t[:, None] * 2), lerp(S1, S2, t[:, None] * 2 - 1)); k.relax(1, .35); k.shade(f, .035, (.40, .40, .45), .12); ed = np.where(np.abs(p[:, 0]) < .30, p[:, 2] < .698, np.abs(p[:, 0]) > .408); k.c = lerp(k.c, hx('#a8823f') * (.7 + .5 * par[:, None]), (ed * .7)[:, None]); cap_ = ((k.n[:, 2] < -.8) & (p[:, 2] < .71)) | ((np.abs(k.n[:, 0]) > .8) & (np.abs(p[:, 0]) > .40)); k.c = np.where(cap_[:, None], k.c * .25, k.c); k.n = k.normals()
    u, g = tailored(man_body, .012, .545, 7000, r=(.066, .058, .046), pleats=(9, .008)); u = trim(u, lambda p: (p[:, 2] < .72) | (np.abs(p[:, 0]) > .385)); u = fewer(u, 3400); wool(u, g, DUST(.55, .7)); T = belt(around(f, 1.03, 56, .004), .024, '#3a271c', tail=.18); T.append((rimof(f, .090, col=hx('#6b4c33'), th=(.010, .008)), None)); T += cuffs(g, .704, .018, weave('plain', ['#a89a80'])); return {'': [(k, garment())], '_under': [(u, garment())], '_trim': T}
def headfield():
    h = Head.__new__(Head); h.a = dict(FACE); f = Field((-13, -17, -9), (13, 16, 34), .28); f.ell((0, 1.6, 17.0), (8.7, 10.6, 9.7)); f.ell((0, -2.6, 11.5), (7.3, 7.6, 9.4), 2.5); f.ell((0, 0, 8.0), (8.0, 9.0, 7.0), 3); f.chain([(0, 2.9, -8.5), (0, 1.4, 6)], [6.6, 6.2], 2); return f
def onneck(q, k=.0101): q.p = q.p * k + V(0, .012, 1.5735); q.n = None; q.normals(); return q
@mesh
def helm():
    """an iron cap of four plates under bands of bronze, a guard about the eyes, mail hung behind"""
    f = Field((-12.5, -14.5, 9), (12.5, 16.5, 36), .20); c = V(0, 1.75, 18.4); f.ell(c, (10.3, 12.1, 12.2)); f.limb(c + V(0, 0, 7), c + V(0, 0, 14.6), 6.0, .8, 4); X, Y, Z = f.grid()[1:]; a = np.arctan2(X, -(Y - 1.75)); rh = np.hypot(X, Y - 1.75); d4 = np.abs(((a / (math.pi / 2)) % 1) - .5) * 2; rib = np.maximum(1 - d4, 0) * (math.pi / 4) * rh; f.push(lambda X, Y, Z: .42 * ss(1.25, .85, rib) * ss(0, .5, rh) + .5 * ss(20.6, 20.2, Z)); lo = 17.0 - .10 * (Y - 1.75)
    f.d = np.maximum(f.d, lo - Z); f.d = np.maximum(f.d, -((((X / 9.65) ** 2 + ((Y - 1.7) / 11.4) ** 2 + ((np.maximum(Z, 17) - 17) / 11.0) ** 2) ** .5 - 1) * 9.8)).astype(F)
    f.limb((0, -10.9, 19.5), (0, -12.6, 15.2), 1.15, .85, .4, flat=.5, up=(0, 1, 0)); f.limb((0, -12.6, 15.2), (0, -13.1, 11.2), .85, 1.25, .3, flat=.45, up=(0, 1, 0))
    for s in (-1, 1): f.chain([(s * .6, -12.0, 15.6), (s * 3.5, -11.7, 16.4), (s * 6.9, -9.0, 15.8), (s * 7.9, -7.2, 13.6), (s * 6.4, -9.4, 11.0), (s * 3.6, -11.2, 10.4), (s * 1.0, -12.3, 11.8)], [.62] * 7, .3); f.limb((s * 6.8, -9.0, 15.8), (s * 7.4, -8.2, 19.0), .9, .8, .3)
    k = f.mesh(0); k = fewer(k, 4600, lambda p: np.where((np.hypot(p[:, 0] / 9.9, (p[:, 1] - 1.7) / 11.7) < 1) & (p[:, 2] < 28) & (p[:, 1] > -10), .06, .45), 2.0); k.normals(); x, y, z = k.p.T; a = np.arctan2(x, -(y - 1.75)); rh = np.hypot(x, y - 1.75); d4 = np.abs(((a / (math.pi / 2)) % 1) - .5) * 2; rib = (1 - d4) * math.pi / 4 * rh; n = fbm(x * .35, y * .35, z * .35); k.c = lerp(lerp(np.broadcast_to(hx('#575b60'), k.p.shape), hx('#8f9598'), (ss(.4, .7, n))[:, None]), hx('#5d4632'), (ss(.62, .78, fbm(x * .8, y * .8, z * .5)) * .35)[:, None]); br = np.maximum(ss(1.35, 1.05, rib) * (z > 20), ss(20.9, 20.5, z) * (z > lo_(y))); br = np.maximum(br, ss(-9.4, -9.9, y) * (z < 19) * .0 + (z < lo_(y) - .1) * 1.0); k.c = lerp(k.c, hx('#a8823f') * 1.0, np.clip(br, 0, 1)[:, None] * .95); k.c = lerp(k.c, hx('#e2c37a'), (np.clip(br, 0, 1) * ss(.55, .8, fbm(x * .9, y * .9, z * .9)) * .6)[:, None]); k.shade(f, 1.0, (.42, .42, .46), .14); L = [(onneck(k), 'Head')]
    for s in np.linspace(0, 6.283, 17)[:-1]: q = V(math.sin(s) * 10.55, 1.75 - math.cos(s) * 12.35, 18.8 + .10 * 12 * math.cos(s)); q = q + V(math.sin(s), -math.cos(s), 0) * .15; L.append((onneck(bead(q, .42, '#d9b568')), 'Head'))
    # the mail behind: from ear to ear
    A = np.linspace(-1.95, 1.95, 30); r_ = 9; P = np.zeros((r_, 30, 3))
    for i in range(r_): v = i / (r_ - 1); P[i] = np.stack([np.sin(A) * lerp(9.6, 9.0, v) * (1 + .05 * np.sin(A * 9) * v), 1.75 + np.cos(A) * lerp(11.4, 10.2, v) + .5 * np.sin(A * 9) * v, 17.6 - 1.0 * np.cos(A) - v * (16.0 - 3.2 * np.abs(A / 1.95) ** 2) + .4 * np.abs(np.sin(A * 14)) * (v > .9)], 1)
    q = slab(P, .5, (.4, .4, .4)); R = np.random.RandomState(4); t = np.clip(.38 + .06 * np.sin(q.p[:, 2] * 3.3) + R.normal(0, .08, len(q.p)), 0, 1)[:, None]; q.c = lerp(hx('#3b3d41'), hx('#a4a8a9'), t) * np.where(q.outer, 1, .5)[:, None]; nn = q.n.copy(); onneck(q); q.n = nn + R.normal(0, .05, nn.shape); q.n /= np.linalg.norm(q.n, axis=1, keepdims=True); L.append((q, blend((1.60, 'Head'), (1.46, 'Neck')))); return L
def lo_(y): return 17.0 - .10 * (y - 1.75)
@mesh
def hoodm():
    """a wool hood with a cape about the shoulders"""
    h = headfield(); lo, hi = (-.30, -.24, 1.24), (.30, .26, 1.93); f = Field(lo, hi, .0062); X, Y, Z = f.grid()[1:]; G = np.stack(np.broadcast_arrays(X, Y, Z), -1).reshape(-1, 3); hd = h.at((G - V(0, .012, 1.5735)) / .0101).reshape(f.d.shape) * .0101; man_body(f, .030, 1.2, .5); bd = np.maximum(f.d - .004, np.sqrt(np.maximum(0, X ** 2 * .82 + (Y - .015) ** 2)) - .225 + .010 * np.sin(np.arctan2(X, Y) * 7)); lip = 1.300 + .020 * np.sin(np.arctan2(X, Y) * 5 + 1); bd = np.maximum(bd, lip - Z); hh = np.where(Z < 1.50, .05, hd) - .020 - .010 * ss(.05, .13, Y) ; o = smin(hh, bd, .045); a = np.arctan2(X, -(Y - .01)); o = o - .0055 * np.sin(Z * 70 + 3 * noise(a * 2, Z * 9, 2.0) + 2 * np.cos(a)) * ss(1.44, 1.50, Z) * ss(1.63, 1.56, Z) - .004 * np.sin(a * 9 + 2 * noise(a * 2, Z * 4)) * ss(1.48, 1.40, Z)
    f.d = o.astype(F); f.ell((0, .135, 1.775), (.040, .060, .045), .05); inn = np.minimum(np.where(Z < 1.50, .05, hd) - .008, bd + .016); inn = np.minimum(inn, np.sqrt(X ** 2 + (Y - .016) ** 2) - .080 + 9 * (Z < 1.42)); f.d = np.maximum(f.d, -inn).astype(F); fc = ((X / .076) ** 2 + ((Z - 1.690) / .108) ** 2) ** .5; f.d = np.maximum(f.d, -np.maximum((fc - 1) * .085, Y + .035)).astype(F); f.push(lambda X, Y, Z: .004 * np.exp(-((fc - 1.10) / .06) ** 2) * (Y < 0))
    k = whole(f.mesh(0)); k = fewer(k, 5200, lambda p: np.where(h.at((p - V(0, .012, 1.5735)) / .0101) < 1.4, .04, .45), 2.0); wool(k, f); fc = ((k.p[:, 0] / .076) ** 2 + ((k.p[:, 2] - 1.690) / .108) ** 2) ** .5; k.c = k.c * (1 - .25 * np.exp(-((fc - 1.22) / .03) ** 2) * (k.p[:, 1] < 0))[:, None]; return [(k, lambda p: (lambda n, W, u: {**{a: W[i] * (1 - u) for i, a in enumerate(n)}, 'mixamorig:Head': W[n.index('mixamorig:Head')] * (1 - u) + u})(*weights(p), ss(1.50, 1.60, p[:, 2])))]
