"""O6 / D=13: independent complete endpoint-family obstruction. Python 3.10+."""
from functools import cache
from itertools import product
from math import isqrt, prod

N=22610
B,C=3**92378,3**N
A,S=(B-C)//2,(B+C)//2
V=isqrt(2*B*B+25)

def divisors(n):
    return sorted({x for k in range(1,isqrt(n)+1) if n%k==0
                   for x in (k,n//k)})

def mobius(n):
    out,p=1,2
    while p*p<=n:
        if n%p==0:
            n//=p;out=-out
            if n%p==0:return 0
        p+=1
    return -out if n>1 else out

@cache
def phi(g,n):
    numerator=denominator=1
    for k in divisors(n):
        m=mobius(n//k)
        if m==1:numerator*=3**(g*k)-1
        if m==-1:denominator*=3**(g*k)-1
    value,r=divmod(numerator,denominator)
    assert not r
    return value

def totient(n):
    return sum(k*mobius(n//k) for k in divisors(n))

small=(17,193,97,577,769)
indices=tuple(16*k for k in divisors(8721) if k not in (1,3))
degree=tuple(totient(k) for k in indices)
assert len(indices)==14 and all(e%8==0 for e in degree)
assert phi(1,16)==2*17*193 and phi(1,48)==97*577*769
assert C*prod(small)*prod(phi(1,k) for k in indices)==S
assert all(all(p%k for k in range(2,isqrt(p)+1)) for p in small)

# Each normalized block has at most 16 Mobius factors (1-3^-e), e>=8.
# Bernoulli therefore puts every 14-block product in (19/20,20/19).
assert 20*224<3**8
assert 26*(V-A)<25*B

# Independent enumeration of the COMPLETE 32 * 2^14 * 2 endpoint domain.
degree_masks={}
for mask in range(1<<14):
    dd=sum(degree[j] for j in range(14) if mask>>j&1)
    degree_masks.setdefault(dd,[]).append(mask)
coarse=[];survivors=[]
for small_mask in range(32):
    q=prod(small[j] for j in range(5) if small_mask>>j&1)
    assert q<3**24
    for ell in (0,N):
        for dd,masks in degree_masks.items():
            delta=ell+dd-46189
            # Necessity: 19/200 < q*3^delta < 8/19.
            if not -31<=delta<=-1:continue
            den=3**(-delta)
            if not (200*q>19*den and 19*q<8*den):continue
            for mask in masks:
                ns=tuple(indices[j] for j in range(14) if mask>>j&1)
                d=q*3**ell*prod(phi(1,k) for k in ns)
                t,r=divmod(S,d);assert not r
                T=169*d*d+t*t
                coarse.append((q,ell,ns))
                if T+26*A<=26*V:survivors.append((q,ell,ns,d,T))
assert len(coarse)==8 and len(survivors)==6

# Every surviving plus divisor fails an original required K_1 row.
table=[]
for q,ell,ns,d,T in survivors:
    p=73 if q==443713 else (53 if (q==55969)==(432 in ns) else 29)
    assert p in (29,53,73) and all(p%k for k in range(2,isqrt(p)+1))
    assert pow(3,20748,p)==1
    if p==73:
        assert A%p==0 and A%(p*p)!=0
        veto=tuple((sign*26-T)%p for sign in (1,-1))
    else:
        veto=tuple(((sign*26-T)**2-676*A*A)%p for sign in (1,-1))
    assert all(pow(v,(p-1)//2,p)==p-1 for v in veto)
    # Independent enlarged (a,s) enumeration: no factorization or root routine.
    image={(169*x*x+y*y)%p for x in range(p) for y in range(p)
           if (x*y-A)%p==0}
    assert all((sign*26-T)%p not in image for sign in (1,-1))
    table.append((q,ell,432 if 432 in ns else 304,p,T%p,veto))
print('endpoint assignments:',32*(1<<14)*2)
print('coarse height words:',len(coarse),'exact height words:',len(survivors))
for row in sorted(table):print('obstruction:',row)

# Constants for general D=13 integrality and phase-packing theorem.
assert A%169==52 and S%13==9 and A%32==16 and S%128==25
assert {pow(3,j,13) for j in range(3)}=={1,3,9}
assert (5*B)**2>9*(2*B*B+25)
assert 41*A+9*S>9*V and 9*A+41*S>9*V
assert (16*B-5*C)**2>117*(2*B*B+25)
assert (47*B)**2>1053*(2*B*B+25)
print('PASS: all plus words in the stated endpoint family are excluded for every actual a|A')
print('No assertion is made about other plus factors, interior plus phases, or a D=13 seventh.')
