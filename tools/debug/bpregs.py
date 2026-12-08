"""Log registers and the C strings at a0-a2 and sp at code breakpoints, from a savestate. PPSSPP runs with --log
(and memory exceptions set to break), so a game crash leaves its SIGSEGV pc and MIPS call stack in OUT/ppsspp.log.

    python -X utf8 tools/debug/bpregs.py ISO STATE OUT "6 circle;200 -" ADDR [ADDR..]

Unlike bplog.py it never reads the stack words (a stop on state load has a bogus sp). Issue #4 found this way.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pspdbg
from pspdbg import psp

_init = psp.Run.__init__


def _run_logged(self, emu, iso, out, state=None, memstick=None, extra=()):
    _init(self, emu, iso, out, state, memstick, [*extra, '--memread=break', '--memwrite=break', '--break=break', '--log'])


def main():
    iso, state, out, steps = sys.argv[1:5]
    bps = [int(x, 16) for x in sys.argv[5:]]
    psp.Run.__init__ = _run_logged
    s = pspdbg.Session(iso, out, state)
    n = [0]

    def cstr(a):
        if not 0x08800000 <= a < 0x0a000000: return ''
        return s.read(a, 128).split(b'\0')[0].decode('cp932', 'replace')

    def hit(s, r):
        if n[0] > 60: return
        n[0] += 1
        if r['pc'] not in bps: print('NON-BP STOP', flush=True)
        print(f"f{s.frame()} pc={r['pc']:08x} ra={r['ra']:08x} sp={r['sp']:08x} "
              + ' '.join(f"{k}={r[k]:08x}" for k in ('a0', 'a1', 'a2', 'a3', 't0', 's0', 'v0')), flush=True)
        for k in ('sp', 'a0', 'a1', 'a2'):
            t = cstr(r[k])
            if t: print(f'   {k}: {t!r}', flush=True)
    try:
        s.run_to(1)
        for b in bps: s.bp(b)
        s.play(psp.parse_route(steps), hit, 1)
        s.shot('final.png')
    finally:
        s.close()


if __name__ == '__main__':
    main()
