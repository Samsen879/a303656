from collections import Counter
from fractions import Fraction as F

def orbit(a,m):
    out,x = [1],a%m
    while x != 1:
        out.append(x)
        x = x*a%m
    return out

def energy(ell):
    q = 49*ell
    a,b = orbit(9,q),orbit(25,q)
    z = [3*x+5*y for x in a for y in b]
    def collision(d):
        return sum(n*n for n in Counter(v%d for v in z).values())
    n = q*collision(q)-49*collision(49)-7*ell*collision(7*ell)+7*collision(7)
    return (q,len(orbit(9,ell)),len(orbit(25,ell)),len(a),len(b),
            n,len(z)**2,F(n,len(z)**2))

assert [len(orbit(a,49)) for a in (9,25)] == [21,21]
for ell in (43,71):
    print(*energy(ell))
assert energy(43)[-1] > 0 and energy(71)[-1] == 0
print(energy(43)[-1]/(24*2107**2))
