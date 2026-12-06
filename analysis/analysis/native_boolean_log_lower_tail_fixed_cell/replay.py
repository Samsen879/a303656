from fractions import Fraction as F
from itertools import product
from math import isqrt, prod, gcd

P=(7,19,31,11,71)
M=216*prod(P)
assert M==695533608
kappa=F(2,3)*prod(F(p+1,p) for p in P)
assert kappa==F(2949120,3220063)
for e in (1,3):
    J=8*3**e*prod(P)
    R=16*4*3**(e-1)*prod(p+1 for p in P)
    unit_classes=J//2*F(1,2)*F(2,3)*prod(F(p-1,p) for p in P)
    lattice_over_pi=F(R,4*J*J)
    assert J*lattice_over_pi==kappa
    assert 6*J*unit_classes*lattice_over_pi**2*prod(
        F(p*p,p*p-1) for p in (2,3,*P))==kappa

def hit(n,s):
    return all((n-s)%p for p in P)
def eligible(r,c,d):
    return ((1,2,2,0,1,2,0,0)[(r-3**c-5**d)%8]
            and ((r-5**d)%3 or (r-5**d)%27 in (9,18)))
def live(n,c,d):
    ra=[[pow(3,c+2*u,p) for u in range(315)] for p in P]
    rb=[[pow(5,d+18*v,p) for v in range(5)] for p in P]
    return sum(all((n-aa[u]-bb[v])%p for p,aa,bb in zip(P,ra,rb))
               for u,v in product(range(315),range(5)))
def gauss_f(k):
    return sum(1 if k-a*a==0 else 2
               for a in range(-isqrt(k),isqrt(k)+1)
               if isqrt(k-a*a)**2==k-a*a)//4
def factor_f(k):
    p,z=2,1
    while p*p<=k:
        e=0
        while k%p==0: k//=p; e+=1
        if p%4==3 and e%2: return 0
        if p%4==1: z*=e+1
        p+=1
    if k%4==3: return 0
    if k%4==1 and k!=1: z*=2
    return z

for r,n,winner,weights,W,Q in (
    (11,1262264699,(0,5),(12,4,4,2),22,180),
    (71,991779407,(0,8),(4,0,0,0),4,16),
    (179,1339546211,(0,8),(2,4,0,8),14,84),
):
    assert M<n<=2*M and n%216==r and all(n%p==3 for p in P)
    phases=[(c,d) for c,d in product(range(2),range(18)) if eligible(r,c,d)]
    assert max(phases,key=lambda cd:(live(n,*cd),-cd[0],-cd[1]))==winner
    assert live(n,*winner)==1341
    ss=[3**c+5**d for c,d in product(range(31),range(25))
        if (c%2,d%18)==winner and M<=3**(2*c)
        and 4*3**c<=M and 1<5**d and 4*5**d<=M
        and hit(n,3**c+5**d)]
    assert len(ss)==len(set(ss))==4
    m=[n-s for s in ss]
    if r==11: assert all(a%9==0 and a%27 for a in m)
    else: assert all(a%3 for a in m)
    assert tuple(map(gauss_f,m))==tuple(map(factor_f,m))==weights
    assert (sum(weights),sum(w*w for w in weights))==(W,Q)
    print(r,n,winner,weights,W,Q)

assert 991329733==1313**2+31458**2
assert gcd(990857341,43*127*271)==1
assert 990857341 % 13291 == 0 and 990857341 % 13291**2 != 0
assert all(13291%p for p in range(2,isqrt(13291)+1)) and 13291%4==3
