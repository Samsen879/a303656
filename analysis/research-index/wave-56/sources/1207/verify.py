from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys

n = int(sys.argv[1])
depth, expected = {
    16: (280000, "c8c9ee474f7afd4d0b6965dc560b79f57d142c0abb075cac1e2eeda2ccce5e78"),
    19: (330000, "2a4f2d2896b7e8fe6a07d688f913be3da2d9a8ca385c9789717431bb6c9896a0"),
}[n]
raw = Path(sys.argv[2]).read_bytes()
digest = sha256(raw).hexdigest()
assert digest == expected, (digest, expected)
rows = raw.decode("ascii").splitlines()
assert len(rows) == n+1 and rows[-1] == f"det=5^{depth}"
J = [list(map(int, row.split())) for row in rows[:-1]]
assert all(len(row) == n for row in J)
A = [[F(v) for v in row] + [F(i == j) for j in range(n)]
     for i, row in enumerate(J)]
for k in range(n):
    j = next(j for j in range(k,n) if A[j][k])
    A[k], A[j] = A[j], A[k]
    p = A[k][k]
    A[k] = [x/p for x in A[k]]
    for j in range(n):
        if j != k:
            t = A[j][k]
            A[j] = [x-t*y for x,y in zip(A[j],A[k])]
u = max(sum(map(abs,row[n:])) for row in A)
assert u < F(1,n+1) and u/(1-n*u) < 1

a = 348075
M = 4*84**2*2**37962
assert 0 < depth < a and 4*M < 2**38020 < 2**40000
assert (4*M//22+1)**22 > 5**a
assert (4*M//440+1)**44 > 5**(2*a+4)
print("PASS", n, depth, digest)
