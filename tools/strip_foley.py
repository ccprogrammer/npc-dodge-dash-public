# Removes the movement-whoosh foley (animAnimEvent_FoleyAction, lcm_mvs_fast_heavy) copied from CTO's dodge clip
# into every library clip; footstep events stay.   python -I strip_foley.py <library.anims.json in> <out>
import json, sys
src, out = sys.argv[1:3]
lib = json.load(open(src))
n = 0
for a in lib['Data']['RootChunk']['animations']:
    ev = a['Data'].get('events')
    if not ev or not ev.get('Data'):
        continue
    lst = ev['Data'].get('events', [])
    keep = [e for e in lst if e.get('Data', {}).get('$type') != 'animAnimEvent_FoleyAction']
    n += len(lst) - len(keep)
    ev['Data']['events'] = keep
json.dump(lib, open(out, 'w'), indent=1)
print('foley events removed', n)
