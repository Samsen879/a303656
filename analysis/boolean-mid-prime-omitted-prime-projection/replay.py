from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

def cycle(a,q):
    out,x = [1],a%q
    while x != 1:
        out.append(x)
        x = x*a%q
    return out

for q in (7,11,19):
    c = Counter((3*a+5*b)%q for a in cycle(9,q) for b in cycle(25,q))
    rho = F(sum(z*z for z in c.values()),sum(c.values())**2)
    assert q*rho > 1
    print(q,rho,(1-q*rho)/q**2)

for X,s,t,a in ((442368,152,3368,220),
                (442368,32,368,4),
                (1769472,3152,2130272,4)):
    h = (t-s)//4
    assert all((a-v)%16 == 4 for v in (s,t))
    u = [(n-t)//4 for n in range(X+a,2*X+1,432)]
    Z,N,r = len(u),sum((v+h)%7==0 for v in u),u[0]%108
    b = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            b[i*i+j*j] = 1
    c = {}
    for p in range(5,u[-1]+1,4):
        if not X**2 < p**3 or p**4 > X**3:
            continue
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        k = max(1,(u[0]-1)//p+1)
        k += (r*pow(p,-1,108)-k)%108
        rows = [j*p for j in range(k,u[-1]//p+1,108) if b[j]]
        if rows:
            c[p] = Z*sum((v+h)%7==0 for v in rows)-N*len(rows)
    pos = prod(p**z for p,z in c.items() if z>0)
    neg = prod(p**(-z) for p,z in c.items() if z<0)
    print(X,(u[0],u[-1]),sum(v<=0 for v in u),
          len(c),sum(c.values()),(pos>neg)-(pos<neg))
