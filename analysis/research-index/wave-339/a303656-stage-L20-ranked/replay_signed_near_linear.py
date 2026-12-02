import sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

ell, qbits, full, k = 394000000, 292119629, 384928028, 400
guard_bits = max((full+501)//2, (qbits+1001)//2)
assert guard_bits == 192464264 and guard_bits+230 < ell//2
assert 7+qbits+2*k < ell and 1+qbits < 2**29
assert F(ell,1600)-3*25820-400 == 168390
signed = (8+24-k, 4+24-ell//2,
          8+24+58+k+(qbits-ell+1)//2, 24+qbits-ell)
raw = (4+22+25820+60000000+50000000-ell//2,
       73+(50000000-60000000)//2, 22+32+full-ell)
assert signed == (-368,-196999972,-50939695,-101880347)
assert raw == (-86974154,-4999927,-9071918)
assert max(signed+raw) < -360

path = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_short_phase.py"
data = path.read_bytes()
assert sha256(data).hexdigest() == (
    "b1da33d9e7190a500816af503429da0185188371ddb257b51c3f0f819ba59f9f")
s = data.decode()

def swap(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

swap("ell, qbits = 584240000, 292119629", f"ell, qbits = {ell}, {qbits}")
swap("assert F(ell, 1600)-3*25820-400 == 287290",
     "assert F(ell, 1600)-3*25820-400 == 168390")
swap('== 287290")', '== 168390")')
swap("          22+32+384928028-ell, 3+22+qbits-ell//2)",
     "          22+32+384928028-ell, -368)")
swap("(-182094154, -4999927, -199311918, -346)",
     "(-86974154, -4999927, -9071918, -368)")
swap('f"assert ell//2 > {qbits}+230"', f'"assert ell//2 > {guard_bits}+230"')
swap('f"bits, ell = {qbits}, {{ell}}"', f'f"bits, ell = {guard_bits}, {{{{ell}}}}"')
swap("(79841520354312,51471832565546)", "(100405737152739,64729269496689)")
swap('("108525134425997140","108489492684870818")',
     '("152047980032272648","152003448151605211")')
exec(compile(s, "<completed signed lattice replay>", "exec"))

