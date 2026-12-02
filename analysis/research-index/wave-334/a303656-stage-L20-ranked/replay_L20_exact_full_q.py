from ctypes import (
    CDLL, POINTER, Structure, byref, c_int, c_size_t, c_void_p,
)
from ctypes.util import find_library
from math import isqrt, prod

lib = CDLL(find_library("gmp"))

class MPZ(Structure):
    _fields_ = [("alloc", c_int), ("size", c_int), ("limbs", c_void_p)]

P = POINTER(MPZ)

def bind(name, args, result=None):
    fun = getattr(lib, "__gmpz_" + name)
    fun.argtypes, fun.restype = args, result
    return fun

init = bind("init", [P])
clear = bind("clear", [P])
importz = bind("import", [P, c_size_t, c_int, c_size_t, c_int, c_size_t, c_void_p])
mul = bind("mul", [P, P, P])
lcm = bind("lcm", [P, P, P])
sizeinbase = bind("sizeinbase", [P, c_int], c_size_t)

class Integer:
    def __init__(self, value=None):
        self.z = MPZ()
        init(byref(self.z))
        if value is not None:
            data = value.to_bytes((value.bit_length()+7)//8, "little")
            importz(byref(self.z), len(data), -1, 1, 0, 0, data)

    def __del__(self):
        clear(byref(self.z))

    def bit_length(self):
        return sizeinbase(byref(self.z), 2)

def op(fun, a, b):
    out = Integer()
    fun(byref(out.z), byref(a.z), byref(b.z))
    return out

def product(values):
    stack = []
    for value in values:
        i = 0
        while i < len(stack) and stack[i] is not None:
            value = op(mul, value, stack[i])
            stack[i] = None
            i += 1
        if i == len(stack):
            stack.append(value)
        else:
            stack[i] = value
    out = Integer(1)
    for value in stack:
        if value is not None:
            out = op(mul, out, value)
    return out

def reservoir(base, height):
    proper = [[] for _ in range(height+1)]
    for d in range(1, height//2+1):
        for n in range(2*d, height+1, d):
            proper[n].append(d)
    phi = [1]*(height+1)
    power = 1
    for n in range(1, height+1):
        power *= base
        phi[n], rem = divmod(power-1, prod(phi[d] for d in proper[n]))
        assert rem == 0
    return product(Integer(x) for x in phi[1:])

def prime_powers(bound):
    composite = bytearray(bound//2)
    for p in range(3, isqrt(bound)+1, 2):
        if not composite[p//2]:
            i = p*p//2
            composite[i::p] = b"\1"*((len(composite)-1-i)//p+1)
    block = [1 << (bound.bit_length()-1)]
    for i in range(1, len(composite)):
        if composite[i]:
            continue
        p = pe = 2*i+1
        while pe*p <= bound:
            pe *= p
        block.append(pe)
        if len(block) == 256:
            yield Integer(prod(block))
            block.clear()
    if block:
        yield Integer(prod(block))

q = product(prime_powers(2**26))
r3, r5 = reservoir(3, 27225), reservoir(5, 10000)
q3 = op(lcm, q, r3)
Q = op(lcm, q3, r5)
receipt = tuple(x.bit_length() for x in (q, r3, r5, q3, Q))
assert receipt == (96817986, 357097712, 70580784, 453562528, 523994786)
bits = receipt[-1]
print("literal modulus bits", receipt, flush=True)

import sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

def swap(source, old, new):
    assert source.count(old) == 1, old
    return source.replace(old, new, 1)

path = Path(sys.argv[1]).resolve() / "a303656-stage-L20-ranked/replay_L20_adaptive_stepanov.py"
raw = path.read_bytes()
assert sha256(raw).hexdigest() == (
    "6f164e0ac082d43d50b0abce21382548c08ebd2c2e47c3a2289de9a3805dc5b7"
)
s = raw.decode()
ell = 2*(bits+231)
assert ell < 250*2**22 and 249*2**21 < bits-1
assert F(ell, 2**13)-(4*25820+400) == F(99321737, 4096)
L = F(ell, 2**50)
mark = F(693147, 10**6)*(bits+230)
fmark = f"F({mark.numerator},{mark.denominator})"
qmark = f"Q({mark.numerator},{mark.denominator})"

s = swap(s, "ell = 251*2**22", f"ell = {ell}")
s = swap(s, "assert c0/2-F(1003,1000)*Z-F(29658580089,100)-230*F(7,10) > 900000",
         f"assert c0/2-{fmark} == F(693147,10**6)")
s = swap(s, "F(251,268435456)", f"F({L.numerator},{L.denominator})")
s = swap(s, "251/268435456", str(L))
s = swap(s, '"900000"', '"0"')
for old, new, count in (
    ("C/2-F(1003,1000)*Z-K0-230*u2", f"C/2-{fmark}", 1),
    ("C/2-F(1003,1000)*Z-K-230*u2", f"C/2-{fmark}", 2),
    ("C/2-Q(1003,1000)*Z-K-230*U2", f"C/2-{qmark}", 2),
):
    line = f"    assert b.count({old!r})=={count}\n    b=b.replace({old!r},{new!r})\n"
    slot = "    bmark = "
    s = swap(s, slot, f"    base += {line!r}\n"+slot)

s = swap(s, "(56744262141173,36581425812560)", "(56893936708614,36677918196458)")
s = swap(s, '("73065207732379122","73032740681268712")',
            '("73308707369706295","73276159105366689")')
sys.argv = sys.argv[:4] + ["early"]
exec(compile(s, "<actual-full-Q adaptive replay>", "exec"), {"__name__": "audit"})
