"""blender -b --factory-startup -P tools/sculpt/frame.py -- data/frame : the houses' parts, one of each kind laid many times by src/houses.js.
Logs and poles lie along x from 0 to 1.5, boards stand from 0 to 2.4, a daub panel is 1.5 wide and 1 high, a sheaf of thatch 1 by 1"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wood import *
O = Out(sys.argv[sys.argv.index('--') + 1]); W = (1, 1, 1)
for i in range(4): O.add('hLog_%d' % (i + 1), log((0, 0, 0), (1.5, 0, 0), 1, None, ['#a38668'], 500 + i, 12, 6, .035, knots=2, peel=.5) if 0 else (lambda s: s)(log((0, 0, 0), (1.5, 0, 0), .142, .137, ['#8f7459', '#84694f'], 500 + i, 12, 6, .045, knots=2)))
for i in range(3): O.add('hChar_%d' % (i + 1), log((0, 0, 0), (1.5, 0, 0), .142, .122, CH, 520 + i, 12, 14, .06, char=True))
for i in range(5): O.add('hBoard_%d' % (i + 1), board((0, 0, 0), (0, 0, 2.4), .245, .05, (0, -1, 0), PL, 540 + i, 7, dirt=.5))
for i in range(3): O.add('hBeam_%d' % (i + 1), board((0, 0, 0), (1.5, 0, 0), .15, .15, (0, 0, 1), DARK, 560 + i, 4))
for i in range(3): O.add('hPost_%d' % (i + 1), log((0, 0, 0), (1.5, 0, 0), .10, .092, DARK, 570 + i, 11, 5, .05, knots=1))
for i in range(4): O.add('hCob_%d' % (i + 1), cobble((0, 0, 0), (.17, .15, .12), 580 + i, ['#928b84', '#857f7a', '#a29a8e'], 12, 8, moss=.35))
for i in range(3): O.add('hRag_%d' % (i + 1), board((0, 0, 0), (0, 0, 2.4), .245, .05, (0, -1, 0), PL, 550 + i, 9, rag=.11, dirt=.5))
HH = 2.45       # a daub panel is made in metres and pressed to 1 high; 1 and 2 whole, 3 and 4 with the daub fallen off low down and the wattle bare
for i in range(4):
    L = []; hurt = i > 1; hu, hv, hr = (.62, .42, .34) if i == 2 else (.95, .62, .42)
    for s in (-1, 1):
        nu, nv = (52, 62) if hurt else (22, 20); u, v = np.meshgrid(np.linspace(0, 1.5, nu), np.linspace(0, HH, nv), indexing='ij'); g = fbm(u * 3 + i + s, v * 1.3); h = .055 + .016 * (fbm(u * 2.2 + i * 7 + s, v * .9) - .5) * 2 + .004 * noise(u * 14, v * 6 + i); d = np.hypot((u - (hu if s > 0 else 1.5 - hu)) / 1.15, (v - hv) * .85) / hr + .75 * (noise(u * 5 + i * 5.3, v * 5 + s) - .5) + .3 * (noise(u * 16 + i, v * 16) - .5) if hurt else u * 0 + 9; hole = d < 1; h = np.where(hole, .006, h); c = lerp(np.broadcast_to(hx('#c6b18c'), u.shape + (3,)), hx('#b09a75'), ss(.52, .44, g)[..., None] * .7); c = lerp(c, hx('#7a6850'), (ss(.34, .10, v + .16 * (noise(u * 6 + i, 2) - .5)) * .75)[..., None]); c = np.where(hole[..., None], hx('#3a2e22'), c); c = np.where((~hole & (d < 1.13))[..., None], hx('#9a8260'), c)
        k = sheet(np.stack([u, s * h, v], 2), c, .001); m, n = u.shape; q = Skin(k.p[:m * n], k.f[:(m - 1) * (n - 1) * 2]); q.normals(); q.c = k.c[:m * n]
        if q.n[:, 1].mean() * s < 0: q.f = q.f[:, ::-1]; q.normals()
        L.append(q)
        if hurt:
            cu = hu if s > 0 else 1.5 - hu; R = np.random.RandomState(700 + i * 2 + s)
            for j in range(int(2.2 * hr / .042)): z = hv - 1.1 * hr + j * .042; a, b = max(.02, cu - hr * 1.25), min(1.48, cu + hr * 1.25); X_ = np.linspace(a, b, 15); L.append(tube([V(x, s * (.022 + .013 * math.sin(x * 25.1 + j * math.pi)), z + R.uniform(-.005, .005)) for x in X_], [.013, .011], 5, 14, hx(['#8b7150', '#79613f', '#9a8160'][j % 3]) * R.uniform(.85, 1.1)))
            for j in range(9): x = cu + R.uniform(-.5, .5) * hr * 2.4; w = R.uniform(.02, .055); L.append(cobble((min(1.4, max(.1, x)), s * R.uniform(.10, .24), w * .3), (w, w * .8, w * .6), None, ['#b5a07b', '#a08a67'], 7, 5))
    q = join(L); q.p = q.p * V(1, 1, 1 / HH); O.add('hDaub_%d' % (i + 1), q)
for i in range(4):     # a sheaf: from its tie (0) down the slope (x, 1), one metre wide (y), thickest at the butt
    R = np.random.RandomState(600 + i); u, v = np.meshgrid(np.linspace(0, 1, 8), np.linspace(-.5, .5, 22), indexing='ij'); b = noise(v * 9 + i * 4, u * 1.1); fine = noise(v * 34 + i, u * 1.6); top = .05 + .13 * u ** .8 + .045 * (b - .5) + .022 * (fine - .5); x = u * (1 + .07 * (noise(v * 12 + i * 3, 1) - .5)); c = lerp(np.broadcast_to(hx('#cdb067'), u.shape + (3,)), hx('#94793d'), ss(.62, .3, fine * .6 + b * .4)[..., None]) * (.80 + .3 * u)[..., None]; k = sheet(np.stack([x, v, top], 2), c, .001); m, n = u.shape; q = Skin(k.p[:m * n], k.f[:(m - 1) * (n - 1) * 2]); q.normals(); q.c = k.c[:m * n]
    if q.n[:, 2].mean() < 0: q.f = q.f[:, ::-1]; q.normals()
    e = np.arange(n) + (m - 1) * n; lo = q.p[e] * V(.97, 1, 1) - V(0, 0, .15); bt = Skin(np.concatenate([q.p[e], lo]), [t for a in range(n - 1) for t in ((a, a + n, a + 1), (a + 1, a + n, a + n + 1))]); bt.normals()
    if bt.n[:, 0].mean() < 0: bt.f = bt.f[:, ::-1]; bt.normals()
    bt.c = np.concatenate([q.c[e] * .95, q.c[e] * .5]); n_ = 170; y = R.uniform(-.5, .5, n_); z = R.uniform(-.02, .15, n_); st = straws(np.stack([np.full(n_, .90), y, z + .01], 1), np.stack([np.ones(n_), R.normal(0, .12, n_), R.normal(-.10, .10, n_)], 1), np.stack([y * 0 + .5, y * 0, y * 0 + 1], 1), .15, .016, 610 + i); n_ = 110; y, x_ = R.uniform(-.5, .5, n_), R.uniform(.25, .9, n_); s2 = straws(np.stack([x_, y, .05 + .13 * x_ ** .8 + .012], 1), np.stack([np.ones(n_), R.normal(0, .10, n_), .10 + 0 * y], 1), np.tile(V(0, 0, 1), (n_, 1)), .24, .013, 620 + i); O.add('hThatch_%d' % (i + 1), join([q, bt, st, s2]))
for i in range(3):     # herbs hung to dry: a dozen stems tied at the top, narrow leaves, a few dull flower heads; the tie at nought, the heads down
    R = np.random.RandomState(660 + i); G, S_ = [hx(q) for q in (('#6f7544', '#7d6f48'), ('#66703f', '#8a7448'), ('#776f45', '#6a6238'))[i]]; L = [cord([(0, 0, .17), (0, 0, .02)], .006), tube([(0, 0, .022), (0, 0, -.012)], [.021, .021], 8, 2, hx('#a58a5c'))]
    for j in range(13):
        a = R.uniform(0, 6.28); r = R.uniform(.02, .085); l = R.uniform(.24, .36); e = V(math.cos(a) * r, math.sin(a) * r, -l); L.append(tube([V(math.cos(a) * .02, math.sin(a) * .02, .06), V(math.cos(a) * .010, math.sin(a) * .010, 0), e * V(.6, .6, .5), e], [.0032, .0028, .002], 4, 6, S_ * .8))
        for q in range(8): t = R.uniform(.25, 1); p = e * V(t, t, t); b = R.uniform(0, 6.28); d = V(math.cos(b) * .6, math.sin(b) * .6, -1); d /= np.linalg.norm(d); ll = R.uniform(.045, .075); k = lock([p, p + d * ll * .5 + V(math.cos(b), math.sin(b), 0) * .006, p + d * ll], [.003, .010, .001], [.0012, .002, .0006], (math.cos(b), math.sin(b), .5), 3, .3, 4); k.c = np.clip(np.broadcast_to(lerp(G, S_, R.rand()) * R.uniform(.7, 1.2), k.p.shape), 0, 1).copy(); L.append(k)
        if j % 3 == 0 and i != 2: L.append(ball(e, (.016, .016, .020), 1, hx('#a08a55') if i else hx('#8b6d78'), 7, 5, 0, 0))
    O.add('hHerb_%d' % (i + 1), join(L))
O.save()
