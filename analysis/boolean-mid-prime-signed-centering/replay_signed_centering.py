from fractions import Fraction as F
from math import isqrt

def g(w,q):
    return F(1) if w%q**2==0 else F(0) if w%q==0 else F(q+1,q)

for X,s,t,a,rows in (
    (442368,152,3368,220,(7,11)),
    (1769472,3152,2130272,4,(7,11,19)),
):
    lo,hi = max(0,(X-t)//4),(2*X-t)//4
    h,r = (t-s)//4,((a-t)//4)%108
    b = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            b[i*i+j*j] = 1
    count,cold,hot = 0,F(0),F(0)
    for p in range(5,hi+1,4):
        if not X<p**4<=X**3 or any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        first = lo//p+1
        first += (r*pow(p,-1,108)-first)%108
        true,passed,old,new = 0,F(0),0,F(0)
        for k in range(first,hi//p+1,108):
            if not b[k]:
                continue
            w = p*k+h
            m = F(1)
            for q in rows:
                m *= g(w,q)
            assert m or not b[w]
            true += b[w]
            old += 1
            new += m
            passed += (b[w]-m)*bool(m)
            cold -= not m
            hot += max(m-1,0)
        assert true-old == passed+new-old
        count += old
    print(X,(lo,hi),rows,count,cold,hot)
