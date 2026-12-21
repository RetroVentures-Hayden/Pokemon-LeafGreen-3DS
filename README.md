# Pokémon LeafGreen 3DS (voxel)

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-ffdd00?style=flat&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/retroventures_hayden)

📸 Instagram: [@triple_dino07](https://www.instagram.com/p/DhBUHaUDvMa/)

A native Nintendo 3DS port of Pokémon LeafGreen that uses both screens, with
an HD-2D style voxel world — the LeafGreen variant of
[Pokémon FireRed 3DS](https://github.com/NachoGonzalez2001/Pokemon-FireRed-3DS)
by [NachoGonzalez2001](https://github.com/NachoGonzalez2001), maintained here
by [RetroVentures-Hayden](https://github.com/RetroVentures-Hayden). It is
built from the [pret/pokefirered](https://github.com/pret/pokefirered)
decompilation on the technical groundwork of
[Pokémon Emerald 3Ds Dual Screen](https://github.com/ZallaxDev/pokeemerald-3Ds-dualscreen).

**This repository and its releases do not contain the game.** You need your
own dump of your own Pokémon LeafGreen cartridge.

**Status:** working. The LeafGreen engine builds from this tree
(`GAME_VERSION=LEAFGREEN`) with its own title, icon, ROM identity and
SD-card folder, the builder recognises a LeafGreen USA Rev 1 ROM and
installs to `3ds/leafgreen3ds/`, and the build **boots and runs on a real
original 3DS XL** (tested 2026-12-20). The first packaged release is being
prepared as **v0.1.0-leafgreen** (see [CHANGELOG.md](CHANGELOG.md)); until
it is published, players build from source — see
[Install (players)](#install-players).

## Web checker & builder (one page)

[retroventures-hayden.github.io/Pokemon-LeafGreen-3DS](https://retroventures-hayden.github.io/Pokemon-LeafGreen-3DS/)
— drop your LeafGreen dump once: the page identifies your exact cartridge
variant (every country/revision is recognised) and, if it's the supported
Rev 1, builds your ready-to-copy 3DS install pack right there in your
browser. Your ROM is hashed and built locally and never uploaded.

## Screenshots

The screenshots show the engine's Kanto world, taken with the FireRed build;
the LeafGreen build renders the same world.

<p align="center">
  <img src="docs/screenshots/dual-screen.png" alt="Cerulean City with Charmeleon following on the top screen, the region map, party and menu on the bottom screen" width="400">
</p>

<table>
  <tr>
    <td><img src="docs/screenshots/route-25.png" alt="Route 25 with Eevee following"><br><sub>Route 25</sub></td>
    <td><img src="docs/screenshots/vermilion.png" alt="Vermilion City harbour with Squirtle following"><br><sub>Vermilion City, morning</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/cerulean-dusk.png" alt="Cerulean City at dusk with Psyduck following"><br><sub>Cerulean City, dusk</sub></td>
    <td><img src="docs/screenshots/lavender-night.png" alt="Lavender Town at night with Gengar following"><br><sub>Lavender Town, night</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/cinnabar-dusk.png" alt="Cinnabar Island at dusk with Arcanine following"><br><sub>Cinnabar Island, dusk</sub></td>
    <td><img src="docs/screenshots/fuchsia.png" alt="Fuchsia City with Snorlax following"><br><sub>Fuchsia City</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/viridian-forest.png" alt="Viridian Forest with Butterfree following"><br><sub>Viridian Forest</sub></td>
    <td><img src="docs/screenshots/mt-moon.png" alt="Mt. Moon with Clefairy following"><br><sub>Mt. Moon</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/silph-co.png" alt="Silph Co. with Porygon following"><br><sub>Silph Co.</sub></td>
    <td><img src="docs/screenshots/pokemon-mansion.png" alt="Pokémon Mansion with Growlithe following"><br><sub>Pokémon Mansion</sub></td>
  </tr>
</table>

**Day and night.** Outdoors the light follows the console's clock (or a day
that passes in 24 minutes, or stays off - OPTIONS > DAY/NIGHT):

<table>
  <tr>
    <td><img src="docs/screenshots/pallet-dawn.png" alt="Pallet Town at dawn"><br><sub>Dawn</sub></td>
    <td><img src="docs/screenshots/pallet-day.png" alt="Pallet Town by day"><br><sub>Day</sub></td>
  </tr>
  <tr>
    <td><img src="docs/screenshots/pallet-dusk.png" alt="Pallet Town at dusk"><br><sub>Dusk</sub></td>
    <td><img src="docs/screenshots/pallet-night.png" alt="Pallet Town at night"><br><sub>Night</sub></td>
  </tr>
</table>

## Features

- **The whole game, native on the 3DS**, at the console's own frame rate.
- **A 3D overworld**: towns, routes, caves and interiors rebuilt in 3D from
  the game's own drawing - buildings, trees, relief, furniture - with lighting,
  shadows, a day/night cycle and an adjustable camera. The classic 2D field
  is one option away.
- **3D battles** (optional): the battle in front of the voxel world.
- **A bottom screen made for touch**: region map, party and quick menu keys in
  the field, with their own touch screens for the battle, the party, the bag,
  the summary, the trainer card, the Pokédex, the PC's boxes and the fly map,
  while the top screen keeps the world. Other menus show the game's own
  picture there and use the console's buttons.
- **Free movement** (optional): walk any way the circle pad points.
- **A Pokémon that follows you** in the 3D world: the first of your party
  walks behind you, in eight directions, in Mystery Dungeon style (see below).
- **Renewed wild Pokémon**: every non-legendary Pokémon of the first three
  generations lives somewhere in Kanto or the Sevii Islands, by level and
  habitat, and the National Pokédex is open from the start. (So far this
  covers the FireRed tables; the LeafGreen build still plays with the
  original game's encounters — renewing them is planned.)
- **Visible wild Pokémon** (optional, OPTIONS > VISIBLE WILD): instead of
  random encounters, up to 2, 4 or 6 wild Pokémon wander the grass, caves and
  water in Mystery Dungeon style; touch one to battle it.
- **Mega Evolution**: 48 Mega Evolutions of the first three generations and
  of Pokémon Legends: Z-A, with the MEGA RING and MEGA STONES found in the
  story, and renewed Gym Leaders and Elite Four that use them.
- **Physical/special split** (optional, OPTIONS > MOVE SPLIT): each move is
  physical or special by itself, as in the later games, instead of by its
  type; the move pages show its category.
- **Options**: settings, quality-of-life enhancements (game speed, exp share,
  reusable TMs, HMs without the move...) and cheats, from the bottom screen.

## Install (players)

You need: a 3DS / 2DS family console with custom firmware (Luma3DS), and
your own dump of your own Pokémon LeafGreen (USA, Rev 1) cartridge — check
it first with the [web ROM checker](#web-rom-checker) above. Tested on an
original 3DS XL; other models run the same build but have not all been
tested yet.

The first packaged release (web builder + Windows builder ZIP) is being
prepared. Once published, installing is:

1. Open the web builder (or run the Windows builder) and choose your
   LeafGreen ROM. It is hashed and read on your device only — never uploaded.
2. Copy the resulting `3ds/leafgreen3ds/` folder to the root of your SD
   card, merging with the `3ds` folder already there.
3. Start **Pokémon LeafGreen 3DS** from the Homebrew Launcher, or install
   the forwarder CIA once with FBI for a HOME Menu icon.

Until the release is published, the same install can be made from source:
build the engine (see [Build (developers)](#build-developers)), then run
the builder in `builder/` against your ROM (see `builder/README.md`).

LeafGreen installs under its own identity, separate from any FireRed
install on the same card: folder `/3ds/leafgreen3ds/`, executable
`LeafGreen3DS.3dsx`, data pack `leafgreen3ds.pak`, save
`leafgreen3ds.sav`, and a forwarder CIA with its own title ID (UniqueId
`0x1EAF3`). Updating never overwrites your save; keep a copy anyway.

### Known limitations

- Only the USA/Europe Rev 1 cartridge builds today (see
  [Target ROM](#target-rom)). Every other LeafGreen cartridge is recognised
  by hash and refused by name with the reason, never mis-built.
- Renewed wild Pokémon tables are still the original game's encounters in
  the LeafGreen build (see Features).
- Screenshots above are from the FireRed build of the same engine.

For the finished, installable FireRed version, see the original project,
[NachoGonzalez2001/Pokemon-FireRed-3DS](https://github.com/NachoGonzalez2001/Pokemon-FireRed-3DS),
and its [web builder](https://nachogonzalez2001.github.io/Pokemon-FireRed-3DS/build.html).

**The Pokémon that follows you.** Its sprites come from
[PMD SpriteCollab](https://github.com/PMDCollab/SpriteCollab), most of them Spike
Chunsoft's own from the Pokémon Mystery Dungeon games, so this repository and
its releases do not include them: the builder downloads them while it installs
(it needs an internet connection for that, once) and writes `followers.bin`
and `followers-credits.txt`, every artist credited, next to the game. Without
them the game works the same, without its follower; it can be turned off in
OPTIONS (3D FOLLOWER).

### Target ROM

Every LeafGreen cartridge ever released is recognised by SHA-1 (No-Intro
hashes; all 16 MiB; there is no Korean LeafGreen, and the USA/Europe English
cartridge is one ROM). One builds today; the rest are recognised and refused
by name until their build variant is made and tested:

| Cartridge | Code | Language | SHA-1 | Status |
|---|---|---|---|---|
| Pokémon LeafGreen (USA, Europe, Rev 1) | `BPGE` | English | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | ✅ Supported, tested on OG 3DS XL |
| Pokémon LeafGreen (USA, Europe, Rev 0) | `BPGE` | English | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | Recognised — needs its own recipe/executable variant |
| Pokémon Blattgrüne Edition (Germany) | `BPGD` | German | `0802d1fb185ee3ed48d9a22afb25e66424076dac` | Recognised — language build not made yet |
| Pokémon Edición Verde Hoja (Spain) | `BPGS` | Spanish | `f9ebee5d228cb695f18ef2ced41630a09fa9eb05` | Recognised — language build not made yet |
| Pokémon Version Vert Feuille (France) | `BPGF` | French | `4b5758c14d0a07b70ef3ef0bd7fa5e7ce6978672` | Recognised — language build not made yet |
| Pokémon Versione Verde Foglia (Italy) | `BPGI` | Italian | `a1dfea1493d26d1f024be8ba1de3d193fcfc651e` | Recognised — language build not made yet |
| Pocket Monsters LeafGreen (Japan, Rev 0) | `BPGJ` | Japanese | `5946f1b59e8d71cc61249661464d864185c92a5f` | Recognised — needs engine work (text/font) |
| Pocket Monsters LeafGreen (Japan, Rev 1) | `BPGJ` | Japanese | `de9d5a844f9bfb63a4448cccd4a2d186ecf455c3` | Recognised — needs engine work (text/font) |
| Pokémon LeafGreen (USA, Europe, Rev 10, Switch) | `BPGE` | English | `62b9fc77549dbc67032eb6cbd0ea6ad3b825690f` | Recognised — Switch re-release ROM, not a cartridge dump |

All the game's text, names and pictures come from your ROM. The German,
Spanish, French and Italian builds follow the original project's
per-language route (align that language's ROM against the English ROM with
`tools/lang/lang_overlay.py`, now LeafGreen-aware), then ship as payload
variants; each needs its cartridge ROM on the build machine and a hardware
test before it can be called supported. Japanese additionally needs text
encoding/font/keyboard work and port UI text. A release payload variant for
any recognised ROM enables it in the builder with no code change.

## Build (developers)

The source tree is the pinned decomp plus this project's patches and port:

```sh
python tools/bootstrap.py --dir C:/fr3ds/upstream     # pret/pokefirered + patches/ + 3ds_port/
make -C C:/fr3ds/upstream generated GAME_VERSION=LEAFGREEN
make -C C:/fr3ds/upstream/3ds_port all GAME_VERSION=LEAFGREEN   # devkitARM, libctru, citro2d/3d
```

`make all` embeds the game data built from the decomp (a development build);
`make release` builds the executable alone. `tools/build_release.py` makes a
release: the recipe the builder rebuilds the data from (`tools/gen_recipe.py`),
the payload, the standalone builder and an audit that nothing from the game
is inside (`tools/release_audit.py`).

`GAME_VERSION` selects the game throughout the build: the executable's name
and SMDH title, the ROM the data pack must come from, and the SD-card data
folder. Leaving it out (`GAME_VERSION=FIRERED`, the default) builds the
original FireRed from the same tree; the release tooling is still the
original project's and assembles FireRed releases.

Another language is built from the English tree and that language's ROM, on
your machine: `tools/lang/lang_overlay.py` finds in the ROM the counterpart of
every text, name and picture of the English build (by following the pointers
both ROMs share), and `tools/lang/build_lang.py` turns a copy of the tree into
that language's and builds it. `tools/build_release.py --lang es=<ROM>` adds
the language's executable and recipe to the release, in `payload/es/`. The
overlay holds the ROM's bytes, so it stays on your machine.

| Path | What |
|---|---|
| `patches/pokefirered/` | the changes to the decomp, one patch per topic |
| `3ds_port/` | the 3DS platform layer, renderer, voxel world and bottom screen |
| `3ds_port/scripts/` | generators of the 3D world from the game's art |
| `3ds_port/lang/` | the port's own text in each language |
| `3ds_port/forwarder/` | the HOME Menu forwarder CIA (LeafGreen title ID) |
| `builder/` | the player's builder: ROM to data pack |
| `tools/` | bootstrap, patch export, release tools |

## Support the project

This fork is a free fan project, and so is the engine it stands on. If you
enjoy it and want to support the time that goes into it, the original
project's README has a donation link for its author:
[NachoGonzalez2001/Pokemon-FireRed-3DS](https://github.com/NachoGonzalez2001/Pokemon-FireRed-3DS).

## Acknowledgements

**[NachoGonzalez2001](https://github.com/NachoGonzalez2001)**, creator of
[Pokémon FireRed 3DS](https://github.com/NachoGonzalez2001/Pokemon-FireRed-3DS),
the project this fork is a variant of: everything here that is not LeafGreen
is his work.

Special thanks to **[ZallaxDev](https://github.com/ZallaxDev)**, creator of
[Pokémon Emerald 3Ds Dual Screen](https://github.com/ZallaxDev/pokeemerald-3Ds-dualscreen).
This project stands on that port: its 3DS platform layer, audio, bottom-screen
design, voxel renderer and tooling are where this one started, and its
approach to bringing a GBA Pokémon game to both screens of the 3DS made this
port possible.

Thanks as well to the [pret](https://github.com/pret) team for the
pokefirered decompilation.

See [NOTICE.md](NOTICE.md) for credits and licences. Pokémon LeafGreen 3DS is
an unofficial fan project, not affiliated with or endorsed by Nintendo, Game
Freak, Creatures or The Pokémon Company.
