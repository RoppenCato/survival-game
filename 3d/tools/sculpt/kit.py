"""The sculpting kit of the 3D island's models (2026-12-26, Robin: the models need massive updates). A shape is a distance field on a
grid: rounded solids laid together with soft seams, cut and pushed, then taken off the grid as one skin (openvdb, which Blender
brings), thinned to a budget, and painted on its corners from where each corner lies. Metres, z up, the front toward -y."""
import bpy, math, numpy as np, openvdb, sys, os, json
from mathutils import Vector, Matrix
F = np.float32
def V(*a): return np.array(a, dtype=np.float64)
def lerp(a, b, t): return a + (b - a) * t
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def rot(rx=0, ry=0, rz=0): return np.array(Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rx, 3, 'X'))
_P = np.random.RandomState(7).permutation(256); _P = np.concatenate([_P, _P, _P]); _G = np.random.RandomState(9).rand(256)
def noise(x, y, z=0.0):
    """smooth noise 0..1 of points"""
    x, y, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float), np.asarray(z, float)); i, j, k = np.floor(x).astype(int), np.floor(y).astype(int), np.floor(z).astype(int); u, v, w = x - i, y - j, z - k
    u, v, w = (t * t * (3 - 2 * t) for t in (u, v, w)); i &= 255; j &= 255; k &= 255
    def h(a, b, c): return _G[_P[_P[_P[(i + a) & 255] + ((j + b) & 255)] + ((k + c) & 255)]]
    return lerp(lerp(lerp(h(0, 0, 0), h(1, 0, 0), u), lerp(h(0, 1, 0), h(1, 1, 0), u), v), lerp(lerp(h(0, 0, 1), h(1, 0, 1), u), lerp(h(0, 1, 1), h(1, 1, 1), u), v), w)
def fbm(x, y, z=0.0, o=3):
    s, a, t = 0.0, 1.0, 0.0
    for q in range(o): s = s + a * noise(np.asarray(x) * 2 ** q + q * 17.3, np.asarray(y) * 2 ** q + q * 9.1, np.asarray(z) * 2 ** q); t += a; a *= 0.5
    return s / t
def smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def d_ell(X, Y, Z, c, r, R=None):
    x, y, z = X - c[0], Y - c[1], Z - c[2]
    if R is not None: x, y, z = (R[0, i] * x + R[1, i] * y + R[2, i] * z for i in range(3))
    k0 = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (z / r[2]) ** 2); k1 = np.sqrt((x / r[0] ** 2) ** 2 + (y / r[1] ** 2) ** 2 + (z / r[2] ** 2) ** 2) + 1e-9; return k0 * (k0 - 1) / k1
def d_cone(X, Y, Z, a, b, ra, rb, flat=None, up=None):
    """a limb from a to b; flat: how thin it is across `up` (1 round)"""
    d = b - a; L2 = float(d @ d) + 1e-12; x, y, z = X - a[0], Y - a[1], Z - a[2]; t = np.clip((x * d[0] + y * d[1] + z * d[2]) / L2, 0, 1); x, y, z = x - d[0] * t, y - d[1] * t, z - d[2] * t
    if flat is not None: u = up - d * (up @ d) / L2; u = u / (np.linalg.norm(u) + 1e-9); q = x * u[0] + y * u[1] + z * u[2]; s = q * (1 / flat - 1); x, y, z = x + u[0] * s, y + u[1] * s, z + u[2] * s; return (np.sqrt(x * x + y * y + z * z) - (ra + (rb - ra) * t)) * (flat if flat < 1 else 1) ** 0.5
    return np.sqrt(x * x + y * y + z * z) - (ra + (rb - ra) * t)
def d_box(X, Y, Z, c, h, R=None, rd=0.0):
    x, y, z = X - c[0], Y - c[1], Z - c[2]
    if R is not None: x, y, z = (R[0, i] * x + R[1, i] * y + R[2, i] * z for i in range(3))
    x, y, z = np.abs(x) - h[0] + rd, np.abs(y) - h[1] + rd, np.abs(z) - h[2] + rd; return np.sqrt(np.maximum(x, 0) ** 2 + np.maximum(y, 0) ** 2 + np.maximum(z, 0) ** 2) + np.minimum(np.maximum(x, np.maximum(y, z)), 0) - rd
class Field:
    def __init__(s, lo, hi, vox): s.lo, s.vox = np.array(lo, float), vox; s.n = np.ceil((np.array(hi, float) - s.lo) / vox).astype(int) + 1; s.far = max(.3, vox * 14); s.d = np.full(s.n, s.far, F); s.ax = [s.lo[i] + np.arange(s.n[i]) * vox for i in range(3)]
    def grid(s, lo=None, hi=None):
        if lo is None: sl = (slice(None),) * 3
        else: sl = tuple(slice(max(0, int((lo[i] - s.lo[i]) / s.vox)), max(0, min(s.n[i], int((hi[i] - s.lo[i]) / s.vox) + 2))) for i in range(3))
        x, y, z = (s.ax[i][sl[i]] for i in range(3)); return sl, x[:, None, None], y[None, :, None], z[None, None, :]
    def put(s, f, lo, hi, k=0.0, cut=False):
        m = k + 9 * s.vox; sl, X, Y, Z = s.grid(np.array(lo) - m, np.array(hi) + m); q = s.d[sl]
        if q.size == 0: return s
        d = f(X, Y, Z).astype(F); s.d[sl] = -smin(-q, d, k) if cut else smin(q, d, k); return s
    def ell(s, c, r, k=0.0, R=None, cut=False): c, r = np.array(c, float), np.array(r, float); m = r.max() if R is not None else r; return s.put(lambda X, Y, Z: d_ell(X, Y, Z, c, r, R), c - m, c + m, k, cut)
    def limb(s, a, b, ra, rb, k=0.0, flat=None, up=(0, 0, 1), cut=False): a, b = np.array(a, float), np.array(b, float); r = max(ra, rb) * (1 if flat is None else max(1, flat)); return s.put(lambda X, Y, Z: d_cone(X, Y, Z, a, b, ra, rb, flat, np.array(up, float)), np.minimum(a, b) - r, np.maximum(a, b) + r, k, cut)
    def chain(s, P, Rr, k=0.0, flat=None, up=(0, 0, 1), cut=False):
        for i in range(len(P) - 1): s.limb(P[i], P[i + 1], Rr[i], Rr[i + 1], k if i == 0 else max(k * 0.6, 0.004), flat, up, cut)
        return s
    def box(s, c, h, R=None, rd=0.0, k=0.0, cut=False): c, h = np.array(c, float), np.array(h, float); m = np.linalg.norm(h); return s.put(lambda X, Y, Z: d_box(X, Y, Z, c, h, R, rd), c - m, c + m, k, cut)
    def push(s, f, lo=None, hi=None):
        """the skin moved out (over nought) or in by f(x, y, z) metres"""
        sl, X, Y, Z = s.grid(lo, hi); s.d[sl] -= np.asarray(f(X, Y, Z), F); return s
    def halve(s, axis, at, side):
        """keeps what lies above `at` on an axis (side 1) or below it (-1); done before thinning, so the cut end keeps its round"""
        sh = [1, 1, 1]; sh[axis] = -1; s.d = np.maximum(s.d, ((at - s.ax[axis]) * side).reshape(sh)).astype(F); return s
    def smooth(s, n=1):
        for _ in range(n):
            for a in range(3): d = s.d; s.d = (np.roll(d, 1, a) + 2 * d + np.roll(d, -1, a)) / 4
        return s
    def at(s, P):
        q = np.clip((P - s.lo) / s.vox, 0, np.array(s.n) - 1.001); i = q.astype(int); f = q - i; o = np.zeros(len(P))
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1): o += s.d[i[:, 0] + a, i[:, 1] + b, i[:, 2] + c] * (f[:, 0] if a else 1 - f[:, 0]) * (f[:, 1] if b else 1 - f[:, 1]) * (f[:, 2] if c else 1 - f[:, 2])
        return o
    def mesh(s, tris, iso=0.0, keep=None):
        g = openvdb.FloatGrid(s.far); g.copyFromArray(np.clip(s.d, -s.far, s.far).astype(F)); p, q = g.convertToQuads(iso); p = p * s.vox + s.lo
        return Skin.of(p, [tuple(f) for f in q]).thin(tris, keep)
class Skin:
    """corners, faces, and what is painted on them"""
    def __init__(s, p, f): s.p, s.f = np.asarray(p, float).reshape(-1, 3), np.asarray(f, int).reshape(-1, 3); s.c = np.full((len(s.p), 3), 0.5); s.w = np.zeros(len(s.p)); s.n = None; s.flat = False
    @staticmethod
    def of(p, faces):
        t = []
        for f in faces:
            for i in range(1, len(f) - 1): t.append((f[0], f[i], f[i + 1]))
        s = Skin(p, t); q = s.p - s.p.mean(0); v = np.einsum('ij,ij->i', q[s.f[:, 0]], np.cross(q[s.f[:, 1]], q[s.f[:, 2]])).sum()
        if v < 0: s.f = s.f[:, ::-1]
        return s
    def thin(s, tris, keep=None):
        if tris and len(s.f) > tris:
            me = bpy.data.meshes.new('t'); me.from_pydata(s.p.tolist(), [], s.f.tolist()); o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o)
            if keep is not None:
                g = o.vertex_groups.new(name='k'); w = np.clip(0.6 + 0.4 * keep(s.p), 0.001, 1)
                for q in np.unique(np.round(w, 1)): g.add(np.nonzero(np.round(w, 1) == q)[0].tolist(), float(max(q, 0.01)), 'REPLACE')
            m = o.modifiers.new('d', 'DECIMATE'); m.ratio = tris / len(s.f); m.use_collapse_triangulate = True
            if keep is not None: m.vertex_group = 'k'; m.invert_vertex_group = True; m.vertex_group_factor = 0.7
            ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); e = ev.to_mesh(); e.calc_loop_triangles(); p = np.zeros(len(e.vertices) * 3); e.vertices.foreach_get('co', p); f = np.zeros(len(e.loop_triangles) * 3, int); e.loop_triangles.foreach_get('vertices', f); ev.to_mesh_clear(); bpy.data.objects.remove(o); r = Skin(p, f); return r
        return s
    def normals(s):
        a, b, c = s.p[s.f[:, 0]], s.p[s.f[:, 1]], s.p[s.f[:, 2]]; n = np.cross(b - a, c - a); o = np.zeros_like(s.p)
        for i in range(3): np.add.at(o, s.f[:, i], n)
        s.n = o / (np.linalg.norm(o, axis=1, keepdims=True) + 1e-12); return s.n
    def relax(s, n=2, k=0.5):
        for _ in range(n):
            o = np.zeros_like(s.p); w = np.zeros(len(s.p))
            for i in range(3):
                for j in ((i + 1) % 3, (i + 2) % 3): np.add.at(o, s.f[:, i], s.p[s.f[:, j]]); np.add.at(w, s.f[:, i], 1)
            s.p += (o / np.maximum(w, 1)[:, None] - s.p) * k
        s.n = None; return s
    def paint(s, col): s.c = np.clip(np.broadcast_to(col, s.p.shape), 0, 1).copy(); return s
    def shade(s, field, reach=0.05, dark=(0.62, 0.55, 0.60), up=0.10):
        """what a painter would lay in by hand: the hollows darker and warmer, the tops a little lighter"""
        if s.n is None: s.normals()
        ao = np.ones(len(s.p))
        for r, q in ((reach * 0.35, 0.45), (reach, 0.55)): ao -= q * np.clip(1 - np.maximum(field.at(s.p + s.n * r), -0.002) / r, 0, 1)
        ao = np.clip(ao, 0, 1)[:, None]; s.c = s.c * (np.array(dark) + (1 - np.array(dark)) * ao) * (1 + up * s.n[:, 2:3]); s.c = np.clip(s.c, 0, 1); return s
    def facet(s): s.p = s.p[s.f].reshape(-1, 3); s.c = s.c[s.f].reshape(-1, 3); s.w = s.w[s.f].reshape(-1); s.f = np.arange(len(s.p)).reshape(-1, 3); s.n = None; return s
    def move(s, M=None, t=(0, 0, 0)): s.p = (s.p if M is None else s.p @ np.asarray(M).T) + np.array(t); s.n = None; return s
def hx(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def join(L):
    L = [q for q in L if q is not None and len(q.p)]; o = Skin(np.concatenate([q.p for q in L]), np.concatenate([q.f + sum(len(r.p) for r in L[:i]) for i, q in enumerate(L)])); o.c = np.concatenate([q.c for q in L]); o.w = np.concatenate([q.w for q in L]); o.n = np.concatenate([q.n if q.n is not None else q.normals() for q in L]); return o
def lock(P, wid, thick, up, seg=8, ridge=0.35, sides=6):
    """one lock of hair, a blade, a strip: along the points P (smoothed), so wide and thick at each, `up` the side it shows"""
    P = np.array(P, float); t = np.linspace(0, 1, len(P)); T = np.linspace(0, 1, seg + 1); Q = np.array([spline(P, u) for u in T]); D = np.gradient(Q, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True) + 1e-9; p, f = [], []
    for i, u in enumerate(T):
        U = np.array(up(Q[i]) if callable(up) else up, float); U = U - D[i] * (U @ D[i]); U /= np.linalg.norm(U) + 1e-9; S = np.cross(D[i], U); w = np.interp(u, np.linspace(0, 1, len(wid)), wid); h = np.interp(u, np.linspace(0, 1, len(thick)), thick)
        for k in range(sides): a = k / sides * 2 * math.pi; ca, sa = math.cos(a), math.sin(a); p.append(Q[i] + S * w * ca + U * h * (sa + (ridge * (1 - abs(ca)) if sa > 0 else 0)))
    for i in range(seg):
        for k in range(sides): a, b = i * sides + k, i * sides + (k + 1) % sides; f.append((a, b, b + sides, a + sides))
    f.append(tuple(range(sides))[::-1]); f.append(tuple(range(seg * sides, seg * sides + sides))); return Skin.of(np.array(p), f)
def spline(P, u):
    n = len(P) - 1; x = min(max(u, 0), 1) * n; i = min(int(x), n - 1); t = x - i; a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n)]; return 0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
def to_object(s, name):
    if s.n is None: s.normals()
    me = bpy.data.meshes.new(name); me.from_pydata(s.p.tolist(), [], s.f.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(s.f)); lin = np.where(s.c <= 0.04045, s.c / 12.92, ((np.clip(s.c, 0, 1) + 0.055) / 1.055) ** 2.4); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([lin, np.ones((len(lin), 1))], 1).ravel()); me.color_attributes.active_color = a; me.normals_split_custom_set_from_vertices(s.n.tolist()); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); m = bpy.data.materials.get('paint') or bpy.data.materials.new('paint'); me.materials.append(m); return o
