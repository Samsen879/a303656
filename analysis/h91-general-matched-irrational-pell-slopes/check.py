from hashlib import sha256
from pathlib import Path
from runpy import run_path

assert sha256(Path("verify.py").read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path("verify.py")
R, M, K, T, pell = (s[x] for x in ("R", "M", "K", "T", "powring"))
m, j = 976844000, 15933
assert pell(1490*M*T, m) == (1, 0)
z = pell(2*(R+M*K), m)[1]
r, rem = divmod(10*z+j, 149)
assert rem == 0 and r % 10 == 7
D = 298*r*r
v2, rem = divmod(D*(200*z*z+36+11*D)-16, 100)
assert rem == 0
assert [v2 % p for p in (8,5,11,149)] == [1,1,9,125]
assert all(pow(v2, (p-1)//2, p) == 1 for p in (5,11,149))
assert R > 10**13*(1+j)**5
