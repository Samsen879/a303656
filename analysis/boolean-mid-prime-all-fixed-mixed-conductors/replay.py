from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

def cycle(a,d):
    out,x = [1],a%d
    while x != 1:
        out.append(x)
        x = x*a%d
    return out

def energy(ps):
    d = prod(ps)
    x,y = cycle(9,d),cycle(25,d)
    hist = Counter((3*a+5*b)%d for a in x for b in y)
    z = sum(m*n*prod(p-1 if (a-b)%p==0 else -1 for p in ps)
            for a,m in hist.items() for b,n in hist.items())
    return F(z,(len(x)*len(y))**2)

for ps in ((7,), (19,), (7,19), (7,19,31)):
    e = energy(ps)
    print(ps,e,e/prod(energy((p,)) for p in ps))

X,s,t,a,d = 442368,32,368,4,133
assert (a-s)%16 == (a-t)%16 == 4
u = [(n-t)//4 for n in range(X+a,2*X+1,432)]
r,h,Z = u[0]%108,(t-s)//4,len(u)
b = bytearray(X//2+1)
for i in range(isqrt(X//2)+1):
    for j in range(i,isqrt(X//2-i*i)+1):
        b[i*i+j*j] = 1
base = Counter((v+h)%d for v in u)
first,nonzero = None,0

for p in range(5,u[-1]+1,4):
    if not (X**2<p**3 and p**4<=X**3):
        continue
    if any(p%j==0 for j in range(2,isqrt(p)+1)):
        continue
    k = (u[0]-1)//p+1
    k += (r*pow(p,-1,108)-k)%108
    hits = Counter((p*j+h)%d for j in range(k,u[-1]//p+1,108) if b[j])
    n = sum(hits.values())
    if not n:
        continue
    c = [Z*hits[w]-n*base[w] for w in range(d)]
    assert sum(c)==0
    r7  = [sum(c[j::7]) for j in range(7)]
    r19 = [sum(c[j::19]) for j in range(19)]
    mixed = [d*v-7*r7[w%7]-19*r19[w%19] for w,v in enumerate(c)]
    assert all(sum(mixed[j::7])==0 for j in range(7))
    assert all(sum(mixed[j::19])==0 for j in range(19))
    def test(v):
        return sum(x*(7*(w%7==0)-1)*(19*(w%19==0)-1)
                   for w,x in enumerate(v))
    score = test(c)
    assert test(mixed)==d*score
    if score:
        nonzero += 1
        if first is None:
            first = (p,n,score)
print(X,(u[0],u[-1]),Z,first,nonzero)
