from math import gcd
def orbit(a,q):
    out=[]; z=1
    while not out or z!=1:
        out.append(z)
        z=z*a%q
    return out
for c in (1,3):
    for d in (1,3):
        assert (3**c+5**d)%16==(8 if c==d else 0)
for p,base,x0 in ((3,625,5),(5,81,3),(13,81,3),(13,625,5)):
    for k in (2,3):
        q=p**k
        O=orbit(base,q)
        assert len(O)==(3 if (p,base)==(13,81) else 1)*p**(k-1)
        for first in (1,3):
            s={pow(x0,first,q)*v%q for v in O}
            assert all((a+h*q//p)%q in s for a in s for h in range(p))
        assert gcd(base,q)==1
assert len(orbit(81,25*169))==195
assert len(orbit(625,9*169))==39
assert sorted(5*v%9 for v in orbit(625,9))==[2,5,8]
assert sorted(3*v%25 for v in orbit(81,25))==[3,8,13,18,23]
print("Native mod-16 support and prime-power orbit controls passed")
