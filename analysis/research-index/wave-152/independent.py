from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent


def v(n,p):
    if not n:
        return 1000000
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e


def add_poly(a,b):
    out=[0]*max(len(a),len(b))
    for f in (a,b):
        for i,x in enumerate(f):
            out[i]+=x
    return out


def mul_poly(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def center_checks():
    def center(Z,x,w,B,A,C):
        n=add_poly(mul_poly([x,A],[x,A]),mul_poly([w,C],[w,C]))
        z2=mul_poly([Z,B],[Z,B])
        f=mul_poly(n,add_poly([18+100*z2[0],100*z2[1],100*z2[2]],[11*u for u in n]))
        f[0]-=4
        L=isqrt(f[4])
        assert L*L==f[4]
        g1=F(f[3],2*L)
        return f[0],(f[2]-g1*g1)/(2*L),L

    rows=[]
    for A,C,B,p in ((12768,1710,2297,3),(12882,0,2297,3),(11704,5054,2297,7),(16472,6106,3061,71)):
        g=gcd(A,C)
        r,s=A//g,C//g
        d=r*r+s*s
        assert v(g,p)==1 and (10*B*d)%p
        roots=[y for y in range(p) if (11*y**4+18*y*y-4)%p==0]
        assert not roots
        actual=[]
        for Z,x,w in product((-2,0,3),range(p),range(p)):
            f,G,L=center(Z,x,w,B,A,C)
            mu,J=r*x+s*w,r*w-s*x
            integral=G.denominator%p!=0
            assert integral==(J%p==0)
            if integral:
                y=F(10*(B*g*mu-(A*A+C*C)*Z),L)
                R=f-G*G
                assert (R-(11*y**4+18*y*y-4)).numerator%p==0
                actual.append(v(R.numerator,p))
            else:
                assert v(G.denominator,p)==1
        assert actual and set(actual)=={0}
        rows.append((B,p,len(actual)))
    with redirect_stdout(StringIO()):
        raw=run_path(str(ROOT/'sources/1724/verify_frozen.py'))
    E=2*(raw["R"]+raw["M"]*(raw["K"]+67434*raw["T"]))
    A,C,B=12768,1710,2297
    X=8023246991182750815275863657068321681197073409
    W=3610928766665609721354328038376828982176962114
    det=abs(A*W-C*X)
    n=A*A+C*C
    L=isqrt(n*(100*B*B+11*n))
    q=lcm(B*det,3*B*8*L**3,B**5,B*961147000,4259**2,B*7*31*43*13)
    def mul(a,b):
        x,y=a
        z,w=b
        return (x*z+250*y*w)%q,(x*w+y*z)%q
    a=(1,0)
    for bit in bin(E)[2:]:
        a=mul(a,a)
        if bit=="1":
            a=mul(a,(39480499,2496966))
    Z=a[1]
    j,rem=divmod(Z-2144,B)
    assert not rem
    x,w=A*j+X,C*j+W
    f,G,_=center(Z,x,w,B,A,C)
    assert gcd(x,w)==1 and G.denominator==1
    assert (f%3,G%3,(f-G*G)%B**4)==(1,0,0)
    _,H,_=center(Z,x,w+20,B,A,C)
    assert v(H.numerator,3)-v(H.denominator,3)==-1
    print("1724: independent polynomial coefficient controls",rows,"actual f,G mod 3",(f%3,G%3))


def budgets():
    bound1=lambda ell:F(45,7*ell*(ell-1))
    assert bound1(7)==F(15,98)
    assert all(bound1(ell)<=F(15,98) for ell in range(7,500))
    assert F(45,2)*F(1,23)==F(45,46)
    p=72031
    assert all(p%d for d in range(2,isqrt(p)+1))
    orders=[]
    for a in (9,25):
        x=1
        for i in range(1,p):
            x=x*a%p
            if x==1:
                orders.append(i)
                break
    assert orders==[15*7**4,15*7**2]
    powers=[pow(a,p-1,p*p) for a in (3,5)]
    assert any(x!=1 for x in powers)
    phase=[(71,216),(51,343),(2,p)]
    P=prod(m for _,m in phase)
    n=sum(x*(P//m)*pow(P//m,-1,m) for x,m in phase)%P
    reads=[(pow(9,735*i,p)+1)%p for i in range(49)]
    assert len(set(reads))==49 and reads.count(n%p)==1
    assert all(v((n-pow(9,735*i,343)-1)%343,7)==2 for i in range(49))
    print("1723: budget 15/98, 45/46; artificial CRT n",n,"orders",orders,"Wieferich powers",powers,"live",48)


def cyclotomic_checks():
    T=3**8
    ps=(97,577,769)
    J=T*T-T+1
    assert J==prod(ps)
    W,K={},{}
    for d in range(1,8722):
        if 8721%d:
            continue
        support=[p for p in (3,17,19) if d%p==0]
        K[d]=8*d*prod(p-1 for p in support)//prod(support)
        z=F(1)
        for flags in product((0,1),repeat=len(support)):
            e=d//prod(p for on,p in zip(flags,support) if on)
            t=T**e+1
            z=z/t if sum(flags)%2 else z*t
        assert z.denominator==1
        W[d]=z.numerator >> v(z.numerator,2)
    assert W[3]==J
    signature=[]
    for k,j,l in product(range(-2,3),(-1,1),(-1,0,1)):
        captured=[]
        for p in ps:
            V={d:W[d]*pow(3,-K[d],p)%p for d in W}
            assert [d for d in V if d not in (1,3,9,17,27,51,57) and V[d]!=1]==[]
            assert V[9]==V[27]
            rho=9*V[1]*pow(V[9],k,p)*pow(V[51],j,p)*pow(V[57],l,p)%p
            if rho*rho%p==1:
                captured.append(p)
        if captured:
            signature.append((k,j,l,captured))
    assert signature==[(-2,-1,0,[97]),(2,1,-1,[769])]
    assert gcd(3*(1-T)-4*17**2,J)==1
    b,c=3**46189,3**11305
    A,B=(b*b-c*c)//2,(b*b+c*c)//2
    assert gcd(A,J)==1 and B%J==0
    q=73**2
    controls=[]
    for S,R,e,p,G in (((1,),(9,27,51),442,97,1177),((1,9,27,51),(57,513),2426,769,76)):
        X=3**e*prod(W[d] for d in S)
        Y=prod(W[d] for d in R)
        r,s=abs(X*X-Y*Y)//2,X*Y
        assert r%p==0 and A%p!=0 and B%s==0
        N=(A*pow(r,-1,q))**2+(B*pow(s,-1,q))**2
        H=r*r+s*s
        gs=[g for g in range(1,q) if gcd(g,73)==1 and (H*g*g-2*g+N)%q==0]
        assert G in gs
        controls.append((p,A%p,G))
    assert controls==[(97,88,1177),(769,760,76)]
    print("1722: independent Möbius blocks and 30 signatures",signature,"actual r failures",controls)


if __name__=="__main__":
    center_checks()
    budgets()
    cyclotomic_checks()

