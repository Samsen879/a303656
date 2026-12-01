from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent


def slope_checks():
    with redirect_stdout(StringIO()):
        src=run_path(str(ROOT/"sources/1734/verify_frozen.py"))
    e0=2*(src["R"]+src["M"]*src["K"])
    step=2*src["M"]*src["T"]
    S=1009*prod(p**20*(p*p-1) for p in (2,5,7,29,31))
    E=e0+(346+1760575151*S)*step

    def pell(e,q):
        def mul(a,b):
            x,y=a
            z,w=b
            return (x*z+250*y*w)%q,(x*w+y*z)%q
        out=(1,0)
        for bit in bin(e)[2:]:
            out=mul(out,out)
            if bit=="1":
                out=mul(out,(39480499,2496966))
        return out

    B,A,C,L=2017,11252,3016,507719240
    D=116*217**3
    H=2**8*5**6*7**4*29**4*31**4*B**4
    z=pell(E,13*D*H)[1]
    assert pell(e0,841)[1]==319 and pell(step,841)==(1,0)
    def P(y):
        return 11*y**4+18*y*y-4
    assert [y for y in range(841) if P(y)%841==0]==[399,442]
    assert ((F(11)+F(18,399**2))/20)**2 < F(14,25)**2*(1-F(4,399))
    assert 97*A+26*C==B*580
    def check(Z,x,w):
        Ns=[x*x+w*w,2*(A*x+C*w),A*A+C*C]
        Rs=[100*Z*Z+18+11*Ns[0],200*B*Z+11*Ns[1],100*B*B+11*Ns[2]]
        poly=[sum(Ns[i]*Rs[k-i] for i in range(3) if 0<=k-i<3) for k in range(5)]
        poly[0]-=4
        assert poly[4]==L*L
        g1=F(poly[3],2*L)
        G=(poly[2]-g1**2)/(2*L)
        y=F(97*x+26*w-580*Z,217)
        j=F(97*w-26*x,58)
        m=(18+11*y*y-j*j)/217
        assert (G.denominator==1)==all(a.denominator==1 for a in (y,j,m))
        d1,d2=29*m,29*m-20*y*Z
        assert poly[0]-G*G==P(y)-d1*d2
        assert (F(97*(217*y+580*Z)-26*58*j,10085),F(26*(217*y+580*Z)+97*58*j,10085))==(x,w)
        if G.denominator==1 and x%5==0 and Ns[0]%20==1:
            assert y%2==1 and y*y%5==4 and j*j%5==1
            assert d1%5==2 and P(y)%5==4
            assert poly[0]%25==G%5==0
            assert 11*P(y)==(11*y*y+9)**2-125
        return G,y,j,m,d1,d2,poly[0]-G*G

    for Z,x,w in product(range(-4,5),range(-8,9),range(-8,9)):
        check(Z,x,w)
    x,w=3958373336118539342081564437505,3911112059225496106263359515654
    G,y,j,m,d1,d2,R=check(z,x,w)
    assert gcd(x,w)==1 and R%H==0 and (y%841,m%29,(d2/29)%29)==(442,17,14)
    _,yp,_,_,_,_,R2=check(z,x+20*D*B**4*w,w)
    assert R2%B**4==0 and R2%841==116 and yp%841==761

    # Use an independent shear construction to land at x,w = 8,4 mod 13.
    Q=D*H
    if not w%13:
        w+=Q*x
    x+=Q*w*next(i for i in range(13) if (x+Q*w*i)%13==8)
    w+=Q*x*next(i for i in range(13) if (w+Q*x*i)%13==4)
    G,y,j,m,d1,d2,R=check(z,x,w)
    assert gcd(x,w)==1 and G.denominator==1 and G%5==0 and x%5==0 and (x*x+w*w)%20==1
    assert R%H==0 and (y%13,j%13,d1%13,P(y)%13,R%13)==(1,4,0,12,12)
    print("1732/1734: coefficient/reconstruction grid; mod 841 roots 399,442; counter 116; protected shear mod 13 (1,4,0,12,12)")


def height_budget():
    stable=F(8885,9016)+F(65,4802)+F(273,8*7**7)+F(1,6*7**18)+F(1,6*7**57)
    budget=stable+F(13,4*63**2)+F(1,6*7**29)
    assert budget<F(9999,10000)
    def crt(rows):
        M=prod(d for _,d in rows)
        return sum(a*(M//d)*pow(M//d,-1,d) for a,d in rows)%M

    def order(a,p):
        x=a%p
        k=1
        while x!=1:
            x=x*a%p
            k+=1
        return k

    p=130439
    q=p*p
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert [order(a,p) for a in (9,25)]==[7**2*11**3]*2
    n=crt([(71,216),(123,1331),(2,p)])
    fibres=[]
    for i0 in (0,6655):
        vals=[((pow(9,i0+29645*u,p)+pow(25,29645*v,p))%p,
               (n-pow(9,i0+29645*u,1331)-pow(25,29645*v,1331))%1331)
              for u,v in product(range(11),repeat=2)]
        assert all(r==121 for _,r in vals)
        fibres.append(sum(t==2 for t,_ in vals))
    assert fibres==[1,0]

    ps=[18523,30871,85751,154351,1500283,4167451,12502351]
    assert all(p%4==3 and all(p%d for d in range(2,isqrt(p)+1)) for p in ps)
    assert all(any(pow(a,p-1,p*p)!=1 for a in (3,5)) for p in ps)
    # Remove the 7-primary part from each mod-p order independently.
    def remove7(r):
        assert r%343==0 and r%2401
        while r%7==0:
            r//=7
        return r
    orders=[order(9,p) for p in ps]
    L=lcm(3,*(remove7(o) for o in orders))
    stride=49*L*prod(ps)
    assert all(gcd(stride,o)==o//7 for o in orders)
    targets=[((pow(9,stride*k,p*p)+1+p)%(p*p),p*p) for k,p in enumerate(ps)]
    z=crt([(71,216),(51,343),*targets])
    cuts=[]
    for k in range(7):
        i=stride*k
        assert (z-pow(9,i,343)-1)%343==49
        row=[]
        for j,p in enumerate(ps):
            h=(z-pow(9,i,p*p)-1)%(p*p)
            if h%p==0:
                assert h==p and i%p==0
                row.append(j)
        cuts.append(row)
    assert cuts==[[j] for j in range(7)]
    print("1733: budget at 10^6",int(budget*10**6),"large small-block hits",fibres,"ordinary fixed-fibre cuts",cuts)


if __name__=="__main__":
    slope_checks()
    height_budget()

