"""The people of chapter 1 and of the arena: one skeleton (the hero's), many meshes the page shows and hides.
blender -b --factory-startup -P tools/sculpt/people.py -- rig            the bones and their clips, kept in PEOPLE_CACHE
                                                       -- part <mesh ..>  sculpts meshes, kept there too (several at once in several Blenders)
                                                       -- join <out.glb> [mesh ..]"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from people_kit import *
import people_kit
A_ = sys.argv[sys.argv.index('--') + 1:]
SRC = 'C:/dev/SG/Art Director/work/rags/source/kit_fish_rags.blend'
CLIPS = ['idle', 'idle_look', 'sit', 'interact', 'attack1', 'attack2', 'chop', 'overhead', 'block', 'hit', 'death', 'bow_draw', 'bow_shoot', 'pickup', 'dodge']; ONCE = [c for c in CLIPS if c not in ('idle', 'idle_look', 'block')] + ['leap']
M = {}
def mesh(f): M[f.__name__] = f; return f
# ---------------------------------------------------------------- heads
def swept(z0, side=9.0, nape=5.0, peak=.6): return curve([(0, z0 - peak * .5), (.18, z0), (.62, z0 + peak), (.80, z0 - 1.6), (1.02, 16.6), (1.30, 15.2), (1.42, side + 1.5), (1.56, side + 1.5), (1.66, 14.5), (1.92, 12.2), (2.1, nape + 2), (2.5, nape), (3.2, nape)])
def out_h(h, extra=()):
    o, hair = h.done(); return {'': o + list(extra), '_hair': hair}
@mesh
def head_m1():
    """a young man: a narrow jaw, brown hair to the ear pushed back, a short beard"""
    line = swept(20.0, 10, 5.5); h = Head(4, skin='#dca680', iris='#6b7a4e', brow=('#4a3220', '#6e4d30'), jw=.95, chin=.95, br=.9, nb=.92, nl=-.1, lf=1.1, ck=.15, line=line, stubble='#7d5a40', stub=.5, eo=.60, neck=.94, browin=.35, soft=3, tris=4000)
    cols = ('#4b3321', '#7c5633', '#b08a55'); h.beardshell(cols, .42, 1000, .35); D = h.cols = tuple(hx(q) for q in cols); h.hair(cols, (0, .75, -.30), lambda a, Z: 1.55 + .5 * ss(20, 25, Z), line, 1500, 7.5, 1.15); R = h.R
    for q in (-1, 1):
        for i, (x0, zz) in enumerate([(.3, 7.7), (.9, 7.85), (.5, 7.3)]): h.strand([h.touch(V(q * x0, -11, zz), .25), h.touch(V(q * (x0 + 1.2), -11, zz - .5), .5), h.touch(V(q * (x0 + 2.4), -10, zz - 1.7), .42)], [.3, .42, .06], [.22, .30, .05], (q * .3, -1, .1), 4, 4, D, h.L)
    for i in range(11):       # locks over the top, one fallen on the brow
        t0 = lerp(-1.05, 1.05, i / 10) + R.uniform(-.07, .07); a = h.on(t0, 1.02 - .10 * abs(t0), .5); Q = [a, h.touch(a + V(t0 * .8, 3.0, 3.4), 2.3), h.touch(a + V(t0 * 2.2, 8.0, 4.4), 2.3), h.touch(a + V(t0 * 3.6, 13.5, .5), 1.9), h.touch(a + V(t0 * 3.0, 17.5, -5.5), 1.5)]; h.strand(Q, [.25, .85, 1.0, .85, .08], [.12, .34, .42, .34, .05], lambda p: p - C0, 8)
    for i in range(13):      # what hangs at the ears and the nape
        u = lerp(-1, 1, i / 12); a_ = math.pi + u * 1.52; a = h.on(a_, 1.68 - .22 * abs(u), .95); o = V(math.sin(a_), -math.cos(a_), 0); ln = R.uniform(7.0, 9.5) * (1 - .25 * abs(u)); h.strand([a, a + o * .5 + V(0, 0, -ln * .35), a + o * .25 * (1 - abs(u)) + V(0, 0, -ln * .7), a - o * (.5 + R.uniform(-.3, .3)) + V(0, 0, -ln)], [1.0, 1.45, 1.25, .08], [.4, .55, .45, .05], o, 6)
    a = h.on(.35, .98, 1.2); h.strand([a, h.touch(a + V(1.6, -1.4, -1.6), 1.0), h.touch(a + V(2.9, 0, -4.2), .6), h.touch(a + V(3.3, 0, -5.6), .5)], [.3, .5, .4, .05], [.2, .25, .2, .04], (.4, -1, .3), 6)
    return out_h(h, [chestskin(h.a['skin'])])
@mesh
def head_m2():
    """a broad man: heavy brow, a nose once broken, dark hair tied behind and a great beard"""
    line = swept(20.6, 12, 7.0, 1.0); h = Head(6, skin='#cf9672', deep='#a96a4e', red='#c17257', iris='#4d3a2a', brow=('#241812', '#3c281b'), jw=1.10, jr=1.12, chin=1.15, cb=1.1, br=1.25, nb=1.28, nl=-.35, hump=.55, w=1.05, wj=1.05, lf=.95, eo=.50, et=-.03, browth=1.45, browup=-.30, browin=.1, neck=1.10, age=.45, line=line, stubble='#2c1d15', stub=.85, tris=3900)
    cols = ('#23160f', '#46301f', '#6e4d33'); D = h.cols = tuple(hx(q) for q in cols); R = h.R; h.hair(cols, (0, .93, .05), lambda a, Z: 1.0, line, 1300, 9, .8); h.beardshell(cols, .75, 1000, .9)
    b = Field((-11, -16, -9), (11, 4, 13), .30); b.ell((0, -8.0, .8), (5.6, 4.0, 4.2)); b.ell((0, -9.4, -2.4), (4.2, 2.8, 4.4), 2.2)
    for q in (-1, 1): b.chain([(q * 8.0, -1.0, 9.0), (q * 7.4, -1.8, 5.0), (q * 5.0, -5.6, 2.4)], [.9, 2.1, 2.9], 1.4)
    b.ell((0, -12.0, 5.9), (2.3, 1.9, .95), .5, cut=True); gr = lambda X, Y, Z: .55 * (np.abs(np.sin(np.arctan2(X, -(Y - 3)) * 11 + 2.0 * noise(X * .4, Z * .28, 2.0))) ** .6 - .6); b.push(gr); q = b.mesh(1500); q.normals(); g = gr(q.p[:, 0], q.p[:, 1], q.p[:, 2]); q.c = np.clip(lerp(D[0], D[1], np.clip(.6 + g * 1.4, 0, 1)[:, None]), 0, 1); q.shade(b, 1.5, (.55, .5, .5), .05); h.L.append(q)
    for row, (n, z0, ln) in enumerate([(11, 5.6, 6.2), (10, 2.6, 6.6)]):
        for i in range(n): u = lerp(-1, 1, (i + .5 * (row % 2)) / (n - 1)) + R.uniform(-.04, .04); au = min(1, abs(u)); o = V(math.sin(u * 1.45), -math.cos(u * 1.45), 0); a = V(7.9 * math.sin(u * 1.45), -11.3 + 11.0 * au ** 1.8 + row * .2, z0 + 4.6 * au ** 1.6); l = ln * (1 - .35 * au); h.strand([a - o * 1.0 + V(0, 0, .8), a + o * .35 + V(0, 0, -.2 * l), a + o * .4 + V(-u * .6, -.3, -.6 * l), a - o * .1 + V(-u * 1.9, -.7, -1.05 * l)], [.5, 1.25, 1.15, .08], [.2, .55, .45, .05], o, 6, 4, D, h.L)
    for i in range(5): u = (i - 2) / 2; h.strand([V(u * 2.0, -11.0, .6), V(u * 1.9, -12.3 + .4 * abs(u), -2.4), V(u * 1.2, -11.6, -6.2), V(u * .4 + R.uniform(-.4, .4), -10.6, -8.8 + abs(u) * 1.6)], [.7, 1.0, .8, .08], [.4, .7, .6, .06], (0, -1, 0), 6, 4, D, h.L)
    for q in (-1, 1):
        for i, (x0, zz) in enumerate([(.15, 7.9), (.8, 8.1), (.4, 7.3)]): h.strand([V(q * x0, -11.0 + .1 * i, zz), V(q * (x0 + 1.5), -11.7 + .15 * x0, zz - .7), V(q * (x0 + 3.0), -10.8 + .2 * x0, zz - 2.6), V(q * (x0 + 3.5), -9.9, zz - 5.2)], [.5, .95, .8, .07], [.45, .65, .5, .05], (q * .3, -1, .15), 6, 4, D, h.L)
    for i in range(9): t0 = lerp(-1.1, 1.1, i / 8) + R.uniform(-.05, .05); a = h.on(t0, .92 - .06 * abs(t0), .3); kn = V(0, 12.5, 17.3); h.strand([a, h.touch(lerp(a, kn, .3) + V(0, 0, 4), 1.5), h.touch(lerp(a, kn, .65) + V(0, 0, 4), 1.6), kn], [.3, .85, .95, .5], [.12, .30, .36, .3], lambda p: p - C0, 8)
    kn = V(0, 12.5, 17.0); g = lock([kn + V(0, -.2, .5), kn + V(0, 1.4, -.9)], [1.5, 1.4], [1.4, 1.3], (0, 0, 1), 2, 0, 8); g.paint(hx('#7a5a3a')); h.H.append(g)
    for i in range(7): a = i / 7 * 6.283; h.strand([kn + V(0, 1.0, -.4), kn + V(math.cos(a) * 1.1, 2.0 + math.sin(a) * .7, -3.0), kn + V(math.cos(a) * 1.3, 1.4 + math.sin(a) * .7, -7.0), kn + V(math.cos(a) * .7, .6, -11.5 + R.uniform(-1.5, 1.5))], [.8, 1.1, .95, .06], [.7, .9, .7, .05], (0, 1, .2), 6)
    return out_h(h, [chestskin(h.a['skin'])])
@mesh
def head_m3():
    """Old Aslak: bald on the crown, white hair to the shoulders and a white beard to the breast; tired eyes, a grief he does not speak of"""
    line = curve([(0, 28), (.5, 27.5), (.9, 24.5), (1.15, 19.5), (1.36, 16.5), (1.46, 13), (1.56, 13), (1.68, 14.5), (1.95, 11), (2.2, 5), (3.2, 5)]); back = lambda a: line(a) - 5.0 * ss(1.5, 2.6, a) * 0; h = Head(9, skin='#d6a488', deep='#a8705a', red='#c67c66', iris='#7d93a0', brow=('#9a948a', '#d9d4c8'), jw=.95, cb=1.18, br=1.12, nb=1.12, nl=.45, hump=.35, nz=-.45, lf=.7, mc=-.45, eo=.47, et=.20, hood=.75, bag=1.2, age=1.15, sunk=.75, browth=1.5, browup=-.25, browin=.75, neck=.92, line=line, scalp='#b9a090', tris=4500, stubble='#b8b0a4', stub=.6, rosy=.12)
    cols = ('#8d877e', '#cdc8bd', '#f0ede4'); D = h.cols = tuple(hx(q) for q in cols); R = h.R
    h.hair(cols, (0, .25, .97), lambda a, Z: 1.0 + .5 * ss(18, 12, Z), line, 1200, 9, .9, edge=.8); h.beardshell(cols, .6, 900, .8)
    for i in range(18): u = lerp(-1, 1, i / 17); a_ = math.pi + u * 1.72; o = V(math.sin(a_), -math.cos(a_), 0); a = h.touch(V(8 * o[0], 1.6 + 9 * o[1], 15.6 - 1.5 * abs(u) + R.uniform(-1, 1)), 1.0); ln = R.uniform(13.5, 17.5) + 2.0 * (abs(u) > .75); w = R.uniform(-.7, .7); h.strand([a + V(0, 0, 1.6), a + o * .6 + V(0, 0, -ln * .25), a + o * (.5 + .4 * abs(u)) + V(w * .5, 0, -ln * .6), a + o * 1.2 + V(-w, -1.5 * (abs(u) > .75), -ln)], [.7, 1.35, 1.25, .07], [.3, .5, .42, .05], o, 6)
    b = Field((-11, -18, -22), (11, 4, 13), .32); b.ell((0, -8.2, .8), (4.9, 3.6, 4.4)); b.chain([(0, -9.6, -1), (0, -10.8, -8), (.4, -11.6, -14), (.2, -11.6, -18.5)], [3.7, 3.5, 2.4, .7], 2.0, flat=1.35, up=(1, 0, 0))
    for q in (-1, 1): b.chain([(q * 7.6, -1.2, 9.0), (q * 6.6, -2.4, 4.6), (q * 4.2, -6.2, 1.6)], [.8, 1.7, 2.6], 1.4)
    b.ell((0, -11.8, 5.8), (2.2, 1.9, .85), .5, cut=True); gr = lambda X, Y, Z: .55 * (np.abs(np.sin(X * 1.5 * (1 + .045 * np.maximum(0, -Z)) + 1.4 * np.sin(Z * .33) + 1.6 * noise(X * .3, Z * .18, 2.0))) ** .6 - .6); b.push(gr); q = b.mesh(1500); q.normals(); g = gr(q.p[:, 0], q.p[:, 1], q.p[:, 2]); q.c = np.clip(lerp(D[0], D[1], np.clip(.72 + g * 1.4, 0, 1)[:, None]) * (1 + .1 * ss(-4, -16, q.p[:, 2]))[:, None], 0, 1); q.shade(b, 1.5, (.62, .60, .62), .05); BW = blend((1.545, 'Head'), (1.40, 'Spine2')); q.wt = lambda p: {k: v * (.45 if k.endswith('Spine2') else 1) + (.55 * (1 - 0) * wt_s(p) if k.endswith('Head') else 0) for k, v in BW(p).items()}; h.L.append(q)
    def bs(*k, **w): g = h.strand(*k, cols=D, dest=h.L, **w); g.wt = q.wt; return g
    for i in range(13): u = lerp(-1, 1, i / 12) + R.uniform(-.05, .05); au = min(1, abs(u)); o = V(math.sin(u * 1.4), -math.cos(u * 1.4), 0); a = V(7.0 * math.sin(u * 1.4), -10.9 + 10.2 * au ** 1.8, 4.6 + 4.6 * au ** 1.6 - 1.2 * (au < .25)); l = 13.5 * (1 - .52 * au) * R.uniform(.9, 1.1); s_ = R.uniform(-.8, .8); bs([a - o * .8 + V(0, 0, .8), a + o * .5 + V(0, -.2, -.2 * l), a + o * .5 + V(-u * 1.2 + s_ * .5, -.9, -.6 * l), a - o * .3 + V(-u * 3.0 - s_, -1.5, -1.05 * l)], [.45, 1.05, 1.0, .07], [.2, .5, .42, .05], o, seg=7)
    for i in range(6): u = (i - 2.5) / 2.5; s_ = R.uniform(-.6, .6); bs([V(u * 2.4, -12.4 + .7 * abs(u), -3), V(u * 2.2 + s_, -14.2 + .9 * abs(u), -9), V(u * 1.4 - s_, -14.2 + .6 * abs(u), -14.5), V(u * .7 + s_ * .5, -12.8, -20.5 + abs(u) * 2.6)], [.6, 1.05, .8, .07], [.35, .6, .5, .05], (0, -1, 0), seg=7)
    for q_ in (-1, 1):
        for i, (x0, zz) in enumerate([(.15, 7.8), (.8, 7.9), (.4, 7.2)]): h.strand([V(q_ * x0, -11.0 + .1 * i, zz), V(q_ * (x0 + 1.4), -11.7 + .15 * x0, zz - .9), V(q_ * (x0 + 2.6), -11.0 + .2 * x0, zz - 3.4), V(q_ * (x0 + 2.8), -10.6, zz - 7.0)], [.45, .9, .8, .07], [.4, .6, .5, .05], (q_ * .3, -1, .15), 6, 4, D, h.L)
    return out_h(h, [chestskin(h.a['skin'])])
def wt_s(p): return ss(1.545, 1.40, p[:, 2])
@mesh
def head_m4():
    """a fisherman: skin like leather, eyes screwed up against the glitter, a grizzled beard under the jaw, a knitted cap"""
    line = swept(19.5, 11, 6.5); h = Head(12, skin='#c08360', deep='#935840', red='#bd6347', lip='#985848', iris='#6f93a6', brow=('#5d5449', '#8f8576'), jw=1.02, cb=1.15, br=1.15, nb=1.15, nl=.15, hump=.25, lf=.75, lw=1.08, mc=.15, eo=.40, et=.0, hood=.6, bag=.9, age=.95, sunk=.2, browth=1.3, browup=-.35, browin=.45, neck=1.02, line=line, scalp='#6d655a', stubble='#8b8073', stub=.55, tris=4500, rosy=.22)
    cols = ('#5a5249', '#968c7d', '#cfc7b8'); D = h.cols = tuple(hx(q) for q in cols); R = h.R; z_ = h.zone; h.zone = lambda X, Y, Z: z_(X, Y, Z) * (1 - ss(1.30, .85, np.sqrt((X / 4.0) ** 2 + ((Z - 7.2) / 3.9) ** 2)) * ss(-3, -5, Y)); h.beardshell(cols, .75, 1200, 1.1); h.zone = z_
    for i in range(13): u = lerp(-1, 1, i / 12); au = abs(u); o = V(math.sin(u * 1.45), -math.cos(u * 1.45), 0); a = V(7.7 * math.sin(u * 1.45), -9.9 + 9.8 * au ** 1.8, 2.6 + 5.6 * au ** 1.7); l = 4.6 * (1 - .25 * au) * R.uniform(.85, 1.15); h.strand([a - o * .8 + V(0, 0, .8), a + o * .5 + V(0, 0, -.25 * l), a + o * .5 + V(-u * .4, -.2, -.65 * l), a + V(-u * 1.0, -.4, -1.1 * l)], [.5, 1.05, .95, .07], [.2, .45, .4, .05], o, 5, 4, D, h.L)
    for i in range(14): u = lerp(-1, 1, i / 13); a_ = math.pi + u * 1.35; o = V(math.sin(a_), -math.cos(a_), 0); a = h.touch(V(8 * o[0], 1.6 + 9 * o[1], 14.5), .8); ln = R.uniform(8.0, 10.0); h.strand([a + V(0, 0, 1.6), a + o * .5 + V(0, 0, -ln * .3), a + o * .2 + V(0, 0, -ln * .7), a + o * 1.1 + V(0, 0, -ln)], [.7, 1.25, 1.1, .07], [.3, .45, .4, .05], o, 5, dest=h.L)
    # the cap, knitted: ribs that run up to its top, a brim turned up
    WD, WM, WL = hx('#4e2a24'), hx('#8c4436'), hx('#b96a50'); c = Field((-12.5, -13.5, 11), (12.5, 16, 32), .24); tilt = rot(-.10, .04, 0); c.ell((0, 2.0, 18.2), (10.1, 11.9, 9.6), 0, tilt); c.ell((1.0, 4.2, 26.2), (5.0, 5.4, 3.0), 3.5); X, Y, Z = c.grid()[1:]; lo = 17.6 - .16 * (Y - 1.6) + .02 * X; c.d = np.maximum(c.d, lo - Z).astype(F)
    a = np.arctan2(X, -(Y - 1.6)); c.push(lambda X, Y, Z: .20 * (np.abs(np.sin(a * 21 + .5 * np.sin(Z * .5))) ** .7 - .5) * ss(0, 3, np.hypot(X, Y - 2.5) - 1) + .28 * (noise(a * 2, Z * .3, 1) - .5)); c.put(lambda X, Y, Z: np.maximum(np.abs(np.sqrt((X / 10.6) ** 2 + ((Y - 1.9) / 12.4) ** 2) * 11.4 - 11.4) - .75, np.abs(Z - lo - 1.5) - 1.7) - .35 + .10 * np.sin(a * 42), V(-12, -13, 14), V(12, 16, 23), .3)
    X0, Y0, Z0 = X, Y, Z; c.d = np.maximum(c.d, -(((X / 9.0) ** 2 + ((Y - 1.6) / 10.7) ** 2) ** .5 * 9.8 - 9.8) - 30 * ss(17.0, 21.5, Z)).astype(F); k = c.mesh(2600); k.normals(); x, y, z = k.p.T; aa = np.arctan2(x, -(y - 1.6)); rb = np.abs(np.sin(aa * 21 + .5 * np.sin(z * .5))); k.c = lerp(lerp(WD, WM, np.clip(rb * 1.3, 0, 1)[:, None]), WL, (ss(.45, .8, noise(x * .5, y * .5, z * .5)) * .5)[:, None]) * (.9 + .2 * noise(x * 3, y * 3, z * 3))[:, None]; k.c = lerp(k.c, hx('#c9b48d'), (np.exp(-((z - (17.6 - .16 * (y - 1.6)) - 2.5) / .35) ** 2) * ss(9.6, 10.6, np.hypot(x, (y - 1.8) * .87)) * .75)[:, None]); k.shade(c, 1.2, (.55, .48, .5), .08); h.L.append(k)
    return out_h(h, [chestskin(h.a['skin'])])
FEM = dict(jw=.80, jr=.72, chin=.66, br=.12, nb=.74, nl=-.85, lf=1.30, lw=.86, eo=.72, et=-.14, es=1.10, neck=.78, browth=.55, browup=.30, browin=.55, pit=0, soft=9, cx=.90, squash=1.0, lash=True, size=.0098, wj=.97, lip='#b5594f', rosy=.18)
@mesh
def head_f1():
    """a young woman: round-cheeked, flaxen hair parted in the middle, one long braid laid over her shoulder"""
    line = swept(20.6, 13, 6.0, .2); h = Head(15, **dict(FEM, skin='#e6b594', deep='#c48870', red='#dc8a74', iris='#5a86a0', brow=('#9a7240', '#c09a5c'), ck=.45, line=line, tris=4200)); cols = ('#8f6632', '#cda05a', '#efd08f'); h.cols = tuple(hx(q) for q in cols); R = h.R
    h.hair(cols, (0, .80, -.62), lambda a, Z: 1.35, line, 2200, 10, .85, part=.8)
    for q in (-1, 1):
        for i in range(5): a = h.on(q * (.10 + .15 * i), .95 + .08 * i, .8); Q = [a, h.touch(a + V(q * 2.6, 1.6, .4 - i * .3), 1.6), h.touch(V(q * 8.6, 3.0, 17.0 - i * 1.4), 1.7), h.touch(V(q * 6.0, 11, 11.5 - i * .9), 1.5), V(q * .8, 11.4, 8.2)]; h.strand(Q, [.25, .85, 1.0, .9, .5], [.14, .32, .38, .36, .3], lambda p: p - C0, 9)
    P = [V(0, 11.6, 9.0), V(3.6, 10.6, 4.4), V(8.0, 5.5, -.8), V(9.4, -3.2, -5.4), V(8.8, -11.6, -12.5), V(8.0, -15.2, -22.0), V(7.0, -14.4, -33.0)]; L = h.braid(P, 2.3, 21, up=lambda p: V(p[0] * .35, p[1] - 2, 6 if p[2] > -8 and p[1] > -8 else 0), tie='#a2402f'); w = blend((1.60, 'Head'), (1.50, 'Spine2'), (1.30, 'Spine2'))
    for g in L: g.wt = w
    for q, x0 in ((1, 3.0), (-1, 2.4)): a = h.on(q * x0 / 9, 1.0, .9); h.strand([a, h.touch(a + V(q * 2.2, -.6, -1.6), 1.2), h.touch(V(q * 8.2, -4.6, 13.5), .9), h.touch(V(q * 8.0, -4.4, 9.0), .7), h.touch(V(q * 7.4, -4.4, 5.0), .6)], [.2, .42, .4, .32, .04], [.14, .24, .22, .16, .03], (q, -1, .2), 8)      # what the wind took
    return out_h(h, [chestskin(h.a['skin'], .10)])
@mesh
def head_f2():
    """a grown woman, her hair put up under a linen headscarf tied behind"""
    line = swept(20.2, 13, 6.0, .2); h = Head(18, **dict(FEM, skin='#dba684', deep='#b57a5e', red='#cf7c64', iris='#6d5236', brow=('#4f301c', '#74492b'), jw=.86, jr=.78, chin=.76, ck=.30, nl=-.6, nb=.82, lf=1.2, eo=.64, browth=.70, age=.15, line=line, tris=4200)); cols = ('#4e2c18', '#7d4a28', '#a96f41'); h.cols = tuple(hx(q) for q in cols); h.hair(cols, (0, .80, -.62), lambda a, Z: .55, line, 900, 10, .5, part=.3, edge=.5); hr = h.H; h.H = []; h.L += hr
    LD, LM, LL = hx('#a49a86'), hx('#d9d1bd'), hx('#f1ecdd'); cb = comb((0, .93, -.42)); ed = curve([(0, 22.6), (.5, 22.0), (.9, 19.8), (1.2, 16.6), (1.5, 12.6), (1.75, 9.0), (2.1, 6.0), (3.2, 4.6)])
    def fold(X, Y, Z): psi, th = cb(X, Y, Z); return .42 * (np.abs(np.sin(psi * 5.0 + 3.2 * noise(psi * 1.6, th * 1.2, 7.7))) ** .8 - .5) * ss(.10, .7, th) * (.35 + .65 * ss(2.4, 1.0, th))
    def t(X, Y, Z): a = az(X, Y); e = Z - ed(a); return (1.05 + .5 * ss(0, 4, e)) * ss(-.5, .5, e) - 2.8 * ss(.1, -.7, e) + .34 * np.exp(-((e - .55) / .5) ** 2) + fold(X, Y, Z) * ss(0, 1.5, e) + 1.3 * np.exp(-((X / 6) ** 2 + ((Y - 11.5) / 4) ** 2 + ((Z - 12) / 5) ** 2))
    def col(q): v = fold(*q.p.T); n = noise(*(q.p.T * .4)); return lerp(lerp(LD, LM, np.clip(.75 + v * 1.6, 0, 1)[:, None]), LL, (ss(.5, .8, n) * .6)[:, None])
    h.shell(t, 2400, col, dest=h.H, bury=1.2); kn = h.touch(V(0, 12, 7.0), .7, (h.g,)); g = Field(kn - 4, kn + 4, .25); g.ell(kn, (1.9, 1.3, 1.5)); g.ell(kn + V(1.7, .1, .5), (1.5, .9, 1.1), .5); g.ell(kn + V(-1.6, .1, .3), (1.4, .9, 1.0), .5); g.push(lambda X, Y, Z: .18 * np.sin(np.arctan2(Z - kn[2], X) * 7)); q = g.mesh(300); q.paint(LM); q.shade(g, .9, (.6, .56, .55), .1); h.H.append(q)
    for s_, ln in ((1, 13), (-1, 10.5)): g = lock([kn + V(s_ * .4, .6, -.4), kn + V(s_ * 2.0, 1.3, -ln * .4), kn + V(s_ * 2.6, .8, -ln * .75), kn + V(s_ * 3.0, 1.3, -ln)], [.9, 1.9, 2.3, 2.6], [.5, .5, .4, .2], (0, 1, .2), 6, .5, 6); g.c = lerp(LD, LM, np.clip(.55 + .7 * noise(g.p[:, 0] * 1.4, g.p[:, 2] * .3), 0, 1)[:, None]); h.H.append(g)
    return out_h(h, [chestskin(h.a['skin'], .10)])
@mesh
def head_f3():
    """Hallveig, the village's godi: stern, no longer young, silver braids, one about her head and two down her breast, a mark of red ochre on her brow"""
    line = swept(20.9, 13, 6.0, .3); h = Head(21, **dict(FEM, skin='#d9a88c', deep='#a87460', red='#c07a68', iris='#8aa0a8', brow=('#77726a', '#a8a298'), jw=.88, jr=.80, chin=.80, cb=1.15, br=.45, nb=.84, nl=-.1, hump=.22, lf=.85, lw=.92, mc=-.30, eo=.56, et=-.06, browth=.85, browup=.05, browin=-.10, age=.38, bag=.35, sunk=.14, soft=12, squash=.7, line=line, tris=4600, rosy=.02, lip='#97574e')); cols = ('#7d7a76', '#b5b2ab', '#e6e4dc'); h.cols = tuple(hx(q) for q in cols); R = h.R
    k = h.face; x, y, z = k.p.T; mk = np.maximum(ss(.62, .30, np.abs(x)) * ss(16.4, 16.9, z) * ss(19.8, 19.2, z), np.maximum(ss(.66, .35, np.hypot(np.abs(x) - 1.75, z - 17.6)), ss(.55, .28, np.hypot(np.abs(x) - 3.0, z - 17.2)))) * ss(-6, -7.5, y); L0 = len(h.L); OC = hx('#8e2f22')
    for P_, r in (([V(0, -9, 19.4), V(0, -9, 18.2), V(0, -9, 16.8)], (.30, .40, .16)),) + tuple(([V(q * a - .01, -9, zz + b), V(q * a + .01, -9, zz - b)], (b, b)) for q in (-1, 1) for a, zz, b in ((1.65, 17.7, .34), (2.9, 17.35, .24))): g = lock([h.touch(v, .05) for v in P_], r, [.05] * len(r), (0, -1, .3), 4 if len(P_) > 2 else 1, .2, 6); g.paint(OC); h.L.append(g)
    h.hair(cols, (0, .80, -.62), lambda a, Z: 1.25, line, 1800, 10, .85, part=.8)
    ring_ = [h.on(a, .98 + .10 * math.cos(a), 1.75) for a in np.linspace(-math.pi, math.pi, 19)]; h.braid(ring_, 1.30, 26, up=lambda p: p - C0, tie=None, taper=0, seg=3)
    for q in (-1, 1):
        P = [h.touch(V(q * 8, 4.6, 13.5), 1.0), V(q * 9.4, 4.0, 8.0), V(q * 9.4, .5, 1.5), V(q * 9.0, -5.0, -5.0), V(q * 8.2, -12.0, -12.0), V(q * 7.6, -15.6, -20), V(q * 7.0, -15.4, -29)]; L = h.braid(P, 1.8, 19, up=lambda p, q=q: V(q * 3, p[1] - 2, 3 if p[1] > -8 else 0), tie='#c0a05c'); w = blend((1.60, 'Head'), (1.50, 'Spine2'), (1.30, 'Spine2'))
        for g in L: g.wt = w
    return out_h(h, [chestskin(h.a['skin'], .10)])
exec(open(os.path.join(HERE, 'people_wear.py')).read()) if os.path.exists(os.path.join(HERE, 'people_wear.py')) else None
# ---------------------------------------------------------------- the work
def do_rig():
    arm, old = rig(SRC, CLIPS); g = globals(); exec(open(os.path.join(HERE, 'finish.py')).read(), g); exec(open(os.path.join(HERE, 'gait.py')).read(), g)
    def more():
        gaits(arm); feet_in(arm, 'idle', 20); feet_in(arm, 'idle_look', 20)
        for n in ('leap', 'swim', 'tread'): a = bpy.data.actions.get(n); a and bpy.data.actions.remove(a)
    finish(arm, [], CLIPS, os.path.join(CACHE, 'rig.glb'), old, more)
    for a in bpy.data.actions: a.use_fake_user = True
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(CACHE, 'rig.blend')); json.dump(STRIDE, open(os.path.join(CACHE, 'stride.json'), 'w'))
def do_join(out, names, clips=True):
    bpy.ops.wm.open_mainfile(filepath=os.path.join(CACHE, 'rig.blend')); arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    if not clips:
        for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    have = [f[:-4] for f in sorted(os.listdir(CACHE)) if f.endswith('.pkl')]; obs = [takeout(arm, n) for n in have if any(n == k or n.startswith(k + '_') for k in names)]
    for o in bpy.data.objects: o.hide_set(False); o.hide_viewport = False; o.hide_render = False; o.select_set(True)
    if arm.animation_data: arm.animation_data.action = None
    for b in arm.pose.bones: b.matrix_basis = Matrix()
    bpy.context.scene.render.fps = 30; bpy.ops.export_scene.gltf(filepath=os.path.abspath(out), export_format='GLB', use_selection=True, export_animations=clips, export_animation_mode='ACTIONS', export_force_sampling=True, export_optimize_animation_size=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_apply=False, export_yup=True, export_skins=True, export_def_bones=False); print('FIGURE', out, os.path.getsize(out), [a.name for a in bpy.data.actions])
if __name__ == '__main__':
    os.makedirs(CACHE, exist_ok=True)
    if A_[0] == 'rig': do_rig()
    elif A_[0] == 'part':
        import time
        for n in A_[1:]:
            t0 = time.time(); r = M[n]()
            for f in os.listdir(CACHE):
                if f == n + '.pkl' or f.startswith(n + '_'): os.remove(os.path.join(CACHE, f))
            for k, parts in (r.items() if isinstance(r, dict) else [('', r)]):
                if parts: keepon(n + k, parts)
            print(n, round(time.time() - t0, 1), 's', flush=True)
    elif A_[0] == 'join': do_join(A_[1], A_[2:] or list(M), os.environ.get('NOCLIPS') is None)
