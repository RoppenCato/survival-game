"""KEEP=1 blender -b --factory-startup -P tools/sculpt/village_build.py -- data/ch1village [names] : the building pieces chapter 1 adds (2026-12-27):
walls and floors of thick old-pine logs and of planed elm, the pier's piece and its net, a shelf, an elm bench and table. Made in build.py's way:
x from -1 to 1, z up from the foot, the front -y, what runs along ends at the sides with a thinner tongue past them, a floor's top at 0."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from village_kit import *
OLDP, ELM, ELMD, CARV = ['#9a6e46', '#a5774c', '#8d6440', '#ab7f55'], ['#a77b50', '#9a6e46', '#b0855a'], ['#7d5535', '#875d3b'], '#cda06a'
if want('bLogBig_1', 'bLogBig_2'):
    for v in range(2):
        n = 7; g = WT / n; L = []; r = np.random.RandomState(150 + v)
        for i in range(n):
            z = (i + .5) * g; c = [OLDP[r.randint(4)]]; q = log((-1, 0, z), (1, 0, z), .213, .213, c, 5300 + v * 40 + i, 16, 7, .018, end=ENDW, knots=4)
            face_ = np.abs(q.p[:, 1]) > .172          # hewn flat on both sides with the broad axe
            q.p[:, 1] = np.where(face_, np.sign(q.p[:, 1]) * (.176 + .006 * noise(q.p[:, 0] * 5 + i, q.p[:, 2] * 9, v)), q.p[:, 1]); q.normals(); q.c = np.clip(q.c * np.where(face_, 1.10, .96)[:, None], 0, 1); L.append(q)
            for s in (-1, 1): e = 1.27 + r.uniform(-.03, .06); L.append(log((s * .99, 0, z), (s * e, 0, z), .196, .178, c, None, 14, 1, .02, end=ENDW)); L.append(ball((s * e, 0, z), (.012, .055, .055), 3, hx('#7f5532'), 9, 6, .1, 0))
            for s in (-1, 1): L += [strip([(x0, s * .181, z + dz), (x0 + ln * .5, s * .183, z + dz + r.uniform(-.004, .004)), (x0 + ln, s * .181, z + dz)], [.0008, .0035, .0008], [.002] * 3, (0, s, 0), '#4e3523', 6) for x0, ln, dz in [(r.uniform(-.95, .45), r.uniform(.25, .55), r.uniform(-.07, .07)) for _ in range(2)]]          # the cracks of old wood
            if i: L += [mossline((-1.0, s * .118, i * g), (1.0, s * .118, i * g), .045, i * 3 + s) for s in (-1, 1)]
        if v == 1: L += [peg((x, s * .176, z), (0, s, 0), .024, .016, '#caa06c') for s in (-1, 1) for x, z in ((-.62, .60), (-.62, 1.40), (-.62, 2.2), (.62, 1.0), (.62, 1.8), (.62, 2.6))]
        add('bLogBig_%d' % (v + 1), L, .035)
if want('bFloorBig_1'):
    L = []; r = np.random.RandomState(7); n = 7; g = 2 / n
    for i in range(n):
        y = -1 + (i + .5) * g; q = log((-1, y, -.052), (1, y, -.052), .153, .153, [OLDP[r.randint(4)]], 5400 + i, 18, 8, .012, end=ENDW, knots=3); top = q.p[:, 2] > -.012; q.p[:, 2] = np.where(top, -.006 + .005 * (noise(q.p[:, 0] * 4 + i, q.p[:, 1] * 14) - .5), q.p[:, 2]); q.p[:, 1] = np.clip(q.p[:, 1], y - g / 2 + .003, y + g / 2 - .003); q.normals(); q.c = np.clip(q.c * np.where(top, 1.16, .80)[:, None], 0, 1); L.append(q)
        L += [strip([(x0, y + dy, -.003), (x0 + ln * .5, y + dy + .006, -.002), (x0 + ln, y + dy, -.003)], [.0008, .0042, .0008], [.002] * 3, Z_, '#4e3523', 6) for x0, ln, dy in [(r.uniform(-.95, .4), r.uniform(.25, .6), r.uniform(-.07, .07)) for _ in range(3)]] + [stud((x, y, -.004), Z_, .020, .006, '#caa06c', 1) for x in (-.82, .82)]
    add('bFloorBig_1', L, .028, ground=None)
if want('bElm_1', 'bElm_2'):
    for v in range(2):
        L = wallframe(WT, c=ELMD, d=.17); kw = dict(rough=.25, ch=.012)
        for z in (1.28, 1.66): L += [timber((-.87, 0, z), (.87, 0, z), .09, .125, c=ELMD, **kw)] + pegs([(-.93, z), (.93, z)], -.085) + pegs([(-.93, z), (.93, z)], .085)
        L += [plank((-.87, 0, 1.47), (.87, 0, 1.47), .30, .070, c=['#6d3a2a' if v == 0 else '#5d4a34'], knots=0)]
        for s in (-1, 1):
            if v == 0: L += knot((-.84, s * .036, 1.47), (.84, s * .036, 1.47), .25, (0, s, 0), CARV, .42, 14)
            else:          # a row of wheels and points
                for k in range(4): x = -.63 + k * .42; at = lambda a, b: V(x + math.cos(a) * b, s * .036, 1.47 + math.sin(a) * b); L += [ribbon([at(a, .105) for a in np.linspace(0, 6.2832, 25)], .024, np.full(25, .011), CARV, (0, s, 0)), stud((x, s * .034, 1.47), (0, s, 0), .024, .014, CARV)] + [ribbon([at(a + .15 * t, .024 + .072 * t) for t in np.linspace(0, 1, 5)], .017, np.full(5, .009), CARV, (0, s, 0)) for a in np.arange(6) * 1.0472]
                for k in range(5): x = -.84 + k * .42; L += [stud((x, s * .034, 1.47 + z), (0, s, 0), .016 if z == 0 else .010, .012, CARV) for z in (-.075, 0, .075)]
        if v == 0: L += upright(-.88, .88, .15, 1.25, 7, 220, .046, .010, c=ELM) + upright(-.88, .88, 1.69, WT - .13, 7, 221, .046, .010, c=ELM); xs = [a for a, b in widths(-.88, .88, 7, 220)][1:]; L += [timber((x, s * .030, .17), (x, s * .030, 1.24), .030, .016, (0, s, 0), ELMD, .005, seg=2, rough=0) for x in xs for s in (-1, 1)]
        else:
            for z0, z1 in ((.17, 1.24), (1.70, WT - .15)): h = (z1 - z0) / 4; L += [plank((-.88, (i % 2 - .5) * .008, z0 + (i + .5) * h), (.88, (i % 2 - .5) * .008, z0 + (i + .5) * h), h + .012, .046, c=ELM) for i in range(4)]
            L += [timber((0, 0, .15), (0, 0, 1.25), .10, .115, c=ELMD, **kw), timber((0, 0, 1.69), (0, 0, WT - .13), .10, .115, c=ELMD, **kw)]
            for sx in (-1, 1): L += brace((sx * .82, 1.74), (sx * .40, 2.60), 0, .085, .105, ELMD)
        add('bElm_%d' % (v + 1), L, .03)
if want('bFloorE_1'):
    L = []; r = np.random.RandomState(4)
    for i in range(6):
        y0 = -1 + i / 3; y = y0 + 1 / 6; cuts = [(-1, .0), (.0, 1)] if i % 2 else [(-1, -.45), (-.45, .5), (.5, 1)]
        for a, b in cuts: L.append(plank((a + .0025, y, -.026), (b - .0025, y, -.026), 1 / 3 - .007, .050, Z_, ELM, 1, 5)); L += [stud((x, y + s * .09, -.003), Z_, .013, .005, '#6b4a2f', 1) for x in ((a + .07, b - .07)) for s in (-1, 1)]
    L += [timber((x, -1, -.115), (x, 1, -.115), .13, .12, Z_, ELMD, seg=5) for x in (-.80, 0, .80)]; add('bFloorE_1', L, .028, ground=None)
def seaworn(s, z0=-.55, z1=-1.05):          # what stands in the water: bleached above, green at the edge of it, dark below
    g = noise(s.p[:, 0] * 14, s.p[:, 1] * 14, s.p[:, 2] * 5); z = s.p[:, 2] + (g - .5) * .30; a, b = ss(z0, z0 - .15, z), ss(z1 + .1, z1 - .25, z); s.c = np.clip(lerp(lerp(s.c, hx('#4c5a34') * (.6 + .7 * g)[:, None], (a * .85)[:, None]), hx('#2f3a30') * (.6 + .7 * g)[:, None], (b * .9)[:, None]), 0, 1); return s
if want('bPier_1'):
    L = []; r = np.random.RandomState(12); WOR = ['#968672', '#a08f79', '#8b7b68', '#9a8d7c']; ws = widths(-1, 1, 9, 312, .22)
    for i, (a, b) in enumerate(ws): y = (a + b) / 2; e0, e1 = r.uniform(-.025, .0), r.uniform(-.025, .0); L.append(plank((-1 - e0 * 0 + .004 - e0, y, -.028 - r.uniform(0, .008)), (1 + e1 - .004, y, -.028 - r.uniform(0, .008)), b - a - .016, .052, Z_, WOR, 1, 5)); L += [stud((x + r.uniform(-.01, .01), y + s * (b - a) * .24, -.004), Z_, .010, .006, '#4b4440', 1) for x in (-.72, .72) for s in (-1, 1)]
    L += [timber((x, -1, -.135), (x, 1, -.135), .15, .16, Z_, ['#7d6b56'], seg=6) for x in (-.72, .72)] + [timber((-.98, 0, -.30), (.98, 0, -.30), .15, .16, Z_, ['#74624e'], seg=6)]
    for s in (-1, 1):
        q = log((s * .74, 0, -2.5), (s * .72, 0, -.235), .115, .125, ['#6f5d4a'], 900 + s, 12, 14, .05, end=ENDW, bend=.02); L.append(q); L += [cord([V(s * .725 + math.cos(a) * .135, math.sin(a) * .135 * (1 if True else 0), -.33 + .020 * k + .004 * math.sin(a * 3)) for a in np.linspace(0, 6.2832, 15)], .012, '#a58f68') for k in range(4)]
        L += [ball((s * .735 + math.cos(a) * .122, math.sin(a) * .122, z), (w, w, w * .8), int(a * 9), hx(c), 6, 4, .2, 0) for a, z, w, c in [(r.uniform(0, 6.28), r.uniform(-1.3, -.85), r.uniform(.012, .022), ['#c9c3b2', '#33363f', '#2c3038'][r.randint(3)]) for _ in range(26)]]
    L += [timber((-.70, .02, -1.35), (.70, .02, -.42), .10, .07, (0, -1, 0), ['#74624e'], seg=5)] + [stud((s * .62, -.02, z), (0, -1, 0), .016, .02, '#3f3a36') for s, z in ((-1, -1.30), (1, -.47))]; s = seaworn(join(L)); add('bPier_1', s, .035, .5, None)
if want('bPierNet'):
    L = []; W, H = .70, 2.15; r = np.random.RandomState(3); nx, nz = 8, 12
    P = np.array([[V(lerp(-W, W, i / (nx - 1)) * (1 - .05 * math.sin(k / (nz - 1) * 3.14)) + r.uniform(-.008, .008), -.045 - .035 * math.sin(i * 1.3 + k * .7) - .03 * (k / (nz - 1)), -.06 - k / (nz - 1) * H - .020 * math.sin(i / (nx - 1) * 3.14 * 3) + r.uniform(-.010, .010)) for i in range(nx)] for k in range(nz)])
    L += [cord([P[k, i] for k in range(nz)], .013 if i in (0, nx - 1) else .0105, '#ab9268', sides=6) for i in range(nx)] + [cord([P[k, i] - V(0, .010, .010 * math.sin(i * 3.14)) for i in range(nx)], .0105 if k < nz - 1 else .014, '#a08860', sides=6) for k in range(nz)] + [ball(P[k, i] - V(0, .006, 0), (.021, .019, .022), k * 9 + i, hx('#94794f'), 6, 4, .1, 0) for k in range(nz) for i in range(nx)]
    L += [log((-W - .10, -.045, -.045), (W + .10, -.045, -.045), .034, .032, ['#7d6b56'], 77, 9, 4, .03, end=ENDW)] + [cord([V(P[0, i][0] + .012 * (k % 2), -.045 + math.cos(a) * .042, -.045 + math.sin(a) * .042) for k, a in enumerate(np.linspace(0, 12.566, 15))], .010, '#ab9268') for i in range(nx)] + [cord([(s * .55, -.045, -.01), (s * .55, -.02, .012), (s * .55, .10, .014), (s * .55, .16, .010)], .014, '#ab9268', sides=6) for s in (-1, 1)] + [stud((s * .55, .15, .012), Z_, .024, .022, '#4a4440') for s in (-1, 1)]
    add('bPierNet', seaworn(join(L), -.95, -1.45), .03, .33, None)
if want('bShelf'):
    import types; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'village_in.py'), encoding='utf8').read(); a = src.index('def crock('); b = src.index("if want('shelf')"); exec(src[a:b])
    L = []
    for i, z in enumerate((1.12, 1.58)): L += [plank((-.80, -.165, z), (.80, -.165, z), .30, .034, Z_, PINE)] + [timber((-.80, -.016, z + .045), (.80, -.016, z + .045), .055, .022, (0, -1, 0), OAK, .005, seg=2, rough=0)] + potrow(-.72, .74, -.165, z + .018, 71 + i * 3)
    for x in (-.58, .58): L += [timber((x, -.020, .92), (x, -.020, 1.72), .070, .034, (0, -1, 0), OAK, .008)] + [q for z in (1.12, 1.58) for q in (timber((x, -.03, z - .040), (x, -.29, z - .040), .050, .045, Z_, OAK, .008, seg=2), timber((x, -.035, z - .20), (x, -.24, z - .055), .042, .045, X_, OAK, .008, seg=2))] + [stud((x, -.036, z), (0, -1, 0), .012, .010, '#c9a878') for z in (.96, 1.35, 1.68)]
    for x, c in ((-.30, '#8a6a48'), (.02, '#4a4a4c'), (.30, '#8a6a48')): L += [stud((x, -.30, 1.095), (0, -1, 0), .008, .03, '#4a4a4c'), log((x, -.325, 1.10), (x, -.325, .86), .008, .010, [c], None, 6, 2, .03)] + ([ball((x, -.33, .83), (.030, .012, .045), 3, hx(c), 9, 6, .04, 0)] if c != '#4a4a4c' else [board((x, -.325, .87), (x, -.325, .74), .03, .006, (0, -1, 0), ['#7f868a'], 3, 1, crack=0)])
    add('bShelf', L, .025, ground=None)
if want('elmBench'):
    L = [plank((-.80, 0, .445), (.80, 0, .445), .34, .046, Z_, ELM, 1, 6)]
    for s in (-1, 1):
        L += [timber((s * .60, 0, 0), (s * .60, 0, .425), .29, .050, (s, 0, 0), ELMD, .010, rough=.3), timber((s * .60 - .07, 0, .035), (s * .60 + .07, 0, .035), .33, .055, Z_, ELMD, .010, seg=2, rough=.3)] + [q for d in (-1, 1) for q in knot((s * .60 + d * .026, 0, .08), (s * .60 + d * .026, 0, .40), .16, (d, 0, 0), CARV, .30, 11)] + [stud((s * .60, y, .467), Z_, .014, .005, '#6b4a2f', 1) for y in (-.08, .08)]
    L += [timber((-.60, 0, .30), (.60, 0, .30), .10, .034, (0, -1, 0), ELMD, .008, rough=.3)] + [timber((-.74, s * .150, .400), (.74, s * .150, .400), .055, .024, (0, s, 0), ELMD, .006, rough=.2) for s in (-1, 1)]; add('elmBench', L, .02)
if want('elmTable'):
    L = [plank((-1.0, y, .738), (1.0, y, .738), .278, .046, Z_, ELM, 1, 6) for y in (-.285, 0, .285)] + [plank((s * 1.02, -.425, .738), (s * 1.02, .425, .738), .09, .050, Z_, ELMD, 0, 4) for s in (-1, 1)]
    for s in (-1, 1): L += [timber((s * .74, y, .06), (s * .74, y * .92, .66), .115, .115, (0, -1, 0), ELMD, .020, rough=.3) for y in (-.27, .27)] + [timber((s * .74, -.40, .055), (s * .74, .40, .055), .13, .10, Z_, ELMD, .020, rough=.3), timber((s * .74, -.38, .665), (s * .74, .38, .665), .11, .10, Z_, ELMD, .016, rough=.3)] + [ball((s * .74, y * 1.0, .06), (.062, .035, .050), 3, hx('#7d5535'), 9, 6, .03, 0) for y in (-.41, .41)] + [timber((s * .74, -.20, .36), (s * .74, .20, .36), .16, .030, (s, 0, 0), ELMD, .008, rough=.3)] + [q for d in (-1, 1) for q in knot((s * .74 + d * .016, -.20, .36), (s * .74 + d * .016, .20, .36), .13, (d, 0, 0), CARV, .20, 11)]
    L += [timber((-.84, 0, .34), (.84, 0, .34), .11, .045, (0, -1, 0), ELMD, .010, rough=.3)] + [timber((s * .805, 0, .27), (s * .805, 0, .43), .030, .040, (0, -1, 0), ELM, .004, seg=2, rough=0) for s in (-1, 1)]
    for s in (-1, 1): L += [timber((-.76, s * .375, .668), (.76, s * .375, .668), .095, .030, (0, s, 0), ELMD, .008, rough=.2)] + knot((-.70, s * .391, .668), (.70, s * .391, .668), .075, (0, s, 0), CARV, .20, 10)
    add('elmTable', L, .025)
O.save()
