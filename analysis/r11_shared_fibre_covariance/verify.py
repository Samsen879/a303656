from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod

phases = ((1,5),(1,17))
assert all((2-3**c-5**d)%8 == 2 and (2-5**d)%27 in (9,18)
           for c,d in phases)

def panel(P):
    def order(a,p):
        return next(k for k in range(1,p) if pow(a,k,p)==1)
    U = lcm(*(order(9,p) for p in P))
    V = lcm(*(order(5**18,p) for p in P))
    masks = []
    for c,d in phases:
        M = [[0]*p for p in P]
        for k,(u,v) in enumerate(product(range(U),range(V))):
            for i,p in enumerate(P):
                r = (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p
                M[i][r] |= 1<<k
        masks.append(M)
    full = (1<<(U*V))-1
    def survivors(M,t):
        bad = 0
        for row,r in zip(M,t):
            bad |= row[r]
        return (full^bad).bit_count()
    return (prod(F(p,p-1) for p in P)/(U*V),
            [(t,*(survivors(M,t) for M in masks))
             for t in product(*(range(p) for p in P))])

inv = []
for P in ((7,), (7,11), (7,11,19)):
    Z, rows = panel(P)
    inv.append(sum(1/(Z*max(i,j)) for _,i,j in rows)/len(rows))
    if P[-1]<19:
        assert all(i==j for _,i,j in rows)
assert inv == [F(51,49),F(1563405,1500037),F(49661100,49228487)]
assert Z == F(1463,243000)
low = Counter((i,j) for _,i,j in rows if Z*i<=F(3,4))
assert low == {(110,110):25,(110,132):65,(115,115):25,(115,138):65}
for n,t in [(41042,(1,1,2)),(290522,(1,1,12))]:
    assert tuple(n%p for p in (216,7,11,19)) == (2,*t)

Y, scale = 35801,10**12
spf = list(range(Y+1))
for d in range(2,isqrt(Y)+1):
    if spf[d]==d:
        for n in range(d*d,Y+1,d):
            if spf[n]==n:
                spf[n]=d

def order(a,p):
    k = n = p-1
    while k>1:
        q = spf[k]
        while n%q==0 and pow(a,n//q,p)==1:
            n//=q
        while k%q==0:
            k//=q
    return n

delta_inv, total = F(1),0
for p in range(7,Y+1,4):
    if spf[p]!=p:
        continue
    if p>19:
        h = max(order(9,p),order(5**18,p))
        term = delta_inv*F(scale*p,(p-1)**2*h)
        total += (term.numerator+term.denominator-1)//term.denominator
    delta_inv *= F(p,p-1)
C = F(3,125)
assert total==22671071696 and F(total,scale)+F(1,1000)<C

old = sum(n*C/(C+Z*i) for (i,j),n in low.items())/180
new = sum(n*C/(C+Z*max(i,j)) for (i,j),n in low.items())/180
B = [(Z*i,Z*j) for t,i,j in rows if t[:2]==(1,1)]
m = sum(x for x,y in B)/19
assert sum(y for x,y in B)/19==m
v = sum((x-m)**2 for x,y in B)/19
assert sum((y-m)**2 for x,y in B)/19==v
cov = sum((x-m)*(y-m) for x,y in B)/19
mm = sum(min(x,y) for x,y in B)/19
def zero(var):
    return var/(m*m+var)
a = zero(v+C*m)
b = zero((v+cov)/2+C*(m+mm)/2)
assert (cov,a,b) == (-F(53319497,59049000000),
                     F(127999,3570823),F(1338583,42652471))
print("low bounds",old,new)
print("prefix bounds",a,b)
