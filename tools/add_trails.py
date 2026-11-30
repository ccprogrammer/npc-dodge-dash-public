# Adds trail effects to the fx patch: ndm_trl_left / ndm_trl_right (NPC Sandevistan afterimage trails) and
# ndm_oda_trail (Oda boss red trail), all placed at the Hips like ndm_svb_*. Vanilla effect files (no sound in them).
#   python -I add_trails.py <scratchpad> <patch json in> <patch json out>
import json, sys, copy, random, re

sp, pin, pout = sys.argv[1:4]
BS = chr(92)
C = sp + '/cand/base/fx/characters/'
src = {
    'ndm_trl_left': (C + 'npc/abilities/ch_npc_sandevistan_trail_left.effect.json',
                     'base' + BS + 'fx' + BS + 'characters' + BS + 'npc' + BS + 'abilities' + BS + 'ch_npc_sandevistan_trail_left.effect'),
    'ndm_trl_right': (C + 'npc/abilities/ch_npc_sandevistan_trail_right.effect.json',
                      'base' + BS + 'fx' + BS + 'characters' + BS + 'npc' + BS + 'abilities' + BS + 'ch_npc_sandevistan_trail_right.effect'),
    'ndm_oda_trail': (C + 'boss_cyberninja/sandevistan_trails/ch_cyberninja_sandevistan_trail.effect.json',
                      'base' + BS + 'fx' + BS + 'characters' + BS + 'boss_cyberninja' + BS + 'sandevistan_trails' + BS + 'ch_cyberninja_sandevistan_trail.effect'),
}
ent = json.load(open(pin))
rc = ent['Data']['RootChunk']
descs = rc['compiledData']['Data']['Chunks'][1]['effectDescs']
refs = rc['components'][0]['effectDescs']
tmpl = next(x for x in descs if x['Data']['effectName']['$value'] == 'ndm_svb_left')
assert tmpl['Data']['compiledEffectInfo']['placementTags'][0]['$value'] == 'Hips'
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


have = {x['Data']['effectName']['$value'] for x in descs}
for name, (jp, depot) in src.items():
    if name in have:
        print('already there:', name); continue
    e = json.load(open(jp))['Data']['RootChunk']
    ruids = sorted(str(ev['Data']['ruid']) for ev in e['events'] if ev['Data']['$type'] == 'effectTrackItemParticles')
    sound = [ev for ev in e['events'] if ev['Data']['$type'] == 'effectTrackItemSound']
    assert not sound, name
    v = copy.deepcopy(tmpl)
    renum(v)
    d = v['Data']
    d['effectName']['$value'] = name
    d['effect']['DepotPath']['$value'] = depot
    d['id'] = str(random.getrandbits(62))
    ev0 = d['compiledEffectInfo']['eventsSortedByRUID'][0]
    evs = []
    for r in sorted(ruids, key=int):
        x = copy.deepcopy(ev0)
        x['eventRUID'] = r
        evs.append(x)
    d['compiledEffectInfo']['eventsSortedByRUID'] = evs
    descs.append(v)
    refs.append({'HandleRefId': v['HandleId']})
    print(name, '->', depot.split(BS)[-1], 'events', len(evs))
json.dump(ent, open(pout, 'w'), indent=1)
