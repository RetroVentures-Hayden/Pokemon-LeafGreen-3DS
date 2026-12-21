"""Which game a release/site build is for.

This fork is the LeafGreen project, so leafgreen is the default everywhere;
firered stays selectable so the upstream release flow still works.
"""
from __future__ import annotations

GAMES = {
    "leafgreen": {
        "key": "leafgreen",
        "app": "LeafGreen3DS",               # executable / asset file stem
        "title": "Pokémon LeafGreen 3DS",
        "game_name": "Pokémon LeafGreen",
        "app_dir": "leafgreen3ds",           # SD-card folder under 3ds/
        "recipe_name": "leafgreen3ds.recipe",
        "pak_name": "leafgreen3ds.pak",
        "icon_large": "leafgreen_icon_large.png",
        "logo": None,                        # no wide logo yet; icon stands in
        "repo": "RetroVentures-Hayden/Pokemon-LeafGreen-3DS",
        "english_code": "BPGE",
        "lang_codes": {"BPGS": "es", "BPGF": "fr", "BPGI": "it",
                       "BPGD": "de", "BPGJ": "ja"},
        "synthetic_codes": (b"BPGE", b"BPGS"),
        "rom_list": "USA / Europe (Rev 1), English. The builder verifies the "
                    "cartridge by SHA-1 and refuses anything else by name.",
    },
    "firered": {
        "key": "firered",
        "app": "FireRed3DS",
        "title": "Pokémon FireRed 3DS",
        "game_name": "Pokémon FireRed",
        "app_dir": "firered3ds",
        "recipe_name": "firered3ds.recipe",
        "pak_name": "firered3ds.pak",
        "icon_large": "icon_large.png",
        "logo": "FireRed 3DS.png",
        "repo": "NachoGonzalez2001/Pokemon-FireRed-3DS",
        "english_code": "BPRE",
        "lang_codes": {"BPRS": "es", "BPRF": "fr", "BPRI": "it",
                       "BPRD": "de", "BPRJ": "ja"},
        "synthetic_codes": (b"BPRE", b"BPRS"),
        "rom_list": "USA (Rev 1) English, or the Spain/France/Germany/Italy "
                    "cartridges. The builder verifies by SHA-1.",
    },
}

DEFAULT = "leafgreen"


def get(name: str | None) -> dict:
    return GAMES[name or DEFAULT]


def add_argument(ap) -> None:
    ap.add_argument("--game", choices=sorted(GAMES), default=DEFAULT,
                    help="which game to package (default: %(default)s)")
