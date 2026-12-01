from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent


def labels():
    c=2370
    C,r=divmod(25**135-25**100+3**540-3**113+7986363,441*39929)
    assert not r
    N=C-c*c
    t=pow(2,(N-1)//4,N)
    assert (t*t+1)%N==0
    a,b=N,N-t
    while b*b>N:
        a,b=b,a%b
    a,b=sorted((b,isqrt(N-b*b)),reverse=True)
    assert a*a+b*b==N
    M=c*c//2

    def lambda_p(x,y,p):
        q=p*p
        def mul(u,v):
            a,b=u
            c,d=v
            return (a*c-b*d)%q,(a*d+b*c)%q
        n=pow(x*x+y*y,-1,q)
        z=mul((x,y),(x*n,y*n))
        R=(1,0)
        for bit in bin(p+(1 if p%4==3 else -1))[2:]:
            R=mul(R,R)
            if bit=="1":
                R=mul(R,z)
        assert R[0]==1 and R[1]%p==0
        return R[1]//p
    def tag(a,b):
        return [lambda_p(a,b,p) for p in (3,5,79)]
    assert (a%M,b%M)==(2311637,219980)
    assert tag(a,b)==[1,4,27] and pow(C,39,79)==78
    assert gcd(C,25**100+3**113-7986363)==1
    C1=1229644324727718210206653169
    C2=125446565594986610626469
    cert={C1:(23281766748607,7336387),23281766748607:(62491657,),
          C2:(2275929906479,),2275929906479:(177493,719)}
    def prove(n):
        if n not in cert:
            assert n>1 and all(n%d for d in range(2,isqrt(n)+1))
            return
        qs=cert[n]
        for q in qs:
            prove(q)
        F=prod(qs)
        assert F*F>n and (n-1)%F==0
        for q in qs:
            w=next(w for w in range(3,40) if pow(w,n-1,n)==1
                   and gcd(pow(w,(n-1)//q,n)-1,n)==1)
            assert w>=3
    controls=[]
    for n,A,B,x,y in ((C1,-35066284729213,132217130,-35066284729255,120564512),
                     (C2,354184366487,11453780,354184366415,-13497838)):
        prove(n)
        assert n==A*A+B*B+c*c==x*x+y*y and (A%M,B%M,n%M)==(a%M,b%M,C%M)
        norm=[]
        for u,v in ((x,y),(y,x)):
            for X,Y in product((u,-u),(v,-v)):
                k=gcd(A-X,B-Y)
                if k%6==0:
                    norm.append((k,tag(X,Y)))
        assert len(norm)==1
        controls.extend(norm)
    assert controls==[(6,[0,4,37]),(18,[1,3,50])]
    print("1735: literal residue", (C%M,a%M,b%M),"literal labels",tag(a,b),"normalized controls",controls)


def short_relations():
    def relation(p,h):
        reads={pow(9,u,p):u for u in range(-h,h+1)}
        assert len(reads)==2*h+1
        return sorted((reads[pow(25,-w,p)],w) for w in range(-h,h+1)
                      if pow(25,-w,p) in reads and (w or reads[1]))
    rows=[]
    for p,h,u,w,want in ((130439,233,233,-71,17007680332),(72031,74,49,-74,4550558425)):
        assert not relation(p,h-1)
        assert relation(p,h)==[(-u,-w),(u,w)]
        q=p*p
        actual=(pow(9,u,q)*pow(25,w,q)-1)%q
        assert actual%p==0 and actual
        D=actual*pow(9,max(-u,0),q)*pow(25,max(-w,0),q)%q
        assert D==want
        rows.append((p,(u,w),D))
    budget=F(273,20*7**7)+F(1,6*7**27)
    assert budget>0
    for B in range(1,25):
        assert sum(abs(u) for u,w in product(range(-B,B+1),repeat=2))==B*(B+1)*(2*B+1)<=6*B**3
    print("1736: exhaustive minimum relation boxes",rows)


def signed_gap():
    with redirect_stdout(StringIO()):
        d=run_path(str(ROOT/"sources/1737/verify_frozen.py"))
    A,C,B,L=11252,3016,2017,507719240
    E=2*(d["R"]+d["M"]*d["K"])
    S=2*d["M"]*d["T"]
    H=2**8*3**3*5**6*7**4*11**3*29**4*31**4*B**4
    x,w=3674997037289195228931098888365548840102514234375,3347057996213749631301567785688426209626962750466
    q=B*lcm(116*217**3*B*H,abs(A*w-C*x))

    def pell(e,q):
        def mul(a,b):
            x,y=a
            z,w=b
            return (x*z+250*y*w)%q,(x*w+y*z)%q
        P=(1,0)
        for t in bin(e)[2:]:
            P=mul(P,P)
            if t=="1":
                P=mul(P,(39480499,2496966))
        return P
    assert [(pell(E,p)[1],pell(S,p)) for p in (16,5,29)]==[(0,(1,0)),(3,(1,0)),(0,(1,0))]
    Z=pell(E,q)[1]
    N=[x*x+w*w,2*(A*x+C*w),A*A+C*C]
    M=[100*Z*Z+18+11*N[0],200*B*Z+11*N[1],100*B*B+11*N[2]]
    coeff=[sum(N[i]*M[k-i] for i in range(3) if 0<=k-i<3) for k in range(5)]
    coeff[0]-=4
    assert coeff[4]==L*L
    G=(coeff[2]-F(coeff[3],2*L)**2)/(2*L)
    err=coeff[0]-(G+10)**2
    assert G.denominator==1 and gcd(x,w)==1 and x%5==0 and N[0]%20==1
    assert (Z%B**4,G%B**4)==(5759815159645,7968666425381)
    assert err%H==0 and err%B**5==49*B**4

    def f0(Z,x,w):
        N=x*x+w*w
        y=F(97*x+26*w-580*Z,217)
        G=F(58,217)*(9+50*Z*Z+11*N)+F(10085,25172)*(N-y*y)
        return N*(100*Z*Z+18+11*N)-4,G
    def mod(t,q):
        t=F(t)
        return t.numerator*pow(t.denominator,-1,q)%q
    observed=set()
    for z,x,w in product(range(0,64,16),range(1,64,2),range(0,64,2)):
        f,G=f0(z,x,w)
        if mod(G,2)==0:
            assert w%4==0
            observed.add((mod(G,8),f%16))
            assert all((f-(mod(G,16)+r)**2)%16 for r in (-5,5))
    assert observed=={(4,9)}
    for z,x,w in product(range(3,25,5),range(0,25,5),range(25)):
        N=x*x+w*w
        if N%5!=1:
            continue
        f,G=f0(z,x,w)
        k=(N-1)//5
        assert f%25==0 and (f//25-(k+1)*(k+2))%5==0
        assert mod(G/5,5)==(3-k)%5
        assert (f//25-(mod(G/5,5)-2)**2)%5
    assert all((11*y**4+18*y*y-229)%29 for y in range(29))
    print("1737: frozen +10 residual digit",49,"2-adic pair",observed,"mod 5 and 29 exclusions")


if __name__=="__main__":
    labels()
    short_relations()
    signed_gap()

