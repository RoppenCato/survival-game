"""blender -b --factory-startup -P tools/sculpt/hand.py -- data/hand : what he holds, wears on his back and makes of the wood (2026-12-26, for
chapter 0's play): the grip at 0,0,0, the haft up z, the edge toward +x; the arrow's point up z; logs, stumps, meat, the spit, and
Arnor's rowing boat (the bow toward -y, the water at z 0), whole and broken."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from logs import *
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
def grip(L0, L1, a=-.10, b=.06, r=.0195, bend=.012):    # a thong wound close about the haft, following its bend, its end tucked under
    n = int((b - a) / .0085); q = lambda z: 4 * bend * (z - L0) * (L1 - z) / (L1 - L0) ** 2; P = [V(q(z) + math.cos(t / 9 * 6.283) * r * (1 + .03 * math.sin(t * .9)), math.sin(t / 9 * 6.283) * r, z) for t in range(n * 9 + 1) for z in [a + (b - a) * t / (n * 9)]]; return join([tube([V(q(z), 0, z) for z in np.linspace(a, b, 6)], [r * .98], 10, 5, lambda t, A, p: hx('#3f2a1d')), tube(P, [.0053], 5, n * 9, lambda t, A, p: hx('#7a553a') * (.72 + .42 * np.clip(np.sin(A), 0, 1) + .22 * noise(t * 60, A))[:, None]), cord([P[-1], P[-1] + V(.004, -.012, -.016), P[-1] + V(.003, -.020, -.042)], .0036, '#8a6242')])
# --- tools
f = Field((-.10, -.05, .33), (.17, .05, .55), .0042); f.box((.030, 0, .43), (.085, .022, .036), rd=.010); X, Y, Z = f.grid()[1:]; t = np.clip((X - .02) / .10, 0, 1); f.d = np.maximum(np.maximum(np.abs(Y) - lerp(.024, .002, t ** .8), np.abs(Z - .43 + .012 * t) - lerp(.030, .062, t ** 1.4)), np.maximum(X - .128 + 9 * (Z - .425) ** 2, -X - .062)).astype(F)
hd = knapped(f, 3, edge=lambda p: ss(.085, .118, p[:, 0] + 6 * (p[:, 2] - .425) ** 2) * .8)
add('stoneAxe', haft(-.17, .515, .0165, seed=4) + [hd, grip(-.17, .515)] + [lash((0, 0, .392), (.10, .06, 1), .029, 3, .030), lash((-.004, 0, .444), (-.12, .05, 1), .029, 3, .032), cord([(-.03, -.026, .40), (.012, -.030, .43), (.040, -.026, .468)], .005, CORD), cord([(-.03, .026, .468), (.012, .030, .43), (.040, .026, .40)], .005, CORD)])
f = Field((-.21, -.05, .38), (.26, .05, .58), .0046); f.chain([(-.17, 0, .455), (-.08, 0, .478), (0, 0, .484), (.10, 0, .472), (.215, 0, .425)], [.009, .025, .031, .026, .006], .02, flat=.85, up=(0, 1, 0)); hd = knapped(f, 9, edge=lambda p: ss(.13, .21, np.abs(p[:, 0])) * .7)
add('stonePick', haft(-.19, .55, .0170, seed=8) + [hd, grip(-.19, .55)] + [lash((-.030 * s, 0, .462), (s * .55, .05, 1), .036, 3, .034) for s in (-1, 1)])
def sword():
    n, L0, L1 = 26, .055, .80; T = np.linspace(0, 1, n); P, C = np.zeros((n, 8, 3)), np.zeros((n, 8, 3)); W = lerp(.031, .023, T) * np.where(T > .86, np.sqrt(np.clip(1 - ((T - .86) / .145) ** 2, .0, 1)), 1); H = lerp(.0095, .0065, T)
    for i in range(n):
        w, h = W[i], H[i]; P[i] = [(x * w, y * h, lerp(L0, L1, T[i])) for x, y in ((1, 0), (.55, .8), (0, 1), (-.55, .8), (-1, 0), (-.55, -.8), (0, -1), (.55, -.8))]; g = .78 + .45 * noise(np.arange(8) * 1.9, T[i] * 5); C[i] = hx('#c9ac7c') * g[:, None] * np.array([1.18, 1, .92, 1, 1.18, 1, .92, 1])[:, None]; C[i] = lerp(C[i], hx('#b0966a') * .85, .5 * (noise(T[i] * 9, 3.1) > .72))
    return loft(P, C, -Z_, Z_, hx(END))
add('woodSword', [sword(), board((-.072, 0, .045), (.072, 0, .045), .030, .034, (0, 0, 1), '#a98459', 5, 3, end='#c9a878'), log((0, 0, -.075), (0, 0, .04), .0150, .0140, '#7c5a3c', 6, 9, 4, .02), grip(-.066, .030, .0165), ball((0, 0, -.092), (.026, .019, .022), 4, hx('#8d6846'), 10, 7, .10, 0)])
r_ = lambda z: .0185 + .030 * math.sqrt(max(0, 1 - ((z - .375) / .098) ** 2)); lin = lambda S: lerp(hx('#8a6f4c') * (.70 + .5 * noise(S[..., 0] * 90, S[..., 1] * 90, S[..., 2] * 60))[..., None], hx('#1d1817'), ss(.325, .395, S[..., 2] + .02 * (noise(S[..., 0] * 40, S[..., 1] * 40, 3) - .5))[..., None])
hd = ball((0, 0, .385), (.043, .043, .085), 3, hx('#2a201b'), 14, 10, .30, 0)       # linen wound this way and that over the head, black with pitch above
add('torch', haft(-.20, .34, .0165, '#6f543c', 5, .008) + [hd, wrap((.285, .455), r_, .0045, .013, 4.2, 0, 1, lin), wrap((.300, .468), lambda z: r_(z) + .003, .0045, .012, 3.1, 2, 2, lin, -1.0), wrap((.33, .43), lambda z: r_(z) + .0055, .004, .012, 1.3, 4, 3, lin, 1.0), lock([V(.040, .010, .315), V(.052, .014, .290), V(.050, .020, .262)], [.012, .011, .005], [.0022, .002, .001], V(1, .2, 0), 4, 0, 5), lash((0, 0, .287), Z_, .023, 4, .022, '#b0935e')])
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
L = []; RD = .43; xs = np.linspace(-RD, RD, 9)      # planks, two quarters painted with red ochre and two with chalk, the paint worn along the grain; a rim of pale rawhide
for i in range(8):
    a, b = xs[i], xs[i + 1]; m_ = (a + b) / 2; h = math.sqrt(max(.01, RD * RD - min(abs(a), abs(b)) ** 2)); s = board((m_, -h, .028), (m_, h, .028), b - a + .002, .016, (0, 0, 1), ['#b08455', '#9f7147', '#bd9164'], 70 + i, 27); nr = np.abs(s.p[:, 1]) < .026; s.p[nr, 1] = np.sign(s.p[nr, 1]) * .0015; r = np.hypot(s.p[:, 0], s.p[:, 1]); face_ = s.p[:, 2] > .030; X_, Y_ = s.p[:, 0], s.p[:, 1]; w_ = ss(.64, .82, .65 * noise(X_ * 60 + i * 3, Y_ * 6, 2) + .35 * noise(X_ * 14, Y_ * 14, 5) + .25 * ss(.34, .43, r)); pt = np.where(((X_ > 0) ^ (Y_ > 0))[:, None], hx('#77372a'), hx('#b3a07b')) * (.84 + .26 * noise(X_ * 50, Y_ * 9, i))[:, None]; s.c = np.where(face_[:, None], lerp(pt, s.c, w_[:, None]), s.c); k = np.maximum(1, r / RD); s.p[:, 0] /= k; s.p[:, 1] /= k; s.n = None; s.normals(); L.append(s)
A = np.linspace(0, 6.283, 49); L.append(lock([V(math.cos(a) * RD, math.sin(a) * RD, .028) for a in A], [.016, .016], [.013, .013], lambda p: V(p[0], p[1], 0), 60, 0, 6)); L[-1].c = np.broadcast_to(hx('#c4ad84'), L[-1].p.shape) * (.78 + .4 * noise(L[-1].p[:, 0] * 40, L[-1].p[:, 1] * 40))[:, None]
for i in range(26): a = i / 26 * 6.283; L.append(peg((math.cos(a) * (RD - .022), math.sin(a) * (RD - .022), .030), Z_, .006, .010, '#3d2a1c'))
L += [lathe([(.098, .034), (.095, .044), (.074, .050), (.066, .078), (.040, .104), (.001, .112)], 20, lambda A, z, i: hx('#8a6a48') * (.72 + .5 * noise(np.cos(A) * 2, np.sin(A) * 2, z * 20))[:, None])] + [peg((math.cos(a) * .086, math.sin(a) * .086, .044), Z_, .006, .007, '#3d2a1c') for a in np.arange(6) * 1.047]
L += [log((-.105, 0, -.045), (.105, 0, -.045), .0165, .0165, '#8a6846', 6, 9, 5, .02)] + [board((sx * .092, 0, -.056), (sx * .100, 0, .020), .040, .022, (sx, 0, 0), '#7c5a3c', 4, 2) for sx in (-1, 1)] + [board((x_, -RD * .80, .014), (x_, RD * .80, .014), .040, .014, (0, 0, 1), '#7c5a3c', 4 + int(x_ > 0), 5) for x_ in (-.12, .12)]      # behind: two battens, and between them the bar he holds, a fist's room from the boards
add('shield', L)
# --- what lies about: a branch, a loose stone, a tuft of cut grass, split wood
add('branch', [log((-.42, 0, .022), (.42, .05, .026), .021, .012, '#7a6146', 5, 7, 8, .14, bend=.03, knots=3), log((.05, .02, .03), (.30, .22, .07), .010, .005, '#7a6146', 6, 5, 4, .1), log((-.18, 0, .03), (-.02, -.17, .05), .009, .005, '#7a6146', 7, 5, 4, .1)], ground=0)
add('looseStone', [ashlar((0, 0, .052), (.100, .078, .066), 5, ['#a39d92'], 8, .35, 7, 3.2, .16), ashlar((.135, .045, .032), (.056, .048, .040), 9, ['#8f8982'], 6, 0, 6, 3.2, .16)], ground=0)
add('firewood', [riven((-.19, 0, 0), (.19, 0, 0), .074, -1.15, 1.75, 'pine', 4)])
g = []; R = np.random.RandomState(6); T5 = np.linspace(0, 1, 6)      # grass by the handful: cut ends at one side, a tie that bites, the blades bending out beyond it
for i in range(44):
    a = R.uniform(0, 6.283); q = math.sqrt(R.rand()); o = V(0, math.cos(a), math.sin(a)); w = .017 * q; L1 = R.uniform(.20, .30); L0 = R.uniform(.12, .16); fl = q * R.uniform(.05, .10); P = [o * (w + .026 * q) + V(-.03 - L0, 0, 0), o * (w + .010 * q) + V(-.03 - L0 * .5, 0, 0), o * w + V(-.03, 0, 0), o * (w + fl * .28) + V(-.03 + L1 * .45, 0, 0), o * (w + fl * .75) + V(-.03 + L1 * .80, 0, -.012 * q), o * (w + fl * 1.15) + V(-.03 + L1, 0, -.05 * q)]
    c = hx(['#8e9e4e', '#a9ad5a', '#77893f', '#c3b56a'][R.randint(4)]) * R.uniform(.85, 1.12); s = lock(P, [.0055, .0065, .0055, .0085, .0065, .0008], [.0022, .0022, .0020, .0018, .0014, .0004], np.cross(o, V(1, 0, 0)), 7, 0, 4); x = s.p[:, 0]; s.c = np.clip(lerp(np.tile(c, (len(x), 1)), hx('#d9cc92'), (ss(-.09, -.17, x) * .8 + ss(.12, .24, x) * .35)[:, None]), 0, 1); g.append(s)
g.append(tube([V(-.030 + .010 * (t / 36 - .5) * 2, math.cos(t / 12 * 6.283) * .0215, math.sin(t / 12 * 6.283) * .0215) for t in range(37)], [.0048], 5, 40, lambda t, A, p: hx('#c9ad6a') * (.72 + .45 * np.clip(np.sin(A + t * 60), 0, 1))[:, None])); g += [cord([V(-.026, .02, .010), V(-.02, .036, .016), V(-.002, .052, .002 - .02 * k)], .0034, '#c9ad6a') for k in (0, 1)]; add('grassSheaf', g)
# --- meat, raw and roasted, on its stick; hide; the spit's forks
def meat(done, shank=True):
    """a haunch: the round of the thigh, the shank drawn in to the bone, a cap of fat over its back; roasted it is brown, darker on its ridges, crisp where the fat was"""
    f = Field((-.17, -.10, -.09), (.17, .10, .10), .0048); f.ell((-.056, .004, .002), (.080, .074, .047)); f.ell((-.004, .020, -.004), (.078, .054, .043), .03); f.ell((-.045, -.034, .004), (.060, .036, .036), .02); f.chain([(.0, 0, 0), (.055, -.002, .004), (.108, 0, .006)], [.044, .030, .017], .03); g = lambda X, Y, Z: noise(X * 16 + 2, Y * 62 + 6 * Z, Z * 62) - .5; f.push(lambda X, Y, Z: .0050 * g(X, Y, Z) + (.0045 if done else .0016) * (noise(X * 46, Y * 46, Z * 46) - .5)); m = f.mesh(2300); m.normals(); p = m.p; st = g(p[:, 0], p[:, 1], p[:, 2]) + .5; n1 = fbm(p[:, 0] * 12 + 3, p[:, 1] * 12, p[:, 2] * 12); up = m.n[:, 2] + .4 * m.n[:, 1]; fat = ss(.80, .98, up + 1.5 * (n1 - .5)) * ss(.10, .05, p[:, 0]); vein = ss(.70, .78, noise(p[:, 0] * 9 + 5, p[:, 1] * 46, p[:, 2] * 46)) * .55
    if done: m.c = lerp(hx('#5c3824'), hx('#875636'), n1[:, None]) * (.72 + .55 * st)[:, None]; m.c = lerp(m.c, hx('#ad7d4c') * (.8 + .4 * st)[:, None], (fat * .8)[:, None]); m.c = lerp(m.c, hx('#33190f'), (ss(.52, .72, fbm(p[:, 0] * 20 + 9, p[:, 1] * 20, p[:, 2] * 20)) * .75)[:, None])
    else: m.c = lerp(hx('#5f1d21'), hx('#8f3a37'), st[:, None]) * (.82 + .30 * n1)[:, None]; m.c = lerp(m.c, hx('#c9968a'), (vein * .7)[:, None]); m.c = lerp(m.c, hx('#dcc7a8') * (.84 + .22 * st)[:, None], (fat * .95)[:, None])
    b = hx('#d9c39c' if done else '#efe6d2'); bone = Field((.06, -.05, -.04), (.21, .05, .05), .0036); bone.chain([(.08, 0, .006), (.135, 0, .007), (.168, 0, .007)], [.0125, .0095, .0110], .01); bone.ell((.172, .002, .008), (.0135, .0165, .0150), .008); k = bone.mesh(420); k.normals(); k.c = b * (.80 + .28 * noise(k.p[:, 0] * 40, k.p[:, 1] * 40, k.p[:, 2] * 40))[:, None] * lerp(.55, 1, ss(.112, .135, k.p[:, 0]))[:, None]; return [m, k] if shank else [m]
def rod(a, b, r, r2, seed, knots=2, na=9, nl=16, tip=0): # a cut stick in its bark, pale where it is pointed
    R = np.random.RandomState(seed); K = R.uniform(.12, .88, knots); L = np.linalg.norm(V(*b) - V(*a)); return round_(a, b, lambda A, u: lerp(r, r2, u) * (1 + .10 * (noise(np.cos(A) * 2 + seed, np.sin(A) * 2, u * L * 9) - .5) + .22 * sum(np.exp(-((u - k) * L / .012) ** 2) * (1 + np.cos(A - k * 20)) / 2 for k in K)) * (1 - .82 * ss(1 - tip / L, 1, u) if tip else 1), lambda A, u: lerp(hx('#75583f') * (.70 + .55 * noise(np.cos(A) * 3 + seed, np.sin(A) * 3, u * L * 22))[..., None], hx('#dcc08e'), (ss(1 - tip / L, 1 - tip / L + .02, u) * .95 if tip else u * 0)[..., None]), na, nl, seed=seed)
def big(L): # the piece on the spit is a whole haunch, the stick through the middle of it
    for s in L: s.p = s.p * 1.45 + V(.04, 0, 0); s.normals()
    return L
stick = rod((-.62, 0, 0), (.62, 0, 0), .0115, .0095, 4, 3, 9, 26, .07); turned = lambda L: [s.move(rot(0, 0, 0)) for s in L]; add('meat', meat(False)); add('spitRaw', [stick] + big(meat(False, False))); add('spitDone', [stick] + big(meat(True, False)))
add('spitFork', [rod((0, 0, -.12), (.004, 0, .50), .0185, .0145, 5, 2, 10, 16), rod((.004, 0, .47), (.002, .062, .625), .0125, .0095, 6, 1, 8, 7), rod((.004, 0, .47), (0, -.058, .610), .0130, .0095, 7, 1, 8, 7), rod((0, 0, .22), (.030, .022, .262), .0085, .0075, 8, 0, 7, 3)], ground=0)
# --- the trunk in lengths, and what is left of the tree
for k, sd in (('pine', 21), ('birch', 22), ('oak', 24)):
    add('trunk_' + k, trunk(k, (-.75, 0, .165), (.75, 0, .165), .170, .158, sd), ground=0); add('stump_' + k, stump(k, .185 if k != 'birch' else .165, .30, sd + 2), ground=0)
# the cut in a standing tree: its upper face falls away into the dark, its lower one catches the light, chips stand along the lips (x is out of the tree; the light is painted in, for the tree is not opened)
n, w = 15, .125; t = np.linspace(-1, 1, n); R = np.random.RandomState(8); lip = np.sqrt(np.clip(1 - t ** 2, 0, 1)); P, C, N = [], [], []
for s, k in ((1.0, 0), (.90, 1), (.5, 2), (.04, 3), (-.04, 4), (-.42, 5), (-.90, 6), (-1.0, 7)):
    j = (R.rand(n) - .5) * (.012 if k in (1, 6) else 0); y = t * w; z = s * lip * (.060 if s > 0 else .050) + j * lip; x = .014 - 2.3 * y ** 2 - .009 * (1 - abs(s)) * lip + (.004 if k in (1, 6) else 0); P.append(np.stack([x, y, z], 1)); g = (.80 + .40 * noise(t * 14, s * 2 + 3))[:, None]; C.append((hx('#4a3426') if k in (0, 7) else hx('#a9865c') if k == 1 else hx('#8a6a48') if k == 2 else hx('#4f3828') if k in (3, 4) else hx('#ecc78c')) * g); N.append(np.tile(unit((.9, 0, -.45) if 0 < k < 4 else (.9, 0, .30) if k < 7 and k else (1, 0, 0)), (n, 1)))
m = 8; f = [q for i in range(m - 1) for j in range(n - 1) for q in ((i * n + j, i * n + j + 1, i * n + n + j + 1), (i * n + j, i * n + n + j + 1, i * n + n + j))]; s = Skin(np.concatenate(P), f); g = np.cross(s.p[s.f[:, 1]] - s.p[s.f[:, 0]], s.p[s.f[:, 2]] - s.p[s.f[:, 0]]).sum(0)
if g[0] < 0: s.f = s.f[:, ::-1]
s.c, s.n = np.clip(np.concatenate(C), 0, 1), np.concatenate(N); L = [s]
for i in range(5): y = R.uniform(-.7, .7) * w; q = -1; z = q * .052 * math.sqrt(1 - (y / w) ** 2); L.append(lock([V(.012 - 2.3 * y * y, y, z), V(.026 - 2.3 * y * y, y + .004, z + q * .006), V(.032 - 2.3 * y * y, y + .007, z + q * R.uniform(.0, .02))], [.016, .013, .006], [.004, .003, .001], V(0, 0, 1), 3, 0, 4)); L[-1].c = np.tile(hx('#e6c48e') * R.uniform(.8, 1.05), (len(L[-1].p), 1)); L[-1].normals()
O.add('notch', join(L))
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
