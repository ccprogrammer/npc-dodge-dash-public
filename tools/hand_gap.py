# Measure left-hand to right-hand distance in player weapon poses (WolvenKit glb export).
#   python -I hand_gap.py <file.anims.glb> [anim names...]
# Small gap (~0.05-0.15 m) = left hand on the gun (two-handed); large = one-handed.
import json, struct, sys, math

def load_glb(p):
    d = open(p, 'rb').read()
    assert d[:4] == b'glTF'
    off, js, binc = 12, None, None
    while off < len(d):
        ln, typ = struct.unpack_from('<II', d, off)
        chunk = d[off + 8: off + 8 + ln]
        if typ == 0x4E4F534A: js = json.loads(chunk)
        elif typ == 0x004E4942: binc = chunk
        off += 8 + ln
    return js, binc

def accessor(js, binc, i):
    a = js['accessors'][i]; bv = js['bufferViews'][a['bufferView']]
    n = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4}[a['type']]
    assert a['componentType'] == 5126
    base = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    stride = bv.get('byteStride', 4 * n)
    return [struct.unpack_from('<%df' % n, binc, base + k * stride) for k in range(a['count'])]

def qmul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return (aw*bx + ax*bw + ay*bz - az*by, aw*by - ax*bz + ay*bw + az*bx,
            aw*bz + ax*by - ay*bx + az*bw, aw*bw - ax*bx - ay*by - az*bz)

def qrot(q, v):
    x, y, z, w = q
    p = qmul(qmul(q, (v[0], v[1], v[2], 0.0)), (-x, -y, -z, w))
    return p[:3]

def main():
    js, binc = load_glb(sys.argv[1])
    want = sys.argv[2:] or ['idlepose_shoulder', 'idlepose_ironsight', 'friendly_idlepose', 'equip']
    nodes = js['nodes']
    parent = {}
    for i, n in enumerate(nodes):
        for c in n.get('children', []): parent[c] = i
    names = {n.get('name'): i for i, n in enumerate(nodes)}
    lh = next(names[k] for k in ('LeftHand', 'l_hand') if k in names)
    rh = next(names[k] for k in ('RightHand', 'r_hand') if k in names)
    res = {}
    for anim in js.get('animations', []):
        nm = anim.get('name', '')
        if nm not in want: continue
        T = {i: tuple(n.get('translation', (0, 0, 0))) for i, n in enumerate(nodes)}
        R = {i: tuple(n.get('rotation', (0, 0, 0, 1))) for i, n in enumerate(nodes)}
        for ch in anim['channels']:
            s = anim['samplers'][ch['sampler']]; t = ch['target']
            if t['path'] not in ('translation', 'rotation'): continue
            v = accessor(js, binc, s['output'])
            frame = v[len(v) // 2] if nm != 'equip' else v[-1]   # middle frame (end for equip)
            (T if t['path'] == 'translation' else R)[t['node']] = frame
        def world(i):
            p, q = T[i], R[i]
            while i in parent:
                i = parent[i]
                p = qrot(R[i], p); p = (p[0] + T[i][0], p[1] + T[i][1], p[2] + T[i][2])
            return p
        a, b = world(lh), world(rh)
        res[nm] = math.dist(a, b)
    print(sys.argv[1].replace('\\', '/').split('/')[-1].replace('.anims.glb', ''),
          '  '.join(f'{k}={res[k]:.2f}' for k in want if k in res))

if __name__ == '__main__':
    main()
