# Builds ndm_kzb_left/center/right: copies of the NPC Kerenzikov glitch planes placed BEHIND V (camera side in
# third person) instead of 1.3 m in front, plus the fx patch with their effect descriptors.
#   python -I build_kzb.py <scratchpad>
import json, sys, copy, random, re

sp = sys.argv[1]
B = sp + '/kzb_build/ndm/fx'
A1 = sp + '/kzfx/base/fx/characters/npc/abilities'
A2 = sp + '/kzfx2/base/fx/characters/npc/abilities'
BS = chr(92)
BACK = -0.6
src = {'left': A1 + '/ch_npc_sandevistan_short_left.particle.json',
       'right': A1 + '/ch_npc_sandevistan_short_right.particle.json',
       'center': A2 + '/ch_npc_sandevistan_center.particle.json'}


def walk_vals(o, fn):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                o[k] = fn(k, v)
            else:
                walk_vals(v, fn)
    elif isinstance(o, list):
        for v in o:
            walk_vals(v, fn)


def fxpath(name):
    return 'ndm' + BS + 'fx' + BS + name


# a ring of planes around V: the offsets turned out to follow the world's axes (the NPC's +1.3 m "front" plane is
# north of the body), so one plane per direction keeps one between V and the camera whichever way it looks
RING = [(0.0, -0.7), (0.0, 0.7), (0.7, 0.0), (-0.7, 0.0)]


def renum_handles(o, start):
    nxt = [start]
    nbuf = [0]

    def go(x):
        if isinstance(x, dict):
            if 'HandleId' in x:
                x['HandleId'] = str(nxt[0]); nxt[0] += 1
            if 'BufferId' in x:
                x['BufferId'] = str(nbuf[0]); nbuf[0] += 1
            for v in x.values():
                go(v)
        elif isinstance(x, list):
            for v in x:
                go(v)
    go(o)
    return nxt[0]


for side, p in src.items():
    d = json.load(open(p))
    rcp = d['Data']['RootChunk']
    base = rcp['emitters'][0]   # one plane (the center particle has two, L and R: one is enough per position)
    ems = []
    for rx, ry in RING:
        em = copy.deepcopy(base)
        for x in em['Data']['modules']:
            x = x['Data']
            if x['$type'] == 'CParticleInitializerPosition':
                v = x['position']['Data']['value']
                v['X'], v['Y'] = rx, ry
        ems.append(em)
    rcp['emitters'] = ems
    renum_handles(d, 0)
    n = len(ems)
    json.dump(d, open(B + '/ndm_kzb_%s.particle.json' % side, 'w'), indent=1)
    e = json.load(open(A1 + '/ch_npc_ability_kerenzikov_%s.effect.json' % side))
    cnt = [0]

    def fn(k, v):
        if v.endswith('.particle') and 'ch_npc_sandevistan' in v:
            cnt[0] += 1
            return fxpath('ndm_kzb_%s.particle' % side)
        return v
    walk_vals(e, fn)
    json.dump(e, open(B + '/ndm_kzb_%s.effect.json' % side, 'w'), indent=1)
    print(side, 'planes', n, 'refs', cnt[0])

ent = json.load(open(sp + '/fxjson/ndm_fx_patch.ent.json'))
rc = ent['Data']['RootChunk']
descs = rc['compiledData']['Data']['Chunks'][1]['effectDescs']
refs = rc['components'][0]['effectDescs']
maxh = max(int(x) for x in re.findall(r'"HandleId": "(\d+)"', json.dumps(ent)))
nh = [maxh + 1]


def renum(o):
    if isinstance(o, dict):
        if 'HandleId' in o:
            o['HandleId'] = str(nh[0]); nh[0] += 1
        for v in o.values():
            renum(v)
    elif isinstance(o, list):
        for v in o:
            renum(v)


adds = []
for x in descs:
    nm = x['Data']['effectName']['$value']
    if not nm.startswith('ndm_kz_'):
        continue
    side = nm[len('ndm_kz_'):]
    v = copy.deepcopy(x)
    renum(v)
    d = v['Data']
    d['effectName']['$value'] = 'ndm_kzb_' + side
    d['effect']['DepotPath']['$value'] = fxpath('ndm_kzb_%s.effect' % side)
    d['id'] = str(random.getrandbits(62))
    adds.append(v)
for v in adds:
    descs.append(v)
    refs.append({'HandleRefId': v['HandleId']})
json.dump(ent, open(B + '/ndm_fx_patch.ent.json', 'w'), indent=1)
print('added', [v['Data']['effectName']['$value'] for v in adds], [v['Data']['effect']['DepotPath']['$value'] for v in adds])
