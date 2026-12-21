# Contributing

Pokémon LeafGreen 3DS is the LeafGreen variant of
[NachoGonzalez2001/Pokemon-FireRed-3DS](https://github.com/NachoGonzalez2001/Pokemon-FireRed-3DS).
Engine bugs that also happen in FireRed belong upstream; LeafGreen-specific
issues (ROM identity, encounters, branding, builder routing) belong here.

- **Never commit game content**: no ROMs, data packs (`.pak`), saves,
  recipes, or extracted assets. The release audit enforces this.
- Build: see "Build (developers)" in the README (`GAME_VERSION=LEAFGREEN`).
- Builder tests: `python -m unittest discover -s builder/tests`
- Keep the FireRed build working from the same tree — `GAME_VERSION`
  selects the game; don't hardcode LeafGreen where FireRed shares the code.
- Bug reports: use the issue template; never attach a ROM or save file.
