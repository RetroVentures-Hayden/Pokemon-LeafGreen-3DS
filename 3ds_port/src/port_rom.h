/* The ROM the data pack must come from (3ds_data.c): the rev 1 USA ROM of
   the game this executable is built as (GAME_VERSION, selected through
   GAME_VERSION_$(GAME_VERSION) in the Makefile). The FireRed identity is
   the one upstream.lock pins. A language build replaces this file with its
   ROM's (tools/lang/build_lang.py). */
#if defined(GAME_VERSION_LEAFGREEN)
#define PORT_ROM_SHA1 \
    0x78, 0x62, 0xc6, 0x7b, 0xde, 0xcb, 0xe2, 0x1d, 0x1d, 0x69, \
    0xce, 0x08, 0x2c, 0xe3, 0x43, 0x27, 0xe1, 0xc6, 0xed, 0x5e
#define PORT_ROM_NAME "Pokemon LeafGreen (USA, Rev 1)"
#else
#define PORT_ROM_SHA1 \
    0xdd, 0x59, 0x45, 0xdb, 0x9b, 0x93, 0x07, 0x50, 0xcb, 0x39, \
    0xd0, 0x0c, 0x84, 0xda, 0x85, 0x71, 0xfe, 0xeb, 0xf4, 0x17
#define PORT_ROM_NAME "Pokemon FireRed (USA, Rev 1)"
#endif
