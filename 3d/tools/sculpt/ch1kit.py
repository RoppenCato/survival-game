"""What chapter 1's sets share: tools borrowed from the older scripts without running them, a far model made out of the near one, and
a way to make a few pieces again (ONLY=a,b) while the rest of the set stays as it was."""
import sys, os, ast, json, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import out as OUT, logs as LG
from logs import *
from mathutils.kdtree import KDTree
X_, Y_, Z_ = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
class Bag:
    def __init__(s, d): s.__dict__ = d
def borrow(file, base, names):
    """the named functions and values of another sculpting script, which makes its own set when it is run whole"""
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), file + '.py'), encoding='utf8').read(); G = dict(vars(base)); T = []
    for q in ast.parse(src).body:
        if isinstance(q, ast.FunctionDef) and q.name in names: T.append(q)
        elif isinstance(q, ast.Assign) and all(isinstance(t, ast.Name) and t.id in names or isinstance(t, ast.Tuple) and all(getattr(e, 'id', None) in names for e in t.elts) for t in q.targets): T.append(q)
    exec(compile(ast.Module(T, []), file, 'exec'), G); miss = [n for n in names if n not in G]; assert not miss, miss; return Bag(G)
ONLY = os.environ.get('ONLY')
def want(n): return not ONLY or any(re.fullmatch(q.replace('*', '.*'), n) for q in ONLY.split(','))
def weld(s, q=1e-5):
    k = np.round(s.p / q).astype(np.int64); _, a, i = np.unique(k, axis=0, return_index=True, return_inverse=True); f = i.reshape(-1)[s.f]; f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]; r = Skin(s.p[a], f); r.c, r.w = s.c[a], s.w[a]; return r
def lift(r, s, n=3):
    """the paint of s laid on r, corner by corner from where it lies nearest"""
    t = KDTree(len(s.p)); [t.insert(p, i) for i, p in enumerate(s.p)]; t.balance(); J = np.array([[(q + [q[-1]] * n)[k][1] for k in range(n)] for q in (t.find_n(p, n) for p in r.p)]); r.c, r.w = s.c[J].mean(1), s.w[J].mean(1); return r
def far_of(s, tris): return lift(weld(s).thin(tris), s)
class Set(Out):
    def put(s, name, near, far=None, vox=None, k=0, ground=0.0):
        """near: a skin or a list; far: a skin, or how many faces to thin it to; k: how much soft dark is laid where things meet"""
        near = join(near) if isinstance(near, list) else near
        if k: ao(near, vox, k, ground)
        if near.n is None: near.normals()
        far = far_of(near, far) if isinstance(far, int) else join(far) if isinstance(far, list) else far; s.add(name, *([near] if far is None else [near, far]))
    def save(s):
        if ONLY and os.path.exists(s.stem + '.json'):
            J, B = json.load(open(s.stem + '.json')), open(s.stem + '.bin', 'rb').read()
            for n in J:
                if n in s.o: continue
                for l in J[n]['lods']: a, b = B[l['vo']:l['vo'] + l['v'] * 16], B[l['io']:l['io'] + l['t'] * 12]; l['vo'] = len(s.b); s.b += a; l['io'] = len(s.b); s.b += b
                s.o[n] = J[n]
        s.o = dict(sorted(s.o.items())); Out.save(s)
