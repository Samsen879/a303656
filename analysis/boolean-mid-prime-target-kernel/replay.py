from collections import defaultdict
from math import isqrt, prod

def check(X,s,t,a,Q):
    h,r = (t-s)//4,((a-t)//4)%108
    lo,hi = (X-t)//4,(2*X-t)//4
    assert (a-t)%16 == (a-s)%16 == 4
    b = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            b[i*i+j*j] = 1
    A = {}
    for p in range(5,hi+1,4):
        if not (X**2 < p**3 and p**4 <= X**3):
            continue
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        first = max(1,lo//p+1)
        first += (r*pow(p,-1,108)-first)%108
        for k in range(first,hi//p+1,108):
            if b[k]:
                assert p*k not in A
                A[p*k] = p
    fibers = defaultdict(list)
    for n in range(X+a,2*X+1,432):
        u = (n-t)//4
        fibers[u%Q].append((A.get(u,1),u+h>=0 and b[u+h]))
    result = [0]*5
    for rows in fibers.values():
        hits = sum(z for p,z in rows)
        ordered = sorted(p for p,z in rows)
        low,high = ordered[:hits],ordered[len(rows)-hits:]
        true = [p for p,z in rows if z]
        assert prod(low) <= prod(true) <= prod(high)
        values = (sum(p>1 for p,z in rows), hits,
                  sum(p>1 for p in low), sum(p>1 for p in true),
                  sum(p>1 for p in high))
        result = [x+y for x,y in zip(result,values)]
    print(X,(lo,hi),Q,*result)

check(442368,152,3368,220,108)
check(1769472,3152,2130272,4,108)
check(1769472,3152,2130272,4,108*49)
