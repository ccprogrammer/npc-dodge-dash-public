# NPC Dodge Dash

Cyberpunk 2077 add-on for **Complete Third-person Overhaul (CTO)**: V dodges and dashes like the Kerenzikov and
Sandevistan NPCs, in third person, with the NPCs' own animations, movement and glitch effects.

Version 1.7.1. Built and tested against CTO 1.0.3 (the "1.2.1 / 2.5" test builds, last checked: build "v14
2026-11-30 game 2.5"). See the [Changelog](#changelog) and, after a CTO update, the
[CTO dependency reference](#cto-dependency-reference-check-this-after-every-cto-update).

## In short

- **Hold** the dodge key (Mouse 5 / B, or RB): hits that land while you hold it do no damage and V dodges like a
  Kerenzikov NPC. Each dodge uses 1 Kerenzikov charge (charges = Technical Ability, shown on the HUD). Optional:
  a different animation list per stick direction, and a short snap toward where you steer on every dodge.
- **Tap** it: a Sandevistan dash where you steer; keep tapping to chain. Left / right / back use Kerenzikov side and
  back dodges. Each dash costs the game's normal dodge stamina.
- **Needs:** CTO, ArchiveXL, Cyber Engine Tweaks, Input Loader, redscript; a Kerenzikov for the hold dodge and a
  Sandevistan for the tap dash.
- **Settings:** CET overlay, window "NPC Dodge Dash" (keys, animations per weapon, glitch effect, options).
- **Install / update** with the game closed. Not together with Sandevistan Dodge.

Contents: [In short](#in-short) · [Features](#features) · [Requirements](#requirements) · [Install](#install--update--uninstall) ·
[Controls](#controls) · [Charge, stamina and hits](#kerenzikov-charge-stamina-and-hits) ·
[Settings](#settings-reference) · [Known issues](#known-issues-and-limitations) · [How it works](#how-it-works) ·
[CTO dependencies](#cto-dependency-reference-check-this-after-every-cto-update) · [Development](#development-guide) · [Contributing](#contributing) · [Changelog](#changelog)

---

## Features

- **Kerenzikov Dodge (hold the dodge key).** While the key is held, every bullet or melee hit that lands does no
  damage and V dodges with an NPC Kerenzikov lunge. Under a barrage the dodges chain at a steady pace (each plays at
  least 0.2 s; hits in between are queued). **Play dodge animation when holding** makes V dodge the whole time the
  key is held, jumping from one animation to the next at the "Next animation after" pace (a barrage look); those
  dodges are free, only a hit that lands uses Kerenzikov charge. With it on, hits don't cut to the next animation
  (they're dodged, the hold pace alone moves the chain on).
  Dodges play at 0.8x speed. V can't shoot during a dodge or a dash.
- **Varied dodges.** Every dodge picks at random from the ticked animations, each with the same chance, and never
  the one that just played (as long as two or more are ticked), also inside a chain under fire.
- **Directional dodge (option).** Push the stick / WASD up, left, right or down while dodging and the animation comes
  from that direction's own list. No direction pushed = any ticked animation from any list (No direction + all
  four); a pushed direction with nothing ticked uses the "No direction" list.
- **Dodge movement (option).** Dodge in place; Move when dodge = every in-place dodge snaps V 0.5 m toward where
  you push the stick when the dodge starts (stick not pushed = in place); Auto move when dodge = each animation
  snaps V 0.5 m its own way (Left / Right / Forward / Back, set beside its checkbox, per weapon), whatever the stick
  does. Dodges that travel on their own keep their own move (in Auto: unless a way is set).
- **Sandevistan Dash (tap the dodge key).** A fast NPC dash toward the stick / WASD direction, 4.8 m, following the
  dash animation's own speed curve. Keep tapping to chain dashes (a tap during a dash is buffered and starts the next
  one as the current one ends). When the stick is held at the end, the dash carries into a run.
- **Directional dash lists.** Forward taps use the Sandevistan dash picks; left / right / back taps use their own
  lists, picked from every NPC Kerenzikov clip (the same choice as the hold dodge), either only while aiming or
  always. With an in-place animation (a lunge) a left / right / back dash snaps V 2.5 m where the stick points;
  animations that move keep their own dash.
- **Dash speed** slider: faster or slower tap dashes (same distance).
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
- **Glitch effects** (one for dodges, one for dashes): the NPC Kerenzikov glitch, the MaxTac Sandevistan blur, the NPC
  Sandevistan afterimage, the cyberspace teleport glitch, or none.
- **Share settings** with other players as files.
- **Debug log** for bug reports (T-poses and the like).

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
- Each dash costs **stamina**: the game's normal dodge cost (its dodge-cost perks apply), any direction. No stamina,
  no dash.
- **Dodged:** bullets (projectiles and instant hits), thrown knives, melee, monowire, guard breaks.
  **Not dodged:** explosions and blast waves, burning / poison / shock over time, quickhacks, scripted kills.
  Letting go of the key = hits land again.

## Settings reference

CET overlay, window "NPC Dodge Dash". Defaults in brackets.

**General**
- Enabled [on].
- Advanced [off]: shows every other setting; off, the window has only Enabled and Advanced.
- Debug log [off]: a very detailed log (every animation-set switch, every CTO slot change, every move start / end
  and one line per frame around them, with warnings for known T-pose causes), appended to `NpcDodgeDash_debug.log`
  in the mod's folder until you press Clear. Opening the CET overlay writes a marker line.
- Share all settings (right under Debug log): export to `share_<name>.json` in the mod folder, import / delete the
  shared files found there. A shared file holds every setting and every animation pick.
- Reset all to default (two clicks; shared files are kept).
- Use RB / R1 for dodge (controller) [off]; Key (keyboard / mouse) [Mouse 5].
- Play dodge animation when holding dodge button [on]: V keeps dodging while the key is held (free; each hit that
  lands still uses 1 charge; hits are dodged but don't cut to the next animation, the timer below does). Off:
  holding only dodges hits, each hit chaining the next dodge.
  - Next animation after [0.23 s, 0.08-0.60 s]: how long each held dodge plays before the next one cuts in.
- Walk while holding the dodge key [on].
- Glitch effect (dodge): Kerenzikov [default], MaxTac, Sandevistan, Cyberspace or None.
- Glitch effect (dash): Kerenzikov [default], Same as dodge, or any of the above.
- Glitch size [100%] (25-200%): how big the glitch is around V (sent to our effect copies as `ndm_size`).
  Kerenzikov, MaxTac and Sandevistan; Cyberspace is the game's own effect file and keeps its size.
- Glitch while holding the dodge key: third person [off], first person [on].

**Animations for:** the weapon whose picks the two sections below edit (the one V holds now, or any other).

**Kerenzikov Dodge** (hold):
- Tap while aiming without moving to activate Kerenzikov [on]: aiming a gun, a TAP of the dodge key (not a hold) with the
  stick / WASD not pushed starts the game's own Kerenzikov slow motion (its cooldown applies). Works with "No
  Kerenzikov slow motion on dashes" on, so the vanilla Kerenzikov stays usable.
- Activate Kerenzikov on dodge [off]: each Kerenzikov Dodge (first person: each dodged hit) also starts the game's
  Kerenzikov. It lasts while the dodge key is held (up to the Kerenzikov's own duration; the game's "gun held but
  not aimed = end" rule is skipped meanwhile); after release the game's rule applies (stays while aiming). Its
  cooldown applies.
- Disable Kerenzikov screen effect [off] (needs save game reload): the game's Kerenzikov keeps its slow motion without the
  screen effect. Done like Time Dilation Overhaul does for the Sandevistan: the TweakDB list
  `playerStateMachineTimeDilation.timeDilationAcceptedReasons.kereznikovEffectReasons` is set to `none` (vanilla
  `kereznikov`). The game reads it when a save loads, so reload your save game after changing it.
- (no setting) While the game's Kerenzikov runs (however it started), dodge animations play at 30% speed
  (`K.KZ_DODGE_SPEED`, the author's pick); the chain timing (clip end, Next animation after, early cut) scales with
  it, so chains stay seamless. A clip running when the Kerenzikov starts or ends is re-timed at once (back to normal
  speed when it ends, key held or not).
- Directional dodge [off]: the stick / WASD way (up, left, right, down, as pushed - camera-relative) picks the
  animation from that direction's list. With it on, a **List** dropdown picks which list the section shows: No
  direction (also the fallback for an empty direction list), Forward, Left, Right, Back; each shows its ticked count.
  With no direction pushed, a dodge picks from every list together (any ticked animation of any direction).
  [Left: One-handed NPC lunges 04, 05, 06; Right: Oda (SMG) NPC 02 + One-handed 01, 02, 03; Back: Oda 01 +
  One-handed 02; Forward: none.]
- Dodge movement [Auto move when dodge]: Auto move when dodge / Move when dodge / Dodge in place (per-animation way box
  beside each dodge checkbox, per weapon; copied with Copy / Paste animations). Move when dodge: each in-place dodge snaps V 0.5 m (`K.DODGE_MOVE_DIST`, the author's pick) toward the
  stick as pushed when the dodge starts (not pushed: in place): it aims for 0.05 s and keeps pushing (measured position, up to 0.2 s) until V has really covered
  the distance. Only for clips that stay in place; clips that travel (left / right / back, katana lunges) keep their
  own blink.
- Every NPC Kerenzikov clip of every NPC set (grouped by set): the in-place lunges and the left / right / back dodges
  (these travel 1.3-2.9 m: V blinks 1.5-3 m their way), with All / None (the shown list), Copy / Paste animations and Paste to all weapons (two clicks)
  between weapons (all lists together) [every weapon, No direction list: the Oda (SMG) NPC lunge 01 and the
  One-handed NPC lunges 01-06; left / right / back dodges unticked]. The left / right / back
  dodges are separate picks from the tap dash's Left / Right / Back lists.

**Sandevistan Dash** (tap):
- Sandevistan dash on tap [on] (off = every tap is the game's normal dodge).
- Dash speed [150%] (50-200%): the dash animation plays this much faster (V's own time dilation, as the hold
  dodge's fixed 0.8) and V walks the clip's path at the same rate: same distance in less time; the next dash of a
  chain may start sooner too. The 28 m/s peak cap grows with it above 100%.
- No Kerenzikov slow motion on dashes [on]: the game's Kerenzikov (it fires when you dodge with a gun aimed, or
  aim right after) never starts on these dashes, so you can dash while aiming freely. Hold dodges never start it.
- Left / right / back lists: only while aiming, or always [default].
- A left / right / back tap dash with an IN-PLACE animation (a lunge) snaps V 2.5 m toward the stick
  (`K.SIDE_DASH_DIST`, closed-loop snap as Move when dodge). Animations that move (the side / back dodges) and
  forward dashes keep their own 4.8 m dash.
- Copy dashes / Paste dashes / Paste to all weapons (two clicks): the whole tap setup of the weapon (all four lists
  and Run in sequence).
- **Forward**: Sandevistan dash clips of every NPC set, with All / None and Run in sequence [on] [every weapon: the
  Knife NPC's front-left / front-right dashes]. Also used for left / right / back when those lists don't apply or have nothing
  ticked.
- **Back with nothing ticked** plays the Left and Right picks (a random one of them); nothing ticked there either =
  Forward's dashes.
- **Left / Right / Back**: every NPC Kerenzikov clip (lunges and side / back dodges, grouped by NPC set, the same
  list as the hold dodge), each direction with its own picks, All / None / Default [Left: One-handed NPC lunges 04, 05, 06;
  Right: Oda (SMG) NPC 02 + One-handed 01, 02, 03; Back: the Unarmed NPC's back dodge 01]. Copy / Paste dashes and Paste to all weapons carry all three. Each entry shows "(chains into ...)": tick a
  clip AND the one it chains into for a way, and its tap chains alternate the two instantly (a new chain starts on
  the clip that chains into the other). Picks that don't chain into each other repeat in fast chains.

Settings are saved in `bin/x64/plugins/cyber_engine_tweaks/mods/NpcDodgeDash/config.json`.

## Known issues and limitations

- **First-use T-pose** in crowded areas: an animation set the game hasn't streamed in yet shows a T-pose for a frame.
  The mod preloads the picked sets a few seconds after loading and on weapon / pick changes (stand still briefly).
- **The Kerenzikov glitch doesn't cover V's back** from the third-person camera: it's a distortion plane in front of
  the body (as on NPCs, who are seen from the front).
- **CTO coupling:** the mod reads CTO's published state and drives one of its graph inputs. A CTO update that
  renames those can turn the third-person part off (the console then says the state isn't published). See the
  [CTO dependency reference](#cto-dependency-reference-check-this-after-every-cto-update).
- **Variety inside a chain is limited (dodges and dashes):** a chained move can only reach its animation set's
  built-in partner or replay its own clip (switching sets mid-move shows a T-pose). Otherwise the chain ends and a
  fresh move starts after the game's ~0.5 s dodge re-entry: a dodge with a new random pick, a dash with the clip it
  wanted (Run in sequence carries on where it was; a left / right / back tap plays its own list).
- **Some lunges look odd with a gun:** they are NPC animations made for other weapons; as a dash end some leave the
  hands fiddling for a moment (seen with One-handed lunges 02 / 03 and a pistol). Not a bug in the mod: pick the
  animations per weapon that look right with it.
- **Female V:** the clips are male NPC animations played rotation-only on the female body.

## Lessons learned (read before debugging)

- **More clips per set = CTO's other pure slots** (1.6.0). CTO's `player_base.animgraph` pure layer is ONE
  `animAnimNode_Switch` on `ctpp_puro` (33 inputs, blend 0.2 s); input N is a plain SkAnim playing
  `ctpp_p_<puro.json slot N>` with `resume = 0` (restarts when selected). So a set holding clips under 14 slot names
  (`tools/build_mix_sets.py`: dash, x2, x1, jump, jump2, land, reload, equip, shoot, aim_shoot, melee, fall, shoot_b,
  aim_shoot_b) lets a chain reach 14 clips by writing `ctpp_puro` (CTO holds its one-shot and never writes it during
  our move). Never the locomotion slots (idle, walk, jog...): our set stays on 0.35 s after a move and V's idle would
  play a dodge. The clip table's `id =` lines include the weapon groups: count clips only (`/` in the id), or every
  variant number is off by 10.
- **A chained dodge reaches only two clips.** Inside a running dodge the next clip must come from the same
  animation set (its own clip or its partner on CTO's x2 slot); switching sets there T-poses. The first held
  chain (1.6.0) therefore alternated one pair forever. Fix: K.holdBag remembers what this hold played; once the
  pair is used, the dodge plays out and a fresh one picks an unplayed clip (its set loads before it starts).

Every entry cost hours. Add to this list whenever a bug turns out to have a cause nobody expected.

- **T-pose on the first flips of a dash chain = a clip's data chunk not streamed in yet** (fixed 2026-12-02).
  Full T-poses for ~0.25 s on the first one or two slot flips of a tap-dash chain, mostly in busy daytime streets;
  later flips of the same chain were clean, and the debug log showed nothing wrong. Cause: WolvenKit's importer
  gives every clip its own `animAnimDataChunk`, and our sets held the main clip in chunk 0 and the partner (CTO's x2
  slot) in chunk 1. The game streams chunks on demand and our clips have no fallback pose (`fallbackFrameIndices`
  empty), so a clip whose chunk hadn't arrived showed the bind pose. The game's own sets pack many clips in one chunk
  back to back. Fix: `tools/merge_chunks.py` appends every chunk to chunk 0 (clip bytes unchanged, offsets moved);
  run it on the converted JSON after any re-import or re-split, before packing. Still open: the main clip arriving
  late at the very first move (no fallback poses).
- **Set switches right after a move need the full 0.35 s** (`K.BLEND_GUARD`, 2026-12-02). At 0.2 s, fresh
  direction-change dashes switched sets while the game was still blending out of the last one; T-poses followed.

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
- **Hold-dodge chains looked repetitive / played unticked clips** (fixed in 1.3.0) = the chain restart always took the
  cheap slot flip, and a set's x2 partner is fixed at build time (`add_partners.py`: the next lunge of the same NPC
  set). So a chain was A, B, A, B... and B could be a lunge the player had unticked. The random pick cannot be baked
  into partners. First fix (pick first, switch sets when the flip doesn't reach it) T-posed in chains: switching
  sets mid-dodge puts two of our sets on at once - the same T-pose as in 0.10.x. Final: chains never switch sets;
  the partner only when ticked, else a fresh random dodge after this one. **Never switch sets inside a running
  dodge or dash.** The same went for Sandevistan dash chains (Run in sequence with clips that aren't partners, or a
  partner-less clip): they switched sets mid-dash too; since 1.3.0 they end and a fresh dash plays the clip
  (`K.dashFresh`, `K.seqNext`).
- **"Move when dodge" did nothing** (1.3.0 test) = a 0.05 s push is ~3 frames; the dodge state brakes V and the
  impulse lands a frame late, so almost none of it showed. Short moves must be closed loop: `K.snapVel` reads V's
  position each frame and pushes for what is left (debug log: `snap: moved X of Y m`).
- **Screen-aligned "box" (a darker, tinted rectangle fixed on screen for ~0.4 s) at dodges** (1.3.0 test) = a
  Kerenzikov glitch plane drawn right in front of the camera. The glitch effects use **Trajectory** placement: where
  they appear depends on V's velocity at the moment they start. 1.3.0's Move-when-dodge snap moves V at up to
  20 m/s exactly when the glitch starts, so the plane landed far along that path, often between V and the camera.
  (First guess, the left / right planes picked from the snap direction, was reverted too but wasn't enough.) Fix:
  with a snap, the glitch starts when the snap is done (`burst.glitch`, fired in `K.snapVel`); no MaxTac bursts
  during a snap. **Start Trajectory-placed effects while V stands still, and keep them away from the camera.**
- **Left / right tap chains felt laggy next to forward ones** = a chained tap can only reach the set's partner (slot
  flip), and the partner of a left clip is the right one. So left, left... ended every dash and waited for a fresh
  one (log: "aim dash: next one goes another way -> fresh dash"). Forward chains never hit it (they alternate their
  pair whatever the stick). Fix: same way again replays the set's own clip (one frame on the x2 slot, back to the
  dash slot), no set switch, no wait. Inside a running dash only a set's own clip and its partner are reachable, so
  chains alternate only when both of a partner pair are ticked; otherwise they repeat. A "never repeat" rule (fresh
  dash with another pick) was tried and dropped: it brought the slow side chains back. More variety would need sets
  carrying more clips (archive rebuild) - the user chose smoothness: tick pairs (the window shows them).
  Partners go ONE way (lunge 02 chains into 03, 03 into 04): with 02 + 03 ticked, a chain that started on 03 replayed
  03 forever (debug log). So a new side chain starts on a clip whose partner is ticked too.
- **Never feed CTO Motion a changed velocity** (1.3.0 test): capping the speed CTO Motion passes its VMotion plugin
  (`VM.inputCall`) during dashes, to stop a suspected run-stop clip, made the forward dash's arms look bad - the plugin
  uses that velocity for the arms as well. The run stop was not the cause (CTO's stop glide never ran, trace).
- **Every key press handled several times** = `RegisterInputListener` adds a listener on every call (init, each game
  load, key change); `listen()` now unregisters first.
- **V pulled back toward the dash start** = our braking push landed after the game's own speed clamp as the dodge
  state ended (velocity flipped to -3..-8 m/s for 0.1 s). Fix: no braking impulse in a move's last 0.06 s
  (`K.NO_BRAKE_LAST`). The trace's position samples (`K.TRACE`) showed it; videos alone could not tell it from the
  player steering back.
- **T-pose flash between moves** (1.3.0, rare, one frame): a temporary diagnostic build (not kept: a per-frame check during our
  moves + a line for every set switch) showed every move itself clean, but sets switched 0.02-0.10 s AFTER a move
  ended - the preloader (onto a set it had never finished loading) and the next fresh dash after a direction change.
  CTO is still blending out of our clip then, so the swap changes the pose it blends from. Fix: no set switch for
  `K.BLEND_GUARD` (0.2 s) after a move ends, no preloading within `K.PW_AFTER_MOVE` (1 s) of one or while a tap is
  pending. **When a T-pose can't be explained, log every set switch with its time since the last move ended.**
- **T-pose** = an animation set that isn't loaded yet, or two of our sets on at once. Preload new picks (PW), wait
  time AND frames (`setReady`), never switch sets inside a chain when a slot flip can do it.
- **Script doesn't load after an edit**: more than 200 file-level locals, or a tool turned `"\n"` inside a Lua string
  into a real line break. Run `tools/luacheck.py`.
- **"Failed" WolvenKit imports**: the import lists every glb in `source/raw`; a glb without its template `.anims`
  in `source/archive` fails. Keep only the glbs you mean to import there (libraries live in `library_glb/`).
- **Install with the game closed** after an archive change, and check the files really changed (a mod manager deploy
  or a running game can leave the old archive in place while the new script expects new sets).

- **Same dash animation over and over (2026-12-02).** Only a tap INSIDE a running dash chained to the next clip;
  a tap after it ended started a fresh dash, and a fresh dash began Run in sequence at the first clip again (random
  picks could repeat too). A faster Dash speed shortened the window. Fresh dashes within `K.SEQ_KEEP` (1 s) of the
  last dash's end now continue from it (`K.lastDash`, `K.recentDash`).

- **Run between alternating dashes (2026-12-02, video 23.34.17 at 200 % Dash speed).** A fresh dash on the other
  clip of a left / right pair switched animation sets, and a set switch waits `K.BLEND_GUARD` (0.35 s) + loading
  after the last move: V ran normally ~0.4 s between 0.12 s dashes. That clip is the loaded set's partner, so the
  fresh dash now keeps the set and enters on CTO's x2 slot (`K.dashEntrySet`, `K.pendingX2`), like a chain's slot flip.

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
  clip; never another set inside a running move (T-pose). Dashes flip (they alternate their left / right pair);
  a dash whose next clip is in another set (Run in sequence, a direction change) ends and a fresh dash plays it
  (`K.dashFresh`; `K.seqNext` keeps the sequence going). Dodges: the next clip is the set's partner (slot flip) if it's ticked in the active list and isn't the clip
  playing; otherwise the dodge plays to its end and a fresh dodge follows (`K.dodgeFresh`), picked by `K.pickDodge`
  (uniform random from the active list, never the clip that just played).
- **Hold-dodge lists:** `K.dodgeList` = the stick direction's list (`K.stickDir`, from the raw `MoveX` / `MoveY`
  input, so it is camera-relative: CTO's 360 movement turns V toward where he runs, so V-relative would always be
  forward) when Directional dodge is on and that list has picks, else the main list (`cfg.weaponOff`); with no
  direction pushed, the main list and every direction list together. Move when
  dodge: `beginClip` sets a short `burst` (the same mechanism as the blink) of `cfg.dodgeMoveDist` over
  `K.SNAP_TIME` along `K.moveDir` (the stick as pushed at the dodge start, read once; none = no snap).
- **Holding the state:** `DodgeDecisions.ToStand/ToCrouch/ToSlide/ToFall` keep it until the clip ends; CTO's one-shot
  dash slot is held and released (`releaseCtoDash`); the Reflexes perk's leap, the vanilla Kerenzikov slow-mo for
  hold dodges, crouch dodges and the game's dodge sound / stamina are kept out of ours.
- **Effects:** the archive patches V's entity with a component `ndm_fx` (`ndm\fx\ndm_fx_patch.ent`) holding silent
  copies of the NPC glitch effects; the script starts them with `StartEffectEvent` and plays one glitch sound.
- **HUD and tooltips** (`r6/scripts/NpcDodgeDash/*.reds`): `NpcDodgeDashKzHud.reds` adds a copy of the game's
  cyberware slot for the Kerenzikov charge; `NpcDodgeDashHint.reds` points the grenade prompt at B in the RB layout;
  `NpcDodgeDashTooltip.reds` writes the cyberware tooltips.

## CTO dependency reference (check this after every CTO update)

CTO has no public API. This mod depends on CTO's internals at the points listed here. Each one says what it is,
where to find it in CTO's files, what our mod does with it, what breaks if it changes, and where to fix it on our
side. CTO's code comments and variable names are partly Portuguese (`puro` = pure / full-body, `uma` = one-shot,
`segura` = hold, `atual` = current, `desde` = since, `chao` = ground).

CTO's files (in the game folder, or in the CTO zip):
- `bin/x64/plugins/cyber_engine_tweaks/mods/CompleteThirdPersonOverhaul/init.lua` - CTO's main script ("CTO init")
- `.../CompleteThirdPersonOverhaul/puro.json` - the pure-slot list
- `.../CompleteThirdPersonOverhaul_Motion/init.lua` - CTO Motion ("Motion init")
- `archive/pc/mod/!cto.archive` - CTO's animation sets, graph and player entities

### What we READ / USE

| # | CTO item | Where in CTO (search for) | What our mod does with it | If it changes / breaks | Our side |
|---|---|---|---|---|---|
| 1 | Animation-wrapper variable `ctpp_on` (on in CTO third person) | `!cto.archive` (CTO's player entities / graph) | Every one of our sets is enabled only behind `ctpp_on` AND `ndm_vNNN` | No NPC animation in third person at all; CTO's own dodge plays | `archive/pc/mod/NpcDodgeDash.archive.xl` (`vars:`) |
| 2 | Clip names CTO's graph asks for in a dodge: `fpp_dodge_front/back/left/right`, `ctpp_p_dash`, `ctpp_p_x2`, `ctpp_p_dash_v112`, `ctpp_p_x2_v112` | CTO init: comment `O slot N toca a animacao ctpp_p_<nome>` (slot N plays `ctpp_p_<slot name>`); slot names in `puro.json` | Each of our sets holds its clip under all these names (aliases), and its chain partner under `ctpp_p_x2` | CTO's own dash, a T-pose, or CTO's idle instead of ours | `tools/split_anim_library.py` aliases + `tools/add_partners.py`, then rebuild the archive (Development guide) |
| 3 | Priority of CTO's own sets: 100-199 (lower number wins) | `!cto.archive` / CTO's xl entries | Ours are 85, so ours win while their wrapper is on | CTO's clip plays instead of ours | `priority:` in `NpcDodgeDash.archive.xl` |
| 4 | `puro.json` `slots` order: slot number = 1-based position. `dash` = **22**, `x2` = **29** | `puro.json` (`"slots": [...]`); CTO init `carregaPuro` | We select those slots ourselves (take-over, chain flips) | Wrong animation / T-pose in chains; gun hand jank back | `K.PURO_DASH, K.PURO_X2` in `init.lua` |
| 5 | Graph input `ctpp_puro` (float = slot number, 0 = the game's own graph) | CTO init `local function puroSet` (`SetInputFloat(p, CName.new("ctpp_puro"), v)`) | We set it with `AnimationControllerComponent.SetInputFloat` | Chains don't restart, slot take-over fails | `K.takeCtoDash`, `releaseCtoDash`, `restartStep` |
| 6 | CTO's state table published to other mods: `GetMod("CompleteThirdPersonOverhaul").state` | CTO init near the end: `M.state = S` | Read every frame | Console: "this CTO version doesn't publish the state it needs" -> third-person part off | `ctoState`, `ctoThirdPerson` |
| 6a | `state.on` - CTO third person on | CTO init (`S.on`) | Third person vs first person behaviour | Mod behaves as first person in third person | `ctoThirdPerson` |
| 6b | `state.clock` - CTO's own clock (s) | CTO init (`S.clock`) | Time base for the slot hold below | Slot released too early / never | `K.takeCtoDash`, DodgeEvents.OnUpdate |
| 6c | `state.puroUma` - CTO's running one-shot (`"dash"`, `"x2"`, `"land"`... or nil) | CTO init `if S.puroUma then` | Tells pure layer (`dash` / `x2`) from the game graph (nil) | Restart picks the wrong path | `restartStep`, `K.takeCtoDash`, `PW.safe` |
| 6d | `state.puroAtual` - current slot number | CTO init `puroSet` | Which slot is playing now | Chain flips go wrong | `restartStep`, `K.takeCtoDash` |
| 6e | `state.puroUmaDesde` / `state.puroUmaDur` - one-shot start time / length | CTO init `S.puroUmaDesde = S.clock; S.puroUmaDur = K[nome]` | We keep `puroUmaDesde` fresh during our move and set `puroUmaDur = 0` at its end | V freezes on the last frame, or CTO's pose blends in mid-move | DodgeEvents.OnUpdate, `releaseCtoDash` |
| 7 | CTO's one-shot HOLD rule: while `puroUma` is `dash` / `x2` and `clock - puroUmaDesde < puroUmaDur`, CTO keeps the slot | CTO init `local segura =` | Our take-over relies on it (`puroUmaDur = 10` while ours plays) | Our move cut short by CTO's idle / run | `K.takeCtoDash` |
| 8 | When CTO hands a ground dodge to the game graph: option `dashChaoCto` off, or a gun while aiming / just after a shot / reloading | CTO init `if not cfg.dashChaoCto and not agach then return nil, true end` | Background only: we take the dash slot whatever CTO decides (see Lessons learned) | Nothing, as long as 4-7 hold | `K.takeCtoDash` |
| 9 | CTO Motion's walk flag `walkOn` | Motion init: `walkOn = false` in the `VM` table (`return VM` at the end) | "Walk while holding" sets it when the Walk Toggle mod isn't installed | Walk while holding does nothing (without Walk Toggle) | `motionWalk` |
| 10 | Debug only: `state.m3on` (CTO 360 movement active) | CTO init `S.m3on` | Printed in the `K.TRACE` line | Shows `nil` in the trace, nothing else | `K.traceTick` |

### What we WRITE into CTO
Every move of ours plays in CTO's full-body dash slot (slot 22, or x2 = 29 in chains). If CTO handed the dodge to the
game, `K.takeCtoDash` sets `state.puroUma = "dash"`, `state.puroUmaDesde = state.clock`, `state.puroUmaDur = 10`,
`state.puroAtual = 22` and the graph input `ctpp_puro = 22` (CTO then holds the slot by rule 7). During the move
`puroUmaDesde` is refreshed every frame. `releaseCtoDash` ends it (`puroUmaDur = 0`; if we took the slot: `puroUma =
nil`, `puroAtual = 0`, `ctpp_puro = 0`). Never edit CTO's files; everything above is done at run time inside `pcall`.

### Checking a new CTO version, step by step
1. **Keep the old CTO zip** (or its `bin` folder) before updating, then compare old and new: which files changed?
   - Only Lua / reds / DLL changed, `!cto.archive` identical -> items 1-3 are fine; check 4-9.
   - `!cto.archive` changed -> also check 1-3 (a renamed `ctpp_on` or dash clip names breaks everything in third
     person).
2. **Slot numbers (item 4):** in the CTO folder run
   `python -c "import json;s=json.load(open('puro.json'))['slots'];print(s.index('dash')+1, s.index('x2')+1)"`.
   It must print `22 29`. Otherwise put the new numbers into `K.PURO_DASH, K.PURO_X2` in our `init.lua`.
3. **Search CTO init** (any text editor) for each "search for" text in the table: `M.state = S`, `puroSet`,
   `local segura =`, `S.puroUmaDesde = S.clock`, `ctpp_puro`, `dashChaoCto`. If one is gone or renamed, read the code
   around its replacement and update the matching function on our side (last column).
4. **Search Motion init** for `walkOn`.
5. **In game** (third person): CET console / `bin/x64/plugins/cyber_engine_tweaks/scripting.log` - look for
   `[NPC Dodge Dash]` lines (load errors, "doesn't publish the state"). Then test: hold the key under fire
   (unarmed and with a pistol), tap dashes in all directions, a tap chain. For layer questions set `K.TRACE = true`
   in `init.lua` (each dash prints `CTO pure dash/22` = right, `CTO game/0` = CTO handed it to the game).
6. **Symptom -> item:** no NPC animation at all -> 1, 2 or 6; CTO's own dash -> 2 / 3; T-pose or wrong clip in chains
   -> 4 / 5; gun hands pulled to the middle -> 4 / 5 / 7 (the move is in the game graph); frozen last frame or a
   pose blending in mid-move -> 6e / 7; "Walk while holding" dead -> 9.

### Compatibility log
- **2026-12-01, CTO 1.0.3 "v14 2026-11-30 game 2.5"** (vs "1.2.1 - 2.5 build test 2", 2026-11-29): all CTO
  archives byte-identical; `puro.json` and `config.default.json` identical; the dodge / pure-slot code, the hold rule
  and `M.state = S` unchanged; Motion `walkOn` unchanged. CTO's changes were controller look speed, Weapon Fit per
  weapon type, vehicle camera after a crash, a wait for world time after loading, head / mask fixes, Reed / Songbird
  motion sets and a run-stop glide (CTO-fix 114: after a run stop CTO moves V on a little; it ends on a key press,
  so it should not touch our moves - watch for a slide right after a dodge started from a run stop). **No change
  needed in this mod.**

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
  - `build_mix_sets.py` - packs the Kerenzikov dodges into the 5 mix sets (one CTO pure slot each) + `mix.lua`;
  - `install_to_game.sh` - copies the mod into the game in place (Vortex hardlinks), game closed;
  - `strip_foley.py` - removes the dodge whoosh event;
  - `make_silent.py`, `build_kzb.py`, `add_trails.py` - effect builders; `make_input_xml.py` - input xml + keys.lua;
  - `luacheck.py` - quick structure check of `init.lua` (blocks, brackets, file-level local count).
- `release/` - release zips (not in git). Known-good versions are the git tags (`v1.2.0`, ...).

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
4. Mix sets: `convert s` the per-clip sets to JSON, `python -I tools/build_mix_sets.py <json dir> <clips.lua> <out>
   <mix.lua> <archive.xl>` (writes the mix JSON, `mix.lua` and their archive.xl entries), `convert d` the out JSON
   into `source/archive/ndm/anims/`.
5. One `archive.xl` entry per set and player entity (4 per set). Pack `source/archive` (copied into a folder named
   `NpcDodgeDash`) with the WolvenKit CLI `pack`, and install archive, xl and `clips.lua` **together**: a script that
   names sets the archive doesn't have plays T-poses, and a missing set is an ArchiveXL error.

### Testing checklist
Unarmed and with a gun; standing and moving; hold dodges under fire (chains), taps and tap chains in all four
directions, aiming and not; first person; a crowded area (T-pose); female V; low stamina / empty Kerenzikov charge;
hold-dodge chains with 1, 2 and many ticked animations (no clip twice in a row), Directional dodge in all four
directions + no direction, Move when dodge with the stick pushed (snaps) and not pushed (stays in place).
Record a video; frame grids (`ffmpeg ... -vf fps=20,tile=6x6`) make arm / pose problems easy to see.

## Contributing

Issues and pull requests are welcome, especially on the pistol arms. Please:
- read the header of `init.lua` (architecture and the rules learned the hard way) before changing move timing or
  animation-set switching;
- keep CTO access inside `pcall` and never change CTO's files;
- put new tuning constants into the `K` table (local count);
- test in game and describe what you tested (see the checklist).

## Changelog

**1.7.1**
- New **Disable Kerenzikov screen effect** (Kerenzikov Dodge section, default off): the Kerenzikov's slow motion
  without its screen effect (TweakDB list, like Time Dilation Overhaul; needs a save game reload).

**1.7.0**
- New **Tap while aiming without moving to activate Kerenzikov** (Kerenzikov Dodge section, default on): aiming, a tap of
  the dodge key without moving starts the game's own Kerenzikov, even with "No Kerenzikov slow motion on dashes" on.
- New **Activate Kerenzikov on dodge** (default off): each Kerenzikov Dodge also starts the game's Kerenzikov.
- With Play dodge animation on, a hit during a dodge no longer cuts to the next animation: the "Next animation
  after" pace alone moves the chain on (hits are still dodged and use charge).
- Dodges play at 30% speed while the game's Kerenzikov runs (chains stay seamless), back to normal speed the
  moment it ends.

**1.6.0**
- New **Play dodge animation when holding dodge button** (under the key bind, default on): V keeps dodging while the
  key is held, jumping from animation to animation like under a barrage of shots. These dodges are free: only a hit
  that lands uses Kerenzikov charge (hits within 0.3 s share one). An empty charge stops them.
  **Next animation after** slider (0.08-0.60 s, default 0.23 s) sets the jump.
- **Mix sets**: every dodge animation is also packed with others in one of 5 "mix" animation sets, each under its
  own CTO pure-layer slot, so a held chain mixes ALL ticked animations of a group with no pause and no T-pose (the
  default picks are one group). Each new press starts with an animation not played yet. A held animation shorter
  than the jump time now jumps just before it ends (no walking gap).
- **Dodge movement** list (was the Move when dodge checkbox): **Auto move when dodge** (new, default: each dodge
  animation snaps V its own way, set in a Left / Right / Forward / Back / None box beside its checkbox, per weapon,
  copied with Copy / Paste animations), Move when dodge (toward the stick), Dodge in place.
- The "Dodge when" list is gone: holding the dodge key always dodges hits (the old default).
- Dash stamina cost is cut by Technical Ability: 1% per point (20 points = 20% less).
- Settings window: a hint under Advanced (confused? Reset all to default); the Kerenzikov charge readout is gone
  (the HUD shows it).
- New defaults (the author's setup): One-handed NPC lunges 01-06 for the hold dodge (Oda lunge 01 off), Auto move
  ways 01 / 03 right and 04 / 05 / 06 left, Play dodge animation on (0.23 s), Walk while holding on, dash glitch
  Kerenzikov, Directional dodge off.

**1.5.0**
- **Dash speed** slider (50-200%, default 150%): faster or slower tap dashes, same distance.
- **Glitch size** slider (25-200%): the size of the Kerenzikov, MaxTac and Sandevistan glitches (Cyberspace keeps
  its own).
- Dashes no longer replay the same animation when the taps aren't fast: a dash up to 1 s after the last one
  goes on with the next clip (Run in sequence) or another clip (random picks).
- Alternating dashes no longer pause between them: a fresh dash whose animation is the partner of the loaded set
  plays it on CTO's x2 slot instead of switching sets (the switch waited ~0.4 s, V ran normally in between).
- Dash stamina = the game's normal dodge cost in every direction (was 1.25x forward).
- Settings window: Share all settings and Reset all to default moved right under Debug log.
- New defaults (the author's setup): Dash speed 150%, Walk while holding off.

**1.4.0**
- **T-poses fixed** at the start of dash chains (mostly in busy areas): every animation set now keeps all its clips
  in one data chunk, so the partner clip a chain switches to is streamed in together with the first one.
- After a move, the next animation set switches only after the full 0.35 s blend-out (was 0.2 s): fresh dashes that
  change direction no longer T-pose.
- New glitch **Cyberspace** (the cyberspace teleport glitch on V's head, hands, feet and hips); it also plays while
  holding the key.
- **Glitch effect (dash)**: tap dashes can have their own glitch (default: same as the dodge).
- Settings window: **Advanced** (off = only Enabled and Advanced shown), and **Debug log** (very detailed log for bug
  reports, `NpcDodgeDash_debug.log`, Clear button). Copy all / Paste all (clipboard) removed: share files instead.
- New default animation picks (the author's setup), the same for every weapon: see Settings reference.

**1.3.0**
- Hold dodge: the NPC Kerenzikov left / right / back dodges (they travel) can be picked again, next to the lunges
  (unticked by default). With Directional dodge they fit the Left / Right / Back lists.
- Hold dodge: every ticked animation has the same chance and the one that just played never plays again right
  away. In a chain under fire the next dodge is the set's partner only if it is ticked (it could play an unticked
  one before); otherwise a new random dodge follows the current one.
- Option **Directional dodge**: own animation lists for Forward / Left / Right / Back (stick / WASD as pushed), the
  old list is "No direction" (also the fallback for an empty direction list); no direction pushed = any ticked
  animation of any list. One list shown at a time (List dropdown) to keep the window short.
- Sandevistan Dash Left / Right / Back: every NPC Kerenzikov clip to pick from (per direction); in-place ones snap V
  2.5 m where the stick points (moving ones keep their dash).
- Sandevistan Dash Back with nothing ticked plays the Left / Right picks.
- Left / right / back tap chains are instant: the partner animation when it's ticked for that way, else the same one
  again. Tick a clip and the one it chains into (shown in the window) for chains that are fast and varied.
- **Paste to all weapons** (Kerenzikov Dodge and Sandevistan Dash): the copied picks into every weapon at once.
- Option **Move when dodge**: each in-place dodge snaps V 0.5 m toward the stick as pushed when it starts, in place when not pushed (closed loop on V's
  measured position: a plain 0.05 s push barely moved him). Dodges that travel keep their own move.
- New defaults (the author's setup): Directional dodge, Move when dodge and Walk while holding on; new hold-dodge,
  directional, forward dash (Knife front-left / front-right) and left / right dash picks (see Settings reference).
- No more T-pose in chains: dodge and Sandevistan dash chains never switch animation sets mid-move; when the next
  clip is in another set, the move ends and a fresh one plays it.
- Checked against CTO "v14 2026-11-30 game 2.5": nothing to change. README: CTO dependency reference and a
  step-by-step check for future CTO updates.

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
