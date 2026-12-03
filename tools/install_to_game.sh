#!/bin/sh
# Copies the mod's files from this repo into the game, IN PLACE (the game files are Vortex hardlinks: writing into
# them updates Vortex's staging copy too). The game must be closed (the archive is locked while it runs). Archive,
# archive.xl, clips.lua / mix.lua and init.lua must go in together: a script naming sets the archive lacks T-poses.
#   sh tools/install_to_game.sh [game folder]
set -e
cd "$(dirname "$0")/.."
G="${1:-/c/Program Files (x86)/Steam/steamapps/common/Cyberpunk 2077}"
if tasklist 2>/dev/null | grep -qi "Cyberpunk2077.exe"; then echo "Close the game first."; exit 1; fi
V="/c/Users/$USERNAME/AppData/Roaming/Vortex/cyberpunk2077/mods"
STAGE=$(ls -d "$V"/"NPC Dodge Dash"* 2>/dev/null | head -1)
# a file new in this version: into Vortex's staging copy first, then hardlinked into the game (as Vortex deploys)
NEW=bin/x64/plugins/cyber_engine_tweaks/mods/NpcDodgeDash/mix.lua
if [ -n "$STAGE" ] && [ ! -e "$STAGE/$NEW" ]; then
    cat "$NEW" > "$STAGE/$NEW"
    [ -e "$G/$NEW" ] || ln "$STAGE/$NEW" "$G/$NEW" || true
    echo "new $NEW (Vortex staging: $STAGE)"
fi
for f in archive/pc/mod/NpcDodgeDash.archive archive/pc/mod/NpcDodgeDash.archive.xl \
         bin/x64/plugins/cyber_engine_tweaks/mods/NpcDodgeDash/init.lua \
         bin/x64/plugins/cyber_engine_tweaks/mods/NpcDodgeDash/clips.lua \
         bin/x64/plugins/cyber_engine_tweaks/mods/NpcDodgeDash/mix.lua \
         bin/x64/plugins/cyber_engine_tweaks/mods/NpcDodgeDash/keys.lua; do
    cat "$f" > "$G/$f"   # (in place: keeps the hardlink)
    cmp -s "$f" "$G/$f" && echo "ok  $f" || { echo "FAILED $f"; exit 1; }
done
