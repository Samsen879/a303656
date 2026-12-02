"""Exact cyclic correlations, phase substitutions, and signed packet budgets."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd

s,t=3**1176+5**8,3**2352+5**3536
J,rem=divmod(t-s,196)
assert not rem
p,q,f,M,e,j0,w=17,37,11,65016,19,19*13,191
D=p*q
assert (w*w+1)%D==0
assert gcd(f*D,M*e*j0*J)==1
U,V=23*e*j0,10*e*j0
assert (U-w*V)%D==0
for prime in (f,p,q):
    inv=lambda n:pow(n,-1,prime)
    c=inv(D*M) if prime==f else inv(f*M*(D//prime))
    for n,z in product(range(1,prime),repeat=2):
        v0,b0,g0=7,3,8
        B=e*n-U//j0
        if prime==f:
            k0=-n*inv(D)
            lhs=k0*inv(M)*(J*inv(z)-v0)+k0*inv(M)*v0+c*B*inv(e)*(z-b0)
            rhs=c*n*(z-J*inv(z)-b0)-c*U*inv(e*j0)*(z-b0)
            assert (lhs-rhs)%prime==0
        else:
            for g in (1,2,prime-1):
                b=z-w*f*g
                r=J*inv(z)-w*f*g
                beta=-c*U*inv(e*j0)
                alpha=c*f*(V//e)*inv(j0)
                lhs=-c*n*r+c*B*inv(e)*(b-b0)+alpha*(g-g0)
                rhs=c*n*(z-J*inv(z)-b0)+beta*(z-b0)-alpha*g0
                assert (lhs-rhs)%prime==0

shears=[]
for l in (11,17,37):
    F={x:(x-J*pow(x,-1,l)-3)%l for x in range(1,l)}
    f_pair=[(x,y) for x,y in product(F,repeat=2)]
    for gamma,shift,twist in product((0,1,5),(0,1,2),(0,1,4)):
        direct=Counter()
        form=Counter()
        for x,y in f_pair:
            r=(F[x]-F[y]-twist)%l
            a=(shift*F[x]+gamma*(x-y))%l
            for n in range(l):
                if n and (n+shift)%l:
                    direct[(n*r+a)%l]+=1
            if not r:
                form[a]+=l
            # Subtract endpoints of the original n-sum exactly once.
            for n in {0,(-shift)%l}:
                form[(n*r+a)%l]-=1
        shift_diff={direct[i]-form[i] for i in range(l)}
        assert len(shift_diff)==1
    counts=[sum((F[x]-F[y])%l==h for x,y in f_pair) for h in (0,1)]
    shears.append((l,counts,[Q(l*v-(l-1)**2,l) for v in counts]))
assert shears==[(11,[18,9],[Q(98,11),Q(-1,11)]),(17,[30,20],[Q(254,17),Q(84,17)]),
                 (37,[70,36],[Q(1294,37),Q(36,37)])]
print("81 exact correlations including deleted zero arguments; 17 and 37 native translated phases")
print("diagonal moments",shears)

# Exponents: use original packet bands, with the truncation scale at X^delta=1.
P,Q0=Q(".28"),Q(".29")
diag=P+Q0+P/2-Q(1,4)
off=P+Q0+Q0/4-Q(1,4)
assert (diag,off)==(Q(".460"),Q(".3925"))
assert (diag+2*Q(".27"),off+Q(9,4)*Q(".27"))==(1,1)
# E^3 costs .75 eta; net margins from the two conductor sums.
assert 2-Q(3,4)==Q(5,4) and Q(9,4)-Q(3,4)==Q(3,2)
for beta in (Q(".271"),Q(".275"),Q(".279")):
    # Compare native fixed-box cost to weighted main order before log losses.
    T=beta+P+Q0-Q(".5")
    assert T-(beta+Q0)/2>0 and T-(P+Q0)/2>0
    # T^2/D * Y/f * 1/(sqrt(f)*D^(3/2)) * sqrt(pT)
    per_tuple=(2*T-P-Q0)-beta-beta/2-3*(P+Q0)/2+(P+T)/2
    assert per_tuple+beta+P+Q0==2*beta-Q(".54")
print("upper cutoffs .27-eta and weighted diagonal exponent 2*beta-.54")
