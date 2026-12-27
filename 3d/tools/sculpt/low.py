# A light copy of every model that has only its full one, for when it stands far off (the houses' pieces above all): the packed models read back,
# welded, thinned to about an eighth and written to data/low.* ; tools/bake.js hangs each on its model. Run after tools/bake.js:
#   blender -b --factory-startup -P tools/sculpt/low.py
import bpy, bmesh, json, struct, os, math
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data'); J = json.load(open(os.path.join(D, 'models.json'))); B = open(os.path.join(D, 'models.bin'), 'rb').read()
LF = os.path.join(D, 'low'); old = json.load(open(LF + '.json')) if os.path.exists(LF + '.json') else {}; oldb = open(LF + '.bin', 'rb').read() if old else b''
out, blob = {}, bytearray()
for k, P in J.items():
    l = P['lods'][0]
    if P.get('low') is None and len(P['lods']) > 1 or l['t'] < 1100 or k.startswith(('kr', 'KR')): continue
    if k in old and old[k]['of'] == l['t']:
        o = dict(old[k]); a = oldb[o['vo']:o['vo'] + o['v'] * 16]; i = oldb[o['io']:o['io'] + o['t'] * 12]; o['vo'] = len(blob); blob += a; o['io'] = len(blob); blob += i; out[k] = o; continue
    q = l['q']; vs = [struct.unpack_from('<4h3bx4B', B, l['vo'] + i * 16) for i in range(l['v'])]
    f = '<%d%s' % (l['t'] * 3, 'H' if l['w'] == 2 else 'I'); ix = struct.unpack_from(f, B, l['io'])
    me = bpy.data.meshes.new(k); me.from_pydata([(v[0] * q, v[1] * q, v[2] * q) for v in vs], [], [ix[i:i + 3] for i in range(0, len(ix), 3)])
    c = me.color_attributes.new('c', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(vs): c.data[i].color = (v[7] / 255, v[8] / 255, v[9] / 255, v[10] / 255)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0006); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(k, me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active = o
    m = o.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, max(260, l['t'] * 0.125) / max(1, len(me.polygons))); e = o.modifiers.new('s', 'EDGE_SPLIT'); e.split_angle = math.radians(38)
    d = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); d.calc_loop_triangles(); ca = d.color_attributes['c'].data; V = bytearray(); n = lambda x: max(-127, min(127, round(x * 127)))
    mx = max([abs(x) for v in d.vertices for x in v.co] + [0.001]); Q = mx / 32700
    for i, v in enumerate(d.vertices):
        x = ca[i].color; V += struct.pack('<4h3bx4B', *(round(a / Q) for a in v.co), 0, *(n(a) for a in v.normal), *(max(0, min(255, round(a * 255))) for a in x))
    T = b''.join(struct.pack('<3I', *t.vertices) for t in d.loop_triangles); out[k] = {'of': l['t'], 'v': len(d.vertices), 't': len(d.loop_triangles), 'q': Q, 'vo': len(blob), 'io': len(blob) + len(V)}; blob += V; blob += T
    o.to_mesh_clear(); bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
json.dump(out, open(LF + '.json', 'w')); open(LF + '.bin', 'wb').write(blob); print('LOW', len(out), len(blob))
