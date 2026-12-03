"""Independent exact inverse-box linearization and sector powers."""
from math import gcd
from fractions import Fraction as F
zero=0
for n,W in [(45,7),(77,11),(143,15),(315,17)]:
    for U,V in [(1,1),(2,3),(n-1,1),(n//2+1,n//3+2)]:
        for g in (1,2,4,11):
            if gcd(g,n)!=1:
                continue
            for t in (*range(1,9),n):
                b=(t*V+n//2)%n-n//2
                c=(t*U+n//2)%n-n//2
                pairs=[(x,y) for x in range(W+1) for y in range(W+1)
                       if ((x+U)*(y+V)-g)%n==0]
                for x,y in pairs:
                    v=t*x*y+b*x+c*y
                    assert (v-t*(g-U*V))%n==0
                    assert (t*x+c)*(t*y+b)==t*v+b*c
                    if t*v+b*c==0:
                        zero+=1
                        assert n%t==0 and t==n
                        assert gcd(x+U,n)==gcd(y+V,n)==1
                by_v={v:[] for v in {t*x*y+b*x+c*y for x,y in pairs}}
                for x,y in pairs:
                    by_v[t*x*y+b*x+c*y].append((x,y))
                for v,group in by_v.items():
                    if t*v+b*c==0:
                        assert len(group)<=2
assert zero
assert F(3,2)+F(1,18)+F(4,3)*F(1,30)-F(1,3)==F(19,15)
assert 1-F(2,30)+F(2,3)-F(1,3)==F(19,15)
assert F(19,15)+F(2,87)<F(4,3)
assert F(7,6)+F(2,87)<F(19,15)
print(f'PASS: exact complete-square inverse boxes, {zero} zero-product cases and rational sector exponents')
