"""Recompute the fixed support premise in exact arithmetic via GNU MP."""
import ctypes
import sys
from pathlib import Path
from base2_compositeness import GMP, original_R, shahex

R=original_R(Path(sys.argv[1]))
engine=GMP()
z=GMP.Z()
engine.init(ctypes.byref(z))
try:
    assert engine.set_str(ctypes.byref(z),format(R,'x').encode(),16)==0
    predicate=getattr(engine.lib,'__gmpz_perfect_power_p')
    predicate.argtypes=[ctypes.POINTER(GMP.Z)]
    predicate.restype=ctypes.c_int
    assert predicate(ctypes.byref(z))==0
finally:
    engine.clear(ctypes.byref(z))
x=engine.power(2,R-1,R)
assert x!=1
assert shahex(x)=='b31c26e6dc9e9b2c8b77c794ae5315cc752bf1eff1e1c6f2782448b1cdfbc9e6'
print('PASS: literal R is composite and is not a perfect power; two distinct supports exist')
