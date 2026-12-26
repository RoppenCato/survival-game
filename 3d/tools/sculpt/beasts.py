"""blender -b --factory-startup -P tools/sculpt/beasts.py -- <deer|boar> <out.glb> : the red stag and the wild boar, sculpted over the
studio's skeletons, so that their clips (idle, walk, run) still play."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from man import *
from out import tube, ball
KIND, OUT = sys.argv[sys.argv.index('--') + 1:][:2]
bpy.ops.wm.open_mainfile(filepath='C:/dev/SG/Art Director/work/%s/source/%s.blend' % (KIND, KIND)); arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
if arm.animation_data: arm.animation_data.action = None
for b in arm.pose.bones: b.matrix_basis = Matrix()
JB = {b.name: (np.array(arm.matrix_world @ b.head_local), np.array(arm.matrix_world @ b.tail_local)) for b in arm.data.bones}; R = np.random.RandomState(5)
def w4(rad, tau):
    """each corner goes with the bones it lies nearest to; a leg only with its own side"""
    def f(p):
        N, D = [], []
        for n, r in rad.items():
            a, b = JB[n]; b = JB[n][1] if n not in EXT else V(*EXT[n]); d = b - a; u = np.clip(((p - a) @ d) / (d @ d), 0, 1); k = np.linalg.norm((p - a - u[:, None] * d) * V(.7, 1, 1), axis=1) - r
            if n[1:3] in ('L_', 'R_'): k = k + np.maximum(0, -np.sign(a[0]) * p[:, 0] + .01) * 5
            N.append(n); D.append(np.maximum(k, -.02))
        D = np.array(D); W = np.exp(-(D - D.min(0)) / tau); W[W < .03] = 0; W /= W.sum(0); return dict(zip(N, W))
    return f
def only(b): return lambda p: {b: np.ones(len(p))}
def fur(k, n, where, flow, ln, wd, col, lift=.35, seg=3, mix=.35):
    """tufts laid over the skin, all lying the way the coat grows"""
    k.normals(); w = where(k.p, k.n); i = R.choice(len(k.p), n, True, w / w.sum()); L = []
    for j in i:
        p, m = k.p[j], k.n[j]; d = flow(p); d = d - m * (d @ m); d /= np.linalg.norm(d) + 1e-9; l = ln(p) * R.uniform(.7, 1.25); s = np.cross(m, d) * R.uniform(-.25, .25); c = lerp(k.c[j], col(p, m), mix) * R.uniform(.86, 1.14); q = lock([p - m * .014 - d * l * .25, p + (d + s) * l * .35 + m * l * lift * .40, p + (d + s * 2) * l + m * l * lift * .45], [wd * .25, wd * .62, wd * .03], [wd * .10, wd * .18, wd * .02], tuple(m), seg, .3, 4); t = np.repeat(np.linspace(.94, 1.14, seg + 1), 4)[:, None]; q.c = np.clip(c * t, 0, 1); L.append(q)
    return join(L)
def hoof(f, x, y, s, k=1.0):
    for q in (-1, 1): f.ell((s * x + q * .0165 * k, y, .026 * k), (.0165 * k, .040 * k, .034 * k), .004)
    f.ell((s * x, y + .046 * k, .062 * k), (.016 * k, .012 * k, .014 * k), .008)
def ear(P, w, up, c, inner):
    L = []
    for sd, cc, o in ((1, c, 0), (-1, inner, .004)): q = lock([V(*p) + V(*up) * -o * sd for p in P], [w * .35, w * .95, w, w * .62, .003], [.007, .008, .007, .005, .002], V(*up) * sd, 9, 0, 8); q.c = np.broadcast_to(cc, q.p.shape).copy(); L.append(q)
    a = join(L); a.normals(); u = V(*up) / np.linalg.norm(up); m = ss(.0, .5, a.n @ -u if False else -(a.n @ u)); a.c = lerp(np.broadcast_to(c, a.p.shape), inner, m[:, None]); return a
def eye(c, r, s, lid):
    q = ball(c, r, 1, hx('#1c1410'), 12, 8, 0, 0); q.c = np.broadcast_to(hx('#1c1410'), q.p.shape).copy(); h = ball(V(*c) + V(s * r * .72, -r * .35, r * .55), r * .22, 1, hx('#ffffff'), 6, 4, 0, 0); h.c[:] = 1; return [q, h]
if KIND == 'deer':
    EXT = {'chest': (0, -.55, 1.02), 'hips': (0, .68, .98), 'head': (0, -1.16, 1.36), 'neck': (0, -.80, 1.46), 'body': (0, .051, 1.0), 'tail': (0, .83, .84)}
    W = w4({'body': .20, 'chest': .19, 'hips': .19, 'neck': .125, 'head': .055, 'tail': .02, **{s + t: r for s in ('fL_', 'fR_') for t, r in (('up', .052), ('lo', .03), ('ft', .022))}, **{s + t: r for s in ('hL_', 'hR_') for t, r in (('up', .07), ('lo', .042), ('ft', .024))}}, .026)
    f = Field((-.27, -1.22, -.01), (.27, .84, 1.62), .0078)
    f.ell((0, -.20, .955), (.158, .37, .225)); f.ell((0, .16, .94), (.150, .36, .185), .08); f.ell((0, .46, .985), (.138, .24, .195), .08); f.ell((0, -.36, 1.13), (.062, .19, .092), .08); f.ell((0, .30, 1.10), (.06, .34, .055), .08); f.ell((0, -.50, .885), (.092, .15, .16), .07); f.ell((0, .62, 1.0), (.10, .10, .13), .06)
    f.chain([(0, -.44, 1.05), (0, -.60, 1.22), (0, -.735, 1.40), (0, -.80, 1.465)], [.165, .132, .098, .074], .08, flat=.78, up=(1, 0, 0))
    f.ell((0, -.845, 1.488), (.056, .086, .064), .03); f.chain([(0, -.875, 1.476), (0, -1.02, 1.428), (0, -1.125, 1.386)], [.054, .037, .030], .02); f.chain([(0, -.84, 1.432), (0, -.98, 1.394), (0, -1.10, 1.364)], [.040, .026, .019], .02); f.ell((0, -1.143, 1.388), (.026, .022, .021), .010); f.ell((0, -.90, 1.520), (.036, .055, .026), .03)
    for s in (-1, 1):
        f.ell((s * .036, -.865, 1.432), (.024, .055, .036), .02); f.ell((s * .046, -.915, 1.489), (.018, .024, .014), .010); f.ell((s * .053, -.930, 1.470), (.010, .017, .011), .006, cut=True); f.ell((s * .015, -1.158, 1.392), (.006, .009, .005), .004, cut=True)
        f.ell((s * .098, -.365, .90), (.052, .125, .205), .06); f.chain([(s * .102, -.41, .80), (s * .100, -.362, .63), (s * .100, -.372, .48), (s * .100, -.380, .335), (s * .100, -.386, .20), (s * .100, -.394, .105), (s * .100, -.412, .062)], [.066, .046, .031, .0265, .0185, .0215, .0190], .05); f.ell((s * .100, -.384, .335), (.026, .028, .042), .02)
        f.ell((s * .092, .47, .87), (.062, .165, .225), .07); f.chain([(s * .104, .43, .74), (s * .110, .455, .60), (s * .110, .535, .49), (s * .110, .598, .405), (s * .110, .590, .25), (s * .110, .574, .115), (s * .110, .556, .062)], [.090, .062, .040, .028, .0200, .0225, .0195], .06); f.ell((s * .110, .618, .415), (.021, .026, .045), .02); hoof(f, .100, -.428, s); hoof(f, .110, .540, s)
    f.halve(2, 0, 1); f.push(lambda X, Y, Z: .006 * (fbm(X * 7, Y * 5, Z * 7) - .5) * ss(.45, .7, Z) + .0025 * (noise(X * 60, Y * 9, Z * 26) - .5) * ss(.5, .8, Z)); k = whole(f.mesh(17000, keep=lambda p: ss(-.75, -.88, p[:, 1]) + ss(.14, .05, p[:, 2]) * .6)); k.normals(); p, n = k.p, k.n; x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]
    COAT, DK, LT, CR = hx('#a3683c'), hx('#5d3a25'), hx('#c68d58'), hx('#e2cda4'); g = fbm(p[:, 0] * 6, y * 5, z * 6); st = noise(p[:, 0] * 40, y * 7, z * 30 + y * 12)
    c = lerp(np.broadcast_to(COAT, p.shape), LT, (ss(.5, .72, g) * .45 + ss(.55, .8, st) * .25)[:, None]); c = lerp(c, DK, (ss(.48, .28, g) * .25 + ss(.45, .2, st) * .18)[:, None]); body = ss(-.62, -.45, y)
    c = lerp(c, DK, (ss(.045, .012, x) * ss(.4, .8, n[:, 2]) * ss(1.0, 1.1, z) * .8 * body)[:, None]); c = lerp(c, CR, (ss(-.15, -.75, n[:, 2]) * ss(.95, .80, z) * ss(.55, .68, z) * .85 * body)[:, None]); c = lerp(c, CR, (ss(.56, .66, y) * ss(.72, .84, z) * ss(1.17, 1.10, z) * ss(.125, .095, x) * .9)[:, None]); c = lerp(c, DK, (ss(.60, .66, y) * ss(.095, .115, x) * ss(.76, .86, z) * ss(1.14, 1.05, z) * .6)[:, None])
    c = lerp(c, DK * 1.15, (ss(.62, .30, z) * .62)[:, None]); c = lerp(c, CR * .85, (ss(.5, .9, -n[:, 0] * np.sign(p[:, 0])) * ss(.70, .6, z) * ss(.12, .3, z) * .45)[:, None]); c = lerp(c, hx('#241b17'), ss(.072, .052, z)[:, None]); nk = ss(-.48, -.60, y) * ss(-.86, -.76, y); c = lerp(c, DK * 1.1, (nk * ss(.2, -.7, n[:, 1] * -1 + n[:, 2] * 0) * .0 + nk * ss(.0, -.6, n[:, 2]) * .55)[:, None])
    hd = ss(-.80, -.86, y); c = lerp(c, lerp(COAT, DK, .35), (hd * .55)[:, None]); c = lerp(c, CR, (hd * ss(-.2, -.7, n[:, 2]) * .75)[:, None]); c = lerp(c, CR * .95, (ss(-1.06, -1.10, y) * .8)[:, None]); c = lerp(c, hx('#2a1f1c'), (ss(-1.120, -1.140, y) * ss(1.368, 1.380, z))[:, None]); ed = np.linalg.norm(np.stack([x, y, z], 1) - V(.052, -.930, 1.471), axis=1); c = lerp(c, CR, (ss(.040, .024, ed) * .8)[:, None]); c = lerp(c, hx('#2a1f1c'), (ss(.020, .014, ed))[:, None]); c = lerp(c, DK * .8, (ss(.0, .7, n[:, 2]) * ss(-.88, -.94, y) * ss(-1.10, -1.04, y) * ss(.03, .012, x) * .5)[:, None]); k.c = c; k.shade(f, .05, (.58, .50, .54), .10); parts = [(k, W)]
    mane = fur(k, 700, lambda p, n: ss(-.36, -.48, p[:, 1]) * ss(-.80, -.72, p[:, 1]) * (.25 + ss(.5, -.6, n[:, 2]) + .3 * ss(.6, 1, n[:, 2])), lambda p: V(0, .55 if p[2] > 1.0 else .2, -1.0), lambda p: .115 if p[2] < 1.3 else .075, .017, lambda p, m: lerp(DK * 1.15, COAT, R.uniform(0, .8)), .30); parts.append((mane, W))
    belly = fur(k, 130, lambda p, n: ss(-.3, -.8, n[:, 2]) * ss(.62, .72, p[:, 2]) * ss(-.5, -.3, p[:, 1]) * ss(.5, .3, p[:, 1]), lambda p: V(0, 1, -.25), lambda p: .05, .012, lambda p, m: lerp(CR, LT, R.uniform(0, .6)), .15); parts.append((belly, W))
    rump = fur(k, 170, lambda p, n: ss(.50, .60, p[:, 1]) * ss(.74, .84, p[:, 2]) * ss(1.2, 1.1, p[:, 2]), lambda p: V(0, .3, -1), lambda p: .045, .012, lambda p, m: CR if abs(p[0]) < .10 else lerp(COAT, DK, R.uniform(0, .6)), .12, mix=.6); parts.append((rump, W))
    back = fur(k, 420, lambda p, n: ss(.68, .78, p[:, 2]) * ss(-.45, -.35, p[:, 1]) * ss(.62, .5, p[:, 1]) * ss(-.3, .0, n[:, 2]), lambda p: V(0, 1, -.35), lambda p: .050, .011, lambda p, m: COAT, .06, mix=0); parts.append((back, W))
    for i in range(14): a = R.uniform(-1, 1); q = lock([V(a * .015, .69, 1.045), V(a * .03, .755, .99), V(a * .022, .775, .88 + R.uniform(0, .03))], [.012, .017, .002], [.008, .010, .002], (0, 1, .4), 5, .2, 5); q.paint(lerp(COAT, DK, .35) if i % 3 else CR); parts.append((q, only('tail')))
    for s in (-1, 1):
        parts += [(q, only('head')) for q in eye((s * .0485, -.930, 1.4705), .0135, s, None)]
        e = ear([(s * .040, -.815, 1.520), (s * .075, -.800, 1.545), (s * .120, -.785, 1.570), (s * .160, -.775, 1.580), (s * .190, -.770, 1.578)], .030, (s * -.25, .85, .35), lerp(COAT, DK, .35), hx('#cfae8c')); parts.append((e, only('head')))
        BN = lambda t, a, q: lerp(hx('#4a3626'), hx('#c9b48c'), (ss(.55, 1.0, t) * .85 + .25 * noise(a * 2, t * 9))[:, None]); bm = lambda t, a: .16 * (noise(np.cos(a) * 3, np.sin(a) * 3, t * 14) - .5)
        A = [V(*q) for q in ((s * .034, -.848, 1.535), (s * .070, -.800, 1.640), (s * .165, -.720, 1.780), (s * .235, -.690, 1.945), (s * .235, -.725, 2.110), (s * .200, -.775, 2.215))]; T = [tube(A, [.0230, .0190, .0175, .0160, .0130, .0045], 9, 22, BN, bm), tube([A[0] - V(0, 0, .018), A[0] + V(0, .003, .012)], [.019, .032], 9, 2, hx('#4a3626'))]
        for at, d1, d2, r in ((.055, (.02, -.13, .05), (.03, -.235, .165), .0135), (.16, (.05, -.09, .05), (.085, -.175, .165), .0115), (.45, (.05, -.07, .05), (.095, -.150, .175), .0120), (.74, (.05, .02, .08), (.085, .055, .185), .0115), (.80, (-.01, .06, .07), (-.01, .115, .165), .0105)): b0 = spline(np.array(A), at); T.append(tube([b0, b0 + V(s * d1[0], d1[1], d1[2]), b0 + V(s * d2[0], d2[1], d2[2])], [r, r * .8, .0030], 7, 9, lambda t, a, q: lerp(hx('#5a4530'), hx('#dccba6'), ss(.2, 1, t)[:, None]), None))
        parts += [(q, only('head')) for q in T]
else:
    EXT = {'chest': (0, -.44, .62), 'hips': (0, .60, .58), 'neck': (0, -.60, .53), 'head': (0, -.98, .37), 'body': (0, .051, .62), 'tail': (0, .77, .38)}
    W = w4({'body': .19, 'chest': .19, 'hips': .18, 'neck': .15, 'head': .08, 'tail': .015, **{s + t: r for s in ('fL_', 'fR_') for t, r in (('up', .055), ('lo', .036), ('ft', .028))}, **{s + t: r for s in ('hL_', 'hR_') for t, r in (('up', .07), ('lo', .045), ('ft', .028))}}, .024)
    f = Field((-.27, -1.05, -.01), (.27, .72, .96), .0068)
    f.ell((0, -.18, .595), (.160, .32, .225)); f.ell((0, .12, .565), (.152, .32, .178), .08); f.ell((0, .38, .575), (.140, .21, .180), .08); f.ell((0, -.22, .755), (.082, .27, .095), .09); f.ell((0, .15, .70), (.06, .32, .055), .08); f.ell((0, .52, .59), (.09, .08, .12), .05)
    f.chain([(0, -.36, .635), (0, -.54, .575), (0, -.70, .490), (0, -.84, .418), (0, -.955, .368)], [.182, .140, .088, .056, .044], .07, flat=.84, up=(1, 0, 0)); f.chain([(0, -.56, .465), (0, -.76, .392), (0, -.90, .336)], [.080, .048, .030], .03); f.ell((0, -.972, .362), (.044, .014, .040), .010, rot(.42, 0, 0)); f.ell((0, -.60, .672), (.062, .10, .042), .05)
    for s in (-1, 1):
        f.ell((s * .062, -.63, .475), (.046, .095, .066), .04); f.ell((s * .060, -.735, .520), (.022, .036, .016), .015); f.ell((s * .066, -.745, .498), (.011, .017, .010), .006, cut=True); f.ell((s * .017, -.990, .362), (.009, .014, .011), .003, cut=True); f.ell((s * .040, -.862, .366), (.016, .030, .018), .014)
        f.ell((s * .118, -.27, .52), (.060, .125, .165), .06); f.chain([(s * .135, -.29, .43), (s * .148, -.252, .31), (s * .150, -.268, .215), (s * .150, -.280, .140), (s * .150, -.290, .062)], [.070, .050, .036, .029, .027], .05); f.ell((s * .110, .37, .49), (.068, .150, .170), .06); f.chain([(s * .125, .34, .41), (s * .130, .365, .315), (s * .130, .425, .235), (s * .130, .472, .172), (s * .130, .458, .062)], [.085, .060, .040, .032, .027], .05); f.ell((s * .130, .490, .180), (.022, .024, .036), .015); hoof(f, .150, -.306, s, .92); hoof(f, .130, .440, s, .92)
    f.halve(2, 0, 1); f.push(lambda X, Y, Z: .010 * (fbm(X * 8, Y * 6, Z * 8) - .5) * ss(.25, .45, Z) + .005 * (noise(X * 50, Y * 11, Z * 34) - .5) * ss(.25, .4, Z)); k = whole(f.mesh(15000, keep=lambda p: ss(-.6, -.75, p[:, 1]) + ss(.12, .04, p[:, 2]) * .5)); k.normals(); p, n = k.p, k.n; x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]
    COAT, DK, LT, GR = hx('#6d543f'), hx('#33271f'), hx('#9c8264'), hx('#8c7a68'); g = fbm(p[:, 0] * 7, y * 5, z * 7); st = noise(p[:, 0] * 46, y * 8, z * 36 + y * 14)
    c = lerp(np.broadcast_to(COAT, p.shape), LT, (ss(.5, .72, g) * .35 + ss(.55, .8, st) * .25)[:, None]); c = lerp(c, DK, (ss(.48, .28, g) * .35 + ss(.45, .2, st) * .25)[:, None]); c = lerp(c, DK, (ss(.07, .02, x) * ss(.4, .8, n[:, 2]) * ss(-.80, -.6, y) * .75)[:, None]); c = lerp(c, DK * .8, (ss(.40, .22, z) * ss(-.55, -.4, y) * .85)[:, None]); c = lerp(c, hx('#1f1815'), ss(.062, .046, z)[:, None])
    hd = ss(-.60, -.74, y); c = lerp(c, GR, (hd * .40)[:, None]); c = lerp(c, LT * 1.08, (ss(-.62, -.72, y) * ss(-.90, -.80, y) * ss(.030, .050, x) * ss(.50, .42, z) * .55)[:, None]); c = lerp(c, DK, (ss(-.86, -.93, y) * .75)[:, None]); c = lerp(c, hx('#a67a6c'), (ss(-.970, -.982, y) * .9)[:, None]); ed = np.linalg.norm(np.stack([x, y, z], 1) - V(.066, -.745, .499), axis=1); c = lerp(c, hx('#1f1815'), ss(.026, .014, ed)[:, None]); no = np.linalg.norm(np.stack([x, y, z], 1) - V(.017, -.990, .362), axis=1); c = lerp(c, hx('#2a1a17'), ss(.016, .010, no)[:, None]); k.c = c; k.shade(f, .05, (.55, .49, .54), .10); parts = [(k, W)]
    coat = lambda p, m: lerp(lerp(COAT, DK, R.uniform(0, .75)), LT, R.uniform(0, .5) * (m[2] > -.2)); parts.append((fur(k, 2300, lambda p, n: ss(.30, .42, p[:, 2]) * ss(-.70, -.55, p[:, 1]) * ss(-.95, -.4, n[:, 2]), lambda p: V(0, 1, -.42 - .5 * (abs(p[0]) > .10)), lambda p: .095 if p[1] < .1 else .075, .0135, coat, .16), W))
    parts.append((fur(k, 260, lambda p, n: ss(-.52, -.58, p[:, 1]) * ss(-.76, -.70, p[:, 1]) * ss(.03, .06, np.abs(p[:, 0])) * ss(.05, .08, np.linalg.norm(np.stack([np.abs(p[:, 0]), p[:, 1], p[:, 2]], 1) - V(.066, -.745, .499), axis=1)), lambda p: V(0, 1, -.55), lambda p: .055, .011, lambda p, m: lerp(GR, DK, R.uniform(0, .7)), .10), W))
    for i in range(110):     # the crest along his back
        yy = lerp(-.60, .30, i / 109) + R.uniform(-.01, .01); q = np.arange(.98, .5, -.003); v = f.at(np.stack([q * 0, q * 0 + yy, q], 1)); zz = q[np.nonzero(v < 0)[0][0]]; h = .095 * math.sin(math.pi * min(1, .15 + .85 * (1 - i / 109))) ** .6 * R.uniform(.75, 1.2); xx = R.uniform(-.022, .022); a = V(xx, yy, zz - .012); s_ = lock([a, a + V(xx * .5, h * .35, h * .62), a + V(xx * 1.2, h * 1.05, h * .92)], [.013, .011, .001], [.008, .006, .001], (0, -1, .5), 4, .2, 5); s_.c = np.clip(lerp(DK * .85, COAT, R.uniform(0, .5)) * np.repeat(np.linspace(.8, 1.35, 5), 5)[:, None], 0, 1); parts.append((s_, W))
    parts.append((tube([(0, .575, .625), (0, .640, .600), (0, .672, .520), (0, .668, .440)], [.020, .013, .010, .008], 7, 9, lerp(COAT, DK, .5)), only('tail')))
    for i in range(12): a = R.uniform(-1, 1); q = lock([V(a * .005, .668, .455), V(a * .022, .678, .400), V(a * .016, .672, .335 + R.uniform(0, .02))], [.006, .009, .001], [.005, .006, .001], (0, 1, 0), 4, .2, 4); q.paint(DK * R.uniform(.8, 1.2)); parts.append((q, only('tail')))
    for s in (-1, 1):
        parts += [(q, only('head')) for q in eye((s * .0660, -.746, .4990), .0125, s, None)]
        parts.append((ear([(s * .070, -.560, .660), (s * .095, -.555, .705), (s * .110, -.545, .755), (s * .112, -.535, .800), (s * .106, -.525, .835)], .034, (s * -.40, .80, .1), DK * 1.2, hx('#7d6250')), W))
        parts += [(tube([(s * .038, -.862, .352), (s * .066, -.880, .372), (s * .078, -.876, .412), (s * .070, -.856, .448)], [.0125, .0115, .0085, .0015], 8, 12, lambda t, a, q: lerp(hx('#b9a47c'), hx('#f0e6cc'), ss(.1, .6, t)[:, None])), only('head')), (tube([(s * .034, -.905, .372), (s * .052, -.918, .392), (s * .052, -.905, .418)], [.0100, .0085, .002], 7, 8, hx('#e3d5b2')), only('head'))]
for q, _ in parts:
    if q.n is None: q.normals()
o = dress(arm, parts)
for a in list(bpy.data.actions):
    if a.name not in ('idle', 'walk', 'run'): bpy.data.actions.remove(a)
for q in list(bpy.data.objects):
    if q not in (o, arm, arm.parent): bpy.data.objects.remove(q, do_unlink=True)
for q in bpy.data.objects: q.hide_set(False); q.hide_viewport = False; q.hide_render = False; q.select_set(True)
bpy.context.scene.render.fps = 30; bpy.ops.export_scene.gltf(filepath=os.path.abspath(OUT), export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS', export_force_sampling=True, export_optimize_animation_size=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_apply=False, export_yup=True, export_skins=True, export_def_bones=False); print('FIGURE', OUT, os.path.getsize(OUT), [a.name for a in bpy.data.actions])
