from hashlib import sha256
from math import isqrt
from pathlib import Path
import sys

src = Path(sys.argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
)
ns = {}
exec(compile(src, sys.argv[1], "exec"), ns)
E, S, pell, W = (ns[k] for k in ("E", "S", "pell", "W"))
assert pell(E, 10)[1] == 8 and pell(S, 10) == (1, 0)
assert E > 0 and S > 0 and ns["BASE"][1] == 2496966

# Verify the exact residue tests on representatives.
for z in (8, 18, 28):
    for k in range(22, 223):
        if k % 25 not in (3, 22):
            continue
        c = (k*k - 9)//5
        rad = 4*k*k*z*z + 5 - c*c
        assert W(z) == (10*z*z-c)**2 + rad
        assert rad % 5 == 4
        assert (rad % 8 in (0, 1, 4)
                and rad % 16 in (0, 1, 4, 9)) == (k % 4 == 2)
        if k % 4 == 2:
            assert rad % 32 == 4

k, M = 22, (95**2 - 5)//4
small = [e for e in range(1, isqrt(M)+1)
         if M % e == 0 and (25*e*e - 11) % k == 0]
assert small == [11] and (11 + M//11) % (2*k) == 40
assert 1000**5 < (20*ns["BASE"][1])**2

k, z, y = 542, 60, 27902
c = (k*k - 9)//5
assert c == 58751 and c % 5 == 1
assert y*y == 4*k*k*z*z + 5 - c*c
assert W(z) == (-22751)**2 + y*y
print("Protected checks, frozen cover obstruction, and split control passed")
