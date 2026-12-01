"""Verify the matched-size #1817 control prime without PARI."""
from hashlib import sha256
from json import loads
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
# The earlier, separately pinned #1760 checker provides exact curve arithmetic
# and also replays the distinct literal neighbor N = C - 2370**2.
from_literal = run_path(str(root / "sources/1760/verify.py"))
multiply = from_literal["mul"]
p = 1048583
a = 64584252276808840355712564329235526747142158231
n = p**26 * (a*a + 83560**2) - 2370**2
assert n.bit_length() == 832
rows = loads((root / "control-primecert.json").read_bytes())
assert len(rows) == 31
for modulus, trace, cofactor, coefficient, (x, y) in rows:
    assert modulus == n and gcd(n, 6) == 1 and cofactor > 0
    q, remainder = divmod(n + 1 - trace, cofactor)
    assert not remainder and (isqrt(isqrt(n)) + 2)**2 < q < n
    b = (y*y - x*x*x - coefficient*x) % n
    assert gcd(4*coefficient**3 + 27*b*b, n) == 1
    point = multiply((x % n, y % n), cofactor, n, coefficient)
    assert point is not None and multiply(point, q, n, coefficient) is None
    n = q
# This single proven prime divisor of n-1 is large enough for Pocklington.
q = 6875903501
assert n == 9630022802692208533 and (n-1) % q == 0 and q*q > n
assert all(q % d for d in range(2, isqrt(q) + 1))
assert any(
    pow(a, n-1, n) == 1 and gcd(pow(a, (n-1)//q, n)-1, n) == 1
    for a in range(2, 20)
)
print("control prime", len(rows), n, sha256((root / "control-primecert.json").read_bytes()).hexdigest())
