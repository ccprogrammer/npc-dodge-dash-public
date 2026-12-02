# Packs every clip of an animation set into ONE data chunk (2026-12-02, T-pose at the start of dash chains).
#
# WolvenKit's importer gives each clip its own animAnimDataChunk. The game streams chunks on demand, and our clips
# have no fallback pose (fallbackFrameIndices empty), so a clip whose chunk hasn't arrived yet shows the bind pose:
# a T-pose. Our sets hold the main clip in chunk 0 and the partner clip (CTO's x2 slot, the dash-chain flip) in
# chunk 1. In busy areas chunk 1 arrived late: the first one or two flips of a chain T-posed (video 16.31.31).
# The game's own sets concatenate many clips in one chunk (ctpp_exploration: 101 clips in chunk 0, byte offsets,
# no padding), so: chunk 1's bytes are appended to chunk 0 and its clips point there (unkIndex 0, offset += len).
#   python -I merge_chunks.py <folder with *.anims.json> [--check]
import base64, json, os, sys

folder = sys.argv[1]
check = '--check' in sys.argv
done = skipped = 0
for name in sorted(os.listdir(folder)):
    if not name.endswith('.anims.json'):
        continue
    path = os.path.join(folder, name)
    doc = json.load(open(path, encoding='utf-8'))
    rc = doc['Data']['RootChunk']
    chunks = rc['animationDataChunks']
    if check:
        idx = {a['Data']['animation']['Data']['animBuffer']['Data']['dataAddress']['unkIndex'] for a in rc['animations']}
        print(name, 'chunks', len(chunks), 'unkIndex', sorted(idx))
        continue
    if len(chunks) < 2:
        skipped += 1
        continue
    data = [base64.b64decode(c['buffer']['Bytes']) for c in chunks]
    starts, pos = [], 0
    for d in data:
        starts.append(pos)
        pos += len(d)
    for a in rc['animations']:
        addr = a['Data']['animation']['Data']['animBuffer']['Data']['dataAddress']
        k = addr['unkIndex']
        assert addr['fsetInBytes'] + addr['zeInBytes'] <= len(data[k]), (name, k)
        addr['fsetInBytes'] = starts[k] + addr['fsetInBytes']
        addr['unkIndex'] = 0
    chunks[0]['buffer']['Bytes'] = base64.b64encode(b''.join(data)).decode('ascii')
    del chunks[1:]
    json.dump(doc, open(path, 'w', encoding='utf-8'), indent=2)
    done += 1
print('merged', done, 'skipped (one chunk already)', skipped)
