# Changelog

## v0.1.0-leafgreen — unreleased (packaging in progress)

First packaged LeafGreen release. The engine version stays 0.6.0
(`APP_VERSION` in `3ds_port/Makefile`, inherited from upstream); the
LeafGreen release version is v0.1.0-leafgreen.

### New in v0.1.0-leafgreen

- **LeafGreen USA/Europe Rev 1 supported** — builds, installs to
  `3ds/leafgreen3ds/`, and boots/runs on a real original 3DS XL
  (tested 2026-12-20).
- **Every LeafGreen cartridge recognised** by SHA-1 in the builder and
  web checker: USA/Europe Rev 0 and Rev 1, Germany, Spain, France,
  Italy, Japan Rev 0 and Rev 1, and the Switch Rev 10 ROM. Variants
  that cannot build yet are refused by exact name with the reason —
  never silently mis-built. (No Korean LeafGreen exists.)
- **Combined checker + builder page** — drop your dump once: the page
  identifies your exact variant and, for the supported Rev 1, builds
  the ready-to-copy install pack in your browser. Your ROM never
  leaves your device.
- LeafGreen title, leaf icon, own UniqueId and SD-card folder, separate
  from FireRed 3DS.
- Release/site tooling is game-selectable (`--game leafgreen|firered`),
  LeafGreen by default in this fork.

### Known limitations

- Only USA/Europe Rev 1 (English) builds today. German/Spanish/French/
  Italian need each language's ROM build + hardware test; Japanese
  needs text-encoding/font/keyboard engine work; Rev 0 needs its own
  recipe variant.
- Renewed encounter tables are still the original tables;
  LeafGreen-specific tables are not yet in.
- Screenshots show the engine's Kanto world from the FireRed build.
- Untested on New 3DS / 2DS models.
