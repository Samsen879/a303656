from wave245_affine_plane import *
import sympy as sy
from fractions import Fraction
x=sy.Symbol("x")
aa=sy.Poly(U.as_expr()+sy.I*V.as_expr(),x,domain=sy.QQ_I)
bb=sy.Poly(W.as_expr()+sy.I*Z.as_expr(),x,domain=sy.QQ_I)
r=sy.QQ_I.convert(sy.resultant(aa,bb))
nr=int(r.x*r.x+r.y*r.y)
assert nr%53==nr%173==0 and nr%(53*53)!=0 and nr%(173*173)!=0
assert J.TC()%39929==0 and J.TC()%(39929**2)!=0

def data(p,i,r,a):
    k,u=hp(P([1,0,1]),p,2,i%p),hp(J,p,2,r)
    ab,bb=U-k*V,W+k*Z
    f,e=integral_pair(k,1,a,0)
    assert f.eval(r)%p==e.eval(r)%p==0
    return tuple(map(int,(u,ab.eval(u)%(p*p),bb.eval(u)%(p*p),
                         f.diff().eval(r)%p,e.diff().eval(r)%p,J.diff().eval(r)%p,G.eval(u)%(p*p))))
for p,i,r,a,special,delta,count in [(53,23,16,30,43,-1,8),(53,-23,16,3,31,1,8),
                 (173,80,126,145,107,1,22),(173,-80,126,91,113,-1,15)]:
    u,a1,b1,np,ep,jp,gp=data(p,i,r,a)
    assert r and jp and gp%p
    if delta==1:
        assert a1%p==0 and a1 and b1%p and ep
        assert pw(-np,b1,p)==special
    else:
        assert b1%p==0 and b1 and a1%p and np
        assert pw(ep,a1,p)==special
    h=H.set_modulus(p)
    survived=0
    for z in range(p):
        if z==special:continue
        if not any(e%2 and c==-1 for f in pair(p,i,1,(a-z*r)%p,z) for q,e,c in square_reads(f,h,p)):
            survived+=1
    assert survived==count

p,i,a=39929,-14772,29144
u,a1,b1,np,ep,jp,gp=data(p,i,0,a)
assert a1%p==gp%p==0 and a1 and gp and b1%p and ep and jp
rho,sigma=u//p,pw(-int(G.TC()//p),int(G.nth(1)),p)
K=pw(rho*(gp//p)*jp*(a1//p),b1*ep,p)
T0,T1=(K*(-rho))%p,(K*(sigma-rho))%p
assert (rho,sigma,np,b1%p,T0,T1)==(4386,889,37858,2345,8267,19109)
assert pow(pw(T1,T0,p),(p-1)//2,p)==1
assert pw(-np,b1,p)==38755
ch=lambda m:pow(m%p,(p-1)//2,p)
assert (ch(T0*np),ch(T0*(np+3*b1)))==(p-1,1)
assert ch(-(int(J.TC())//p)*(int(G.TC())//p))==1
assert (-(int(J.TC())//p)*(int(G.TC())//p))%p==24429
print("Four literal odd-paired disks and the 39929 three-branch half screen passed.")
