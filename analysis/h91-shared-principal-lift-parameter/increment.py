from runpy import run_path
import sys

s = run_path(sys.argv[1])
p, M, v, x, y = (s[k] for k in ("p", "M", "G0", "x", "y"))
assert (p, M) == (8566145281, p*p)
N = 9*29*37

def first(z):
    assert z % p == 1
    return (z-1)//p

V = first(pow(v,N,M))
assert V == 7980198405

for u, digits, losses, k in (
    (x, (11,32), (6158469369,992158947), 73318153059206),
    (y, (15,7), (6991606951,2343490214), 39708678237824),
):
    assert pow(v,k,M) == u
    assert pow(v,k+N,M) != u
    U = first(pow(u,N,M))
    for q,a,loss in zip((29,37), digits, losses):
        assert k % q == a
        z = pow(u*pow(v,-a,M)%M, N//q, M)
        assert first(z) == loss != 0
        assert q*loss % p == (U-a*V) % p
print("PASS unequal canonical digits and common exact lifts")
