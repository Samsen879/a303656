from wave245_affine_plane import *
from fractions import Fraction
import sympy as sy
from math import gcd

go=lambda a,b:sy.Poly(a.as_expr()+sy.I*b.as_expr(),x,domain=sy.QQ_I)
a=go(U,V);b=go(W,Z);bb=go(W,-Z)
def res(f,g):
    z=sy.QQ_I.convert(sy.resultant(f,g))
    return int(z.x*z.x+z.y*z.y)
r1,r2=res(a,b),res(a,bb)
M=4*21**24
assert gcd(r1,r2)==M
q1,v1=divmod(r1,M*53*173)
q2,v2=divmod(r2,M*18541)
assert v1==v2==0 and q1.bit_length()==422 and q2.bit_length()==421
assert all(sy.isprime(p) for p in (53,173,18541))
assert not sy.isprime(q1) and not sy.isprime(q2)
assert gcd(q1*q2,53*173*18541)==1
p,i,rr=18541,-6526,10997
assert (i*i+1)%p==0
a,ab,b,bb=[F.set_modulus(p) for F in (U+i*V,U-i*V,W+i*Z,W-i*Z)]
z=P([0,1]).set_modulus(p)
h=H.set_modulus(p)
assert a.gcd(bb).degree()==1
assert [int(F.eval(rr))%p for F in (a,ab,b,bb)]==[0,1250,6985,0]
assert J.eval(rr)%p==0 and J.diff().eval(rr)%p and G.eval(rr)%p
n=pw(int(-a.diff().eval(rr)),int(b.eval(rr)),p)
e=pw(int((z*bb).diff().eval(rr)),int(ab.eval(rr)),p)
assert (n,e,int(-rr*G.eval(rr)*J.diff().eval(rr))%p)==(2146,3738,1055)
ch=lambda u:pow(int(u)%p,(p-1)//2,p)
assert ch(-pw(int(ab.eval(rr)*b.eval(rr)),int(-ab.eval(rr)*b.eval(rr)),p))==1
counts=[0,0]
for t in range(p):
    if t in [n,e]:continue
    s=t*(z-rr)
    if not any(v%2 and c==-1 for f in [a+s*b,z*bb-s*ab] for _,v,c in square_reads(f,h,p)):
        counts[int(ch(pw(t-n,t-e,p))==1)]+=1
assert counts==[1082,1040]
i0=hp(P([1,0,1]),p,5,i%p)
r0=hp(J,p,5,rr)
A,B=U+i0*V,W+i0*Z
for d,w,expected in [(58,1,[1,p-1]),(58,2,[p-1,1]),(30,1,[1,1])]:
    z0=r0+p*p*w
    c=(pw(-int(A.eval(z0)),int(B.eval(z0)),p**5)-d*z0)%p**5
    assert (c+d*rr)%p==0
    _,E=integral_pair(i0,1,c,d)
    zz=hp(E,p,4,rr)
    vals=[int(H.eval(y)) for y in (z0,zz)]
    assert all(v%(p*p)==0 and v%(p**3)!=0 for v in vals)
    assert [ch(v//(p*p)) for v in vals]==expected
print("Exact resultant support and all 18541 cuts and ordinate controls verified.")
