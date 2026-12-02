import sys
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, isqrt
from pathlib import Path

ell, previous_ell = 640000000, 769856518
full_bits, signed_bits = 384928028, 292119629
Z = 2**26
lo = F(693147, 10**6)

sieve = bytearray(Z//2)
for p in range(3, isqrt(Z)+1, 2):
    if not sieve[p//2]:
        i = p*p//2
        sieve[i::p] = b"\1"*((len(sieve)-1-i)//p+1)
inert_count = sum(not sieve[i] for i in range(3, Z//2, 2))
assert inert_count == 1979314

def inert_reservoir_bits(height, log_base_upper, expected):
    phi = list(range(height+1))
    for p in range(2,height+1):
        if phi[p] == p:
            for j in range(p,height+1,p):
                phi[j] -= phi[j]//p
    total = sum(phi[j] for j in range(1,height+1) if j % 4)
    assert total == expected
    return ceil((log_base_upper*total+height)/lo)

b3 = inert_reservoir_bits(24400,F(1099,1000),150805152)
b5 = inert_reservoir_bits(1500,F(161,100),570032)
protected = (105397943-105228126+1)+(33859934-33838634+1)
assert 26*inert_count+b3+b5+protected+8+10 == signed_bits

divisor_bits, cutoff_bits = 50000000, 60000000
assert F(full_bits,8)+256*29 < divisor_bits
assert previous_ell+2 < 2**30
assert 1+full_bits < 2**29
assert F(5008291,10**6)/(F(8,225)*F(13,100)) < 2**11
errors = (
    4+22+25820+cutoff_bits+divisor_bits-ell//2,
    72+1+(divisor_bits-cutoff_bits)//2,
    22+32+full_bits-ell,
    3+22+signed_bits-ell//2,
)
assert errors == (-209974154,-4999927,-255071918,-27880346)
assert max(errors) < -300
assert ell//2 < full_bits-3 and signed_bits+230 < ell//2
assert F(ell,1600)-3*25820-400 == 322140
c = F(99,100)*lo*ell
assert 2**28 < c < 2**29 and F(621,1000)*c > 2**28
assert int(2**28/(F(621,1000)*F(99,100)*lo))+1 == 629923392

# Exact modular projection control with an original repeated label.
labels = [3**u+5**v for u in range(4) for v in range(3)]
assert labels.count(28) == 2

def profile(m):
    out = [0]*m
    for a in range(m):
        for b in range(m):
            for shift in labels:
                out[(a*a+b*b+shift) % m] += 1
    return out

large = profile(120)
for d in (1,8,15,24,60):
    assert [sum(large[r::d]) for r in range(d)] == [
        (120//d)**2*x for x in profile(d)
    ]

path = Path(sys.argv[1]).resolve() / "a303656-stage-L20-ranked/replay_extra_band.py"
raw = path.read_bytes()
assert sha256(raw).hexdigest() == (
    "4b8ccfa0fa72a03f1f329350a1894ebe861f8e328c7bfaba52b28f6f12f54355"
)
s = raw.decode()

def swap(source, old, new):
    assert source.count(old) == 1, old
    return source.replace(old,new,1)

s = swap(s,"ell = 2*(bits+231)",f"ell = {ell}")
s = swap(s,"assert ell == 769856518",f"assert ell//2>{signed_bits}+230")
s = swap(s,"assert F(ell,1600)-3*25820-400 == F(322640259,800)",
         "assert F(ell,1600)-3*25820-400 == 322140")
# The scalar half-log guard now checks the signed lattice period.
# The full modulus is charged by the mixed-moment bounds above.
s = swap(s,'f"bits, ell = {bits}, {ell}"',f'f"bits, ell = {signed_bits}, {{ell}}"')
s = swap(s,"(68020556200317,43851050408272)","(75744892976690,48830803863172)")
s = swap(s,'("87737726172735720","87707221686204865")',
         '("100947127398517601","100913265276824304")')
exec(compile(s,"<conductor-split lattice replay>","exec"))

