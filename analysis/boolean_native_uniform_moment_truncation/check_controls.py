from fractions import Fraction as F
from itertools import combinations
p,R,a=11,432,4
assert R%4==0 and R%p
for tags in ((8,16,24),(0,16,32,48)):
    assert len({t%p for t in tags})==len(tags)
    rows=[]
    for t in tags:
        row={j for j in range(p*p)
             if ((a+R*j-t)//4)%p==0 and ((a+R*j-t)//4)%(p*p)!=0}
        assert len(row)==p-1
        rows.append(row)
    assert not any(i&j for i,j in combinations(rows,2))
    assert len(set.union(*rows))==len(tags)*(p-1)
z=[F(-5),F(1),F(1),F(3)]
w=[F(3),F(-4),F(0),F(1)]
assert sum(z)==sum(w)==0
truncate=lambda s:[v if abs(v)<=3 else F(0) for v in s]
v,u=truncate(z),truncate(w)
mean=lambda x:sum(x)/len(x)
cov=lambda x,y:mean([a*b for a,b in zip(x,y)])-mean(x)*mean(y)
v0=[a-mean(v) for a in v]
u0=[a-mean(u) for a in u]
assert cov(v,u)==mean([a*b for a,b in zip(v0,u0)])
print("Exact disjoint valuation-one gates and centered truncation")
