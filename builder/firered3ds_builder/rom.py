"""Recognise the player's ROM.

Clean Pokémon FireRed (USA) rev 1 (BPRE) and LeafGreen (USA, Europe) rev 1
(BPGE) dumps (16 MiB, by SHA-1) are recognised: the revisions the ports are
built from. Every other LeafGreen cartridge (all countries/revisions) is
also recognised by hash — see LEAFGREEN_VARIANTS — and refused with a clear
message until a release ships a payload variant (recipe + executable) made
from that exact ROM, at which point its SHA-1 joins the supported list and
it builds like the others. A trimmed dump (trailing 0xFF removed) is padded
back before it is checked; a .zip holding a single .gba is opened directly.
The ROM is only ever read into memory: it is never copied, written or sent
anywhere.
"""

from __future__ import annotations

import hashlib
import io
import zipfile
from dataclasses import dataclass
from pathlib import Path

from .errors import BuilderError

SUPPORTED_SHA1 = "dd5945db9b930750cb39d00c84da8571feebf417"
# Fingerprints: libretro-database/metadat/no-intro/Nintendo - Game Boy Advance.dat
# The English game first; each other language is built when the release has
# its variant (a payload subfolder with that ROM's recipe and executable).
LEAFGREEN_SHA1 = "7862c67bdecbe21d1d69ce082ce34327e1c6ed5e"
ROM_PROFILES = {
    "BPRE": SUPPORTED_SHA1,
    "BPGE": LEAFGREEN_SHA1,
    "BPRS": "ab8f6bfe0ccdaf41188cd015c8c74c314d02296a",
    "BPRF": "fc663907256f06a3a09e2d6b967bc9af4919f111",
    "BPRD": "18a3758ceeef2c77b315144be2c3910d6f1f69fe",
    "BPRI": "66a9d415205321376b4318534c0dce5f69d28362",
    "BPRJ": "7c7107b87c3ccf6e3dbceb9cf80ceeffb25a1857",
}
# Every LeafGreen cartridge ever released, by SHA-1. Fingerprints:
# libretro-database/metadat/no-intro/Nintendo - Game Boy Advance.dat
# (No-Intro), cross-checked against gbhwdb.gekkio.fi cartridge variants.
# All are 16 MiB. There is no Korean LeafGreen. The USA/Europe English
# cartridge is one ROM (BPGE; some European boards are stamped AGB-BPGP-1
# but carry the same BPGE ROM). "status" is what the builder does today:
# supported = builds now; the rest are recognised and refused with the
# reason, until a release payload variant is made from that ROM.
LEAFGREEN_VARIANTS = {
    "7862c67bdecbe21d1d69ce082ce34327e1c6ed5e": {
        "name": "Pokemon LeafGreen (USA, Europe, Rev 1)", "code": "BPGE",
        "language": "English", "status": "supported", "reason": ""},
    "574fa542ffebb14be69902d1d36f1ec0a4afd71e": {
        "name": "Pokemon LeafGreen (USA, Europe, Rev 0)", "code": "BPGE",
        "language": "English", "status": "recognised",
        "reason": "Rev 0 needs its own recipe/executable variant; only Rev 1 is built so far"},
    "0802d1fb185ee3ed48d9a22afb25e66424076dac": {
        "name": "Pokemon Blattgruene Edition (Germany)", "code": "BPGD",
        "language": "German", "status": "recognised",
        "reason": "the German build has not been made/tested yet (language overlay route)"},
    "f9ebee5d228cb695f18ef2ced41630a09fa9eb05": {
        "name": "Pokemon Edicion Verde Hoja (Spain)", "code": "BPGS",
        "language": "Spanish", "status": "recognised",
        "reason": "the Spanish build has not been made/tested yet (language overlay route)"},
    "4b5758c14d0a07b70ef3ef0bd7fa5e7ce6978672": {
        "name": "Pokemon Version Vert Feuille (France)", "code": "BPGF",
        "language": "French", "status": "recognised",
        "reason": "the French build has not been made/tested yet (language overlay route)"},
    "a1dfea1493d26d1f024be8ba1de3d193fcfc651e": {
        "name": "Pokemon Versione Verde Foglia (Italy)", "code": "BPGI",
        "language": "Italian", "status": "recognised",
        "reason": "the Italian build has not been made/tested yet (language overlay route)"},
    "5946f1b59e8d71cc61249661464d864185c92a5f": {
        "name": "Pocket Monsters LeafGreen (Japan, Rev 0)", "code": "BPGJ",
        "language": "Japanese", "status": "recognised",
        "reason": "Japanese needs extra engine work first (text encoding, font, keyboard, port UI text)"},
    "de9d5a844f9bfb63a4448cccd4a2d186ecf455c3": {
        "name": "Pocket Monsters LeafGreen (Japan, Rev 1)", "code": "BPGJ",
        "language": "Japanese", "status": "recognised",
        "reason": "Japanese needs extra engine work first (text encoding, font, keyboard, port UI text)"},
    "62b9fc77549dbc67032eb6cbd0ea6ad3b825690f": {
        "name": "Pokemon LeafGreen (USA, Europe, Rev 10, Switch)", "code": "BPGE",
        "language": "English", "status": "recognised",
        "reason": "that is the Nintendo Switch re-release ROM, not a GBA cartridge dump; "
                  "use a dump of your GBA cartridge (Rev 1)"},
}
ROM_SIZE = 16 * 1024 * 1024

# Install identity per game, matching the executable's compiled-in paths
# (3ds_port/include/3ds_data.h and the Makefile's APP_FILE): the SD-card
# folder under 3ds/, the data pack the executable looks for there, and the
# release executable's file stem. FireRed language variants share FireRed's.
GAMES = {
    "BPRE": {"app_dir": "firered3ds", "pak_name": "firered3ds.pak",
             "exe_stem": "FireRed3DS", "title": "Pokémon FireRed 3DS"},
    "BPGE": {"app_dir": "leafgreen3ds", "pak_name": "leafgreen3ds.pak",
             "exe_stem": "LeafGreen3DS", "title": "Pokémon LeafGreen 3DS"},
}
for _lang in ("BPRS", "BPRF", "BPRD", "BPRI", "BPRJ"):
    GAMES[_lang] = GAMES["BPRE"]
for _lang in ("BPGS", "BPGF", "BPGD", "BPGI", "BPGJ"):
    GAMES[_lang] = GAMES["BPGE"]


def game_for_code(code: str) -> dict:
    """Install identity for a ROM code; FireRed's for anything unknown."""
    return GAMES.get(code, GAMES["BPRE"])


KNOWN_CODES = {
    "BPRE": "Pokemon FireRed (USA, Rev 1)",
    "BPRJ": "Pokemon FireRed (Japan)",
    "BPRS": "Pokemon FireRed (Spain)",
    "BPRD": "Pokemon FireRed (Germany)",
    "BPRF": "Pokemon FireRed (France)",
    "BPRI": "Pokemon FireRed (Italy)",
    "BPGE": "Pokemon LeafGreen (USA, Europe, Rev 1)",
    "BPGJ": "Pocket Monsters LeafGreen (Japan)",
    "BPGS": "Pokemon LeafGreen (Spain)",
    "BPGD": "Pokemon LeafGreen (Germany)",
    "BPGF": "Pokemon LeafGreen (France)",
    "BPGI": "Pokemon LeafGreen (Italy)",
    "BPEE": "Pokemon Emerald",
    "AXVE": "Pokemon Ruby",
    "AXPE": "Pokemon Sapphire",
}


@dataclass
class Rom:
    data: bytes
    sha1: str
    title: str
    code: str
    source: Path


def _unzip(data: bytes) -> bytes:
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        names = [n for n in zf.namelist() if n.lower().endswith((".gba", ".agb", ".bin"))]
        if len(names) != 1:
            raise BuilderError("The ZIP file must contain exactly one .gba file.", code="rom_zip_contents")
        return zf.read(names[0])


def header(data: bytes) -> tuple[str, str]:
    if len(data) < 0xC0:
        return "", ""
    title = data[0xA0:0xAC].split(b"\0")[0].decode("ascii", "replace")
    code = data[0xAC:0xB0].decode("ascii", "replace")
    return title, code


def check_rom_bytes(data: bytes, source: Path, supported: tuple[str, ...] | None = None) -> Rom:
    """Recognise ROM bytes already in memory (the web builder has no file)."""
    if source.suffix.lower() == ".zip":
        try:
            data = _unzip(data)
        except zipfile.BadZipFile as exc:
            raise BuilderError("The ROM file could not be read.", str(exc), code="rom_unreadable") from exc
    if len(data) > ROM_SIZE:
        raise BuilderError("This file is larger than a GBA cartridge; it is not the supported ROM.",
                           code="rom_too_large")
    if len(data) < ROM_SIZE:
        # A trimmed dump: the cartridge's trailing 0xFF fill was cut off.
        data = data + b"\xff" * (ROM_SIZE - len(data))
    title, code = header(data)
    sha1 = hashlib.sha1(data).hexdigest()
    if supported is None:
        supported = tuple(ROM_PROFILES.values())
    if sha1 not in supported:
        variant = LEAFGREEN_VARIANTS.get(sha1)
        if variant is not None:
            # A real LeafGreen cartridge this release cannot build yet:
            # name it exactly and say why, never mis-build it.
            raise BuilderError(
                "This is %s — recognised, but not supported yet." % variant["name"],
                "Why: %s. Supported today: Pokemon LeafGreen (USA, Europe, Rev 1), "
                "SHA-1 %s." % (variant["reason"], LEAFGREEN_SHA1),
                code="rom_variant_unsupported")
        codes = [c for c, s in ROM_PROFILES.items() if s in supported] or ["BPRE"]
        names = " or ".join(KNOWN_CODES[c] for c in codes)
        what = KNOWN_CODES.get(code)
        if what and code not in codes:
            raise BuilderError("This ROM is %s. Only %s is supported." % (what, names),
                               code="rom_wrong_game")
        if code in codes:
            raise BuilderError(
                "This is a %s ROM, but not an unmodified one." % what,
                "Patched, hacked or bad dumps are not supported. Use a clean dump of your cartridge "
                "(SHA-1 %s)." % ROM_PROFILES[code], code="rom_modified")
        raise BuilderError("This file is not the supported ROM.",
                           "Expected %s, SHA-1 %s." % (names, " or ".join(ROM_PROFILES[c] for c in codes)),
                           code="rom_unsupported")
    return Rom(data=data, sha1=sha1, title=title, code=code, source=source)


def load_rom(path: Path, supported: tuple[str, ...] | None = None) -> Rom:
    path = Path(path)
    if not path.is_file():
        raise BuilderError("The ROM file was not found:\n%s" % path.name, code="rom_not_found")
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise BuilderError("The ROM file could not be read.", str(exc), code="rom_unreadable") from exc
    return check_rom_bytes(data, path, supported)
