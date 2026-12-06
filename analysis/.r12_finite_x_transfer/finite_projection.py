from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

P = (7,19,31,11,71)
A = P+(43,)
B = A+(127,)
n = 363867122
assert n%216==2 and all(n%p==3 for p in P)

def label(phi,u,v,p):
    c,d = phi
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

r = n%216
J = [(c,d) for c,d in product(range(2),range(18))
     if (1,2,2,0,1,2,0,0)[(r-3**c-5**d)%8]
     and ((r-5**d)%3 or (r-5**d)%27 in (9,18))]
seed = {x:[(u,v) for u,v in product(range(315),range(5))
           if all(label(x,u,v,p)!=n%p for p in P)] for x in J}
phi = min(J,key=lambda x:(-len(seed[x]),x))
assert (phi,len(seed[phi]))==((0,5),1341)

def delta(T):
    return prod(F(p-1,p) for p in T)

live = [(u,v+5*j) for u,v in seed[phi] for j in range(7)
        if label(phi,u,v+5*j,43)!=n%43]
q = 64*27*25*7*prod(A)
assert n<q and q%127 and all(q%p==0 for p in A)
w = Counter(label(phi,u,v,127) for u,v in live)
S = F(len(live),315*35)/delta(A)
extensions = [F(len(live)-w[(n+j*q)%127],315*35)/delta(B)
              for j in range(127)]
assert len({(n+j*q)%127 for j in range(127)})==127
assert sum(extensions)/127==S
emp = sum(extensions[10:20])/10
assert emp!=S

def norm(m):
    h = Counter((a*a+b*b)%m for a,b in product(range(m),repeat=2))
    return [F(h[x],m) for x in range(m)]

assert sum(norm(25))/25==1
N2,N3 = norm(64),norm(27)
R3 = (n-5**5)%27
assert R3==9 and N3[R3]==F(4,3)
D = [[(n-label(phi,u,v,64))%64 for u in range(8)] for v in range(8)]
choose = [row.index(4) for row in D]
assert all(len(set(row))==8 and {x%8 for x in row}=={4} for row in D)
assert N2[4]==2 and any(N2[x]==0 for row in D for x in row)
assert pow(9,8,64)==pow(5,18*8,64)==1
for p in A:
    m = 49 if p==7 else p
    assert pow(9,315,m)==pow(5,18*35,m)==1
    N = norm(m)
    assert all(N[x]==F(p+1,p) for x in range(m) if x%p)

lb = F(1,36*8)*N2[4]*N3[R3]*F(len(live),315*35)
lb *= prod(F(p+1,p) for p in A)
assert lb==F(1,108)*prod(1-F(1,p*p) for p in A)*S
print("q, surviving labels, S_A:",q,len(live),S)
print("empirical minus Haar:",emp-S)
print("dyadic choices, low densities:",choose,N2[4],N3[R3])
print("restricted contribution:",lb)
