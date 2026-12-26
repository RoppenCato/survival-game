"""blender -b --factory-startup -P tools/sculpt/plants.py -- data/plants : what grows low, leaf by leaf"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from out import *
O = Out(sys.argv[sys.argv.index('--') + 1])
def nrm(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)
def blades(R, n, spread, h, w, lean, c0, c1, seg=3, base=None, up=.75):
    """long blades bending over: base points, height, width, how far they lean"""
    a = R.uniform(0, 6.283, n); d = np.sqrt(R.uniform(0, 1, n)) * spread; B = np.stack([np.cos(a) * d, np.sin(a) * d, np.zeros(n) - .03], 1) if base is None else base; o = np.stack([np.cos(a), np.sin(a), a * 0], 1) + R.normal(size=(n, 3)) * V(.45, .45, 0); hh = h * R.uniform(.6, 1.12, n); ln = lean * R.uniform(.4, 1.5, n) * hh; S = nrm(np.cross(o, V(0, 0, 1))); p, c = [], []; cc = lerp(c0, c1, R.uniform(0, 1, (n, 1))) * R.uniform(.88, 1.12, (n, 1))
    for i in range(seg + 1):
        t = i / seg; q = B + o * (ln * t * t)[:, None] + V(0, 0, 1) * (hh * (t - .22 * t * t * lean))[:, None]; ww = (w * (1 - t) ** .7)
        if i < seg: p += [q - S * ww / 2, q + S * ww / 2]
        else: p += [q]
        c += [cc * lerp(.50, 1.12, t)] * (2 if i < seg else 1)
    P = np.stack(p, 1); C = np.stack(c, 1); m = P.shape[1]; f = []
    for i in range(seg): f += [[2 * i, 2 * i + 1, 2 * i + 3], [2 * i, 2 * i + 3, 2 * i + 2]] if i < seg - 1 else [[2 * i, 2 * i + 1, 2 * i + 2]]
    s = Skin(P.reshape(-1, 3), (np.arange(n)[:, None, None] * m + np.array(f)[None]).reshape(-1, 3)); N = nrm(o * (1 - up) + V(0, 0, up)); s.n = np.repeat(N, m, 0); s.c = np.clip(C.reshape(-1, 3), 0, 1); z = s.p[:, 2]; s.w = np.clip(z / h, 0, 1); return s
def lathe(prof, sides, col, c=(0, 0, 0), M=None, sway=0): 
    a = np.arange(sides) / sides * 6.283; p = np.concatenate([np.stack([np.cos(a) * r, np.sin(a) * r, a * 0 + z], 1) for r, z in prof]); f = []
    for i in range(len(prof) - 1):
        for k in range(sides): x, y = i * sides + k, i * sides + (k + 1) % sides; f += [(x, y, y + sides), (x, y + sides, x + sides)]
    s = Skin(p if M is None else p @ M.T, f); s.p += np.array(c); s.normals(); s.n[-sides:] = (V(0, 0, 1) if M is None else M @ V(0, 0, 1)) if prof[-1][0] < .004 else s.n[-sides:]; s.c = np.repeat(np.array([col(i / (len(prof) - 1)) for i in range(len(prof))]), sides, 0); s.w[:] = sway; return s
def berries(R, P, r, col):
    L = []
    for q in P: s = ball(q, r * R.uniform(.85, 1.15), 1, col * R.uniform(.85, 1.15), 5, 4, 0, .8); s.c = np.clip(lerp(s.c * .7, s.c * 1.25, ss(-.4, .8, s.n[:, 2])[:, None]), 0, 1); L.append(s)
    return L
def leaves(R, n, c, r, size, col, slim=.72, droop=.15, inner=.55, sway=1.0):
    d = rnd(R, n); d[:, 2] = np.abs(d[:, 2]) * 1.15 - .22; q = np.array(c) + d * np.array(r) * R.uniform(inner, 1.06, (n, 1)); N = nrm(d * V(1, 1, .7) + V(0, 0, .55)); D = nrm(np.cross(d, rnd(R, n)) * .8 + d * .7 + V(0, 0, -droop)); s = size * R.uniform(.7, 1.25, n); k = np.clip(N[:, 2] * .6 + .25 + R.uniform(-.25, .25, n) + (np.linalg.norm((q - np.array(c)) / np.array(r), axis=1) - .8) * .8, 0, 1); C = lerp(lerp(col[0], col[1], np.clip(k * 2, 0, 1)[:, None]), col[2], (ss(.6, 1, k) * .75)[:, None]); return cards(q, D, N, s * slim, s * 1.25, np.clip(C * R.uniform(.92, 1.08, (n, 1)), 0, 1), sway, .2, 1.08)
def two(fn, seed): return fn(np.random.RandomState(seed), False), fn(np.random.RandomState(seed), True)
def bush(kind, sz, wide=1.0, high=1.0, lean=0.0):
    def make(R, far):
        L = []; col = [(hx('#355523'), hx('#5f8a34'), hx('#9fb551')), (hx('#30502c'), hx('#517c39'), hx('#8aa650'))][kind]; n = 7; E = []; st = 6
        for i in range(n):
            a = i / n * 6.283 + R.uniform(-.3, .3); d = V(math.cos(a), math.sin(a), 0); l = sz * R.uniform(.5, .72); up = l * R.uniform(.80, 1.45) * high; e = d * l * .72 * wide + V(lean * up, 0, up); L.append(tube([d * .05 + V(0, 0, -.05), d * l * .30 * wide + V(lean * up * .4, 0, up * .5), e], [.012, .008, .003], 3 if far else 5, 2 if far else 4, col=hx('#8a7256'), sway=.3)); E.append(e)
        E.append(V(lean * sz * 1.1 + .06, .05, sz * 1.05 * high))
        for e in E: r = sz * R.uniform(.36, .46); L.append(leaves(np.random.RandomState(int(abs(e[0]) * 1e4)), 44 if far else 165, e - V(0, 0, r * .22), (r, r, r * .88), (.115 if far else .078) * (1.12 if kind == 0 else 1), col))
        L.append(leaves(R, 56 if far else 320, (lean * sz * .3, 0, sz * .27), (sz * .82 * wide, sz * .82 * wide, sz * .40), .125 if far else .092, (col[0] * .85, col[0] * 1.1, col[1]), .72, .15, .35))
        if kind == 1:
            P = []
            for e in E: q = np.random.RandomState(int(abs(e[1]) * 1e4)); m = 2 if far else 5; d = rnd(q, m); d[:, 2] = np.abs(d[:, 2]) * .7 - .15; P += [e - V(0, 0, sz * .08) + v * sz * .33 for v in d]
            for p in P: L += berries(R, [p] if far else [p, p + V(.028, .012, -.03), p + V(-.022, .02, -.035)], .036 if far else .021, hx('#b3261e'))
        return join(L)
    return make
for i, (s, w_, h_, l_) in enumerate([(.70, 1.35, .70, .12), (.68, .84, 1.32, -.06), (.76, 1.05, .98, .42)]): O.add('bush_%d' % (i + 1), *two(bush(0, s, w_, h_, l_), 11 + i))
for i, (s, w_, h_, l_) in enumerate([(.72, 1.25, .80, .10), (.74, .92, 1.12, .0), (.70, 1.10, .92, -.34)]): O.add('berryBush_%d' % (i + 1), *two(bush(1, s, w_, h_, l_), 21 + i))
def juniper(h, w, tops):
    def make(R, far):
        L = []
        for (x, y, k, lx, ly) in tops:
            hh = h * k; ww = w * (.62 + .38 * k); L.append(ball((x + lx * .4, y + ly * .4, hh * .42), (ww * .55, ww * .55, hh * .38), 3, hx('#22392a'), 7, 5, .2, .5)); n = int((210 if far else 620) * k); t = R.uniform(0, 1, n) ** .8; a = R.uniform(0, 6.283, n); r = ww * np.sin(np.clip(t * 1.0 + .10, 0, 1) * math.pi) ** .62 * (1 - .35 * t) * R.uniform(.62, 1.12, n) * (1 + .5 * (noise(np.cos(a) * 2 + x * 9, np.sin(a) * 2, t * 5) - .5)); d = np.stack([np.cos(a), np.sin(a), a * 0], 1); q = V(x, y, 0) + d * r[:, None] + V(lx, ly, 0) * (t ** 1.5)[:, None] + V(0, 0, 1) * (t * hh * .88)[:, None]; D = nrm(d * .5 + V(0, 0, 1) + R.normal(size=(n, 3)) * .26); N = nrm(d + V(0, 0, .5)); s = (.19 if far else .150) * R.uniform(.7, 1.3, n); kk = R.uniform(0, 1, n) * .6 + t * .35; C = lerp(lerp(hx('#2b4a35'), hx('#4d7049'), np.clip(kk * 1.6, 0, 1)[:, None]), hx('#5f7f6c'), (ss(.45, .75, kk) * .8)[:, None]); C = lerp(C, hx('#8fa36a'), (ss(.80, .95, kk) * .6)[:, None]); L.append(cards(q, D, N, s * (.24 if far else .18), s * 1.3, C, .8, .2, 1.1)); L.append(tube([(x, y, -.05), (x + .02, y, hh * .3)], [.035, .02], 5, 1, col=hx('#6a5140')))
        return join(L)
    return make
for i, (h, w, tops) in enumerate([(1.50, .32, [(0, 0, 1, .10, .02), (.24, .10, .72, .16, .05), (-.16, .18, .58, -.14, .08)]), (1.65, .30, [(0, 0, 1, -.08, .05), (-.24, -.06, .66, -.16, -.03)]), (.72, .44, [(0, 0, 1, .1, 0), (.46, .10, .86, .25, .05), (-.44, .12, .92, -.25, .1), (.10, -.36, .74, .05, -.2)])]): O.add('juniper_%d' % (i + 1), *two(juniper(h, w, tops), 31 + i))
def heather(sz, hue):
    def make(R, far):
        L = []; m = 9
        for i in range(m):
            tone = R.uniform(.80, 1.12)
            a = i * 2.4; d = math.sqrt(i / m) * sz; c = V(math.cos(a) * d, math.sin(a) * d, 0); n = 20 if far else 130; b = R.uniform(0, 6.283, n); rr = np.sqrt(R.uniform(0, 1, n)) * .17; o = np.stack([np.cos(b), np.sin(b), b * 0], 1); P = c + o * rr[:, None]; h = .30 * (1 - .35 * d / sz) * R.uniform(.7, 1.15, n); D = nrm(o * (rr * 3.4)[:, None] + V(0, 0, 1) + R.normal(size=(n, 3)) * .12); N = nrm(o * .6 + V(0, 0, 1)); G = lerp(hx('#40512c'), hx('#66703b'), R.uniform(0, 1, (n, 1))); L.append(cards(P - V(0, 0, .02), D, N, (.06 if far else .020), h * .86, G, .7, .2)); T = P + D * (h * .36)[:, None]; k = R.uniform(0, 1, (n, 1)); L.append(cards(T, nrm(D + R.normal(size=(n, 3)) * .12), N, (.055 if far else .016), h * .74, np.where(k > .86, hx('#76804a'), lerp(hue[0], hue[1], k) * tone), 1, .3, 1.2))
            L.append(ball(c, (.17, .17, .13), i, hx('#34402a'), 6, 4, .2, .3))
        return join(L)
    return make
for i, (s, h) in enumerate([(.40, (hx('#a8688f'), hx('#c08aa8'))), (.36, (hx('#965a80'), hx('#b67c9c'))), (.42, (hx('#ad7093'), hx('#caa0b6')))]): O.add('heather_%d' % (i + 1), *two(heather(s, h), 41 + i))
def fern(sz, m):
    def make(R, far):
        L, P, D, Nn, W, H, C = [], [], [], [], [], [], []
        for i in range(m):
            a = i / m * 6.283 + R.uniform(-.25, .25); d = V(math.cos(a), math.sin(a), 0); l = sz * R.uniform(.8, 1.15) * (1 if i % 3 else .72); up = R.uniform(.62, .95) * (1 if i % 3 else 1.35); Q = np.array([V(0, 0, -.03), d * l * .30 + V(0, 0, l * .62 * up), d * l * .78 + V(0, 0, l * .74 * up), d * l * 1.12 + V(0, 0, l * .40 * up)]); L.append(tube(Q, [.009, .006, .002], 3, 3 if far else 6, col=hx('#5f7034'), sway=.6)); k = 6 if far else 17; s0 = np.cross(d, V(0, 0, 1)); br = R.uniform(.85, 1.15)
            for j in range(k):
                u = lerp(.16, .99, j / (k - 1)); q = spline(Q, u); e = nrm(spline(Q, min(1, u + .05)) - spline(Q, u - .05)); N = nrm(np.cross(s0, e)); N = N if N[2] > 0 else -N; w = l * .36 * math.sin(min(1, .10 + u * .95) * math.pi) ** .75 * (1 - .35 * u) + .015
                for s in (-1, 1): P.append(q); D.append(s0 * s + e * .38 + V(0, 0, -.12)); Nn.append(nrm(N + V(0, 0, .5))); H.append(w * R.uniform(.9, 1.1)); W.append(l * (.13 if far else .062)); C.append(lerp(hx('#3f6b2c'), hx('#8fae4a'), u) * br * R.uniform(.92, 1.08))
        L.append(cards(P, D, Nn, W, H, np.clip(C, 0, 1), .8, .12, 1.1)); return join(L)
    return make
for i, (s, m) in enumerate([(.66, 12), (.80, 14), (.58, 11)]): O.add('fern_%d' % (i + 1), *two(fern(s, m), 51 + i))
def tall(h, n, seeds):
    def make(R, far):
        k = n // 3 if far else n; a_ = R.uniform(0, 6.283, k); d_ = np.abs(R.normal(size=k)) * .11 * (1 + .9 * noise(np.cos(a_) * 1.6 + h * 9, np.sin(a_) * 1.6)); L = [blades(R, k, .17, h, .026 if far else .015, .42, hx('#6f8a3c'), hx('#a9a95a'), 2 if far else 4, np.stack([np.cos(a_) * d_, np.sin(a_) * d_, a_ * 0 - .03], 1))]; m = seeds // 2 if far else seeds; a = R.uniform(0, 6.283, m)
        for i in range(m):
            d = V(math.cos(a[i]), math.sin(a[i]), 0); H = h * R.uniform(1.0, 1.3); Q = np.array([d * .05, d * .09 + V(0, 0, H * .55), d * R.uniform(.16, .30) + V(0, 0, H)]); L.append(tube(Q, [.004, .003, .002], 3, 2 if far else 3, col=hx('#a39a5a'), sway=.9)); g = 5 if far else 11; T = np.array([spline(Q, lerp(.74, 1, j / (g - 1))) for j in range(g)]); L.append(cards(T, nrm(rnd(R, g) * .5 + V(0, 0, 1)), nrm(rnd(R, g) + V(0, 0, 1)), .017 if far else .011, .06, lerp(hx('#b7a266'), hx('#d3c28c'), R.uniform(0, 1, (g, 1))), 1, .3))
        return join(L)
    return make
for i, (h, n, s) in enumerate([(.55, 170, 9), (.60, 160, 12), (.68, 190, 10)]): O.add('tallGrass_%d' % (i + 1), *two(tall(h, n, s), 61 + i))
def mush(kind):
    def make(R, far):
        L = []; S = 7 if far else 14
        for i in range([5, 7, 4][kind]):
            a = i * 2.4 + R.uniform(-.3, .3); d = .04 + .20 * math.sqrt(i / 6) * (1 if kind != 2 else .8); c = V(math.cos(a) * d, math.sin(a) * d, -.02); s = R.uniform(.65, 1.2); M = rot(R.uniform(-.22, .22), R.uniform(-.22, .22), 0)
            if kind == 0:     # the cep: brown cap, stout pale stem
                L.append(lathe([(.035 * s, 0), (.040 * s, .03 * s), (.028 * s, .10 * s), (.026 * s, .13 * s)], S, lambda t: lerp(hx('#cdb894'), hx('#ece0c4'), t), c, M)); L.append(lathe([(.026 * s, .125 * s), (.070 * s, .118 * s), (.086 * s, .130 * s), (.078 * s, .160 * s), (.050 * s, .186 * s), (.002, .196 * s)], S, lambda t: hx('#d8c58e') if t < .25 else lerp(hx('#6d4222'), hx('#a9713e'), ss(.4, 1, t)), c, M))
            elif kind == 1:   # chanterelles: yellow horns
                L.append(lathe([(.010 * s, 0), (.013 * s, .05 * s), (.030 * s, .10 * s), (.058 * s, .140 * s), (.066 * s, .146 * s), (.040 * s, .118 * s), (.002, .070 * s)], S, lambda t: lerp(hx('#e8c070'), hx('#e0962a'), ss(.2, .7, t)) * (1 if t < .75 else .82), c, M)); q = L[-1]; g = np.arctan2(q.p[:, 1] - c[1], q.p[:, 0] - c[0]); u = ss(.03 * s, .066 * s, np.hypot(q.p[:, 0] - c[0], q.p[:, 1] - c[1])); q.p[:, 2] += u * .016 * s * np.sin(g * 4 + i); q.p[:, :2] = c[:2] + (q.p[:, :2] - c[:2]) * (1 + u * .16 * np.sin(g * 3 + i * 2))[:, None]; q.normals()
            else:             # the red one with white flecks
                L.append(lathe([(.026 * s, 0), (.018 * s, .04 * s), (.015 * s, .15 * s), (.030 * s, .152 * s), (.014 * s, .165 * s), (.012 * s, .21 * s)], S, lambda t: hx('#efe8d8'), c, M)); prof = [(.012 * s, .205 * s), (.088 * s, .195 * s), (.092 * s, .205 * s), (.075 * s, .238 * s), (.040 * s, .258 * s), (.002, .264 * s)]; L.append(lathe(prof, S, lambda t: hx('#e9dcc4') if t < .25 else lerp(hx('#a5281a'), hx('#c8402a'), t), c, M)); g_ = lathe([(.012 * s, .1985 * s), (.0865 * s, .1925 * s)], S * 2, lambda t: hx('#f2ead8'), c, M); g_.f = g_.f if g_.n[:, 2].mean() < 0 else g_.f[:, ::-1]; g_.n = np.tile(V(0, 0, -.4), (len(g_.p), 1)); g_.c = g_.c * np.where(np.arange(len(g_.p)) % 2, .80, 1.0)[:, None]; L.append(g_)
                for j in range(0 if far else 11): b, u = R.uniform(0, 6.283), R.uniform(.05, .95); rr = np.interp(u, [0, .5, 1], [.03, .06, .086]) * s; zz = np.interp(rr / s, [0, .04, .075, .092], [.264, .258, .238, .205]) * s; L.append(ball(c + M @ V(math.cos(b) * rr, math.sin(b) * rr, zz), (.0095 * s, .0095 * s, .006 * s), 1, hx('#f0e7d4'), 5, 4, 0, 0))
        L.append(blades(R, 6 if far else 16, .2, .10, .012, .5, hx('#5c7a34'), hx('#8d9a4c'), 2)); return join(L)
    return make
for i in range(3): O.add('mushrooms_%d' % (i + 1), *two(mush(i), 71 + i))
def flower(kind):
    def make(R, far):
        L = [blades(R, 54, .38, .15, .020, .6, hx('#55762f'), hx('#7f9a45'), 2)]; pet, eye = [(hx('#f1ead8'), hx('#e0a52c')), (hx('#eec23a'), hx('#b57f1c')), (hx('#6f63b0'), hx('#cdbbdc'))][kind]
        for i in range(13):
            a, d = R.uniform(0, 6.283), math.sqrt(R.uniform(0, 1)) * .40; b = V(math.cos(a) * d, math.sin(a) * d, -.02); h = R.uniform(.15, .31); e = b + V(R.uniform(-.08, .08), R.uniform(-.08, .08), h); L.append(tube([b, lerp(b, e, .5) + V(.012, 0, 0), e], [.0060, .0046, .0036], 4, 4, col=hx('#5f7a36'), sway=.9)); f = nrm(V(R.uniform(-.4, .4), R.uniform(-.4, .4), 1)); u = nrm(np.cross(f, V(0, 1, .1))); w = np.cross(f, u)
            if kind < 2: m = 9 if kind == 0 else 5; t = np.arange(m) / m * 6.283; D = u * np.cos(t)[:, None] + w * np.sin(t)[:, None]; r = R.uniform(.044, .060); L.append(cards(e + D * r * .15, D + f * (.12 if kind == 0 else .45), np.repeat(f[None], m, 0), r * (.50 if kind == 0 else 1.0), r, np.repeat(pet[None], m, 0) * R.uniform(.92, 1.05), 1, -.1, 1.04)); L.append(ball(e + f * .004, r * .30, 1, eye, 6, 4, 0, 1))
            else:
                for j in range(4): k_ = spline(np.array([b, lerp(b, e, .5) + V(.012, 0, 0), e]), 1 - j * .13); o_ = V(math.cos(j * 2.2 + a), math.sin(j * 2.2 + a), 0) * (.032 if j else .012); q = k_ + o_ + V(0, 0, .006 if j else .010); L.append(tube([k_, k_ + o_ * .6 + V(0, 0, .012), q], [.0030, .0024, .0020], 3, 2, col=hx('#5f7a36'), sway=1)); t = np.arange(5) / 5 * 6.283; D = np.stack([np.cos(t) * .55, np.sin(t) * .55, t * 0 - 1], 1); L.append(cards(np.repeat(q[None], 5, 0), D, nrm(D * V(1, 1, 0) + V(0, 0, .6)), .032, .048, np.repeat(lerp(pet, eye, .12 * j)[None], 5, 0), 1, .3, 1.25))
        return join(L)
    return make
for i in range(3): O.add('flower_%d' % i, two(flower(i), 81 + i)[0])
def umbel(R, e, r, col, L, far):
    n = 6 if far else 13
    for i in range(n):
        a = i * 2.4; d = r * math.sqrt((i + .4) / n); q = e + V(math.cos(a) * d, math.sin(a) * d, r * .42 - d * d / r * .28); L.append(tube([e, q], [.0035, .002], 3, 1, col=hx('#7d9147'), sway=1)); m = 4 if far else 8; D = rnd(R, m); D[:, 2] = np.abs(D[:, 2]) * .4; L.append(cards(np.repeat(q[None], m, 0), nrm(D), np.repeat(V(0, 0, 1)[None], m, 0), .034 if far else .023, .036 if far else .028, np.repeat(col[None], m, 0) * R.uniform(.88, 1.08, (m, 1)), 1, -.15))
def herbs(kind):
    def make(R, far):
        L = []
        for i in range([5, 6, 8][kind]):
            a = i / [5, 6, 8][kind] * 6.283 + R.uniform(-.4, .4); d = R.uniform(.08, .34); b = V(math.cos(a) * d, math.sin(a) * d, -.03); h = [1.05, .85, .62][kind] * R.uniform(.72, 1.12); e = b + V(math.cos(a) * h * .16, math.sin(a) * h * .16, h); Q = np.array([b, lerp(b, e, .5) + V(0, 0, .02), e]); L.append(tube(Q, [[.014, .010, .006], [.007, .005, .004], [.006, .005, .003]][kind], 4 if far else 6, 2 if far else 5, col=lambda t, a, p: lerp(hx('#7c5a4a') if kind == 0 else hx('#5d7a38'), hx('#8aa04c'), t[:, None]), sway=.8)); m = 3 if far else [5, 9, 9][kind]
            for j in range(m):
                t = lerp(.10, .80 if kind < 2 else .62, j / max(1, m - 1)); q = spline(Q, t); g = j * 2.4 + a; D = V(math.cos(g), math.sin(g), .35); l = [.34, .17, .13][kind] * (1.15 - .6 * t); k = (3 if far else 7) if kind == 0 else 1; L.append(tube([q, q + nrm(D) * l * .85], [.0045, .0025], 3, 1, col=hx('#7d9147'), sway=.8)) if kind == 0 else None
                for z in range(k):     # angelica's divided leaf; the others' single ones
                    u = (z + 1) / k; sd = 0 if z == k - 1 else (1 if z % 2 else -1); r0 = q + nrm(D) * l * u * .8 * (k > 1); dd = nrm(D + np.cross(D, V(0, 0, 1)) * sd * 1.1); L.append(cards(r0[None], dd[None], nrm(V(0, 0, 1) + nrm(D) * .3)[None], l * (.24 if k > 1 else .34), l * (.55 if k > 1 else 1.1), (lerp(hx('#4b7030'), hx('#8ea64a'), t) * R.uniform(.9, 1.1))[None], .8, .15, 1.1))
            if kind == 0: umbel(R, e, .105 * R.uniform(.8, 1.15), hx('#e8e6cc'), L, far)
            elif kind == 1: umbel(R, e, .075, hx('#e3b53a'), L, far)
            else: n = 7 if far else 20; t = np.linspace(0, 1, n); g = np.arange(n) * 2.4; P = np.array([spline(Q, 1 - .34 * u) for u in t]) + np.stack([np.cos(g) * .006, np.sin(g) * .006, g * 0], 1); L.append(cards(P, np.stack([np.cos(g), np.sin(g), g * 0 + .5], 1), np.stack([np.cos(g), np.sin(g), g * 0 + .6], 1), .026, .034, lerp(hx('#7a4d8c'), hx('#b48abf'), (1 - t)[:, None]), 1, .3))
        L.append(blades(R, 10 if far else 26, .30, .26, .018, .6, hx('#5c7a34'), hx('#8d9a4c'), 2)); return join(L)
    return make
for i in range(3): O.add('wildHerbs_%d' % (i + 1), *two(herbs(i), 91 + i))
O.save()
