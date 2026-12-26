"""A longship for the 3D island's sea (2026-12-26, for the kraken's meeting): 23 metres of overlapping oak boards on ribs, a deck of loose
planks, sea chests to row from, round shields along the rail, a dragon's head and a curled tail, the yard lowered and the sail bound for a
storm. After the game's longship (Colin, AD's, 2026-11): red and bone. The bow toward -y, the water at z 0."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wood import *
out = sys.argv[sys.argv.index('--') + 1]; O = Out(out); R = np.random.RandomState(31); LN, NS = 11.2, 9; L = []
RED, BONE, OCH, TAR = '#8f3427', '#d9cdb0', '#c08a35', '#3a2d25'
def peg(p, d, r=.012, l=.012, c='#c3a37a'): p, d = np.array(p, float), unit(d); return log(p, p + d * l, r, c=c, sides=6, seg=1, bark=0, end=c)
def lofted(P, w, h, up, c, seg, sides=4, seed=0, amp=.4):
    k = lock(P, w, h, up, seg, 0, sides); k.c = np.clip((c if isinstance(c, np.ndarray) else hx(c)) * (1 - amp / 2 + amp * noise(k.p[:, 0] * 5 + seed, k.p[:, 1] * 2.2, k.p[:, 2] * 9))[:, None], 0, 1); k.normals(); return k
def yy(t, u): return -LN * t * (.93 + .07 * u)                 # t 1 is the bow
def bw(t): return 1.78 * np.clip(1 - np.abs(t) ** 2.7, 0, 1) ** .72 + .03
def kz(t): return -.62 + .50 * np.abs(t) ** 5
def sz(t): return .92 + 1.05 * np.abs(t) ** 3.2
def hull(t, u, o=0.0): t, u = np.asarray(t, float), np.asarray(u, float); a = np.clip(u, 0, 1) * math.pi / 2; return np.stack(np.broadcast_arrays((bw(t) + o) * np.sin(a) ** .80, yy(t, u), kz(t) + (sz(t) - kz(t)) * (1 - np.clip(np.cos(a), 0, 1) ** 1.12) - o * .3), -1)
for s in (-1, 1):
    for i in range(NS):            # the strakes, each lapping over the one beneath, its nails along the lap
        u0, u1 = i / NS * .97 + .02, (i + 1) / NS * .97 + .045; T = np.linspace(-.985, .985, 46); m = len(T); r = np.stack([hull(T, np.full(m, u0), .034), hull(T, np.full(m, u1), .030), hull(T, np.full(m, u1), -.004), hull(T, np.full(m, u0), -.002)], 1); r[:, :, 0] *= s; base = lerp(col(PL, R) * .80, hx(TAR), .30 + .45 * (1 - i / NS)) * R.uniform(.9, 1.1)
        if i == NS - 1: base = hx(RED) * .85
        g = noise(T[:, None] * 26 + i * 7, np.array([0, .4, 0, .4])[None] + i, 3.0 + s); cc = base[None, None] * (.72 + .55 * g)[..., None] * np.array([.70, 1.05, 1.0, .75])[None, :, None]; cc = np.where((r[..., 2] < .10)[..., None] & (np.arange(4) < 2)[None, :, None], cc * hx('#7f9070') * 1.5, cc); L.append(loft(r, cc, V(0, 1, 0), V(0, -1, 0), base, i))
        for t in np.linspace(-.94, .94, 40): q = hull(t, u0 + .012, .036); q = q * V(s, 1, 1); L.append(peg(q, unit(V(s, 0, -.25)), .014, .010, '#4b4a48'))
    T = np.linspace(-.985, .985, 40); q = hull(T, np.ones(40), .02); q[:, 0] *= s; q[:, 2] += .03; L.append(lofted(q, [.075] * 2, [.042] * 2, (0, 0, 1), '#8d6c4a', 60))      # the rail
    for t in np.linspace(-.86, .86, 21): q = hull(np.full(11, t), np.linspace(0, .90, 11), -.045); q[:, 0] *= s; L.append(lofted(q, [.055] * 2, [.050] * 2, lambda p, s=s: unit(V(-p[0], 0, .8)), '#7a5e44', 14))
L.append(lofted(np.stack([np.zeros(40), yy(np.linspace(-.985, .985, 40), 0), kz(np.linspace(-.985, .985, 40)) - .09], 1), [.075] * 2, [.12] * 2, (0, 0, 1), '#54402f', 50))
DZ = .18                           # the deck: loose planks athwart, trodden pale
def wd(y): t = -y / LN; u = np.linspace(0, 1, 60); h = hull(np.full(60, t), u, -.05); return float(np.interp(DZ, h[:, 2], h[:, 0]))
y = -LN * .80
while y < LN * .80:
    w = R.uniform(.22, .30); a = wd(y + w / 2) - .04
    if abs(y + w / 2) > .24: L.append(board((-a, y + w / 2, DZ - .02 + R.uniform(-.004, .004)), (a, y + w / 2, DZ - .02 + R.uniform(-.004, .004)), w - .012, .034, c=['#a78a66', '#957856', '#b0946f', '#8b704f'], seg=6, crack=1))
    y += w
for y, z in ((-9.35, .62), (9.35, .62)):    # the little decks fore and aft
    t = -y / LN; u = np.linspace(0, 1, 60)
    for j in range(5): yb = y + (j - 2) * .30; h = hull(np.full(60, -yb / LN), u, -.05); a = float(np.interp(z, h[:, 2], h[:, 0])); a -= .13; L.append(board((-a, yb, z), (a, yb, z), .29, .036, c=PL, seg=4))
CH = []
for j in range(8):                 # chests to row from
    yb = -6.3 + j * 1.8
    if abs(yb) < .5: continue
    for s in (-1, 1):
        a = wd(yb) - .36; c = V(s * a, yb + R.uniform(-.06, .06), DZ); c0 = ['#7d5f43', '#6c5139', '#8b6b4b']; cc = c0[R.randint(3)]; CH.append([round(c[0], 2), round(c[1], 2)]); [L.append(board(c + V(-.17 * 1, -.30, .02 + .115 * k), c + V(-.17, .30, .02 + .115 * k), .12, .03, (1, 0, 0), c=cc, seg=2)) or L.append(board(c + V(.17, -.30, .02 + .115 * k), c + V(.17, .30, .02 + .115 * k), .12, .03, (1, 0, 0), c=cc, seg=2)) for k in range(1, 4)]
        L += [board(c + V(-.18, e * .29, .20), c + V(.18, e * .29, .20), .36, .03, (0, 1, 0), c=cc, seg=2) for e in (-1, 1)]; L.append(board(c + V(0, -.34, .415), c + V(0, .34, .415), .40, .040, c=cc, seg=3)); L += [board(c + V(-.205, e * .20, .42), c + V(.205, e * .20, .42), .045, .055, c='#45474a', seg=2) for e in (-1, 1)]
for s in (-1, 1):                  # the shields, hung outside the rail
    for j in range(17):
        t = -.70 + j * 1.40 / 16; q = hull(t, .93, .165 + .07 * abs(t)) * V(s, 1, 1); n = unit(V(s, 0, .22)); up_ = unit(V(0, 0, 1) - n * n[2]); sd = np.cross(up_, n); A = np.arange(28) / 28 * 2 * math.pi; rad = np.array([.02, .10, .115, .28, .43, .455, .47]); dome = np.array([.095, .07, .03, .022, .010, .016, -.012]); f1, f2 = (RED, OCH) if j % 2 else (BONE, '#54402f') if j % 4 == 0 else (OCH, RED); f1, f2 = hx(f1), hx(f2); P, C = [], []
        for k, (r_, d) in enumerate(zip(rad, dome)): P.append(q + (sd * np.cos(A)[:, None] + up_ * np.sin(A)[:, None]) * r_ + n * d); pat = ((np.floor(A / (math.pi / 2)) % 2) == 0) if j % 3 else (np.abs(np.sin(A * 3)) > .5); face = np.where(pat[:, None], f1, f2) * (.78 + .35 * noise(np.cos(A) * r_ * 9 + j, np.sin(A) * r_ * 2.5, j * 3.3))[:, None]; C.append(np.repeat(hx('#5b5e61')[None], 28, 0) * (1.1 if k < 1 else .8) if k < 3 else np.repeat(hx('#6a4c33')[None], 28, 0) if k > 4 else face)
        P.append((q + n * .10)[None]); C.append(hx('#6d7073')[None]); f = []
        for k in range(6):
            for e in range(28): a, b = k * 28 + e, k * 28 + (e + 1) % 28; f += [(a, a + 28, b + 28), (a, b + 28, b)]
        f += [(196, e, (e + 1) % 28) for e in range(28)]; m = Skin(np.concatenate(P), f); g0 = np.cross(m.p[f[60][1]] - m.p[f[60][0]], m.p[f[60][2]] - m.p[f[60][0]]); m.f = m.f if g0 @ n > 0 else m.f[:, ::-1]; m.c = np.clip(np.concatenate(C), 0, 1); m.normals(); L.append(m); bk = Skin(m.p - n * .012, m.f[:, ::-1]); r2 = np.linalg.norm((bk.p - q) - ((bk.p - q) @ n)[:, None] * n, axis=1); bk.c = np.clip(hx('#8a6b4c') * (.72 + .4 * noise(((bk.p - q) @ sd) * 16 + j, ((bk.p - q) @ up_) * 1.5, 2.2))[:, None], 0, 1); bk.normals(); L.append(bk); L.append(board(q - n * .03 - sd * .40, q - n * .03 + sd * .40, .05, .03, n, c='#6a4c33', seg=2))      # the shield's back, seen from the deck, and the bar he holds it by
# the stems: the dragon forward, the curled tail aft
def stem(sg): return [V(0, sg * LN * .80, -.50), V(0, sg * LN * .905, -.22), V(0, sg * LN * .950, .60), V(0, sg * LN * .985, 1.5), V(0, sg * LN * 1.005, 2.3)]
f = Field((-.65, -13.2, .1), (.65, -10.0, 5.4), .020)
N = [V(0, -LN * .945, .45), V(0, -LN * .978, 1.3), V(0, -LN * 1.005, 2.1), V(0, -LN * 1.005, 2.9), V(0, -LN * .982, 3.5), V(0, -LN * .988, 4.0), V(0, -LN * 1.035, 4.30)]; P = [spline(N, u) for u in np.linspace(0, 1, 18)]; f.chain(P, list(np.linspace(.30, .20, 18)), .05, flat=.80, up=(1, 0, 0))
H = V(0, -LN * 1.035, 4.30); f.ell(H + V(0, -.02, .03), (.22, .31, .22), .08); f.limb(H + V(0, -.12, .06), H + V(0, -.74, -.02), .135, .085, .07); f.ell(H + V(0, -.78, .02), (.095, .10, .085), .05); f.limb(H + V(0, -.02, -.12), H + V(0, -.60, -.30), .095, .055, .05)      # skull, snout, jaw
f.limb(H + V(0, -.16, -.085), H + V(0, -.80, -.155), .045, .055, .02, cut=True); f.limb(H + V(0, -.60, -.30), H + V(0, -.70, -.22), .05, .025, .03)
for s in (-1, 1):
    f.ell(H + V(s * .135, -.16, .115), (.075, .10, .065), .03); f.ell(H + V(s * .185, -.19, .115), (.045, .058, .042), .01, cut=True); f.ell(H + V(s * .160, -.19, .115), (.040, .045, .036), .005); f.ell(H + V(s * .055, -.84, .06), (.025, .035, .025), .01, cut=True); f.chain([H + V(s * .13, .06, .13), H + V(s * .25, .26, .20), H + V(s * .35, .50, .19), H + V(s * .40, .68, .04), H + V(s * .34, .70, -.10)], [.095, .080, .060, .040, .015], .04); f.chain([H + V(s * .17, .04, -.02), H + V(s * .29, .24, -.08), H + V(s * .33, .40, -.22)], [.07, .055, .015], .04)
    for k in range(5): q = P[16 - k * 2]; b = V(0, .19 - k * .006, .03); f.chain([q + V(s * .05, .09, .02), q + b + V(s * .05, .03, .06), q + b + V(s * .05, .13, .13), q + b + V(s * .05, .15, .22)], [.085, .075, .050, .014], .03)
def grooves(X, Y, Z):              # the neck's carving: bands that wind about it
    w = ss(.12, .20, np.abs(X) + .10) * (1 - ss(4.0, 4.15, Z)) * ss(1.5, 1.8, Z); return -.050 * w * (np.exp(-((np.mod(Z * 1.0 + Y * .75, .20) - .10) / .020) ** 2) + np.exp(-((np.mod(Z * 1.0 - Y * .9 + 5, .40) - .20) / .018) ** 2))
f.push(grooves); m = f.mesh(26000); m.normals(); p = m.p; c = np.repeat(hx('#7d5a3b')[None], len(p), 0) * (.75 + .5 * noise(p[:, 0] * 14, p[:, 1] * 9, p[:, 2] * 4))[:, None]; gr = np.clip(-grooves(p[:, 0], p[:, 1], p[:, 2]) / .05, 0, 1)[:, None]; c = lerp(c, hx(RED) * .9, gr * .85); q = p - H; c = lerp(c, hx(RED) * 1.05, ((np.abs(q[:, 2] + .09 - q[:, 1] * .09) < .055) & (q[:, 1] < -.12) & (np.abs(p[:, 0]) < .085))[:, None] * .9); c = lerp(c, hx(OCH) * 1.1, (ss(.030, .005, np.abs(np.linalg.norm(q * V(0, 1, 1) - V(0, -.19, .115), axis=1) - .075)) * (np.abs(p[:, 0]) > .10) * .8)[:, None]); c = lerp(c, hx('#e6dcc0'), ((np.linalg.norm(q * V(0, 1, 1) - V(0, -.19, .115), axis=1) < .050) & (np.abs(p[:, 0]) > .10))[:, None] * .95); c = lerp(c, hx('#15100c'), ((np.linalg.norm(q * V(0, 1, 1) - V(0, -.20, .115), axis=1) < .020) & (np.abs(p[:, 0]) > .10))[:, None]); m.paint(c); m.shade(f, .10, (.38, .30, .28), .15); L.append(m)
for s in (-1, 1):
    for k in range(6): a = H + V(s * .052, -.26 - k * .092, -.075 + (k * -.012)); tt = lock([a + V(0, 0, .02), a + V(0, -.01, -.04), a + V(0, -.018, -.085)], [.020, .014, .003], [.018, .012, .003], (s, 0, 0), 4, 0, 5); tt.c = np.repeat(hx('#e2d6b6')[None], len(tt.p), 0); L.append(tt)
f = Field((-.5, 10.0, .1), (.5, 14.0, 5.0), .022); C_ = V(0, LN * 1.015 - .10, 3.55); P = [V(0, LN * .945, .45), V(0, LN * .978, 1.2), V(0, LN * 1.010, 2.0), V(0, LN * 1.04, 2.8)] + [C_ + V(0, math.cos(a), math.sin(a)) * (.62 - .058 * a) for a in np.linspace(-.35, 8.2, 26)]; f.chain(P, [.24, .21, .19, .17] + list(np.linspace(.16, .045, 26)), .04, flat=.60, up=(1, 0, 0)); f.push(lambda X, Y, Z: -.020 * ss(.02, .1, np.abs(X)) * np.exp(-((np.mod(Z * .8 + Y * .9, .22) - .11) / .020) ** 2)); m = f.mesh(9000); m.normals(); p = m.p; m.paint(np.repeat(hx('#7d5a3b')[None], len(p), 0) * (.75 + .5 * noise(p[:, 0] * 14, p[:, 1] * 9, p[:, 2] * 4))[:, None]); m.shade(f, .10, (.38, .30, .28), .15); L.append(m)
for sg in (-1, 1): L.append(lofted(stem(sg), [.07, .09, .10, .11, .115], [.12, .22, .24, .22, .17], (0, 0, 1) if 0 else (0, sg, .3), '#6b4f37', 16, 6))
# the mast, its partner, the yard lowered with the sail bound to it, the ropes
L += [log((0, .15, -.45), (0, .15, 10.6), .165, .095, PL, 5, 14, 24, .02, bend=.0), board((0, -1.3, DZ + .06), (0, 1.6, DZ + .06), .46, .16, c=DARK, seg=5), board((-.30, .15, DZ + .19), (.30, .15, DZ + .19), .30, .10, c=DARK)]
YZ = 3.3; a, b = V(-.42, -4.3, YZ - .15), V(-.42, 4.6, YZ + .35); L.append(log(a, b, .085, .07, PL, 9, 10, 16, .03)); d = unit(b - a)
n, sd = 90, 20; T = np.linspace(.03, .97, n); A = np.arange(sd) / sd * 2 * math.pi; P, C = np.zeros((n, sd, 3)), np.zeros((n, sd, 3)); side, up_ = V(1, 0, 0), unit(np.cross(V(1, 0, 0), d)); up_ = up_ if up_[2] > 0 else -up_; TI = np.linspace(.06, .94, 12)
for i, t in enumerate(T):
    pin = min(abs(t - x) for x in TI); r = .235 * (.60 + .40 * ss(0, .028, pin)) * (.45 + .55 * ss(.03, .10, min(t, 1 - t))); q = a + (b - a) * t; fold = 1 + .16 * np.sin(A * 6 + 2.2 * math.sin(t * 21)) + .10 * np.sin(A * 11 + t * 40) + .10 * (noise(np.cos(A) * 2, np.sin(A) * 2, t * 24) - .5); P[i] = q + (side * np.cos(A)[:, None] * .86 + up_ * (np.sin(A) * 1.0 - .55)[:, None]) * (r * fold)[:, None]; stripe = np.repeat((hx(RED) if int(t * 11) % 2 else hx(BONE))[None], sd, 0); C[i] = stripe * (.62 + .42 * np.clip(fold - .72, 0, 1) / .5)[:, None] * (1 - .35 * (1 - ss(0, .02, pin)))
L.append(loft(P, C, -d, d, hx(BONE), 3))
def cord(P, r, c='#a08a62', seg=30): q = lock(P, [r] * 2, [r] * 2, (.3, .2, 1), seg, 0, 6); q.c = np.clip(hx(c) * (.7 + .5 * ((np.arange(len(q.p)) // 6 + np.arange(len(q.p)) % 6) % 3) / 2)[:, None], 0, 1); return q
for x in TI: t = a + (b - a) * x; L.append(cord([t + (side * math.cos(k) * .19 + up_ * (math.sin(k) * .22 - .10)) for k in np.linspace(0, 6.283, 13)], .016, seg=20))
L += [cord([V(-.42, .15, YZ + .05), V(-.10, .12, 6.8), V(0, .15, 10.35)], .022), cord([V(0, .15, 10.4), V(0, -5.6, 6.2), V(0, -LN * .985, 2.9)], .020), cord([V(0, .15, 10.4), V(0, 5.8, 6.1), V(0, LN * 1.01, 2.6)], .020), cord([V(.02, .15, 10.2), V(.16, .6, 5), V(.19, .5, 1.0)], .016)]
for s in (-1, 1):
    for yb in (.9, 1.9, 3.0): e = hull(-yb / LN, 1.0, 0) * V(s, 1, 1); L.append(cord([V(0, .15, 9.9), V(s * .9, .15 + yb * .45, 5.2), e], .017))
    for yb, z in ((-4.3, YZ - .15), (4.6, YZ + .35)): e = hull(-(yb * .92) / LN, 1.0, 0) * V(s, 1, 1); L.append(cord([V(-.42, yb * .97, z), V((s * e[0] * s - .42) * .5, yb * .95, z - .75), e], .013))
for (x, y), r in (((.55, -2.7), .24), ((-.42, 5.6), .22), ((.35, 7.4), .20)): L.append(cord([V(x + math.cos(k) * r * (1 - k * .010), y + math.sin(k) * r * (1 - k * .010), DZ + .02 + k * .0035) for k in np.linspace(0, 26, 60)], .019, seg=110))
# the steering oar on the right hand aft, the oars shipped along the middle
e = hull(-.80, 1.0, .10); e = V(-e[0], e[1], e[2]); L += [log(e + V(0, .1, .75), e + V(-.10, .55, -1.0), .055, .05, PL, 12, 9, 6, .02), board(e + V(-.09, .50, -.65), e + V(-.16, .85, -1.75), .36, .045, (1, 0, 0), c=DARK, seg=4), log(e + V(0, .1, .72), e + V(.95, -.15, .80), .03, .024, PL, 13, 8, 4, .02), log(e + V(.22, .16, -.02), e + V(-.12, .30, -.02), .07, .06, DARK, 14, 9, 2)]
for j in range(9): x = .18 + (j % 3) * .085; z = DZ + .05 + (j // 3) * .075; y0 = 1.9 + R.uniform(-.25, .25); L += [log((x, y0, z), (x + R.uniform(-.03, .03), y0 + 4.2, z), .030, .026, PL, 40 + j, 7, 8, .02), board((x, y0 + 4.1, z), (x, y0 + 5.0, z), .13, .026, (1, 0, .3), c=PL, seg=3)]
S = join(L); O.add('longship', S); O.save(); print('CHESTS', CH)
