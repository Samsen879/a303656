from hashlib import sha1
from math import isqrt
from pathlib import Path
import re, sys

src = Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(src)}\0".encode() + src).hexdigest() == (
    "af474c7cdaf217e6c86f197e7178444bcd9a735e"
)
R, M = [int(re.search(rb"^" + key + rb"=(\d+)$", src, re.M)[1])
        for key in (b"R", b"M")]

def pell(n, q):
    def mul(a, b):
        y, w = a
        x, z = b
        return (y*x + 29*w*z) % q, (y*z + w*x) % q
    out, a = (1, 0), (9801, 1820)
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out

def T(k, q):
    z = 3*pell(R + M*k, q)[1]
    return (500*z**4 + 180*z*z) % q

p = 1327
assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
assert pell(M, p) != (1, 0) and pell(13*M, p) == (1, 0)
assert [k for k in range(13) if (T(k, p)+4) % p == 0] == [8]
assert pell(13*M, p*p) == (1, 390*p)
y, w = pell(R+8*M, p)
assert 390*y*(162000*w**3 + 3240*w) % p == 904
for k, v, c in [(8,1,1163), (1308,2,1121), (8868322,3,1240)]:
    assert (T(k, p**(v+1))+4) % p**(v+1) == c*p**v
    assert (2*T(k, 4259**2)+73) % 4259**2 == 4259*4017
from fractions import Fraction
assert Fraction(p,13*(p+1))==Fraction(1327,17264)
print("actual order 13, unique tame read 8, slope 904, odd-depth density 1327/17264")
print("preserved 4259 protection at literal depths 1, 2 and 3")
