# Split an imported "library" .anims (WolvenKit JSON) into one .anims JSON per variant.
# Library clips are named vNN_<clip>; each variant file gets that variant's clips under <clip>, plus aliases.
# Data chunks are copied and reindexed per file; HandleIds / BufferIds are left as they come from the library
# (each file is its own resource). Clips not named vNN_ (e.g. the template's) are dropped.
#
#   python -I split_anim_library.py <library.anims.json> <out dir> <out name pattern with {v}> [alias=src ...]
#   e.g. ... ndm_pwa_library.anims.json out ndm_pwa_v{v}.anims.json ctpp_p_dash=fpp_dodge_front
import json, sys, copy, re, os

lib_p, out_dir, pattern = sys.argv[1:4]
aliases = [a.split('=', 1) for a in sys.argv[4:]]
lib = json.load(open(lib_p))
rc = lib['Data']['RootChunk']
nm = lambda e: e['Data']['animation']['Data']['name']['$value']
addr = lambda e: e['Data']['animation']['Data']['animBuffer']['Data']['dataAddress']

variants = {}
for e in rc['animations']:
    m = re.match(r'v(\d+)_(.+)$', nm(e))
    if m: variants.setdefault(m.group(1), []).append((m.group(2), e))

def max_id(o, key):
    return max([int(x) for x in re.findall(r'"%s": "(\d+)"' % key, json.dumps(o))] or [0])

for v, clips in sorted(variants.items()):
    out = copy.deepcopy(lib)
    orc = out['Data']['RootChunk']
    chunks, remap, anims = [], {}, []
    for clip, e in clips:
        e = copy.deepcopy(e)
        old = addr(e)['unkIndex']
        if old not in remap:
            remap[old] = len(chunks); chunks.append(copy.deepcopy(rc['animationDataChunks'][old]))
        addr(e)['unkIndex'] = remap[old]
        e['Data']['animation']['Data']['name']['$value'] = clip
        anims.append(e)
    # aliases: copies of an existing clip sharing its data chunk, with fresh handle / buffer ids
    nexth = max_id(out, 'HandleId') + 1; nextb = max_id(out, 'BufferId') + 1
    def renum(o):
        global nexth, nextb
        if isinstance(o, dict):
            if 'HandleId' in o: o['HandleId'] = str(nexth); nexth += 1
            if 'BufferId' in o: o['BufferId'] = str(nextb); nextb += 1
            for x in o.values(): renum(x)
        elif isinstance(o, list):
            for x in o: renum(x)
    byname = {nm(e): e for e in anims}
    for new, src in aliases:
        if new in byname or src not in byname: continue
        e = copy.deepcopy(byname[src]); renum(e)
        e['Data']['animation']['Data']['name']['$value'] = new
        anims.append(e)
        byname[new] = e   # a later alias may point at this one (ctpp_p_x2_v112=ctpp_p_x2)
    orc['animations'] = anims
    orc['animationDataChunks'] = chunks
    p = os.path.join(out_dir, pattern.replace('{v}', v))
    json.dump(out, open(p, 'w'), indent=1)
    print(os.path.basename(p), [nm(e) for e in anims], 'chunks', len(chunks))
