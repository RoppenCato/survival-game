"""How the trolls move (every number mine). Front is -y, his left +x; lengths in a kind's own units (T.scale makes them metres). of(kind, T) gives [(name, frames, pose of 0..1, loops)].
A fighter's blow is two clips: a drawing back that ends at its furthest, and the blow that starts there. The pace each way of going keeps step with is printed: src/foes.js has it."""
import math
import numpy as np
from troll_kit import keyed, ss, lerp, mirx, noise
def V(*v): return np.array([float(x) for x in (*v, 0)][:3])
sn = lambda t, k=1, p=0.: math.sin(2 * math.pi * (k * t + p)); cs = lambda t, k=1, p=0.: math.cos(2 * math.pi * (k * t + p))
def sm01(a, b, t): return float(ss(a, b, np.float64(t)))
def add(D, **k): D = dict(D); [D.__setitem__(n, np.asarray(D[n]) + v if not np.isscalar(D[n]) else D[n] + v) for n, v in k.items()]; return D
def pace(T, name, S, b, N): print('PACE %s %.2f m/s (one round of the clip a second is worth %.2f)' % (name, S / b / (N / 30) * T.scale, S / b * T.scale), flush=True)
def going(T, base, S, b, N, H, bob=.02, dz=.02, sway=.03, hyaw=8, roll=4, cyaw=9, lean=4, arm=.18, armz=.05, wide=0., heel=26, toe=12, out=8, hands='LR', nod=3, belly=5, tail=10, y=0., jaw=0.):
    """walking: the hips turn with the leading leg and tip off the lifted side, the chest turns against them, the head stays on what he looks at"""
    def f(t):
        D = dict(base); D.update(T.step('L', t, S, b, H, wide, heel, toe, out, y)); D.update(T.step('R', t + .5, S, b, H, wide, heel, toe, out, y)); hy = -hyaw * cs(t); cy = cyaw * cs(t, 1, -.04); ro = -roll * sn(t, 1, .02)
        D['loc'] = V(sway * sn(t, 1, .02), 0, -dz - bob * cs(t, 2, -.06)); D['hip'] = V(lean * .3, ro, hy); D['sp'] = V(lean * .4, -ro * .6, -hy * .5 + cy * .4); D['ch'] = V(lean * .5 + 1.4 * cs(t, 2, -.2), -ro * .8, -hy * .5 + cy * .6); D['nk'] = V(-lean * .5, 0, -cy * .5); D['hd'] = V(-lean * .5 + nod * cs(t, 2, -.32), ro * .3, -cy * .5); D['belly'] = belly * cs(t, 2, -.22); D['tail'] = V(4 * cs(t, 2), 0, tail * sn(t, 1, .1)); D['tail2'] = V(6 * cs(t, 2, -.2), 0, tail * 1.4 * sn(t, 1, -.05)); D['jaw'] = jaw
        for d, q in (('L', 1), ('R', -1)):
            if d in hands: a = q * cs(t, 1, -.03); D['h' + d] = np.asarray(base['h' + d]) + V(0, arm * a, armz * (a * a) * .8 - armz * .2); D['ho' + d] = V(-8 * a, 0, 0); D['cl' + d] = V(0, -5 * a)
        return D
    return f
def staffed(f, T, S, b, H, x=0., y0=0., tilt=9):
    """the staff in his right hand goes with the left foot: set down, passed, carried on"""
    def g(t):
        D = f(t); u = (t + .02) % 1; w = T.BASE['hR']
        if u < b: v = u / b; D['hR'] = V(w[0] - x, w[1] + y0 - S / 2 + S * v, w[2]); D['hwR'] = V(-90 + lerp(-tilt, tilt, v) * -.35, 0, 0)
        else: v = (u - b) / (1 - b); e = .5 - .5 * math.cos(math.pi * v); D['hR'] = V(w[0] - x, w[1] + y0 + S / 2 - S * e, w[2] + H * math.sin(math.pi * v)); D['hwR'] = V(-90 + lerp(tilt, -tilt, e) * -.35, 0, 0)
        D['wR'] = 0.; D['hkR'] = 1.; return D
    return g
def breathing(T, base, a=1.0, sway=.012, look=8, extra=None):
    def f(t):
        D = add(base, loc=V(sway * sn(t), 0, -.008 * a - .006 * a * sn(t, 2)), hip=V(0, .8 * a * sn(t), 0), ch=V(-1.4 * a * sn(t, 2), 0, 1.5 * a * sn(t, 1, .1)), sp=V(-.8 * a * sn(t, 2), 0, 0), belly=3.0 * a * sn(t, 2, -.04), clL=V(1.6 * a * sn(t, 2), 0), clR=V(1.6 * a * sn(t, 2), 0), hd=V(1.6 * sn(t, 2, -.1), 1.5 * sn(t, 1, .3), look * sm01(.18, .30, t) * (1 - sm01(.42, .52, t)) - look * .8 * sm01(.62, .72, t) * (1 - sm01(.86, .97, t))), tail=V(0, 0, 9 * sn(t, 1, .1)), tail2=V(0, 0, 14 * sn(t, 1, -.06)))
        if 'L' : D['hL'] = np.asarray(D['hL']) + V(.008 * sn(t, 2), 0, .008 * sn(t, 2)); D['hR'] = np.asarray(D['hR']) + V(-.008 * sn(t, 2, .05), 0, .008 * sn(t, 2, .05)) if base['wR'] > .5 else D['hR']
        return extra(t, D) if extra else D
    return f
def speech(t): return 3 + 13 * max(0, noise(np.array([t * 26.]), 3.3)[0] - .28) * (1 - sm01(.44, .50, t) * (1 - sm01(.58, .62, t))) * 1.4      # the jaw as he talks: a word, a word, a pause
def of(KIND, T):
    B, J = dict(T.BASE), T.J; C = []; wr = J['wr']; L = lambda *v: V(*v); mir = lambda v: V(-v[0], v[1], v[2])
    def both(n, v): return {n + 'L': V(*v), n + 'R': mirx(V(*v), -1)}
    fist = lambda a=62, b=34: dict(fgL=a, fgR=a, thL=b, thR=b)
    if KIND in ('far', 'mor', 'gammel', 'unge'):
        S = dict(far=.44, mor=.32, gammel=.30, unge=.38)[KIND]; N = dict(far=36, mor=36, gammel=42, unge=26)[KIND]
        if KIND == 'mor': B.update(wR=1.)
        w = going(T, B, S, .64, N, .10, bob=.018, dz=.022, sway=.035 if KIND != 'unge' else .02, hyaw=7, roll=4.5, cyaw=7 if KIND != 'mor' else 4, lean=3, arm=.15 if KIND == 'far' else .09, hands='LR' if KIND in ('far', 'unge') else '' if KIND == 'mor' else 'L', out=12)
        if KIND == 'gammel': w = staffed(w, T, .30, .64, .07)
        C += [('walk', N, w, True)]; pace(T, 'walk', S, .64, N)
        if KIND == 'unge':
            def scratch(t, D):      # a good scratch behind the ear, and a hop from foot to foot
                k = sm01(.50, .58, t) * (1 - sm01(.80, .88, t)); D['hR'] = lerp(D['hR'], V(-.34, -.20 + .02 * sn(t, 18), 1.42 + .025 * sn(t, 18)), k); D['hoR'] = V(30 * k, 20 * k, 0); D['fgR'] = 14 + 26 * k + 12 * k * sn(t, 18); D['hd'] = np.asarray(D['hd']) + V(2, -14 * k, 0); D['ch'] = np.asarray(D['ch']) + V(0, -4 * k, 0); D['epR'] = lerp(V(.45, .85, 0), V(1, .3, -.2), k); return D
            C += [('idle', 120, breathing(T, B, 1.3, .02, 26, scratch), True), ('run', 16, going(T, B, .56, .40, 16, .17, bob=-.045, dz=.03, sway=.015, hyaw=12, roll=5, cyaw=14, lean=16, arm=.24, armz=.10, heel=44, toe=8, jaw=9), True)]; pace(T, 'run', .56, .40, 16)
            def prate(t): D = breathing(T, B, 1.2, .02, 10)(t); D['jaw'] = speech(t); D['hL'] = L(.40, -.42 + .05 * sn(t, 4), .96 + .05 * sn(t, 4, .2)); D['hR'] = L(-.40, -.42 + .05 * sn(t, 4, .5), .96 + .05 * sn(t, 4, .7)); D['fgL'] = D['fgR'] = 20 + 10 * sn(t, 4); D['hd'] = np.asarray(D['hd']) + V(-6, 5 * sn(t, 3), 0); return D
            C += [('talk', 90, prate, True)]
        else:
            C += [('idle', 110, breathing(T, B, 1.0, .012, 12 if KIND != 'gammel' else 7), True)]
            def talk(t):
                D = breathing(T, B, 1.0, .014, 4)(t); D['jaw'] = speech(t); D['hd'] = np.asarray(D['hd']) + V(3 * sn(t, 5), 3.5 * sn(t, 2, .1), 5 * sn(t, 1)); k = sm01(.02, .14, t) * (1 - sm01(.40, .52, t)); m = sm01(.54, .66, t) * (1 - sm01(.86, .98, t))
                if KIND == 'far': D['hR'] = lerp(lerp(D['hR'], L(-.52, -.50, 1.18 + .05 * sn(t, 5)), k), L(-.34, -.52, 1.28 + .03 * sn(t, 6)), m); D['hoR'] = V(0, 42 * k + 20 * m, 0); D['fgR'] = 14 + 6 * k + 34 * m; D['hL'] = lerp(D['hL'], L(.50, -.44, 1.08), k * .9); D['hoL'] = V(0, 38 * k, 0)
                elif KIND == 'mor': D['hR'] = lerp(D['hR'], L(-.44, -.50, 1.16 + .06 * sn(t, 5)), max(k, m)); D['hwR'] = V(-90 + 12 * max(k, m) * sn(t, 5, .1), 0, 0); D['ch'] = np.asarray(D['ch']) + V(3 * k, 0, 4 * m)
                else: D['hL'] = lerp(lerp(D['hL'], L(.30, -.52, 1.06 + .04 * sn(t, 4)), k), L(.12, -.50, 1.00 + .06 * sn(t, 2)), m); D['hoL'] = V(0, 30 * k, 0); D['fgL'] = 14 + 26 * k + 20 * m      # a crooked finger; a hand down through the beard
                return D
            C += [('talk', 120, talk, True)]
        if KIND == 'gammel':
            st = dict(B); st.update(loc=V(0, .14, -.20), hip=V(-6, 0, 0), sp=V(7, 0, 0), ch=V(5, 0, 0), hd=V(-6, 0, 0), fL=L(.25, -.30, .05), fR=L(-.25, -.24, .05), kpL=V(.55, -1, .3), kpR=V(.55, -1, .3), hL=L(.26, -.30, .66), hoL=V(10, 10, 0), hR=L(-.50, -.44, .94), fyL=16., fyR=18., tail=V(-30, 0, 12), tail2=V(-40, 0, 20)); C += [('sit', 120, breathing(T, st, .9, .004, 9), True)]
        if KIND == 'far': pass
    if KIND in ('brute', 'jutul', 'thurs'):
        big = KIND == 'thurs'; B.update(fgL=26., fgR=26. if not big else 66., thL=14., thR=14. if not big else 34.)
        
        C += [('idle', dict(brute=96, jutul=100, thurs=130)[KIND], breathing(T, B, 1.2, .016, 9), True)]
        S, b, N = dict(brute=(.54, .63, 36), jutul=(.78, .62, 38), thurs=(.60, .66, 52))[KIND]; w = going(T, B, S, b, N, .13 if KIND != 'jutul' else .16, bob=.022, dz=.030, sway=.05 if KIND != 'jutul' else .03, hyaw=9, roll=6 if KIND != 'jutul' else 3.5, cyaw=9, lean=6, arm=.20 if KIND != 'jutul' else .26, hands='L' if big else 'LR', out=12 if KIND != 'jutul' else 6, belly=6 if KIND != 'jutul' else 1)
        if big: w = staffed(w, T, .60, .66, .12, .04)
        C += [('walk', N, w, True)]; pace(T, 'walk', S, b, N)
        if not big: S, b, N = dict(brute=(.70, .44, 23), jutul=(1.02, .42, 24))[KIND]; C += [('run', N, going(T, B, S, b, N, .20 if KIND == 'brute' else .26, bob=-.05, dz=.055, sway=.04, hyaw=13, roll=7 if KIND == 'brute' else 4, cyaw=14, lean=20 if KIND == 'brute' else 24, arm=.32, armz=.16, heel=40, toe=8, belly=9, jaw=10), True)]; pace(T, 'run', S, b, N)
        fx, fy = J['ball'][0], J['ball'][1]; HB = {k: B[k] for k in ('hL', 'hR', 'wL', 'wR', 'epL', 'epR', 'hoL', 'hoR', 'hkL', 'hkR', 'hwL', 'hwR', 'fgL', 'fgR', 'thL', 'thR', 'loc', 'hip', 'sp', 'ch', 'nk', 'hd', 'jaw', 'fL', 'fR', 'fpL', 'fpR', 'belly', 'clL', 'clR')}
    if KIND == 'brute':
        a0 = dict(hR=L(-1.10, .42, 1.22), hoR=V(-20, 0, 0), hL=L(.66, -.58, 1.02), ch=V(-2, 6, -34), sp=V(0, 4, -14), hip=V(0, 4, -16), hd=V(2, 0, 34), nk=V(0, 0, 14), loc=V(-.10, .05, -.05), jaw=13., fgR=48., thR=30., clR=V(8, -10), belly=-3.)
        C += [('windup', 24, keyed(B, (0, HB), (.35, dict(loc=V(.03, -.02, -.03), ch=V(2, -2, 8), hR=L(-.86, -.30, .80), hd=V(0, 0, -4))), (.86, a0), (1, a0)), False),
              ('attack', 34, keyed(B, (0, a0), (.12, dict(hR=L(-1.10, -.30, .92), ch=V(10, 2, -14), sp=V(6, 0, -6), hip=V(2, 0, -4), loc=V(-.03, -.06, -.09))), (.25, dict(hR=L(-.46, -1.02, .70), ch=V(16, -4, 20), sp=V(9, -3, 10), hip=V(3, -2, 10), hd=V(-16, 0, -14), nk=V(-6, 0, -8), loc=V(.05, -.15, -.12), jaw=24., hoR=V(0, 0, 0), clR=V(0, 12), hL=L(.86, .10, .96), belly=8.)), (.40, dict(hR=L(.42, -.80, .82), ch=V(14, -8, 44), sp=V(8, -5, 20), hip=V(3, -3, 16), hd=V(-10, 0, -30), nk=V(-6, 0, -16), loc=V(.09, -.14, -.10), hoR=V(16, 0, 0), jaw=12.)), (.58, dict(hR=L(.46, -.70, .86), ch=V(12, -8, 46), hL=L(.94, .16, .94), loc=V(.09, -.12, -.09), jaw=8., fgR=48., thR=30., belly=-2., clR=V(0, 10))), (1, HB)), False)]
        up = dict(both('h', (.34, -.12, 2.42)), ch=V(-20, 0, 0), sp=V(-9, 0, 0), hip=V(-3, 0, 0), hd=V(24, 0, 0), nk=V(8, 0, 0), loc=V(0, .07, .02), jaw=20., epL=V(1, .25, .3), epR=V(1, .25, .3), fpL=9., fpR=9., clL=V(24, 0), clR=V(24, 0), belly=-6., **fist(74, 40))
        dn = dict(both('h', (.24, -1.06, .40)), wL=0., wR=0., ch=V(34, 0, 0), sp=V(22, 0, 0), hip=V(12, 0, 0), hd=V(-40, 0, 0), nk=V(-18, 0, 0), loc=V(0, -.10, -.17), jaw=16., fpL=0., fpR=0., clL=V(-4, 14), clR=V(-4, 14), belly=12., epL=V(1, .5, 0), epR=V(1, .5, 0), **fist(74, 40))
        C += [('windup2', 30, keyed(B, (0, HB), (.28, dict(loc=V(0, -.02, -.10), ch=V(12, 0, 0), hL=L(.62, -.46, .74), hR=L(-.62, -.46, .74), fgL=50., fgR=50.)), (.84, up), (1, up)), False),
              ('attack2', 40, keyed(B, (0, up), (.10, dict(hL=L(.34, -.50, 2.20), hR=L(-.34, -.50, 2.20), ch=V(-2, 0, 0), sp=V(2, 0, 0), wL=1., wR=1., loc=V(0, .0, .0))), (.22, dn), (.27, dict(hL=L(.25, -1.05, .45), hR=L(-.25, -1.05, .45), loc=V(0, -.10, -.14), belly=-6.)), (.52, dict(dn, belly=0., jaw=6.)), (.74, dict(wL=0., wR=0., loc=V(0, -.02, -.10), ch=V(20, 0, 0))), (1, HB)), False)]
    if KIND == 'jutul':
        a0 = dict(hR=L(-.78, .30, 2.02), hoR=V(-24, 0, 0), hL=L(.46, -.70, 1.30), ch=V(-8, 4, -34), sp=V(-4, 3, -14), hip=V(0, 3, -16), hd=V(6, 0, 34), nk=V(0, 0, 14), loc=V(-.05, .06, -.06), jaw=11., fgR=30., thR=20., clR=V(16, -10))
        C += [('windup', 20, keyed(B, (0, HB), (.84, a0), (1, a0)), False),
              ('attack', 30, keyed(B, (0, a0), (.12, dict(hR=L(-.80, -.40, 1.86), ch=V(8, 0, -12), sp=V(6, 0, -4), hip=V(3, 0, -4), loc=V(-.01, -.05, -.10))), (.25, dict(hR=L(-.24, -1.02, 1.10), ch=V(24, -4, 20), sp=V(14, -3, 9), hip=V(8, -2, 10), hd=V(-24, 0, -14), nk=V(-12, 0, -6), loc=V(.04, -.14, -.16), jaw=22., clR=V(0, 14), hL=L(.66, .16, 1.24), hoR=V(4, 0, 0))), (.40, dict(hR=L(.42, -.62, .92), ch=V(22, -8, 42), sp=V(13, -4, 18), hip=V(7, -3, 16), hd=V(-18, 0, -30), nk=V(-10, 0, -14), hoR=V(20, 0, 0))), (.56, dict(hR=L(.44, -.56, .94), ch=V(20, -8, 43), loc=V(.05, -.12, -.14), jaw=8., fgR=34., thR=20.)), (1, HB)), False)]
        b0 = dict(hL=L(.86, .20, 1.28), hoL=V(-20, 0, 0), hR=L(-.44, -.60, 1.30), ch=V(4, -6, 36), sp=V(2, -3, 14), hip=V(0, -3, 16), hd=V(-2, 0, -36), nk=V(0, 0, -14), loc=V(.05, .05, -.14), jaw=11., fgL=30., clL=V(4, -10))
        C += [('windup2', 18, keyed(B, (0, HB), (.84, b0), (1, b0)), False),
              ('attack2', 30, keyed(B, (0, b0), (.13, dict(hL=L(.84, -.52, 1.16), ch=V(12, 0, 12), sp=V(6, 0, 4))), (.26, dict(hL=L(.10, -1.02, 1.22), ch=V(18, 4, -22), sp=V(10, 3, -10), hip=V(6, 2, -10), hd=V(-20, 0, 16), nk=V(-10, 0, 8), loc=V(-.04, -.13, -.16), jaw=20., clL=V(4, 14), hR=L(-.68, .16, 1.24), hoL=V(4, 0, 0))), (.42, dict(hL=L(-.50, -.56, 1.50), ch=V(14, 6, -44), sp=V(8, 4, -18), hip=V(5, 3, -14), hd=V(-14, 0, 32), nk=V(-8, 0, 14), hoL=V(20, 0, 0))), (.56, dict(hL=L(-.50, -.50, 1.50), ch=V(12, 6, -44), jaw=8., loc=V(-.04, -.10, -.14))), (1, HB)), False)]
        lift = dict(hR=L(-.50, .34, 2.34), wR=1., hoR=V(-30, 0, 0), hL=L(.42, -.80, 1.66), ch=V(-14, 6, -32), sp=V(-6, 3, -12), hip=V(0, 3, -14), hd=V(10, 0, 32), nk=V(0, 0, 12), loc=V(-.05, .10, -.05), jaw=8., fgR=44., thR=30., clR=V(20, -8), epR=V(1, .4, 0))
        C += [('windup3', 44, keyed(B, (0, HB), (.30, dict(hR=L(-.30, -.52, .30), wR=0., loc=V(0, .02, -.34), hip=V(26, 0, 0), sp=V(22, 0, -6), ch=V(22, 0, -8), hd=V(-40, 0, 6), nk=V(-14, 0, 4), fgR=14., thR=6., hL=L(.44, -.30, .90))), (.40, dict(hR=L(-.30, -.52, .28), wR=0., loc=V(0, .02, -.35), hip=V(26, 0, 0), sp=V(22, 0, -6), ch=V(22, 0, -8), fgR=44., thR=30.)), (.88, lift), (1, lift)), False),
              ('attack3', 32, keyed(B, (0, lift), (.13, dict(hR=L(-.52, -.30, 2.42), ch=V(4, 0, -6), sp=V(2, 0, -2))), (.22, dict(hR=L(-.34, -.86, 1.98), ch=V(20, -4, 22), sp=V(12, -2, 8), hip=V(6, -2, 10), hd=V(-22, 0, -16), nk=V(-8, 0, -6), loc=V(.04, -.14, -.12), jaw=20., clR=V(4, 16), hL=L(.70, .10, 1.30), fgR=10., thR=4.)), (.42, dict(hR=L(.16, -.86, 1.06), ch=V(26, -6, 36), sp=V(14, -4, 14), hd=V(-26, 0, -24), hoR=V(16, 0, 0))), (.58, dict(hR=L(.20, -.80, 1.02), jaw=6.)), (1, HB)), False)]
    if KIND == 'thurs':
        g = dict(wR=0.); w = V(*B['hR'])
        a0 = dict(hR=L(-1.22, .10, 1.42), wR=1., hwR=V(-142, 0, 112), ch=V(-2, 5, -32), sp=V(0, 3, -12), hip=V(0, 3, -14), hd=V(4, 0, 32), nk=V(0, 0, 12), loc=V(-.09, .05, -.05), jaw=14., hL=L(.62, -.56, 1.16), clR=V(8, -10), belly=-4.)
        C += [('windup', 36, keyed(B, (0, HB), (.30, dict(hR=L(-.86, -.40, 1.06), hwR=V(-108, 0, 20), wR=.5, ch=V(2, 0, 6))), (.88, a0), (1, a0)), False),
              ('attack', 46, keyed(B, (0, a0), (.13, dict(hR=L(-1.14, -.42, 1.10), hwR=V(-140, 0, 62), ch=V(8, 2, -14), sp=V(4, 0, -5), hip=V(2, 0, -4), loc=V(-.03, -.03, -.08))), (.27, dict(hR=L(-.52, -.94, .96), hwR=V(-140, 0, 0), ch=V(15, -3, 18), sp=V(8, -3, 9), hip=V(3, -2, 9), hd=V(-14, 0, -12), nk=V(-6, 0, -6), loc=V(.05, -.10, -.11), jaw=24., clR=V(0, 12), hL=L(.86, .12, 1.12), belly=8.)), (.42, dict(hR=L(.20, -.88, 1.06), hwR=V(-142, 0, -62), ch=V(13, -6, 40), sp=V(7, -4, 18), hip=V(3, -3, 14), hd=V(-10, 0, -28), nk=V(-6, 0, -12), loc=V(.08, -.10, -.10))), (.58, dict(hR=L(.26, -.82, 1.10), wR=1., hwR=V(-144, 0, -72), ch=V(12, -6, 42), jaw=8., belly=-3., hL=L(.90, .14, 1.10))), (.82, dict(hR=L(-.60, -.62, 1.16), hwR=V(-110, 0, -10), wR=.4)), (1, HB)), False)]
        u0 = dict(fL=L(.36, -.44, .46), fpL=-14., kpL=V(.5, -1, .4), loc=V(-.17, .05, -.02), hip=V(-7, 8, -4), sp=V(4, -5, 0), ch=V(2, -5, 6), hd=V(8, 0, -4), jaw=16., hL=L(.98, -.16, 1.20), hR=w + L(-.10, -.10, .02), belly=-5.)
        d0 = dict(fL=L(.38, -.36, .06), fpL=0., loc=V(.05, -.10, -.16), hip=V(9, -5, 0), sp=V(8, 3, 0), ch=V(12, 3, 0), hd=V(-22, 0, 0), jaw=22., hL=L(.92, -.30, .96), belly=12.)
        C += [('windup2', 34, keyed(B, (0, HB), (.22, dict(loc=V(-.10, 0, -.03), fL=V(*B['fL']) + L(0, 0, .02), fpL=14.)), (.84, u0), (1, u0)), False),
              ('attack2', 46, keyed(B, (0, u0), (.17, d0), (.22, dict(loc=V(.05, -.09, -.12), belly=-6.)), (.50, dict(d0, belly=0., jaw=8.)), (.68, dict(fL=V(*B['fL']) + L(0, -.10, .10), fpL=6., loc=V(-.06, -.03, -.05))), (.84, dict(fL=V(*B['fL']), fpL=0.)), (1, HB)), False)]
    if KIND in ('brute', 'jutul', 'thurs'):
        C += [('hit', 14, keyed(B, (0, HB), (.28, dict(ch=V(-9, 4, 13), sp=V(-4, 0, 5), hd=V(-12, 8, 12), loc=V(.02, .06, -.03), jaw=22., belly=7., clL=V(9, 0), clR=V(9, 0))), (1, HB)), False)]
        z = J['wr'][2]; end = dict(loc=V(.0, .04, -.27 if KIND != 'jutul' else -.44), hip=V(16, 0, 0), sp=V(20, 0, 4), ch=V(22, 3, 4), nk=V(6, 0, 0), hd=V(12, 8, -10), jaw=5., hL=L(.62, -.52, .26), hR=L(-.56, -.60, .28), wL=0., wR=0., epL=V(1, .3, 0), epR=V(1, .3, 0), fgL=34., fgR=34., hoL=V(-20, 0, 0), hoR=V(-20, 0, 0), kpL=V(.8, -1, 0), kpR=V(.8, -1, 0), belly=6.)
        if big: end.update(hR=L(-.92, -.50, 1.05), hwR=V(-88, 0, 0), hkR=1., fgR=66., hoR=V(0, 0, 0))
        C += [('death', 60, keyed(B, (0, HB), (.16, dict(ch=V(-14, 5, 12), sp=V(-6, 0, 4), hd=V(-22, 12, 10), loc=V(.03, .08, -.03), jaw=32., **({} if big else dict(hR=L(-.90, -.44, 1.30))), hL=L(.94, -.30, 1.30), wL=1., wR=B['wR'])), (.42, dict(loc=V(-.04, .02, -.14), ch=V(6, -4, 0), sp=V(6, 0, 0), jaw=20.)), (.66, end), (.72, dict(loc=end['loc'] + V(0, 0, .02))), (.80, end), (1, end)), False)]
    if KIND == 'crawler':
        for d in 'LR': B.update({'w' + d: 0., 'hk' + d: 1., 'fg' + d: 4., 'th' + d: 0., 'ep' + d: V(.7, .8, .1), 'kp' + d: V(.45, -1, .1)})
        def paw(d, u, S, b, H, y=0.):
            w = mirx(wr, 1 if d == 'L' else -1); u %= 1
            if u < b: v = u / b; return {'h' + d: V(w[0], w[1] + y - S / 2 + S * v, w[2] + .03 * sm01(.75, 1, v)), 'hw' + d: V(34 * sm01(.72, 1, v), 0, 0)}
            v = (u - b) / (1 - b); e = .5 - .5 * math.cos(math.pi * v); return {'h' + d: V(w[0], w[1] + y + S / 2 - S * e, w[2] + .03 * (1 - v) + H * math.sin(math.pi * v)), 'hw' + d: V(lerp(34, 0, sm01(.35, 1, v)) + 26 * math.sin(math.pi * v), 0, 0), 'fg' + d: 4 + 30 * math.sin(math.pi * v)}
        def walk(t):
            D = dict(B); S, b = .46, .66; D.update(T.step('L', t, S, b, .11, 0, 24, 6, 8)); D.update(T.step('R', t + .5, S, b, .11, 0, 24, 6, 8)); D.update(paw('L', t + .75, S, b, .11)); D.update(paw('R', t + .25, S, b, .11)); a = cs(t); c = sn(t); D['loc'] = V(.015 * sn(t), 0, -.03 - .012 * cs(t, 2)); D['hip'] = V(0, -4 * c, -5 * a); D['sp'] = V(1.5 * cs(t, 2, .1), 2 * c, 4 * a); D['ch'] = V(0, 4 * sn(t, 1, .25), 5 * sn(t, 1, .3)); D['nk'] = V(3 * cs(t, 2, .2), 0, -4 * a); D['hd'] = V(3 * cs(t, 2, .05), 0, -3 * a); D['clL'] = V(5 * cs(t, 1, .6), 0); D['clR'] = V(5 * cs(t, 1, .1), 0); D['tail'] = V(4 * cs(t, 2), 0, 12 * sn(t)); D['tail2'] = V(0, 0, 18 * sn(t, 1, -.12)); return D
        def run(t):
            D = dict(B); S, b = .74, .36; y = .04; D.update(T.step('L', t, S, b, .16, -.04, 34, 4, 6, y)); D.update(T.step('R', t + .10, S, b, .16, -.04, 34, 4, 6, y)); D.update(paw('L', t + .52, S, b, .18, -.10)); D.update(paw('R', t + .62, S, b, .18, -.10)); D['loc'] = V(0, .02 * sn(t), .0 + .055 * cs(t, 1, -.86)); fl = cs(t, 1, .02); D['hip'] = V(9 * fl, 0, 0); D['sp'] = V(-13 * fl, 0, 0); D['ch'] = V(-7 * cs(t, 1, .12), 0, 0); D['nk'] = V(8 * cs(t, 1, .16), 0, 0); D['hd'] = V(5 * cs(t, 1, .2), 0, 0); D['jaw'] = 16.; D['tail'] = V(-14 + 12 * sn(t), 0, 4); D['tail2'] = V(-8 + 16 * sn(t, 1, -.15), 0, 0); return D
        def idle(t): D = breathing(T, B, 1.3, .01, 14)(t); D['jaw'] = 5 + 3 * sn(t, 4); return D
        C += [('idle', 80, idle, True), ('walk', 30, walk, True), ('run', 17, run, True)]; pace(T, 'walk', .46, .66, 30); pace(T, 'run', .74, .36, 17)
        w = V(*wr); HB = {k: B[k] for k in ('loc', 'hip', 'sp', 'ch', 'nk', 'hd', 'jaw', 'hL', 'hR', 'hwL', 'hwR', 'fgL', 'fgR', 'fL', 'fR', 'fpL', 'fpR', 'clL', 'clR', 'epL', 'epR', 'tail', 'tail2')}
        a0 = dict(loc=V(0, .20, -.22), hip=V(-4, 0, 0), sp=V(8, 0, 0), ch=V(4, 0, 0), nk=V(-10, 0, 0), hd=V(-6, 0, 0), jaw=20., tail=V(-34, 0, 0), tail2=V(-16, 0, 0), clL=V(16, 0), clR=V(16, 0))
        C += [('windup', 18, keyed(B, (0, HB), (.8, a0), (1, dict(a0, jaw=26.))), False),
              ('attack', 28, keyed(B, (0, dict(a0, jaw=26.)), (.16, dict(loc=V(0, -.18, .04), hip=V(-10, 0, 0), sp=V(-4, 0, 0), ch=V(-8, 0, 0), nk=V(-14, 0, 0), hd=V(-16, 0, 0), jaw=46., hL=w + L(0, -.16, .20), hR=mir(w) + L(0, -.16, .20), hwL=V(40, 0, 0), hwR=V(40, 0, 0), fpL=30., fpR=30.)), (.28, dict(loc=V(0, -.34, -.04), hip=V(-2, 0, 0), sp=V(4, 0, 0), ch=V(6, 0, 0), nk=V(6, 0, 0), hd=V(8, 0, 0), jaw=0., hL=w + L(.02, -.34, 0), hR=mir(w) + L(-.02, -.34, 0), hwL=V(0, 0, 0), hwR=V(0, 0, 0), fpL=36., fpR=36., tail=V(10, 0, 0))), (.38, dict(hd=V(4, 14, 14), nk=V(4, 0, 6), jaw=2.)), (.48, dict(hd=V(4, -14, -14), nk=V(4, 0, -6))), (.62, dict(loc=V(0, -.26, -.06), hd=V(0, 0, 0), nk=V(0, 0, 0), jaw=6., fL=V(*B['fL']) + L(0, -.02, .0), fpL=24., fpR=24., hL=w + L(.02, -.30, 0), hR=mir(w) + L(-.02, -.30, 0))), (1, HB)), False)]
        b0 = dict(loc=V(.10, .16, .04), hip=V(-16, 5, -6), sp=V(-10, 5, -8), ch=V(-8, 8, -18), nk=V(12, 0, 14), hd=V(10, 0, 14), jaw=22., hR=L(-.66, -.36, 1.22), hwR=V(-60, 0, 0), fgR=20., clR=V(24, -10), hL=w + L(-.06, -.04, 0))
        C += [('windup2', 20, keyed(B, (0, HB), (.8, b0), (1, b0)), False),
              ('attack2', 30, keyed(B, (0, b0), (.13, dict(hR=L(-.60, -.86, .98), hwR=V(-34, 0, 0), ch=V(-2, 2, 0), loc=V(.04, .0, .0))), (.26, dict(hR=L(-.02, -1.02, .48), hwR=V(0, 0, 30), ch=V(8, -6, 20), sp=V(4, -4, 10), hip=V(0, -2, 6), nk=V(-4, 0, -12), hd=V(-6, 0, -12), loc=V(-.02, -.14, -.08), jaw=26., clR=V(0, 14))), (.40, dict(hR=L(.24, -.80, .20), hwR=V(0, 0, 50), ch=V(8, -6, 26), jaw=10., fgR=8.)), (.56, dict(hR=L(.20, -.74, .18), loc=V(-.02, -.12, -.10))), (.78, dict(hR=L(-.26, -.60, .30), hwR=V(20, 0, 10))), (1, HB)), False),
              ('hit', 14, keyed(B, (0, HB), (.28, dict(ch=V(-6, 8, 10), sp=V(-4, 4, 5), hd=V(-14, 12, 12), loc=V(.03, .08, -.05), jaw=30.)), (1, HB)), False)]
        end = dict(loc=V(0, .02, -.46), hip=V(-2, 3, 0), sp=V(3, 2, 6), ch=V(5, -3, 6), nk=V(14, 0, 6), hd=V(8, 14, 10), jaw=4., hL=w + L(.10, -.10, -.02), hR=mir(w) + L(-.06, .02, -.02), hwL=V(0, 0, 0), hwR=V(0, 0, 0), epL=V(1, .8, .5), epR=V(1, .8, .5), kpL=V(1.2, -1, .4), kpR=V(1.2, -1, .4), tail=V(24, 0, 16), tail2=V(20, 0, 24))
        C += [('death', 50, keyed(B, (0, HB), (.18, dict(loc=V(.02, .10, .06), hip=V(-12, 0, 0), ch=V(-10, 6, 8), nk=V(-14, 0, 0), hd=V(-26, 10, 8), jaw=44.)), (.55, end), (.62, dict(loc=V(0, .02, -.43))), (.70, end), (1, end)), False)]
    return C
