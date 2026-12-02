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
    for key,value in (("R",R),("M",M)):
        assert data("sources/pr-1374/verify.py",key)==value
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

def char(a,p):
    a%=p
    squares={u*u%p for u in range(1,p)}
    return 0 if not a else 1 if a in squares else -1

def classes():
    witness={}
    for n in range(1,2156):
        fs=factor(n)
        if n%3!=1 or any(e!=1 or p in (2,3,11) or char(11,p)!=1 for p,e in fs):
            continue
        for a in range(1,n+1,4):
            if n%a:
                continue
            b=n//a
            if b%8==7 and gcd(a,b)==1 and char(a,11)==1 and char(b,11)==-1:
                witness.setdefault(2*n,[]).append((a,b))
    return witness

def period(D):
    a0=isqrt(D)
    assert a0*a0<D
    m,d,a=0,1,a0
    digits=[]
    while True:
        m,d=d*a-m,d
        assert (D-m*m)%d==0
        d=(D-m*m)//d
        a=(a0+m)//d
        digits.append(a)
        if (m,d)==(a0,1):
            return a0,digits

def convergent(digits):
    h,k=1,0
    for a in reversed(digits):
        h,k=a*h+k,h
    return h,k

def check_pell():
    R,M=frozen()
    path="sources/pr-1376/verify.py"
    assert (R,M)==(data(path,"R"),data(path,"M"))
    beta=(39480499,250*2496966,2496966,39480499)
    one=(1,0,0,1)
    assert matpow(beta,R,132)==matpow(beta,M,132)==one
    p2=4259**2
    assert matpow(beta,M,p2)==one
    y,_,w,_=matpow(beta,R,p2)
    z=2*y*w%p2
    residue=(2*(500*z**4+180*z*z)+73)%p2
    assert residue==17108403==4259*4017
    assert z==matpow(beta,2*R,p2)[2]
    classes_seen=classes()
    before=sorted(d for d in classes_seen if d<2126)
    cert=data(path,"cert")
    assert before==data(path,"old") and len(before)==16
    assert sorted(classes_seen)==before+list(cert)+[4310]
    counts={"single":0,"joint":0,"no_seed":0}
    for D,(seed,ps) in cert.items():
        a0,digits=period(D)
        step=len(digits)*(2 if len(digits)%2 else 1)
        a,b=convergent([a0]+[digits[i%len(digits)] for i in range(step-1)])
        assert a*a-D*b*b==1
        cap=isqrt(11*(a-1)//(2*D))
        small=[]
        for j in range(200):
            h,k=convergent([a0]+[digits[i%len(digits)] for i in range(j)])
            if k>cap:
                break
            if h*h-D*k*k==11:
                small.append((h,k))
        else:
            raise AssertionError("missing denominator exit")
        assert small==([seed] if seed else [])
        if D in (2126,3326):
            assert (cap,j)=={2126:(85819709,18),3326:(49717745720813,32)}[D]
        print("seed bound",D,len(digits),cap,j,small)
        if not ps:
            assert not small
            counts["no_seed"]+=1
            continue
        units=[]
        for p in ps:
            assert factor(p)==[(p,1)] and matpow(beta,4*M,p)==one
            X=((matpow(beta,4*R,p)[0]-1)*pow(10,-1,p)+9)%p
            v0=tuple(x%p for x in seed)
            s=v0
            allowed=[]
            squares={x*x%p for x in range(p)}
            for j in range(p*p):
                h,k=s
                if (X*X-4*D*k*k)%p in squares:
                    allowed.append(j)
                s=((a*h+D*b*k)%p,(b*h+a*k)%p)
                if s==v0:
                    break
            else:
                raise AssertionError("orbit too long")
            units.append((j+1,allowed))
            print("literal orbit",D,p,X,j+1,allowed)
        if len(units)==1:
            counts["single"]+=1
            assert units[0][1]==[]
        else:
            counts["joint"]+=1
            (n,Q),(m,P)=units
            g=gcd(n,m)
            Q,P={r%g for r in Q},{r%g for r in P}
            assert not Q&P and (D,g,Q,P)==(2390,6,{1,2,4,5},{0,3})
            print("joint clash",D,g,sorted(Q),sorted(P))
    assert counts=={"single":17,"joint":1,"no_seed":1}
    print("certified old/new/next",len(before),len(cert),4310,counts,"e73",residue)

def norm(r):
    return sum(x*x for x in r)

def rows(x,u,v,y,z,w):
    s=y+5*z
    g=x*x-u*u+24*z*z
    common=(g*z-10*z*z*s,g*w+s*(u*u-v*v-2*w*w-10*z*w)+2*w*s*s)
    a,b=common
    return ((a,b),(a+2*z*s*s,b),(a+2*z*s*s-2*z*s*w,b+2*z*z*s)),2*z*s

def cubic():
    for x,u,v,y,z,w in product(range(-3,4),repeat=6):
        fs,d=rows(x,u,v,y,z,w)
        H,h1,h2=x*x+y*y,u*u+z*z,v*v+w*w
        assert [norm(f)-norm(fs[0]) for f in fs[1:]]==[d*d*(H-h1),d*d*(H-h2)]
    fs,d=rows(1,1,1,25,5,1)
    assert all(a%d==b%d==0 for a,b in fs)
    coords=[(a//d,b//d) for a,b in fs]
    assert coords==[(-19,6),(31,6),(30,11)]
    assert [h+norm(r) for h,r in zip((626,26,2),coords)]==[1023]*3
    E,U,W=20186395111860173428050,696150,156026934144900
    K=E-U*(127*103*131*151+1)//2
    Z=U//2
    assert E//2>Z+1 and (U+W)//2>Z+4
    assert (pow(3,E,3125)-pow(3,K+U,3125))%3125==5**4
    assert (pow(3,K+U,5)-pow(3,K,5))%5==3
    assert 5**2<3**3 and K-3*(E+U)//4>100000
    assert (2*(Z+1)-2*(2*Z+1))==-696150
    print("polynomial grid",7**6,"small target",1023,coords,"native valuation",-2*Z)

if __name__=="__main__":
    check_pell()
    cubic()
