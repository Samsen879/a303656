from math import isqrt

p, ell = 1009, 326964431
assert all(all(n % d for d in range(2, isqrt(n)+1)) for n in (p, ell))
assert ell % p == p-1 and ell % 12 == 11
n = pow(864*65*65, -1, p)
alpha = tuple(-4*n*n*65*h % p for h in (260,520))
assert alpha == (303,606)
assert [s*16*alpha[0]*d % p for d in (1,11) for s in (1,-1)] == [
    812,197,860,149]
D = (0,1,3,4)
args = sorted({a*(y-x) % p for x in D for y in D if x != y for a in alpha})

# Pairs represent a+b*i in F_(ell^2), with i^2=-1.
def mul(x,y):
    a,b=x
    c,d=y
    return (a*c-b*d)%ell, (a*d+b*c)%ell

q = (220428027,1141261)
r = (1,0)
for _ in range(p):
    r = mul(r,q)
assert r == (1,0) and q != (1,0)
assert sum(x*x for x in q) % ell == 1

c = 2*q[0] % ell
assert c == 113891623
C = [2,c]
for j in range(2,p):
    C.append((c*C[-1]-C[-2]) % ell)
inv = [0]+[pow(u,-1,p) for u in range(1,p)]
discs = []
for t in args:
    T = -sum(C[(u+t*inv[u])%p] for u in range(1,(p+1)//2)) % ell
    disc = (T*T-4*p) % ell
    assert pow(disc,(ell-1)//2,ell) == 1
    discs.append(disc)

assert discs == [
    308028944,82301073,228238434,237796264,199853494,281556453,
    190427805,142164453,185834613,53067092,108552065,84346521]
assert [pow((1-a)*(1-b)%p,504,p)
        for a,b in ((812,197),(860,149))] == [p-1,1]
print("All twelve quadratics split. Candidate signs at w=1 are -1 and +1.")
