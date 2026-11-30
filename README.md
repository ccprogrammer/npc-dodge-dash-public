# NPC Dodge Dash

Cyberpunk 2077 add-on for **Complete Third-person Overhaul (CTO)**: V dodges and dashes like the Kerenzikov and
Sandevistan NPCs, in third person, with the NPCs' own animations, movement and glitch effects.

Version 1.2.0. Built and tested against CTO 1.0.3 (the "1.2.1 / 2.5" test builds as well). See the
[Changelog](#changelog).

## In short

- **Hold** the dodge key (Mouse 5 / B, or RB): hits that land while you hold it do no damage and V dodges like a
  Kerenzikov NPC. Each dodge uses 1 Kerenzikov charge (charges = Technical Ability, shown on the HUD).
- **Tap** it: a Sandevistan dash where you steer; keep tapping to chain. Left / right / back use Kerenzikov side and
  back dodges. Each dash costs stamina (forward 1.25x, sides / back 1x the game's dodge).
- **Needs:** CTO, ArchiveXL, Cyber Engine Tweaks, Input Loader, redscript; a Kerenzikov for the hold dodge and a
  Sandevistan for the tap dash.
- **Settings:** CET overlay, window "NPC Dodge Dash" (keys, animations per weapon, glitch effect, options).
- **Install / update** with the game closed. Not together with Sandevistan Dodge.

Contents: [In short](#in-short) · [Features](#features) · [Requirements](#requirements) · [Install](#install--update--uninstall) ·
[Controls](#controls) · [Charge, stamina and hits](#kerenzikov-charge-stamina-and-hits) ·
[Settings](#settings-reference) · [Known issues](#known-issues-and-limitations) · [How it works](#how-it-works) ·
[Development](#development-guide) · [Contributing](#contributing) · [Changelog](#changelog)

---

## Features

- **Kerenzikov Dodge (hold the dodge key).** While the key is held, every bullet or melee hit that lands does no
  damage and V dodges with an NPC Kerenzikov lunge. Under a barrage the dodges chain at a steady pace (each plays at
  least 0.2 s; hits in between are queued). A "keep dodging" mode (for testing) dodges continuously while held.
  Dodges play at 0.8x speed. V can't shoot during a dodge or a dash.
- **Sandevistan Dash (tap the dodge key).** A fast NPC dash toward the stick / WASD direction, 4.8 m, following the
  dash animation's own speed curve. Keep tapping to chain dashes (a tap during a dash is buffered and starts the next
  one as the current one ends). When the stick is held at the end, the dash carries into a run.
- **Directional dash lists.** Forward taps use the Sandevistan dash picks; left / right / back taps use their own
  lists of NPC Kerenzikov side / back dodges, either only while aiming or always.
- **Run in sequence.** Per weapon: chained taps play the picked forward dashes in list order instead of by direction.
- **Works everywhere:** standing, moving, crouched, sliding and aim-walking; unarmed or with any weapon (every
  move plays as a full-body animation in CTO's dash slot, so a gun in hand doesn't pull the arms).
- **No shooting** during a dodge or a dash. Optional: **no Kerenzikov slow motion** on dashes, so you can dash while
  aiming without the game's Kerenzikov firing.
- **Per-weapon animation picks.** Every weapon type (unarmed, knife, blunt, katana, mantis blades, SMG, pistol, rifle,
  shotgun, sniper) has its own picks, from every NPC set; copy / paste between weapons.
- **First person.** A tap is the same chainable dash (no animation). Holding the key is "Kerenzikov mode": hits are
  dodged with no animation, each showing the glitch.
- **Kerenzikov charge on the HUD** next to the Sandevistan: the equipped Kerenzikov's icon, its charge bar (red while
  locked) and the dodge key. The Kerenzikov's and the Sandevistan's tooltips say what they unlock.
- **Glitch effects:** the NPC Kerenzikov glitch, the MaxTac Sandevistan blur, the NPC Sandevistan afterimage, or none.
- **Share settings** with other players as files or clipboard text.

## Requirements

- Complete Third-person Overhaul (CTO) - the third-person part needs it
- ArchiveXL, Cyber Engine Tweaks, Input Loader, redscript (and their requirements: RED4ext, TweakXL)
- A **Kerenzikov** for the hold dodge, a **Sandevistan** for the tap dash (without one, that part stays vanilla)
- Optional: Automatic Third Person Walk Toggle ("Walk while holding" goes through it; works without it)
- Not together with "Sandevistan Dodge" (both use the dodge key)

## Install / update / uninstall

**Install:** install the release zip with a mod manager, or copy its `archive`, `bin` and `r6` folders into the game
folder. **Update:** with the game closed (the archive is locked while the game runs).

**Uninstall:** remove it in the mod manager, or delete:

- `archive/pc/mod/NpcDodgeDash.archive` and `NpcDodgeDash.archive.xl`
- `bin/x64/plugins/cyber_engine_tweaks/mods/NpcDodgeDash/` (also holds your `config.json` and shared files)
- `r6/input/!NpcDodgeDash.xml`
- `r6/scripts/NpcDodgeDash/`

After changing only `init.lua` / `clips.lua`, CET's **Reload all mods** is enough. A new archive,
`.archive.xl`, input `.xml` or `.reds` file needs a game restart.

## Controls

- **Controller:** "Use RB / R1 for dodge" on = RB is the dodge key, and grenade / gadget, throw body and the quickhack
  panel move to B (the HUD grenade slot then shows B). Off (default) = the game's own layout; the mod uses B.
- **Keyboard / mouse:** Mouse 5 by default. In the window click **Press a key** and press any key or mouse button
  (letters, numbers, F1-F12, modifiers, arrows, punctuation, numpad, Mouse 4 / 5 / middle), or **None**. The key keeps
  its normal game action too, so pick a free one.
- **Hold** (longer than 0.2 s) = Kerenzikov Dodge; **tap** = Sandevistan Dash.

## Kerenzikov charge, stamina and hits

- Each dodge uses **1 Kerenzikov charge**. V has as many charges as his **Technical Ability**, refilling 1 per second,
  starting 1 s after the last dodge. Empty = the icon turns red and dodging is locked until it's full again (refilling
  2 per second then); meanwhile hits land. In first person, hits within 0.3 s of each other share one charge.
- Each dash costs **stamina**, measured against the game's dodge (its dodge-cost perks apply): **forward 1.25x**,
  **left / right / back 1x** (by the dash's direction: more sideways or back than forward = side). No stamina, no dash.
- **Dodged:** bullets (projectiles and instant hits), thrown knives, melee, monowire, guard breaks.
  **Not dodged:** explosions and blast waves, burning / poison / shock over time, quickhacks, scripted kills.
  Letting go of the key = hits land again.

## Settings reference

CET overlay, window "NPC Dodge Dash". Defaults in brackets.

**General**
- Enabled [on].
- Use RB / R1 for dodge (controller) [off]; Key (keyboard / mouse) [Mouse 5].
- Dodge when: only when hit while held [default], or keep dodging while held.
- Kerenzikov charge readout (charges now / Technical Ability).
- Walk while holding the dodge key [off].
- Glitch effect: Kerenzikov [default], MaxTac, Sandevistan or None.
- Glitch while holding the dodge key: third person [off], first person [on].
- Reset all to default (two clicks; shared files are kept).
- Share all settings: export to `share_<name>.json` in the mod folder, import / delete the shared files found there,
  or copy all / paste all as text. A shared file holds every setting and every animation pick.

**Animations for:** the weapon whose picks the two sections below edit (the one V holds now, or any other).

**Kerenzikov Dodge** (hold): the in-place Kerenzikov lunges of every NPC set, with All / None and Copy / Paste
animations between weapons [every weapon: the Unarmed NPC lunges 02 and 04 and the One-handed NPC lunges 01-05].

**Sandevistan Dash** (tap):
- Sandevistan dash on tap [on] (off = every tap is the game's normal dodge).
- No Kerenzikov slow motion on dashes [on]: the game's Kerenzikov (it fires when you dodge with a gun aimed, or
  aim right after) never starts on these dashes, so you can dash while aiming freely. Hold dodges never start it.
- Left / right / back lists: only while aiming, or always [default].
- Copy dashes / Paste dashes: the whole tap setup of the weapon (all four lists and Run in sequence).
- **Forward**: Sandevistan dash clips of every NPC set, with All / None and Run in sequence [on] [every weapon: the
  Knife NPC's left / right dashes]. Also used for left / right / back when those lists don't apply or have nothing
  ticked.
- **Left / Right / Back**: the NPC Kerenzikov dodge for that way, one per NPC set, with All / None / Default [the
  Unarmed NPC's].

Settings are saved in `bin/x64/plugins/cyber_engine_tweaks/mods/NpcDodgeDash/config.json`.

## Known issues and limitations

- **First-use T-pose** in crowded areas: an animation set the game hasn't streamed in yet shows a T-pose for a frame.
  The mod preloads the picked sets a few seconds after loading and on weapon / pick changes (stand still briefly).
- **The Kerenzikov glitch doesn't cover V's back** from the third-person camera: it's a distortion plane in front of
  the body (as on NPCs, who are seen from the front).
- **CTO coupling:** the mod reads CTO's published state and drives one of its graph inputs (see How it works). A CTO
  update that renames those can turn the third-person part off (the console then says the state isn't published).
- **Female V:** the clips are male NPC animations played rotation-only on the female body.

## Lessons learned (read before debugging)

Every entry cost hours. Add to this list whenever a bug turns out to have a cause nobody expected.

- **Gun "hand jank" = the move played in the game's graph, not CTO's full-body slot** (fixed in 1.2.0). With a gun
  drawn the arms fought the animation and the hand kept pulling to the middle (the two-handed grip); unarmed was
  smooth. Cause: CTO hands a ground dodge to the game's own graph when its option "Ground dodge: CTO's dash clip"
  (`dashChaoCto`) is off, and with a gun while aiming, within 0.6 s of a shot or reloading. In the game's graph the
  weapon upper-body layer runs on top of our clip. Fix: `K.takeCtoDash` (in `init.lua`) takes CTO's dash slot for
  every one of our moves (CTO state `puroUma = "dash"`, graph input `ctpp_puro = 22`) and `releaseCtoDash` gives it
  back. **First check which layer a move plays in** (`K.TRACE = true`: each dash line shows `CTO pure dash/22` or
  `CTO game/0`) before touching animations or arms.
  The same fix also ended the **body curl at dash starts / ends** (confirmed by the user 2026-11-30): in the game's
  graph its own crouch-dodge, landing and leg layers blended into our clip. The earlier partial fixes (blocking the
  switches to Fall / Crouch, clearing the crouch-dodge flags, `K.crouchGuard`) each closed one of those doors; they
  stay as safety nets, but the real cause was the layer.
  Dead ends on the way (all removed before 1.2.0, in git history if ever needed): gun versions of the clips with
  V's arms from CTO's pistol animation (a `--arms` retarget option in `tools/npc_to_player_anim.py` is what is left;
  never ship data made from CTO's animations without the CTO author's permission); pausing CTO Motion's weapon arm
  passes and Weapon Fit during our moves; resetting CTO's Weapon Fit; CTO's 360 movement on / off. None of them
  touch that layer.
- **Nothing happens while crouched (no dash, no dodge)** = the game has several doors into the dodge state, and we
  only hooked one. Standing / walking / running: `DodgeDecisions.EnterCondition`; crouched: `CrouchDecisions.ToDodge`;
  sliding: `SlideDecisions.ToDodge`; aim-walking: `AimWalkDecisions.ToDodge` (vanilla needs the dash perk there). The
  crouched states never ask `EnterCondition`. Fix: all four go through `dodgeEntry` in `init.lua`; a move started
  crouched plays to its end before V drops back into the crouch (`DodgeDecisions.ToCrouch`). Found with `debug =
  true`: the key presses arrived (locomotion 1 = crouch) but no "enter check" line followed. **When a move doesn't
  start in some situation, first check which state V is in and which transition the game uses from there.**
- **Every key press handled several times** = `RegisterInputListener` adds a listener on every call (init, each game
  load, key change); `listen()` now unregisters first.
- **V pulled back toward the dash start** = our braking push landed after the game's own speed clamp as the dodge
  state ended (velocity flipped to -3..-8 m/s for 0.1 s). Fix: no braking impulse in a move's last 0.06 s
  (`K.NO_BRAKE_LAST`). The trace's position samples (`K.TRACE`) showed it; videos alone could not tell it from the
  player steering back.
- **T-pose** = an animation set that isn't loaded yet, or two of our sets on at once. Preload new picks (PW), wait
  time AND frames (`setReady`), never switch sets inside a chain when a slot flip can do it.
- **Script doesn't load after an edit**: more than 200 file-level locals, or a tool turned `"\n"` inside a Lua string
  into a real line break. Run `tools/luacheck.py`.
- **"Failed" WolvenKit imports**: the import lists every glb in `source/raw`; a glb without its template `.anims`
  in `source/archive` fails. Keep only the glbs you mean to import there (libraries live in `library_glb/`).
- **Install with the game closed** after an archive change, and check the files really changed (a mod manager deploy
  or a running game can leave the old archive in place while the new script expects new sets).

## How it works

### Animation sets and wrappers
The game can't play an arbitrary clip on the player from a script. So every NPC clip was **retargeted onto V's rig**
and packed as its **own animation set** (`ndm\anims\ndm_pma_vNNN.anims` male, `ndm_pwa_vNNN.anims` female), holding
that one clip under every name CTO's graph asks for during a dodge (`fpp_dodge_front/left/right/back`, `ctpp_p_dash`,
`ctpp_p_x2` and their `_v112` aliases). `NpcDodgeDash.archive.xl` adds every set to V's four player entities behind two
animation-wrapper variables, `ctpp_on` (CTO third person) and `ndm_vNNN`, at priority 85 (CTO's own sets are 100-199).

To play clip N the script switches wrapper `ndm_vNNN` on, starts a real game **dodge state**, and CTO plays its
"dash" slot, where the graph now finds our clip. Rules: only **one** of our sets on at a time (two = a T-pose frame),
and only around our own moves (a set left on answers CTO's other lookups with dodge poses). A set must have been on
for 0.08 s and 4 frames before a move uses it.

### The script (`bin/.../NpcDodgeDash/init.lua`)
The top of the file has a full map of it. In short:
- **Input:** `PlayerPuppet.OnAction` on the picked keys (from `r6/input/!NpcDodgeDash.xml`, one action per bindable
  key) separates holds from taps.
- **Hits:** `DamageSystem.ProcessDodge` flags bullet / melee hits on V as dodged (no damage) and asks for a dodge.
- **Starting a move:** `DodgeDecisions.EnterCondition` is overridden; `ourAnimationDue` picks a clip and returns true
  once its set is ready. The game's own dodge rules are kept where they make sense (aiming without the perk, etc.).
- **CTO's slot:** every move plays in CTO's full-body dash slot, taken by the mod when CTO would hand it to the
  game (see Lessons learned: the gun layer).
- **Movement:** the clips don't move V. Every frame of the dodge state the script sets the state's `impulse`
  (target velocity minus current velocity). Kerenzikov dodges blink their distance in 0.1 s and stand; dashes follow
  their clip's root-motion curve stretched to 4.8 m along the stick; no braking push in a move's last 0.06 s (it
  landed after the game's own speed clamp and threw V back).
- **Chains:** leaving and re-entering the dodge state costs ~0.5 s, so the next clip starts *inside* the running state
  (`restartStep`): flip CTO's pure slot dash (22) / x2 (29) so the same set plays its partner clip, replay the same
  clip, or (last resort) switch sets.
- **Holding the state:** `DodgeDecisions.ToStand/ToCrouch/ToSlide/ToFall` keep it until the clip ends; CTO's one-shot
  dash slot is held and released (`releaseCtoDash`); the Reflexes perk's leap, the vanilla Kerenzikov slow-mo for
  hold dodges, crouch dodges and the game's dodge sound / stamina are kept out of ours.
- **Effects:** the archive patches V's entity with a component `ndm_fx` (`ndm\fx\ndm_fx_patch.ent`) holding silent
  copies of the NPC glitch effects; the script starts them with `StartEffectEvent` and plays one glitch sound.
- **HUD and tooltips** (`r6/scripts/NpcDodgeDash/*.reds`): `NpcDodgeDashKzHud.reds` adds a copy of the game's
  cyberware slot for the Kerenzikov charge; `NpcDodgeDashHint.reds` points the grenade prompt at B in the RB layout;
  `NpcDodgeDashTooltip.reds` writes the cyberware tooltips.

### CTO fields the mod relies on
`GetMod("CompleteThirdPersonOverhaul").state`: `on`, `puroUma`, `puroAtual`, `puroUmaDur`, `puroUmaDesde`, `clock`;
the graph input `ctpp_puro` (slot select, set with `AnimationControllerComponent.SetInputFloat`);
`GetMod("CompleteThirdPersonOverhaul_Motion").walkOn`. Everything is read inside `pcall`.
The mod also WRITES CTO's pure-slot state: every move of ours plays in CTO's full-body dash slot (slot 22, or x2 = 29
in chains). If CTO handed the dodge to the game, `K.takeCtoDash` sets `puroUma = "dash"`, `puroUmaDesde`,
`puroUmaDur`, `puroAtual = 22` and `ctpp_puro = 22` (CTO then holds the slot by its own rule); during the move
`puroUmaDesde` is refreshed every frame; `releaseCtoDash` ends it (`puroUmaDur = 0`, or slot back to 0 if we took it).

## Development guide

### Repository layout
- `bin/`, `archive/`, `r6/` - the mod as installed into the game folder.
  - `bin/.../NpcDodgeDash/clips.lua` - generated clip table (one entry per animation set).
  - `bin/.../NpcDodgeDash/keys.lua` - generated list of bindable keys.
- `wolvenkit/NpcDodgeDash/` - WolvenKit project:
  - `build_library.py` - builds the clip library glbs (`library_glb/`) and `clips.lua` / `variants.json`;
  - `source/archive/ndm/anims/` - the per-set `.anims` files that get packed; `source/archive/ndm/fx/` - effects;
  - `imported_library/` - the last imported libraries (kept as import templates);
  - `variants.json`, `partners.json` - build data.
- `tools/` - retargeting and post-processing scripts (Python 3, run with `python -I`):
  - `npc_to_player_anim.py` - retargets NPC clips (glb) onto V's skeleton; `--rot-only` for female V; `--arms
    <glb>:<clip>` takes the arms from a player clip (gun versions);
  - `split_anim_library.py` - splits an imported library into one `.anims` per set, with the alias clip names;
  - `add_partners.py` - puts each clip's chain partner under `ctpp_p_x2`;
  - `strip_foley.py` - removes the dodge whoosh event;
  - `make_silent.py`, `build_kzb.py`, `add_trails.py` - effect builders; `make_input_xml.py` - input xml + keys.lua;
  - `luacheck.py` - quick structure check of `init.lua` (blocks, brackets, file-level local count).
- `best_versions/` - known-good snapshots.

### Tools you need
WolvenKit (GUI for importing animations from glb; the CLI for convert / pack / export), Python 3, Cyber Engine
Tweaks (its console and `scripting.log` show this mod's messages), and the game's NPC animation sets exported to glb +
JSON with the WolvenKit CLI (`export` / `convert s`) as inputs for `build_library.py`.

### Changing the script
Edit `init.lua`, run `python -I tools/luacheck.py <init.lua>` (keep the file-level local count under 190; Lua's limit
is 200 and CET then refuses to load the file), copy it into the game and **Reload all mods**. Check
`bin/x64/plugins/cyber_engine_tweaks/scripting.log` for `[NPC Dodge Dash]` errors. `local debug = true` at the top
prints traces; `K.TRACE = true` prints each tap dash's position samples.

### Rebuilding the clip library
1. `python -I wolvenkit/NpcDodgeDash/build_library.py <npc glb dir> <npc json dir> <player skeleton glb dir>
   <ctpp_exploration.anims.glb>` - writes `library_glb/ndm_p?a_library.anims.glb`, `variants.json`, `clips.lua`.
2. Move the two glbs into `source/raw/ndm/anims/`, put the import templates from `imported_library/` into
   `source/archive/ndm/anims/`, and import both glbs in the WolvenKit GUI (default settings, "Use existing file").
3. `convert s` the imported libraries to JSON, then `add_partners.py`, `strip_foley.py`, and `split_anim_library.py`
   with the aliases `fpp_dodge_left/right/back=fpp_dodge_front ctpp_p_dash=fpp_dodge_front
   ctpp_p_dash_v112=fpp_dodge_front ctpp_p_x2=fpp_dodge_front ctpp_p_x2_v112=ctpp_p_x2`; `convert d` the results
   into `source/archive/ndm/anims/`; move the libraries back out (to `imported_library/` and `library_glb/`).
4. One `archive.xl` entry per set and player entity (4 per set). Pack `source/archive` (copied into a folder named
   `NpcDodgeDash`) with the WolvenKit CLI `pack`, and install archive, xl and `clips.lua` **together**: a script that
   names sets the archive doesn't have plays T-poses, and a missing set is an ArchiveXL error.

### Testing checklist
Unarmed and with a gun; standing and moving; hold dodges under fire (chains), taps and tap chains in all four
directions, aiming and not; first person; a crowded area (T-pose); female V; low stamina / empty Kerenzikov charge.
Record a video; frame grids (`ffmpeg ... -vf fps=20,tile=6x6`) make arm / pose problems easy to see.

## Contributing

Issues and pull requests are welcome, especially on the pistol arms. Please:
- read the header of `init.lua` (architecture and the rules learned the hard way) before changing move timing or
  animation-set switching;
- keep CTO access inside `pcall` and never change CTO's files;
- put new tuning constants into the `K` table (local count);
- test in game and describe what you tested (see the checklist).

## Changelog

**1.2.0** (1.1.0 was never published; its changes are part of this one)
- Sandevistan Dash: Forward / Left / Right / Back lists per weapon. Left / Right / Back use the NPC Kerenzikov side /
  back dodges, only while aiming or always. Run in sequence (chained taps play the picked dashes in list order). Copy /
  paste covers the whole tap setup.
- Every move now plays in CTO's full-body slot: no more gun "hand jank" (the hands pulled to the grip) and no more body
  curl at dash starts / ends, whatever CTO's "Ground dodge" option is set to.
- Dashes and dodges work while crouched, sliding and aim-walking.
- Dash ends: no pull back toward the start; dashes let go a little early and carry into a run when you steer.
- Dash stamina: forward 1.25x the game's dodge, left / right / back 1x (was 1.5x).
- Kerenzikov dodges: in-place lunges only, played at 0.8x. No shooting during a dodge or a dash.
- Option: no Kerenzikov slow motion on dashes (dash while aiming without triggering it).
- New defaults (left / right / back lists always, Run in sequence on, no Kerenzikov slow motion on dashes on, walk
  while holding off, first-person hold glitch on, new default animation picks).
- Newly ticked animations are preloaded (first-use T-pose); each key press handled once.
- Window: "Kerenzikov Dodge" / "Sandevistan Dash" sections, counters on every list.
- Documentation for contributors (README, code comments), Lessons learned.

**1.0.2** - holocall fix, dash curl fix, first-person hold glitch option, new defaults.
**1.0.1** - review fixes; explosions hit again. **1.0.0** - first release.

## Credits

NPC animations and effects: CD PROJEKT RED (Cyberpunk 2077). Complete Third-person Overhaul and its VMotion plugin:
the CTO team. Tools: WolvenKit, ArchiveXL, TweakXL, Cyber Engine Tweaks, Input Loader, redscript.

Lubianca Samora
lubianca.samora@gmail.com
