"""Independent finite arithmetic for Wave 271, using only the standard library."""
from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import permutations, product
from math import gcd, isqrt, prod
from pathlib import Path
import ast

ROOT = Path(__file__).resolve().parent


def o4():
    hnf = [(a, b, 24//a) for a in range(1, 25) if 24 % a == 0 for b in range(24//a)]
    counts = {}
    for q in (8, 27):
        matrices = [(a, b, c, d) for a, b, c, d in product(range(q), repeat=4)
                    if (a*d-b*c) % q == 1]
        assert len(matrices) == {8:384, 27:17496}[q]
        counts[q] = []
        for i, j, k in hnf:
            residues = Counter()
            for a, b, c, d in matrices:
                u, v = a*i-(c*j+d*k), a*j+b*k+c*i
                if q == 8:
                    if u % 2 or v % 2:
                        continue
                    u, v = u//2, v//2
                else:
                    u, v = u*14, v*14
                residues[(u*u+v*v) % q] += 1
            counts[q].append(residues)
    for alpha in (73, 181):
        h = Counter((x[alpha % 8], y[alpha % 27]) for x, y in zip(counts[8], counts[27]))
        assert h == {(0, 972):36, (64, 972):16, (128, 972):8}
        assert Fraction(sum(a*b*n for (a,b),n in h.items()),384*17496) == Fraction(8,27)
    for prime, exponent, want in ((5,1,Fraction(3,5)), (5,2,Fraction(13,75)),
                                   (5,3,Fraction(17,375)), (13,2,Fraction(37,1183))):
        q = prime**exponent
        relation = Counter((a*b) % q for a, b in product(range(q), repeat=2))
        numerator = sum(relation[t]*relation[(t+24)%q] for t in (0,(-24)%q))
        denominator = sum(relation[t]*relation[(t+24)%q] for t in range(q))
        assert Fraction(numerator, denominator) == want
        assert want == Fraction(2*(prime*(exponent+1)-exponent),q*(prime+1))
        y = Fraction(prime+1,2*prime-1)
        if exponent == 1:
            assert y*want == Fraction(2,prime) and 0 < 2*(1-y) < 1

    # Use one unimodular row family in each phase at the exact critical length.
    X = 10**30
    H = 10**20
    c, d = 215, 217
    for alpha, (r, s) in ((73,(7,17)),(181,(61,-37))):
        a0 = 24*pow(d,-1,c) % c
        b0 = (a0*d-24)//c
        step = (r-a0)*pow(c,-1,216) % 216
        a, b = a0+step*c, b0+step*d
        assert (a % 216,b % 216) == (r % 216,s % 216)
        def point(k):
            u, v = (a+216*k*c-d)//2, (b+216*k*d+c)//2
            x, y = u+d, (b+216*k*d-c)//2
            return u*u+v*v,x*x+y*y
        for Z in (X//3,2*X//3,X):
            lo, hi = 0, 1
            while point(hi)[0] <= Z:
                hi *= 2
            while hi-lo > 1:
                mid = (lo+hi)//2
                if point(mid)[0] <= Z:
                    lo = mid
                else:
                    hi = mid
            m, shifted = point(hi)
            assert Z<m<=Z+H and m%216==alpha and shifted-m==24
    F=Fraction
    assert (F(3,8)*F(5,3)-1,F(3,8)*F(9,4)-1,F(39,64)-F(2,3)) == (
        -F(3,8),-F(5,32),-F(11,192))
    print("O4: 60 HNF orbits, mass 8/27 in each phase, split-power controls, six critical-window matrices")


@cache
def phi3(n):
    lower = {d for k in range(1,isqrt(n)+1) if n%k==0 for d in (k,n//k)}-{n}
    v, rem = divmod(3**n-1,prod(phi3(d) for d in lower))
    assert rem == 0
    return v


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def lean_integer():
    orders = (3,6,17,19,24,36,72,108,114,153,228,306,459,646,684,1224,2907,
              3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,76,323,342)
    def aur(k):
        return gcd(phi3(k),3**(k//6)+1+3**((k//6+1)//2))
    a0, rem = divmod(prod(phi3(k) for k in orders)*aur(918)*aur(1026),
                     4*19*19441*25480398173*647*806238245474547206594600647)
    assert rem==0
    a = 8*a0
    d, rem = divmod(3**13*23676985187207678801*prod(map(phi3,(272,304,816,2448,2736,8208,139536))),
                    1155979998277555969873265235621575441*5641553)
    assert rem==0
    B, C = 3**92378,3**22610
    b, r = divmod(B-C,2*a)
    e, t = divmod(B+C,2*d)
    assert r==t==0 and min(a,b,d,e)>0
    def numerators(a,b):
        return 3*b+2*e-13*(3*a+2*d), -2*b+3*e-13*(-2*a+3*d)
    xnum, ynum = numerators(a,b)
    assert xnum%26==ynum%26==0
    x,y=xnum//26,ynum//26
    U=B+2*(x*x+y*y)
    assert (U%64,U%3,U%2**32,U%13**4)==(27,2,3368738971,19040)
    assert B<U and (25+U**2)*10000//(25+B**2)==17502
    assert a%3 and a%16==8 and a%169==130 and (a//13)%13==10
    assert a%73 and not b%73 and a%956353 and not b%956353 and not a%5301533
    assert gcd(a,phi3(323))==phi3(323)//647 and b%647==0
    assert tuple(q%26 for q in numerators(a*647,b//647))==(14,8)
    coords=((x,y),(x+3*a,y-2*a),(x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d))
    assert tuple(2*(i*i+j*j) for i,j in coords)==(U-B,U-C,U+C,U+B)
    for (i,j),(k,l),exp in ((coords[0],coords[3],184756),(coords[1],coords[2],45220)):
        u,v=2*(i*k-j*l),2*(i*l+j*k)
        assert U**2+25==u**2+v**2+3**exp+5**2
    exponents=(20748,45220,13260,184756,15708,20020,12540)
    marked=(73,1181,29,5501,53,956353,5301533)
    inert=(7,11,19,23,31,101399)
    assert all(map(prime,marked+inert))
    assert tuple(U%(p*p) for p in marked)==(1826,844416,59,9703765,2280,313253501576,11715344292239)
    assert tuple(U%(p*p) for p in inert)==(24,53,182,150,958,728389639)
    for i,p in enumerate(marked,1):
        for j,exp in enumerate(exponents,1):
            v=(U*U-pow(3,exp,p*p))%(p*p)
            expect=(i&j).bit_count()%2 if i<=5 else 0
            assert v!=0 and (v%p==0)==bool(expect)
    for p,exp in product(inert,exponents):
        assert p%4==3 and (U*U-pow(3,exp,p))%p
    print("D13: literal integral anchor, 49 marked and 42 inert reads, both norm representations, 647 veto")


def o5():
    file=(ROOT/"sources/2283/O5_minimal.py").read_text()
    constants={node.targets[0].id:node.value.value for node in ast.parse(file).body
               if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name)
               and isinstance(node.value,ast.Constant)}
    E,S=constants["E"],constants["S"]
    g=gcd(E,S)
    B=S//g
    assert g==600836544 and B%2 and gcd(E//g,B)==1

    def mul(a,b,mod):
        x,y=a
        z,w=b
        return ((x*z+250*y*w)%mod,(x*w+y*z)%mod)
    def Z(n,mod):
        a=(1,0)
        for digit in bin(n)[2:]:
            a=mul(a,a,mod)
            if digit=="1":
                a=mul(a,(39480499,2496966),mod)
        return a[1]
    def W(z):
        return 100*z**4+36*z**2+5

    assert gcd(W(Z(E,S)),S)==1 and S//gcd(S,Z(S,S))==97*313
    orders=[m for m in range(1,1001) if B%m==0]
    maxima={m for m in orders if not any(n>m and n%m==0 for n in orders)}
    assert len(orders)==240 and len(maxima)==141
    assert B%1001 and B%1002 and not B%1003

    # Full quartic norm computation. It does not use the pinned trace ideal or
    # its normalized Dickson seed. Multiplication by X shifts this basis.
    def shift(v):
        a,b,c,d=v
        return -d,a-356*d,b-49286*d,c-356*d
    perms=[(perm,(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4)))
           for perm in permutations(range(4))]
    x=(1,0,0,0)
    norms=[]
    for m in range(1,1001):
        x=shift(x)
        if m not in maxima:
            continue
        col=[(x[0]-1,*x[1:])]
        for _ in range(3):
            col.append(shift(col[-1]))
        determinant=abs(sum(sign*prod(col[j][p[j]] for j in range(4)) for p,sign in perms))
        assert determinant
        k=gcd(determinant,Z(g*m,determinant))
        actual=gcd(k,W(Z(E,k)))
        assert actual==1,(m,actual)
        norms.append((m,determinant.bit_length()))
    assert len(norms)==141
    print("O5: full quartic determinant, 240 orders through 1000 via 141 maximal gcds, r >= 1003")
    print("O5 norm-size digest",sha256(repr(norms).encode()).hexdigest())


if __name__=="__main__":
    o4()
    lean_integer()
    o5()
