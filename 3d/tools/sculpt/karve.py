"""blender -b --factory-startup -P tools/sculpt/karve.py -- data/ch1ship [names] : the small sailing karve of chapter 1 and the stages it is built in
(2026-12-27). Metres, z up, the bow toward -y, starboard -x. The hull's origin is amidships at the waterline (z 0). Mast, sail and furled sail share one
origin, the mast's foot (MAST in the hull). The steering oar's is where it turns on the rail (OAR in the hull). Stages and slip stand on the ground:
their origin is under the hull's, KEELUP below it."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from village_kit import *
_add, GOT = add, {}
def add(name, L, *a, **k): GOT[name] = join(L) if isinstance(L, list) else L; _add(name, GOT[name], *a, **k)
LN, NS, TA = 4.34, 9, .997; SHIPW, STEMC = ['#9a7850', '#8d6c47', '#a4835a'], '#7d5c3e'; KEELUP = .80
bw = lambda t: 1.27 * (1 - np.abs(t) ** 2.5) ** .86 + .028
sz = lambda t: .60 + .66 * np.abs(t) ** 2.7
kz = lambda t: -.40 + .26 * np.abs(t) ** 6
def hull(t, u, o=0.0): t, u = np.asarray(t, float), np.asarray(u, float); a = np.clip(u, 0, 1) * math.pi / 2; return np.stack(np.broadcast_arrays((bw(t) + o) * np.sin(a) ** .92, -LN * t * (.90 + .10 * u), kz(t) + (sz(t) - kz(t)) * (1 - np.clip(np.cos(a), 0, 1) ** 1.12) - o * .3), -1)
def inner(t, z, o=-.03): h = hull(np.full(60, t), np.linspace(0, 1, 60), o); return float(np.interp(z, h[:, 2], h[:, 0])), float(np.interp(z, h[:, 2], h[:, 1]))
MAST = V(0, -.22, -.10); FL = -.17
def stems(heads=True, L_=None):
    L = []
    T = np.linspace(-.93, .93, 30); L.append(strip(np.stack([T * 0, -LN * T * .90, kz(T) - .045], 1), [.045] * 2, [.075] * 2, Z_, '#4f3a29', 40))
    for sg in (-1, 1):          # -1 the bow
        e = [V(0, sg * abs(q[1]) + sg * .045, q[2]) for q in hull(np.full(7, TA), np.linspace(.0, 1, 7))]; P = [V(0, sg * LN * .74, kz(.82) - .045), V(0, sg * LN * .83, kz(.92) - .040)] + e + [e[-1] + V(0, sg * .06, .22)]; cen = V(0, sg * (LN - 2.0), 1.7); L.append(strip(P, [.045] + [.056] * 8 + [.060], [.075] + [.095] * 8 + [.090], lambda p, c=cen: unit((V(*p) - c) * V(0, 1, 1)), STEMC, 26))
        top = e[-1]
        if sg < 0:
            f = Field(top + V(-.34, -.86, -.12), top + V(.34, .36, 1.18), .0165); H = top + V(0, -.05, .82); f.chain([top + V(0, -.02, -.05), top + V(0, -.10, .25), top + V(0, -.12, .50), H + V(0, .08, .02)], [.060, .088, .092, .100], .06, flat=.72, up=(1, 0, 0)); q = beasthead(f, H, .98, (0, -1, .06))
            for i in range(7): t = i / 6; h0 = lerp(.10, .80, t); f.chain([V(0, top[1] + float(np.interp(h0, [-.05, .25, .50, .84], [-.02, -.10, -.12, .02])) + .055 + d, top[2] + h0 + h) for d, h in ((0, 0), (.050, .020), (.062, .075))], [.040, .032, .012], .025)
            s = f.mesh(9000, keep=lambda p: ss(H[2] - .25, H[2] - .1, p[:, 2]) * .7); woodskin(s, '#8d6846', '#4c3524', f, .05, 3); redmouth(s, q); L += [s] + teeth(q, .98); sf = Surf(s)
            for k in (-1, 1):
                for i in range(5): z = top[2] + .20 + i * .085; y = lerp(top[1] - .03, top[1] - .07, i / 4); L += [m for j in range(1) for m in cutline(sf, [(k * .4, y - .075, z + .045), (k * .4, y - .022, z), (k * .4, y + .030, z + .045)], .010, (-k, 0, 0), '#332317', None)]
        else:
            f = Field(top + V(-.14, -.62, -.12), top + V(.14, .40, 1.12), .0165); C = top + V(0, -.17, .70); sp = [C + V(0, math.cos(a) * .285 * math.exp(-.20 * a), math.sin(a) * .285 * math.exp(-.20 * a)) for a in np.linspace(-.35, 8.6, 30)]; f.chain([top + V(0, -.02, -.05), top + V(0, .08, .22), top + V(0, .125, .43)] + sp, [.082, .088, .086] + list(np.linspace(.082, .034, 30)), .02, flat=.75, up=(1, 0, 0)); s = f.mesh(4200); woodskin(s, '#8d6846', '#4c3524', f, .05, 4); L.append(s); sf = Surf(s)
            for k in (-1, 1): L += [mark(sf, np.array([V(k * .4, *(lerp(C[1:], p[1:], 1.0))) for p in sp[1:26]]), .013, '#c9a063', (-k, 0, 0), .0022, .03)]
    return L
def ribs(ts, top=.95, c='#7d6145'):
    L = []
    for t in ts:
        for s in (-1, 1): q = hull(np.full(12, t), np.linspace(0, top, 12), -.028); q[:, 0] *= s; L.append(strip(q, [.032] * 2, [.028] * 2, lambda p, s=s: unit(V(-p[0], 0, .6)), c, 14))
    return L
RT = np.linspace(-.84, .84, 17)
def scroll():          # the carved strake at the bow and the stern: a band that winds, gold on red
    L = []
    for s in (-1, 1):
        for e in (-1, 1):
            T = np.linspace(.60, .955, 30) * -e
            for ph in (0, math.pi): u = .925 + .030 * np.sin((np.abs(T) - .60) / .355 * 5 * math.pi + ph) * np.linspace(1, .45, 30); q = hull(T, u, .026); q[:, 0] *= s; L.append(ribbon(q, .026, .008 + .005 * np.cos((np.abs(T) - .60) / .355 * 5 * math.pi + ph), OCHRE, V(s, 0, 0)))
    return L
# ================================================================
if want('karve'):
    R = np.random.RandomState(4); L = clinker(hull, NS, .035, LN, 42, SHIPW, .42, '#7f3427', 44, R, .020, ta=TA); FAR = clinker(hull, 6, .035, LN, 0, SHIPW, .42, '#7f3427', 15, np.random.RandomState(4), .020, nails=False, ta=TA) + [distant(join(stems()), 1700), distant(join(scroll()), 900, 0)]; NH = len(L); L += stems() + scroll(); NH = len(L); L += ribs(RT)
    for s in (-1, 1):
        T = np.linspace(-TA, TA, 34); q = hull(T, np.ones(34), .010); q[:, 0] *= s; q[:, 2] += .020; L.append(strip(q, [.036] * 2, [.026] * 2, Z_, '#7a5b3d', 44)); q = hull(T, np.full(34, .90), -.045); q[:, 0] *= s; L.append(strip(q, [.020] * 2, [.034] * 2, lambda p, s=s: unit(V(-s, 0, .2)), '#7a5b3d', 40))          # the rail, and a stringer within
    # floorboards, lengthwise
    for i in range(-4, 5):
        x = i * .205; ok = [t for t in np.linspace(-.84, .84, 85) if inner(t, FL)[0] > abs(x) + .10]
        if not ok: continue
        y0, y1 = -LN * .915 * max(ok), -LN * .915 * min(ok); cuts = [c for c in ((-1.6, .5, 2.3) if i % 2 else (-2.2, -.55, 1.5)) if y0 + .5 < c < y1 - .5]; E = [y0] + cuts + [y1]
        for a, b in zip(E[:-1], E[1:]): L.append(board((x, a + .004, FL + R.uniform(-.004, .004)), (x, b - .004, FL + R.uniform(-.004, .004)), .192, .026, c=['#a98a62', '#9c7d57', '#b09269'], seg=5))
    L += [board((-inner(t, FL - .03)[0], inner(t, FL)[1], FL - .035), (inner(t, FL - .03)[0], inner(t, FL)[1], FL - .035), .09, .035, c=DARK, seg=2) for t in (-.7, -.45, -.2, .06, .3, .55, .74)]
    for t in (-.56, -.26, .27, .57):          # thwarts on their knees
        x, y = inner(t, .245); L += [plank((-x, y, .245), (x, y, .245), .255, .040, Z_, ['#a5855c', '#96764f'], 1, 6)]
        for s in (-1, 1): L += [strip([(s * (x - .30), y, .272), (s * (x - .12), y, .285), (s * (x + .005), y, .38), (s * (inner(t, .50)[0] - .005), y, .52)], [.020, .026, .026, .018], [.014, .030, .030, .014], lambda p, s=s: unit(V(-s, 0, 1)), '#7d6145', 8), log((s * x * .55, y, FL), (s * x * .55, y, .225), .028, .026, DARK, None, 8, 2, .03)]
    # the mast's step and its fish
    m = MAST; f = Field(m + V(-.26, -.86, -.20), m + V(.26, .86, .26), .02); f.box(m + V(0, 0, -.01), (.13, .60, .085), rd=.04); f.ell(m + V(0, .0, .02), (.19, .32, .11), .08); f.box(m + V(0, 0, .12), (.080, .085, .12), rd=.01, cut=True) if 'cut' in Field.box.__code__.co_varnames else f.limb(m + V(0, 0, .02), m + V(0, 0, .3), .082, .082, 0, cut=True); f.push(lambda X, Y, Z: .010 * (noise(X * 9, Y * 5, Z * 9) - .5)); s = f.mesh(1500); woodskin(s, '#8a6845', '#4c3524', f, .05, 5, 1); L.append(s)
    x0, y0 = inner(.08, .245); L += [plank((-x0, m[1] - .19, .245), (x0, m[1] - .19, .245), .16, .055, Z_, ['#8a6845'], 0, 6), plank((-x0, m[1] + .19, .245), (x0, m[1] + .19, .245), .16, .055, Z_, ['#8a6845'], 0, 6)] + [timber((k * .16, m[1] - .30, .295), (k * .16, m[1] + .30, .295), .14, .07, Z_, ['#7a5a3b'], .02) for k in (-1, 1)]
    for s in (-1, 1):          # the tholes, each with its strap
        for t in (-.42, -.10, .13, .43):
            q = hull(t, 1.0, .010) * V(s, 1, 1) + V(0, 0, .045); L += [strip([q + V(0, .15, 0), q + V(0, .02, .012), q + V(0, -.05, .06), q + V(0, -.09, .135)], [.024, .026, .022, .012], [.014, .022, .026, .016], Z_, '#8a6845', 9), cord([q + V(0, -.055, .075), q + V(-s * .03, .02, .085), q + V(0, .075, .03), q + V(s * .02, .03, .03)], .007, '#6b4a34')]
    # what lies about: a coil of rope, a bailer, a chest to sit on
    y = -2.72; L += [ring((.12, y, FL + .03 + k * .026), .17 - .012 * (k % 2), .017, '#b29a6e', Z_, 6, 24) for k in range(4)] + [cord([(.28, y, FL + .05), (.34, y + .25, FL + .03), (.18, y + .45, FL + .03)], .016, '#b29a6e')]
    c = V(-.25, 2.95, FL + .02); L += [strip([c, c + V(.05, -.10, .02), c + V(.08, -.22, .045)], [.016] * 3, [.012] * 3, Z_, '#8a6845', 5), lathe([(.01, 0), (.07, 0), (.095, .05), (.09, .05), (.065, .012), (.01, .012)], 14, '#9b7a52', c + V(-.03, .08, 0), sq=(1, 1.3))]
    tx, ty = inner(-.80, .55); L.append(board((-tx + .09, ty, .50), (tx - .09, ty, .50), .24, .035, c=['#96764f'], seg=4))
    x, _, z = hull(-.76, 1.0, .02); L += [cobble((-x - .05, -LN * -.76, z - .06), (.10, .11, .12), 5, ['#7a5a3b'], 12, 8, 3), cord([(-x + .10, LN * .76 - .03, z + .05), (-x - .03, LN * .76 - .05, z + .075), (-x - .15, LN * .76 - .03, z - .02)], .016, '#6b4a34')]
    print('MAST', MAST, 'OAR', [round(float(v), 3) for v in (-x - .16, LN * .76, z - .02)]); add('karve', L, .05, ground=None, far=FAR + [distant(join(L[NH:]), 4200)])
if want('karveOar'):          # turns about z
    f = Field((-.14, -.40, -2.0), (.14, .40, .78), .0135); f.chain([V(0, 0, .72), V(0, 0, .2), V(0, .0, -.55)], [.040, .050, .052], .02); f.limb(V(0, .0, -.5), V(0, .02, -1.85), .052, .030, .03); b = Field((-.14, -.40, -2.0), (.14, .40, .78), .0135); b.chain([V(0, .02, -.72), V(0, .06, -1.1), V(0, .08, -1.60), V(0, .07, -1.80)], [.10, .185, .220, .150], .04, flat=.14, up=(1, 0, 0)); f.d = smin(f.d, b.d, .03).astype(F); f.ell((0, 0, .72), (.052, .052, .05), .02); s = f.mesh(3800); woodskin(s, '#96754d', '#5c4229', f, .05, 6); s.c = np.clip(lerp(s.c, hx('#4c4233'), (ss(-.75, -1.1, s.p[:, 2]) * .45)[:, None]), 0, 1); L = [s, timber((0, 0, .60), (.92, -.04, .66), .060, .055, Z_, ['#8a6845'], .015), ball((.95, -.04, .662), (.045, .040, .038), 3, hx('#7a5a3b'), 9, 6, .03, 0)] + [ring((0, 0, z), .058, .012, '#a08c64', Z_, 6, 16) for z in (-.05, -.025, 0, .025, .05)] + knot((.053, .08, -1.02), (.053, .08, -1.60), .16, X_, '#b98d58', .29, 10)[:0]
    add('karveOar', L, .03, ground=None)
YZ, YW = 6.05, 2.62; STR = [RED, BONE]
def rigpt(t, s=1, o=.02): q = hull(t, 1.0, o); return V(q[0] * s, q[1], q[2] + .02) - MAST
if want('karveMast'):
    L = [log((0, 0, -.06), (0, 0, 6.95), .088, .050, ['#a5835a', '#9c7a52'], 31, 14, 22, .012, end=ENDW), ball((0, 0, 6.97), (.075, .075, .055), 3, hx('#7a5a3b'), 12, 7, .02, 0), timber((-.0, -.16, 6.62), (0, .16, 6.62), .10, .12, Z_, ['#7a5a3b'], .02, seg=2)]
    y = -.125; L += [log((0, y, YZ + .02), (s * YW, y, YZ - .05), .058, .036, ['#a5835a'], 32 + s, 11, 9, .015, end=ENDW) for s in (-1, 1)] + [ring((0, -.06, YZ + k * .035), .115, .020, '#6b4a34' if k else '#8a6a44', unit(V(0, .12, 1)), 6, 18) for k in (-1, 0, 1)] + [tube([V(0, y - .01, YZ + .06), V(0, -.07, 6.4), V(0, -.06, 6.62)], [.014], 6, 6, hx('#a58f68'))]
    L += [cord([(s * YW * k, y - .04, YZ - .05 * k), (s * YW * k, y, YZ + .055 - .05 * k), (s * YW * k, y + .045, YZ - .05 * k)], .012, '#a58f68') for s in (-1, 1) for k in (.94, .97)]
    rope = lambda a, b, r=.014, sag=.02: tube([a, (V(*a) + V(*b)) / 2 - V(0, 0, sag), b], [r], 6, 8, lambda t, A, p: hx('#8f7a55') * (.72 + .5 * noise(p[:, 0] * 30, p[:, 1] * 30, p[:, 2] * 22))[:, None])
    L += [rope(V(0, -.05, 6.60), V(0, hull(TA, 1.0)[1] - .055, 1.52) - MAST, .016, .06), rope(V(0, .05, 6.60), V(0, hull(-TA, 1.0)[1] + .015, 1.42) - MAST, .016, .06)] + [ring(V(0, y_, z_) - MAST, .100, .012, '#a58f68', Z_, 6, 18, ) for y_, z_ in ((hull(TA, 1.0)[1] - .125, 1.50), (hull(-TA, 1.0)[1] + .09, 1.40))]
    for s in (-1, 1):
        for t in (-.13, -.27, -.40): p = rigpt(t, s); d = unit(V(s * .05, .03, 6.52) - p); L += [rope(p + d * .42, V(s * .04, .03, 6.52), .014), timber(p + d * .22, p + d * .44, .055, .030, (s, 0, 0), ['#7a5a3b'], .008, seg=2, rough=0), cord([p, p + d * .24], .011, '#a58f68'), cord([p + V(0, .02, 0), p + d * .24 + V(0, .015, 0)], .009, '#a58f68')]
        L.append(rope(V(s * (YW - .10), y, YZ - .04), rigpt(-.62, s), .010, .15))          # the braces, from the yard's ends aft
    L += [tube([V(.06, .07, 6.5), V(.09, .10, 3.2), V(.10, .12, .75)], [.012], 6, 12, hx('#a58f68')), timber((-.14, .11, .78), (.20, .11, .78), .035, .035, Z_, ['#7a5a3b'], .008, seg=2)] + [cord([V(.10 + .05 * math.cos(a), .15 + .012 * k, .74 + .07 * math.sin(a)) for a in np.linspace(0, 6.2832, 11)], .011, '#a58f68') for k in range(3)]
    L += [m for m in (tube([V(0, 0, z), V(0, 0, z + .001), V(0, 0, z + .09)], [.09 * (1 - z / 6.95 * .43) + .004], 14, 2, hx('#5f4028')) for z in (1.9, 3.4, 4.9))]; add('karveMast', L, .05, .5, ground=None)
def sailp(u, v):
    u, v = np.asarray(u, float), np.asarray(v, float); x = u * (2.42 + .16 * v) * (1 - .05 * np.sin(np.pi * v)); belly = np.sin(np.pi * np.clip(v * .86, 0, 1)) ** .85 * (1 - .72 * np.abs(u) ** 2.2); y = -.185 - 1.02 * belly - .05 * v + .035 * np.sin(u * 14 + 2 * v) * v; z = YZ - .10 - 4.15 * v + .34 * (1 - u ** 2) * v ** 2 + .05 * np.abs(u) * (1 - v) * -1; return np.stack(np.broadcast_arrays(x, y - .030 * np.abs(np.cos(u * 4.5 * np.pi)) * np.sin(np.pi * np.clip(v, .02, .98)) ** .5, z), -1)
sway = lambda v: np.clip(np.asarray(v, float), 0, 1) ** 1.4
if want('karveSail'):
    L, FAR = [], []; n = 9
    for i, K_, M_, out_ in [(i, *q) for q in ((5, 22, L), (3, 9, FAR)) for i in range(n)]:
        u, v = np.meshgrid(np.linspace(-1 + 2 * i / n, -1 + 2 * (i + 1) / n, K_), np.linspace(0, 1, M_), indexing='ij'); P = sailp(u, v); du = sailp(u + .002, v) - sailp(u - .002, v); dv = sailp(u, v + .002) - sailp(u, np.maximum(v - .002, 0)); N = np.cross(du, dv); N /= np.linalg.norm(N, axis=-1, keepdims=True); N = np.where(N[..., 1:2] > 0, -N, N)
        g = noise(P[..., 0] * 3, P[..., 2] * 3) * .6 + .4 * noise(P[..., 0] * 22, P[..., 2] * 5); C = hx(STR[i % 2]) * (.80 + .30 * g)[..., None] * (1 - .20 * ss(.10, .0, np.minimum(np.abs(u - u[0]), np.abs(u - u[-1])) * 4))[..., None] * (1 - .16 * ss(.88, 1, v))[..., None]; m, k = u.shape; a = (np.arange(m - 1)[:, None] * k + np.arange(k - 1)[None]).ravel(); F1 = np.concatenate([np.stack([a, a + k, a + k + 1], 1), np.stack([a, a + k + 1, a + 1], 1)])
        for sg in (1, -1):
            s = Skin((P + N * .004 * sg).reshape(-1, 3), F1.copy()); s.normals()
            if ((s.n * (N * sg).reshape(-1, 3)).sum(1)).mean() < 0: s.f = s.f[:, ::-1]
            s.n = (N * sg).reshape(-1, 3); s.c = np.clip(C.reshape(-1, 3) * (1 if sg > 0 else .90), 0, 1); s.w = sway(v).ravel(); out_.append(s)
    def edge(us, vs, r, c='#a58f68', seg=40):
        P = sailp(us, vs); q = tube(list(P), [r], 6, seg, lambda t, A, p: hx(c) * (.72 + .4 * (np.sin(A + t * 90) > 0))[:, None]); q.w = sway((YZ - .10 - q.p[:, 2]) / 4.05); return q
    NC = len(L); I = np.linspace(-1, 1, 24); L += [edge(I, I * 0, .013), edge(I, I * 0 + 1, .018), edge(I[:14] * 0 - 1, np.linspace(0, 1, 14), .016), edge(I[:14] * 0 + 1, np.linspace(0, 1, 14), .016)]
    for vr in (.70, .85):          # two rows of reef points
        q = edge(I, I * 0 + vr, .007, '#7d6a48'); L.append(q)
        for i in range(17): p = sailp(-1 + (i + .5) / 8.5, vr); 
        for i in range(17):
            uu = -1 + (i + .5) / 8.5; p = sailp(uu, vr)
            for d in (-1, 1): c = cord([p + V(0, -.004 + d * .012, 0), p + V(.01, d * .030 - .012, -.10), p + V(-.008, d * .024 - .02, -.23)], .0065, '#b29a6e', sides=4); c.w = np.full(len(c.p), float(sway(vr))); L.append(c)
    for i in range(20): u = -1 + (i + .5) / 10; p = sailp(u, 0); yy = -.125; zz = YZ + .02 - .07 * abs(p[0]) / YW; L.append(cord([p + V(0, -.012, -.05), V(p[0], yy - .062, zz), V(p[0] + .02, yy, zz + .064), V(p[0] + .03, yy + .060, zz), p + V(.02, .012, -.05)], .0065, '#b29a6e', sides=5))
    for s in (-1, 1):          # the sheets, from the foot's corners aft to the rail
        a = sailp(s, 1); b = rigpt(-.50, s); q = tube([a, (a + b) / 2 - V(0, 0, .10), b], [.013], 6, 12, lambda t, A, p: hx('#8f7a55') * (.75 + .4 * noise(p[:, 0] * 30, p[:, 1] * 30, p[:, 2] * 30))[:, None]); d = b - a; q.w = np.clip(1 - ((q.p - a) @ d) / (d @ d), 0, 1); L.append(q); r_ = ring(a + V(0, 0, .02), .045, .013, '#8a6a44', Y_, 6, 14); r_.w = np.ones(len(r_.p)); L.append(r_)
    add('karveSail', L, .06, .5, ground=None, sway=True, far=FAR + [distant(join(L[NC:]), 900, .004)])
if want('karveSailFurled'):
    y = -.125; m, n = 150, 14; X = np.linspace(-1, 1, m); a = np.linspace(0, 2 * np.pi, n, endpoint=False); tie = np.linspace(-.92, .92, 10); dist = np.abs(X[:, None] - tie[None]).min(1) / .102; r = (.115 + .055 * ss(0, .8, dist)) * (1 - .45 * ss(.86, 1.0, np.abs(X))); XX, A = np.meshgrid(X * 2.42, a, indexing='ij'); fold = 1 + .13 * np.sin(A * 5 + X[:, None] * 7) + .08 * np.sin(A * 9 - X[:, None] * 19); rr = r[:, None] * fold; P = np.stack([XX, y - .05 + np.cos(A) * rr * .92, YZ - .125 - .05 * np.abs(X)[:, None] - .030 * ss(0, .8, dist)[:, None] + np.sin(A) * rr * 1.05], -1); st = np.floor((X[:, None] + 1) * 4.5 + .35 * np.sin(A * 1.0)).astype(int) % 2; g = noise(XX * 14, np.cos(A) * 3, np.sin(A) * 3); C = np.where(st[..., None] == 0, hx(RED), hx(BONE)) * (.66 + .36 * (fold - .85) / .3 * .8 + .16 * g)[..., None]; s = loft(P, np.clip(C, 0, 1), X_, -X_, hx('#8a5a44'), 5); s.p = np.array(s.p); L = [s]
    for t in tie: x = t * 2.42; L += [cord([V(x + .012 * k * math.sin(q), y - .035 + math.cos(q) * .125, YZ - .085 - .05 * abs(t) + math.sin(q) * .165) for q in np.linspace(0, 6.2832, 15)], .011, '#b29a6e', sides=5) for k in (-1, 1)] + [cord([(x, y - .15, YZ - .14), (x + .02, y - .18, YZ - .24), (x + .01, y - .165, YZ - .34)], .008, '#b29a6e', sides=5)]
    add('karveSailFurled', L, .045, ground=None)
# ================================================================ the stages, on the ground
UP = V(0, 0, KEELUP)
def blocks(ys, seed=1):
    R = np.random.RandomState(seed); L = []
    for y in ys:
        z1 = float(kz(-y / LN / .9)) - .12 + KEELUP; n = 2 if z1 > .30 else 1; h = z1 / n
        for k in range(n): d = (X_, Y_)[k % 2] if n > 1 else X_; w = .34 if k % 2 == 0 else .24; L.append(timber(V(0, y, (k + .5) * h) - d * w, V(0, y, (k + .5) * h) + d * w, .22, h - .004, Z_, ['#8f7552', '#a08560'], .025, seg=2))
        L += [timber((s * .075, y - .05, z1 + .02), (s * .16, y - .05, z1 + .02), .05, .09, Z_, ['#b89566'], .01, seg=1, rough=0) for s in (-1, 1)]
    return L
def chips(n, seed, sx=1.4, sy=3.6): R = np.random.RandomState(seed); L = []; [L.append(board((p := V(R.uniform(-sx, sx), R.uniform(-sy, sy), R.uniform(.006, .02))) - (d := unit(V(R.normal(), R.normal(), R.normal() * .1)) * R.uniform(.02, .07)), p + d, R.uniform(.02, .045), .006, Z_, ['#d0a770', '#c39a64', '#dcb983'], 3, 1, crack=0)) for _ in range(n)]; return L
def lift(L): 
    for s in L: s.p = s.p + UP
    return L
if want('karve_keel'):
    L = lift(stems()); L += blocks((-2.6, -.9, .9, 2.6)) + chips(46, 3)
    for sg in (-1, 1):          # the shores that keep the stems upright
        for s in (-1, 1): L.append(log((s * .95, sg * 3.95, .0), (s * .06, sg * 4.18, 1.62), .040, .034, ['#a08560'], None, 8, 3, .04, end=ENDW))
        L += [cord([V(math.cos(a) * .10, sg * 4.20 + math.sin(a) * .13, 1.60 + k * .02) for a in np.linspace(0, 6.2832, 11)], .012, '#a58f68') for k in range(3)]
    L += [board((.55, -.8, .03), (.62, 1.9, .03), .17, .03, c=['#c39a64']), board((.62, -.7, .06), (.56, 1.8, .06), .17, .03, c=['#b98f5c'])]; add('karve_keel', L, .05)
if want('karve_ribs'):
    R = np.random.RandomState(4); L = clinker(hull, NS, .035, LN, 42, ['#b9935f', '#ad8653', '#c39d6a'], .06, None, 44, R, .020, upto=5, ta=TA) + stems() + ribs(RT, .97, '#a5814f')
    for s in (-1, 1):          # one strake more being bent on, its clamps still tight
        T = np.linspace(-.985, .30, 26); u0, u1 = 5 / NS * .96 + .02, 6 / NS * .96 + .055; q = np.stack([hull(T, np.full(26, u0), .020), hull(T, np.full(26, u1), .018), hull(T, np.full(26, u1), -.004), hull(T, np.full(26, u0), -.003)], 1); q[:, :, 0] *= s; b = hx('#c9a36e'); 
        if s < 0: L.append(loft(q, b[None, None] * (.8 + .4 * noise(T[:, None] * 20, np.arange(4)[None]))[..., None], Y_, -Y_, b, 3)); L += [x for t in (-.7, -.35, 0, .27) for x in (lambda p: [timber(p + V(-.06, 0, .02), p + V(-.06, 0, -.24), .045, .035, (0, -1, 0), ['#7a5a3b'], .008, seg=2, rough=0), timber(p + V(.05, 0, .02), p + V(.05, 0, -.24), .045, .035, (0, -1, 0), ['#7a5a3b'], .008, seg=2, rough=0), timber(p + V(-.09, 0, .03), p + V(.09, 0, .03), .045, .035, Z_, ['#7a5a3b'], .008, seg=2, rough=0)])(hull(t, u1, .008) * V(s, 1, 1))]
    q = [board((-inner(t, .28)[0], inner(t, .28)[1], .28), (inner(t, .28)[0], inner(t, .28)[1], .28), .10, .035, c=['#a5814f'], seg=3) for t in (-.5, 0, .5)]; L = lift(L + q); L += blocks((-2.6, -.9, .9, 2.6)) + chips(60, 5)
    for s in (-1, 1): L += [log((s * 1.65, y, 0), (s * .93, y, KEELUP - .02), .045, .038, ['#a08560'], None, 8, 3, .04, end=ENDW) for y in (-2.0, 0, 2.0)]
    add('karve_ribs', L, .05)
if want('slip'):          # two runners on cross-logs, tarred with fat, and the props that hold a hull up
    R = np.random.RandomState(8); L = [log((-1.45 + R.uniform(-.08, .08), y, .10), (1.45 + R.uniform(-.08, .08), y + R.uniform(-.05, .05), .10), .11, .10, ['#8f7552', '#7d6648'], None, 11, 6, .04, end=ENDW) for y in np.linspace(-4.2, 4.2, 8)]
    L += [timber((s * .42, -4.7, .255), (s * .42, 4.7, .255), .17, .13, Z_, ['#8a6845', '#7a5a3b'], .02, seg=16) for s in (-1, 1)] + [stud((s * .42, y, .32), Z_, .020, .014, '#caa06c', 1) for s in (-1, 1) for y in np.linspace(-4.2, 4.2, 8)]
    for y in (-3.4, -1.75, 1.75, 3.4): z1 = float(kz(-y / LN / .9)) - .12 + KEELUP; L += [timber((-.52, y, (.32 + z1) / 2), (.52, y, (.32 + z1) / 2), .22, max(.05, z1 - .32), Z_, ['#a08560'], .02, seg=3)] + [timber((s * .06, y, z1 + .035), (s * .20, y, z1 + .035), .16, .07, Z_, ['#b89566'], .012, seg=1, rough=0) for s in (-1, 1)]
    for s in (-1, 1):
        for y in (-2.5, -.05, 2.4):
            t = -y / LN / .95; x, _ = inner(t, .12, .03); a, b = V(s * (x + .72), y, .0), V(s * (x + .02), y, KEELUP + .12); L += [log(a, b, .055, .046, ['#9a7f5c'], None, 9, 5, .04, end=ENDW), timber(b + V(0, -.17, .01), b + V(0, .17, .01), .10, .045, unit(V(s, 0, -.6)), ['#8a6845'], .012, seg=2), log(a + V(s * .02, 0, -.10), a + V(s * .02, 0, .28), .035, .030, ['#8a6845'], None, 7, 2, .03, end=ENDW)]
    L += chips(40, 9, 1.6, 4) + [ground(1.75, 4.6, .02, 14, '#6b5a43', '#7d6b4e', 40, 8, .4, .5)] if 0 else chips(40, 9, 1.6, 4); add('slip', L, .05)
if os.environ.get('SHOW'):          # for the eye only: all of it put together, the hull lifted out of the ground
    def at(n, p): q = GOT[n]; k = Skin(q.p + V(*p), q.f); k.c, k.w, k.n = q.c, q.w, q.n; return k
    OARP = V(-.907, 3.298, .889); _add('showSail', join([at('karve', V(0, 0, .52)), at('karveMast', MAST + V(0, 0, .52)), at('karveSail', MAST + V(0, 0, .52)), at('karveOar', OARP + V(0, 0, .52))]), .1, .9, ground=None); _add('showFurled', join([at('karve', UP), at('karveMast', MAST + UP), at('karveSailFurled', MAST + UP), at('slip', V(0, 0, 0))]), .1, .9)
O.save()
