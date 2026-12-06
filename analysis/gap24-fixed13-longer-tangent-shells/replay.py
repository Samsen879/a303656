"""Exact strip-count and genuinely long native-row controls."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def floor(x):
    return x.__floor__()


def ceil(x):
    return x.__ceil__()


def compare_strip(q,k,c,alpha,beta,width,closed):
    # b*c=-k mod q and alpha*c+beta <= b <= or < alpha*c+beta+width.
    lo = alpha*c+beta
    hi = lo+width
    r = (-k*pow(c,-1,q))%q
    last = floor(hi) if closed else ceil(hi)-1
    actual = sum((b*c+k)%q==0 for b in range(ceil(lo),last+1))
    length = width/q
    blocks = floor(length)
    remainder = length-blocks
    position = ((r-lo)/q)%1
    expected = blocks+int(position<=remainder if closed else position<remainder)
    assert actual == expected
    return int(position == remainder or position == 0)


controls,atoms = 0,0
for q,k,alpha,beta,closed in product(
        (12,25,37,84),(1,8,24),(F(-7,3),F(2,5),F(3)),
        (F(-1,7),F(0)),(False,True)):
    for c in range(-q//2,q//2+1):
        if gcd(c,q)!=1:
            continue
        for width in (F(0),F(1,3),F(q,3),F(q),F(2*q+1,1)):
            atoms += compare_strip(q,k,c,alpha,beta,width,closed)
            controls += 1
assert atoms>0
print(f"{controls} exact affine-strip controls, {atoms} endpoint equalities.")

N = 217
q = N**11
X,H = 8*N**30,4*N**20
assert H**3==X**2 and q%216==1
assert q**768 > X**169
assert q**30 < X**11 < (4*q)**30
Q = q*q+1
assert Q%13 != 0
slots = {73:{1:47,3:69,4:70},181:{1:37,3:15,4:16}}
for phase in (73,181):
    for d,sign in product((1,3,4),(-1,1)):
        k=24//d
        h=slots[phase][d]
        a=sign*4*N**4+k+h-4*sign
        b=a*q-k
        C,E=d,d*q
        assert gcd(C,E)==d and a*E-b*C==24
        assert (a-E)%2==(b+C)%2==0
        m=((a-E)//2)**2+((b+C)//2)**2
        assert m%216==phase and (d*d*Q)%13 != 0
        assert b%q==(-k)%q
        Z=F(m)-F(H,2)+F(3,10)
        assert F(X,3)<=Z<=X and Z+F(H,3)<m<Z+F(2*H,3)
        assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)
        # Squaring the literal curved boundary is exact on either branch.
        z = F(b)+F(k,Q)
        assert z*sign>0
        def radicand_at(y):
            return F(q*q,Q)*(4*y+48-d*d*Q-F(k*k,Q))
        assert z*z==radicand_at(m)
        assert radicand_at(Z)<z*z<radicand_at(Z+H)
        # For a shell whose endpoint is the native atom the equality is kept.
        assert z*z==radicand_at(m)
        assert radicand_at(m-H)<z*z<radicand_at(m+H)
    print(f"Phase {phase}: genuine longer rows in d=1,3,4, both branches, literal ends verified.")

assert F(2,3)-2*F(169,768)==F(29,128)
assert F(1,2)-F(4,3)*F(11,30)==F(1,90)
assert F(1,2)-F(4,3)*F(3,8)==0
print("First-old-boundary, longer-shell, and tangent-cutoff exponents verified.")

