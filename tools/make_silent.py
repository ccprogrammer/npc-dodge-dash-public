# Silent copies of every glitch effect the mod plays (the sound track removed) and the fx patch pointed at them.
#   python -I make_silent.py <scratchpad> <out dir ndm/fx>
# Each effect: drop effectTrackItemSound events and the track items referring to them. Patch: effect path ->
# ndm\fx\ndm_q_<name>.effect, and the sound event's entry in eventsSortedByRUID removed.
import json, sys, os

sp, out = sys.argv[1], sys.argv[2]
BS = chr(92)
A = sp + '/kzfx/base/fx/characters/npc/abilities/'
V = sp + '/svfx/base/fx/characters/npc/abilities/'
src = {
    'ndm_kz_left': A + 'ch_npc_ability_kerenzikov_left.effect.json',
    'ndm_kz_center': A + 'ch_npc_ability_kerenzikov_center.effect.json',
    'ndm_kz_right': A + 'ch_npc_ability_kerenzikov_right.effect.json',
    'ndm_sv_left': V + 'ch_npc_sandevistan_left.effect.json',
    'ndm_sv_right': V + 'ch_npc_sandevistan_right.effect.json',
    'ndm_svb_left': sp + '/svbj/ndm_svb_left.effect.json',
    'ndm_svb_right': sp + '/svbj/ndm_svb_right.effect.json',
    'ndm_kzb_left': sp + '/kzb_build/ndm/fx/ndm_kzb_left.effect.json',
    'ndm_kzb_center': sp + '/kzb_build/ndm/fx/ndm_kzb_center.effect.json',
    'ndm_kzb_right': sp + '/kzb_build/ndm/fx/ndm_kzb_right.effect.json',
}

sound_ruids = set()
for name, p in src.items():
    d = json.load(open(p))
    rc = d['Data']['RootChunk']
    gone = set()
    keep = []
    for e in rc['events']:
        if e['Data']['$type'] == 'effectTrackItemSound':
            gone.add(e['HandleId'])
            sound_ruids.add(str(e['Data']['ruid']))
        else:
            keep.append(e)
    rc['events'] = keep

    def strip(o):
        if isinstance(o, dict):
            for k, v in list(o.items()):
                if k == 'items' and isinstance(v, list):
                    o[k] = [x for x in v if not (isinstance(x, dict) and x.get('HandleRefId') in gone)]
                    for x in o[k]:
                        strip(x)
                else:
                    strip(v)
        elif isinstance(o, list):
            for v in o:
                strip(v)
    strip(rc['trackRoot'])
    left = json.dumps(rc)
    assert 'effectTrackItemSound' not in left, name
    for h in gone:
        assert '"HandleRefId": "%s"' % h not in left, (name, h)
    json.dump(d, open(os.path.join(out, 'ndm_q_%s.effect.json' % name), 'w'), indent=1)
    print(name, 'sound events removed:', len(gone))

pp = os.path.join(out, 'ndm_fx_patch.ent.json')
ent = json.load(open(sp + '/kzb_build/ndm/fx/ndm_fx_patch.ent.json'))
for x in ent['Data']['RootChunk']['compiledData']['Data']['Chunks'][1]['effectDescs']:
    dd = x['Data']
    name = dd['effectName']['$value']
    dd['effect']['DepotPath']['$value'] = 'ndm' + BS + 'fx' + BS + 'ndm_q_%s.effect' % name
    ci = dd['compiledEffectInfo']
    before = len(ci['eventsSortedByRUID'])
    ci['eventsSortedByRUID'] = [e for e in ci['eventsSortedByRUID'] if str(e['eventRUID']) not in sound_ruids]
    print(name, '->', dd['effect']['DepotPath']['$value'], 'events', before, '->', len(ci['eventsSortedByRUID']))
json.dump(ent, open(pp, 'w'), indent=1)
