"""The studio's set pieces as real meshes for the 3D island (2026-12-26). Each sprite of the game's trees, rocks and things was
rendered from a mesh its builder script makes; this runs the builder with the render step swapped for an export, so the 3D world
stands on the very same models.
  blender -b --factory-startup -P 3d/tools/export_props.py -- <builder.py> <out stem> <tris near> <tris far, 0 for none> [builder args...]
Writes <out stem>.bin and <out stem>.json: per piece its levels of detail, 16 bytes a vertex (int16 x y z pad, int8 normal and pad,
uint8 r g b sway), uint32 triangles. Metres, z up, as Blender has them (the page turns them y up)."""
import bpy, sys, os, json, struct, re
argv = sys.argv[sys.argv.index('--') + 1:]
SRC, STEM, NEAR, FAR = os.path.abspath(argv[0]), os.path.abspath(argv[1]), int(argv[2]), int(argv[3])
TMP = STEM + '_tmp'; os.makedirs(TMP, exist_ok=True)
SWAY = re.compile(r'(needle|leaf|grass|blade|frond|heather|flower|petal|reed|stalk|herb|juniper|berry)', re.I)
out, blob = {}, bytearray()

def srgb8(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def joined(sc):
    dg = bpy.context.evaluated_depsgraph_get(); V, F, M, S, mats = [], [], [], [], []
    for o in list(sc.objects):
        if o.hide_render or o.type not in ('MESH', 'CURVE', 'SURFACE', 'FONT', 'META'): continue
        ev = o.evaluated_get(dg)
        try: me = ev.to_mesh()
        except RuntimeError: continue
        if me is None: continue
        mw = o.matrix_world; b = len(V); flip = mw.determinant() < 0
        V += [tuple(mw @ v.co) for v in me.vertices]
        for p in me.polygons:
            vs = [b + i for i in p.vertices]; F.append(vs[::-1] if flip else vs); S.append(p.use_smooth)
            m = me.materials[p.material_index] if len(me.materials) > p.material_index else None
            if m is None and len(o.material_slots): m = o.material_slots[0].material
            key = (m.name if m else 'none', (m['hex'] if m and 'hex' in m else '#888888'))
            if key not in mats: mats.append(key)
            M.append(mats.index(key))
        ev.to_mesh_clear()
    me = bpy.data.meshes.new('joined'); me.from_pydata(V, [], F); me.polygons.foreach_set('material_index', M); me.polygons.foreach_set('use_smooth', S)
    for _ in mats: me.materials.append(bpy.data.materials.new('x'))
    me.update(); o = bpy.data.objects.new('joined', me); sc.collection.objects.link(o); return o, mats
def write(o, mats, target):
    tris = sum(len(p.vertices) - 2 for p in o.data.polygons)
    md = None
    if tris > target: md = o.modifiers.new('d', 'DECIMATE'); md.ratio = target / tris
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); ev = o.evaluated_get(dg); me = ev.to_mesh(); me.calc_loop_triangles()
    P = [v.co for v in me.vertices]; mx = max(max(abs(c) for c in p) for p in P) or 1.0; q = 32000 / mx
    seen, verts, idx = {}, bytearray(), []
    cn = me.corner_normals
    for t in me.loop_triangles:
        name, hx = mats[t.material_index]; r, g, b = srgb8(hx); s = 255 if SWAY.search(name) else 0
        for vi, li in zip(t.vertices, t.loops):
            n = cn[li].vector; p = P[vi]; rec = struct.pack('<hhhhbbbbBBBB', int(p.x * q), int(p.y * q), int(p.z * q), 0, int(n.x * 127), int(n.y * 127), int(n.z * 127), 0, r, g, b, s)
            i = seen.get(rec)
            if i is None: i = seen[rec] = len(seen); verts.extend(rec)
            idx.append(i)
    d = {'v': len(seen), 't': len(idx) // 3, 'vo': len(blob), 'q': 1 / q}; blob.extend(verts); d['io'] = len(blob); blob.extend(struct.pack('<%dI' % len(idx), *idx))
    ev.to_mesh_clear()
    if md: o.modifiers.remove(md)
    return d
def export(sc):
    name = os.path.splitext(os.path.basename(sc.render.filepath))[0]; o, mats = joined(sc)
    zs = [v.co for v in o.data.vertices]
    box = [[round(min(p[i] for p in zs), 3) for i in range(3)], [round(max(p[i] for p in zs), 3) for i in range(3)]]
    full = sum(len(p.vertices) - 2 for p in o.data.polygons)
    lods = [write(o, mats, NEAR)] + ([write(o, mats, FAR)] if FAR else [])
    out[name] = {'box': box, 'lods': lods}; bpy.data.objects.remove(o, do_unlink=True)
    nm = [m[0] for m in mats]; print('EXPORT', name, 'full', full, 'near', lods[0]['t'], 'far', lods[-1]['t'], 'box', box, nm, flush=True)
    if 'fires_build' in SRC: raise RuntimeError('the base is all that is wanted')
code = open(SRC, encoding='utf-8').read()
n = code.count('bpy.ops.render.render(write_still=True)'); assert n, 'no render step in ' + SRC
code = code.replace('bpy.ops.render.render(write_still=True)', '__export(sc)')
sys.argv = ['blender', '--'] + (argv[4:5] + [TMP] if 'fires_build' in SRC else [TMP] + argv[4:])   # the fires' script takes its names first
sys.path.insert(0, os.path.dirname(SRC)); sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'art', 'build'))
try: exec(compile(code, SRC, 'exec'), {'__name__': '__main__', '__file__': SRC, '__export': export})
except Exception as e: print('STOPPED', repr(e)[:200])
open(STEM + '.bin', 'wb').write(blob); json.dump(out, open(STEM + '.json', 'w'))
import shutil; shutil.rmtree(TMP, ignore_errors=True)
print('DONE', STEM, len(blob))
