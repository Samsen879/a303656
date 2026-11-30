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

def verify_pell():
    R,M=frozen()
    path="sources/pr-1382/verify.py"
    assert (R,M)==(data(path,"R"),data(path,"M"))
    beta=(39480499,250*2496966,2496966,39480499)
    one=(1,0,0,1)
    p,L=1523,761
    assert factor(p)==[(p,1)] and factor(L)==[(L,1)] and p%8==3
    step=matpow(beta,2*M,p)
    assert step!=one and matpow(step,L,p)==one
    state=matpow(beta,2*R,p)
    hits=[]
    for k in range(L):
        if (50*state[2]**2+9)%p==0:
            hits.append((k,state[2]))
        state=matmul(state,step,p)
    assert state==matpow(beta,2*R,p) and [k for k,_ in hits]==[178,277]
    mod=lcm(24,11,p)
    assert mod==402072 and gcd(439,mod)==1
    assert (439%24,439%11)==(7,10) and char(-2*439,p)==-1
    for q in (439,402511):
        assert factor(q)==[(q,1)] and q%mod==439 and char(11,q)==1
    print("native period step",step,"exact roots",hits,"non-square class",(-2*439)%p)
    D=4310
    a0,digits=period(D)
    step=len(digits)*(2 if len(digits)%2 else 1)
    a,b=convergent([a0]+[digits[i%len(digits)] for i in range(step-1)])
    assert (a,b)==(447591232079,6817779252) and a*a-D*b*b==1
    cap=isqrt(11*(a-1)//(2*D))
    got=[]
    for j in range(100):
        h,k=convergent([a0]+[digits[i%len(digits)] for i in range(j)])
        if k>cap:
            break
        if h*h-D*k*k==11:
            got.append((h,k))
    assert (cap,j,got)==(23899,12,[(5449,83)])
    permits=[]
    for p in (7,17):
        assert matpow(beta,4*M,p)==one
        z=matpow(beta,2*R,p)[2]
        X=(50*z*z+9)%p
        assert X==((matpow(beta,4*R,p)[0]-1)*pow(10,-1,p)+9)%p
        v0=(5449%p,83%p)
        h,k=v0
        good=[]
        squares={j*j%p for j in range(p)}
        for j in range(p*p):
            if (X*X-4*D*k*k)%p in squares:
                good.append(j)
            h,k=(a*h+D*b*k)%p,(b*h+a*k)%p
            if (h,k)==v0:
                break
        permits.append((X,j+1,good))
    assert permits==[(2,8,[1,5]),(9,16,[2,3,6,7,10,11,14,15])]
    g=gcd(permits[0][1],permits[1][1])
    assert not {i%g for i in permits[0][2]}&{i%g for i in permits[1][2]}
    q=4259**2
    assert matpow(beta,M,q)==one
    Z=matpow(beta,2*R,q)[2]
    assert (2*(500*Z**4+180*Z*Z)+73)%q==17108403
    print("4310 bound and complete clash",cap,got,permits,"e73",17108403)

if __name__=="__main__":
    verify_pell()
