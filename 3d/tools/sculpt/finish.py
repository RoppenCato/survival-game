def finish(arm, objs, clips, out, old, more=None):
    """the old clips on the new lengths: turns as they are, the hips' travel in the new measure, the feet set back on the ground, frame by frame"""
    sc = bpy.context.scene; ratio = float(J['hip'][2] / .723); bpy.context.view_layer.objects.active = arm
    for a in list(bpy.data.actions):
        if a.name not in clips: bpy.data.actions.remove(a)
    for a in list(bpy.data.actions):
        if a.name not in clips or a.name.endswith('.001'): continue
        f0, f1 = (int(round(v)) for v in a.frame_range); L = LOW[a.name]
        fc, bag = fcurves(a)
        for c in fc:
            if c.data_path.endswith('location') and 'Hips' in c.data_path:
                for k in c.keyframe_points: k.co.y *= ratio; k.handle_left.y *= ratio; k.handle_right.y *= ratio
            elif c.data_path.endswith('location') or 'mixamorig' not in c.data_path: bag.fcurves.remove(c)
        play(arm, a); H = arm.pose.bones['mixamorig:Hips']; D = []; up = (arm.matrix_world.to_3x3() @ arm.data.bones['mixamorig:Hips'].matrix_local.to_3x3()).inverted() @ Vector((0, 0, 1)); mn = min(L)
        for i, f in enumerate(range(f0, f1 + 1)): sc.frame_set(f); D.append((L[i] - mn) * ratio * (1 if a.name in ('run', 'jog', 'leap', 'death', 'standup') else .4) - lowest(arm))
        D = np.array(D); K = np.convolve(np.concatenate([D[-2:], D, D[:2]]) if a.name not in globals().get('ONCE', ('leap', 'sit', 'interact')) else np.pad(D, 2, 'edge'), [.1, .2, .4, .2, .1], 'valid'); loc = []
        for i, f in enumerate(range(f0, f1 + 1)): sc.frame_set(f); loc.append(H.location.copy() + up * float(K[i]))
        fc, bag = fcurves(a)
        for c in fc:
            if 'Hips' in c.data_path and c.data_path.endswith('location'): bag.fcurves.remove(c)
        for i, f in enumerate(range(f0, f1 + 1)): H.location = loc[i]; H.keyframe_insert('location', frame=f)
        print('CLIP', a.name, f1 - f0 + 1, 'frames; the feet off by', round(float(D.min()), 3), round(float(D.max()), 3))
    if more: more()
    for o in list(bpy.data.objects):
        if o not in objs and o != arm and o != arm.parent: bpy.data.objects.remove(o, do_unlink=True)
    arm.animation_data.action = None
    for b in arm.pose.bones: b.matrix_basis = Matrix()
    for o in bpy.data.objects: o.hide_set(False); o.hide_viewport = False; o.hide_render = False; o.select_set(True)
    sc.render.fps = 30; bpy.ops.export_scene.gltf(filepath=os.path.abspath(out), export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS', export_force_sampling=True, export_optimize_animation_size=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_apply=False, export_yup=True, export_skins=True, export_def_bones=False, export_morph_normal=False)
    print('FIGURE', out, os.path.getsize(out), [a.name for a in bpy.data.actions])
