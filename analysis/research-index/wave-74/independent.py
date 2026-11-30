from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,lcm,prod

def crt(entries):
    n,m=0,1
    for r,p in entries:
        n += m*((r-n)*pow(m,-1,p)%p)
        m *= p
    return n,m

def is_norm(n):
    for a in range(isqrt(n)+1):
        b=isqrt(n-a*a)
        if a*a+b*b==n:
            return True
    return False

def norm_by_factors(n):
    p=2
    while p*p<=n:
        v=0
        while n%p==0:
            n//=p
            v+=1
        if p%4==3 and v%2:
            return False
        p+=1
    return n%4!=3

# Full fixed-modulus part enumerated before forming any new p residue.
s=3**4+5**5
X=30_000_000
lo,hi=(X-s)//9,(2*X-s)//9
tests=[]
for e,r11 in ((1,0),(2,11),(2,0),(3,121),(2,1)):
    old=crt(((5,24),(2,7),(0,5),(r11,11**e)))
    smooth=[1]
    for p in (2,3,5,7,11):
        power=p
        extra=[]
        while power<=hi:
            extra += [d*power for d in smooth if d*power<=hi]
            power*=p
        smooth+=extra
    for t in (None,0,1,9):
        r,D=old if t is None else crt((old,(t,19)))
        targets=range(lo+1+(r-lo-1)%D,hi+1,D)
        direct={n for n in targets if is_norm(n)}
        acceptable=set()
        for b in smooth:
            if not norm_by_factors(b):
                continue
            g=gcd(b,D)
            if r%g:
                continue
            modulus=D//g
            u=(r//g)*pow(b//g,-1,modulus)%modulus
            ulo,uhi=lo//b,hi//b
            for m in range(ulo+1+(u-ulo-1)%modulus,uhi+1,modulus):
                if gcd(m,old[1])==1 and norm_by_factors(m):
                    acceptable.add(b*m)
        assert direct==acceptable
        if (e,r11)==(2,11):
            assert not direct
        assert all(X<s+9*n<=2*X and (s+9*n)%216==11 for n in targets)
        tests.append((e,r11,t,len(direct)))
assert any(count for e,r,t,count in tests if r==0)
assert any(count for e,r,t,count in tests if (e,r)==(3,121))

# The normalized residue multiplier is obtained from a geometric
# even-valuation mass, including the old zero class or visible odd valuations.
def inert_residue_factor(p,e,r):
    if r==0:
        return F(p**e,p**(2*((e+1)//2)))
    v=0
    while r%p==0:
        v+=1
        r//=p
    if v%2:
        return F(0)
    mass=(1-F(1,p*p))*F(1,p**v)/((p-1)*p**(e-v-1))
    return mass*p**e

for p in (7,11,19,127):
    for e in (1,2,3):
        weights = sum((p-1)*p**(e-v-1)*inert_residue_factor(p,e,p**v) for v in range(e))
        assert weights+inert_residue_factor(p,e,0)==p**e
        assert inert_residue_factor(p,1,0)==F(1,p)
        assert inert_residue_factor(p,1,1)==1+F(1,p)
    squares={x*x%p for x in range(1,p)}
    assert all(len(squares&{(s+t)%p for s in squares})==(p-3)//4 for t in range(1,p))

orders=[next(j for j in range(1,p) if pow(3**6,j,p)==1) for p in (19,127)]
assert orders==[3,21]
tags=[(pow(3,4+6*i),5**d) for i,d in product(range(lcm(*orders)),(5,23))]
first=[inert_residue_factor(19,1,(6-x-y)%19) for x,y in tags]
phase_127=[(x+y)%127 for x,y in tags]
hit_posterior=sum(g for h,g in zip(phase_127,first) if h==10)/sum(first)
hit_raw=F(phase_127.count(10),len(tags))
ratio=sum(g*inert_residue_factor(127,1,(10-h)%127) for g,h in zip(first,phase_127))/len(tags)
assert (hit_raw,hit_posterior,ratio)==(F(1,21),F(20,287),F(34196,50673))
assert crt(((11,216),(2,7),(6,19),(10,127)))==(3591443,3648456)
print("old_nonunit_window_checks",len(tests),"counts",[count for *_,count in tests])
print("shared_orders",orders,"raw_mass",hit_raw,"posterior",hit_posterior,"combined",ratio)
