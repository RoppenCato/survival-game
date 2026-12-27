"""blender -b --factory-startup -P tools/sculpt/hero_new.py -- <out.glb> : hero.py's figure whole, with a better side to his head: the hair grows
down over the temple and in front of the ear, the outer socket is filled so no scar of shadow runs on from the brow, and the ear is seen, the
long hair tucked behind it. Only man.head changes, by the edits below on its text; every one must find its place or the build stops."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import man
from man import *
EDITS = [
    # the socket's outer edge filled, the temple a shallow hollow with a bone line over it
    ("    f.ell((0, -8.9, 11.6), (1.6, 1.8, 3.2), .8)\n", "    for s in (-1, 1): f.ell((s * 6.55, -5.4, 13.0), (1.55, 2.2, 1.9), 1.5); f.ell((s * 6.75, -2.9, 11.4), (1.75, 3.4, 4.4), 2.0); f.ell((s * 11.75, -4.0, 17.0), (3.0, 3.0, 2.6), 2.2, cut=True)\n    f.ell((0, -8.9, 11.6), (1.6, 1.8, 3.2), .8)\n"),
    # cooler, darker skin in the hollow; the roots of the hair painted down the temple to the sideburn
    ("    if beard: c = lerp(c, hx(hair[1]) * 1.15,", "    c = lerp(c, SKIN_D * .92, np.clip(spot(8.0, -4.6, 15.6, (2.4, 2.2, 3.0)) * .40, 0, 1)); tl = -4.3 + 2.9 * ss(18.5, 12.5, z) + .5 * np.sin(z * 2.6) * np.sin(z * 1.1 + 1); c = lerp(c, hx(hair[1]) * 1.12, (ss(tl - .7, tl + .5, y) * ss(1.6, .4, y) * ss(10.0, 12.0, z) * ss(6.0, 7.0, x) * .92)[:, None])\n    if beard: c = lerp(c, hx(hair[1]) * 1.15,"),
    # the combed mass starts lower at the temple and drops behind the ear, not over it
    ("- 2.2 * ss(.75, 1.05, az) - 6.4 * ss(1.60, 1.85, az) - 5.0 * ss(1.9, 2.5, az)", "- 3.0 * ss(.80, 1.12, az) - 5.6 * ss(1.80, 2.02, az) - 5.0 * ss(2.0, 2.5, az)"),
    # the long hair hangs from behind the ear
    ("az = math.pi + u * 1.46; au = abs(u)", "u = math.copysign(min(abs(u), .80 + .04 * (k % 3)), u); az = math.pi + u * 1.46; au = abs(u)"),
    ("azc = math.pi + cu * (1.46 if abs(cu) > .8 else 1.15)", "azc = math.pi + cu * (1.22 if abs(cu) > .8 else 1.10)"),
    # short hair combed back from the temple, over the ear's top, and a sideburn that hangs from it
    ("        def braid(P, r, n, tie=True):\n", """        Q_ = np.random.RandomState(11)
        def lay(P, w, th, up, seg): g = lock(P, w, th, up, seg, .55, 6); t = along(g, 6, seg); g.c = np.clip(lerp(lerp(D, H, np.clip(t * 1.8 + .25, 0, 1)[:, None]), T, (ss(.55, 1.0, t) * .35)[:, None]) * (.86 + .24 * Q_.rand()), 0, 1); return g
        for s in (-1, 1):
            for i in range(12):
                t = i / 11; z0 = lerp(19.0, 12.2, t); y0 = -4.2 + 2.7 * ss(18.5, 12.5, z0) + Q_.uniform(-.3, .3); J = Q_.uniform(-.25, .25); w = Q_.uniform(.48, .72)
                K = [(y0, z0, .06), (y0 + 2.2, z0 - .5 + J, .44), (2.0, 16.9 + 1.5 * (1 - t * 2.4) + J, .62), (4.8, 15.4 + 1.2 * (1 - t * 2.4), .20)] if t < .42 else [(y0, z0, .06), (y0 + .9, z0 - 1.1, .40), (min(y0 + 1.5, -.7 + J), z0 - 2.7, .42), (min(y0 + 1.6, -.9 + J), z0 - 4.4, .10)]; L.append(lay([snap(V(s * 8.5, y, z), h) for y, z, h in K], [.16, w, w * .95, .06], [.06, .26, .26, .03], lambda p: out(p), 8))
        def braid(P, r, n, tie=True):
"""),
]
src = open(os.path.join(HERE, 'man.py'), encoding='utf8').read().replace('\r\n', '\n'); i, j = src.index('def head('), src.index('\ndef limbs_skin('); h = src[i:j]
for a, b in EDITS: assert h.count(a) == 1, a[:60]; h = h.replace(a, b)
exec(compile(h, 'man.head, edited', 'exec'), man.__dict__)
me = open(os.path.join(HERE, 'hero.py'), encoding='utf8').read(); __file__ = os.path.join(HERE, 'hero.py'); exec(compile(me, __file__, 'exec'))
