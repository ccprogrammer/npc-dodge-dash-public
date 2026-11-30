# Dash variants get their partner clip (left <-> right of the same NPC set) under ctpp_p_x2, so a chain can restart
# by flipping CTO's slot dash <-> x2 without switching animation sets (two of our sets on at once = T-pose frame).
#   python -I add_partners.py <library.anims.json in> <out> <variants.json> <partners.json out>
import json, sys, copy, re

lib_p, out_p, var_p, part_p = sys.argv[1:5]
lib = json.load(open(lib_p))
clips = json.load(open(var_p))
rc = lib['Data']['RootChunk']
nm = lambda e: e['Data']['animation']['Data']['name']['$value']
by = {nm(e): e for e in rc['animations']}
PAIRS = [('sprint_dash_left', 'sprint_dash_right'), ('sprint_dash_front_left', 'sprint_dash_front_right'),
         ('sprint_dash_front_left_02', 'sprint_dash_front_right_02'), ('dash_stop_270', 'dash_stop_090')]
pos = {(c['key'], c['clip']): i + 1 for i, c in enumerate(clips)}
partners = {}
# Kerenzikov dodges, same kind only (a lunge chain must never jump to a side dodge that moves V): in-place lunges
# (idle_*) -> the next lunge of the same NPC set (clips order, cyclic); left <-> right; back -> itself (replays).
# The Lua uses the same rule.
bykey = {}
for i, c in enumerate(clips):
    if c['clip'].startswith('kerenzikov_dodge_idle'):
        bykey.setdefault(c['key'], []).append(i + 1)
for key, vs in bykey.items():
    if len(vs) > 1:
        for n, v in enumerate(vs):
            partners[v] = vs[(n + 1) % len(vs)]
PAIRS = PAIRS + [('kerenzikov_dodge_left_01', 'kerenzikov_dodge_right_01')]
for (k, clip), v in pos.items():
    for a, b in PAIRS:
        other = b if clip == a else a if clip == b else None
        if other and (k, other) in pos:
            partners[v] = pos[(k, other)]
maxh = max(int(x) for x in re.findall(r'"HandleId": "(\d+)"', json.dumps(lib)))
maxb = max([int(x) for x in re.findall(r'"BufferId": "(\d+)"', json.dumps(lib))] or [0])
nh, nb = [maxh + 1], [maxb + 1]


def renum(o):
    if isinstance(o, dict):
        if 'HandleId' in o:
            o['HandleId'] = str(nh[0]); nh[0] += 1
        if 'BufferId' in o:
            o['BufferId'] = str(nb[0]); nb[0] += 1
        for x in o.values():
            renum(x)
    elif isinstance(o, list):
        for x in o:
            renum(x)


added = 0
for v, p in sorted(partners.items()):
    src = by['v%03d_fpp_dodge_front' % p]
    e = copy.deepcopy(src)
    renum(e)
    e['Data']['animation']['Data']['name']['$value'] = 'v%03d_ctpp_p_x2' % v
    rc['animations'].append(e)
    added += 1
json.dump(lib, open(out_p, 'w'), indent=1)
json.dump({str(k): v for k, v in partners.items()}, open(part_p, 'w'), indent=1)
print('partners', len(partners), 'added', added)
