"""blender -b --factory-startup -P tools/sculpt/cliffs.py -- data/cliffs : the mountain's bones, where the ground is too steep for turf: courses of split
granite stepping back up the slope, a ledge on every course with moss lying on it. They face -y and lean back; the page turns them down the slope"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stones; from stones import *
def cliff(seed, wide, courses, tall, lean):
    def f_(f):
        X, Y, Z = f.grid()[1:]; f.d[...] = f.far; R = np.random.RandomState(seed); z = -1.0; y = -.62 * lean * courses * tall * .5
        for c in range(courses):
            h = tall * R.uniform(.75, 1.25) * (1.5 if c == 0 else 1); w = wide * (1 - .16 * c) * R.uniform(.88, 1.0); x = -w / 2 + R.uniform(-.15, .15)
            while x < w / 2 - .25:
                b = min(R.uniform(.7, 2.1), w / 2 - x + .1); hh = h * R.uniform(.70, 1.45); yy = y + R.uniform(-.34, .30); M = rot(R.uniform(-.22, .06), R.uniform(-.17, .17), R.uniform(-.34, .34)); o = V(x + b / 2, yy + .95, z + hh / 2); p = [(X - o[0]) * M[0, a] + (Y - o[1]) * M[1, a] + (Z - o[2]) * M[2, a] for a in range(3)]
                d = smax(smax(np.abs(p[0]) - b * .52, np.abs(p[1]) - .95, .05), np.abs(p[2]) - hh / 2, .05)
                for k in range(6): n = unit([R.uniform(-1.3, 1.3), -R.uniform(.3, 1.2), R.uniform(-.6, 1.1)]); d = smax(d, n[0] * p[0] + n[1] * p[1] + n[2] * p[2] - (abs(n[0]) * b * .5 + abs(n[1]) * .95 + abs(n[2]) * hh * .5) * R.uniform(.62, .90), .04)
                f.d = np.minimum(f.d, d).astype(F); x += b * .98
            z += h; y += lean * h * R.uniform(.7, 1.35)
    return f_
O = Out(sys.argv[sys.argv.index('--') + 1])
for i, (w, c, t, l) in enumerate([(4.6, 4, .62, .85), (3.6, 3, .80, .70), (5.2, 3, .55, 1.15)]): O.add('cliff_%d' % (i + 1), *rock('', 601 + i, (w / 2, 1.75, 1.75), c=(0, .25, .55), vox=.036, planes=0, rough=.022, strata=.007, moss=.85, lichen=3, fis=4, far=4.2, extra=cliff(601 + i, w, c, t, l)))
O.save()
