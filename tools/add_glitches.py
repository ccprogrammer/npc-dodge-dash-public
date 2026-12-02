# Adds more glitch effects to the fx patch (2026-12-02), copied from the entities that use them in the game:
#   ndm_gl_teleport  <- silverhand.ent 'teleport' (ch_cyberspace_teleport_medium: 1 s, 6 bones)  = SHIPPED
# Tested in game 2026-12-02 and NOT visible on V in third person (left out: ONLY = teleport; pass --all to add them):
#   ndm_gl_johnny    <- silverhand.ent 'johnny_glitch_idle_03' (Johnny's body glitch, ~1 s, loops)
#   ndm_gl_jstart / ndm_gl_jend <- silverhand.ent 'johnny_teleport_start' / '_end' (short bursts)
#   ndm_gl_blackwall <- q304_blackwall_characters_statium_v_1.effect on the Hips (1.5 s, loops)
#   (also invisible: V's own 'dash' effect = the Dash perk's motion blur)
#   python -I add_glitches.py <silverhand.ent.json> <blackwall .effect.json> <patch json in> <patch json out>
import json, sys, copy, random, re

ALL = '--all' in sys.argv
sh_path, bw_path, pin, pout = [a for a in sys.argv[1:] if a != '--all'][:4]
BS = chr(92)
COPY = {'teleport': 'ndm_gl_teleport', 'johnny_glitch_idle_03': 'ndm_gl_johnny',
        'johnny_teleport_start': 'ndm_gl_jstart', 'johnny_teleport_end': 'ndm_gl_jend'}
BW_DEPOT = BS.join(['ep1', 'fx', 'quest', 'q304', 'q304_blackwall_characters_statium_v_1.effect'])


def descs_of(ent):
    out = []
    for ch in ent['Data']['RootChunk']['compiledData']['Data']['Chunks']:
        out += ch.get('effectDescs', [])
    return out


src = {d['Data']['effectName']['$value']: d for d in descs_of(json.load(open(sh_path)))}
ent = json.load(open(pin))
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


def add(v, name):
    renum(v)
    v['Data']['effectName']['$value'] = name
    v['Data']['id'] = str(random.getrandbits(62))
    descs.append(v)
    refs.append({'HandleRefId': v['HandleId']})
    print(name, '->', v['Data']['effect']['DepotPath']['$value'].split(BS)[-1],
          'events', len(v['Data']['compiledEffectInfo']['eventsSortedByRUID']),
          'bones', [t['$value'] for t in v['Data']['compiledEffectInfo']['placementTags']])


have = {x['Data']['effectName']['$value'] for x in descs}
for old, name in COPY.items():
    if not ALL and name != 'ndm_gl_teleport':
        continue
    if name in have:
        print('already there:', name); continue
    add(copy.deepcopy(src[old]), name)

if ALL and 'ndm_gl_blackwall' not in have:
    bw = json.load(open(bw_path))['Data']['RootChunk']
    v = copy.deepcopy(src['johnny_glitch_idle_03'])   # Hips placement
    v['Data']['effect']['DepotPath']['$value'] = BW_DEPOT
    ev0 = v['Data']['compiledEffectInfo']['eventsSortedByRUID'][0]
    evs = []
    for ev in bw['events']:
        t = ev['Data']['$type']
        if t not in ('effectTrackItemParticles', 'effectTrackItemSound'):
            continue
        x = copy.deepcopy(ev0)
        x['eventRUID'] = str(ev['Data']['ruid'])
        x['placementIndexMask'] = '1' if t == 'effectTrackItemParticles' else '0'
        evs.append(x)
    evs.sort(key=lambda x: int(x['eventRUID']))
    v['Data']['compiledEffectInfo']['eventsSortedByRUID'] = evs
    add(v, 'ndm_gl_blackwall')
json.dump(ent, open(pout, 'w'), indent=1)
