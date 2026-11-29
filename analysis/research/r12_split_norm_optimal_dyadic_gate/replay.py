from fractions import Fraction as F
from math import isqrt

def primes(a, b, r):
    return [p for p in range(a+1,b+1) if p%4==r
            and all(p%d for d in range(2,isqrt(p)+1))]

def exact(n):
    return (n//(n & -n))%4 == 1

def gate(n, J, upper):
    n %= 1<<J
    return upper if n%(1<<(J-1))==0 else exact(n)

for J in range(2,9):
    q = 1<<J
    sq = {x*x%q for x in range(q)}
    assert {(x+y)%q for x in sq for y in sq} == {
        n for n in range(q) if gate(n,J,True)}

for h, stop in ((6,4),(12,5)):
    vals = []
    for J in (2,3,stop):
        q = 1<<J
        mass = [1 if r%(q//2)==0 else 2*gate(r,J,False)
                for r in range(q)]
        assert sum(mass)==q
        vals.append(tuple(str(F(sum(mass[r]*gate(r-h,J,s)
                                    for r in range(q)),q))
                          for s in (False,True)))
    print(h, vals)

X,D,E = 362274,490,2994
Ds,Es = primes(D,2*D,1),primes(E,2*E,1)
squares = {a*a+b*b for a in range(isqrt(2*X+12)+1)
           for b in range(isqrt(2*X+12-a*a)+1)}
ms = {1}
for p in primes(1,isqrt(2*X),3):
    for m in list(ms):
        power = p
        while m*power <= isqrt(2*X):
            ms.add(m*power)
            power *= p

def restored_numerator(n):
    return sum((53-45*(z%3==0)-35*(z%7==0)-33*(z%11==0))**2
               for m in ms if n%(m*m)==0 for z in (n//(m*m),))

for h in (6,12):
    direct, switched = set(), set()
    for d in Ds:
        for e in Es:
            n0,q = d*((-h*pow(d,-1,e))%e),d*e
            for j in range((X-n0)//q+1,(2*X-n0)//q+1):
                direct.add((d,e,n0+j*q))
            for k in range((X+h)//e+1,(2*X+h)//e+1):
                if (e*k-h)%d==0:
                    switched.add((d,e,k))
    assert direct == {(d,e,e*k-h) for d,e,k in switched}
    assert all((k in squares)==(e*k in squares) for d,e,k in switched)
    rows = [e*k-h for d,e,k in switched if k in squares]
    assert all(exact(n) for n in rows if n in squares)
    weights = [(n,restored_numerator(n)) for n in rows]
    print(h,len(switched),len(rows),sum(n in squares for n in rows),
          *(sum(w for n,w in weights if keep(n))
            for keep in (lambda n: True, lambda n: gate(n,3,True), exact)))


J=13
q=1<<J
mass=[1 if r%(q//2)==0 else 2*gate(r,J,False) for r in range(q)]
for h in range(1,65):
    v=(h&-h).bit_length()-1
    predicted=F(1,2) if v==0 else 1-F(3,2**(v+1))
    lo,hi=[F(sum(mass[r]*gate(r-h,J,a) for r in range(q)),q)
           for a in (False,True)]
    assert lo<=predicted<=hi and hi-lo<=F(4,q)
print('64 independent dyadic controls and full native CRT/endpoint checks PASS.')
