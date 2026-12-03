# Mix sets (1.6.0): several Kerenzikov dodge clips in ONE animation set, each under its own CTO pure-slot name, so a
# held dodge chain can jump between all of them by changing CTO's slot (graph input ctpp_puro) without ever
# switching animation sets (a set switch inside a move = T-pose; outside = a fresh dodge, ~0.45 s of V standing).
#
# Why it works (CTO's player_base.animgraph, checked 2026-12-03): the pure layer is ONE animAnimNode_Switch on
# ctpp_puro (33 inputs, blendTime 0.2) whose input N is a plain SkAnim playing 'ctpp_p_<puro.json slot N>', every one
# with resume = 0 (it starts from frame 0 each time it's selected): exactly the dash(22) <-> x2(29) flip the chains
# already use, on more slots. While one of our moves runs, CTO's script holds its one-shot and never writes ctpp_puro.
#
# Slots used: only ones CTO never picks for V on the ground right after a dodge (our set stays on K.WRAPPER_OFF_AFTER
# after the move: a locomotion name - idle / walk / jog... - would play a dodge as V's idle). 14 of them.
# Each member's bytes are copied out of its own set (ndm_p?a_vNNN: the main clip 'fpp_dodge_front') into one data
# chunk (see merge_chunks.py: one chunk per set, or late chunks T-pose).
#
#   python -I build_mix_sets.py <dir with ndm_p?a_vNNN.anims.json> <clips.lua> <out dir> <mix.lua out> <archive.xl>
#   then: WolvenKit CLI 'convert d' the out dir's json into source/archive/ndm/anims, pack, install with mix.lua.
import base64, copy, json, os, re, sys

src_dir, clips_p, out_dir, mixlua_p, xl_p = sys.argv[1:6]

SLOTS = [(22, 'dash'), (29, 'x2'), (19, 'x1'), (20, 'jump'), (21, 'jump2'), (23, 'land'), (24, 'reload'),
         (25, 'equip'), (26, 'shoot'), (27, 'aim_shoot'), (28, 'melee'), (30, 'fall'), (31, 'shoot_b'),
         (32, 'aim_shoot_b')]
K = 'kerenzikov_dodge_'
# every dodge clip in one group; the default picks (D idle_01 + O idle_01-06) together in mix 1
MIXES = [
    ['O/' + K + 'idle_0%d' % i for i in range(1, 7)] + ['D/' + K + 'idle_0%d' % i for i in range(1, 5)]
    + ['O/' + K + 'left_01', 'O/' + K + 'right_01', 'O/' + K + 'back_01', 'D/' + K + 'back_01'],
    ['U/' + K + c for c in ('left_01', 'right_01', 'back_01')] + ['U/' + K + 'idle_0%d' % i for i in range(1, 7)]
    + ['D/' + K + 'left_01', 'D/' + K + 'right_01'],
    ['K/' + K + c for c in ('left_01', 'right_01', 'back_01')] + ['K/' + K + 'idle_0%d' % i for i in range(1, 7)],
    ['T/' + K + c for c in ('left_01', 'right_01', 'back_01')] + ['T/' + K + 'idle_0%d' % i for i in range(1, 7)],
    ['M/' + K + c for c in ('left_01', 'right_01', 'back_01')] + ['M/' + K + 'idle_0%d' % i for i in (1, 2, 4, 5, 6)],
]
FIRST = 201   # mix m = wrapper / variant number FIRST + m - 1 (ndm_v201...): after the per-clip sets (1-107)

# clips only ("<set>/<clip>"): the groups table above them has ids too, which shifted every variant number by 10
ids = [i for i in re.findall(r'\bid = "([^"]+)"', open(clips_p, encoding='utf-8').read()) if '/' in i]
assert len(ids) == 107, len(ids)
var_of = {cid: n + 1 for n, cid in enumerate(ids)}
allk = [c for c in ids if '/' + K in c]
inmix = [c for m in MIXES for c in m]
assert len(inmix) == len(set(inmix)), 'a clip in two mixes'
missing = set(allk) - set(inmix)
assert not missing, ('dodge clips in no mix', missing)
for m in MIXES:
    assert len(m) <= len(SLOTS), len(m)
    for c in m:
        assert c in var_of, c

nm = lambda e: e['Data']['animation']['Data']['name']['$value']
addr = lambda e: e['Data']['animation']['Data']['animBuffer']['Data']['dataAddress']


def renum(o, nh, nb):
    if isinstance(o, dict):
        if 'HandleId' in o:
            o['HandleId'] = str(nh[0]); nh[0] += 1
        if 'BufferId' in o:
            o['BufferId'] = str(nb[0]); nb[0] += 1
        for x in o.values():
            renum(x, nh, nb)
    elif isinstance(o, list):
        for x in o:
            renum(x, nh, nb)


os.makedirs(out_dir, exist_ok=True)
for g in ('pma', 'pwa'):
    for mi, members in enumerate(MIXES):
        v = FIRST + mi
        docs = [json.load(open(os.path.join(src_dir, 'ndm_%s_v%03d.anims.json' % (g, var_of[c])), encoding='utf-8'))
                for c in members]
        out = copy.deepcopy(docs[0])
        rc = out['Data']['RootChunk']
        # handles / buffers of the kept template parts stay; every copied entry gets fresh ids above them
        keep = copy.deepcopy(rc); keep['animations'] = []; keep['animationDataChunks'] = []
        nh = [max([int(x) for x in re.findall(r'"HandleId": "(\d+)"', json.dumps(keep))] or [0]) + 1000]
        nb = [max([int(x) for x in re.findall(r'"BufferId": "(\d+)"', json.dumps(keep))] or [0]) + 1000]
        data, anims, byslot = b'', [], {}
        for (slot, sname), c, d in zip(SLOTS, members, docs):
            drc = d['Data']['RootChunk']
            main = [e for e in drc['animations'] if nm(e) == 'fpp_dodge_front']
            assert len(main) == 1, (c, 'fpp_dodge_front')
            a = addr(main[0])
            chunk = base64.b64decode(drc['animationDataChunks'][a['unkIndex']]['buffer']['Bytes'])
            part = chunk[a['fsetInBytes']:a['fsetInBytes'] + a['zeInBytes']]
            assert len(part) == a['zeInBytes'], c
            e = copy.deepcopy(main[0])
            renum(e, nh, nb)
            addr(e)['unkIndex'], addr(e)['fsetInBytes'] = 0, len(data)
            e['Data']['animation']['Data']['name']['$value'] = 'ctpp_p_' + sname
            data += part
            anims.append(e)
            byslot[sname] = e
        # the names CTO / the game also ask for: its v112 names, and the game graph's dodge names (gun aimed: CTO
        # hands the dodge to the game) = the dash-slot clip
        for alias, sname in (('ctpp_p_dash_v112', 'dash'), ('ctpp_p_x2_v112', 'x2'), ('fpp_dodge_front', 'dash'),
                             ('fpp_dodge_left', 'dash'), ('fpp_dodge_right', 'dash'), ('fpp_dodge_back', 'dash')):
            if sname not in byslot:
                continue
            e = copy.deepcopy(byslot[sname])
            renum(e, nh, nb)
            e['Data']['animation']['Data']['name']['$value'] = alias
            anims.append(e)
        rc['animations'] = anims
        ch = rc['animationDataChunks'][0]
        del rc['animationDataChunks'][1:]
        ch['buffer']['Bytes'] = base64.b64encode(data).decode('ascii')
        json.dump(out, open(os.path.join(out_dir, 'ndm_%s_v%03d.anims.json' % (g, v)), 'w', encoding='utf-8'), indent=2)
        print(g, 'v%03d' % v, len(members), 'clips', len(data), 'bytes')

# mix.lua: which slot each clip has in which mix
lines = ['-- generated by tools/build_mix_sets.py: Kerenzikov dodge clips packed in mix sets (one CTO pure slot each)',
         '-- sets[n] = { v = wrapper number (ndm_vNNN), slots = { [clip id] = CTO ctpp_puro slot } }', 'return {', '  sets = {']
for mi, members in enumerate(MIXES):
    lines.append('    { v = %d, slots = {' % (FIRST + mi))
    for (slot, sname), c in zip(SLOTS, members):
        lines.append('      ["%s"] = %d,   -- %s' % (c, slot, sname))
    lines.append('    } },')
lines += ['  },', '}', '']
open(mixlua_p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))

# archive.xl: the mix sets' entries at the end of the 'animations:' list, before 'resource:' (replaced if there)
xl = open(xl_p, encoding='utf-8', newline='').read()
eol = '\r\n' if '\r\n' in xl else '\n'
xl = xl.replace('\r\n', '\n')
mark = '  # Mix sets (tools/build_mix_sets.py)'
head, sep, tail = xl.partition('\nresource:')
assert sep, 'no resource: section'
head = head.split('\n' + mark)[0].rstrip('\n') + '\n'
ent = [mark + ': several dodge clips per set, one CTO pure slot each (held dodge chains).']
for mi in range(len(MIXES)):
    v = FIRST + mi
    for entp, g in (('base\\characters\\entities\\player\\player_wa_fpp.ent', 'pwa'),
                    ('ep1\\characters\\entities\\player\\player_wa_fpp_ep1.ent', 'pwa'),
                    ('base\\characters\\entities\\player\\player_ma_fpp.ent', 'pma'),
                    ('ep1\\characters\\entities\\player\\player_ma_fpp_ep1.ent', 'pma')):
        ent += ['  - entity: ' + entp, '    component: root', '    set: ndm\\anims\\ndm_%s_v%03d.anims' % (g, v),
                '    vars: [ ctpp_on, ndm_v%03d ]' % v, '    priority: 85']
xl = head + '\n'.join(ent) + '\n' + sep.lstrip('\n') + tail
if not xl.startswith('animations:'):
    raise SystemExit('unexpected archive.xl start')
xl = xl.replace('\nresource:', '\n\nresource:', 1) if '\n\nresource:' not in xl else xl
open(xl_p, 'w', encoding='utf-8', newline='').write(xl.replace('\n', eol))
print('mix.lua and archive.xl written')
