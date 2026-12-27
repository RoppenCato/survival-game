"""blender -b --factory-startup -P tools/sculpt/beasts1.py -- <wolf> <out.glb> : chapter 1's beasts (2027-01-01), sculpted, coated and
moved over the studio's skeletons (quad.py). Clips: idle, walk, run, windup, attack, hit, death, and what each has of its own."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quad import *
from man import whole
from out import tube, ball
KIND, OUT = sys.argv[sys.argv.index('--') + 1:][:2]; R = np.random.RandomState(11)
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
def beye(c, r, look, iris, pupil=.42):
    """a beast's eye in its own cell of the head: iris, round pupil, a dark rim, the light in it"""
    a = V(*look); a /= np.linalg.norm(a); u = np.cross(a, V(0, 0, 1)); u /= np.linalg.norm(u); w = np.cross(u, a); n, m = 9, 16; p, q, col = [], [], []
    for i in range(n + 1):
        t = (i / n) * 1.7
        for j in range(m): g = j / m * TWO; d = a * math.cos(t) + (u * math.cos(g) + w * math.sin(g)) * math.sin(t); p.append(V(*c) + d * r); rr = t / .92; col.append(hx('#120d0a') if rr < pupil else hx(iris) * (1.12 - .35 * math.sin(g)) if rr < .84 else hx('#1a120e'))
    for i in range(n):
        for j in range(m): b, d = i * m + j, i * m + (j + 1) % m; q.append((b, d, d + m, b + m))
    e = Skin.of(np.array(p), q); e.c = np.clip(np.array(col), 0, 1); h = ball(V(*c) + (a * .93 + w * .26 + u * .16) * r, r * .17, 1, (1, 1, 1), 6, 4, 0, 0); h.c[:] = 1; return [e, h]
def st_noise(p, a=40, b=7): return noise(p[:, 0] * a, p[:, 1] * b, p[:, 2] * a * .7 + p[:, 1] * b * 1.6)
def nose3(p): return fbm(p[:, 0] * 6 + 5, p[:, 1] * 5, p[:, 2] * 6)
parts = []
if KIND == 'wolf':
    G = Quad(dict(body=(.03, .64), hips=(.14, .65), chest=(-.08, .65), trunk=((-.36, .64), (.42, .66)), neck=[(-.40, .70), (-.60, .795)], head=[(-.60, .795), (-.88, .715)], jaw=[(-.67, .745), (-.83, .69)], tail=[(.50, .70), (.60, .53), (.64, .30)],
        hind=[(.385, .66), (.285, .435), (.475, .235), (.425, .030), (.355, .018)], hx=.080, front=[(-.265, .70), (-.235, .445), (-.262, .185), (-.300, .030), (-.365, .018)], fx=.078, ear=((.048, -.655, .865), (.075, -.635, .96)), eye=((.034, -.725, .795), (.045, -.76, .79))))
    f = Field((-.24, -.72, -.01), (.24, .80, .98), .0062); H = f.ell
    H((0, -.19, .600), (.112, .27, .180)); H((0, .10, .640), (.092, .26, .118), .08); H((0, .33, .652), (.092, .17, .128), .07); H((0, -.24, .715), (.055, .17, .068), .07); H((0, -.37, .585), (.078, .11, .135), .06); H((0, .10, .715), (.045, .34, .040), .06)
    f.chain([(0, -.30, .665), (0, -.43, .715), (0, -.54, .765), (0, -.635, .800)], [.140, .122, .102, .078], .07, flat=.86, up=(1, 0, 0)); H((0, -.45, .650), (.088, .120, .115), .06)
    f.chain([(0, .46, .700), (0, .555, .640), (0, .605, .530), (0, .630, .410), (0, .640, .300)], [.042, .040, .050, .046, .018], .03)
    CL = []
    for s in (-1, 1):
        H((s * .080, -.262, .590), (.042, .095, .165), .05); H((s * .084, -.250, .480), (.034, .058, .075), .03); f.chain([(s * .078, -.238, .455), (s * .079, -.245, .33), (s * .078, -.262, .190), (s * .078, -.285, .095), (s * .079, -.300, .045)], [.046, .0300, .0225, .0205, .0225], .035); H((s * .078, -.256, .190), (.0225, .0245, .036), .016)
        H((s * .070, .345, .575), (.052, .125, .150), .06); f.chain([(s * .078, .330, .520), (s * .082, .300, .420), (s * .081, .390, .315), (s * .080, .468, .235), (s * .080, .452, .130), (s * .080, .428, .050)], [.078, .055, .034, .0220, .0195, .0205], .05); H((s * .080, .484, .243), (.0165, .020, .032), .015); CL += [(q, 'fL_to' if s > 0 else 'fR_to') for q in paw(f, s * .079, -.318, .024, .090, .106, .022)] + [(q, 'hL_to' if s > 0 else 'hR_to') for q in paw(f, s * .080, .400, .022, .080, .096, .020)]
    f.halve(2, 0, 1); f.push(lambda X, Y, Z: (.012 * (fbm(X * 11, Y * 6, Z * 9 + Y * 5) - .5) + .006 * (noise(X * 55, Y * 13, Z * 32 + Y * 24) - .5)) * ss(.30, .48, Z) + .0025 * (noise(X * 70, Y * 60, Z * 16) - .5))
    k = whole(f.mesh(9800, keep=lambda p: ss(.13, .03, p[:, 2]) * .35 + ss(.45, .3, p[:, 2]) * .15)); k.normals(); p, n = k.p, k.n; x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]
    GREY, DARK, PALE, OCH, CREAM = hx('#857f77'), hx('#37332f'), hx('#aca394'), hx('#94795a'), hx('#d3c8b2'); g, st = nose3(p), st_noise(p); body = ss(.40, .52, z)
    def tone(p, n):     # the coat's own map: dark along the back and in a cape over the shoulder, ochre behind it, pale beneath and down the legs
        x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; g, st = nose3(p), st_noise(p); c = lerp(np.broadcast_to(GREY, p.shape), PALE, (ss(.5, .7, g) * .5 + ss(.55, .8, st) * .25)[:, None]); c = lerp(c, OCH, (ss(.42, .60, fbm(p[:, 0] * 5 + 9, y * 4, z * 5)) * ss(.74, .60, z) * .45)[:, None])
        top = .660 + .055 * np.sin(y * 9 + 1.2) + .05 * (g - .5) * 2; c = lerp(c, DARK, (ss(top - .055, top + .070, z) * ss(-.75, -.60, y) * ss(.62, .50, y) * .80)[:, None]); c = lerp(c, DARK, (np.exp(-((y + .12 + .25 * (z - .6)) / .035) ** 2) * ss(.50, .60, z) * .55)[:, None]); c = lerp(c, CREAM, (ss(-.1, -.75, n[:, 2]) * ss(.62, .50, z) * ss(.38, .46, z) * .85)[:, None])
        c = lerp(c, lerp(lerp(GREY, PALE, .55), OCH, .30) * (.80 + .42 * noise(p[:, 0] * 90, p[:, 1] * 90, z * 13))[:, None], (ss(.50, .36, z) * ss(.55, .50, y) * .92)[:, None]); c = lerp(c, CREAM, (ss(.40, .28, z) * ss(-.2, .8, -n[:, 0] * np.sign(p[:, 0])) * .6)[:, None]); c = lerp(c, DARK * 1.2, (np.exp(-(x - .080) ** 2 / .00010) * ss(-.2, -.8, n[:, 1]) * ss(.13, .2, z) * ss(.46, .38, z) * ss(-.2, -.23, y) * .55)[:, None])
        c = lerp(c, CREAM, (ss(-.48, -.60, y) * ss(.74, .66, z) * .55)[:, None]); tl = ss(.50, .56, y); c = lerp(c, lerp(GREY, DARK, .35), (tl * .8)[:, None]); c = lerp(c, OCH, (tl * ss(.62, .54, y - .15 * (.6 - z)) * .35)[:, None]); return lerp(c, DARK * .7, (tl * ss(.40, .33, z) * .95)[:, None])
    c = tone(p, n); c = lerp(c, DARK * .62, (ss(.016, .006, z) * .9)[:, None]); c = lerp(c, DARK, (ss(.050, .020, z) * .30)[:, None]); k.c = c; k.shade(f, .05, (.52, .48, .54), .12)
    RAD = {'trunk': .15, 'neck': (.13, .10), 'head': .06, 'tail': .035, 'tail2': .04}; [RAD.update({s + '_up': .050, s + '_lo': .028, s + '_ft': .018, s + '_to': .030}) for s in ('fL', 'fR')]; [RAD.update({s + '_up': .062, s + '_lo': .034, s + '_ft': .018, s + '_to': .028}) for s in ('hL', 'hR')]
    W = smooth_w(k, weigh(G, p, RAD, .022), 5); parts.append((k, W)); [parts.append((q, solo(G, b, q.p))) for q, b in CL]
    def flow(P, N):
        y, z = P[:, 1], P[:, 2]; d = np.zeros_like(P); d[:, 1] = 1; d[:, 2] = -.28 - .55 * ss(.62, .50, z) - .5 * ss(-.28, -.42, y) * ss(.78, .66, z); fr = ss(.35, -.4, N[:, 1] * -1 - .3) * 0 + ss(-.45, -.85, N[:, 1]) * ss(-.2, -.35, y); d[:, 1] = lerp(d[:, 1], .05, fr); d[:, 2] = lerp(d[:, 2], -1.0, fr); lg = ss(.50, .40, z) * ss(.55, .50, y); d[:, 1] = lerp(d[:, 1], .30, lg); d[:, 2] = lerp(d[:, 2], -1, lg); tl = ss(.50, .56, y); d[:, 1] = lerp(d[:, 1], .35, tl); d[:, 2] = lerp(d[:, 2], -1, tl); return d
    dark = lambda a, b=1.25: lambda P, N, c: lerp(c * b, DARK * .8, (R.uniform(0, 1, len(P)) < a)[:, None] * .75)
    add = lambda *a, **q: parts.append(coat(k, W, R, *a, **q))
    add(540, lambda p, n: ss(.46, .56, p[:, 2]) * ss(-.42, -.30, p[:, 1]) * ss(.52, .46, p[:, 1]) * ss(-.6, .0, n[:, 2]), flow, .068, .021, dark(.35), lift=.15, thick=.25, soft=.85)      # the flank, lying close
    add(640, lambda p, n: ss(-.24, -.34, p[:, 1]) * (1 - ss(-.555, -.575, p[:, 1]) * ss(.80, .77, p[:, 2])) * ss(.50, .56, p[:, 2]), flow, lambda P: .080 + .030 * ss(-.35, -.5, P[:, 1]) - .02 * ss(.60, .52, P[:, 2]), .0215, dark(.32), lift=.27, mids=2, soft=.75)      # the ruff
    add(210, lambda p, n: (np.abs(p[:, 0]) < .035) * ss(.3, .7, n[:, 2]) * ss(.50, .42, p[:, 1]) * ss(.70, .74, p[:, 2]), flow, lambda P: .055 + .055 * np.exp(-((P[:, 1] + .27) / .16) ** 2), .0145, lambda P, N, c: lerp(DARK * .7, GREY, R.uniform(0, .45, len(P))[:, None]), lift=lambda P: .32 + .42 * np.exp(-((P[:, 1] + .27) / .16) ** 2), soft=.6)   # the hackles
    add(130, lambda p, n: ss(-.45, -.8, n[:, 2]) * ss(.40, .44, p[:, 2]) * ss(.42, .30, p[:, 1]), flow, .062, .021, lambda P, N, c: c * 1.12, lift=.22)      # the belly
    add(150, lambda p, n: ss(.30, .38, p[:, 1]) * ss(.38, .46, p[:, 2]) * ss(.0, .5, n[:, 1]) * ss(.52, .49, p[:, 1]), lambda P, N: np.stack([P[:, 0] * 0, P[:, 1] * 0 + .5, P[:, 0] * 0 - 1], 1), .070, .020, dark(.15, 1.3), lift=.26)      # his breeches
    add(250, lambda p, n: ss(.50, .54, p[:, 1]) * ss(.27, .31, p[:, 2]), flow, lambda P: .085 + .03 * ss(.62, .5, P[:, 2]) * ss(.38, .5, P[:, 2]), .0215, lambda P, N, c: lerp(c * 1.15, DARK * .6, (ss(.50, .30, P[:, 2]) * .8 + (R.uniform(0, 1, len(P)) < .3) * .4).clip(0, 1)[:, None]), lift=.30, mids=2, soft=.7)      # the brush
    add(70, lambda p, n: ss(-.52, -.555, p[:, 1]) * ss(.80, .77, p[:, 2]) * ss(-.655, -.63, p[:, 1]), lambda P, N: np.stack([P[:, 0] * 0, P[:, 1] * 0 + .8, P[:, 0] * 0 - 1], 1), .055, .020, dark(.1), lift=.06, sink=.006, soft=.9)      # the throat
    add(170, lambda p, n: ss(.52, .47, p[:, 2]) * ss(.21, .28, p[:, 2]) * ss(.50, .47, p[:, 1]), flow, .040, .0135, lambda P, N, c: c * 1.1, lift=.16, sink=.006, soft=.85)     # the legs
    # ---- the head, in centimetres from where it sits on the neck, its nose toward -y
    h = Field((-9.5, -29.5, -9.5), (9.5, 7, 17.5), .25); E = h.ell; E((0, -5.0, 2.0), (6.0, 7.8, 4.9)); E((0, -10.0, 2.3), (4.7, 5.0, 3.5), 2); h.chain([(0, -11.5, 1.0), (0, -16.5, .55), (0, -21.5, .10), (0, -25.0, -.15)], [3.9, 3.35, 3.0, 2.45], 1.6)
    for s in (-1, 1):
        E((s * 4.5, -8.0, -.7), (3.0, 5.2, 3.7), 1.8); h.limb((s * 1.1, -13.6, 3.75), (s * 5.0, -10.6, 5.1), 1.05, 1.25, 1.2); h.chain([(s * 2.7, -12.5, -2.0), (s * 2.35, -17, -2.1), (s * 2.0, -21.5, -2.0), (s * 1.0, -24.7, -1.9)], [1.6, 1.45, 1.40, 1.15], 1.1); E((s * 3.9, -13.3, 2.55), (1.9, 1.6, 1.0), .7, rot(0, s * -.40, s * .55), cut=True); E((s * 3.15, -12.7, 2.45), (1.62, 1.62, 1.55), .35); E((s * 3.75, -14.0, 2.40), (1.75, 1.35, .56), .16, rot(0, s * -.42, s * .5), cut=True)
        h.limb((s * 4.2, -14.6, .2), (s * 3.2, -18.0, -.6), .10, .25, 1.6, cut=True)
        # ear: a thick-furred shell, hollow before
        A, B_ = V(s * 4.8, -4.6, 5.2), V(s * 7.3, -3.6, 14.4); h.chain([A, lerp(A, B_, .35) + V(s * .3, 0, 0), lerp(A, B_, .7) + V(s * .15, 0, 0), B_], [3.5, 3.2, 2.0, .45], 1.4, flat=.42, up=(s * .35, 1, .05)); h.chain([A + V(s * .35, -1.75, 1.0), lerp(A, B_, .40) + V(s * .55, -1.75, 0), lerp(A, B_, .78) + V(s * .25, -1.15, 0)], [2.1, 2.0, .7], .5, flat=.55, up=(s * .35, 1, .05), cut=True)
    E((0, -26.3, .55), (1.75, 1.35, 1.35), .5); [E((s * .95, -27.35, .45), (.45, .7, .42), .2, cut=True) for s in (-1, 1)]; h.limb((0, -28.2, -.8), (0, -26.6, -1.6), .14, .14, .2, cut=True)
    h.box((0, -21.7, -5.9), (6.0, 8.6, 2.9), rot(-.11, 0, 0), .3, .6, cut=True); h.box((0, -20, -3.6), (1.55, 5.2, 1.7), None, .5, .4, cut=True); h.push(lambda X, Y, Z: .34 * (noise(X * 1.5, Y * .35, Z * 1.3) - .5) * ss(-17, -9, Y)); q = h.mesh(6800); q.normals(); P, N = q.p, q.n; X, Y, Z = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    st = noise(P[:, 0] * 2.6, Y * .5, Z * 2.2); g = fbm(P[:, 0] * .4, Y * .3, Z * .4); c = lerp(np.broadcast_to(GREY, P.shape), PALE, (ss(.45, .8, st) * .5)[:, None]); c = lerp(c, DARK, (ss(3.0, 5.4, Z) * ss(-14.0, -11, Y) * ss(.25, .6, st + .25) * .72)[:, None]); c = lerp(c, lerp(OCH, GREY, .5), (ss(-11.5, -14, Y) * ss(.2, .8, N[:, 2]) * .7)[:, None]); c = lerp(c, lerp(OCH, DARK, .72), (ss(1.9, .5, X + .5 * st) * ss(.2, .7, N[:, 2]) * ss(-9, -13, Y) * .75)[:, None])
    c = lerp(c, CREAM, (ss(.2, -1.0, Z + .10 * (Y + 16)) * ss(-4, -9, Y) * .9)[:, None]); c = lerp(c, CREAM, (np.exp(-(((X - 3.4) / 1.4) ** 2 + ((Y + 12.6) / 1.8) ** 2 + ((Z - 5.2) / .7) ** 2)) * .6)[:, None]); ec = np.sqrt(((X - 3.75) / 2.0) ** 2 + ((Y + 13.8) / 2.2) ** 2 + ((Z - 2.40 - .42 * (X - 3.7)) / 1.05) ** 2); c = lerp(c, hx('#17110e'), ss(1.22, .85, ec)[:, None]); tr = np.exp(-(((Z - 2.0 + .55 * (-14.2 - Y)) / .45) ** 2)) * ss(-16.6, -15.4, Y) * ss(-13.5, -14.5, Y) * ss(1.2, 1.8, X); c = lerp(c, hx('#211915'), (tr * .7)[:, None])
    c = lerp(c, hx('#191311'), (ss(-25.1, -25.7, Y) * ss(-1.0, -.5, Z))[:, None]); lz = -3.0 - .11 * (Y + 21.7); lip = ss(lz + .75, lz + .30, Z) * ss(-13, -14.2, Y); c = lerp(c, hx('#1d1412'), lip[:, None]); c = lerp(c, hx('#6d2f2c'), (ss(-.6, -.9, N[:, 2]) * ss(-14, -15, Y) * ss(2.0, 1.5, X) * ss(-1.6, -1.9, Z) * .8)[:, None])
    er = ss(6.4, 8.0, Z); c = lerp(c, lerp(OCH, DARK, .55), (er * .85)[:, None]); c = lerp(c, DARK * .7, (ss(11.5, 14, Z) * .8)[:, None]); c = lerp(c, hx('#a08f7e'), (er * ss(-.35, -.8, N[:, 1]) * .8)[:, None]); q.c = c; q.shade(h, 1.3, (.44, .40, .44), .12)
    HM, HT = rot(math.atan2(.080, .28)), V(0, -.60, .795); up = lambda s, b='head': parts.append((s, solo(G, b, s.p)))
    HWm = lambda s: solo(G, 'head', s.p)
    j = Field((-6, -27, -8), (6, 0, 0), .26)      # the jaw, a piece of its own, so that he can bite
    for s in (-1, 1): j.chain([(s * 3.6, -7.0, -3.9), (s * 2.6, -13, -4.6), (s * 1.6, -18.5, -4.15), (s * .8, -22.9, -3.55)], [1.4, 1.35, 1.15, .95], 1.2)
    j.ell((0, -13.5, -4.7), (2.4, 7.5, 1.2), 1.0); j.ell((0, -22.8, -3.7), (1.5, 1.6, 1.15), .8); j.box((0, -14, .20), (6, 15, 2.95), rot(-.075, 0, 0), .3, .3, cut=True); jk = j.mesh(1200); jk.normals(); JX, JY, JZ = np.abs(jk.p[:, 0]), jk.p[:, 1], jk.p[:, 2]; c = np.broadcast_to(lerp(CREAM, GREY, .30), jk.p.shape); c = lerp(c, GREY, (ss(-20, -23, JY) * .0 + noise(jk.p[:, 0] * 2, JY * .6, JZ * 2) * .4)[:, None]); c = lerp(c, hx('#1d1412'), (ss(-.45, .05, JZ + 2.75 + .075 * (JY + 14)) * .95)[:, None]); c = lerp(c, hx('#7a3330'), (ss(.6, .9, jk.n[:, 2]) * ss(1.9, 1.2, JX) * ss(-22.5, -20.5, JY))[:, None]); jk.c = c; jk.shade(j, 1.0, (.5, .42, .44), .1)
    tg = lock([V(0, -9, -2.7), V(0, -15, -2.35), V(0, -20.8, -2.35)], [1.6, 1.75, 1.0], [.45, .45, .30], (0, 0, 1), 6, .1, 8); tg.paint(hx('#a34e48')); up_t = teeth([(1.55, -23.3, -2.0, -2.1, .46), (.45, -24.7, -2.2, -.85, .28), (2.0, -19.5, -2.3, -.85, .5), (2.3, -17.0, -2.3, -1.15, .65), (2.6, -14.9, -2.3, -.8, .6)], 0, 0); lo_t = teeth([(1.05, -22.6, -2.7, 1.75, .40), (.40, -23.7, -2.8, .7, .26), (1.55, -18.2, -2.7, .75, .45), (1.9, -15.8, -2.8, .9, .55)], 0, 0)
    EY = [e for s in (-1, 1) for e in beye((s * 3.10, -12.75, 2.45), 1.42, (s * .60, -1, -.02), '#d08c1c', .36)]
    RD = {'neck': 0}; hw = lambda s: (lambda o: o)(solo(G, 'head', s.p))
    for e in [q] + EY + up_t: place(e, HM, HT); e.normals() if e.n is None else 0
    for e in [jk, tg] + lo_t: place(e, HM, HT); e.normals() if e.n is None else 0
    A = [b.name for b in G.arm.data.bones]; WH = solo(G, 'head', q.p); L_ = (q.p - HT) @ HM / .01; back = ss(-7.0, 1.5, L_[:, 1]) * ss(7.5, 5.5, L_[:, 2]); WH[A.index('neck')] = back * .75; WH[A.index('head')] = 1 - back * .75
    for s, nm in ((1, 'ear.L'), (-1, 'ear.R')): e = ss(5.6, 8.2, L_[:, 2]) * (np.sign(L_[:, 0]) == s) * ss(-12, -9, L_[:, 1]); WH[:, :] *= 1 - e; WH[A.index(nm)] += e
    parts += [(q, WH)] + [(e, solo(G, 'head', e.p)) for e in up_t] + [(e, solo(G, 'eye.' + ('L' if i < 0 else 'R') if False else 'head', e.p)) for i, e in enumerate(EY)] + [(e, solo(G, 'jaw', e.p)) for e in [jk, tg] + lo_t]
    loc = lambda P: (P - HT) @ HM / .01
    def hflow(P, N): l = loc(P); d = np.stack([np.sign(l[:, 0]) * (.35 + .25 * ss(1, -3, l[:, 2])), l[:, 0] * 0 + 1, -.15 - .9 * ss(3, -2, l[:, 2]) * ss(-14, -8, l[:, 1])], 1); return d @ HM.T
    addh = lambda *a, **o: parts.append(coat(q, WH, R, *a, **o))
    addh(170, lambda p, n: (lambda l: ss(3.2, 4.4, np.abs(l[:, 0])) * ss(-3.0, -2.2, l[:, 2] - .35 * (l[:, 1] + 8)) * ss(-11.5, -9.0, l[:, 1]) * ss(4.6, 3.0, l[:, 2]))(loc(p)), hflow, lambda P: .045 + .030 * ss(-9, -4, loc(P)[:, 1]), .0145, lambda P, N, c: lerp(c * 1.1, DARK, (R.uniform(0, 1, len(P)) < .22)[:, None] * .6), lift=.36, mids=2, sink=.006, soft=.7)      # the cheeks
    addh(190, lambda p, n: (lambda l: ss(-20, -16, l[:, 1]) * ss(-8.5, -11, l[:, 1]) * ss(-2.6, -1.8, l[:, 2]) * ss(1.1, .9, np.abs(np.linalg.norm((l * V(np.nan, 1, 1) if False else np.stack([np.abs(l[:, 0]) - 3.75, l[:, 1] + 13.6, (l[:, 2] - 2.5) * 1.3], 1)), axis=1) < 2.3)))(loc(p)), lambda P, N: (lambda l: np.stack([np.sign(l[:, 0]) * .12, l[:, 0] * 0 + 1, -.20 + .25 * ss(2, 4, l[:, 2])], 1) @ HM.T)(loc(P)), lambda P: .016 + .012 * ss(-17, -10, loc(P)[:, 1]), .0085, dark(.25, 1.1), lift=.10, sink=.0025, soft=.9, thick=.2)       # the face, short and close
    addh(120, lambda p, n: (lambda l: ss(-11, -9, l[:, 1]) * (1 - ss(3.4, 4.2, np.abs(l[:, 0])) * ss(-7, -8, l[:, 1])) * ss(3.0, 4.5, l[:, 2]) * ss(6.4, 5.8, l[:, 2]))(loc(p)), hflow, .036, .0115, dark(.5, 1.1), lift=.18, sink=.004)       # the crown
    addh(34, lambda p, n: (lambda l: ss(6.0, 6.6, l[:, 2]) * ss(9.5, 8.5, l[:, 2]) * ss(-.2, -.6, n[:, 1]))(loc(p)), lambda P, N: np.stack([np.sign(P[:, 0]) * .55, P[:, 0] * 0 - .1, P[:, 0] * 0 + 1], 1), .036, .010, lambda P, N, c: np.broadcast_to(CREAM, P.shape) * .95, lift=.10, sink=.003)      # in the ears
    # ---- his ways of going
    GW, GT, GR = dict(S=.44, beta=.62, h=.075, hh=.8), dict(S=.60, beta=.46, h=.12, hh=.8), dict(S=.88, beta=.30, h=.17, hh=1.1, hc=(24, -34, 60), fc=(16, -40, 80))
    def walk(p): w = TWO * p; return {'loc': (0, 0, -.022 - .008 * math.cos(2 * w)), 'pitch': 1.2 * math.sin(2 * w), 'roll': 1.6 * math.sin(w), 'hips_yaw': 3 * math.sin(w), 'chest_yaw': -3 * math.sin(w), 'neck': 15 + 3 * math.sin(2 * w + .6), 'head': -5 - 3 * math.sin(2 * w + .6), 'wag': 6 * math.sin(w), 'tail': 2 * math.sin(2 * w), 'tail2': 4 * math.sin(2 * w - 1), 'legs': {n: G.step(n, p + o, GW) for n, o in (('hL', 0), ('fL', .25), ('hR', .5), ('fR', .75))}}
    def trot(p): w = TWO * p; return {'loc': (0, 0, -.028 + .016 * math.sin(2 * w + .5)), 'pitch': 1 * math.sin(2 * w), 'hips_yaw': 4 * math.sin(w), 'chest_yaw': -3 * math.sin(w), 'neck': 10 + 2 * math.sin(2 * w), 'head': -2 - 2 * math.sin(2 * w), 'jaw': 5, 'wag': 5 * math.sin(w), 'tail': 12 + 4 * math.sin(2 * w), 'tail2': 6 + 6 * math.sin(2 * w - 1), 'legs': {n: G.step(n, p + o, GT) for n, o in (('hL', 0), ('fR', .03), ('hR', .5), ('fL', .53))}}
    def run(p): w = TWO * p; fl = math.cos(w - TWO * .92); return {'loc': (0, 0, -.045 + .045 * math.sin(w - TWO * .30)), 'pitch': 5 * math.sin(w - TWO * .55), 'hips': -15 * fl - 2, 'chest': 8 * fl, 'neck': 10 - 6 * fl + 4 * math.sin(w - TWO * .5), 'head': -8 + 3 * fl, 'jaw': 9 + 3 * math.sin(w), 'ears': 30, 'tail': 42 + 8 * math.sin(w), 'tail2': 14 + 10 * math.sin(w - 1.2), 'wag': 3 * math.sin(w), 'legs': {n: G.step(n, p + o, GR, .06 if n[0] == 'h' else -.05) for n, o in (('hL', 0), ('hR', .11), ('fL', .47), ('fR', .60))}}
    def idle(p): w = TWO * p; b = .5 - .5 * math.cos(3 * w); return {'loc': (0, 0, -.004 * b), 'chest': .8 * b, 'neck': 8 + 2 * math.sin(w) + 1.0 * b, 'neck_yaw': 9 * math.sin(w), 'head': 0 + 2 * math.sin(2 * w), 'head_yaw': 8 * math.sin(w - .5), 'jaw': 2 * b, 'ears': 14 * max(0, math.sin(2 * w + 1)) ** 6, 'wag': 5 * math.sin(w), 'tail': 2 * math.sin(2 * w), 'tail2': 4 * math.sin(2 * w - 1)}
    def windup(p):      # he sinks on his haunches, the head low and level, the teeth bare, and gathers
        k = K(p, (0, 0), (.45, 1), (1, 1.08)); t = math.sin(p * 40) * .6 * ss(.4, .6, p); L = lambda n: G.legs[n]['J'][3]; return {'loc': (0, .085 * k, -.135 * k), 'pitch': 5 * k, 'hips': -7 * k, 'neck': 35 * k + t, 'head': -30 * k - t, 'jaw': 22 * k + t, 'ears': 46 * k, 'tail': 14 * k, 'tail2': 26 * k, 'wag': 3 * math.sin(p * 9), 'legs': {'hL': ('w', L('hL')[0] - .03 * k, L('hL')[1], -4 * k, 0), 'hR': ('w', L('hR')[0] + .05 * k, L('hR')[1], -10 * k, 0), 'fL': ('w', L('fL')[0] - .05 * k, L('fL')[1], 6 * k, 0), 'fR': ('w', L('fR')[0] + .04 * k, L('fR')[1], -6 * k, 0)}}
    def attack(p):      # the leap: from the haunches up and out, the jaws wide, shut at the half, down on the forefeet
        L = lambda n: G.legs[n]['J'][3]
        def fr(n, a): y, z = L(n); return ('w', y - .02 + K(p, (0, -.03), (.10, .02), (.36, -.60 + a), (.56, -.50 + a * .5), (.70, -.24), (1, .02)), z + K(p, (0, 0), (.10, .10), (.34, .74 + a), (.52, .44), (.66, 0), (1, 0)), K(p, (0, 0), (.2, -50), (.42, 18), (.66, 8), (1, 0)), K(p, (0, 0), (.15, 40), (.40, 6), (.62, -10), (.68, 0), (1, 0)))
        def hi(n, a): y, z = L(n); return ('w', y + K(p, (0, .02), (.22, .05), (.42, .30 + a), (.62, .06), (.76, -.10), (1, 0)), z + K(p, (0, 0), (.20, 0), (.42, .30), (.60, .20), (.76, 0), (1, 0)), K(p, (0, -6), (.22, -46), (.42, -66), (.62, -30), (.76, 14), (1, 0)), K(p, (0, 0), (.2, 34), (.42, 66), (.62, 20), (.76, 0), (1, 0)))
        return {'loc': (0, K(p, (0, .085), (.2, -.12), (.5, -.26), (.78, -.16), (1, 0)), K(p, (0, -.14), (.20, .06), (.42, .30), (.64, .03), (.78, -.10), (1, 0))), 'pitch': K(p, (0, 5), (.18, -25), (.42, -10), (.66, 13), (.84, 3), (1, 0)), 'hips': K(p, (0, -7), (.22, 14), (.44, 9), (.70, -13), (1, 0)), 'chest': K(p, (0, 0), (.25, -8), (.5, -2), (.7, 6), (1, 0)), 'neck': K(p, (0, 35), (.22, 6), (.42, -10), (.54, 18), (.70, 14), (1, 8)), 'head': K(p, (0, -30), (.25, -10), (.42, -22), (.52, 14), (.7, -2), (1, 0)), 'head_roll': K(p, (0, 0), (.40, 6), (.54, 20), (.72, -12), (1, 0)), 'head_yaw': K(p, (.48, 0), (.58, 12), (.72, -10), (1, 0)), 'jaw': K(p, (0, 22), (.22, 36), (.44, 46), (.53, 3), (.74, 5), (1, 0)), 'ears': K(p, (0, 46), (.6, 50), (1, 0)), 'tail': K(p, (0, 14), (.3, 46), (.7, 30), (1, 0)), 'tail2': K(p, (0, 26), (.3, 10), (.7, 34), (1, 0)), 'legs': {'fL': fr('fL', 0), 'fR': fr('fR', .05), 'hL': hi('hL', 0), 'hR': hi('hR', .05)}}
    def hit(p): k = K(p, (0, 0), (.25, 1), (1, 0)); return {'loc': (0, .07 * k, -.05 * k), 'pitch': -4 * k, 'roll': 6 * k, 'chest_yaw': 8 * k, 'neck': 8 - 4 * k, 'neck_yaw': 26 * k, 'head_yaw': 14 * k, 'head_roll': 14 * k, 'jaw': 22 * k, 'ears': 50 * k, 'tail': -14 * k, 'tail2': -20 * k}
    def death(p):
        a, f = K(p, (0, 0), (.16, 1), (.34, 0)), K(p, (.14, 0), (.62, 1)); L = lambda n, *d: ('fk', *(q * f for q in d)); return {'loc': (.12 * f, .04 * a, -.45 * f), 'roll': 95 * f + 6 * a, 'pitch': -5 * a, 'hips': -6 * f, 'chest_yaw': 6 * f, 'neck': 8 + 16 * f, 'neck_yaw': -14 * f + 10 * a, 'head': 6 * f, 'head_yaw': -6 * f, 'jaw': 24 * a + 10 * f, 'ears': 30 * f, 'tail': 10 * f, 'tail2': 8 * f, 'wag': -12 * f, 'legs': {'fL': L('fL', 22, -30, 14, 30), 'fR': L('fR', -6, -22, 10, 24), 'hL': L('hL', -14, 26, -22, 34), 'hR': L('hR', 8, 14, -16, 30)} if f > .02 else {}}
    def howl(p): k = K(p, (0, 0), (.22, 1), (.80, 1), (1, 0)); v = math.sin(p * 60) * k; return {'loc': (0, .03 * k, -.01 * k), 'pitch': -3 * k, 'chest': -6 * k, 'neck': 8 - 46 * k + .5 * v, 'head': -34 * k + .4 * v, 'jaw': K(p, (.12, 0), (.26, 15), (.76, 13), (.9, 0)) + .5 * v, 'ears': 34 * k, 'tail': -4 * k, 'tail2': -4 * k}
    CLIPS = [('idle', 72, idle, True), ('walk', 24, walk, True), ('trot', 16, trot, True), ('run', 12, run, True), ('windup', 20, windup, False), ('attack', 20, attack, False), ('hit', 10, hit, False), ('death', 26, death, False), ('howl', 90, howl, False)]; SET = {'death': dict()}
for q, _ in parts:
    if q.n is None: q.normals()
al, A, W = bind(G, parts)
for nm, n, fn, lp in CLIPS: G.clip(nm, n, fn, lp)
for nm, o in SET.items(): G.settle(nm, al.p, A, W, **o)
G.check(al.p, A, W, None); export(G, OUT)
