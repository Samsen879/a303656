from fractions import Fraction as F
from math import gcd, prod

X = 5**2880
s, t = 3**1000 + 5**224, 3**2000 + 5**296
M, x = 1512, 3*X//5 + 5
Y = M*8192 + 17
panel = [(), (19,), (31,), (19,31)]
m = 19*31

def z(n,s,ps):
    return prod(F(1-p*(n%p==s%p),p-1) for p in ps)

def kernel(s,t,ps):
    return prod(F(p*(s%p==t%p)-1,(p-1)**2) for p in ps)

for ps in panel:
    d = prod(ps)
    units = [v for v in range(d) if gcd(v,d)==1]
    assert sum(z(t+v,s,ps) for v in units)/F(len(units)) == kernel(s,t,ps)
    for qs in panel:
        actual = sum(z(n,s,ps)*z(n,t,qs) for n in range(m))/F(m)
        assert actual == (kernel(s,t,ps) if ps==qs else 0)

for r in (287,1043):
    a,b = (x-r)//M,(x+Y-r)//M

    def term(j):
        n = r+M*j
        return sum(z(n,s,ps) for ps in panel)*sum(z(n,t,ps) for ps in panel)

    direct = sum(map(term,range(a+1,b+1)))
    floor = sum(term(v)*((b-v)//m-(a-v)//m) for v in range(m))
    assert direct == floor
    haar = sum(kernel(s,t,ps) for ps in panel)
    print(r%216,b-a,direct-(b-a)*haar)
