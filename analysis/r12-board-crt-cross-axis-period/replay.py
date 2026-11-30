from fractions import Fraction

c, d = 496791542, 496792621

def rem(p, e, u, v, offset=0):
    assert 0 <= 90*u <= c and 0 <= 90*v <= d
    m = p**e
    return (pow(3,c,m) + pow(5,d,m) + offset
            - pow(3,c-90*u,m) - pow(5,d-90*v,m)) % m

def val(z, p, e):
    return next((k for k in range(e) if z % p**(k+1)), e)

def common(X, Y, rows):
    out = []
    for u in range(1, X+1):
        for v in range(1, Y+1):
            assert rem(2,3,u,v,2) == 2 and rem(3,2,u,v) == 0
            if all((k := val(rem(p,e,u,v),p,e)) == e or k % 2 == 0
                   for p,e in rows):
                out.append((u,v))
    return out

coeff = [tuple(pow(g,a,p) * ((pow(g,90,p*p)-1)//p) % p
               for g,a in ((3,c),(5,d))) for p in (7,11,19)]
assert coeff == [(5,2),(0,7),(12,15)]
assert [len(common(7,19,[(p,2)])) for p in (7,11,19)] == [19,7,7]
assert common(7,19,[(7,2),(11,2)]) == [(4,11)]
assert common(7,19,[(7,2),(19,2)]) == []
assert [val(rem(p,e,4,11),p,e) for p,e in ((7,5),(11,3))] == [4,2]
assert len(common(133,19,[(7,2),(19,2)])) == 19
assert len(common(7,133,[(7,2),(19,2)])) == 7

# One complete y-period at depths 4 and 2.
rho7 = Fraction(1,7**3) + Fraction(6,7**2)
assert len(common(1,3773,[(7,4),(11,2)])) == 3773*rho7/11 == 43
print("PASS: same H, clipped counts 1 and 0, complete counts 19, 7, 43")

