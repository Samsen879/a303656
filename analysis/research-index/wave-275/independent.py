"""Independent exact Euler, Gaussian phase, and ray arithmetic checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, isqrt, lcm, prod


def log_unit(x):
    q=(x-1)/(x+1)
    v=sum((2*q**(2*j+1)/(2*j+1) for j in range(64)),F(0))
    return v,v+2*q**129/(129*(1-q*q))


def logs(n):
    x=F(n)
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**e:
        e-=1
    l0,l1=log_unit(x/F(2)**e)
    l2,h2=log_unit(F(2))
    if e<0:
        l2,h2=h2,l2
    return l0+e*l2,l1+e*h2


def clip_primes(n):
    primes=[2]
    for p in range(3,n+1,2):
        cap=isqrt(p)
        for d in primes:
            if d>cap:
                primes.append(p)
                break
            if p%d==0:
                break
    return primes


def euler_and_ledger():
    Y=35801
    primes=clip_primes(Y)
    inert=[p for p in primes if p%4==3]
    low=2*prod(F(p,p-1) for p in inert)
    assert len(inert)==1914 and low>F(1200,161)
    def ord3(p):
        v=3%p
        k=1
        while v!=1:
            v=3*v%p
            k+=1
        return k
    assert tuple(map(ord3,(5,17)))==(4,16)
    # An exact small LCM control. The general identity follows by the
    # valuation towers of odd primes and the special 2-primary tower.
    stock={1:2}
    lr=2
    for k in range(2,81):
        stock[k],r=divmod(3**k-1,prod(v for j,v in stock.items() if k%j==0))
        assert not r
        lr=lcm(lr,3**k-1)
        assert lr==prod(stock.values())
    n=6*(lr//(lr&-lr))
    assert n%5==n%17==0

    assert logs(3)[0]>1 and logs(3)[1]<F(11,10) and logs(1000)[1]<7
    assert logs(6)[1]<2 and logs(F(25,9))[0]>1 and logs(999)[0]>6
    assert (F(11,10)*(F(3,1)/F(157,50)**2+F(7,1000)+F(3,2000)+F(1,2000000))
            +F(3,4000)+F(2,1000000))<F(9,25)
    # e^gamma < 891/500 via H_1000 - log(1000).
    assert sum((F(1,j) for j in range(1,1001)),F(0))-logs(1000)[0]<logs(F(891,500))[0]
    assert F(297,500)-F(251,3300)>F(1,2)

    Z,B=19*2**61,2**17
    L0,L1=logs(Z)
    B0,B1=logs(B)
    a,b=F(297,250),F(86,125)
    c0,c1=a*B0-b,a*B1-b
    LAM,eps=F(Z,Z-1),F(9,100000)
    assert F(Z,B)>Y and a-c1/L0>c1/L0**2>0
    assert F(1,420)/L0+logs(3)[1]/Z<eps
    assert LAM*(1+3*eps)<F(10003,10000)
    C=F(161,400)*F(4,5)*F(16,17)
    assert C==F(644,2125)
    # Evaluate the directed majorant from Abel summation established in the audit.
    def envelope(g,c,L):
        return LAM*C*F(B,Z)*((1+3*eps)*g+(1+eps)*c/L**2)
    lo=envelope(a-c1/L0,c0,L1)
    hi=envelope(a-c0/L1,c1,L0)
    theta=F(502294012804831,768000000000000)
    beta=F(5,4)-theta
    J=F(1011241206,10**9)
    assert 0<beta<theta
    tick=148619*10**18
    assert ceil(tick*beta*lo)==ceil(tick*beta*hi)==72311185
    def signed(u,L):
        return tick*((beta+theta*(J-1))*u+theta*J*F(41,25)*F(10003,10000)/(Z*L))
    assert ceil(signed(lo,L1))==ceil(signed(hi,L0))==73203317
    assert 125842296-ceil(tick*beta*hi)==53531111
    print("2321: low Euler factors",len(inert),"constant",C,"ceilings",
          ceil(tick*beta*hi),ceil(signed(hi,L0)),"unpaid",125842296-ceil(tick*beta*hi))


def zz(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c


def coupled():
    u,v=8,1
    N=u*u+v*v
    a,d,t=F(58,17),F(17,29),F(783,17)
    for s,A,phase in ((F(1060392,29),124752,(0,0)),(F(1088986,29),128116,(2228,2846))):
        assert a*s==A and d*t==27 and gcd(A,N)==gcd(27,N)==1
        b,c=N*a,N*d
        D,E=b.denominator,c.denominator
        assert (D,t.denominator,E,s.denominator)==(17,17,29,29)
        assert s.numerator%D==c.numerator%D==b.numerator%E==t.numerator%E==0
        assert (b.numerator**2+t.numerator**2)%D**2==0
        assert (c.numerator**2+s.numerator**2)%E**2==0
        for x,y,q in ((b,t,D),(c,s,E)):
            root=x.numerator*pow(y.numerator,-1,q)%q
            assert root**2%q==q-1
        assert (2*(b*b+s*s)).denominator>1 and 2*a*d==4
        trace=(b*b+t*t+c*c+s*s)/(2*N)
        C,I=s*s+c*c-t*t-b*b,2*(s*t-b*c)
        assert C.denominator==I.denominator==1
        R,J=u*u-v*v,2*u*v
        phase_num=(R*C-J*I,J*C+R*I)
        assert tuple(x%(2*N*N) for x in phase_num)==phase
        p=tuple(x/(2*N*N) for x in phase_num)
        q=(p[0]-4*u*v*a*d,p[1]+2*R*a*d)
        center=tuple(x/(2*N) for x in zz((u,v),(s-b,t-c)))
        lo=tuple(2*x for x in zz(center,(center[0]+u*a-v*d,center[1]+v*a+u*d)))
        assert lo==p and sum(x*x for x in p)==trace*trace-(A+27)**2
        if phase==(0,0):
            assert (p,q)==((9961574,2556522),(9961510,2556774))
            assert trace.denominator==1
        else:
            assert phase_num[0]==88777814728 and trace==F(705074241,65)
            assert p[0].denominator>1 and p[1].denominator>1
    print("2319: coupled 17/29 square divisibilities, actual outputs, and negative phase residues 2228/2846")


def mm(A,B):
    x,y,z,t=A
    a,b,c,d=B
    return x*a+y*c,x*b+y*d,z*a+t*c,z*b+t*d


def adj(A):
    a,b,c,d=A
    return d,-b,-c,a


def det(A):
    a,b,c,d=A
    return a*d-b*c


def divide(A,d):
    out=[divmod(x,d) for x in A]
    assert all(r==0 for _,r in out)
    return tuple(q for q,_ in out)


def mod(A,n):
    return tuple(x%n for x in A)


def ray():
    # Check the unsymmetrized number of isotropic source lines sent to
    # isotropic target lines over actual determinant-24 fibers.
    for p in (13,17,37):
        roots=[r for r in range(p) if (r*r+1)%p==0]
        assert len(roots)==2
        rows=Counter()
        for a,b,c,d in product(range(p),repeat=4):
            if (a*d-b*c-24)%p:
                continue
            k=pow(2,-1,p)
            u,w,x,y=(a-d)*k,(b+c)*k,(a+d)*k,(b-c)*k
            witness=sum((c+d*r-(a+b*r)*s)%p==0 for r,s in product(roots,repeat=2))
            by_sides=sum((w-r*u)%p==0 for r in roots)+sum((y-r*x)%p==0 for r in roots)
            assert witness==by_sides
            rows[witness]+=1
        assert sum(rows.values())==p*(p*p-1)
        assert sum(k*v for k,v in rows.items())==4*p*(p-1)

    K=1080
    a,b=-129599,155520
    p=a*a+b*b
    assert p==40982371201 and all(p%d for d in range(2,isqrt(p)+1))
    assert (a-1)%(24*K)==b%(24*K)==0
    I=(1,0,0,1)
    r=a*pow(b,-1,p)%p
    assert (r*r+1)%p==0
    def shear(x):
        return 1,0,K*(x*pow(K,-1,p)%p),1
    x=K*pow(K,-1,p)
    R=mm(mm((1,-x,0,1),(1,0,x,1)),(1,-x,0,1))
    G0=shear(7)
    W=mm(mm(mm(G0,R),(p,0,0,1)),adj(G0))
    assert det(W)==p and mod(W,K)==I
    W2=divide(mm(W,W),p)
    assert det(W2)==1 and mod(W2,K)==I

    def line(x,y):
        return y*pow(x,-1,p)%p if x%p else p
    def action(M,ell):
        a,b,c,d=M
        return line(b,d) if ell==p else line(a+b*ell,c+d*ell)
    assert action(W2,7)==7
    assert action(W,0)==7
    assert mod((W[0]+W[1]*7,W[2]+W[3]*7),p)==(0,0)
    anchors=[I]+[(m,j,0,24//m) for m in range(1,25) if 24%m==0 for j in range(24//m)]
    for u,w,x,y in ((3735,9136,612,9851),(494,9735,941,9702)):
        m=u*u+w*w
        assert x*x+y*y==m+24 and m%216 in (73,181)
        anchors.append((x+u,y+w,w-y,x-u))
    for A in anchors:
        lines={action(A,r),action(A,-r)}
        flips={}
        for sign in (-1,1):
            B=divide(mm(mm(A,(a,-sign*b,sign*b,a)),adj(A)),det(A))
            assert det(B)==p and mod(B,K)==I
            ell=action(A,sign*r)
            assert mod((B[0]+B[1]*ell,B[2]+B[3]*ell),p)==(0,0)
            image=action(A,-sign*r)
            assert action(B,image)==image
            g=mm(R if ell==p else shear(ell),adj(G0))
            gamma=divide(mm(mm(W,adj(g)),adj(B)),p)
            assert det(gamma)==1 and mod(gamma,K)==I
            assert action(adj(gamma),7)==image
            flips[ell]=image
        assert set(flips)==lines==set(flips.values()) and all(x!=y for x,y in flips.items())
    for x in (F(-1,3),F(0),F(2,7),F(4,5)):
        assert 4*(1-x)**2*F(1,2*(p+1))/(1-x*x)==F(2,p+1)*(1-x)/(1+x)
    print("2316: three split-field insertion fibers, ray prime",p,"and",len(anchors),
          "edge swaps with alternate stabilized line, oldspace scalar passed")


if __name__=="__main__":
    euler_and_ledger()
    coupled()
    ray()
