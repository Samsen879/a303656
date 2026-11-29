from math import isqrt, prod

ps, roots, t = (7,11,47,59), (2,4,19,24), 20010
J = [(0,1),(0,2),(0,3),(0,1,2),(0,1,3),(0,2,3)]
menu = [[(30,0),(120,1)], [(1656,0),(276,1)],
        [(174,0),(348,1)], [(1380,0),(4830,1)],
        [(4350,0),(870,1)], [(4002,0),(48024,1)]]
S = [[3**(t+4+e)+5**(t+6+t*h) for e,h in row] for row in menu]
A,B,C = [3**(t+i)+5**(t+j) for i,j in ((3,0),(1,2),(4,6))]
K = 1+(B-A)//2
f = lambda u: A+u*u+(K-u)**2
X, M = 5**136076, prod(p*p for p in ps)
z = (K+isqrt(2*(X-A)-K*K))//2
assert max(A,B,C,*sum(S,[])) < X and f(z) <= X < f(z+1)

for r,row in enumerate(S):
    profiles = []
    for s in row:
        assert tuple(i for i,p in enumerate(ps) if (s-C)%p == 0) == J[r]
        profiles.append(tuple((s-C)//ps[i] % ps[i] for i in J[r]))
    assert profiles[0][0] == profiles[1][0] == r+1
    assert profiles[0][1:] != profiles[1][1:]

for omit in range(-1,6):
    R = [r for r in range(6) if r != omit]
    ds = [omit+1]
    for i,p in enumerate(ps[1:],1):
        bad = {(S[r][0]-C)//p % p for r in R if i in J[r]}
        ds.append(next(d for d in range(1,p) if d not in bad))
    base = 0
    for p,a,d in zip(ps,roots,ds):
        assert (f(a)-C)%p == 0 and (4*a-2*K)%p
        b = a+p*(((C+p*d-f(a))//p)*pow(4*a-2*K,-1,p)%p)
        q = M//p**2
        base += b*q*pow(q,-1,p**2)
    u = z+1+(base-z-1)%M
    v,n = K-u,f(u)
    assert X < n < 2*X
    assert n-A == u*u+v*v and n-B == (u-1)**2+(v-1)**2
    assert all((n-C)%p**2 == p*d for p,d in zip(ps,ds))
    if omit == -1:
        assert n%343 != C%343
    for r in R:
        for i,p in enumerate(ps):
            w = n-S[r][0]
            assert (w%p == 0 and w%p**2 != 0) if i in J[r] else w%p != 0

from itertools import product
F=[[[ (s-C)//ps[i]%ps[i] for i in J[r]] for s in row] for r,row in enumerate(S)]
def hits(ds):
    return sum(any(all(ds[i]!=v for i,v in zip(I,g)) for g in ff) for I,ff in zip(J,F))
num=best=0
for ds in product(*(range(1,p) for p in ps)):
    num+=1;best=max(best,hits(ds))
assert (num,best)==(160080,5)
print(num,"nonzero digit vectors; exact optimum",best)
