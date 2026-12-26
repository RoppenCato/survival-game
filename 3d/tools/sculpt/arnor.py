"""blender -b --factory-startup -P tools/sculpt/arnor.py -- <out.glb> : Arnor, the smith of the burnt steading, after his portrait: brown
hair tied back and a heavy beard with grey in both, a wool tunic rolled to the elbow, a leather apron hung from two rings, boots."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from man import *
from out import tube, ball
import man
SRC = 'C:/dev/SG/Art Director/work/rags/source/kit_fish_rags.blend'; OUT = sys.argv[sys.argv.index('--') + 1]; CLIPS = ['idle', 'sit']; ONCE = ['sit']
arm, old = rig(SRC, CLIPS)
H = head(hair=('#5b4431', '#36271c', '#9a8f82'), eyes='#4a3f33', style='smith', age=1.0, seed=8); TAG = {'head': 'Head', 'hair': hang('hairA', 'hairB', 1.70, 1.60, 1.50), 'braid': hang('braidA', 'braidB', 1.70, 1.60, 1.48)}; parts = [(q, TAG[q.tag]) for q in H[1:]]; parts.insert(0, (H[0], ('Head', 'Neck', 'Spine2')))
GREY = hx('#8d877c'); BD = [q for q in H[1:] if q.tag == 'head' and len(q.p) == 54 and q.p[:, 2].mean() < 1.655]; RG = np.random.RandomState(4)      # grey in some locks of the beard, and at the temples
for j in RG.choice(len(BD), 13, False): BD[j].c = np.clip(lerp(BD[j].c, GREY * (.82 + .4 * RG.rand()), .78), 0, 1)
for q in H[1:]:
    if len(q.p) > 800 and q.p[:, 2].max() > 1.80: q.c = lerp(q.c, GREY, (ss(.062, .080, np.abs(q.p[:, 0])) * ss(.05, -.01, q.p[:, 1]) * ss(1.80, 1.75, q.p[:, 2]) * ss(.35, .6, noise(q.p[:, 2] * 260, q.p[:, 1] * 60, 1.0)) * .85)[:, None])
    if q.tag == 'hair' and np.abs(q.p[:, 0]).max() > .078 and RG.rand() < .55: q.c = lerp(q.c, GREY, .45)
sk = limbs_skin(); parts += [(sk[0], None), (sk[4], None), (limbs_skin(False, 1.0)[1], None)]
SOOT = hx('#2e2825')
for q, _ in parts[-3:]: n = fbm(q.p[:, 0] * 14, q.p[:, 1] * 14, q.p[:, 2] * 14); q.c = lerp(q.c, q.c * V(.62, .58, .56), (ss(.60, .80, np.abs(q.p[:, 0])) * ss(.35, .65, n) * .6)[:, None])
W1, WD, WL = hx('#6f6049'), hx('#43392c'), hx('#8b7b60'); B_ = .020
lo, hi = (-.56, -.27, .58), (.56, .27, 1.62); f = Field(lo, hi, .0062); torso_cloth(f, .016, .74, .455, .014, belly=B_); folds(f, .0085); X, Y, Z = f.grid()[1:]
f.chain([(0, .018, 1.70), (0, .012, 1.535)], [.070, .080], .008, cut=True); g = Field(lo, hi, .0062); torso_cloth(g, -.012, .50, .62, .014, belly=B_, ds=-.013); ang = np.arctan2(X, -Y); sag = fbm(ang * 3, Z * 0 + 1.1) - .5
f.d = np.maximum(f.d, np.where(np.abs(X) < .24, .745 + .020 * sag - Z, -1)); f.d = np.maximum(f.d, np.where(np.abs(X) > .3, np.abs(X) - .435, -1)); f.d = np.maximum(f.d, np.where((Z < .95) | (np.abs(X) > .19) | (Z > 1.26), -g.d, -1)).astype(F)
for s in (-1, 1):   # the sleeves rolled above the elbow, two turns of cloth
    for x0, r, t in ((.425, .078, .017), (.400, .081, .015)): f.put(lambda X, Y, Z, x0=x0, r=r, t=t, s=s: np.sqrt((np.sqrt((Y - .02) ** 2 + (Z - 1.422) ** 2) - r + .010 * (noise(np.arctan2(Y - .02, Z - 1.422) * 1.6 + s * 4, x0 * 60) - .5)) ** 2 + ((X - s * x0 + .012 * np.sin(np.arctan2(Y - .02, Z - 1.422) + s)) * .72) ** 2) - t, V(s * x0 - .04, -.10, 1.30), V(s * x0 + .04, .14, 1.54), .007)
def skirt(p, lo_=.88, hi_=1.00):
    n1, A = weights(p); n2, C = weights(p * V(.62, .60, 1) + V(0, 0, .015), only=('Hips', 'UpLeg', 'Leg')); u = ss(hi_, lo_, p[:, 2]); return {k: A[i] * (1 - u) + C[i] * u for i, k in enumerate(n1)}
tu = whole(f.mesh(12000)); tu.normals(); cloth_paint(tu, f, W1, WD, WL, (hx('#4b3f31'), lambda p: ss(.90, .76, p[:, 2]) * .35 + .10)); tw_ = np.interp(tu.p[:, 2], [.5, .60, .95, 1.03, 1.12, 1.33, 1.40], [.165, .170, .178, .176, .150, .112, .110]); tu = trim(tu, lambda p: ~((np.abs(p[:, 0]) < tw_ - .028) & (p[:, 1] < -.03) & (p[:, 2] > .66) & (p[:, 2] < 1.300))); parts.append((tu, skirt))      # nothing of it under the apron, so nothing can come through
# the neck's band
rim = []
for i in range(49): a = i / 48 * 6.283; d = V(math.sin(a), -math.cos(a), 0); q = V(0, .015, 0) + d * .089; zs = np.arange(1.62, 1.30, -.002); v = f.at(np.stack([zs * 0 + q[0], zs * 0 + q[1], zs], 1)); k = np.nonzero(v < 0)[0]; rim.append(V(q[0], q[1], zs[k[0]] + .003))
r_ = lock(rim, [.013, .013], [.009, .009], lambda p: V(p[0], p[1] - .015, .10), 72, .1, 7); r_.c = np.broadcast_to(hx('#8a7a5e'), r_.p.shape) * (.86 + .28 * noise(r_.p[:, 0] * 90, r_.p[:, 1] * 90, r_.p[:, 2] * 90))[:, None]; parts.append((r_, None))
# trousers, and boots with a turned top
TR, TD, TL = hx('#55504a'), hx('#332f2c'), hx('#746c62'); f2 = Field((-.25, -.2, .20), (.25, .22, 1.02), .0065); f2.ell((0, .016, .93), (.130, .092, .09))
for s in (-1, 1): f2.chain([(s * .092, .014, .92), (s * .100, .012, .70), (s * .100, .008, .50), (s * .096, .016, .34), (s * .092, .016, .22)], [.080, .084, .074, .056, .046], .03)
f2.push(lambda X, Y, Z: .0065 * np.sin(Z * 66 + 5 * noise(np.arctan2(np.abs(X) - .1, -Y) * 2, Z * 8, np.sign(X))) * ss(.62, .42, Z) * ss(.33, .40, Z) + .004 * np.sin(np.arctan2(np.abs(X) - .1, -Y) * 6 + Z * 7) * ss(.80, .55, Z)); tr = whole(f2.mesh(5000)); cloth_paint(tr, f2, TR, TD, TL, (hx('#4b3f31'), lambda p: ss(.60, .30, p[:, 2]) * .5)); wn = ss(.07, .02, np.linalg.norm((np.stack([np.abs(tr.p[:, 0]), tr.p[:, 1], tr.p[:, 2]], 1) - V(.10, -.07, .52)) * V(1, .5, .8), axis=1)); tr.c = lerp(tr.c, TL * 1.1, (wn * .6)[:, None]); parts.append((tr, ('Hips', 'UpLeg', 'Leg')))
BT, BD, BL = hx('#5d402c'), hx('#33231a'), hx('#7d5a3e'); f3 = Field((-.02, -.25, -.01), (.22, .16, .42), .0052)
f3.chain([(.095, .016, .345), (.092, .018, .24), (.090, .014, .13), (.090, .012, .075)], [.070, .062, .050, .048], .02); f3.ell((.092, .036, .042), (.042, .048, .044), .02); f3.chain([(.092, -.005, .066), (.104, -.075, .052), (.116, -.140, .038)], [.046, .046, .040], .025); f3.ell((.118, -.150, .034), (.050, .050, .036), .02, rot(0, 0, .2)); f3.push(lambda X, Y, Z: .005 * np.sin(Z * 95 + Y * 22 + 3 * noise(X * 20, Y * 20)) * ss(.05, .08, Z) * ss(.24, .16, Z) + .003 * (noise(X * 40, Y * 40, Z * 40) - .5))
f3.put(lambda X, Y, Z: np.sqrt((np.sqrt((X - .095) ** 2 + (Y - .016) ** 2) - .068) ** 2 + ((Z - .325) * .42) ** 2) - .011, V(0, -.09, .28), V(.2, .12, .37), .004); f3.ell((.105, -.060, -.006), (.062, .165, .017), .004, rot(0, 0, .16)); f3.d = np.maximum(f3.d, -f3.grid()[3]).astype(F); f3.halve(2, .345, -1); bt = f3.mesh(4200); cloth_paint(bt, f3, BT, BD, BL, (hx('#6b5a47'), lambda p: ss(.12, .01, p[:, 2]) * .7), weave=.02); bt.c = lerp(bt.c, BL * 1.15, (ss(.29, .315, bt.p[:, 2]) * .45)[:, None]); bt.c = lerp(bt.c, BD * .8, (ss(.022, .012, bt.p[:, 2]) * .8)[:, None]); mi = Skin(bt.p * V(-1, 1, 1), bt.f[:, ::-1]); mi.c = bt.c.copy(); mi.n = bt.n * V(-1, 1, 1)
TH = [lock([V(.092 + .056 * math.sin(a), .012 - .056 * math.cos(a), z) for a in np.linspace(0, 6.283, 20)], [.008, .008], [.004, .004], lambda p: V(p[0] - .092, p[1] - .012, 0), 20, 0, 5) for z in (.135,)] + [lock([V(.148, .000, .135), V(.156, -.01, .10), V(.160, -.02, .062)], [.007, .008], [.003, .003], (1, 0, 0), 5, 0, 4)]
for q in TH: q.paint(hx('#8d6a48'))
for q in [bt, mi] + TH + [Skin(q.p * V(-1, 1, 1), q.f[:, ::-1]) for q in TH]:
    if q.c[0][0] == .5 and q.c[0][1] == .5: q.paint(hx('#8d6a48'))
    parts.append((q, ('Leg', 'Foot', 'ToeBase')))
# the apron: a hide over the tunic's front, its sides free, its foot worn
AP, AD, AL = hx('#7f5133'), hx('#46291a'), hx('#a3714a'); a = Field((-.30, -.32, .50), (.30, .10, 1.44), .0055); torso_cloth(a, .030, .46, 0, .030, belly=B_); a.push(lambda X, Y, Z: ss(.95, .75, Z) * (.006 + .008 * np.sin(X * 34 + 1.5 * np.sin(Z * 5))) + .003 * (noise(X * 12, Z * 9) - .5)); b = Field((-.30, -.32, .50), (.30, .10, 1.44), .0055); torso_cloth(b, .017, .40, 0, .030, belly=B_); b.push(lambda X, Y, Z: ss(.95, .75, Z) * (.006 + .008 * np.sin(X * 34 + 1.5 * np.sin(Z * 5))) + .003 * (noise(X * 12, Z * 9) - .5)); X, Y, Z = a.grid()[1:]
wd = np.interp(Z, [.5, .60, .95, 1.03, 1.12, 1.33, 1.40], [.165, .170, .178, .176, .150, .112, .110]); foot = .600 + .022 * (noise(X * 14, 3.3) - .5) + .020 * ss(.10, .17, np.abs(X)) * -1; a.d = np.maximum.reduce([a.d, -b.d, np.broadcast_to(np.abs(X) - wd + .006 * (noise(Z * 18, np.sign(X) * 3 + 5) - .5), a.d.shape), np.broadcast_to(Y - .02, a.d.shape), np.broadcast_to(foot - Z, a.d.shape), np.broadcast_to(Z - 1.335 - .010 * np.cos(X * 20), a.d.shape)]).astype(F)
for c, r in (((.05, -.20, .72), (.012, .08, .010)), ((-.09, -.20, .65), (.008, .08, .013))): a.ell(c, r, .003, cut=True)
ap = whole(a.mesh(6500)); cloth_paint(ap, a, AP, AD, AL, (SOOT, lambda p: ss(.80, .62, p[:, 2]) * .35 + ss(.08, .02, np.linalg.norm((p - V(.03, -.15, .98)) * V(1, .3, .7), axis=1)) * .9 + ss(.06, .02, np.linalg.norm((p - V(-.08, -.15, 1.20)) * V(1, .3, 1), axis=1)) * .8 + ss(.05, .02, np.linalg.norm((p - V(-.10, -.15, .80)) * V(1, .3, .8), axis=1)) * .9), weave=.02); e_ = np.interp(ap.p[:, 2], [.5, .60, .95, 1.03, 1.12, 1.33, 1.40], [.165, .170, .178, .176, .150, .112, .110]) - np.abs(ap.p[:, 0]); ap.c = lerp(ap.c, AL, (np.maximum(ss(.016, .006, e_), ss(1.318, 1.330, ap.p[:, 2])) * .55)[:, None]); ap.c = lerp(ap.c, AD, (np.exp(-((e_ - .022) / .0035) ** 2) * .6)[:, None]); parts.append((ap, skirt))
def on(x, z, off=.010, fld=None, back=False): F_ = fld or f; ys = np.arange(-.32, .05, .002) if not back else np.arange(.32, -.05, -.002); v = np.minimum(F_.at(np.stack([ys * 0 + x, ys, ys * 0 + z], 1)), a.at(np.stack([ys * 0 + x, ys, ys * 0 + z], 1)) if not back and z > .52 and z < 1.43 else 9); k = np.nonzero(v < 0)[0]; return V(x, ys[k[0]] - off * (1 if not back else -1), z) if len(k) else None
IRON = hx('#6b6d70')
for s in (-1, 1):   # the straps: up from two rings, over the shoulders, crossed on the back
    r0 = on(s * .086, 1.322, .009); th = np.linspace(0, 6.283, 17); q = tube([r0 + V(math.cos(t) * .021, 0, math.sin(t) * .021) for t in th], [.0052, .0052], 6, 24, IRON); parts.append((q, None)); q = lock([r0 + V(0, .004, -.012), r0 + V(0, -.006, -.020), r0 + V(0, .003, -.046)], [.014, .014], [.004, .004], (0, -1, 0), 5, 0, 4); q.paint(AL * .8); parts.append((q, None))
    F1 = [on(s * lerp(.088, .104, t), lerp(1.338, 1.455, t), .005) for t in (0, .25, .5, .75, 1)]; top = [V(s * .106, y, 0) for y in (-.02, .02, .055)]
    for t in top: zs = np.arange(1.60, 1.30, -.002); v = f.at(np.stack([zs * 0 + t[0], zs * 0 + t[1], zs], 1)); t[2] = zs[np.nonzero(v < 0)[0][0]] + .005
    K = [on(s * lerp(.100, -.110, t), lerp(1.45, 1.025, t), .0085, None, True) for t in np.linspace(0, 1, 18)]; K = [q + (V(0, max(0, max(K[max(0, i - 1)][1], K[min(17, i + 1)][1]) - q[1]) * .8, 0)) for i, q in enumerate(K)]; P = [q for q in F1 + top + K if q is not None]; q = lock(P, [.0170, .0170], [.0060, .0060], lambda p: V(p[0] * .3, p[1] - .012, p[2] - 1.32), 60, 0, 4); q.c = np.broadcast_to(AP * .92, q.p.shape) * (.85 + .3 * noise(q.p[:, 0] * 50, q.p[:, 1] * 50, q.p[:, 2] * 30))[:, None]; parts.append((q, None))
# the belt over it, a ring buckle and its tongue, a pouch, and a pair of tongs hung at the back
u = Field((-.30, -.32, .50), (.30, .30, 1.44), .0062); torso_cloth(u, .032, .46, 0, .030, belly=B_); BZ = 1.035; P = []
for i in range(61):
    g_ = i / 60 * 6.283; d = V(math.sin(g_), -math.cos(g_), 0); t = np.arange(.05, .30, .002); v = np.minimum(u.at(V(0, .012, BZ) + d * t[:, None]) if abs(g_ - 3.1416) > 1.6 else 9, f.at(V(0, .012, BZ) + d * t[:, None])); k = np.nonzero(v > .001)[0]; P.append(V(0, .012, BZ) + d * (t[k[0]] + .004))
BELT = ('Hips', 'Spine', 'Spine1'); q = lock(P, [.0225, .0225], [.0055, .0055], lambda p: V(p[0], p[1] - .012, 0), 72, 0, 6); q.c = np.broadcast_to(hx('#4b3020'), q.p.shape) * (.8 + .4 * noise(q.p[:, 0] * 40, q.p[:, 1] * 40, q.p[:, 2] * 60))[:, None]; parts.append((q, BELT)); c = P[0] + V(.012, -.006, 0)
parts.append((tube([c + V(math.cos(t) * .026, 0, math.sin(t) * .026) for t in np.linspace(0, 6.283, 17)], [.0052, .0052], 7, 26, hx('#a98a4e')), BELT)); parts.append((tube([c + V(-.028, -.004, 0), c + V(.03, -.008, .002)], [.0042, .003], 6, 3, hx('#a98a4e')), BELT)); q = lock([c + V(.024, .002, 0), c + V(.045, -.010, -.02), c + V(.050, -.006, -.08), c + V(.046, .002, -.135)], [.017, .017, .016, .008], [.004, .004], (0, -1, 0), 8, 0, 4); q.paint(hx('#5a3a27')); parts.append((q, BELT))
h_ = P[46]; f4 = Field(h_ - V(.09, .09, .15), h_ + V(.09, .09, .06), .005); f4.ell(h_ + V(-.018, 0, -.070), (.030, .052, .055)); f4.ell(h_ + V(-.030, 0, -.048), (.022, .054, .034), .004); pq = f4.mesh(900); cloth_paint(pq, f4, hx('#6d4a31'), hx('#3d281b'), hx('#8f6546'), weave=.02); parts.append((pq, BELT))
for s in (-1, 1): m = P[24]; parts.append((tube([m + V(.006 * s, .012, .05), m + V(.010 * s, .016, -.02), m + V(.020 * s, .022, -.13), m + V(.012 * s, .028, -.26)], [.0052, .0055, .0060, .0048], 6, 10, hx('#4d4c4d')), BELT))
m = P[24]; parts.append((tube([m + V(-.012, .014, .045), m + V(0, .012, .085), m + V(.012, .014, .045)], [.007, .009, .007], 6, 8, hx('#4d4c4d')), BELT))
o = dress(arm, parts)
# the hammer, through his right fist: the head on the thumb's side, a little forward
k0 = V(-.836, .008, 1.386); d = V(-.34, -.94, .0); d /= np.linalg.norm(d); w = np.cross(d, V(0, 0, 1)); w /= np.linalg.norm(w); v_ = np.cross(w, d); hs = [tube([k0 - d * .10, k0 + d * .02, k0 + d * .235], [.0140, .0118, .0135], 9, 14, lambda t, a, q: hx('#8a643f') * (.8 + .4 * noise(t * 22, a * 2))[:, None])]
c = k0 + d * .222; hf = Field(c - V(.12, .12, .12), c + V(.12, .12, .12), .0045); RR = np.stack([w, d, v_], 1); hf.box(c, (.062, .024, .023), RR, .006); hf.box(c + w * .058, (.016, .028, .027), RR, .007, .006); hf.box(c - w * .068, (.018, .024, .011), RR, .005, .010); hm = hf.mesh(700); hm.normals(); hm.c = np.broadcast_to(hx('#5f6165'), hm.p.shape) * (.75 + .5 * fbm(hm.p[:, 0] * 30, hm.p[:, 1] * 30, hm.p[:, 2] * 30))[:, None]; hm.c = lerp(hm.c, hx('#a9acad'), (ss(.060, .072, (hm.p - c) @ w) * .7)[:, None]); hs.append(hm); hs.append(tube([c + d * .010, c + d * .034], [.013, .0125], 8, 2, hx('#c19a68')))
hob = dress(arm, [(q, 'RightHand') for q in hs], name='hammer')
exec(open(os.path.join(HERE, 'finish.py')).read()); exec(open(os.path.join(HERE, 'gait.py')).read())
def stroke():
    """three blows at waist height and a breath between: the arm goes up, the shoulder with it, the wrist falls last"""
    N = 78; S = Poser(arm); S.last = {}; new_clip(arm, 'hammer'); K = {k: per(q) for k, q in {'sw': [(0, 26), (.10, 70), (.17, 88), (.225, 27), (.25, 25), (.36, 72), (.42, 88), (.475, 27), (.50, 25), (.61, 74), (.67, 90), (.725, 27), (.76, 25), (.88, 24)], 'el': [(0, 62), (.10, 100), (.17, 104), (.225, 46), (.25, 48), (.36, 100), (.42, 104), (.475, 46), (.50, 48), (.61, 100), (.67, 106), (.725, 46), (.76, 48), (.88, 60)], 'wr': [(0, 4), (.10, -12), (.17, -22), (.225, 30), (.25, 26), (.36, -12), (.42, -22), (.475, 30), (.50, 26), (.61, -12), (.67, -22), (.725, 30), (.76, 26), (.88, 12)], 'b': [(0, .15), (.17, -.8), (.225, 1), (.42, -.8), (.475, 1), (.67, -.9), (.725, 1), (.88, .3)]}.items()}
    for f in range(1, N + 2):
        t = (f - 1) / N; G = {}; b = K['b'](t); br = math.sin(t * 6.283); torso(G, 8, 0, 7 + b * 2, -4 + b * 7, 17 + b * 6, head=10 + b * 2, cr=b * 1.5)
        armpose(G, 'Right', K['sw'](t), 68, K['el'](t), 12); G['RightHand'] = G['RightForeArm'] @ RX(K['wr'](t)); armpose(G, 'Left', 24 + b * .6, 72, 52 - b, 26); leg(G, 'Left', 20 + b, 20, 2 + b * .2, 10, 0, 3); leg(G, 'Right', -6 + b, 16, 14, 16, 0, 5); G['LeftFoot'] = RZ(10); G['RightFoot'] = RZ(-22); G['LeftToeBase'] = G['LeftFoot']; G['RightToeBase'] = G['RightFoot']
        P, g = S.fk(G, V(0, 0, 0)); an = (P['LeftFoot'] + P['RightFoot']) / 2; z = min(P['LeftFoot'][2], P['RightFoot'][2]); S.set(G, V(-an[0], .02 - an[1], .088 - z), f)
def carry():
    """at rest the hammer hangs beside his thigh, its head down"""
    a = bpy.data.actions['idle']; play(arm, a); sc = bpy.context.scene; B = arm.pose.bones['mixamorig:RightHand']; f0, f1 = (int(round(v)) for v in a.frame_range); Q = []
    for f in range(f0, f1 + 1): sc.frame_set(f); M = (arm.matrix_world @ B.matrix).copy(); T = Matrix.Rotation(math.radians(38), 4, 'X'); h = M.to_translation(); Q.append(arm.matrix_world.inverted() @ (Matrix.Translation(h) @ T @ Matrix.Translation(-h) @ M))
    fc, bag = fcurves(a)
    for c in fc:
        if 'RightHand"' in c.data_path: bag.fcurves.remove(c)
    B.rotation_mode = 'QUATERNION'; last = None
    for i, f in enumerate(range(f0, f1 + 1)):
        sc.frame_set(f); B.matrix = Q[i]; q = B.rotation_quaternion.copy()
        if last and q.dot(last) < 0: q.negate()
        last = q; B.rotation_quaternion = q; B.location = (0, 0, 0); B.scale = (1, 1, 1); B.keyframe_insert('rotation_quaternion', frame=f)
def both(): carry(); stroke()
finish(arm, [o, hob], CLIPS, OUT, old, both)
