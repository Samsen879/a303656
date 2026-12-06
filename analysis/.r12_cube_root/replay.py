from collections import Counter
from fractions import Fraction as F
from itertools import product

for p,j in ((5,1),(5,2),(5,3),(13,1),(13,2),(17,1)):
    m=p**j
    c=1-F(1,p)
    mul=Counter(a*b%m for a,b in product(range(m),repeat=2))
    norms=Counter((a*a+b*b)%m for a,b in product(range(m),repeat=2))
    assert mul==norms
    ker={a:F(mul[a],m) for a in range(m)}
    assert ker[0]==1+j*c
    for a in range(1,m):
        v,b=0,a
        while b%p==0:
            b//=p
            v+=1
        assert ker[a]==(v+1)*c
    val=sum(v**-2 for v in ker.values())/m
    assert val==sum(c**-1*F(1,p**v*(v+1)**2) for v in range(j))+F(1,m)*(1+j*c)**-2
    assert val<=(1-F(3,4*p))*c**-2
    # Joint shared labels with a nonuniform distribution; integrate the target.
    W=[(ker[(a-2)%m]+2*ker[(a-3)%m])/3 for a in range(m)]
    assert sum(w**-2 for w in W)/m<=val
    print(p,j,val)

# Integrate a discrete cumulative distribution exactly for h=2, using the
# breakpoints u=(a/s)^2 at which its atoms enter the layer-cake integral.
S=[(F(0),F(1,8)),(F(1,4),F(2,8)),(F(1,2),F(3,8)),(F(2),F(2,8))]
for a in (F(1,1000),F(1,10),F(1),F(10)):
    breakpoints=sorted({F(0),F(1)}|{min(F(1),(a/s)**2) for s,w in S if s})
    I=sum((hi-lo)*sum(w for s,w in S if not s or (s/a)**2*(lo+hi)/2<=1)
          for lo,hi in zip(breakpoints,breakpoints[1:]))
    assert I==sum(w*(min(F(1),(a/s)**2) if s else 1) for s,w in S)
    # Here P(S<=s)<=1/8+s; integration gives 1/8+2a.
    assert I<=F(1,8)+2*a
print("PASS exact layer cake and joint split-kernel controls")
