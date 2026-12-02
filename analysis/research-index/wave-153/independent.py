from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod


def literal():
    C,r=divmod(25**135-25**100+3**540-3**113+7986363,441*39929)
    assert not r and C%120==89
    c=2370
    N=C-c*c
    r=pow(2,(N-1)//4,N)
    assert (r*r+1)%N==0
    u,a=N,N-r
    while a*a>N:
        u,a=a,u%a
    a,b=sorted((a,isqrt(N-a*a)),reverse=True)
    assert a*a+b*b+c*c==C and a%2==1 and b%4==2
    return a,b,c,C


def gauss_extract(a,b,c,u,v):
    assert gcd(u,v)==1
    S=u*u+v*v
    L=a*u+b*v
    M=b*u-a*v
    T=isqrt(L*L+c*c*S)
    if T*T!=L*L+c*c*S:
        return None
    def norm(x):
        return x[0]*x[0]+x[1]*x[1]
    def mul(a,b):
        x,y=a
        z,w=b
        return x*z-y*w,x*w+y*z
    def quotient(a,b):
        u,v=mul(a,(b[0],-b[1]))
        d=norm(b)
        return F(u,d),F(v,d)
    g=((u,v),(T+L,0))
    while g[1]!=(0,0):
        q=tuple(round(x) for x in quotient(*g))
        x,y=mul(q,g[1])
        rem=(g[0][0]-x,g[0][1]-y)
        assert norm(rem)<norm(g[1])
        g=g[1],rem
    R=quotient((u,v),g[0])
    assert all(t.denominator==1 for t in R)
    d=F(T+L,S)
    assert d.denominator==norm(R) and d.denominator%2
    assert d.numerator*(T-L)==c*c*d.denominator
    z=quotient((T,M),mul(g[0],(R[0],-R[1])))
    assert all(t.denominator==1 for t in z) and norm(z)==a*a+b*b+c*c
    return d,tuple(map(int,z))


def directions(a,b,c,C):
    admissible=[k for k in range(1,c*c+1) if k%12==6 and c*c%k==0]
    assert len(admissible)==18 and all(468075%(k//6)==0 for k in admissible)
    out=gauss_extract(12,21,1,63,-16)
    assert out[0]==F(1,5) and sorted(map(abs,out[1]))==[15,19]
    n,even_s=0,0
    for x,y,w,u,v in product(range(-3,4),range(-3,4),range(1,4),range(-5,6),range(-5,6)):
        if gcd(u,v)!=1:
            continue
        if gauss_extract(x,y,w,u,v) is not None:
            n+=1
            even_s+=(u*u+v*v)%2==0
    assert n and even_s
    assert gauss_extract(a,b,c,-292057957668645845058795080141858590410212888460629099161548,
                         408749345434449214244378644782852221268069118721287149903331) is None
    sides=[gcd(-110-X,343-Y) for x,y in ((68,355),(355,68)) for X,Y in product((x,-x),(y,-y))]
    assert sorted(sides)==[1,2,2,2,3,5,5,6]
    print("1725: 18 k values, Gaussian control",out,"small discriminants",n,"of which even S",even_s)
    return admissible


def mixed_budget():
    old1,old2,short=F(15,98),F(135,368)+F(15,98),F(5,16)
    assert old1+old2+short==F(8885,9016)<1
    p=55903
    q=p*p
    assert all(p%d for d in range(2,isqrt(p)+1))
    powers=[pow(a,p-1,q) for a in (3,5)]
    assert all(x!=1 for x in powers)
    def order(a):
        x=1
        for e in range(1,p):
            x=x*a%p
            if x==1:
                return e
        raise AssertionError
    assert [order(a) for a in (9,25)]==[3*11**3,7*11**3]
    residues=[(71,216),(123,1331),(2,p)]
    P=prod(m for _,m in residues)
    n=sum(x*(P//m)*pow(P//m,-1,m) for x,m in residues)%P
    assert n==15929839367
    reads=[]
    for j in (0,6655):
        tags=set()
        for i in range(0,1815*11,1815):
            assert (n-pow(9,i,1331)-pow(25,j,1331))%1331 in range(121,1331,121)
            tags.add((pow(9,i,p)+pow(25,j,p))%p)
        reads.append((j%7,len(tags),n%p in tags))
    assert reads==[(0,11,True),(5,11,False)]
    print("1726: exact mixed budget",old1+old2+short,"artificial fibres",reads,"Wieferich powers",powers)


def baseline(a,b,c,C,ks):
    def f(a,b,k,u,v):
        return (k//2)*(u*u+v*v)-a*u-b*v-c*c//(2*k)

    P,A,B=53069182409,1030,230353
    assert P==A*A+B*B+c*c and all(P%d for d in range(2,isqrt(P)+1))
    pairs=[]
    for x in range(isqrt(P//2)+1):
        y=isqrt(P-x*x)
        if x*x+y*y==P:
            pairs.append((x,y))
    assert pairs==[(1072,230365)]
    recovered=[]
    for x,y in (pairs[0],pairs[0][::-1]):
        for X,Y in product((x,-x),(y,-y)):
            k=gcd(A-X,B-Y)
            if k in ks:
                recovered.append((k,(A-X)//k,(B-Y)//k))
    assert recovered==[(6,-7,-2)]

    N=5619929
    assert N%49==21
    scans=0
    for k,p in product(ks,(2,3,5,79)):
        def lower(A,B):
            return [(u,v) for u,v in product(range(p),repeat=2)
                    if (u or v) and f(A,B,k,u,v)%p==0]
        u0,u1=lower(a,b),lower(A,B)
        if p==2:
            expect=2
        elif k%p:
            expect=p-(1 if p%4==1 else -1)-1
        else:
            expect=p-(k%(p*p)!=0)
        assert len(u0)==len(u1)==expect
        for (AA,BB),pts in (((a,b),u0),((A,B),u1)):
            for u,w in pts:
                g,h=(k*u-AA)%p,(k*w-BB)%p
                assert g or h
                c0=(f(AA,BB,k,u,w)//p)%p
                lifted=set()
                for t in range(p):
                    if g:
                        du,dw=(-c0-h*t)*pow(g,-1,p)%p,t
                    else:
                        du,dw=t,(-c0-g*t)*pow(h,-1,p)%p
                    U,V=u+p*du,w+p*dw
                    assert f(AA,BB,k,U,V)%(p*p)==0
                    lifted.add((U,V))
                assert len(lifted)==p
        assert all(f(2,55,k,u,v)%49 for u,v in product(range(49),repeat=2))
        scans+=1
    assert scans==72
    print("1728: literal and prime control lift panels",scans,"unique global primitive chart",recovered,"common mod-49 veto")


if __name__=="__main__":
    a,b,c,C=literal()
    ks=directions(a,b,c,C)
    mixed_budget()
    baseline(a,b,c,C,ks)

