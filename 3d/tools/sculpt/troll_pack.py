"""A figure's glb made small: what Blender writes as floats laid down as short whole numbers the page's loader reads as they are (weights, bones, outward ways,
colours, turns), a clip's turns kept only where a straight way between two others would miss them by a hair. About a third of the size. By itself: python troll_pack.py <file.glb>"""
import json, struct, sys, os
import numpy as np
CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}; NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
def pack(path, turn=.0012, move=.0006):
    b = open(path, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + n]); B = b[20 + n + 8:]; before = len(b)
    def read(i):
        a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; t = CT[a['componentType']]; k = NC[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); st = v.get('byteStride'); w = np.dtype(t).itemsize * k
        x = np.frombuffer(B, t, a['count'] * k, o).reshape(-1, k) if not st or st == w else np.stack([np.frombuffer(B, t, k, o + q * st) for q in range(a['count'])]); m = np.iinfo(t).max if a.get('normalized') else 1; return x.astype(np.float64) / m if a.get('normalized') else x
    out, views, acc, seen = bytearray(), [], [], {}
    def put(x, typ, ct, norm=False, target=None, mm=False, pad=0):
        x = np.asarray(x); t = CT[ct]
        if norm: x = np.clip(np.round(x * np.iinfo(t).max), np.iinfo(t).min + (1 if t in (np.int8, np.int16) else 0), np.iinfo(t).max)
        x = x.astype(t); y = np.pad(x, ((0, 0), (0, pad))) if pad else x
        while len(out) % 4: out.append(0)
        v = {'buffer': 0, 'byteOffset': len(out), 'byteLength': y.nbytes}
        if target: v['target'] = target
        if pad: v['byteStride'] = y.shape[1] * y.itemsize
        out.extend(y.tobytes()); views.append(v); a = {'bufferView': len(views) - 1, 'componentType': ct, 'count': len(x), 'type': typ}
        if norm: a['normalized'] = True
        if mm: a['min'], a['max'] = x.min(0).tolist(), x.max(0).tolist()
        acc.append(a); return len(acc) - 1
    for m in J['meshes']:
        for p in m['primitives']:
            A = p['attributes']; o = {}; q = read(A['POSITION']).astype(np.float64); s = 2.0 ** -12 * max(1, np.ceil(np.abs(q).max() / 2)); o['POSITION'] = put(np.round(q / s) * s, 'VEC3', 5126, False, 34962, True); x = read(A['NORMAL']); o['NORMAL'] = put(x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-9), 'VEC3', 5120, True, 34962, False, 1)
            for k in A:
                if k.startswith('COLOR_0'): c = read(A[k]); o[k] = put(np.clip(c[:, :3], 0, 1), 'VEC3', 5123, True, 34962, False, 1)
            o['JOINTS_0'] = put(read(A['JOINTS_0']), 'VEC4', 5121, False, 34962); w = read(A['WEIGHTS_0']).astype(float); w = np.round(w / w.sum(1, keepdims=True) * 255); w[np.arange(len(w)), w.argmax(1)] += 255 - w.sum(1); o['WEIGHTS_0'] = put(w / 255, 'VEC4', 5121, True, 34962); i = read(p['indices']); p['indices'] = put(i, 'SCALAR', 5123 if i.max() < 65535 else 5125, False, 34963); p['attributes'] = o
    for s in J.get('skins', []): s['inverseBindMatrices'] = put(read(s['inverseBindMatrices']), 'MAT4', 5126)
    def thin(t, v, e):
        """only the keys the way needs"""
        keep = [0]; i = 0; n = len(t)
        while i < n - 1:
            j = i + 1
            while j + 1 < n:
                u = ((t[i + 1:j + 1] - t[i]) / (t[j + 1] - t[i]))[:, None]
                if np.abs(v[i] + (v[j + 1] - v[i]) * u - v[i + 1:j + 1]).max() > e or j - i > 24: break
                j += 1
            keep.append(j); i = j
        return np.array(keep)
    times = {}
    for a in J.get('animations', []):
        ch = []
        for c in a['channels']:
            s = a['samplers'][c['sampler']]; pth = c['target']['path']; t = read(s['input'])[:, 0].astype(float); v = read(s['output']).astype(float)
            if pth == 'scale' and np.abs(v - 1).max() < 1e-3: continue
            node = J['nodes'][c['target']['node']]
            if pth == 'translation' and np.abs(v - np.array(node.get('translation', [0, 0, 0]))).max() < 1e-4: continue
            k = thin(t, v, turn if pth == 'rotation' else move); key = t[k].tobytes()
            if key not in times: times[key] = put(t[k][:, None], 'SCALAR', 5126, False, None, True)
            o = put(v[k], 'VEC4', 5122, True) if pth == 'rotation' else put(v[k], 'VEC3', 5126); ch.append(({'input': times[key], 'output': o, 'interpolation': 'LINEAR'}, c['target']))
        a['samplers'] = [s for s, _ in ch]; a['channels'] = [{'sampler': i, 'target': t} for i, (_, t) in enumerate(ch)]
    while len(out) % 4: out.append(0)
    J['accessors'], J['bufferViews'], J['buffers'] = acc, views, [{'byteLength': len(out)}]; J['extensionsUsed'] = sorted(set(J.get('extensionsUsed', [])) | {'KHR_mesh_quantization'}); J['extensionsRequired'] = sorted(set(J.get('extensionsRequired', [])) | {'KHR_mesh_quantization'}); j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(j) + 8 + len(out)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(out), 0x004E4942) + bytes(out)); import gzip; print('PACKED', os.path.basename(path), before, '->', os.path.getsize(path), 'gz', len(gzip.compress(open(path, 'rb').read(), 9)), flush=True)
if __name__ == '__main__': pack(sys.argv[1])
