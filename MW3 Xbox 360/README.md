# Retro Pack for Modern Warfare 3 on Xbox 360

The MW3 version of Retro Pack, the trickshot mod menu by rtros ([justinabellera](https://github.com/justinabellera)), ported to CodXe IW5 on the
Xbox 360 (Modern Warfare 3, title update 24). It is the menu from the "(Outdated) MW3" folder of this repository,
written for Plutonium IW5 on the PC, with the changes the console needs. The author's folders are not changed; the
port is all in this folder.

- Original: https://github.com/justinabellera/retro-pack (the "(Outdated) MW3" folder, menu version 1.0.2)
- Menu and all its features: rtros ([justinabellera](https://github.com/justinabellera))
- Xbox 360 port: XeCLI

Version 1.0.1 of the port. Every menu page was opened on a console in a Private Match with Bot Warfare SE, and the
menu size, LT/RT scrolling and the Bot Warfare menu guard of 1.0.1 were checked there too. The options listed under
"Untested and known limits" are not checked in detail yet.

## What you need

- An Xbox 360 that runs CodXe IW5 v1.0.0 or later, with Modern Warfare 3 at title update 24.
- Private Match or System Link. The mod is for those two only: never play Xbox Live public matches with it.
- Optional: Bot Warfare SE, for bots that move and fight. The menu has its own bots without it (see
  "Bots").

## Install

1. Copy the folder `_codxe/games/iw5/mods/retropack` (with `mod.ff`, the `images` folder and `README.txt`) to
   `Hdd:\Games\Modern Warfare 3\_codxe\games\iw5\mods\` on the console, so that the files end up in
   `...\mods\retropack\`.
2. Add `retropack` to `"base_mods"` in `_codxe\games\iw5\codxe.json`. With the Starter Pack fonts and Bot Warfare,
   the whole file reads:

   ```
   {"base_mods":["cxfonts","bot_warfare","retropack"],"active_mod":"","menu_theme":"codxe"}
   ```

   Without Bot Warfare: `{"base_mods":["cxfonts","retropack"],"active_mod":"","menu_theme":"codxe"}`. `"base_mods"` takes at most
   four mods, the fonts included.
3. Start the game and host a Private Match or a System Link game. At each spawn the menu prints its name and how to
   open it.

To remove it, take `retropack` out of `"base_mods"` and delete the folder.

## Check it works

After a match has started, `_codxe\games\iw5\codxe.log` should have these lines (numbers can differ a little):

- `[ModScripts] script scripts/_init_retropack noted from mod.ff of base mod retropack: 2086 bytes of bytecode, 3136
  of script memory`
- `[ModScripts] base mod retropack: 1 script(s), 3136 bytes of script memory`
- `[ModScripts] script scripts/_init_retropack loaded: main no, init yes`
- `[ModScripts] map start 1: ... of 2097152 bytes free`: the free figure must not be 0.

At each spawn the menu prints "Retro Package 1.0.2" and "To open menu press" with the LT and d-pad up icons.

## Controls

The menu:

- Open: hold LT and press d-pad up (on the PC: aim and the first action slot, the same).
- Previous row: d-pad up or LT.
- Next row: d-pad left or RT. The PC used d-pad down; on the console d-pad down opens Bot Warfare's menu, so the menu
  moves down with d-pad left.
- Choose: X.
- Back one page, and close on the main page: RS click.
- While the menu is open your weapon is put away, so LT and RT move the menu and do not aim or fire. You can still
  walk.
- While Bot Warfare's menu is open, LT and d-pad up do not open this one. While this menu is open, d-pad down is
  kept from opening Bot Warfare's menu (see "Fixes").

Quick binds (on at every spawn; Trickshot Menu, "Toggle UFO/Teleport Binds" turns them off and on):

- Save location: go prone and press d-pad up.
- Load location: crouch and press d-pad up. A saved location is also where you spawn.
- Teleport the enemy bots to where you aim: crouch and press d-pad left.
- UFO (noclip): crouch and press RS click to start and stop. While flying, RB moves you forward fast and LB moves
  you forward slowly, in the direction you look.
- The quick binds do nothing while the menu is open (d-pad up, d-pad left and RS click then work the menu), and save
  and load do nothing while LT is held (LT and d-pad up open the menu).

The PC version used d-pad down for save and load. It is d-pad up here because d-pad down opens Bot Warfare's menu.

Trickshot binds (Binds Menu, Bolt Movement Menu and Velocity Menu): each one is put on a d-pad direction you pick in
its page ("Bind To Dpad Up" and so on), as on the PC. Things to know:

- A bind on d-pad up also scrolls the menu up while the menu is open, and with LT held it opens the menu.
- A bind on d-pad left also moves the menu down while it is open, and when crouched it teleports the bots (quick
  bind).
- With Bot Warfare loaded, a bind on d-pad down also opens Bot Warfare's menu.
- Bolt Movement Save Tool: X saves a point, Y deletes the last one and d-pad up ends the tool. A (jump) stops a
  running bolt movement.
- Prone Bind uses B (stance). Always Knife Lunge uses the melee command of the PC game (`+melee_zoom`); on the
  console it may not answer (untested).

PC-only binds and where they went:

- `+velo`, `+tele` and `+angles` (velocity, teleport and view angles read from dvars a CFG file set) and
  `+oneVelocity` to `+fiveVelocity`: the PC script defined them but never started them, so they did nothing on the
  PC either. They are left out. Velocity is in the Velocity Menu (Velocity Bind on any d-pad direction, presets and
  the editor), teleport is save and load location, and there is no way to set view angles from a bind.
- The quick bind on d-pad down: moved to d-pad up (above).
- The menu's d-pad down (next row): moved to d-pad left (above).

## Menu pages

The main page: Trickshot Menu, Binds Menu, Bolt Movement Menu, Velocity Menu, Weapons Menu, Killstreaks Menu, Bot
Menu, Lobby Menu and Players Menu. They are the author's pages with these differences:

- Trickshot Menu: Explosive Bullets, Auto-Replenish Ammo, the UFO and teleport binds, Auto-Prone, Soft Lands,
  Killcam Only Softlands, Save Location and Load Location. "Save To Point" is gone (it opened a page that does not
  exist).
- Binds Menu: as on the PC. The FPS binds set `com_maxfps`; the console game has the dvar, but whether it changes
  anything there is untested. The Execute CFG Bind page runs the commands in `_retropack_cfg.gsc` (empty by default;
  see "CFG binds").
- Weapons Menu: the Intervention is gone (not in the console game). The Javelin, Stinger, XM25, M320 and RPG-7 use
  the console names of those launchers.
- Bot Menu: spawn, kick, move and change the stance of enemy and friendly bots.
- Lobby Menu: Map Menu, Pause/Resume Timer, Toggle Double XP, Toggle Team Colours, Toggle Pickup Radius, Toggle
  Reverse Ladder Mod, Toggle Knockback and Fast Restart. Toggle Double Tap and Toggle Auto-Bunnyhop are gone (they set
  Plutonium dvars the console game does not have).
- Map Menu: a script cannot load a map on the console. Picking a map sets it as the next map of the lobby and ends
  the match; the host starts the next match from the lobby. The DLC maps work only on consoles that have the map
  packs.
- Players Menu: one row per player in the game, each with Player to Crosshairs, Player to You, Kick Player, Kill
  Player and Change Player Stance.

## Bots

The menu adds one enemy bot and keeps one in the game (the author's "bot dummy"). The dvars are
`retropack_bots_fill` (bots to keep) and `retropack_bots_add` (bots to add now); the PC version used Bot Warfare's
`bots_manage_fill` and `bots_manage_add`, which would make both mods add bots at the same time.

- Without Bot Warfare the menu adds and keeps the bots itself. They stand still: they do not move, shoot, crouch or
  reload (the menu sets the `testClients_*` dvars that way). Spawn, teleport, stance and kick from the Bot Menu work
  on them. A "Smart Bot" from the Bot Menu is the same as a normal bot without Bot Warfare.
- With Bot Warfare (`bots_main` on), the menu's bot dummy is off and Bot Warfare adds the bots. Bots spawned from the
  Bot Menu are then also driven by Bot Warfare (untested).

The menu sets a random rank, prestige, title and emblem on the bots it adds. It never writes the stats of a player.

## CFG binds

`source/maps/mp/retropack/_retropack_cfg.gsc` holds four command lines (`level.script_1` to `level.script_4`) that
the Execute CFG Bind page runs on a d-pad direction, as on the PC. They are empty in this build; to use them, put
commands there and build again. On the console they run through CodXe as server commands, only for the host (the
PC ran them on the player's own game). A line that is empty does nothing. Untested.

## Changes from the PC version

Plutonium-only things, replaced or left out:

- Dvars the console game does not have, left out: `sv_enabledoubletaps`, `jump_autoBunnyHop`,
  `jump_disableFallDamage` and `con_gameMsgWindow0MsgTime`. Easy Bounces on spawn (`sv_enableBounces`) is left out
  too: the dvar is from Plutonium, and although CodXe IW5 v1.0.0 adds it for its CodJumper mode, this port does not
  set it yet. Soft Lands now uses
  `bg_fallDamageMinHeight` and `bg_fallDamageMaxHeight` and puts back the values it found. The commented-out "Azza"
  code at the end of the init script, which switched the online and ranked match dvars, is not carried over.
- `cmdexec` (the PC's console command call) is CodXe's command call; it is used only by the CFG binds.
- Changing the map: see Map Menu above.
- Bots: on the PC a bot was found by "bot" in its id; console bots have no such id, so the menu goes by the marks it
  and Bot Warfare set on their bots.
- Weapons: see Weapons Menu above.
- The DLC map fix (`mp/retropack.arena`): the console game reads no `.arena` file from a mod, so it is left out. The
  console's own map list is used.
- `bots.txt` (bot names for the PC's bot loader): left out.
- The compass ping images (`compassping_green_mp`, `compassping_green_hollow_mp` and the `cb_` colour-blind ones)
  are loose `.dds` files in the mod's `images` folder, with the same size, format and levels as the game's own (32 by
  32, DXT5, one level).

Controls: see Controls above.

Port notes (the console's script rules):

- After every wait for a button or game event, the script waits one server frame (0.05 seconds) before it acts. The
  game sends a button's event while it runs that player's input; on the console, drawing HUD or changing the player
  from there can stop the script or freeze the game. Each place is marked "port:" in the source.
- The menu's buttons only note the key; one loop per player reads it and draws the menu.
- Each bind is registered with the game once per player (the PC script registered it again on every press).
- Names of the game's own fields and functions that gsc-tool 1.4.10 does not know (for example `level.teamBased`
  and `giveLoadout`) are written as the numbers the TU24 scripts use, such as `level._id_26D9` and
  `maps\mp\gametypes\_class::_id_2A52`. Spelled out, they would compile but read an empty field or call a function
  the game does not have.

Bugs of the PC version that are fixed here:

- The menu could not be opened after the first death: its button loop ended on death. It now runs until the player
  leaves.
- The quick binds stopped after the first death (they were started once, on connect). They now start at every spawn.
- "Save To Point" opened a page that does not exist; removed.
- The Javelin, Stinger, XM25, M320 and RPG-7 had names the game does not have.
- The Stalker perk's name had a tab character in it.
- The CFG lines in `_retropack_cfg.gsc` were never read; the init script now loads them.
- The Players Menu read the names of up to 18 players whether or not they were in the game, a script error that
  could stop the players' pages from being made. It now lists the players there are.
- The match bonus started a new thread every 0.875 seconds, each waiting for the end of the match (hundreds after a
  few minutes, and as many pop-ups at the end), and one more counter at every spawn. It is now one counter and one
  pop-up per player.
- Grenade refill, ammo refill and the class change check were started again at every spawn and never stopped, so
  each death added another copy that kept running. They now end with the life they started in.
- The Canswap bind read the ammo of no weapon; it now reads the current weapon's.
- Kill Player sent the killed player a message built from the player instead of the player's name.
- The bind status texts were drawn with a field the script never set; it is set when the menu starts.

## The damage script

The author changed the game's damage script (`maps/mp/gametypes/_damage.gsc`). On the console it goes into mod.ff
under its stock name, so the game uses it in place of its own. It is not the PC file: it is the game's own TU24
script (decompiled with gsc-tool 1.4.10) with only the author's changes applied, because the PC and console scripts
differ in other places. Each change is marked "retropack:" in the file:

- `scr_forcekillcam` set to anything but 0 forces the killcam.
- A melee hit does 1 damage.
- Last stand and final stand never end in death: no suicide when last stand is not allowed, health is not set to 1,
  no suicide button, and the player is revived when the last stand time runs out.

Not carried over: the author also took out the Wii checks, which the TU24 script does not have, and turned on the
final killcam record and the killcam text, which the TU24 script already has on. `tools/make_damage.py` makes the
file from the TU24 script.

## Fixes

- 1.0.1: the menu was very small on the TV. Cause: the PC sizes (rows at font scale 0.65, the status lines at 1.0,
  the boxes to match) were kept, and the console's fonts draw smaller than the PC's. Fix: every font scale, box size,
  row step and position of the menu is multiplied by one number, `rpHudScale()` in `_retropack_utility.gsc` (1.5).
  The status lines on the right are now the size of the menu rows, in a box whose top is level with the menu box,
  and the whole menu sits a little below and right of the middle of the screen: clear of the objective text at the
  top, the minimap and the ammo counter, inside the title-safe area. The two lines printed at each spawn are the
  game's own message text and keep their size.
- 1.0.1: with Bot Warfare loaded the menu could not be scrolled down: d-pad down opened Bot Warfare's menu. Cause:
  the PC menu moved down with d-pad down, which Bot Warfare SE uses for its menu; the port's d-pad left was not
  enough. Fix: LT and RT also move the menu up and down while it is open (as in Bot Warfare's menu), with the weapon
  put away so they do not aim or fire. While the menu is open, the d-pad down note Bot Warfare's button thread leaves
  is taken away before Bot Warfare reads it. Bot Warfare SE has no setting another mod can use to keep its menu
  shut. The mod also sets `bwm_blocked` on the player while its menu is open, but no current Bot Warfare version
  reads it.

## Untested and known limits

Every menu page was opened on a console. The options below are not checked there in detail yet:

- The menu's text: every new line of text the menu draws uses one of the game's text slots for the rest of the
  match, and the game stops with an error when they run out. The author's menu has a few hundred rows; opening every
  page in one match is the case to watch.
- FPS binds (`com_maxfps`), Always Knife Lunge (`+melee_zoom`), the CFG binds, Explosive Bullets and the bot shoot
  binds, the Walking Sentry Gun and the Mid Air G-Flip, AH6 and Smooth binds.
- Bots from the Bot Menu while Bot Warfare runs.
- Double XP sets `scr_xpscale` for the match; Private Match does not save XP.
- Map Menu ends the match (see above). DLC maps need the map packs.
- Two menus on one d-pad: see Controls.

## Memory

The game keeps the scripts of every loaded zone in one 2 MB block of script memory, and each mod.ff takes it in
64 KB steps. The six scripts of this mod take 87677 bytes (85.6 KB): `_retropack_functions` 45232, the damage
script 21138, `_retropack` 15727, `_init_retropack` 3136, `_retropack_utility` 2267 and `_retropack_cfg` 177
(compressed source plus bytecode). That is two steps, 128 KB. The damage script is loaded in addition to the game's
own, which stays in the game's zone.

CodXe IW5 also caps the scripts a mod starts from `scripts/` at 384 KB; this mod has one there, 3136 bytes.

With Bot Warfare SE (142468 bytes of scripts, three steps), earlier console runs had 307200 bytes free at the map
start on most maps (372736 on some). This mod takes 131072 of that, which leaves about 176128 bytes (172 KB): both
fit. The real figure is the "map start" line of `codxe.log` (see "Check it works").

## Build from source

```
python build.py --gsc-tool <gsc-tool.exe> --oat <OpenAssetTools folder> --stock <stock include tree>
```

- `--gsc-tool`: gsc-tool 1.4.10 (https://github.com/xensik/gsc-tool).
- `--oat`: the folder with `Linker.exe` and `Unlinker.exe` of OpenAssetTools for IW5 Xbox 360.
- `--stock`: the game's MP scripts under their real names, which gsc-tool reads for the `#include` lines. Make it
  from your own `common_mp.ff` and `patch_mp.ff`: unpack both with the Unlinker and run
  `gsc-tool -m rename -g iw5 -s xb2` on their script files. It is game data: never commit or share it.
- `--also <mod.ff>`: optional, adds another mod's scripts (for example Bot Warfare's) to the memory figures.

`python build.py --help` describes each step. In short: the scripts are compiled with gsc-tool for the Xbox 360,
`fix_vectors.py` fixes the vector constants gsc-tool writes in a form the console can free by mistake, the
OpenAssetTools Linker links mod.ff, the Unlinker reads it back and every script must decompile to the same text as
built, the images are converted, and mod.ff and the images go into `_codxe/games/iw5/mods/retropack`. The logs are in
`build/`. Only the Python standard library is used.

## Files

- `source/`: the ported scripts (`scripts/_init_retropack.gsc`, `maps/mp/retropack/*.gsc` and
  `maps/mp/gametypes/_damage.gsc`).
- `build.py` and `fix_vectors.py`: the build.
- `tools/port_menu.py`: the mechanical part of the port (stock names, bot checks, bind registration and the frame
  waits), run once on the author's scripts; `tools/make_damage.py`: makes the damage script.
- `_codxe/games/iw5/mods/retropack/`: the built mod for the console.
