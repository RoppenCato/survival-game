"""The kraken for the 3D island (Robin, 2026-12-26: "do the big kraken in 3D and show me what that would look like"), after Colin, AD's
kraken of 2026-10-21 and Robin's words then: big dark blue arms, a big round uneven head with big hollow soulless eyes, barnacles and
scars on the dome, and a maw under it. Metres: the dome 24 across; the front toward -y, the water at z 0 when it stands full up."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from out import Out
out = sys.argv[sys.argv.index('--') + 1]; what = sys.argv[sys.argv.index('--') + 2:] or ['head', 'arm']; R = np.random.RandomState(12); O = Out(out)
LIT, SKIN, DEEP, UNDER, PALE, SCARC = map(hx, ('#55789c', '#2f4f78', '#152540', '#6f8fa6', '#a9bcc0', '#8fa6b4'))
def unit(v): v = np.asarray(v, float); return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
def spots(p, f, a, b, s=0): return ss(a, b, noise(p[:, 0] * f + s, p[:, 1] * f + s * 1.7, p[:, 2] * f + s * .3))[:, None]
def barnacle(c, n, r, seed, tone=None):
    """a little ridged cone with a dark mouth"""
    q = np.random.RandomState(seed); t1 = unit(np.cross(n, V(.3, .2, 1))); t2 = np.cross(n, t1); k = 12; A = np.arange(k) / k * 2 * math.pi + q.rand(); lean = (t1 * q.uniform(-.3, .3) + t2 * q.uniform(-.3, .3)) * r; h = r * q.uniform(.7, 1.25); P, C = [], []; base = (tone if tone is not None else hx(['#7d8b90', '#66788a', '#94998f', '#566a7c'][q.randint(4)])) * q.uniform(.8, 1.1)
    for rad, z, kk in ((1.25, -.20, .50), (.98, .28, .80), (.62, .80, 1.12), (.46, .82, 1.0), (.28, .40, .18)):
        w = 1 + .05 * np.sin(A * 3 + seed); P.append(c + (t1 * (np.cos(A) * rad * w)[:, None] + t2 * (np.sin(A) * rad * w)[:, None]) * r + n * h * z + lean * max(z, 0)); C.append(np.repeat((base * kk)[None], k, 0) * (1 + .12 * np.where(np.arange(k) % 2, 1, -1))[:, None])
    P.append((c + n * h * .30 + lean * .3)[None]); C.append((base * .10)[None]); f = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(4) for j in range(k)] + [(4 * k + j, 4 * k + (j + 1) % k, 5 * k) for j in range(k)]
    s = Skin(np.concatenate(P), [t for g in f for t in ([(g[0], g[1], g[2]), (g[0], g[2], g[3])] if len(g) == 4 else [g])]); s.c = np.clip(np.concatenate(C), 0, 1); s.normals(); return s
def weed(p, n, L, w, seed):
    """a strand of weed, hanging"""
    q = np.random.RandomState(seed); P = [p, p + n * .25 + V(0, 0, -.15 * L)]; [P.append(P[-1] + V(q.uniform(-.12, .12) * L, q.uniform(-.12, .12) * L, -.3 * L)) for _ in range(3)]; s = lock(P, [w * .5, w, w * .9, w * .1], [w * .12] * 2, n, 6, 0, 4); s.c = np.clip(hx(['#3c4a24', '#4d5a2a', '#2e3b22'][q.randint(3)]) * (.7 + .6 * noise(s.p[:, 0] * 2, s.p[:, 1] * 2, s.p[:, 2] * 2))[:, None], 0, 1); return s
if 'head' in what:
    RR, SZ, ZC = 12.0, V(1.0, .94, .84), 2.6; C0 = V(0, 0, ZC); VOX = .17; Fh = Field((-16, -16, -11), (16, 16, 15.5), VOX)
    EY = [unit(V(s * .395, -.86, .10 + s * .012)) for s in (-1, 1)]; MOUTH = unit(V(0, -.50, -.86))
    Fh.ell(C0, SZ * RR); Fh.ell(C0 + V(1.4, 2.6, 3.6), (7.8, 7.0, 6.2), 3.0); Fh.ell(C0 + V(-4.6, 1.2, 2.2), (5.8, 6.0, 5.8), 2.6); Fh.ell(C0 + V(-1.0, 5.5, .5), (8.0, 6.6, 7.0), 3)
    for i in range(16): d = unit(V(R.uniform(-1, 1), R.uniform(-.5, 1), R.uniform(.1, 1))); r = R.uniform(1.0, 2.7); Fh.ell(C0 + d * SZ * RR * .97 - d * r * .55, (r, r, r * .8), 1.0)   # swellings
    for s in (-1, 1):       # the brow, the hood that hangs over each eye, the bags beneath
        e = C0 + EY[(s + 1) // 2] * SZ * RR; n = EY[(s + 1) // 2]; Fh.chain([e + V(-s * 4.4, .3, .9), e + V(-s * 2.3, -.15, 1.25), e + V(s * .3, .0, 1.80), e + V(s * 2.7, 1.1, 1.45), e + V(s * 4.6, 3.6, .3)], [1.1, 1.45, 1.6, 1.5, 1.0], 1.9)
        Fh.chain([e + V(-s * 2.7, .5, -1.9), e + V(-s * .3, .35, -2.8), e + V(s * 2.4, 1.4, -2.2)], [.55, .60, .55], 1.3)
    Fh.push(lambda X, Y, Z: (fbm(X * .30 + 3, Y * .30, Z * .30, 3) - .5) * 1.5 + (noise(X * 1.1, Y * 1.1, Z * 1.1 + 7) - .5) * .34)
    for i, e in enumerate(EY): c = C0 + e * SZ * RR; Fh.ell(c + e * .45 - V(0, 0, .35), (2.25, 2.35, 1.65), .7, cut=True); Fh.ell(c - e * 1.1, (2.5, 2.0, 2.2), .6, cut=True)     # the hollows
    # the lids (Robin: "the krakena eyes needs to look more powerful, haunting, glowing, dead, mystical"): heavy flesh drawn over a globe that lies deep, low at the nose
    # and high at the temple, so that the ball's roundness is never seen. The globe itself, its light and its film are the page's (src/kraken.js, `EYE`)
    ER, DEEPIN = 2.5, 2.75; EQ = [C0 + e * (SZ * RR - DEEPIN) for e in EY]; AZ = np.radians([-74, -50, -26, -2, 22, 46, 66]); UP_ = np.array([-24, -13, 0, 9, 14, 14, 4.]); LOW_ = np.array([-26, -34, -39, -39, -33, -20, -2.])
    def onlid(i, az, el, rad): e = EY[i]; s = (-1, 1)[i]; U = unit(V(0, 0, 1) - e * e[2]); S = np.cross(e, U); S = S * np.sign(S[0]) * s; return EQ[i] + (e * math.cos(el) * math.cos(az) + S * math.sin(az) * math.cos(el) + U * math.sin(el)) * rad
    for i in (0, 1):
        Fh.ell(EQ[i], (ER + .06,) * 3, .2, cut=True)
        for E_, sg, rows in ((UP_, 1, ((9, .40, .26), (23, .52, .38), (38, .66, .52), (54, .80, .62))), (LOW_, -1, ((8, .32, .20), (20, .42, .26), (34, .55, .34)))):
            for off, rr, lift in rows: Fh.chain([onlid(i, a, math.radians(el + sg * off * (1 if abs(a) < 1.3 else .55) + 2.5 * math.sin(k * 2.3 + off + i * 2)), ER + lift) for k, (a, el) in enumerate(zip(AZ, E_))], [rr * .75, rr * .95, rr, rr * 1.05, rr, rr * .95, rr * .75], .30)
    def folds(X, Y, Z):     # creases round the eyes, furrows down the crown
        o = 0
        for e in EY: c = C0 + e * SZ * RR; d = np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 * .6 + (Z - c[2]) ** 2 * 1.1) + (noise(X * .5, Y * .5, Z * .5) - .5) * 1.2; o = o - .20 * np.exp(-((np.mod(d, 1.05) - .5) / .16) ** 2) * ss(2.6, 3.1, d) * (1 - ss(4.2, 6.2, d))
        a = np.arctan2(Y, X) + 1.1 * (noise(X * .16, Y * .16, Z * .16 + 3) - .5); return o - .26 * ss(.55, 1, .5 + .5 * np.sin(a * 11)) * ss(6, 10, Z) * (1 - ss(12, 14, Z))
    Fh.push(folds)
    for i in range(9):      # old scars, long
        c = C0 + unit(V(R.uniform(-1, 1), R.uniform(-1, .7), R.uniform(.25, 1))) * SZ * RR; t = unit(np.cross(c - C0, R.normal(size=3))); L = R.uniform(1.6, 3.6); P = [c + t * L * u + (unit(np.cross(t, c - C0)) * math.sin(u * 3 + i) * .35) for u in np.linspace(-1, 1, 7)]; P = [C0 + unit((p - C0) / SZ) * SZ * RR * 1.01 for p in P]
        P = [p - unit(p - C0) * float(Fh.at((p)[None])[0]) for p in P]; P = [p - unit(p - C0) * float(Fh.at((p)[None])[0]) for p in P]; Fh.chain(P, [.05, .20, .26, .28, .26, .18, .05], .16, cut=True)
        if i == 0: SC = []
        SC.append(np.array(P))
    for x0, z0, x1, z1 in ((-9.4, 6.4, -4.6, 1.2), (-10.4, 4.6, -6.0, -.8), (-8.2, 7.6, -3.0, 3.6)):      # and three raked down one side of the brow, pale, by something as big as itself
        P = [C0 + unit(V(lerp(x0, x1, u) / SZ[0], -math.sqrt(max(1, 144 - lerp(x0, x1, u) ** 2 - lerp(z0, z1, u) ** 2)), lerp(z0, z1, u) / SZ[2])) * SZ * RR for u in np.linspace(0, 1, 9)]
        for _ in range(3): P = [p - unit(p - C0) * float(Fh.at((p)[None])[0]) for p in P]
        Fh.chain(P, [.06, .24, .32, .36, .36, .34, .28, .20, .05], .16, cut=True); SC.append(np.array(P))
    mc = C0 + MOUTH * SZ * RR; ux = V(1, 0, 0); uy = np.cross(MOUTH, ux); GX, GY = 6.9, 5.6
    Fh.chain([mc + (ux * math.cos(a) * GX + uy * math.sin(a) * GY) * 1.0 - MOUTH * .5 for a in np.linspace(0, 2 * math.pi, 25)], [(.45 + 1.35 * noise((i % 24) * 1.7, 3.3) ** 1.3) for i in range(25)], 1.7)      # the lip, no two lumps of it alike
    MR = np.stack([ux, MOUTH, uy], 1)
    def pleats(X, Y, Z):          # the flesh drawn in round the maw, pleat by pleat, and torn at the rim
        x, y, z = X - mc[0], Y - mc[1], Z - mc[2]; a_ = x * ux[0] + y * ux[1] + z * ux[2]; b_ = x * uy[0] + y * uy[1] + z * uy[2]; q = np.sqrt((a_ / GX) ** 2 + (b_ / GY) ** 2); an = np.arctan2(b_ / GY, a_ / GX); w = ss(.85, 1.0, q) * (1 - ss(1.25, 1.75, q)) * np.clip(np.min([ss(3.6, 6.2, np.sqrt((X - g[0]) ** 2 + (Y - g[1]) ** 2 + (Z - g[2]) ** 2)) for g in [C0 + e * SZ * RR for e in EY]], 0), .12, 1); return w * (-.50 * (.5 + .5 * np.sin(an * 21 + 9 * noise(a_ * .30 + 9, b_ * .30, 4.0))) ** 2.2 * (.25 + 1.3 * noise(a_ * .42 + 3, b_ * .42, 8.0)) + 1.5 * (noise(a_ * .55, b_ * .55 + 20, 1.0) - .45) - .9 * ss(.68, .84, noise(an * 2.4 + 5, 2.0)))
    Fh.push(pleats)
    for s in (-1, 1): e = C0 + EY[(s + 1) // 2] * SZ * RR; Fh.chain([e + V(-s * 3.0, .5, -2.9), e + V(-s * .2, .75, -3.5), e + V(s * 2.8, 1.5, -2.9)], [.75, .95, .75], .9)      # flesh between the eye and the lip, whole
    Fh.ell(mc + MOUTH * 1.2, (GX * .93, 6.6, GY * .93), .7, R=MR, cut=True); Fh.ell(mc - MOUTH * 6, (3.6, 7, 3.0), 1.0, R=MR, cut=True)       # the maw and the throat
    Fh.push(lambda X, Y, Z: (noise(X * 2.3, Y * 2.3, Z * 2.3 + 2) - .5) * .13)
    h = Fh.mesh(95000, keep=lambda p: np.exp(-np.min([np.linalg.norm(p - (C0 + e * SZ * RR), axis=1) for e in EY], 0) / 4) + .6 * np.exp(-np.linalg.norm(p - mc, axis=1) / 6)); h.normals(); p, n = h.p, h.n; ip = (p - mc) @ MR; inm = np.sqrt((ip[:, 0] / GX) ** 2 + (ip[:, 2] / GY) ** 2)
    c = lerp(np.repeat(SKIN[None], len(p), 0), LIT, spots(p, .35, .40, .72) * .55); c = lerp(c, DEEP, spots(p, .22, .52, .78, 5) * .75); c = lerp(c, DEEP * 1.15, spots(p, 1.4, .58, .72, 9) * .55); c = lerp(c, LIT * 1.15, spots(p, 2.6, .64, .74, 2) * .45); c = lerp(c, SKIN * .62 + UNDER * .25, (1 - ss(-6, 1.5, p[:, 2]))[:, None] * .8)
    for q in SC: d = np.min([np.linalg.norm(p - m, axis=1) for m in np.array([spline(q, u) for u in np.linspace(0, 1, 30)])], 0); c = lerp(c, SCARC, ((1 - ss(.16, .42, d)) * .75)[:, None]) if q is not SC[-1] and q is not SC[-2] and q is not SC[-3] else lerp(c, hx('#8fa5b3'), ((1 - ss(.24, .62, d)) * .92)[:, None]); c = lerp(c, DEEP, (ss(.30, .45, d) * (1 - ss(.45, .8, d)) * .35)[:, None])
    for e in EY: d = np.linalg.norm(p - (C0 + e * SZ * RR), axis=1); c = lerp(c, hx('#0a1220'), ((1 - ss(2.0, 4.6, d)) * .72)[:, None])
    for i, q in enumerate(EQ): d = np.linalg.norm(p - q, axis=1); c = lerp(c, hx('#04070c'), ((1 - ss(ER + .02, ER + .30, d)) * .95)[:, None]); c = lerp(c, hx('#5a6f80'), (np.exp(-((d - ER - .52) / .16) ** 2) * ((p - q) @ EY[i] > .4) * .42 * noise(p[:, 0] * 2.2, p[:, 1] * 2.2, p[:, 2] * 2.2))[:, None])
    fl = ((1 - ss(.92, 1.16, inm)) * (1 - ss(1.2, 2.2, ip[:, 1])) * (ip[:, 1] > -16))[:, None] * (n @ MOUTH > -.6)[:, None]; gum = lerp(hx('#7c5a62'), hx('#a88a86'), spots(p, .9, .35, .65)); gum = lerp(gum, hx('#4d3f38'), spots(p, 1.7, .55, .7, 4) * .7); gum = lerp(gum, hx('#120a0e'), ss(-1.4, -5.2, ip[:, 1])[:, None]); gum = lerp(gum, hx('#070506'), ss(-4.0, -7.5, ip[:, 1])[:, None]); rot_ = ((ss(.86, .98, inm) * (1 - ss(1.25, 1.55, inm)) * (ip[:, 1] > -4))[:, None] * spots(p, .42, .42, .60, 6)); c = lerp(c, lerp(hx('#6b7a6c'), hx('#46524a'), spots(p, 1.3, .4, .7, 3)), rot_ * .85); c = lerp(c, gum, fl); h.paint(c); h.shade(Fh, .9, (.36, .40, .52), .12)
    L = [h]; hn = lambda q: unit(np.array([float(Fh.at((q + V(*(np.eye(3)[i] * .3)))[None])[0] - Fh.at((q - V(*(np.eye(3)[i] * .3)))[None])[0]) for i in range(3)]))
    def seat(q): q = np.array(q, float); [q.__iadd__(-hn(q) * float(Fh.at(q[None])[0])) for _ in range(3)]; return q
    for k in range(34):       # barnacles in clusters, thick on the crown
        while True:
            d = unit(V(R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-.1, 1)));
            if min(np.linalg.norm(d - e) for e in EY) > .42 and not (d[1] < -.5 and d[2] < .25): break
        q0 = seat(C0 + d * SZ * RR * 1.12); m = R.randint(4, 15)
        for j in range(m): r = R.uniform(.16, .52) * (1.25 if j < 2 else 1); q = seat(q0 + unit(np.cross(hn(q0), R.normal(size=3))) * R.uniform(0, .45) * math.sqrt(j + 1)); L.append(barnacle(q, hn(q), r, 1000 + k * 40 + j))
    for dx, dy, dz in ((-.62, -.70, .52), (.70, -.62, .46), (.86, -.42, .02), (-.90, -.38, -.05), (.05, -.86, .50)):      # and at the brow, the temples and the cheeks
        q0 = seat(C0 + unit(V(dx, dy, dz)) * SZ * RR * 1.1)
        for j in range(R.randint(9, 17)): q = seat(q0 + unit(np.cross(hn(q0), R.normal(size=3))) * R.uniform(0, .48) * math.sqrt(j + 1)); L.append(barnacle(q, hn(q), R.uniform(.18, .56) * (1.3 if j < 2 else 1), 5000 + int(abs(dx) * 900 + abs(dz) * 90) + j))
    for k in range(46): d = unit(V(R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-.25, .6))); q = seat(C0 + d * SZ * RR * 1.1); L += [weed(q + R.normal(size=3) * .15, hn(q), R.uniform(1.2, 4.2), R.uniform(.10, .24), 3000 + k * 5 + j) for j in range(R.randint(1, 4))] if min(np.linalg.norm(d - e) for e in EY) > .5 else []
    for ring_, m, big in ((.93, 25, 1.75), (.80, 22, 1.5), (.62, 17, 1.1)):       # teeth in three rings, leaning inward
        for j in range(m):
            a = (j + R.uniform(-.3, .3)) / m * 2 * math.pi; o = ux * math.cos(a) + uy * math.sin(a); q = mc + (ux * math.cos(a) * GX + uy * math.sin(a) * GY) * ring_ + MOUTH * (.35 - (1 - ring_) * 8.5); q = seat(q); H = big * R.uniform(.60, 1.35); H = R.uniform(2.9, 3.4) if big > 1.7 and j % 5 == 2 else H; w = H * .17 + .06
            if R.rand() < .20 and H < 2.6: H *= .38
            tt = lock([q - MOUTH * .9 + o * .35, q + MOUTH * H * .45 - o * H * .10, q + MOUTH * H * .95 - o * H * .50], [w * 1.35, w * .85, .02], [w * 1.1, w * .7, .02], o, 6, .25, 7); t = np.clip(((tt.p - q) @ MOUTH) / H, 0, 1)[:, None]; tt.c = np.clip(lerp(hx('#4d3c28'), lerp(hx('#a08c62'), hx('#c4b38a'), R.rand()), ss(.0, .60, t)) * (.8 + .35 * noise(tt.p[:, 0] * 4, tt.p[:, 1] * 4, tt.p[:, 2] * 4))[:, None], 0, 1); L.append(tt)
    for k in range(6): a = math.pi * (.15 + .7 * R.rand()) * -1; o = ux * math.cos(a) * GX * .9 + uy * math.sin(a) * GY * .9; b = ux * math.cos(a + R.uniform(1.8, 4.0)) * GX * .85 + uy * math.sin(a + R.uniform(1.8, 4.0)) * GY * .85; P = [mc + o + MOUTH * .2, mc + (o * 1.3 + b * .7) * .5 + V(0, .45, -.90) * R.uniform(1.4, 2.8), mc + b + MOUTH * .1]; P = [seat(P[0]), P[1], seat(P[2])]; s = lock(P, [.075, .022, .060], [.055, .018, .045], MOUTH, 14, 0, 5); s.c = np.repeat((hx('#9fae9c') * R.uniform(.7, 1.05))[None], len(s.p), 0); L.append(s)       # strings of slime
    for k, (a, tilt, ln) in enumerate(((-2.2, .3, 4.6), (-1.1, -.5, 3.8), (.5, .4, 3.2), (2.7, -.2, 4.0))):      # what is left of a ship, caught between the teeth
        o = ux * math.cos(a) * GX * .82 + uy * math.sin(a) * GY * .82; t = unit(-ux * math.sin(a) + uy * math.cos(a) + MOUTH * tilt); q = mc + o + MOUTH * .7; b = lock([q - t * ln * .5, q + MOUTH * .12, q + t * ln * .5], [.24, .26, .20], [.06, .06, .05], unit(o + MOUTH * .4), 6, 0, 4); b.c = np.clip(hx('#6b4a2c') * (.55 + .8 * noise(b.p[:, 0] * 1.2, b.p[:, 1] * 6, b.p[:, 2] * 6))[:, None], 0, 1); L.append(b)
    for k in range(13): a = R.uniform(0, 6.283); q = seat(mc + (ux * math.cos(a) * GX + uy * math.sin(a) * GY) * R.uniform(.95, 1.2)); L += [weed(q + R.normal(size=3) * .2, hn(q), R.uniform(1.6, 4.0), R.uniform(.12, .26), 8000 + k * 5 + j) for j in range(R.randint(1, 4))]      # kelp on its lip
    far = h.p; O.add('kHead', join(L)); B = join(L)
if 'arm' in what:
    """an arm laid straight along +z, 36 long, two metres thick at the root, the suckers toward -y; the page bends it"""
    LEN, R0, SEG, N = 36.0, 1.95, 30, 150; T = np.linspace(0, 1, N); rad = R0 * (1 - .955 * T ** 1.02) ** 1.12 + .035; A = np.arange(SEG) / SEG * 2 * math.pi; P, C = np.zeros((N, SEG, 3)), np.zeros((N, SEG, 3))
    for i, t in enumerate(T):
        x, y = np.sin(A), -np.cos(A); z = t * LEN; und = np.clip(-y, 0, 1); lump = (fbm(x * 1.3 + 3, y * 1.3, z * .30, 3) - .5) * .30 + (noise(x * 3, y * 3, z * 1.1 + 5) - .5) * .10; crease = -.055 * np.exp(-((np.mod(z / max(rad[i], .25) * .85 + .5 * (noise(x * 1.2, y * 1.2, z * .4) - .5), 1) - .5) / .10) ** 2) * (1 - und); r = rad[i] * (1 - .16 * und ** 2 + lump + crease); P[i] = np.stack([x * r * 1.04, y * r, np.full(SEG, z)], 1)
        q = P[i]; m = noise(x * 1.5, y * 1.5, z * .5 + 11); m2 = noise(x * 4, y * 4, z * 1.6 + 2); k = lerp(np.repeat(SKIN[None], SEG, 0), LIT, (ss(.42, .75, m) * .5)[:, None]); k = lerp(k, DEEP, (ss(.40, .10, m) * .75)[:, None]); k = lerp(k, DEEP, (ss(.62, .76, m2) * .6)[:, None]); k = lerp(k, UNDER * (.80 + .3 * m2)[:, None], ss(.42, .80, und)[:, None]); k = lerp(k, k * .55, (ss(.25, .45, und) * ss(.70, .5, und))[:, None]); C[i] = k * (1 + crease * 7)[:, None]
    a, b = np.meshgrid(np.arange(N - 1), np.arange(SEG), indexing='ij'); q = (a * SEG + b).ravel(), (a * SEG + (b + 1) % SEG).ravel(); s = Skin(P.reshape(-1, 3), np.concatenate([np.stack([q[0], q[1], q[1] + SEG], 1), np.stack([q[0], q[1] + SEG, q[0] + SEG], 1)])); 
    f0 = s.f[0]; nn = np.cross(s.p[f0[1]] - s.p[f0[0]], s.p[f0[2]] - s.p[f0[0]]); s.f = s.f if nn @ (s.p[f0[0]] * V(1, 1, 0)) > 0 else s.f[:, ::-1]; s.c = np.clip(C.reshape(-1, 3), 0, 1); s.normals(); L = [s]
    z, row = 3.0, 0
    while z < LEN - .7:        # the suckers: rings with a raised rim and a dark cup, two rows out of step
        rr = float(np.interp(z / LEN, T, rad)); row += 1
        for sg in (-1, 1):
            a = sg * .36 + R.uniform(-.05, .05); zz = z + (rr * .42 if sg > 0 else 0) + R.uniform(-.05, .05) * rr; o = V(math.sin(a), -math.cos(a), 0); r0 = float(np.interp(zz / LEN, T, rad)); g = r0 * R.uniform(.205, .275) * (1.12 if zz < 14 else 1); cen = o * r0 * .93 + V(0, 0, zz); t1 = V(math.cos(a), math.sin(a), 0); t2 = V(0, 0, 1); k = 24 if g > .3 else 14 if g > .14 else 9; B_ = np.arange(k) / k * 2 * math.pi; pp, cc = [], []; tone = lerp(hx('#8fa9b6'), hx('#b3b5a8'), R.rand() * .6) * R.uniform(.88, 1.05)
            for u, h_, kk in ((1.16, -.12, .55), (1.05, .14, .85), (.92, .26, 1.10), (.76, .25, 1.02), (.56, .12, .66), (.28, .06, .48)): w = 1 + .05 * np.sin(B_ * 3 + row); pp.append(cen + (t1 * (np.cos(B_) * u * w)[:, None] + t2 * (np.sin(B_) * u * w)[:, None] * 1.0) * g + o * g * h_); cc.append(np.repeat((tone * kk)[None], k, 0) * (1 + .10 * np.sin(B_ * 7 + row))[:, None])
            pp.append((cen + o * g * .05)[None]); cc.append((lerp(tone * .42, DEEP, .45))[None]); f = []
            for i in range(5):
                for j in range(k): e0, e1 = i * k + j, i * k + (j + 1) % k; f += [(e0, e1, e1 + k), (e0, e1 + k, e0 + k)]
            f += [(5 * k + j, 5 * k + (j + 1) % k, 6 * k) for j in range(k)]; q = Skin(np.concatenate(pp), f); g0 = q.f[4 * k]; v = np.cross(q.p[g0[1]] - q.p[g0[0]], q.p[g0[2]] - q.p[g0[0]]); q.f = q.f if v @ o > 0 else q.f[:, ::-1]; q.c = np.clip(np.concatenate(cc), 0, 1); q.normals(); L.append(q)
        z += rr * .70 + .05
    for k in range(17):         # barnacles on its back, low down
        zz = 3.5 + R.rand() ** 1.5 * 17; a0 = math.pi + R.uniform(-1.5, 1.5)
        for j in range(R.randint(3, 10)): a = a0 + R.normal() * .22; z1 = zz + R.normal() * .5; rr = float(np.interp(z1 / LEN, T, rad)); o = V(math.sin(a), -math.cos(a), 0); L.append(barnacle(o * rr * .97 + V(0, 0, z1), o, R.uniform(.10, .27), 7000 + k * 20 + j))
    for k in range(9): a = math.pi + R.uniform(-1.4, 1.4); zz = R.uniform(5, 22); rr = float(np.interp(zz / LEN, T, rad)); o = V(math.sin(a), -math.cos(a), 0); tt = unit(V(math.cos(a), math.sin(a), R.uniform(-.6, .6))); q = lock([o * rr * 1.03 + V(0, 0, zz) - tt * rr * .5 - o * rr * .13, o * rr * 1.06 + V(0, 0, zz), o * rr * 1.03 + V(0, 0, zz) + tt * rr * .5 - o * rr * .13], [.01, .09, .01], [.01, .035, .01], o, 7, 0, 5); q.c = np.repeat((SCARC * .95)[None], len(q.p), 0); L.append(q)      # scars
    O.add('kArm', join(L))
O.save()
