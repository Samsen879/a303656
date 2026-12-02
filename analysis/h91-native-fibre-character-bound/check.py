from fractions import Fraction
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

path = Path("prior_check.py")
assert sha256(path.read_bytes()).hexdigest() == (
    "22ac503645d30296dbbd251b7d8e0cb64c568c34b8bf83d8e56b389f612b4dc1"
)
v = run_path(str(path))
power, prime, jac, torus = (
    v[k] for k in ("power", "prime", "jac", "torus")
)
e, L, D, c, t0 = (v[k] for k in ("e", "L", "D", "c", "t0"))

q, n = 3476550929, 217284433
r, rem = divmod(c, q)
assert rem == 0 and gcd(q, r) == 1 and prime(q)
assert n == 59*3682787 and prime(59) and prime(3682787)
assert jac(10, q) == 1 and q-1 == 16*n and gcd(D, 5*n) == 1

M = 299110139256367368046274982189512590589393887855763753
assert gcd(M, n) == 1
assert power(e, 2*L*D*M, r, 10) == (1, 0)
assert gcd(r, power(torus(t0, r), 20*M, r, 10)[0]-1) == 1

step = power(e, 2*L*D, q, 10)
assert power(step, n, q, 10) == (1, 0)
assert all(power(step, n//s, q, 10) != (1, 0) for s in (59, 3682787))
assert power(torus(t0, q), 4*n, q, 10) == (q-1, 0)
assert jac(-1, q) == 1 and 58962**2 < q < 58963**2
assert Fraction(186*58963+6, 4*(q-1)) < Fraction(789, 10**6)
assert Fraction(126*58963+2, 4*(q-1)) < Fraction(535, 10**6)
assert Fraction(1, 4) + Fraction(
    6 + 2*(10*16*59-3)*58963, 4*(q-1)
) < Fraction(330027, 10**6)
print("PASS: fixed D-fibre character bound and conditional overlap bound")
