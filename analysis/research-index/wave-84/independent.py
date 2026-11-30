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
    for n in range(1,1063):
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

def pell():
    R,M=frozen()
    beta=(39480499,250*2496966,2496966,39480499)
    assert beta[0]*beta[3]-beta[1]*beta[2]==1
    assert matpow(beta,2*R,12)[2]==0
    assert matpow(beta,2*M,12)==(1,0,0,1)
    q=4259**2
    assert matpow(beta,2*M,q)==(1,0,0,1)
    z=matpow(beta,2*R,q)[2]
    assert (2*(500*z**4+180*z*z)+73)%q==17108403==4259*4017
    witness=classes()
    rows=data("sources/pr-1374/verify.py","rows")
    assert sorted(witness)==[r[0] for r in rows] and len(witness)==16
    print("admissible factor pairs",sorted(witness.items()))
    print("frozen CRT digits and e73",len(str(R)),len(str(M)),17108403)
    empty=[]
    for D,a,b,seed,ps in rows:
        assert a>1 and b>0 and a*a-D*b*b==1
        # h^2 = 11 + DK^2, h^2 <= 11(a+1)/2 in the reduced interval.
        cap=isqrt(11*(a+1)//2)
        got=[]
        for k in range(1,isqrt((cap*cap-11)//D)+1):
            h=isqrt(11+D*k*k)
            if h*h==11+D*k*k:
                got.append((h,k))
        assert got==([seed] if seed else [])
        if not seed:
            empty.append(D)
            continue
        permits=[]
        for p in ps:
            assert factor(p)==[(p,1)] and gcd(10,p)==1
            assert matpow(beta,4*M,p)==(1,0,0,1)
            X=((matpow(beta,4*R,p)[0]-1)*pow(10,-1,p)+9)%p
            squares={j*j%p for j in range(p)}
            h0,k0=(j%p for j in seed)
            h,k=h0,k0
            hits=[]
            for j in range(p*p):
                if (X*X-4*D*k*k)%p in squares:
                    hits.append(j)
                h,k=(a*h+D*b*k)%p,(b*h+a*k)%p
                if (h,k)==(h0,k0):
                    break
            else:
                raise AssertionError("orbit did not close")
            permits.append((j+1,hits))
            print("orbit",D,p,X,j+1,hits)
        if len(permits)==1:
            assert not permits[0][1]
        else:
            (n,L),(m,P)=permits
            g=gcd(n,m)
            L={j%g for j in L}
            P={j%g for j in P}
            assert not L&P
            print("CRT clash",D,g,sorted(L),sorted(P))
    assert empty==[254,1406,1934]
    print("no reduced seed",empty)

def anchor():
    # The two-row difference is a degree-six polynomial identity.
    for x,u,y,z,w in product(range(-3,4),repeat=5):
        g,s=x-u,y-z
        real=g*z*(x+u)+2*z*z*s
        imag=4*g*w*w
        aligned=real+2*z*s*s
        assert aligned**2+imag**2-(real**2+imag**2)==(2*z*s)**2*(x*x+y*y-u*u-z*z)
    x,u,v,y,z,w=9,1,3,25,5,5
    g,s=x-u,y-z
    denominator=2*z*s
    coords=(((g*z*(x+u)+2*z*z*s)//denominator,4*g*w*w//denominator),
            ((g*z*(x+u)+2*z*z*s+2*z*s*s)//denominator,4*g*w*w//denominator))
    assert coords==((7,4),(27,4))
    assert [h+a*a+b*b for h,(a,b) in zip((706,26),coords)]==[771,771]
    assert factor(771-(v*v+w*w))==[(11,1),(67,1)]
    print("degree-six aligned pair grid",7**5,"target",771,coords,"third",737)
    # Determinant inequality on a rational grid, both endpoints covered.
    from fractions import Fraction as F
    for a,g,r in product((F(j,4) for j in range(-4,5)),(F(j,4) for j in range(-4,5)),(F(1,8),F(1,2),F(1),F(2),F(8))):
        det=-r+(r-1)*(a*a-r*g*g)
        assert det<=(-1 if r>=1 else -r*r)<0
    print("determinant sign controls",405)

if __name__=="__main__":
    pell()
    anchor()
