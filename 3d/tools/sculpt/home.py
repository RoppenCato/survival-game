"""blender -b --factory-startup -P tools/sculpt/home.py -- data/ch1village names|all : what fills a house (Robin, 2026-12-27: the inside of the houses
"look a bit plain and empty ... the square and empty feeling"): screens that part a hall into rooms, curtains, long woven bands for the walls, laid tables,
corners full of things, furs, rushes on the floor, a loft's hay and ladder, lamps, food under the beams. Metres, z up, the front toward -y. All of it is mine."""
import sys, os, ast; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ALL = 'iScreen_1,iScreen_2,iCurtain_1,iCurtain_2,iBand_1,iBand_2,iBand_3,iRush_1,iRush_2,iHay_1,iLadder,iSpread_1,iSpread_2,iNook_1,iNook_2,iNook_3,iNook_4,iFurs_1,iFurs_2,iFurs_3,iHide_1,iHide_2,iLamp,iBrace,iFood_1,iFood_2,iFood_3,iPlay,iKerb,iTools'
if sys.argv[-1] == 'all': sys.argv[-1] = ALL
from village_kit import *
for f_ in ('village.py', 'village_in.py'):          # the helpers of the other scripts, without the things they make
    T_ = ast.parse(open(os.path.join(HERE, f_), encoding='utf8').read()); exec(compile(ast.Module([n for n in T_.body if isinstance(n, ast.FunctionDef)], []), f_, 'exec'))
WITHY = ['#8a6b47', '#7c5d3c', '#97784f', '#6f5437']; STRAW = ['#c9ab62', '#b8974f', '#d6bd7c', '#a88a48']; PI2 = 2 * math.pi
_sheet = sheet
def sheet(P, C, th=.008): return _sheet(P, np.broadcast_to(np.asarray(C, float), P.shape).copy(), th)
def grid(m, n): return np.meshgrid(np.linspace(0, 1, m), np.linspace(0, 1, n), indexing='ij')
def cloth(f, m, n, col, th=.008): u, v = grid(m, n); return sheet(f(u, v), col(u, v), th)
def bands(v, base, L):
    c = np.broadcast_to(hx(base), v.shape + (3,)).copy()
    for a, b, k in L: c[(v >= a) & (v < b)] = hx(k)
    return c
def weave(c, u, v, k=1.0): return np.clip(c * (.82 + .24 * noise(u * 40 * k, v * 14) + .10 * noise(u * 6, v * 70))[..., None], 0, 1)
def straws(n, R, at, ln, wid, cols=STRAW, flat=True):
    """loose straws, each lying its own way"""
    P = np.array([at() for _ in range(n)]); a = R.uniform(0, PI2, n); D = np.stack([np.cos(a), np.sin(a), R.uniform(-.02, .05, n) if flat else R.uniform(-.7, .5, n)], 1); N = np.tile(V(0, 0, 1), (n, 1)); c = np.array([hx(cols[R.randint(len(cols))]) for _ in range(n)]) * R.uniform(.75, 1.15, n)[:, None]; k = cards(P, D, N, wid, ln * R.uniform(.5, 1.2, n), np.clip(c, 0, 1), 0, .15, 1.05); return k
def coil(c, r, seed, cc='#a98a5c', n=5): R = np.random.RandomState(seed); c = V(*c); return [cord([c + V(math.cos(a) * r * (1 - .05 * i), math.sin(a) * r * (1 - .05 * i), .016 + i * .026 + .004 * math.sin(a * 2 + i)) for a in np.linspace(0, PI2, 22)], .015, cc) for i in range(n)]
def garland(c, d, r, h, seed): c, d = V(*c), unit(d); return [cord([c + d * math.sin(a) * r + V(0, 0, -h / 2 + math.cos(a) * h / 2) + V(.012 * i, -.012 * i, 0) for a in np.linspace(0, PI2, 22)], .013, '#a98a5c') for i in range(4)]
def handle(a, b, r=.017): return log(a, b, r, r * .85, PL, None, 7, 5, .02)
# ================================================================ screens: a hall is parted with them
def screenframe(top):
    L = [timber((s * .955, 0, -.02), (s * .955, 0, 2.12), .115, .105, (0, -1, 0), OAK, .016) for s in (-1, 1)] + [timber((-.93, 0, top), (.93, 0, top), .085, .06, (0, -1, 0), OAK, .012), timber((-.93, 0, .10), (.93, 0, .10), .10, .07, (0, -1, 0), OAK, .012)]
    for s in (-1, 1):
        L += knot((s * .955, -.056, .55), (s * .955, -.056, 1.75), .085, (0, -1, 0), '#b8925f', .28, 11) + knot((s * .955, .056, .55), (s * .955, .056, 1.75), .085, (0, 1, 0), '#b8925f', .28, 11)
        L += [lathe([(.060, 0), (.070, .015), (.066, .045), (.034, .060), (.044, .080), (.056, .120), (.050, .160), (.028, .192), (.001, .20)], 14, lambda A, z, i: hx('#86603c') * (.8 + .3 * noise(np.cos(A) * 3, np.sin(A) * 3, z * 20))[:, None], (s * .955, 0, 2.11))]
    return L
if want('iScreen_1'):          # woven of withies between two carved posts
    L = screenframe(1.86); R = np.random.RandomState(4); X = np.linspace(-.84, .84, 9)
    for i, x in enumerate(X): L.append(log((x, 0, .08), (x + R.uniform(-.01, .01), 0, 1.88), .016, .013, DARK, 50 + i, 6, 4, .04))
    for j in range(39):
        z = .165 + j * .043; P = [V(-.90, 0, z)] + [V(x, (.021 if (i + j) % 2 else -.021), z + R.uniform(-.006, .006)) for i, x in enumerate(X)] + [V(.90, 0, z)]; L.append(tube(P, [R.uniform(.016, .022)], 5, 18, hx(WITHY[R.randint(4)]) * R.uniform(.88, 1.15)))
    add('iScreen_1', L, .03, share=.2)
if want('iScreen_2'):          # of boards, a striped blanket thrown over it
    L = screenframe(1.90); R = np.random.RandomState(6)
    for i in range(7): x = -.78 + i * .26; L.append(plank((x, 0, .12), (x, 0, 1.88), .262, .034, (0, -1, 0), PL, 1, 6))
    def f(u, v): s = (v - .56) * 1.9; x = -.18 + (u - .5) * .92 * (1 + .03 * np.sin(s * 5)); o = .052 + .014 * np.sin(u * 22 + 2 * s) * np.clip(np.abs(s) * 2, 0, 1); a = np.clip(s / .06, -1, 1); return np.stack([x, np.sin(a * math.pi / 2) * o, 1.945 + .012 * np.cos(a * 1.5) - np.maximum(np.abs(s) - .05, 0)], -1)
    L.append(cloth(f, 30, 44, lambda u, v: weave(bands(v, '#cdbb93', [(.0, .05, RED), (.07, .09, BLUE), (.16, .22, RED), (.25, .27, BLUE), (.40, .46, OCHRE), (.60, .66, OCHRE), (.78, .80, BLUE), (.84, .90, RED), (.93, .95, BLUE)]), u, v), .012)); L += fringe(lambda t: f(np.array(t), np.array(0.0)), 26, .07, BONE, (0, -.05, -1), 3) + fringe(lambda t: f(np.array(t), np.array(1.0)), 26, .07, BONE, (0, .05, -1), 5)
    add('iScreen_2', L, .03, share=.22)
# ================================================================ curtains, their rod at 2.06
CUR = ([(.0, .03, '#5d2b23'), (.10, .115, OCHRE), (.60, .61, OCHRE), (.64, .72, BONE), (.75, .76, OCHRE), (.86, .92, BLUE), (.95, .96, OCHRE)], '#8c3a2c')
def rod(W): return [log((-W / 2 - .10, 0, 2.06), (W / 2 + .10, 0, 2.06), .017, .017, PL, 7, 8, 5, .03)] + [ball((s * (W / 2 + .11), 0, 2.06), .027, 3, hx('#7a5a3a'), 9, 6, .03, 0) for s in (-1, 1)]
if want('iCurtain_1'):
    W = 1.5; f = lambda u, v: np.stack([(u - .5) * W, .052 * np.sin(u * 42 + .8 * np.sin(u * 9)) * (.55 + .45 * v), 2.05 - v * 1.96 - .015 * np.abs(np.sin(u * 21)) * v], -1); L = rod(W) + [cloth(f, 70, 22, lambda u, v: weave(bands(v, CUR[1], CUR[0]), u, v), .010)] + [ring((x, 0, 2.06), .027, .005, '#a9803d', (1, 0, 0), 5, 10) for x in np.linspace(-.7, .7, 9)]; add('iCurtain_1', L, .03, share=.22)
if want('iCurtain_2'):          # drawn to the two sides and tied
    W = 1.5; L = rod(W)
    for s in (-1, 1):
        w = lambda v: .19 + .17 * ss(.30, .0, v) - .085 * np.exp(-((v - .52) / .09) ** 2) + .05 * ss(.6, 1, v)
        def f(u, v, s=s): return np.stack([s * (W / 2 - (1 - u) * 2 * w(v) * .98 - .012), .048 * np.sin(u * 22 + s) * (.5 + .5 * v) * (1 - .55 * np.exp(-((v - .52) / .08) ** 2)), 2.05 - v * 1.96], -1)
        L.append(cloth(f, 30, 26, lambda u, v: weave(bands(v, CUR[1], CUR[0]), u, v), .010)); zc = 2.05 - .52 * 1.96; xc = s * (W / 2 - .115); L.append(cord([V(xc + math.cos(a) * .125, math.sin(a) * .066, zc + .015 * math.sin(a)) for a in np.linspace(0, PI2, 16)], .012, '#d2b06a')); L += [ring((s * (W / 2 - k), 0, 2.06), .027, .005, '#a9803d', (1, 0, 0), 5, 10) for k in np.linspace(.04, .66, 5)]
    add('iCurtain_2', L, .03, share=.22)
# ================================================================ the long woven bands that ran round a hall's walls; two metres, one after the other
def bandcloth(name, ground_, draw, seed):
    H, W = .58, 2.0; f = lambda u, v: np.stack([(u - .5) * W, -.028 - .012 * np.sin(u * PI2 * 3 + seed) * v - .010 * v, -.02 - .045 * np.sin(u * math.pi * 4) ** 2 * (1 - .55 * v) - v * H], -1); at = surface(f, 0, 0); L = [cloth(f, 44, 12, lambda u, v: weave(np.broadcast_to(hx(ground_), u.shape + (3,)), u * 2, v), .010)]
    def flat(x, y, lift): p, n = at(np.asarray(x) / W + .5, np.asarray(y) / H, 0.0); n = np.where((n[:, 1] > 0)[:, None], -n, n); return p + n * lift, n
    def pen(poly, c, top=0): L.append(patch([(min(max(x, -W / 2), W / 2), y) for x, y in poly], lambda x, y: flat(x, y, .0072 + .0022 * top), c, .07, .16, seed + len(L)))
    for a, b, c in ((.0, .045, '#5d2b23'), (.05, .062, OCHRE), (.505, .517, OCHRE), (.525, .575, '#5d2b23')): band(pen, -W / 2, W / 2, a, b, c)
    draw(pen, H, W); L += [stud((x, -.02, -.018), (0, -1, 0), .012, .03, '#6b4a30') for x in (-.99, -.5, 0, .5, .99)] + fringe(lambda t: f(np.array(t), np.array(1.0)), 46, .06, BONE, (0, -.05, -1), seed, .0055); s = join(L); s.p[:, 1] = np.minimum(s.p[:, 1], -.002); add(name, s, .025, .28, None, share=.4)
if want('iBand_1'):          # ships one after the other
    def b1(pen, H, W):
        for x, s, c in ((-.68, .40, RED), (-.02, .46, '#d9b770'), (.66, .40, BLUE)): shipmotif(pen, x, .47, s, '#4a3526', RED if c != RED else BONE, c)
        for x in (-.36, .33): birdmotif(pen, x, .16, .15, '#3a3330', '#5c5550')
    bandcloth('iBand_1', '#cdb98f', b1, 1)
if want('iBand_2'):          # riders and trees
    def b2(pen, H, W):
        for x, c, r in ((-.70, BONE, RED), (.02, '#a8553c', OCHRE), (.68, '#d5c39c', BLUE)): horsemotif(pen, x, .425, .37, c, 1, r)
        for x in (-.34, .37): treemotif(pen, x, .49, .40, '#8a9a58', OCHRE)
    bandcloth('iBand_2', '#35454f', b2, 2)
if want('iBand_3'):          # lozenges
    def b3(pen, H, W):
        for i in range(8):
            x = -W / 2 + (i + .5) * W / 8
            for k, (a, c) in enumerate(((.118, BONE if i % 2 else OCHRE), (.082, '#33424d'), (.046, OCHRE if i % 2 else BONE))): pen([(x - a, .283), (x, .283 + a * 1.55), (x + a, .283), (x, .283 - a * 1.55)], c, k)
        zig(pen, -W / 2, W / 2, .068, .035, 20, BONE, '#33424d')
    bandcloth('iBand_3', '#87382b', b3, 3)
# ================================================================ rushes and straw on the floor: no edge to them
for k in (1, 2):
    if want('iRush_%d' % k):
        R = np.random.RandomState(20 + k); at = lambda: (lambda a, r: V(math.cos(a) * r * 1.35 * (1 + .25 * math.sin(a * 3 + k)), math.sin(a) * r * .85, .012 + R.uniform(0, .022)))(R.uniform(0, PI2), R.uniform(0, 1) ** .62); L = [straws(520, R, at, .24, .011), straws(120, R, at, .16, .016, ['#7f8a4a', '#94934f', '#a88a48'])]; add('iRush_%d' % k, L, .03, .0, shadow=False, share=.45)
if want('iHay_1'):          # hay in the loft, hanging out over the edge (the edge is at y=0, the loft behind it)
    R = np.random.RandomState(31); f = Field((-1.15, -.30, -.12), (1.15, 1.45, .95), .045); f.ell((-.25, .72, .22), (.80, .62, .48)); f.ell((.55, .62, .12), (.55, .60, .34), .2); f.ell((-.75, .55, .08), (.40, .52, .28), .2); f.push(lambda X, Y, Z: .11 * (fbm(X * 4, Y * 4, Z * 5) - .5)); f.halve(2, 0.0, 1); s = f.mesh(1500); s.normals(); s.c = np.clip(lerp(hx('#8d7440'), hx('#cdb16a'), noise(s.p[:, 0] * 16, s.p[:, 1] * 16, s.p[:, 2] * 26)[:, None]), 0, 1); L = [s]; ix = R.randint(0, len(s.p), 900); D = np.stack([R.normal(0, 1, 900), R.normal(-.25, 1, 900), R.normal(-.25, .6, 900)], 1); D /= np.linalg.norm(D, axis=1, keepdims=True); L.append(cards(s.p[ix], D, s.n[ix], .012, R.uniform(.10, .24, 900), np.array([hx(STRAW[i]) for i in R.randint(0, 4, 900)]) * R.uniform(.8, 1.12, 900)[:, None], 0, .15, 1.05))
    n = 150; P = np.stack([R.uniform(-.85, .85, n), R.uniform(-.02, .10, n), R.uniform(.0, .10, n)], 1); D = np.stack([R.normal(0, .25, n), R.uniform(-.7, -.2, n), R.uniform(-1.0, -.3, n)], 1); L.append(cards(P, D, np.tile(V(0, -1, .3), (n, 1)), .012, R.uniform(.14, .32, n), np.array([hx(STRAW[i]) for i in R.randint(0, 4, n)]), 0, .15, 1.05)); add('iHay_1', L, .05, share=.25)
if want('iLadder'):          # up to a loft 2.8 above the floor: its foot at y=-1.05, its head over y=0
    a, b = V(0, -1.02, 0), V(0, -.02, 3.25); L = [log(a + V(s * .25, 0, 0), b + V(s * .22, 0, 0), .040, .032, PL, 60 + s, 9, 8, .04) for s in (-1, 1)]
    for i in range(9): p = lerp(a, b, (i + .7) / 9.6); L.append(log(p - V(.30, 0, 0), p + V(.30, 0, 0), .021, .019, PL, 70 + i, 7, 3, .03))
    add('iLadder', L, .03)
# ================================================================ a table laid: things on a top at z=0, a metre and a quarter by a half
if want('iSpread_1'):
    L = []; L += loaf((-.42, .10, 0), .115, 3) + loaf((-.24, .15, 0), .085, 5) + crock((.10, .13, 0), .080, 'jug', '#6b5443') + crock((.26, .02, 0), .040, 'cup', '#a88a62') + crock((-.05, -.08, 0), .040, 'cup', '#96774e')
    for x, y, c in ((-.45, -.14, '#8a6a3e'), (.42, -.12, '#a5733f'), (.46, .14, '#b5a06a')): L += bowl((x, y, 0), .088, .55, '#8a6844', c); L += [tube([V(x + .04, y - .02, .045), V(x + .09, y - .05, .08), V(x + .15, y - .07, .10)], [.012, .006, .006], 6, 4, hx('#b8966a'), cap=True)]
    L += [board((-.20, -.13, .010), (.02 + .12, -.17, .010), .15, .018, (0, 0, 1), DARK, 5, 2)]; ch = ball((-.06, -.15, .058), (.075, .062, .040), 8, hx('#dcb863'), 14, 8, .05, 0); L += [ch, board((.06, -.13, .024), (.13, -.18, .024), .020, .005, (0, 0, 1), ['#8a9298'], 3, 2, crack=0, taper=.3)] + horn((.20, -.20, .036), (.9, .2, -.02), (-.2, .9, .15), .25, .031, 5); add('iSpread_1', L, .02, share=.3)
if want('iSpread_2'):          # work left lying: fish to clean, a knife, onions, a pot, a lamp of soapstone
    R = np.random.RandomState(9); L = [board((-.52, .02, .012), (-.02, .0, .012), .26, .022, (0, 0, 1), PL, 4, 3)]
    for i in range(3): x = -.42 + i * .14; b = tube([V(x - .02, .11, .042), V(x, .03, .045), V(x + .01, -.06, .040), V(x + .015, -.115, .034)], [.010, .030, .024, .006], 9, 9, lambda t, a, p: lerp(hx('#5f6f76'), hx('#cfd3cb'), ss(.2, -.5, np.sin(a))[:, None])); L += [b, sheet(np.array([[V(x + .015, -.11, .036), V(x + .015, -.11, .038)], [V(x - .012, -.155, .036), V(x + .046, -.155, .036)]]), hx('#5f6f76'), .004)]
    L += [log((.06, -.10, .012), (.15, -.14, .012), .011, .011, DARK, None, 7, 1, .02), board((.06, -.10, .012), (-.06, -.05, .012), .022, .005, (0, 0, 1), ['#8a9298'], 3, 2, crack=0, taper=.3)] + crock((.30, .10, 0), .095, 'jar', '#8a5b3f') + bowl((.16, .14, 0), .085, .5, '#7a5a3a', '#cdbf9a')
    for i in range(7): a = i * .9; L.append(ball((.44 + .055 * math.cos(a) * (i > 0), -.08 + .055 * math.sin(a) * (i > 0), .030), (.030, .030, .027), i, hx(['#b8793a', '#a5642e', '#d3b98a'][i % 3]), 9, 6, .05, 0))
    add('iSpread_2', L, .02, share=.3)
# ================================================================ corners: the corner is at (0, 0), the things stand out from it toward -x and -y
if want('iNook_1'):          # sacks, a tub, a basket, a rope
    L = sack((-.36, -.34, 0), .27, .62, 3) + sack((-.92, -.32, 0), .24, .52, 7, '#a8956f') + sack((-.40, -.92, 0), .23, .50, 9, '#bfae88', False, mouth='#c9ab62') + sack((-.66, -.40, .40), .20, .36, 12, '#ad9a74', lean=(.10, 0)) + basket((-.92, -.86, 0), .21, .26, seed=5, handle=True); L += [ball((-.92 + math.cos(a) * .10, -.86 + math.sin(a) * .10, .25), .058, i, hx(['#a03a28', '#c08a35', '#8f9a45'][i % 3]), 9, 6, .05, 0) for i, a in enumerate(np.arange(6) * 1.05)] + coil((-1.32, -.36, 0), .20, 4); add('iNook_1', L, .035, share=.25)
if want('iNook_2'):          # what is used out of doors, leaned in the corner: spear, oars, rake, a net over a keg
    L = [handle((-.60, -.20, 0), (-.16, -.12, 2.25), .017), board((-.16, -.12, 2.20), (-.115, -.112, 2.46), .050, .010, (0, -1, 0), ['#7c858a'], 3, 2, crack=0, taper=.2)]
    for x0, y0, x1, y1, s in ((-.20, -.62, -.12, -.16, 1), (-.22, -.88, -.12, -.30, 2)): a, b = V(x0, y0, 0), V(x1, y1, 2.35); d = unit(b - a); L += [log(a + d * .75, b, .024, .020, PL, s, 8, 6, .02), board(a, a + d * .85, .135, .024, (1, 0, 0), PL, s, 5, taper=.55)]
    a, b = V(-.86, -.22, 0), V(-.50, -.12, 1.65); L += [handle(a, b, .016), timber(b - V(.22, 0, .02), b + V(.22, 0, .02), .045, .035, (0, -1, 0), OAK, .008)] + [peg(b + V(-.19 + i * .063, -.005, .01), (0, -.5, 1), .008, .09) for i in range(7)]
    L += [lathe([(.001, 0), (.20, 0), (.235, .22), (.215, .52), (.195, .53), (.19, .47), (.001, .47)], 20, lambda A, z, i: hx('#86623f') * (.78 + .30 * noise(np.round(A * 3.2) * 7, z * 3) + .10 * noise(A * 9, z * 30))[:, None], (-.62, -.66, 0))] + [ring((-.62, -.66, z), r, .011, '#5a4632', (0, 0, 1), 5, 22) for z, r in ((.09, .224), (.40, .228))]
    R = np.random.RandomState(4)
    for i in range(16): t = i / 15; P = [V(-.62 + math.cos(t * 5 + q * .9) * (.10 + .15 * q) * (1 + .1 * math.sin(i)), -.66 + math.sin(t * 5 + q * .9) * (.10 + .15 * q), .54 - (.0 if q < 1 else (q - 1) * .24) + R.uniform(-.01, .02)) for q in (0, .6, 1.05, 1.5, 2.2)]; L.append(cord(P, .006, ['#8f7f5c', '#7d6e50'][i % 2]))
    L += [log((-.62 + .22 * math.cos(a), -.66 + .22 * math.sin(a), .50), (-.62 + .27 * math.cos(a), -.66 + .27 * math.sin(a), .47), .026, .022, ['#c9a56b'], i, 7, 1, .02) for i, a in enumerate((3.4, 4.0, 4.7, 5.3))]; add('iNook_2', L, .035, share=.25)
if want('iNook_3'):          # a tall crock, jars on a chest of boards, a bucket, a besom
    L = [timber((-.98, -.30, .36), (-.12, -.30, .36), .46, .035, (0, 0, 1), OAK, .012)] + [plank((-.95, -.30 + s * .20, .18), (-.15, -.30 + s * .20, .18), .32, .026, (0, -1, 0), PL, 1, 4) for s in (-1, 1)] + [plank((x, -.48, .18), (x, -.12, .18), .32, .026, (1, 0, 0), PL, 0, 2) for x in (-.93, -.17)]
    L += crock((-.30, -.26, .378), .115, 'jar', '#8a5b3f') + crock((-.56, -.30, .378), .090, 'jug', '#6b5443') + crock((-.80, -.26, .378), .105, 'jar', '#9b7650') + bowl((-.66, -.42, .378), .070, .5, '#7a5a3a', '#cdbf9a') + crock((-.36, -.80, 0), .20, 'jar', '#7b563c')
    L += [lathe([(.001, 0), (.125, 0), (.150, .26), (.138, .26), (.118, .03), (.001, .03)], 16, lambda A, z, i: hx('#94704a') * (.78 + .30 * noise(np.round(A * 2.6) * 7, z * 3))[:, None], (-.78, -.80, 0)), cord([V(-.78 + math.cos(a) * .148, -.80, .25 + math.sin(a) * .15) for a in np.linspace(0, math.pi, 12)], .008, '#8a7450')] + [ring((-.78, -.80, z), r, .008, '#5a4632', (0, 0, 1), 5, 18) for z, r in ((.05, .131), (.20, .147))]
    R = np.random.RandomState(8); a, b = V(-.10, -1.10, .34), V(-.09, -.96, 1.45); L += [handle(a, b, .014)]; n = 60; L.append(cards(np.tile(a + V(0, 0, .05), (n, 1)), np.stack([R.normal(0, .22, n), R.normal(-.1, .22, n), -np.ones(n)], 1), np.stack([R.normal(0, 1, n), R.normal(0, 1, n), np.zeros(n)], 1), .010, R.uniform(.34, .40, n), np.array([hx(['#6b5236', '#7f6342', '#5a452e'][i]) for i in R.randint(0, 3, n)]), 0, .2, 1.05)); L += [ring(a + V(0, 0, .02 * i), .034, .006, '#a98a5c', (0, 0, 1), 5, 10) for i in range(3)]; add('iNook_3', L, .03, share=.25)
if want('iNook_4'):          # firewood stacked in, an axe in a block
    R = np.random.RandomState(12); L = []
    for j in range(6):
        for i in range(7 - j // 2 - (j % 2)): x = -.14 - i * .165 - (j % 2) * .08; L.append(log((x, -.06 - R.uniform(0, .04), .075 + j * .128), (x + R.uniform(-.02, .02), -.52 - R.uniform(0, .05), .075 + j * .128 + R.uniform(-.01, .01)), .070 * R.uniform(.82, 1.12), None, BARK if R.rand() < .55 else PL, j * 10 + i, 8, 2, .06))
    L += [log((-.55, -1.02, 0), (-.55, -1.02, .40), .21, .19, BARK, 88, 14, 3, .06), handle((-.52, -1.02, .44), (-.18, -1.20, .86), .016), board((-.60, -.98, .40), (-.48, -1.04, .50), .12, .022, (0, -1, .2), ['#7c858a'], 5, 2, crack=0, taper=.6)]; L += [cobble((-.55 + math.cos(a) * r, -1.02 + math.sin(a) * r, .010), (.030, .014, .006), i, ['#c9a878', '#b8925f'], 6, 4) for i, (a, r) in enumerate(zip(R.uniform(0, PI2, 22), R.uniform(.25, .48, 22)))]; add('iNook_4', L, .035, share=.25)
# ================================================================ bedding for the benches: the bench's top at z=0, the wall behind at +y; 1.7 long, 1.0 deep
_pillow = pillow
def pillow(c, r, cc, seed): return _pillow(c, (r[0], r[1], r[2] * .9), cc[0], seed, cc[1])
def fur(W, D, two, tufts, seed, ln=.06, sag=None):
    u, v = grid(26, 18); x = (u - .5) * W * (1 - .10 * np.cos(v * PI2) * .5); y = (v - .5) * D; e = np.minimum(np.minimum(u, 1 - u) * W, np.minimum(v, 1 - v) * D); wob = .05 * (noise(u * 5 + seed, v * 5) - .5); P = np.stack([x + wob * (np.abs(u - .5) > .3), y + wob * (np.abs(v - .5) > .3), .012 + .030 * ss(0, .16, e) + .022 * noise(x * 4 + seed, y * 4)], 2)
    if sag is not None: over = np.maximum(sag - y, 0); P[..., 1] = np.maximum(y, sag) - .02 * np.minimum(over * 8, 1); P[..., 2] -= over
    return pelt(P, two, tufts, ln, lambda a, b: (np.zeros_like(a) + .2, -np.ones_like(b)), seed, wid=.018, lift=.004, out_=.16)
if want('iFurs_1'): add('iFurs_1', [fur(1.5, 1.15, ('#e6dcc4', '#c9bb9b'), 1900, 3, sag=-.50), pillow((-.52, .32, .10), (.26, .17, .085), (RED, BONE, OCHRE), 1)], .03, .35, share=.3)
if want('iFurs_2'): add('iFurs_2', [fur(1.35, 1.10, ('#6d655c', '#a59a8a'), 1900, 7, sag=-.48), pillow((.48, .32, .10), (.26, .17, .085), ('#4c6478', BONE, OCHRE), 2), pillow((.10, .36, .09), (.22, .15, .075), ('#cbb98f', RED, BLUE), 3)], .03, .35, share=.3)
if want('iFurs_3'): L = folded((-.38, .12, 0), (.27, .21, .030), (RED, '#d3c39c', '#4c6478', '#8a7a4a'), 3, 4) + roll((.10, .28, .11), (.72, .30, .11), .105, '#7c6a52', 4) + [cord([V(x, .29 + math.cos(a) * .110, .11 + math.sin(a) * .110) for a in np.linspace(0, PI2, 14)], .008, '#a98a5c') for x in (.25, .57)] + [pillow((.42, .0, .085), (.24, .16, .08), ('#8a7a4a', BONE, RED), 5)]; add('iFurs_3', L, .03, share=.3)
# ================================================================ skins on the floor
def hidemap(two, spots, seed, W, D):
    path = np.array([(0, .14), (.04, .20), (.09, .30), (.13, .62), (.19, .86), (.25, .80), (.28, .56), (.36, .47), (.55, .47), (.68, .52), (.74, .82), (.82, .92), (.88, .80), (.88, .52), (.94, .26), (.99, .07), (1.0, .02)]); m, n = 34, 19; P = np.zeros((m, n, 3)); u = np.linspace(0, 1, m)
    for i, t in enumerate(u):
        q = spline(np.c_[path, path[:, :1]], t)
        for j, w in enumerate(np.linspace(-1, 1, n)): x = math.copysign(q[1] * abs(w), w) * W / 2 * (1 + .04 * math.sin(seed + t * 9)); P[i, j] = (x, D / 2 - lerp(t, q[0], abs(w) ** 1.2) * D, .012 + .012 * noise(x * 6 + seed, t * 9))
    a_, b_ = hx(two[0]), hx(two[1]); cf = lambda u, v: np.where((spots * (noise(np.asarray(u) * 4 + seed, np.asarray(v) * 4) > .53))[..., None] > .5, b_, a_) * (.85 + .3 * noise(np.asarray(u) * 30, np.asarray(v) * 30))[..., None]; return fleece(P, cf, 1700, .045, lambda a, b: (np.ones_like(a), (b - .5) * 1.4), seed, wid=.018, lift=.003, out_=.12)
if want('iHide_1'): add('iHide_1', hidemap(('#e7dcc6', '#7b4a2e'), 1, 4, 1.75, 2.0), .03, .2, share=.35)
if want('iHide_2'): add('iHide_2', hidemap(('#b08a5e', '#8d6a48'), 1, 9, 1.25, 1.55), .03, .2, share=.35)
# ================================================================ hung from a beam, the beam at z=0
FL = V(0, 0, -.98)
if want('iLamp'):          # a bowl of soapstone on three cords, a small flame in it
    L = [ring((0, 0, -.02), .022, .005, '#55585c', (0, 1, 0), 5, 12)] + [cord([V(0, 0, -.04), V(math.cos(a) * .11, math.sin(a) * .11, -.98)], .005, '#8a7450') for a in (.3, 2.4, 4.5)] + [lathe([(.001, -1.075), (.055, -1.07), (.105, -1.03), (.125, -.975), (.108, -.975), (.075, -1.01), (.001, -1.02)], 18, lambda A, z, i: hx('#7d7870') * (.80 + .3 * noise(np.cos(A) * 4, np.sin(A) * 4, z * 20))[:, None])]; add('iLamp', L, .02, share=.5)
if want('iBrace'):          # a bent knee between a post (at x=0) and the beam over it (at z=0)
    P = [V(.03, 0, -.95), V(.09, 0, -.62), V(.30, 0, -.30), V(.62, 0, -.085), V(1.02, 0, .0)]; L = [lock(P, [.05, .10, .115, .10, .035], [.07, .11, .12, .11, .07], (0, 1, 0), 16, 0, 8)]; s = L[0]; g = noise(s.p[:, 0] * 8, s.p[:, 1] * 40, s.p[:, 2] * 8); s.c = np.clip(lerp(hx('#5b4029'), hx('#8b6844'), g[:, None]), 0, 1); s.normals(); L += [peg((.06, s_ * .05, -.82), (0, s_, 0), .013, .02) for s_ in (-1, 1)] + [peg((.86, s_ * .05, -.05), (0, s_, 0), .013, .02) for s_ in (-1, 1)]; add('iBrace', L, .03)
if want('iFood_1'):          # hams and a string of sausages
    L = []
    for x, h, sd in ((-.42, .34, 1), (-.10, .42, 2)): f = Field((x - .17, -.15, -h - .28), (x + .17, .15, -.10), .016); f.ell((x, 0, -h), (.115, .085, .17)); f.limb((x, 0, -h + .12), (x + .01, 0, -h + .24), .050, .026, .06); s = f.mesh(900); s.normals(); s.c = np.clip(lerp(hx('#7a3326'), hx('#c79a6c'), ss(.45, .62, noise(s.p[:, 0] * 9 + sd, s.p[:, 1] * 9, s.p[:, 2] * 7))[:, None]) * (.85 + .25 * noise(s.p[:, 0] * 40, s.p[:, 1] * 40, s.p[:, 2] * 40))[:, None], 0, 1); L += [s, cord([V(x, 0, 0), V(x + .01, 0, -h + .23)], .006, '#a98a5c')]
    P = [V(.20 + .17 * (i % 2) + .02 * i, 0, -.06 - .20 * math.sin((i / 6) * math.pi) - (.10 if i % 2 else 0)) for i in range(7)]
    for i in range(6): a, b = V(.16 + i * .075, .0, -.04 - .30 * math.sin(i / 6 * math.pi)), V(.16 + (i + 1) * .075, .0, -.04 - .30 * math.sin((i + 1) / 6 * math.pi)); m = (a + b) / 2 - V(0, 0, .02); L.append(tube([lerp(a, b, .06), m, lerp(a, b, .94)], [.012, .026, .012], 8, 7, hx('#8f4030') * (.9 + .05 * (i % 3)), cap=True))
    add('iFood_1', L, .02, share=.35)
if want('iFood_2'):          # onions plaited by their tops, and flat rings of bread on a pole
    L = []; R = np.random.RandomState(3)
    for x in (-.45, -.27): L += [cord([V(x, 0, 0), V(x, 0, -.72)], .012, '#c2a565')] + [ball((x + .045 * math.cos(i * 2.2), .045 * math.sin(i * 2.2), -.20 - i * .055), (.040, .040, .037), i, hx(['#b8793a', '#a5642e', '#c98d4a'][i % 3]), 9, 6, .05, 0) for i in range(10)]
    L += [log((-.02, 0, -.16), (.62, 0, -.16), .012, .012, PL, 4, 6, 3, .02)] + [cord([V(x, 0, 0), V(x, 0, -.16)], .005, '#a98a5c') for x in (.02, .58)] + [tube([V(.10 + i * .085, math.cos(a) * .085, -.235 + math.sin(a) * .085) for a in np.linspace(0, PI2, 15)], [.026], 6, 16, lambda t, a, p: lerp(hx('#9a6a36'), hx('#d0a567'), noise(p[:, 0] * 40, p[:, 1] * 40, p[:, 2] * 40)[:, None])) for i in range(6)]; add('iFood_2', L, .02, share=.35)
if want('iFood_3'):          # rope, a sieve, a basket, a ladle: what hangs when it is not used
    L = garland((-.42, 0, -.02), (.3, 1, 0), .15, .46, 2) + [q for q in basket((.02, 0, -.62), .17, .20, seed=8, handle=True)] + [cord([V(.02, 0, 0), V(.02, 0, -.26)], .006, '#a98a5c'), cord([V(.42, 0, 0), V(.42, 0, -.18)], .006, '#a98a5c'), lathe([(.150, 0), (.156, .02), (.156, .075), (.146, .075), (.146, .015), (.001, .010)], 20, lambda A, z, i: hx('#b3905f') * (.8 + .3 * noise(A * 5, z * 40))[:, None], (.42, -.03, -.335), M=rot(math.pi / 2, 0, 0)) if 0 else ring((.42, 0, -.335), .150, .014, '#a98457', (0, 1, 0), 6, 22), sheet(np.array([[V(.42 + math.cos(a) * .146 * r, .002, -.335 + math.sin(a) * .146 * r) for a in np.linspace(0, PI2, 21)] for r in (.02, 1)]), hx('#cdbb93') * .9, .004)]; add('iFood_3', L, .02, share=.35)
if want('iPlay'):          # by the cradle and the women's seat: a basket of wool, a distaff, a wooden horse and a boat
    L = basket((-.24, .04, 0), .20, .22, seed=6) + [ball((-.24 + math.cos(a) * r, .04 + math.sin(a) * r, .22 + z), .075, i, hx(c), 12, 8, .05, 0) for i, (a, r, z, c) in enumerate(((0, .09, 0, RED), (2.1, .09, .01, WOOL), (4.2, .09, 0, BLUE), (1, .01, .06, OCHRE)))] + [handle((-.10, .06, .12), (.05, .14, .92), .011), ball((.045, .137, .86), (.055, .055, .12), 5, hx('#ddd2b8'), 12, 8, .12, 0)]
    f = Field((.10, -.32, -.01), (.46, -.10, .28), .008); f.ell((.27, -.21, .115), (.085, .034, .038)); f.limb((.33, -.21, .13), (.375, -.21, .20), .026, .020, .02); f.limb((.375, -.21, .205), (.42, -.21, .190), .019, .013, .01); [f.limb((x, -.21 + s * .018, .10), (x + (.012 if x > .27 else -.012), -.21 + s * .022, .004), .012, .010, .008) for x in (.215, .325) for s in (-1, 1)]; f.limb((.19, -.21, .13), (.165, -.21, .07), .010, .007, .008); s = f.mesh(1100); s.normals(); s.c = np.clip(hx('#b98f5c') * (.8 + .35 * noise(s.p[:, 0] * 14, s.p[:, 1] * 60, s.p[:, 2] * 30))[:, None], 0, 1); L.append(s); add('iPlay', L, .018, share=.4)
if want('iKerb'):          # a long fire's bed: flat stones on edge round ash and embers, three metres by one
    R = np.random.RandomState(5); L = [ground(1.42, .42, .07, 4, '#54504c', '#8a847c', 44, 10, .03, .12)]
    ed = [V(x, y, .06) for x in np.linspace(-1.25, 1.25, 10) for y in (-.50, .50)] + [V(s * 1.45, y, .06) for s in (-1, 1) for y in (-.32, 0, .32)]
    for i, a in enumerate(ed): lump(L, a + V(R.uniform(-.02, .02), R.uniform(-.03, .03), R.uniform(-.01, .02)), (R.uniform(.12, .16), R.uniform(.08, .11), R.uniform(.08, .13)), 0, ('#8c857e', '#7a746f', '#9c9388'), i)
    for i, x in enumerate((-1.0, -.55, .5, .95)): q = log((x - .24, -.10 + .05 * i, .10), (x + .24, .12 - .04 * i, .13), .055, .045, BARK, 90 + i, 10, 5, .06); q.c = lerp(q.c, hx('#26211e'), .72); L.append(q)
    for i in range(46): L.append(cobble((R.uniform(-1.2, 1.2), R.uniform(-.28, .28), .075), (R.uniform(.016, .036), .02, .016), None, CH, 6, 4, 6))
    add('iKerb', L, .035, share=.25)
if want('iTools'):          # on a wall, the wall behind at y=0, its middle at z=0: a rail of pegs with a saw, tongs, a scythe's blade, a cloak
    L = [timber((-.85, -.025, .42), (.85, -.025, .42), .085, .035, (0, -1, 0), OAK, .010)] + [peg((x, -.04, .43), (0, -1, .25), .013, .09) for x in (-.72, -.42, -.12, .18, .52, .74)]
    def f(u, v): w = lerp(.07, .30, ss(0, .35, v)) * (1 + .08 * np.sin(v * 5)); return np.stack([.52 + (u - .5) * 2 * w, -.085 - .045 * np.sin(u * 17 + 1) * ss(.05, .4, v) - .03 * np.sin(u * math.pi), .46 - v * 1.12 + .03 * np.sin(u * math.pi) * (v < .02)], -1)
    L.append(cloth(f, 36, 26, lambda u, v: weave(bands(v, '#54653f', [(.90, .93, OCHRE), (.955, 1.1, '#8c3a2c')]), u, v), .012)); L += garland((-.72, -.07, .43), (1, 0, 0), .11, .42, 3)
    L += [handle((-.42, -.055, .40), (-.40, -.055, -.22), .014), board((-.41, -.055, -.20), (-.40, -.055, -.34), .085, .014, (0, -1, 0), ['#7c858a'], 5, 2, crack=0)] + [tube([V(-.12 + s * .02, -.06, .38), V(-.12 + s * .05, -.06, .10), V(-.12 + s * .008, -.06, -.02), V(-.12 + s * .05, -.06, -.16)], [.010], 6, 12, hx('#4b4d50'), cap=True) for s in (-1, 1)] + basket((.18, -.17, .10), .11, .15, seed=2, rows=6, handle=True) + [cord([V(.18, -.17, .36), V(.18, -.10, .44)], .005, '#a98a5c')]; add('iTools', L, .025, share=.3)
O.save()
