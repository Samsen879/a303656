"""Un-squared Pell U-elimination, Cipolla and discrete-log matrix audit."""
import ast
from hashlib import sha256
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path

ROOT=Path(__file__).resolve().parent
tree=ast.parse((ROOT/"sources/1854/wider-check.py").read_text())
constants={}
for node in tree.body:
    if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
        name=node.targets[0].id
        if name in {"E","S","BASE"}:
            constants[name]=ast.literal_eval(node.value)
        if name=="MASK":
            constants[name]=int(ast.literal_eval(node.value.args[0]),16)
E,S,BASE,MASK=(constants[x] for x in ("E","S","BASE","MASK"))
PANEL=811493
IDENTITY=(1,0)

def mul(s,t,p):
    a,b=s
    c,d=t
    return (a*c+250*b*d)%p,(a*d+b*c)%p

def inverse(s,p):
    return s[0],-s[1]%p

def power(s,n,p):
    g=IDENTITY
    for digit in bin(n)[2:]:
        g=mul(g,g,p)
        if digit=="1":
            g=mul(g,s,p)
    return g

def leg(n,p):
    k=pow(n%p,(p-1)//2,p)
    return -1 if k==p-1 else k

def cipolla(n,p):
    n%=p
    if n==0:
        return (0,)
    if leg(n,p)<0:
        return ()
    a=next(a for a in range(p) if leg(a*a-n,p)<0)
    b=(a*a-n)%p
    r,s=1,0
    for bit in bin((p+1)//2)[2:]:
        r,s=(r*r+b*s*s)%p,2*r*s%p
        if bit=="1":
            r,s=(a*r+b*s)%p,(r+a*s)%p
    assert s==0 and r*r%p==n
    return r,-r%p

def sieve(n):
    b=bytearray(b"\1")*(n+1)
    b[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if b[p]:
            b[p*p::p]=b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if b[p]]

ps=sieve(PANEL)
def factors(n):
    for p in ps:
        if p*p>n:
            break
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
    if n>1:
        yield n

def active_addresses(p):
    # Use 625 W = (U^2+44)^2+1100, first solving for U.
    candidates=set()
    inv=pow(250,-1,p)
    for r in cipolla(-11,p):
        for u in cipolla(-44+10*r,p):
            for z in cipolla((u*u-1)*inv,p):
                assert (u*u-250*z*z)%p==1
                assert (100*z**4+36*z*z+5)%p==0
                candidates.add((u,z))
    if not candidates:
        return 0,()
    size=p-leg(10,p)
    start,step=power(BASE,E%size,p),power(BASE,S%size,p)
    order=size
    for ell in factors(size):
        while order%ell==0 and power(step,order//ell,p)==IDENTITY:
            order//=ell
    assert power(step,order,p)==IDENTITY
    assert all(power(step,order//ell,p)!=IDENTITY for ell in factors(order))
    # Find literal addresses by BSGS, rather than a terminal order-power test.
    width=isqrt(order-1)+1
    baby={}
    b=IDENTITY
    for j in range(width):
        baby[b]=j
        b=mul(b,step,p)
    stride=inverse(b,p)
    addresses=[]
    for coord in candidates:
        query=mul(inverse(start,p),coord,p)
        for i in range((order+width-1)//width):
            if query in baby:
                t=i*width+baby[query]
                if t<order:
                    assert mul(start,power(step,t,p),p)==coord
                    addresses.append((t,coord))
                break
            query=mul(query,stride,p)
    return order,tuple(sorted(addresses))

common=gcd(E,S)
Q=(3,7,11,19,23,31)
J=sorted(2**a*3**b*prod(p**v for p,v in zip(Q[1:],w))
         for a in range(7) for b in range(3) for w in product((0,1),repeat=5))
assert len(J)==672 and J[-1]==common==600836544
index={j:i for i,j in enumerate(J)}
eligible={q:[i for i,j in enumerate(J) if common%(q*j)==0] for q in Q}
def strip(j):
    d=1
    for p in (2,5):
        m=p
        while power(BASE,j,m)[1]==0:
            d*=p
            m*=p
    return d
removed=list(map(strip,J))

def row(p):
    # Build a shared binary ladder for the 672 Pell indices.
    v=BASE
    ladder=[]
    for _ in range(common.bit_length()):
        ladder.append(v)
        v=mul(v,v,p)
    xs,zs=[],[]
    for j,d in zip(J,removed):
        t=IDENTITY
        mask=j
        while mask:
            low=mask&-mask
            t=mul(t,ladder[low.bit_length()-1],p)
            mask^=low
        xs.append(t[0])
        if p==5:
            z,rem=divmod(power(BASE,j,5*d)[1],d)
            assert not rem
        else:
            z=t[1]*pow(d,-1,p)%p
        zs.append(z)
    # Compute all required U_j in a single pass per trace.
    tables={}
    for q in Q:
        tables[q]=[]
    for x in xs:
        a,b=0,1
        for k in range(1,16):
            a,b=b,(2*x*b-a)%p
            q=2*k+1
            if q in tables:
                tables[q].append((b-a,b+a))
    values=zs+[tables[q][i][side] for q in Q for side in (0,1) for i in eligible[q]]
    assert len(values)==4928
    v=0
    for j,k in enumerate(values):
        sign=leg(k,p)
        assert sign
        if sign<0:
            v|=1<<j
    return v

