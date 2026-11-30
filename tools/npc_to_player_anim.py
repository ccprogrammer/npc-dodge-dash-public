# Retarget NPC clips (WolvenKit glb export, woman_base / man_base rig) onto V's player skeleton
# (player_woman_skeleton / player_man_skeleton, 152 joints) so WolvenKit's GUI Import Tool can turn
# them into a player .anims. The 71 body bones share names, so their local transforms are copied.
# The 81 extra player bones (IK targets, control rig, weapon spaces) are baked the way CTO's own
# player clips do it: each one follows the body bone it keeps a constant offset to in a reference
# player clip set (learned from that set: lowest-variance relative transform).
#
#   python -I npc_to_player_anim.py <npc.glb> <player_skeleton.glb> <reference_player_clips.glb> <out.glb>
#       new_name=src_name:start:end[:speed] ...
#
# player_skeleton.glb: any player .anims export on the target rig (e.g. tpp_pwa_locomotion.anims.glb).
# reference_player_clips.glb: player clips with all 152 bones animated (e.g. CTO's ctpp_exploration).
import json, struct, sys, math
sys.path.insert(0, __file__.rsplit('\\', 1)[0].rsplit('/', 1)[0])
from hand_gap import load_glb, accessor, qmul, qrot

FPS = 30.0

def qinv(q): return (-q[0], -q[1], -q[2], q[3])
def qnorm(q):
    n = math.sqrt(sum(c * c for c in q)) or 1.0
    return tuple(c / n for c in q)
def tmul(a, b):   # (p, q) * (p, q): apply b in a's space
    r = qrot(a[1], b[0])
    return ((a[0][0] + r[0], a[0][1] + r[1], a[0][2] + r[2]), qnorm(qmul(a[1], b[1])))
def tinv(a):
    qi = qinv(a[1]); p = qrot(qi, a[0])
    return ((-p[0], -p[1], -p[2]), qi)

def sample(js, binc, anim, nodes, t):
    """local (T, R) per node index at time t (linear / nlerp), rest values where not animated"""
    T = {i: tuple(n.get('translation', (0, 0, 0))) for i, n in enumerate(nodes)}
    R = {i: tuple(n.get('rotation', (0, 0, 0, 1))) for i, n in enumerate(nodes)}
    for ch in anim['channels']:
        tg = ch['target']
        if tg['path'] not in ('translation', 'rotation'): continue
        s = anim['samplers'][ch['sampler']]
        ti = [x[0] for x in accessor(js, binc, s['input'])]
        vo = accessor(js, binc, s['output'])
        if t <= ti[0]: v = vo[0]
        elif t >= ti[-1]: v = vo[-1]
        else:
            k = next(k for k in range(1, len(ti)) if ti[k] >= t)
            f = (t - ti[k - 1]) / ((ti[k] - ti[k - 1]) or 1)
            a, b = vo[k - 1], vo[k]
            if tg['path'] == 'rotation':
                if sum(x * y for x, y in zip(a, b)) < 0: b = tuple(-x for x in b)
                v = qnorm(tuple(x + (y - x) * f for x, y in zip(a, b)))
            else:
                v = tuple(x + (y - x) * f for x, y in zip(a, b))
        (T if tg['path'] == 'translation' else R)[tg['node']] = tuple(v)
    return T, R

def worlds(nodes, parent, T, R):
    W = {}
    def w(i):
        if i not in W:
            W[i] = tmul(w(parent[i]), (T[i], R[i])) if i in parent else (T[i], R[i])
        return W[i]
    for i in range(len(nodes)): w(i)
    return W

def tree(nodes):
    parent = {}
    for i, n in enumerate(nodes):
        for c in n.get('children', []): parent[c] = i
    return parent

def learn_followers(ref_path, body_names, ref_prefix):
    """extra bone -> body bone it rigidly follows (position + rotation) in the reference clips"""
    js, binc = load_glb(ref_path)
    nodes = js['nodes']; parent = tree(nodes)
    idx = {n.get('name'): i for i, n in enumerate(nodes)}
    extras = [n['name'] for n in nodes if n.get('name') not in body_names]
    rels = {}   # (extra, body) -> list of relative transforms
    refs = [a for a in js['animations'] if a['name'].startswith(ref_prefix)]
    print('  reference clips:', [a['name'] for a in refs])
    for anim in refs:
        for t in (0.0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1.0):
            dur = max(accessor(js, binc, anim['samplers'][0]['input'])[-1][0], 1e-3)
            T, R = sample(js, binc, anim, nodes, t * dur)
            W = worlds(nodes, parent, T, R)
            for e in extras:
                for b in body_names:
                    if b not in idx: continue
                    rels.setdefault((e, b), []).append(tmul(tinv(W[idx[b]]), W[idx[e]]))
    follow = {}
    for e in extras:
        best = None
        for b in body_names:
            rs = rels.get((e, b))
            if not rs: continue
            ps = [r[0] for r in rs]
            m = [sum(p[k] for p in ps) / len(ps) for k in range(3)]
            var = sum(sum((p[k] - m[k]) ** 2 for k in range(3)) for p in ps) / len(ps)
            # rotation spread: 1 - |dot| to the first sample (0 = rigid)
            q0 = rs[0][1]
            var += sum(1 - abs(sum(x * y for x, y in zip(q0, r[1]))) for r in rs) / len(rs)
            if best is None or var < best[0]: best = (var, b)
        follow[e] = best
    return follow

def auto_window(js, binc, anim, nodes, idx, max_len=0.85):
    """drop into the lunge: from just before the hips start going down to halfway back up from the low point"""
    dur = max(accessor(js, binc, s['input'])[-1][0] for s in anim['samplers'])
    ts = [k / FPS for k in range(int(dur * FPS) + 1)]
    ys = [sample(js, binc, anim, nodes, t)[0][idx['Hips']][1] for t in ts]
    stand = ys[0]; lo = min(range(len(ys)), key=lambda k: ys[k]); low = ys[lo]
    k0 = next((k for k, y in enumerate(ys) if y <= stand - 0.03), 0)
    start = max(0.0, ts[k0] - 0.05)
    k1 = next((k for k in range(lo, len(ys)) if ys[k] >= low + 0.5 * (stand - low)), len(ys) - 1)
    end = min(ts[k1], ts[lo] + 0.35, start + max_len)
    return start, max(end, start + 0.3)

def main():
    # usage A: <npc.glb> <skel.glb> <ref.glb> <out.glb> new=clip:start:end[:speed] ...
    # usage B: <skel.glb> <ref.glb> <out.glb> --npc key=path ... new=key/clip:start:end[:speed] | new=key/clip:auto
    # --rot-only: source NPC body differs from V's (e.g. male clips on female V): copy rotations only
    pos, npcs, specs = [], {}, []
    args = sys.argv[1:]
    rot_only = '--rot-only' in args
    args = [a for a in args if a != '--rot-only']
    arms_src = None   # --arms <player clips glb>:<clip>: shoulders..fingers rotations from that player clip
    i = 0
    while i < len(args):
        a = args[i]
        if a == '--npc':
            k, p = args[i + 1].split('=', 1); npcs[k] = p; i += 2; continue
        if a == '--arms':
            p, c = args[i + 1].rsplit(':', 1); arms_src = (p, c); i += 2; continue
        (specs if '=' in a else pos).append(a); i += 1
    if len(pos) == 4:
        npcs['default'] = pos[0]; pos = pos[1:]
    skel_p, ref_p, out_p = pos
    jobs = []
    for spec in specs:
        new, rest = spec.split('=', 1)
        parts = rest.split(':')
        key, clip = parts[0].split('/', 1) if '/' in parts[0] else ('default', parts[0])
        if parts[1] == 'auto':
            jobs.append((new, key, clip, None, None, 1.0))
        else:
            jobs.append((new, key, clip, float(parts[1]), float(parts[2]), float(parts[3]) if len(parts) > 3 else 1.0))

    # WolvenKit's importer needs each animation's 'extras' (float tracks, events, flags). Take them from the
    # reference clip of the same name (same player rig, so the same float tracks); else from the first one.
    rj, _ = load_glb(ref_p)
    ref_extras = {a['name']: a.get('extras') for a in rj['animations'] if a.get('extras')}
    def clip_extras(name, frames, dur):
        base = name.split('_', 1)[1] if name[:1] == 'v' and name[1:3].isdigit() else name   # v01_fpp_dodge_left
        e = json.loads(json.dumps(ref_extras.get(base) or ref_extras.get('fpp_dodge_front') or next(iter(ref_extras.values()))))
        e['fallbackFrameIndices'] = []
        for k in e.get('constTrackKeys', []): k['time'] = min(k['time'], dur)
        for k in e.get('trackKeys', []): k['time'] = min(k['time'], dur)
        for ev in e.get('animEvents', []) or []:
            ev['startFrame'] = min(ev.get('startFrame', 0), frames - 1)
        return e

    npc = {}   # key -> (json, bin, nodes, name->index, animations by name)
    for k, p in npcs.items():
        j, b = load_glb(p)
        npc[k] = (j, b, j['nodes'], {n.get('name'): i for i, n in enumerate(j['nodes'])}, {a['name']: a for a in j['animations']})
    sj, sb = load_glb(skel_p)
    snodes = sj['nodes']
    sidx = {n.get('name'): i for i, n in enumerate(snodes)}
    sparent = tree(snodes)
    first = next(iter(npc.values()))
    body = [n for n in first[3] if n in sidx]
    learned = learn_followers(ref_p, set(body), 'fpp_dodge')
    # a bone that doesn't rigidly follow any body bone (control-rig groups) stays at its rest local
    follow = {e: vb for e, vb in learned.items() if vb and vb[0] < 0.0005}
    for e in ('leg_left_ik', 'leg_right_ik', 'arm_left_ik', 'arm_right_ik', 'legs_ik_A_master', 'arms_root_space'):
        if e in learned: print('  %-20s -> %-12s var %.6f%s' % (e, learned[e][1], learned[e][0], '' if e in follow else '  (kept at rest)'))
    print('  followers: %d, kept at rest: %s' % (len(follow), sorted(e for e in learned if e not in follow)))

    # rest-pose offsets of the extra bones on the target skeleton
    sT = {i: tuple(n.get('translation', (0, 0, 0))) for i, n in enumerate(snodes)}
    sR = {i: tuple(n.get('rotation', (0, 0, 0, 1))) for i, n in enumerate(snodes)}
    sW = worlds(snodes, sparent, sT, sR)
    offset = {e: tmul(tinv(sW[sidx[b]]), sW[sidx[e]]) for e, (_, b) in follow.items()}

    # gun arms: every bone from the clavicles down (arms, hands, fingers, weapon spaces) takes its local rotation
    # from a player clip holding the weapon (time-scaled over the clip), the rest of the body stays the NPC's;
    # followers (IK targets, weapon bones) are re-baked below from the new hands as usual
    arms = None
    if arms_src:
        aj, ab = load_glb(arms_src[0])
        aidx = {n.get('name'): i for i, n in enumerate(aj['nodes'])}
        aanim = next(x for x in aj['animations'] if x['name'] == arms_src[1])
        adur = max(accessor(aj, ab, s['input'])[-1][0] for s in aanim['samplers'])
        sub = set()
        for root in ('LeftShoulder', 'RightShoulder'):
            stack = [sidx[root]]
            while stack:
                k = stack.pop(); sub.add(k); stack.extend(snodes[k].get('children', []))
        arm_bones = [(k, aidx[snodes[k]['name']]) for k in sorted(sub) if snodes[k].get('name') in aidx]
        arms = (aj, ab, aanim, adur, arm_bones)
        print('  arms from %s (%.2f s): %d bones' % (arms_src[1], adur, len(arm_bones)))

    joints = sj['skins'][0]['joints']
    blob = bytearray(); views = []; accs = []; anims_out = []
    def add(data, fmt_count, typ, mn=None, mx=None):
        while len(blob) % 4: blob.append(0)
        off = len(blob); blob.extend(data)
        views.append({'byteOffset': off, 'byteLength': len(data)})
        a = {'bufferView': len(views) - 1, 'componentType': 5126, 'count': fmt_count, 'type': typ}
        if mn is not None: a['min'], a['max'] = mn, mx
        accs.append(a); return len(accs) - 1

    for new, key, src, t0, t1, speed in jobs:
        nj, nb, nnodes, nidx, nanims = npc[key]
        a = nanims[src]
        if t0 is None:
            t0, t1 = auto_window(nj, nb, a, nnodes, nidx)
        n = int(round((t1 - t0) / speed * FPS)) + 1
        times = [k / FPS for k in range(n)]
        tracksT = {i: [] for i in range(len(snodes))}; tracksR = {i: [] for i in range(len(snodes))}
        for k in range(n):
            T, R = sample(nj, nb, a, nnodes, t0 + times[k] * speed)
            # body bones: copy local transforms; everything else starts at its rest local
            LT = dict(sT); LR = dict(sR)
            for b in body:
                LR[sidx[b]] = R[nidx[b]]
                if not rot_only:
                    LT[sidx[b]] = T[nidx[b]]
                elif b == 'Hips':
                    # other body: keep the target's bone lengths; the hips' motion scaled by hip height
                    hs = sT[sidx['Hips']][1] / (nnodes[nidx['Hips']].get('translation', (0, 1, 0))[1] or 1)
                    LT[sidx[b]] = tuple(c * hs for c in T[nidx[b]])
            if arms:
                aj, ab, aanim, adur, arm_bones = arms
                f = times[k] / times[-1] if times[-1] > 0 else 0.0
                _, AR = sample(aj, ab, aanim, aj['nodes'], f * adur)
                for si, ai in arm_bones: LR[si] = AR[ai]
            W = worlds(snodes, sparent, LT, LR)
            # extra bones, parents first: world = followed body bone * rest offset -> local
            done = {}
            def place(i):
                if i in done: return
                name = snodes[i].get('name')
                if name in follow:
                    if i in sparent: place(sparent[i])
                    tw = tmul(W[sidx[follow[name][1]]], offset[name])
                    pw = W[sparent[i]] if i in sparent else ((0, 0, 0), (0, 0, 0, 1))
                    loc = tmul(tinv(pw), tw)
                    LT[i], LR[i] = loc
                    W[i] = tw
                    # children of a moved bone must be recomputed
                    stack = list(snodes[i].get('children', []))
                    while stack:
                        c = stack.pop()
                        if snodes[c].get('name') not in follow:
                            W[c] = tmul(W[sparent[c]], (LT[c], LR[c]))
                        stack.extend(snodes[c].get('children', []))
                done[i] = 1
            for i in range(len(snodes)): place(i)
            for i in range(len(snodes)):
                tracksT[i].append(LT[i]); tracksR[i].append(LR[i])
        tin = add(struct.pack('<%df' % n, *times), n, 'SCALAR', [0.0], [times[-1]])
        chans, samps = [], []
        for i in joints:   # only skin joints: the importer rejects other nodes (e.g. 'Armature')
            for path, tr, typ, w in (('translation', tracksT[i], 'VEC3', 3), ('rotation', tracksR[i], 'VEC4', 4)):
                flat = [c for v in tr for c in v]
                o = add(struct.pack('<%df' % len(flat), *flat), n, typ)
                samps.append({'input': tin, 'output': o, 'interpolation': 'LINEAR'})
                chans.append({'sampler': len(samps) - 1, 'target': {'node': i, 'path': path}})
        anims_out.append({'name': new, 'channels': chans, 'samplers': samps,
                          'extras': clip_extras(new, n, times[-1])})
        print('%s <- %s/%s [%.2f-%.2f s] x%.2f: %d frames, %.2f s' % (new, key, src, t0, t1, speed, n, times[-1]))

    # new glb: target skeleton + skin, our animations only
    out = {k: v for k, v in sj.items() if k not in ('animations',)}
    base_len = len(sb)
    pad = (4 - base_len % 4) % 4
    for v in views:
        v['byteOffset'] += base_len + pad; v['buffer'] = 0
    out['bufferViews'] = sj['bufferViews'] + views
    shift = len(sj['bufferViews'])
    for a in accs: a['bufferView'] += shift
    ashift = len(sj['accessors'])
    out['accessors'] = sj['accessors'] + accs
    for an in anims_out:
        for s in an['samplers']:
            s['input'] += ashift; s['output'] += ashift
    out['animations'] = anims_out
    binc = bytes(sb) + b'\0' * pad + bytes(blob)
    while len(binc) % 4: binc += b'\0'
    out['buffers'] = [{'byteLength': len(binc)}]
    jb = json.dumps(out, separators=(',', ':')).encode()
    while len(jb) % 4: jb += b' '
    glb = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(jb) + 8 + len(binc))
    glb += struct.pack('<II', len(jb), 0x4E4F534A) + jb + struct.pack('<II', len(binc), 0x004E4942) + binc
    open(out_p, 'wb').write(glb)
    print('wrote', out_p, len(glb), 'bytes')

if __name__ == '__main__':
    main()
