<p align="center">
  <a href="#install"><img src="docs/images/badge-version.svg" alt="Version 1.0.1"></a>
  <a href="#what-you-need"><img src="docs/images/badge-platform.svg" alt="Platform: Xbox 360, MW3 TU24"></a>
</p>

<p align="center">
  <a href="https://discord.gg/7fyndzCjkk"><img src="docs/images/button-discord.svg" width="250" height="40" alt="Join us on Discord"></a>
  <a href="https://www.patreon.com/c/XeCLI"><img src="docs/images/button-patreon.svg" width="250" height="40" alt="Support us on Patreon"></a>
  <a href="https://x.com/saveeditors"><img src="docs/images/button-x.svg" width="250" height="40" alt="Follow us on X: @saveeditors"></a>
</p>

<h1 align="center">Retro Pack for MW3 Xbox 360</h1>

<p align="center">
  The <a href="https://github.com/justinabellera/retro-pack">Retro Pack</a> trickshot menu by rtros, ported to Modern Warfare 3 on the Xbox 360 with CodXe IW5.
</p>

<p align="center">
  <a href="#install"><b>Download</b></a> ·
  <a href="MW3%20Xbox%20360/README.md"><b>Full guide</b></a> ·
  <a href="#get-help"><b>Get help</b></a> ·
  <a href="#credits"><b>Credits</b></a>
</p>

<p align="center"><img src="docs/images/menu-console.jpg" width="888" alt="The Retro Pack menu open in a Private Match on Seatown, on an Xbox 360"></p>

Retro Pack is a mod menu for trickshotting: explosive bullets, bolt movement and velocity binds, UFO, saved
locations, bots you can place and freeze, afterhit weapons, killstreaks and lobby settings. rtros wrote it for
Plutonium on the PC. This fork adds a version that runs on a real Xbox 360, in its own folder,
[`MW3 Xbox 360`](MW3%20Xbox%20360/). The author's folders are left exactly as they are.

Every menu page was opened on a console in a Private Match with Bot Warfare SE. The options listed under
"Untested and known limits" in the [full guide](MW3%20Xbox%20360/README.md#untested-and-known-limits) are not checked
in detail yet.

## What you need

- An Xbox 360 that runs unsigned code, with Modern Warfare 3 at title update 24.
- [CodXe IW5](https://github.com/xecli/codxe/tree/iw5) v1.0.0 or later on that console.
- Optional: [Bot Warfare SE](https://github.com/xecli/iw5-bot-warfare-xenon/tree/xenonse) for bots that move and fight. The menu
  can also spawn its own bots.

Use it in Private Match or System Link only, never in public Xbox Live matches.

## Install

There is no separate download file. To get the mod, open this repository on GitHub, pick the `xbox` branch, choose
Code > Download ZIP and unzip it on your PC. The mod is in the `MW3 Xbox 360/_codxe` folder of the zip.

1. Copy `MW3 Xbox 360/_codxe/games/iw5/mods/retropack` to `Hdd:\Games\Modern Warfare 3\_codxe\games\iw5\mods\` on
   the console.
2. Add `retropack` to `"base_mods"` in `_codxe\games\iw5\codxe.json`. With the Starter Pack fonts and Bot Warfare SE
   the file reads:

   ```
   {"base_mods":["cxfonts","bot_warfare","retropack"],"active_mod":"","menu_theme":"codxe"}
   ```

3. Start the game and host a Private Match. At each spawn the menu shows its name and how to open it.

To remove it, take `retropack` out of `"base_mods"` and delete the folder.

## Controls

- Open the menu: hold LT and press d-pad up.
- Move: RT or d-pad left goes down, LT or d-pad up goes up.
- Choose: X. Back, or close on the first page: RS click.
- While the menu is open your weapon is lowered, so LT and RT only move the menu, and Bot Warfare's menu stays shut.

Quick binds, on at every spawn:

- Save location: prone and d-pad up. Load location: crouch and d-pad up.
- Teleport the enemy bots to where you aim: crouch and d-pad left.
- UFO: crouch and RS click. RB flies fast, LB slow.

The full list of pages, binds, changes from the PC version and known limits is in the
[full guide](MW3%20Xbox%20360/README.md).

## Get help

- Ask in #help on the [Discord](https://discord.gg/7fyndzCjkk).
- Problems with the console port: open an issue on
  [xecli/retro-pack](https://github.com/xecli/retro-pack/issues). Problems with the PC versions belong to the
  [original repository](https://github.com/justinabellera/retro-pack).

Attach to a report: `codxe.log` and `codxe.prev.log` from `_codxe\games\iw5\`, your `codxe.json`, the map and mode,
the menu page and option you used, and what you did.

## Support

If you'd like to support development, you can do so on Patreon: https://www.patreon.com/c/XeCLI. News is posted on
X as [@saveeditors](https://x.com/saveeditors) and on the [Discord](https://discord.gg/7fyndzCjkk).

## Credits

- Retro Pack and every feature in its menu: rtros ([justinabellera](https://github.com/justinabellera)). Their
  original README is kept as [README.upstream.md](README.upstream.md).
- Xbox 360 port: XeCLI.
- [CodXe IW5](https://github.com/xecli/codxe/tree/iw5), a fork of [CoD Xe](https://github.com/michaeloliverx/codxe) by
  Michael Oliver, which loads the mod on the console.
- Scripts compiled with [gsc-tool](https://github.com/xensik/gsc-tool) by xensik.

## Related projects

- [CodXe IW5](https://github.com/xecli/codxe/tree/iw5): the plugin that loads the mod. Install it first.
- [Bot Warfare SE](https://github.com/xecli/iw5-bot-warfare-xenon/tree/xenonse): bots that move and fight, with a
  host menu made for a TV and a controller.
- [IW5 Xbox Script Collection](https://github.com/xecli/IW5-Xbox-Script-Collection/tree/xbox-ports): game modes and
  gameplay scripts, ported from Resxt's Plutonium scripts.
- [Starter Pack](https://github.com/xecli/iw5-xbox-starter-pack): menu theme, fonts and example mods with source.
- [OpenAssetTools IW5 Xbox 360](https://github.com/xecli/OpenAssetTools/tree/iw5-xenon): the PC tools that build
  fastfiles and assets.

## Licence

The original repository has no licence file, so no licence terms are given for Retro Pack. This fork keeps the
author's work unchanged in its own folders, and all credit for the menu and its features goes to rtros
([justinabellera](https://github.com/justinabellera)). If you reuse any of it, credit rtros for Retro Pack.
