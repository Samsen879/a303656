import contextlib, io, runpy
from pathlib import Path
from fractions import Fraction
from math import gcd, isqrt
from sympy import symbols, Poly, expand
with contextlib.redirect_stdout(io.StringIO()):
    s=runpy.run_path(str(Path(__file__).with_name('verify_nine.py')))
y,w=symbols('y w')
# Arithmetic via direct coefficient division, not evaluation at test points.
z=2*y*w
F=500*z**4+180*z*z
from sympy import Rational
def Q(a,b): return Rational(a,b)
import inspect
src=inspect.getsource(s['coordinates'])
exec(src)
for a,(u,v) in coordinates(y,w).items():
    f=Poly(expand(u*u+v*v-F-a),y,w)
    assert f.rem(Poly(y*y-250*w*w-1,y,w)).is_zero, a
assert 39480499**2-250*2496966**2==1
R,M=s['R'],s['M']
def powmat(e,q):
    u,v,x,z=1,0,0,1
    a,b,c,d=39480499%q, (250*2496966)%q,2496966%q,39480499%q
    while e:
        if e%2:
            u,v,x,z=(u*a+v*c)%q,(u*b+v*d)%q,(x*a+z*c)%q,(x*b+z*d)%q
        a,b,c,d=(a*a+b*c)%q,(a*b+b*d)%q,(c*a+d*c)%q,(c*b+d*d)%q
        e//=2
    return u,x
assert powmat(R,25)[0]==1 and powmat(M,25)==(1,0)
assert powmat(R,2)[1]==0 and powmat(M,2)==(1,0)
assert R%25034856==0 and M%25034856==0
for p in [3,7,11,19,23,31]:
    assert powmat(R,p*p)==powmat(M,p*p)==(1,0)
def t(n,q):
    y,w=powmat(n,q)
    z=(2*y*w)%q
    return (500*z**4+180*z*z)%q
for c,d,p,r,N in s['ROWS']:
    assert 2<=p and all(p%j for j in range(2,isqrt(p)+1)) and p%4==3
    assert M%N==0 and R%N==r%N and powmat(M,p*p)==(1,0)
    v=(c*t(R,p*p)+d)%(p*p)
    assert v%p==0 and v!=0
assert (2*t(R,4259**2)+73)%(4259**2)==4259*4017
autoD={24:3,27:27,28:7,30:3,31:31,38:19,39:3,42:7,44:11}
autoE={-31:31,-27:27,-23:23,-19:19,-15:3,-11:11,-7:7,-3:3,21:7,33:11,57:19,69:23,77:11}
for c,auto in [(1,autoD),(2,autoE)]:
    for d,b in auto.items():
        assert b%4==3 and d%b==0 and gcd(d//b,b)==1
        p=next(k for k in [3,7,11,19,23,31] if b%k==0)
        assert p**4 % (b*p) == 0
        assert powmat(R,p*p)==powmat(M,p*p)==(1,0)
        assert (c*t(R,p**4)+d)%(b*p)==d%(b*p) and powmat(M,p*p)==(1,0)
allpairs=[(c,d) for c,d,*_ in s['ROWS']]+[(1,d) for d in autoD]+[(2,d) for d in autoE]+[(1,43)]
assert len(allpairs)==len(set(allpairs))==47 and set(allpairs)==set(s['forms'])
print('PASS: 9 symbolic identities; 24 matrix/valuation rows, 22 fixed blocks, one whole block; verified e=73.')
