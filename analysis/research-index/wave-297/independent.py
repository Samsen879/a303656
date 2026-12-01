"""Independent exact controls for the four scoped Wave 297 claims."""
from ast import literal_eval
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from io import StringIO
from itertools import product
from math import gcd,isqrt,lcm,prod
from pathlib import Path
from runpy import run_path
import json,re

root=Path(__file__).resolve().parent

def div(n,m):
    a,b=divmod(n,m)
    assert not b
    return a

def d13():
    B,C=3**92378,3**22610
    A,S=(B-C)//2,(B+C)//2
    V=isqrt(2*B*B+25)
    assert B>25*C and 7*V<10*B
    assert (F(13,7)-F(1,25))/(1-F(1,25))==F(53,28)
    assert all(F(V-Y,X)<F(53,28) for X,Y in ((A,S),(S,A)))
    assert (F(7,2)+F(2,7))/2==F(53,28)
    assert S%13==9 and [pow(3,i,13) for i in range(3)]==[1,3,9] and pow(3,3,13)==1
    d=root/"sources/2419"
    assert sha256((d/"axes.json").read_bytes()).hexdigest()=="9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"
    with redirect_stdout(StringIO()):
        seeds=run_path(str(d/"compact_origin_certificate.py"))
    M=seeds["atoms"]
    N=[(int(n,16),e) for n,e in literal_eval((d/"compact_stock.txt").read_text())]
    assert len(M)==168 and len(N)==37
    assert prod(n**e for n,e in N)*C==S and prod(n**e for n,e in M)*C*16*13*73*956353*5301533==A
    row=json.loads((d/"axes.json").read_bytes())[1]
    a0=int(row["a_hex"],16)
    # Independent recursive divisor construction of ordinary Phi_j(3).
    @cache
    def cyclo(j):
        ds={i for i in range(1,isqrt(j)+1) if j%i==0}
        ds|={j//i for i in ds}
        return div(3**j-1,prod(cyclo(i) for i in ds-{j}))
    d0=row["q"]*3**21179*prod(cyclo(j) for j in row["J"])
    for tag,aa,bb,ap,bp,m,rows in (
        (4193723995,(94,141),(93,128,129),(2,),(6,14,18,24),21284,(73,29,53,956353)),
        (267103771,(64,106),(32,65,81),(4,29),(22,24),20534,(73,29,956353)),
    ):
        a=div(a0,prod(M[i][0] for i in bb))*prod(M[i][0] for i in aa)
        dd=div(d0,3**21179*prod(N[i][0] for i in bp))*3**m*prod(N[i][0] for i in ap)
        b,t=div(A,a),div(S,dd)
        assert a%3**22610==0 and a%3**22611 and dd%3**m==0 and dd%3**(m+1)
        lhs,rhs=b-13*a,t-13*dd
        x,y=div(3*lhs+2*rhs,26),div(3*rhs-2*lhs,26)
        U=div(169*(a*a+dd*dd)+b*b+t*t,26)
        assert U==B+2*(x*x+y*y) and B<U<=V and (U%64,U%3,U%2**32)==(27,2,tag)
        assert dd%13==-2*S*pow(3*b,-1,13)%13
        pp=((x,y),(x+3*a,y-2*a),(x+2*dd,y+3*dd),(x+3*a+2*dd,y-2*a+3*dd))
        norms=[2*(r*r+s*s) for r,s in pp]
        assert norms==[U-B,U-C,U+C,U+B]
        for i,j,L in ((0,3,B),(1,2,C)):
            r,s=pp[i];u,v=pp[j]
            assert 4*((r*u-s*v)**2+(r*v+s*u)**2)==U*U-L*L
        ex=(20748,45220,13260,184756,15708,20020,12540)
        exact=[]
        for k,p in enumerate((73,1181,29,5501,53,956353,5301533),1):
            v=[(U*U-pow(3,e,p*p))%(p*p) for e in ex]
            hits={j for j,x in enumerate(v,1) if x%p==0}
            zero={j for j,x in enumerate(v,1) if not x}
            if hits=={j for j in range(1,8) if (j&k).bit_count()%2} and not zero:
                exact.append(p)
            if p==53 and tag==267103771:
                assert hits=={1,3,4,6} and zero=={6}
                T=14291285621425582770
                so=pow(9,T,53**2)
                corrected=((169*dd*dd*(so-1)+t*t*(pow(so,-1,53**2)-1))*pow(26,-1,53**2)+U)%53**2
                assert all((corrected**2-pow(3,ex[j-1],53**2))%53**2 for j in hits)
                assert T>22610 and T%3==0
        assert tuple(exact)==rows
        assert all((U*U-pow(3,e,p))%p for p in (7,11,19,23,31,101399) for e in ex)
        print("independent axis comparison",tag,rows)

def h91():
    data=(root/"sources/protected_h91.py").read_text()
    E,S=map(int,re.findall(r"^[ES] = (\d+)$",data,re.M))
    g=gcd(E,S); B=S//g
    uv=[(8,54*(E%S)),(0,54*S)]
    sq=lambda r:r[0]**2+r[1]**2
    while True:
        uv.sort(key=sq)
        u,v=uv
        q=(F(u[0]*v[0]+u[1]*v[1],sq(u))+F(1,2))//1
        if not q: break
        uv[1]=tuple(y-q*x for x,y in zip(u,v))
    a,b=(div(x,m) for x,m in zip(u,(8,54)))
    if a<0: a,b=-a,-b
    s=657
    assert gcd(a,B)==gcd(a,b//g)==s
    assert gcd(s,B//s)==1 and gcd(div(a*E-b,S),s)==1
    A,C=div(a,s),div(b,s)
    assert 54*C+1<=7*A-2 and 223**16<2**125
    ds=(1,3,9,73,219,657)
    for l,lo,hi in zip(ds,(396,397,398,402,403,404),(397,398,399,403,404,405)):
        phi=sum(gcd(k,l)==1 for k in range(1,l+1))
        assert 2**lo<phi*(14*A-4) and phi*(F(125,8)*A+4)<2**hi
    def mul(x,y,m):
        a,b=x;c,d=y
        return (a*c+250*b*d)%m,(a*d+b*c)%m
    def power(x,k,m):
        t=(1,0)
        for bit in bin(k)[2:]:
            t=mul(t,t,m)
            if bit=="1":t=mul(t,x,m)
        return t
    def square(z):return 100*z**4+36*z*z+5
    gamma=(39480499,2496966)
    assert all(square(power(gamma,E,p)[1])%p for p in (3,11,73))
    p,d=189377,1503
    assert all(p%r for r in range(2,isqrt(p)+1))
    Ep=E+181*div(S,d);k=Ep//g
    assert gcd(Ep,S)==g and (Ep-E)%S
    assert square(power(gamma,E,p)[1])%p and square(power(gamma,Ep,p*p)[1])%(p*p)==85173*p
    c=pow(k,-1,B//s)+B//s
    x=power(gamma,2*c*Ep,p)
    y=power(gamma,2*g,p)
    assert power(y,d,p)==(1,0) and all(power(y,d//q,p)!=(1,0) for q in (3,167))
    w=mul(x,(y[0],-y[1]),p)
    assert power(w,9,p)==(1,0) and power(w,3,p)!=(1,0)
    assert power(mul(x,y,p),657,p)!=(1,0)
    print("independent raw norm bounds and direct order-9 comparison at p",p)

def collision():
    def energy(m,L=None):
        axes=[]
        for b in (9,5**18):
            seq=[];v=1%m
            while v not in seq:
                seq.append(v);v=v*b%m
            axes.append(seq[seq.index(v):])
        if L:
            axes=[[pow(b,n,m) for n in range(k)] for b,k in zip((9,5**18),L)]
        ctr=Counter((x+5**4*y)%m for x,y in product(*axes))
        return F(sum(c*c for c in ctr.values()),sum(ctr.values())**2)
    m=31*121
    assert energy(7*m)/energy(7)==F(1,275)
    assert energy(7*m,(25,2))/energy(7,(25,2))==F(45,418)
    assert max(F((M+4)//5,M) for M in (8,9))*F(1,2)==F(1,8)
    p,q=1048583,35831
    h=(q-1)//2
    assert gcd(p-1,q*h)==1
    squares={x*x%q for x in range(1,q)}
    ns=next(t for t in range(1,q) if t not in squares)
    assert [sum((t-x)%q in squares for x in squares) for t in (0,1,ns)]==[0,(h-1)//2,(h+1)//2]
    assert F(h*h+1,2*h**3)>F(1,h*h)
    X=F(2**81+1,2)
    assert (2*X)//1-X//1==2**80+1
    print("independent phase order chain, exact short prefixes and late-anchor square-class counts")

def completion():
    def counts(a,b,g,d,L,phase):
        q=a*a+b*b;n=24//g
        v=gcd(a,L);ans=Counter()
        ib=pow(b,-1,a)
        for c0 in range(L):
            M=n+b*c0
            if M%v: continue
            e1=(M//v*pow(a//v,-1,L//v))%(L//v)
            for e0 in range(e1,L,L//v):
                t=(div(a*e0-n-b*c0,L)*ib)%a
                c=c0+L*t
                e=div(n+b*c,a)
                assert (e-e0)%L==0
                if (c-g*b)%2 or (e-g*a)%2: continue
                m=div(g*g*q+c*c+e*e-48,4)
                if m%216==phase and m*(m+24)%d==0:
                    ans[(a*c+b*e)%(L*q)]+=1
        return ans
    for a,b,g,ph in ((31,-28,4,73),(33,-31,1,181)):
        q=a*a+b*b
        for d in (1,5):
            P=216*d;L=P*4
            left=counts(a,b,g,d,P,ph)
            right=counts(a,b,g,d,L,ph)
            assert right==Counter({r+j*P*q:c for r,c in left.items() for j in range(4)})
            for test in (1,2,3,4,5,6,7,8):
                # Relative four-term phases are roots of unity of order 4;
                # store real and imaginary parts exactly.
                z=[(1,0),(0,1),(-1,0),(0,-1)]
                assert tuple(sum(z[(j*test)%4][i] for j in range(4)) for i in (0,1))==(4*(test%4==0),0)
            print("independent triple-to-complete grid",ph,d,sum(left.values()),sum(right.values()),gcd(a,L))
    e=F(3,4)+3*F(29,2000)+F(1,50)-F(1,6)
    assert e==F(3881,6000)<F(2,3)-F(1,60)
    assert 1-F(29,2000)-F(1,50)>F(2,3)
    assert 1+2*F(29,2000)+F(1,50)-F(9,2)<e
    assert F(2,50)<F(1,6)
    print("exact pointwise power margins and endpoint restoration exponents")

if __name__=="__main__":
    d13()
    h91()
    collision()
    completion()
