Retro Pack for Modern Warfare 3 on Xbox 360 (CodXe IW5, title update 24)

The MW3 trickshot mod menu by _@rtros_ (justinabellera), https://github.com/justinabellera/retro-pack
Xbox 360 port: ported by XeCLI.

Version 1.0.1. Every menu option of 1.0.0 worked on a console; the larger menu text of 1.0.1 is not yet
seen on a console. The full README lists what is untested.
Private Match and System Link only. Never use it in Xbox Live public matches.

Install
- Put this folder at Hdd:\Games\Modern Warfare 3\_codxe\games\iw5\mods\retropack\
  (mod.ff, images\ and this file).
- In _codxe\games\iw5\codxe.json add "retropack" to "base_mods", for example:
  {"base_mods":["cxfonts","retropack"],"active_mod":"bot_warfare","menu_theme":"codxe"}

Controls
- Open the menu: hold LT and press d-pad up.
- Up: d-pad up or LT. Down: d-pad left or RT. Choose: X. Back and close: RS click.
  The weapon is put away while the menu is open.
- Save location: prone + d-pad up. Load location: crouch + d-pad up.
- Teleport enemy bots to your aim: crouch + d-pad left.
- UFO: crouch + RS click to start and stop; RB flies fast, LB slow.
- Trickshot binds go on the d-pad direction you pick in the menu.
- With Bot Warfare, d-pad down opens Bot Warfare's menu.

Files
- mod.ff: the menu scripts and the game's damage script with the author's changes (melee does 1 damage, last stand
  never ends in death, scr_forcekillcam forces the killcam).
- images\: the author's compass ping icons.

The full README, the source and the build are in the "MW3 Xbox 360" folder of the port's repository.
