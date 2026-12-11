#!/usr/bin/env python3
"""Build tape/prismrain.tap and tape/prismrain.tzx from src/prismrain.bas (no line numbers).

The program is typed into OpticBASIC running in the OpticOS headless rig and
saved with the ROM's own SAVE, so a built checkout of OpticOS is needed:

    OPTICOS=/path/to/OpticOS python3 tools/mktape_prismrain.py

OPTICOS defaults to a folder named OpticOS beside this repository.  The
checkout must be built (build/opticos.rom and build/opticos.sym, from
`make` or ./build.sh) and have its rig library (tools/rig/libz80.so, from
`make rig`; it is built automatically from tools/rig/z80.c if missing).
No ROM is copied into this repository.
"""
import os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OPTICOS = os.path.abspath(os.environ.get('OPTICOS', os.path.join(ROOT, '..', 'OpticOS')))
RIG = os.path.join(OPTICOS, 'tools', 'rig')
if not os.path.isfile(os.path.join(RIG, 'p3lib.py')):
    sys.exit('OpticOS checkout not found at %s; set OPTICOS=/path/to/OpticOS' % OPTICOS)
for f in ('build/opticos.rom', 'build/opticos.sym'):
    if not os.path.isfile(os.path.join(OPTICOS, f)):
        sys.exit('%s is missing; build OpticOS first (make or ./build.sh)' % os.path.join(OPTICOS, f))
sys.path.insert(0, RIG)
from p3lib import Basic
from rig import decode_pulses
b = Basic(); s = b.s
prog = [l.strip() for l in open(os.path.join(ROOT, 'src', 'prismrain.bas')) if l.strip()]
b.line('NEW'); b.enter(prog); s.mic_start(3)
b.line('SAVE "prismrain" AUTO start', 2_000_000_000)
print("\n".join(r for r in b.screen() if r.strip()))
got = decode_pulses(s.mic_pulses()); assert len(got) == 2, len(got)
blocks = [bytes(x) for x in got]
assert blocks[1][1:5] == b'OB\x01\x00'
OUT = os.path.join(ROOT, 'tape'); os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'prismrain.tap'), 'wb').write(b''.join(struct.pack('<H', len(x)) + x for x in blocks))
open(os.path.join(OUT, 'prismrain.tzx'), 'wb').write(b'ZXTape!\x1a\x01\x14' + b''.join(b'\x10' + struct.pack('<HH', 1000, len(x)) + x for x in blocks))
print('prismrain: %d bytes of program' % (blocks[0][12] | blocks[0][13] << 8))
