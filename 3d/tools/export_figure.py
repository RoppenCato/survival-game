"""A figure of the studio's with its skeleton and clips, as one GLB for the 3D island (2026-12-26).
  blender -b --factory-startup -P 3d/tools/export_figure.py -- <file.blend> <out.glb> <clips a,b,c> <pieces: name prefixes, comma; '' for every shown mesh> [tint material=#hex,...] [prop name=prefix+prefix ...]
Every piece of one figure is laid in one skinned mesh with its colours on the corners (one draw a figure), the painted face kept as a
picture on the front of the head; each prop (an axe) is a skinned mesh of its own, so the page can show and hide it."""
import bpy, sys, os
from mathutils import Matrix
argv = sys.argv[sys.argv.index('--') + 1:]
BLEND, OUT, CLIPS, WEAR = argv[0], os.path.abspath(argv[1]), argv[2].split(','), [p for p in argv[3].split(',') if p]
TINT = dict(kv.split('=') for kv in argv[4].split(',') if kv) if len(argv) > 4 else {}
PROPS = dict(kv.split('=') for kv in argv[5].split(',') if kv) if len(argv) > 5 else {}
bpy.ops.wm.open_mainfile(filepath=BLEND)
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); sc = bpy.context.scene
BODY = [o for o in bpy.data.objects if o.type == 'MESH' and not o.hide_render and not o.name.startswith(('cudgel', 'bow', 'arrow', 'quiver'))]
def starts(o, ps): return any(o.name == p or o.name.startswith(p + '_') or o.name.startswith(p + '.') for p in ps)
allm = [o for o in bpy.data.objects if o.type == 'MESH']
body = BODY + [o for o in allm if starts(o, WEAR) and o not in BODY]
if WEAR and any(w.startswith('shortsRag') for w in WEAR): body = [o for o in body if not o.name.startswith(('breeches', 'chest_line'))]
arm.data.pose_position = 'REST'; bpy.context.view_layer.update()
def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def rgb(h): h = h.lstrip('#'); return tuple(lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))
def hexof(m):
    if m is None: return '#888888'
    return TINT.get(m.name.split('.')[0], m.get('hex', '#888888'))
plain = bpy.data.materials.new('figure'); plain.use_nodes = True
facem = None
def face_mat(skin):
    img = bpy.data.images.get('face_dot_neutral') or next((i for i in bpy.data.images if i.name.startswith('face_') and i.name.endswith('neutral')), None)
    if img is None: return None
    n = img.size[0] * img.size[1]; px = list(img.pixels[:]); s = [int(skin.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    for i in range(n):
        a = px[i * 4 + 3]
        for k in range(3): px[i * 4 + k] = px[i * 4 + k] * a + s[k] * (1 - a)
        px[i * 4 + 3] = 1.0
    im = bpy.data.images.new('face', img.size[0], img.size[1]); im.pixels = px; im.update(); im.pack()
    m = bpy.data.materials.new('face3d'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; nt.links.new(t.outputs['Color'], b.inputs['Base Color']); return m
AM = arm.matrix_world
def build(name, objs):
    global facem
    V, F, S, COL, MI, UV, W = [], [], [], [], [], [], []
    inv = AM.inverted()
    dg = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        for md in o.modifiers:                      # the skeleton off, the rest of the modifiers (a thickness, a smoothing) kept
            if md.type == 'ARMATURE': md.show_viewport = False
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        ev = o.evaluated_get(dg); me = ev.to_mesh(); b = len(V); mw = inv @ o.matrix_world; flip = mw.determinant() < 0
        names = {g.index: g.name for g in o.vertex_groups}
        for v in me.vertices:
            V.append(tuple(mw @ v.co))
            if o.parent_type == 'BONE' or not o.vertex_groups: W.append([(o.parent_bone or arm.data.bones[0].name, 1.0)])
            else: W.append([(names[g.group], g.weight) for g in v.groups if g.weight > 0.001 and g.group in names])
        fuv = me.uv_layers.get('face'); ffr = me.uv_layers.get('facefront')
        for p in me.polygons:
            vs = [b + i for i in p.vertices]; li = list(p.loop_indices)
            m = me.materials[p.material_index] if len(me.materials) > p.material_index else None
            front = m is not None and m.get('face') and fuv and ffr and all(ffr.data[i].uv[0] < 0.5 for i in li)
            uv = [tuple(fuv.data[i].uv) if front else (0, 0) for i in li]
            if front and facem is None: facem = face_mat(hexof(m)) or False
            if flip: vs, uv = vs[::-1], uv[::-1]
            F.append(vs); UV += uv; S.append(p.use_smooth); MI.append(1 if front and facem else 0); COL += [(1, 1, 1, 1) if front and facem else (*rgb(hexof(m)), 1)] * len(vs)
        ev.to_mesh_clear()
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.materials.append(plain)
    if any(MI): me.materials.append(facem)
    me.polygons.foreach_set('use_smooth', S); me.polygons.foreach_set('material_index', MI)
    ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); ca.data.foreach_set('color', [c for q in COL for c in q]); me.color_attributes.active_color = ca
    if any(MI): u = me.uv_layers.new(name='uv'); u.data.foreach_set('uv', [c for q in UV for c in q])
    me.update(); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.parent = arm
    groups = {}
    for i, ws in enumerate(W):
        for g, w in ws:
            if g not in groups: groups[g] = o.vertex_groups.new(name=g)
            groups[g].add([i], w, 'REPLACE')
    md = o.modifiers.new('arm', 'ARMATURE'); md.object = arm
    print('MESH', name, len(V), 'verts', sum(len(f) - 2 for f in F), 'tris', 'box', [round(x, 2) for x in o.dimensions]); return o
made = [build('body', body)] + [build(k, [o for o in allm if starts(o, v.split('+'))]) for k, v in PROPS.items()]
arm.data.pose_position = 'POSE'
for a in list(bpy.data.actions):
    if a.name not in CLIPS: bpy.data.actions.remove(a)
if arm.animation_data: arm.animation_data.action = None
for o in list(bpy.data.objects):
    if o not in made and o != arm and o != arm.parent: bpy.data.objects.remove(o, do_unlink=True)
for o in bpy.data.objects: o.hide_set(False); o.hide_viewport = False; o.select_set(True)
bpy.context.view_layer.objects.active = arm; sc.render.fps = 30
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS', export_force_sampling=True, export_optimize_animation_size=True,
                          export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_apply=False, export_yup=True, export_skins=True, export_image_format='AUTO', export_def_bones=False)
print('FIGURE', OUT, os.path.getsize(OUT), [a.name for a in bpy.data.actions])
