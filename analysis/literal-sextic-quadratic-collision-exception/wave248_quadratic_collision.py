from wave245_affine_plane import *
from sympy import isprime

def valuation(v,p):
    v=int(v)
    assert v
    k=0
    while v%p==0:
        v//=p;k+=1
    return k
def vzero(p,i):
    q,r=hp(P([1,0,1]),p,3,i%p),hp(J,p,3,0)
    return (valuation((U-q*V).eval(r),p),valuation((W+q*Z).eval(r),p),valuation(r,p))
assert J.TC()==4*3**16*5**2*7**16*13*17*39929 and isprime(39929)
for p,i,e,r0 in [(5,2,2,2),(13,5,1,1),(17,4,1,1),(39929,-14772,1,1)]:
    assert vzero(p,i)==(e,0,r0) and vzero(p,-i)==(0,0,r0)

p=39929
i,r=hp(P([1,0,1]),p,8,(-14772)%p),hp(J,p,8,0)
rho,sigma=(r%p**2)//p,hp(G,p,2,0)//p
A,AB,B,BB=U+i*V,U-i*V,W+i*Z,W-i*Z
a,b=29144,38755
N,E=integral_pair(i,1,a,b)
assert N.set_modulus(p)==1605*P([0,0,217,1]).set_modulus(p)
assert E.eval(-36287)%p==0 and E.diff().eval(-36287)%p
assert (rho,sigma,N.nth(2)%p,E.nth(1)%p)==(4386,889,28853,16507)
R=pw(-int(AB.eval(r)//p)*int(N.nth(2)),int(B.eval(r)*E.nth(1)),p)
assert (R*rho%p,R*(rho-sigma)%p)==(14521,38279)
ch=lambda u:pow(int(u)%p,(p-1)//2,p)
assert ch(14521)==ch(38279)==1
assert ch(H.eval(-217))==ch(H.eval(-36287))==p-1

z1,z2=r+p*p,p*p
m=p**8
s1=pw(-int(A.eval(z1)),int(B.eval(z1)),m)
s2=pw(-int(A.eval(z2)),int(B.eval(z2)),m)
assert (s1-s2)%p==0
dd=pw((s1-s2)//p,(z1-z2)//p,p**7)
cc=(s2-dd*z2)%p**7
assert (cc%p,dd%p)==(a,b)
E=integral_pair(i,1,cc,dd)[1]
z3=hp(E,p,7,0)
def unit(z,e):
    u=H.eval(z)
    assert valuation(u,p)==e
    return int(u//p**e)%p
uu=[unit(z,e) for z,e in [(z1,4),(z2,4),(z3,6)]]
assert uu==[19246,24429,8095] and all(ch(x)==1 for x in uu)
print("Exact zero disk support, exceptional-slope veto and literal three-root control verified.")
