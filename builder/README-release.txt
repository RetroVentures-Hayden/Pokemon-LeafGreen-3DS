{TITLE}
===================

A native Nintendo 3DS port of {GAME} that uses both screens.

This download does NOT contain the game. You need your own dump of your own
{GAME} cartridge. The builder reads that ROM on this computer and
generates the game's data pack from it, in your cartridge's language. The ROM is not uploaded,
copied or modified, and no Internet connection is needed.

What you need
-------------
- A Nintendo 3DS / 2DS family console with custom firmware (Luma3DS) and the
  Homebrew Launcher.
- A clean ROM of {GAME}: {ROM_LIST}
- The console's SD card in this computer (or any folder, to copy by hand).

Install
-------
1. Extract this whole ZIP to a folder.
2. Run {APP}-Builder.exe.
3. Choose your ROM. The builder checks it and picks its language's build.
4. Choose your SD card (it is detected when it has a "Nintendo 3DS" folder)
   or any folder.
5. Press Install. It writes:
       /3ds/{APP_DIR}/{APP}.3dsx
       /3ds/{APP_DIR}/{APP}.smdh
       /3ds/{APP_DIR}/{PAK}
6. Put the card back in the console and start {TITLE} from the
   Homebrew Launcher.

Saves are kept in /3ds/{APP_DIR}/{APP_DIR}.sav. Reinstalling or updating
never touches it.

Command line
------------
    firered3ds-builder-cli.exe build   --rom "Pokemon Game.gba" --output out
    firered3ds-builder-cli.exe install --rom "Pokemon Game.gba" --sd E:\
    firered3ds-builder-cli.exe verify  --pak E:\3ds\{APP_DIR}\{PAK}

Updating
--------
Each release comes with its own builder. Run the new builder again with the
same ROM: a data pack only works with the release that generated it, and the
game tells you when they do not match.

Legal
-----
{TITLE} is an unofficial fan project, not affiliated with or endorsed by
Nintendo, Game Freak, Creatures or The Pokémon Company. Pokémon and Pokémon
{GAME} are trademarks of their respective owners. See LICENSES/.
