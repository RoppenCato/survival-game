"""blender -b --factory-startup -P tools/sculpt/hand.py -- data/hand : what he holds, wears on his back and makes of the wood (2026-12-26, for
chapter 0's play): the grip at 0,0,0, the haft up z, the edge toward +x; the arrow's point up z; logs, stumps, meat, the spit, and
Arnor's rowing boat (the bow toward -y, the water at z 0), whole and broken."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wood import *
O = Out(sys.argv[sys.argv.index('--') + 1]); ONLY = os.environ.get('ONLY'); Z_ = V(0, 0, 1); CORD = '#b89a68'
def add(name, L, vox=None, k=.55, ground=None, far=None):
    s = join(L) if isinstance(L, list) else L; ao(s, vox, k, ground); O.add(name, s, *([far] if far is not None else []))
def peg(p, d, r=.012, l=.012, c='#c3a37a'): p, d = np.array(p, float), unit(d); return log(p, p + d * l, r, c=c, sides=6, seg=1, bark=0, end=c)
def haft(L0, L1, r=.0155, c=PL, seed=3, bend=.012): return [log((0, 0, L0), (0, 0, L1), r * 1.12, r, c, seed, 9, 12, .05, bend=bend, up=(1, 0, 0), knots=2)]
def lash(p, d, r, n, w, c=CORD):    # turns of cord about a line
    p, d = np.array(p, float), unit(d); u = unit(np.cross(d, V(.3, .9, .2))); v = np.cross(d, u); return cord([p + d * w * (t / (n * 8)) + (u * math.cos(t / 8 * 6.283) + v * math.sin(t / 8 * 6.283)) * r for t in range(n * 8 + 1)], .0048, c)
def knapped(f, seed, c='#8d9196', lt='#c2c8c8', n=1500, edge=None):    # struck stone: flat scars, pale where the edge is
    X, Y, Z = f.grid()[1:]; f.push(lambda X, Y, Z: .0045 * (np.abs((noise(X * 34 + seed, Y * 34, Z * 34) * 5) % 1 - .5) - .25)); m = f.mesh(n); m.normals(); p = m.p; k = .62 + .75 * np.floor(noise(p[:, 0] * 30 + seed, p[:, 1] * 30, p[:, 2] * 30) * 4) / 4; m.c = np.clip(hx(c) * k[:, None], 0, 1)
    if edge is not None: m.c = lerp(m.c, hx(lt), np.clip(edge(p), 0, 1)[:, None])
    return m
def grip(a=-.10, b=.06, r=.0195): return lash((0, 0, a), Z_, r, int((b - a) / .0095), b - a, '#6b4a33')
# --- tools
f = Field((-.10, -.05, .33), (.17, .05, .55), .0042); f.box((.030, 0, .43), (.085, .022, .036), rd=.010); X, Y, Z = f.grid()[1:]; t = np.clip((X - .02) / .10, 0, 1); f.d = np.maximum(np.maximum(np.abs(Y) - lerp(.024, .002, t ** .8), np.abs(Z - .43 + .012 * t) - lerp(.030, .062, t ** 1.4)), np.maximum(X - .128 + 9 * (Z - .425) ** 2, -X - .062)).astype(F)
hd = knapped(f, 3, edge=lambda p: ss(.085, .118, p[:, 0] + 6 * (p[:, 2] - .425) ** 2) * .8)
add('stoneAxe', haft(-.17, .515, .0165, seed=4) + [hd, grip()] + [lash((0, 0, .392), (.10, .06, 1), .029, 3, .030), lash((-.004, 0, .444), (-.12, .05, 1), .029, 3, .032), cord([(-.03, -.026, .40), (.012, -.030, .43), (.040, -.026, .468)], .005, CORD), cord([(-.03, .026, .468), (.012, .030, .43), (.040, .026, .40)], .005, CORD)])
f = Field((-.21, -.05, .38), (.26, .05, .58), .0046); f.chain([(-.17, 0, .455), (-.08, 0, .478), (0, 0, .484), (.10, 0, .472), (.215, 0, .425)], [.009, .025, .031, .026, .006], .02, flat=.85, up=(0, 1, 0)); hd = knapped(f, 9, edge=lambda p: ss(.13, .21, np.abs(p[:, 0])) * .7)
add('stonePick', haft(-.19, .55, .0170, seed=8) + [hd, grip()] + [lash((-.030 * s, 0, .462), (s * .55, .05, 1), .036, 3, .034) for s in (-1, 1)])
def sword():
    n, L0, L1 = 26, .055, .80; T = np.linspace(0, 1, n); P, C = np.zeros((n, 8, 3)), np.zeros((n, 8, 3)); W = lerp(.031, .023, T) * np.where(T > .86, np.sqrt(np.clip(1 - ((T - .86) / .145) ** 2, .0, 1)), 1); H = lerp(.0095, .0065, T)
    for i in range(n):
        w, h = W[i], H[i]; P[i] = [(x * w, y * h, lerp(L0, L1, T[i])) for x, y in ((1, 0), (.55, .8), (0, 1), (-.55, .8), (-1, 0), (-.55, -.8), (0, -1), (.55, -.8))]; g = .78 + .45 * noise(np.arange(8) * 1.9, T[i] * 5); C[i] = hx('#b48d5e') * g[:, None] * np.array([1.18, 1, .92, 1, 1.18, 1, .92, 1])[:, None]; C[i] = lerp(C[i], hx('#8a7a55') * .8, .5 * (noise(T[i] * 9, 3.1) > .72))
    return loft(P, C, -Z_, Z_, hx(END))
add('woodSword', [sword(), board((-.072, 0, .045), (.072, 0, .045), .030, .034, (0, 0, 1), '#8d6846', 5, 3, end='#a98358'), log((0, 0, -.075), (0, 0, .04), .0150, .0140, '#7c5a3c', 6, 9, 4, .02), grip(-.066, .030, .0165), ball((0, 0, -.092), (.026, .019, .022), 4, hx('#8d6846'), 10, 7, .10, 0)])
add('torch', haft(-.20, .34, .0165, '#6f543c', 5, .008) + [ball((0, 0, .385), (.046, .046, .075), 3, hx('#3a2a1f'), 14, 10, .30, 0), lash((0, 0, .315), Z_, .044, 9, .115, '#57412e'), lash((0, 0, .30), Z_, .024, 3, .02, CORD)])
# --- the bow: the string's side is -x; the page draws the string
def stave():
    n = 41; T = np.linspace(-1, 1, n); P, C = np.zeros((n, 8, 3)), np.zeros((n, 8, 3)); A = np.arange(8) / 8 * 6.283 + .39
    for i, t in enumerate(T): r = lerp(.0165, .0075, abs(t) ** 1.2) * (1.12 if abs(t) < .09 else 1); x = -.165 * abs(t) ** 2.1 + .030 * ss(.86, 1, abs(t)); P[i] = np.stack([x + np.cos(A) * r * .85, np.sin(A) * r * 1.15, np.full(8, t * .70)], 1); g = .75 + .5 * noise(A, np.full(8, t * 7 + 3)); C[i] = lerp(hx('#a9764a'), hx('#dcc08c'), ss(-.2, .8, np.cos(A))[:, None]) * g[:, None]
    return loft(P, C, -Z_, Z_, hx('#8a6a46'))
add('bow', [stave(), grip(-.055, .055, .0185)] + [lash((-.165 * .82 ** 2.1, 0, s * .575), (0, 0, 1), .0118, 3, .02 * s, CORD) for s in (-1, 1)])
def arrow(L0, L1, seed=1): 
    a = [log((0, 0, L0), (0, 0, L1), .0046, .0042, '#c9a87a', seed, 6, 4, .02)]; tip = np.array([(0, 0, L1 + .030)]); a.append(tube([(0, 0, L1 - .012), (0, 0, L1 + .004), (0, 0, L1 + .042)], [.0056, .0062, .0008], 6, 4, hx('#4a3a2e')))
    for k in range(3): q = k / 3 * 6.283 + .4; d = V(math.cos(q), math.sin(q), 0); P = np.array([[d * .004 + Z_ * (L0 + .015), d * .021 + Z_ * (L0 + .008)], [d * .004 + Z_ * (L0 + .07), d * .022 + Z_ * (L0 + .062)], [d * .004 + Z_ * (L0 + .13), d * .005 + Z_ * (L0 + .128)]]); a.append(sheet(P, np.repeat(hx('#d8d2c4' if k else '#8a8178')[None, None], 3, 0).repeat(2, 1), .0016))
    return a
add('arrow', arrow(-.42, .30))
q = [lathe([(.001, -.30), (.040, -.30), (.047, -.27), (.056, .05), (.060, .23), (.053, .23), (.048, .05), (.001, .05)], 18, lambda A, z, i: hx('#7a4f32') * (.72 + .55 * noise(np.cos(A) * 2 + 3, np.sin(A) * 2, z * 8))[:, None], bump=lambda A, z: .05 * np.sin(3 * A + z * 6)), lash((0, 0, .195), Z_, .0625, 3, .018, CORD), lash((0, 0, -.265), Z_, .050, 2, .012, CORD), tube([(.058, 0, -.27), (.066, 0, -.05), (.062, 0, .20)], [.0050, .0050], 5, 8, hx('#4b3020'))]
for i in range(9): a = i * 2.4; r = .011 * math.sqrt(i); s = join(arrow(-.42, .30, i)); s.p = s.p * V(1, 1, -1) + V(math.cos(a) * r, math.sin(a) * r, -.02 + (i % 3) * .012); s.f = s.f[:, ::-1]; s.n = None; s.normals(); s.p[:, 2] = np.maximum(s.p[:, 2], -.27); q.append(s)
add('quiver', q)
# --- the shield: its face toward +z, the hand behind the boss at 0
L = []; RD = .43; xs = np.linspace(-RD, RD, 8)
for i in range(7):
    a, b = xs[i], xs[i + 1]; m_ = (a + b) / 2; h = math.sqrt(max(.01, RD * RD - min(abs(a), abs(b)) ** 2)); s = board((m_, -h, .028), (m_, h, .028), b - a + .002, .016, (0, 0, 1), ['#a9794c', '#97683f', '#b5865a'], 70 + i, 8); r = np.hypot(s.p[:, 0], s.p[:, 1]); k = np.maximum(1, r / RD); s.p[:, 0] /= k; s.p[:, 1] /= k; s.n = None; s.normals(); L.append(s)
A = np.linspace(0, 6.283, 49); L.append(lock([V(math.cos(a) * RD, math.sin(a) * RD, .028) for a in A], [.016, .016], [.013, .013], lambda p: V(p[0], p[1], 0), 60, 0, 6)); L[-1].c = np.broadcast_to(hx('#6e472d'), L[-1].p.shape) * (.8 + .4 * noise(L[-1].p[:, 0] * 40, L[-1].p[:, 1] * 40))[:, None]
for i in range(26): a = i / 26 * 6.283; L.append(peg((math.cos(a) * (RD - .022), math.sin(a) * (RD - .022), .030), Z_, .006, .010, '#3d2a1c'))
L += [lathe([(.098, .034), (.095, .044), (.074, .050), (.066, .078), (.040, .104), (.001, .112)], 20, lambda A, z, i: hx('#8a6a48') * (.72 + .5 * noise(np.cos(A) * 2, np.sin(A) * 2, z * 20))[:, None])] + [peg((math.cos(a) * .086, math.sin(a) * .086, .044), Z_, .006, .007, '#3d2a1c') for a in np.arange(6) * 1.047]
L += [board((-RD * .86, 0, .012), (RD * .86, 0, .012), .045, .020, (0, 0, 1), '#7c5a3c', 4, 5)]
add('shield', L)
# --- what lies about: a branch, a loose stone, a tuft of cut grass, split wood
add('branch', [log((-.42, 0, .022), (.42, .05, .026), .021, .012, '#7a6146', 5, 7, 8, .14, bend=.03, knots=3), log((.05, .02, .03), (.30, .22, .07), .010, .005, '#7a6146', 6, 5, 4, .1), log((-.18, 0, .03), (-.02, -.17, .05), .009, .005, '#7a6146', 7, 5, 4, .1)], ground=0)
add('looseStone', [cobble((0, 0, .055), (.095, .075, .062), 5, '#a29c92', 11, 8), cobble((.13, .04, .035), (.052, .045, .038), 9, '#928b84', 9, 6)], ground=0)
add('firewood', [split((-.19, 0, 0), (.19, 0, 0), .062, 1.1, 1.5, 4)])
g = []; R = np.random.RandomState(6); n = 60; a = R.uniform(0, 6.283, n); r = R.uniform(0, .022, n); g.append(straws(np.stack([np.full(n, -.20), np.cos(a) * r, np.sin(a) * r], 1), np.stack([np.ones(n), np.cos(a) * .10, np.sin(a) * .10], 1), np.stack([np.zeros(n), np.cos(a), np.sin(a)], 1), np.full(n, .42), .011, 3, ['#9aa957', '#b4b768', '#869a4c'])); g.append(lash((-.02, 0, 0), (1, 0, 0), .030, 3, .02, '#c9b06f')); add('grassSheaf', g)
# --- meat, raw and roasted, on its stick; hide; the spit's forks
def meat(c, lt, seed, dark=None):
    f = Field((-.15, -.09, -.08), (.15, .09, .08), .006); f.ell((0, 0, 0), (.105, .060, .048)); f.ell((.045, .012, .012), (.062, .050, .044), .02); f.ell((-.06, -.01, .004), (.055, .046, .040), .02); f.push(lambda X, Y, Z: .006 * (noise(X * 22 + seed, Y * 22, Z * 22) - .5)); m = f.mesh(1400); m.normals(); p = m.p; st = noise(p[:, 0] * 9 + seed, p[:, 1] * 34, p[:, 2] * 34); m.c = lerp(hx(c) * (.75 + .5 * st)[:, None], hx(lt), (ss(.60, .72, noise(p[:, 0] * 14 + seed, p[:, 1] * 40, p[:, 2] * 18)) * .75)[:, None])
    if dark: m.c = lerp(m.c, hx(dark), (ss(.45, .75, fbm(p[:, 0] * 16, p[:, 1] * 16, p[:, 2] * 16)) * .7)[:, None])
    return m
stick = log((-.62, 0, 0), (.62, 0, 0), .011, .009, '#8a6a48', 4, 7, 5, .06); add('meat', [meat('#a8433a', '#e8cdb8', 2)]); add('spitRaw', [stick, meat('#a8433a', '#e8cdb8', 2)]); add('spitDone', [stick, meat('#8a4a26', '#c98a4a', 2, '#3f2013')])
add('spitFork', [log((0, 0, -.1), (0, 0, .52), .016, .013, '#7a6146', 4, 7, 5, .08), log((0, 0, .50), (0, .05, .62), .011, .007, '#7a6146', 5, 6, 3, .08), log((0, 0, .50), (0, -.05, .62), .011, .007, '#7a6146', 6, 6, 3, .08)], ground=0)
# --- the trunk in lengths, and what is left of the tree
TR = {'pine': ('#7b5a42', '#d9b27c'), 'birch': ('#dcd8cd', '#d8c199'), 'oak': ('#6a5c4c', '#b98f62')}
def birchy(s):
    p = s.p; b = noise(p[:, 0] * 3.2, p[:, 1] * 22, p[:, 2] * 22); k = ss(.66, .72, b) * (np.abs(p[:, 0]) < .72); s.c = lerp(s.c, hx('#2f2a27'), (k * .85)[:, None]); return s
for k, (bk, en) in TR.items():
    a = log((-.75, 0, .165), (.75, 0, .165), .172, .160, bk, 21, 16, 14, .10, en, 2, up=(0, 0, 1)); a = birchy(a) if k == 'birch' else a; add('trunk_' + k, [a, disc((.752, 0, .165), (1, 0, 0), .150, 3, en), disc((-.752, 0, .165), (-1, 0, 0), .160, 5, en)], ground=0)
    st = [log((0, 0, -.12), (0, 0, .30), .215, .180, bk, 23, 16, 7, .12, en)] + [log((0, 0, .12), (math.cos(q) * .42, math.sin(q) * .42, -.06), .085, .035, bk, 30 + i, 8, 5, .12) for i, q in enumerate((.4, 1.9, 3.3, 4.9))]; S = join(st + [disc((0, 0, .302), (0, 0, 1), .170, 7, en)]); q_ = S.p[:, 2] > .24; S.p[:, 2] += np.where(q_, (S.p[:, 0] * .16 + .02 * noise(S.p[:, 0] * 30, S.p[:, 1] * 30)), 0); add('stump_' + k, [S], ground=0)
f = Field((-.10, -.18, -.14), (.10, .18, .14), .0065); f.ell((0, 0, 0), (.040, .125, .070)); m = f.mesh(420); m.normals(); m.c = np.clip(hx('#e2c08c') * (.72 + .5 * noise(m.p[:, 1] * 40, m.p[:, 2] * 16, m.p[:, 0] * 30))[:, None], 0, 1); O.add('notch', m)
# --- Arnor's boat, a faering of 4.6 m: four strakes a side, ribs, thwarts, two pairs of tholes
RB = np.random.RandomState(17); LN = 2.35; TAR = '#4a3729'
def bw(t): return .72 * np.clip(1 - np.abs(t) ** 2.6, 0, 1) ** .74 + .016
def kz(t): return -.20 + .24 * np.abs(t) ** 4
def sz(t): return .34 + .46 * np.abs(t) ** 3
def hull(t, u, o=0.0): t, u = np.asarray(t, float), np.asarray(u, float); a = np.clip(u, 0, 1) * math.pi / 2; return np.stack(np.broadcast_arrays((bw(t) + o) * np.sin(a) ** .85, -LN * t * (.90 + .10 * u), kz(t) + (sz(t) - kz(t)) * (1 - np.clip(np.cos(a), 0, 1) ** 1.15) - o * .3), -1)
def strip(P, w, h, up, c, seg, seed=0): k = lock(P, w, h, up, seg, 0, 5); k.c = np.clip(hx(c) * (.78 + .44 * noise(k.p[:, 0] * 9 + seed, k.p[:, 1] * 4, k.p[:, 2] * 12))[:, None], 0, 1); k.normals(); return k
def boat(broken):
    L = []; NS = 5
    for s in (-1, 1):
        for i in range(NS):
            u0, u1 = i / NS * .96 + .02, (i + 1) / NS * .96 + .055; parts = [(-.985, .985)]
            if broken and s == 1 and i in (2, 3): parts = [(-.985, -.42 - .06 * i), (.16 + .05 * i, .985)]
            if broken and s == -1 and i == 3: parts = [(-.985, .30), (.62, .985)]
            fresh = not broken and (s, i) in ((1, 2), (1, 3), (-1, 3))
            for t0, t1 in parts:
                m = max(8, int(34 * (t1 - t0) / 1.97)); T = np.linspace(t0, t1, m); T0, T1 = T.copy(), T.copy()
                if broken and t0 > -.98: T0[0] += .05; T1[0] -= .04
                if broken and t1 < .98: T0[-1] -= .03; T1[-1] += .05
                r = np.stack([hull(T0, np.full(m, u0), .018), hull(T1, np.full(m, u1), .016), hull(T1, np.full(m, u1), -.004), hull(T0, np.full(m, u0), -.003)], 1); r[:, :, 0] *= s; base = lerp(col(PL, RB) * .85, hx(TAR), .20 + .35 * (1 - i / NS)) * RB.uniform(.92, 1.08); base = np.repeat(base[None], m, 0)
                if fresh: k = ss(-.50, -.44, T) * ss(.38, .32, T) if s == 1 else ss(.24, .30, T) * ss(.68, .62, T); base = lerp(base, hx('#d3aa70'), k[:, None] * .9)
                g = noise(T[:, None] * 14 + i * 7, np.array([0, .4, 0, .4])[None] + i, 3.0 + s); cc = base[:, None] * (.74 + .5 * g)[..., None] * np.array([.75, 1.05, 1.0, .8])[None, :, None]; L.append(loft(r, cc, V(0, 1, 0), V(0, -1, 0), base[0], i))
                for t in np.arange(t0 + .04, t1 - .03, .09): q = hull(t, u0 + .02, .019) * V(s, 1, 1); L.append(peg(q, unit(V(s, 0, -.25)), .008, .006, '#4b4a48'))
        T = np.linspace(-.985, .985, 26); q = hull(T, np.ones(26), .008); q[:, 0] *= s; q[:, 2] += .014; L.append(strip(q, [.034] * 2, [.022] * 2, (0, 0, 1), '#8d6c4a', 34))
        for t in (-.62, -.36, -.10, .16, .42, .66): q = hull(np.full(9, t), np.linspace(0, .93, 9), -.022); q[:, 0] *= s; L.append(strip(q, [.026] * 2, [.022] * 2, lambda p, s=s: unit(V(-p[0], 0, .6)), '#7a5e44', 10))
        for t in (-.16, .24): q = hull(t, 1.0, 0) * V(s, 1, 1); L += [log(q + V(0, .05, .02), q + V(0, .06, .13), .013, .011, '#6b523c', 3, 7, 2), board(q + V(0, .10, .035), q + V(0, -.12, .035), .05, .026, c=DARK, seg=2)]
    T = np.linspace(-.985, .985, 28); L.append(strip(np.stack([T * 0, -LN * T * .90, kz(T) - .025], 1), [.030] * 2, [.045] * 2, (0, 0, 1), '#54402f', 34))
    for sg in (-1, 1): L.append(strip([V(0, sg * LN * .80, -.06), V(0, sg * LN * .90, .06), V(0, sg * LN * .955, .40), V(0, sg * LN * .985, .74), V(0, sg * LN * 1.005, .98)], [.030, .046, .066, .078, .030], [.040, .050, .050, .050, .035], (0, sg, .3), '#6b4f37', 14))
    for t in ((-.34, .06, .46) if not broken else (-.34, .46)): h = hull(np.full(40, t), np.linspace(0, 1, 40), -.02); x = float(np.interp(.14, h[:, 2], h[:, 0])); y = float(np.interp(.14, h[:, 2], h[:, 1])); L.append(board((-x, y, .14), (x, y, .14), .21, .030, c=PL if t != .06 else ['#d0a770'], seg=5))
    for y in np.arange(-1.45, 1.46, .16):
        if broken and RB.rand() < .45: continue
        t = -y / LN; h = hull(np.full(40, t), np.linspace(0, 1, 40), -.02); x = float(np.interp(-.06, h[:, 2], h[:, 0])) - .02; L.append(board((-x, y, -.075), (x, y, -.075), .145, .018, c=GREY if broken else PL, seg=4))
    if broken: L += [board((.95, -.7, -.16), (1.35, .55, -.17), .17, .018, c=GREY, rag=.06), board((-1.15, .2, -.17), (-.95, 1.35, -.16), .16, .018, c=GREY, rag=.05)]
    return L
add('rowboat', boat(False), vox=.05); add('rowboatBroken', boat(True), vox=.05)
add('oar', [log((0, 0, 0), (0, 0, 1.95), .019, .021, PL, 5, 8, 8, .02), log((0, 0, -.13), (0, 0, .02), .014, .016, '#8a6a48', 6, 8, 2, .02), board((0, 0, 1.88), (0, 0, 2.55), .125, .020, (1, 0, 0), PL, 7, 5, taper=.92)])      # the grip at 0, the blade up z
O.save()
