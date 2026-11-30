# Builds the NPC Dodge Dash clip libraries (one glb per V body) and the CET data table.
#   python -I build_library.py <npc glb dir> <npc json dir> <player skeleton glb dir> <ctpp_exploration.glb>
# Every clip is its own variant (animset ndm_p?a_vNNN.anims with that clip under all of CTO's dodge / dash names).
# Clips are grouped by the weapon V holds; all are male NPC clips (female V gets them rotation-only).
import os, sys, json, struct, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(HERE, '..', '..', 'tools')   # the repo's tools/ (npc_to_player_anim.py, hand_gap.py)
sys.path.insert(0, TOOLS)
import npc_to_player_anim as N
from hand_gap import load_glb

npc_dir, json_dir, skel_dir, ref_glb = sys.argv[1:5]
SPEED = 3.0      # the NPC dodges play faster than the source clips (they dodge bullets)
FPS = 30.0

SETS = {   # key -> source animset (male)
    'U': 'ma_gang_unarmed_action_combat', 'K': 'ma_gang_knife_action_combat', 'O': 'ma_gang_onehanded_action_combat',
    'T': 'ma_corpo_katana_action_combat', 'M': 'ma_corpo_mantisblades_action_combat', 'D': 'ma_oda_smg_action_combat',
    'SU': 'ma_gang_unarmed_locomotion_combat_sandevistan', 'SK': 'ma_gang_knife_locomotion_combat_sandevistan',
    'SO': 'ma_gang_onehanded_locomotion_combat_sandevistan', 'ST': 'ma_corpo_katana_locomotion_combat_sandevistan',
    'SM': 'ma_corpo_mantisblades_locomotion_combat_sandevistan', 'SD': 'ma_oda_smg_locomotion_combat_sandevistan',
    'SH': 'ma_corpo_handgunboth_locomotion_combat_sandevistan', 'SR': 'ma_corpo_rifle_locomotion_combat_sandevistan',
    'SS': 'ma_corpo_shotgun_locomotion_combat_sandevistan', 'SN': 'ma_corpo_sniper_locomotion_combat_sandevistan',
}
KZ = ['kerenzikov_dodge_left_01', 'kerenzikov_dodge_right_01', 'kerenzikov_dodge_back_01'] + \
     ['kerenzikov_dodge_idle_%02d' % i for i in range(1, 7)]
DASH4 = ['sprint_dash_left', 'sprint_dash_right', 'sprint_dash_front_left', 'sprint_dash_front_right']
DASH_GUN = DASH4 + ['sprint_dash_front_left_02', 'sprint_dash_front_right_02', 'dash_stop_270', 'dash_stop_090']
# weapon group -> [(set, [clips])]; clips missing from a set are skipped
GROUPS = [
    ('unarmed', 'Unarmed / fists / gorilla arms', [('U', KZ), ('SU', DASH4)]),
    ('knife', 'Knife / short blade', [('K', KZ), ('SK', DASH4)]),
    ('blunt', 'Club / bat / hammer / machete', [('O', KZ), ('SO', DASH4)]),
    ('katana', 'Katana / sword', [('T', KZ), ('ST', DASH4)]),
    ('mantis', 'Mantis blades', [('M', KZ), ('SM', DASH4)]),
    ('smg', 'SMG', [('D', KZ), ('SD', DASH4)]),
    ('pistol', 'Pistol / revolver', [('SH', DASH_GUN)]),
    ('rifle', 'Rifle / LMG', [('SR', DASH_GUN)]),
    ('shotgun', 'Shotgun', [('SS', DASH_GUN)]),
    ('sniper', 'Sniper / precision rifle', [('SN', DASH_GUN)]),
]
# fixed windows (source seconds) where the auto cut doesn't fit: whole dashes, the mantis / Oda flips
FIXED = {('M', 'kerenzikov_dodge_left_01'): (0.0, 0.9), ('M', 'kerenzikov_dodge_back_01'): (0.0, 1.0),
         ('D', 'kerenzikov_dodge_back_01'): (0.0, 1.0)}

def full_window(js, binc, anim, nodes, idx, max_len=1.3):
    """the whole dodge: from just before the hips drop to when V is back up (standing height again, or the top
    before a second lunge), so the clip ends in a pose that blends into standing without a pop"""
    dur = max(N.accessor(js, binc, s['input'])[-1][0] for s in anim['samplers'])
    ts = [k / FPS for k in range(int(dur * FPS) + 1)]
    ys = [N.sample(js, binc, anim, nodes, t)[0][idx['Hips']][1] for t in ts]
    stand = ys[0]
    k0 = next((k for k, y in enumerate(ys) if y <= stand - 0.03), 0)
    start = max(0.0, ts[k0] - 0.05)
    # first lunge's low point: follow the drop, stop once V has come 70 % of the way back up
    lo = k0
    for k in range(k0, len(ys)):
        if ys[k] < ys[lo]: lo = k
        elif ys[k] > ys[lo] + 0.7 * (stand - ys[lo]): break
    low = ys[lo]
    end_k = len(ys) - 1
    for k in range(lo + 1, len(ys)):
        if ys[k] >= stand - 0.04: end_k = k; break
        if k + 1 < len(ys) and ys[k] >= ys[k + 1] and ys[k] > low + 0.6 * (stand - low): end_k = k; break
    end = min(ts[end_k], start + max_len)
    return start, max(end, start + 0.3)

def root_path(meta):
    me = (meta.get('motionExtraction') or {}).get('Data')
    if not me: return None
    b = bytes(me.get('posKeysData') or [])
    ks = [struct.unpack_from('<Ifff', b, i) for i in range(0, len(b) - 15, 16)]
    if not ks: return None
    dur = meta['duration']
    return [(min(k[0] / 65535 * dur, dur) if k[0] > 1 else 0.0, k[1], k[2]) for k in ks]

def root_at(path, t):
    if path is None: return (0.0, 0.0)
    prev = path[0]
    for p in path:
        if p[0] >= t:
            if p[0] == prev[0]: return (p[1], p[2])
            f = (t - prev[0]) / (p[0] - prev[0])
            return (prev[1] + (p[1] - prev[1]) * f, prev[2] + (p[2] - prev[2]) * f)
        prev = p
    return (path[-1][1], path[-1][2])

cache = {}
def source(key):
    if key not in cache:
        name = SETS[key]
        js, binc = load_glb(os.path.join(npc_dir, name + '.anims.glb'))
        meta = {}
        def walk(o):
            if isinstance(o, dict):
                if o.get('$type') == 'animAnimation': meta[o['name']['$value']] = o
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(json.load(open(os.path.join(json_dir, name + '.anims.json'))))
        cache[key] = (js, binc, {n.get('name'): i for i, n in enumerate(js['nodes'])}, {a['name']: a for a in js['animations']}, meta)
    return cache[key]

SET_NAMES = {'U': 'unarmed', 'K': 'knife', 'O': 'one-handed', 'T': 'katana', 'M': 'mantis blades', 'D': 'Oda SMG'}
def label(key, clip, dx, dy):
    if clip.startswith('kerenzikov_dodge_idle_'): name = 'Kerenzikov lunge ' + clip[-2:]
    elif clip.startswith('kerenzikov_dodge_'): name = 'Kerenzikov ' + clip.split('_')[2]
    elif clip.startswith('sprint_dash_'): name = 'Sandevistan dash ' + ' '.join(clip.split('_')[2:])
    elif clip.startswith('dash_stop_'): name = 'Sandevistan stop ' + ('right' if clip.endswith('090') else 'left')
    else: name = clip
    d = (dx * dx + dy * dy) ** 0.5
    return name + (' (in place)' if d < 0.3 else ' (%.1f m)' % d)

clips = []
for gid, gname, parts in GROUPS:
    for key, names in parts:
        js, binc, idx, anims, meta = source(key)
        for clip in names:
            if clip not in anims: continue
            if (key, clip) in FIXED: t0, t1 = FIXED[(key, clip)]
            elif clip.startswith('kerenzikov'):
                # whole dodge incl. recovery; never shorter than the drop-only cut (shallow clips barely dip)
                t0, t1 = full_window(js, binc, anims[clip], js['nodes'], idx)
                t1 = max(t1, N.auto_window(js, binc, anims[clip], js['nodes'], idx)[1])
            elif clip.startswith('sprint_dash'):
                # whole clip minus the push-off crouch at its start (hips low, legs bunched: read as V curling to
                # the ground on every dash start, 0.9.9 test): start once the hips are 6 cm above that crouch
                t1 = meta[clip]['duration']
                y0 = N.sample(js, binc, anims[clip], js['nodes'], 0.0)[0][idx['Hips']][1]
                t0 = 0.0
                for k in range(int(t1 * FPS)):
                    if N.sample(js, binc, anims[clip], js['nodes'], k / FPS)[0][idx['Hips']][1] >= y0 + 0.06:
                        t0 = k / FPS; break
            else: t0, t1 = 0.0, meta[clip]['duration']   # Sandevistan stops: whole clip
            path = root_path(meta[clip])
            base = root_at(path, t0)
            dur = (t1 - t0) / SPEED
            n = max(2, int(round(dur * FPS)) + 1)
            rm = []   # root motion relative to the start, in game time (x right, y forward)
            for k in range(n):
                tg = min(k / FPS, dur)
                p = root_at(path, t0 + tg * SPEED)
                rm.append((round(tg, 3), round(p[0] - base[0], 3), round(p[1] - base[1], 3)))
            dx, dy = rm[-1][1], rm[-1][2]
            clips.append(dict(group=gid, key=key, clip=clip, t0=round(t0, 3), t1=round(t1, 3), dur=round(dur, 3),
                              dx=dx, dy=dy, rm=rm, label=label(key, clip, dx, dy)))

json.dump(clips, open(os.path.join(HERE, 'variants.json'), 'w'), indent=1)

# CET data
lua = ['-- generated by wolvenkit/NpcDodgeDash/build_library.py',
       '-- groups: weapon groups (id, name). clips[n] = variant n (animset ndm_p?a_vNNN, wrapper ndm_vNNN):',
       '-- group, id (source set/clip), label, dur (s in game), x / y = travel (m, x right, y forward),',
       '-- rm = root motion curve {t, x, y} relative to the clip start, in game time', 'return {', '  groups = {']
for gid, gname, _ in GROUPS:
    lua.append('    { id = "%s", name = "%s" },' % (gid, gname))
lua += ['  },', '  clips = {']
for c in clips:
    rm = ', '.join('{%.3f,%.3f,%.3f}' % r for r in c['rm'])
    lua.append('    { group = "%s", id = "%s/%s", label = "%s", dur = %.3f, x = %.3f, y = %.3f, rm = { %s } },'
               % (c['group'], c['key'], c['clip'], c['label'], c['dur'], c['dx'], c['dy'], rm))
lua += ['  },', '}']
lua_p = os.path.join(HERE, '..', '..', 'bin', 'x64', 'plugins', 'cyber_engine_tweaks', 'mods', 'NpcDodgeDash', 'clips.lua')
open(lua_p, 'w', newline='\n').write('\n'.join(lua) + '\n')

# libraries: one clip per variant, as vNNN_fpp_dodge_front (the splitter adds the other names)
npc_args = []
for k in SETS:
    npc_args += ['--npc', '%s=%s' % (k, os.path.join(npc_dir, SETS[k] + '.anims.glb'))]
specs = ['v%03d_fpp_dodge_front=%s/%s:%.3f:%.3f:%.2f' % (i + 1, c['key'], c['clip'], c['t0'], c['t1'], SPEED)
         for i, c in enumerate(clips)]
for body, skel, extra in (('pma', 'tpp_pma_locomotion.anims.glb', []), ('pwa', 'tpp_pwa_locomotion.anims.glb', ['--rot-only'])):
    # kept out of source/raw (WolvenKit's import lists every glb there): move into source/raw/ndm/anims to import
    out = os.path.join(HERE, 'library_glb', 'ndm_%s_library.anims.glb' % body)
    cmd = [sys.executable, '-I', os.path.join(TOOLS, 'npc_to_player_anim.py'), os.path.join(skel_dir, skel), ref_glb, out] + extra + npc_args + specs
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(body, 'exit', r.returncode, (r.stdout.strip().splitlines() or [''])[-1], r.stderr[-800:])
print(len(clips), 'clips')
for gid, gname, _ in GROUPS:
    g = [c for c in clips if c['group'] == gid]
    print('%-8s %2d: %s' % (gid, len(g), ', '.join('%s %.2fs' % (c['label'], c['dur']) for c in g)))
