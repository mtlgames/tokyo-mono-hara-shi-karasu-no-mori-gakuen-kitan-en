"""Open the Bonds screen (相関図) on the city map with chosen people at My Room (row 3): person ids at row+0xD4
(5 x s16), count at row+0xDE (docs/re/debug.md §Bonds). 1-3 ids give the three layouts (1,2 / 1,2,3 / 2,3,4 ...).

    python -X utf8 tools/debug/bonds.py ISO OUT ID[,ID..] [ROUTE] [--shots]     # OUT/final.png

Uses work/states/city_map.ppst (env STATE overrides). A savestate holds the EBOOT code in RAM: after an engine
change re-warp field_ch01/myroom/city_map from a cold boot, or the old code runs."""
import os, struct, sys
sys.path.insert(0, 'tools/debug')
import pspdbg
from pspdbg import psp
iso, out, ids = sys.argv[1], sys.argv[2], [int(x, 0) for x in sys.argv[3].split(',')]
route = sys.argv[4] if len(sys.argv) > 4 else '6 square;240 -'
shots = '--shots' in sys.argv
s = pspdbg.Session(iso, out, os.environ.get('STATE', 'work/states/city_map.ppst'))
try:
    row = 0x08D1A2F0 + 3 * 0x34
    pad = ids + [-1] * (5 - len(ids))
    s.write(row + 0xd4, struct.pack('<5hh', *pad, len(ids)))
    steps = [(10, set())] + psp.parse_route(route)
    if shots:
        f = 0
        for i, st in enumerate(steps):
            f = s.play([st], None, f)
            s.shot(f'step{i:02d}.png')
    else:
        s.play(steps)
    s.shot('final.png')
finally:
    s.close()
