from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path
from sys import argv

f = Path(argv[1])
assert sha256(f.read_bytes()).hexdigest() == "d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
s = run_path(str(f))
s["frozen_controls"]()
E, S, pell, W = (s[k] for k in ("E", "S", "pell", "W"))
A = E + S*64631324164245514393583497656027420890866667
B = S*280022543739129545452861894442299335787885807
Q = 1621*(10079*1439*90227)**2

def V(u, m):
    return W(pell(A+B*u, m)[1])*pow(Q, -1, m)%m

p, h = 28411, 5399
assert s["prime"](p) and s["prime"](h)
assert pow(10, (h-1)//2, h) == 1
assert pow(11, (h-1)//2, h) == h-1
assert pow(10, (p-1)//2, p) == pow(11, (p-1)//2, p) == p-1
for u, e, z in [(1347535903811918, 1, 50670739),
                 (1556143439790679, 2, 250384764787)]:
    assert V(u, 440) == 361 and V(u, p*p) == p*15040
    assert V(u, h**(e+1)) == h**e*(2848 if e == 1 else 3895)
    M = p*h**e
    assert (z*z-10)*(z*z+1)*(z*z+10)%M == 0
    D = gcd(M, z*z-10)
    assert D == h**e
    print(u, M, z, D, (-1)**((D-1)//2))
