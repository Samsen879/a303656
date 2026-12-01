"""Independent progression counts, dyadic/ternary readout, and exact constants."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

def local(r,p,k):
    v=0
    a=r
    while v<k and a%p==0:
        a//=p
        v+=1
    if p==3:
        if v==k:
            return F(p if k%2==0 else 1,p+1)
        return F(int(v%2==0))
    if v>=k-1:
        return F(1,2)
    return F(int(a%4==1))

assert [local(r,2,3) for r in range(8)]==[F(1,2),1,1,0,F(1,2),1,0,0]
assert local(0,3,3)==F(1,4)
phases=Counter((pow(3,c,216)+pow(5,d,216))%216
               for c,d in product((25,26),range(36)))
assert sum(phases.values())==72
cells=[sum(k*local(r-s,2,3)*local(r-s,3,3) for s,k in phases.items())/72 for r in range(216)]
assert Counter(cells)=={F(7,32):36,F(5,16):72,F(13,32):36,F(1,2):72}
assert sum(cells)/216==F(3,8)

Q=216*7**3
start=Q*11*19*23
a=57
window=(n for n in range(start+a,2*start+1,Q))
after_first=Counter(tuple((n-8)%p==0 for p in (19,23))
                    for n in window if (n-8)%11)
assert after_first=={(False,False):3960,(True,False):220,(False,True):180,(True,True):10}
count=sum(after_first.values())
assert sum(k*sum(x) for x,k in after_first.items())/F(count)==F(1,19)+F(1,23)
assert F(2*after_first[True,True],count)==F(2,19*23)

# Additional two-label check with collisions at 11, 23 and distinct residues at 19.
p=(11,19,23)
span=Q*prod(p)
s,t=8, 8+11*23
surv=sum(all((n-s)%q and (n-t)%q for q in p)
         for n in range(span+a,2*span+1,Q))
assert F(surv,prod(p))==prod(1-F(1+(s%q!=t%q),q) for q in p)
J=F(15007470831624601*2268000*1575,14371504259765625*3220063*1095)
assert J==F(3131932635744,2960479184375)
assert (F(1,36)*F(4,3)*F(5,6),F(162,5)*F(9,8))==(F(5,162),F(729,20))
# Integral telescoping lower bound for the prime-only product.
assert prod(1-F(1,n*n) for n in range(7,100))==F(6*100,7*99)>F(5,6)
print("216-cell histogram, 4370/3960 physical counts, and paired product checked")
print("exact intercept slope",J,"coarse-to-odd coefficient",F(5,162))
