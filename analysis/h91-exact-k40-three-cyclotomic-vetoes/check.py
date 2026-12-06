from hashlib import sha256
from pathlib import Path
from runpy import run_path

path = Path("verify_nine.py")
assert sha256(path.read_bytes()).hexdigest() == (
    "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
)
v = run_path(str(path))
R, M, pell = (v[k] for k in ("R", "M", "power"))
ell = 2*(R+40*M)
a = int("144049176345512854333982424611219654669311940541759027848109182001543"
        "32721789448111147688246557610572608254555226122676")
assert a % 8 == 4 and a % 9 == 0

def jacobi(x, n):
    x %= n
    sign = 1
    while x:
        while x % 2 == 0:
            x //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if x % 4 == n % 4 == 3:
            sign = -sign
        x, n = n % x, x
    return sign if n == 1 else 0

b = 457
for q, phase, z0, f0 in [
    ((b*b+1)//2, 1, 61483, 48856),
    (b**6+b**3+1, 1, 3186209142758601, 8879332060407913),
    ((b**8+1)//2, -1, 885904264819681887908, 497684799426695279485),
]:
    assert pow(b, 2*a, q) == phase % q
    z = pell(ell, q)[1]
    x = 17*phase
    f = (11*x*x+(100*z*z+18)*x-4) % q
    assert (z, f) == (z0, f0) and jacobi(f, q) == -1

q = 4259**2
z = pell(ell, q)[1]
assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017
print("PASS: literal k=40 candidate excluded")
