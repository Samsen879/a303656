import ast
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def data(path,key):
    tree=ast.parse((ROOT/path).read_text())
    expr=next(n.value for n in tree.body if isinstance(n,ast.Assign) and
              any(isinstance(t,ast.Name) and t.id==key for t in n.targets))
    if isinstance(expr,ast.Call):
        return int(ast.literal_eval(expr.args[0]))
    return ast.literal_eval(expr)

def factor(n):
    out=[]
    r=2
    while r*r<=n:
        e=0
        while n%r==0:
            n//=r
            e+=1
        if e:
            out.append((r,e))
        r+=1 if r==2 else 2
    if n>1:
        out.append((n,1))
    return out

def frozen():
    rows=data("sources/pr-213/verify_nine.py","ROWS")
    congruences=[(0,25034856)]+[(r,n) for _,_,_,r,n in rows]
    M=lcm(*(n for _,n in congruences))
    prime_powers={}
    for r,n in congruences:
        for p,e in factor(n):
            pe=p**e
            old,old_r=prime_powers.get(p,(1,0))
            assert (r-old_r)%min(old,pe)==0
            if pe>old:
                prime_powers[p]=(pe,r%pe)
    R=sum(r*(M//n)*pow(M//n,-1,n) for n,r in prime_powers.values())%M
    assert all(R%n==r for r,n in congruences)
    return R,M

def matmul(a,b,m):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%m
                 for i in range(2) for j in range(2))

def matpow(v,j,m):
    a=(1,0,0,1)
    for bit in bin(j)[2:]:
        a=matmul(a,a,m)
        if bit=="1":
            a=matmul(a,v,m)
    return a

from fractions import Fraction as F

def vdot(a,b):
    return sum(x*y for x,y in zip(a,b))

def reflection(v,n):
    m=F(2*vdot(v,n),vdot(n,n))
    return tuple(F(x)-m*y for x,y in zip(v,n))

def gauss_div(a,b):
    N=vdot(b,b)
    x=F(vdot(a,b),N)
    y=F(a[1]*b[0]-a[0]*b[1],N)
    q,r=round(x),round(y)
    return (q,r),(a[0]-q*b[0]+r*b[1],a[1]-r*b[0]-q*b[1])

def recover_rational(x,y,W):
    d=lcm(x.denominator,y.denominator)
    x,y=int(d*x),int(d*y)
    g=gcd(x,y,d)
    x,y,d=x//g,y//g,d//g
    assert x*x+y*y==W*d*d and gcd(x,y,d)==1
    a,b=(x,y),(d*d,0)
    while b!=(0,0):
        a,b=b,gauss_div(a,b)[1]
    assert vdot(a,a)==d*d
    q,rem=gauss_div((x,y),a)
    assert rem==(0,0) and vdot(q,q)==W
    return q,d,a

def plane():
    total=0
    for Z in range(33):
        v=(10*Z*Z+1,4*Z,2)
        W=vdot(v,v)
        T=500*Z**4+180*Z*Z+25
        assert T==5*W
        def witness(m):
            return next(((a,isqrt(m-a*a)) for a in range(isqrt(m)+1)
                         if isqrt(m-a*a)**2==m-a*a),None)
        w,t=witness(W),witness(T)
        assert (w is None)==(t is None)
        if not w:
            continue
        n=tuple(a-b for a,b in zip(v,(*w,0)))
        normal=reflection((0,0,1),n)
        d=lcm(*(x.denominator for x in normal))
        u=tuple(int(d*x) for x in normal)
        b=u[0]//2
        a=u[1]+5*Z*b
        assert u==(2*b,a-5*Z*b,-2*Z*a-b) and gcd(a,b)>0
        g=gcd(a,b)
        assert d%g==0
        u=tuple(x//g for x in u)
        H=d//g
        x,y,j=reflection(v,(u[0],u[1],u[2]-H))
        assert j==0
        q,_,_=recover_rational(x,y,W)
        assert vdot((2*q[0]-q[1],q[0]+2*q[1]),(2*q[0]-q[1],q[0]+2*q[1]))==T
        total+=1
    Z,a,b,H=4,6,1,51
    x,y,k=reflection((161,16,2),(2*b,a-5*Z*b,-2*Z*a-b-H))
    assert k==0
    q,d,G=recover_rational(x,y,100*Z**4+36*Z*Z+5)
    assert d==25 and vdot(G,G)==625
    out=(2*q[0]-q[1],q[0]+2*q[1])
    assert sorted(map(abs,out))==[99,348]
    assert 1+250*Z*Z==4001 and isqrt(4001)**2!=4001
    assert (500*24**4+180*24**2+25)%121==33
    print("integer norm round trips",total,"out of",33,"Z=4 denominator",d,"Gaussian associate",G,"coordinates",out)

def freeze():
    R,M=frozen()
    path="sources/pr-1400/verify.py"
    assert (R,M)==(data(path,"R"),data(path,"M"))
    beta=(39480499,250*2496966,2496966,39480499)
    assert matpow(beta,M,20)==(1,0,0,1)
    assert matpow(beta,2*R,20)[2]%4==0 and matpow(beta,2*R,20)[2]%5==3
    q=4259**2
    assert matpow(beta,M,q)==(1,0,0,1)
    z=matpow(beta,2*R,q)[2]
    assert (2*(500*z**4+180*z*z)+73)%q==17108403
    print("frozen 4,5 and e73 PASS",z,17108403)

def arithmetic():
    unit=2000
    C=(12+10,13+11)
    R=(120+890,122+892)
    assert C==(22,24) and R==(1010,1014)
    modmax=C[1]+466
    assert modmax==490<493==(unit-R[1])//2
    assert F(233,115)>2 and F(989,1000)<9*F(115,1000)
    assert 2*10<=C[1]<3*10 and R[1]<2*890
    for ell in (5,11,13,19):
        for C,R,h in product(range(ell),repeat=3):
            if gcd(C,R)!=1 and not (C and R):
                continue
            if (not C or not R) and (not h or not (C or R)):
                continue
            u,v=next((u,v) for u,v in product(range(ell),repeat=2) if (R*v-C*u-h)%ell==0)
            good=[j for j in range(ell) if (v+C*j)%ell]
            hits=sum((u+R*j)%ell==0 for j in good)
            expected=F() if not R*h%ell else F(1,ell) if not C else F(1,ell-1)
            assert F(hits,len(good))==expected
    print("BV exponent gap",F(3,2000),"linear sieve ratio",F(233,115),"all local root cases PASS")

def semiprime():
    X=2**67
    A,q,S,D,r1=557,1087,460781,121,727
    C,R=A*q,S*D*r1
    s,t=3206,62174
    h=(s-t)//9
    n0=443
    pstar=((n0-s)//9)*pow(C,-1,168)%168
    base=pow(R,-1,168*C)*(h+C*pstar)%(168*C)
    r2=712021111
    assert (r2-base)%(168*C)==0
    p=(R*r2-h)//C
    assert p==47667510977311 and R*r2-C*p==h
    assert factor(p)==[(152111,1),(313373201,1)] and factor(r2)==[(r2,1)]
    n=s+9*C*p
    assert X<n<=2*X and n%1512==443
    assert all(a**200>X**23 and a*a<X for a,_ in factor(p))
    print("literal relaxed anti-absorption",n,r2,p,"D",D)

if __name__=="__main__":
    plane()
    freeze()
    arithmetic()
    semiprime()
