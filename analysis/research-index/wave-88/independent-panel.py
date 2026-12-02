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

from hashlib import sha256

def sieve(N):
    # Linear sieve for the candidate primes and small factors.
    least=[0]*(N+1)
    primes=[]
    for n in range(2,N+1):
        if not least[n]:
            least[n]=n
            primes.append(n)
        for p in primes:
            if p>least[n] or n*p>N:
                break
            least[n*p]=p
    return primes,least

def verify_panel():
    R,M=frozen()
    path="sources/pr-1387/verify.py"
    assert (R,M)==(data(path,"R"),data(path,"M"))
    beta=(39480499,250*2496966,2496966,39480499)
    identity=(1,0,0,1)
    primes,least=sieve(500000)
    from math import prod
    def local(p):
        a=matpow(beta,4,p)
        order=p+1 if pow(250,(p-1)//2,p)==p-1 else p-1
        n=order
        fs=[]
        while n>1:
            ell=least[n] if n<len(least) else factor(n)[0][0]
            fs.append(ell)
            while n%ell==0:
                n//=ell
        for ell in fs:
            while order%ell==0 and matpow(a,order//ell,p)==identity:
                order//=ell
        assert order%2 and matpow(a,order,p)==identity
        def addresses(k0,L):
            a0=matpow(a,(R+M*k0)%order,p)
            step=matpow(a,(M*L)%order,p)
            j=0
            hit=[]
            v=a0
            while True:
                if v[0]==-89%p:
                    hit.append(j)
                v=matmul(v,step,p)
                j+=1
                if v==a0:
                    break
            assert j==order//gcd(order,M*L)
            return j,hit
        T=prod(ell**e for ell,e in factor(order) if valuation(R,ell)>=valuation(M,ell))
        H=order//T//gcd(order//T,R)
        k0,L=crt_zero(T,R,M)
        c=(55*pow(250,-1,p))%p
        b=(12*pow(c,(p+1)//4,p))%p
        target=(-89%p,250*b%p,b,-89%p)
        assert (target[0]**2-250*b*b)%p==1
        target_order=next((j for j in divisor_list(p+1 if pow(250,(p-1)//2,p)==p-1 else p-1) if matpow(target,j,p)==identity))
        return order,T,H,target_order,addresses,k0,L
    Q=1
    accepted=[]
    candidates=steps=0
    for p in primes:
        if p<19 or p%8!=3 or pow(-11,(p-1)//2,p)!=1:
            continue
        candidates+=1
        order,T,H,target_order,addresses,k0,L=local(p)
        Q=lcm(Q,T)
        if p in (1307,1523,10267):
            table={1307:(653,653,[332,437]),1523:(761,761,[178,277]),10267:(1711,59,[49])}
            assert (order,*addresses(0,1))==table[p]
            print("special",p,order,addresses(0,1),H,target_order)
        if H==target_order:
            period,hits=addresses(k0,L)
            assert not hits
            steps+=period
            accepted.append(p)
    k0,L=crt_zero(Q,R,M)
    digest=sha256(f"{k0:x}:{L:x}".encode()).hexdigest()
    assert (candidates,len(accepted),steps,L.bit_length())==(5180,70,314,27178)
    assert digest=="3c5a8ce4af87b17251fb61dd093a9730197b7dd9a3fbc29859bcbf34f396575d"
    assert crt_zero(653*761*59,R,M)==(21870987,29319047)
    assert matpow(beta,R,11)==matpow(beta,M,11)==identity
    q=4259**2
    assert matpow(beta,M,q)==identity
    z=matpow(beta,2*R,q)[2]
    assert (2*(500*z**4+180*z*z)+73)%q==17108403
    print("panel",candidates,len(accepted),steps,L.bit_length(),digest)
    print("equal-order primes",accepted)

def valuation(n,p):
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k

def divisor_list(n):
    ds=[1]
    for p,e in factor(n):
        ds=[d*p**k for d in ds for k in range(e+1)]
    return sorted(ds)

def crt_zero(Q,R,M):
    d=gcd(M,Q)
    assert R%d==0
    L=Q//d
    k0=(-R//d*pow(M//d,-1,L))%L
    assert (R+M*k0)%Q==0
    return k0,L

if __name__=="__main__":
    verify_panel()
