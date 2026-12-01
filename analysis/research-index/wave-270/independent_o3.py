"""Independent rational-coordinate checks for O3's immutable literal inputs."""
from ast import Assign, Constant, Name, parse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path

HERE=Path(__file__).resolve().parent
D=4881
C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0 and C.bit_length()==832
ONE,I,J,K=((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1))


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(s,v):
    return tuple(s*x for x in v)


def star(x):
    return (x[0],)+scale(-1,x[1:])


def gauss(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u


def gstar(x):
    return x[0],-x[1]


def mul(a,b,sign=1):
    X,Y=a[:2],a[2:]
    U,V=b[:2],b[2:]
    return add(gauss(X,U),scale(sign*D,gauss(Y,gstar(V))))+add(gauss(X,V),gauss(Y,gstar(U)))


def norm(x,sign=1):
    result=mul(x,star(x),sign)
    assert result[1:]==(0,0,0)
    return result[0]


def trace(x):
    return 2*x[0]


def convert(v,sign=1):
    a,b,c,d=v
    if sign==1:
        return a-c,b-d,2*c,2*d
    return a-d,b-d,c-d,2*d


def from_plus(v):
    a,b,c,d=map(F,v)
    return a+c/2,b+d/2,c/2,d/2


def den(v):
    return lcm(*(F(t).denominator for t in convert(v)))


def determinant(rows):
    a=[list(map(F,row)) for row in rows]
    ans=1
    for i in range(len(a)):
        pivot=next((j for j in range(i,len(a)) if a[j][i]),None)
        if pivot is None:
            return 0
        if i!=pivot:
            a[i],a[pivot]=a[pivot],a[i]
            ans=-ans
        p=a[i][i]
        ans*=p
        for j in range(i+1,len(a)):
            q=a[j][i]/p
            a[j][i:]=[x-q*y for x,y in zip(a[j][i:],a[i][i:])]
    return ans


def g_gcd(a,b):
    while b!=(0,0):
        q0,q1=gauss(a,gstar(b))
        n=sum(x*x for x in b)
        a,b=b,add(a,scale(-1,gauss(b,(round(F(q0,n)),round(F(q1,n))))))
    return a


def principal(x):
    return [convert(mul(from_plus(v),x)) for v in (ONE,I,J,K)]


def inside(v,columns):
    orig=determinant(columns)
    assert orig!=0
    for i in range(4):
        alternate=columns[:i]+[v]+columns[i+1:]
        if (determinant(alternate)/orig).denominator!=1:
            return False
    return True


def ideal_decode(N,cols):
    if gcd(N,2*D)!=1 or abs(determinant(cols))!=N*N:
        return False
    for v in map(from_plus,cols):
        if not all(inside(convert(w),cols) for w in
                   (mul(I,v),mul(from_plus(J),v),mul(v,I))):
            return False
    g=(0,0)
    for v in map(from_plus,cols):
        g=g_gcd(g,(2*v[0],2*v[1]))
    assert sum(x*x for x in g)==N
    return g


def literal():
    src=parse((HERE/"sources/2275/A303656_O3_core_verify.py").read_bytes())
    constants={}
    for row in src.body:
        if isinstance(row,Assign) and len(row.targets)==1 and isinstance(row.targets[0],Name) and isinstance(row.value,Constant):
            constants[row.targets[0].id]=row.value.value
    a,b,x,y,P=(constants[k] for k in ("a","b","x","y","P"))
    beta=(a,b,4,4)
    beta_minus=(x,y,746,0)
    assert sha256(str(C).encode()).hexdigest()=="1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
    assert norm(beta)==norm(beta_minus,-1)==C
    assert norm((a,b,0,0))-C==156192
    assert C-norm((x,y,0,0))==2716354596
    assert gcd(C,2*D*32*746)==gcd(C,2*a)==1
    assert isqrt(C)**2<C and pow(2,C-1,C)!=1
    assert isqrt(C+32*D)-isqrt(32*(D+4))-1>2**415
    assert (b-1)**2<b*b-32*D<b*b

    Rplus=tuple(map(from_plus,(ONE,I,J,K)))
    Rminus=(ONE,I,J,(F(1,2),)*4)
    for sign,basis,want in ((1,Rplus,-D*D),(-1,Rminus,-(2*D)**2)):
        gram=[]
        for v in basis:
            row=[]
            for w in basis:
                t=mul(v,w,sign)
                assert all(F(q).denominator==1 for q in convert(t,sign))
                row.append(trace(t))
            gram.append(row)
        assert determinant(gram)==want

    assert ideal_decode(41,principal((5,4,0,0))) and ideal_decode(245,principal((7,14,0,0)))
    assert not ideal_decode(133,principal(from_plus((8,105,3,0))))
    cols=principal(beta)
    assert abs(determinant(cols))==C*C and not ideal_decode(C,cols)
    colsi=[convert(mul(from_plus(v),I)) for v in cols]
    assert not ideal_decode(C,colsi)
    print("Literal inputs: both signed norm-C anchors, two order discriminants, positive/imprimitive and rejected ideals")

    for N,src,u,v,out in (
        (65,(5,35,0,1),(-618,101,11,14),(-4159,1752,108,69),(1,8,0,0)),
        (245,(11,140,4,0),(141578,97641,0,-4884),
         scale(F(1,7),(-3357872,-3983659,-103432,-110440)),(7,14,0,0))):
        src,u,v,out=map(from_plus,(src,u,v,out))
        assert norm(src)==norm(out)==N and norm(u)==norm(v)==1
        assert mul(mul(u,src),v)==out
        one=scale(F(1,N),mul(star(src),out))
        assert norm(one)==1 and mul(src,one)==out and den(one)==N//gcd(*map(int,out))
        assert (den(u),den(v),den(one))==((1,1,65) if N==65 else (1,7,35))
    p=7
    for m in range(1,8):
        for e in range(m+1):
            L=(F(p)**e,F(p)**(-e))
            R=(F(p)**(m-e),F(p)**(e-m))
            assert L[0]*L[1]==R[0]*R[1]==1
            assert L[0]*R[0]==p**m and L[1]*p**(2*m)*R[1]==p**m
    assert gcd(245,70)==35 and gcd(35,245//35)==7
    print("One-sided/two-sided denominators: N=65 gives 65/1, N=245 gives 35/7; all local budget splits checked")

    def matmul(X,Y):
        return tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2))%C for j in range(2)) for i in range(2))
    u=(a+b)*pow(8,-1,C)%C
    v=(b-a)*pow(8,-1,C)%C
    JM=((u,v),(v,-u))
    IM=((0,-1),(1,0))
    KM=matmul(IM,JM)
    assert (u*u+v*v-D)%C==0
    OM=((1,0),(0,1))
    def matrix(x):
        return tuple(tuple(sum(t*mat[i][j] for t,mat in zip(x,(OM,IM,JM,KM)))%C for j in range(2)) for i in range(2))
    assert matrix(beta)==((2*a%C,0),(2*b%C,0))
    z=pow(2*a,-1,C)
    for tau in (0,1,7,133,C-1):
        U=(((tau*z+2*b)%C,-2*a%C),(z,0))
        assert (U[0][0]*U[1][1]-U[0][1]*U[1][0])%C==1
        m=matmul(U,matrix(beta))
        assert (m[0][0]+m[1][1])%C==tau
    for p in (3,1627):
        assert all(p%d for d in range(2,isqrt(p)+1))
        assert pow(C%p,(p-1)//2,p)==p-1
    print("Literal trace normal form checked modulo C, with no inferred integral norm-one lift")
    return P


def inherited_chain(P):
    p99,p34,p46=426470542843260637225950707197,10027833173,37227880075679
    small={2,7,17029,21031,547,659,3301,15643,3,37,41,1627,67362697}
    assert all(n>1 and all(n%d for d in range(2,isqrt(n)+1)) for n in small)
    for N,fs in ((p34,(2,2,7,17029,21031)),(p46,(2,547,659,3301,15643)),
                 (p99,(p34,p46)),(P,(p99,))):
        s=prod(fs)
        assert set(fs)<=small and s*s>N and (N-1)%s==0
        assert any(pow(j,N-1,N)==1 and all(gcd(pow(j,(N-1)//q,N)-1,N)==1 for q in set(fs)) for j in range(2,25))
        small.add(N)
    r,rem=divmod(25000**2*(3**113-7986363)+8*5**70+1,9)
    s=37*41*67362697*P
    ga,gb=-56962480503192132809140520580,91900520975963674722294420113
    assert rem==0 and r==D*s and ga*ga+gb*gb==s and gcd(ga,gb)==1 and s//P<P
    T=39929*C
    A=25000*3**270
    V=25000*5**135-12500*5**65-1
    assert A*A+V*V-9*r==25000**2*441*T
    q=(F(A,6),F(V,6),F(ga,2),F(gb,2))
    assert den(q)==1 and norm(q)==87500**2*T
    factors=((5**10,(-28940,35885,163,1320)),(16,(156,353,-2,11)),
             (49,(419,-452,8,-16)),(39929,(-8306,-2601,174,-176)))
    for m,coeff in factors:
        factor=from_plus(coeff)
        assert norm(factor)==m
        new=scale(F(1,m),mul(q,star(factor)))
        assert den(new)==1 and mul(new,factor)==q and m*norm(new)==norm(q)
        q=new
    assert norm(q)==C
    units=(("L",(65,81,3,0)),("R",(203,-836,-16,-19)),("R",(1076,-1395,-50,0)),
           ("R",(203,-855,-16,19)),("R",(110,577,9,-14)))
    for side,coeff in units:
        u=from_plus(coeff)
        assert norm(u)==1
        q=mul(u,q) if side=="L" else mul(q,u)
        assert den(q)==1 and norm(q)==C
    assert max(abs(int(t)).bit_length() for t in convert(q))==419
    print("157-bit Pocklington support, exact compression norm and four-factor/five-unit third anchor verified")


if __name__=="__main__":
    inherited_chain(literal())
