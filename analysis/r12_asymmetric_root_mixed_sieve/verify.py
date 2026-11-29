from fractions import Fraction as F
from itertools import product
from math import isqrt

X,D,E = 2**15,2**5,2**12

def primes(lo,hi):
    return [p for p in range(lo+1,hi+1) if p%4 == 3
            and all(p%j for j in range(2,isqrt(p)+1))]

ds,es = primes(D,2*D),primes(E,2*E)

def replay(h,p,t):
    assert h%p and p != t
    V = 1+F(1,p-1)+F(1,t-1)
    a,b = -F(p,p-1)/V,-F(t,t-1)/V
    terms = [(1,1,F(1)),(p,1,2*a+a*a),(1,t,2*b+b*b),(p,t,2*a*b)]
    values = []
    for i,j,c in terms:
        crt = switched = 0
        for d,e in product(ds,es):
            m1,m2 = d*i,e*j
            z = m1*((-h)*pow(m1,-1,m2)%m2)
            m = m1*m2
            crt += (2*X-z)//m-(X-z)//m
        for e in es:
            for k in range((X+h)//e+1,(2*X+h)//e+1):
                n = k*e-h
                if k%j == 0 and n%i == 0:
                    switched += sum(n%d == 0 for d in ds)
        assert crt == switched
        values.append(crt)
    print("colored",h,values,sum(term[2]*v for term,v in zip(terms,values)))

    old = (19,23,31)
    V = 1+sum(F(1,p-1) for p in old)
    lam = {p:-F(p,p-1)/V for p in old}
    count = actual = 0
    for e in es:
        for k in range((X+h)//e+1,(2*X+h)//e+1):
            w = (1+sum(lam[p] for p in old if k%p == 0))**2
            assert k < min(old) and w == 1
            count += 1
            actual += w*sum((k*e-h)%d == 0 for d in ds)
    main = F(X)*sum(F(1,d) for d in ds)*sum(F(1,e) for e in es)/V
    print("quotient",h,count,count*(1-1/V),actual,int(10**6*main))

replay(3**2-3,7,11)
replay(7**2-7,11,7)

a,b,g1,g2=F(155,1000),F(85,100),F(133,1000),F(74,1000)
assert a+b>1 and max(g1,g2)<a and a+2*g1<b/2 and b+2*g2<1
assert F(1,5)<g1+g2<F(3,14)
from math import pi, sqrt
rt=2/pi*sqrt(F(14,5))
assert 1.065<rt<1.066
print('asymmetric support sum',g1+g2,'quotient-model separation lower bound',rt)
