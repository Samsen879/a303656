from collections import Counter
from fractions import Fraction as F

C, Z, U = F(2,3)*2**98, 2**94, 2**31
phi = F(193,100)*F(25,36)*94*(F(25,3)/C+F(1475,216)/C**2)
b = 270/C
V = 4*U**2*b**2 + 2*Z*(22000**2/(C**2*U)+65000**2*Z/C**4)
assert 15*V**3 + 25*b*b*V*V + b**4*V < phi**3/10**12
assert F(128,21)*(12*F(10,9)+18*F(5,3)) < 270
assert F(17,4)**2 > 18 and F(49,20)**2 > 6
assert F(64,21)*(F(1400,3)*F(17,4)+2070*F(49,20)) < 22000
assert F(64,21)*F(1400,3)*45 < 65000

def orbit(a,q):
    x, vals, seen = 1, [], {}
    while x not in seen:
        seen[x] = len(vals)
        vals.append(x)
        x = a*x % q
    return vals[seen[x]:]

m, p, X, r = 1512, 13, 10**6, 179
sq = Counter(x*x % m for x in range(m))
nu = [F(sum(n*sq[(y-u)%m] for u,n in sq.items()),m) for y in range(m)]
assert max(nu) == F(64,21)
assert [len(orbit(a,m)) for a in (3,5)] == [6,18]
L = [sum(4*a**j <= X for j in range(100)) for a in (3,5)]
assert L == [12,8] and all(4*a**n > X for a,n in zip((3,5),L))
J = [[(pow(a,i,m),pow(a,i,p)) for i in range(n)]
     for a,n in zip((3,5),L)]
H = [[(u%m,u%p) for u in orbit(a,m*p)] for a in (3,5)]
separated = [[(u,v) for u in orbit(a,m) for v in orbit(a,p)] for a in (3,5)]

def layer(pair,t):
    A,B = pair
    return sum(nu[(r-x-z)%m]*(int(t==(y+w)%p)-F(1,p))
               for x,y in A for z,w in B)/(len(A)*len(B))

err = [layer(J,t)-layer(H,t) for t in range(p)]
assert sum(err) == 0
assert err[2] == min(err) == -F(545,9828)
assert err[9] == max(err) == F(67,1404)
assert layer(J,2)-layer(separated,2) == F(1537,29484)
