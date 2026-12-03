"""Exact rational dyadic coverage, motion margin, and exponent checks."""
from fractions import Fraction as F
def split(x,y,l): return [(x+i*l/2,y+j*l/2,l/2) for i in (0,1) for j in (0,1)]
for r in (F(1,2),F(9,8),F(13,7)):
    m=F(1,2**7)
    pending=[(F(0),F(0),F(1))]
    yes=[]
    no=[]
    while pending:
        a,b,l=pending.pop()
        low=a-r*(b+l)
        high=a+l-r*b
        dist=0 if low<=0<=high else min(abs(low),abs(high))
        if dist>=10*l:
            yes.append((a,b,l)); assert dist-m>=9*l
        elif l>m:
            pending.extend(split(a,b,l))
        else:
            no.append((a,b,l))
    assert sum(l*l for a,b,l in yes+no)==1
    count={}
    for a,b,l in yes:
        count[l]=count.get(l,0)+1
    assert all(n*l<50 for l,n in count.items())
    assert all(max(abs(a-r*(b+l)),abs(a+l-r*b))<13*m for a,b,l in no)
assert F(17,20)-F(2,3)==F(11,60)
for gamma in (F(1,100),F(11,120)-F(1,1000)):
    assert 2*gamma<F(11,60) and gamma<F(1,6)
for b in (F(1,190),F(1,88)):
    p=F(1,12)-2*b
    assert 2*p+b<F(1,6) and 2*p+2*b<F(11,60)
print('PASS: disjoint rational tile coverage, allowable motion, and centered saving exponents')
