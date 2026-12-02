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
PANEL=578693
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

active=[]
address_ledger=[]
for p in ps:
    if p%4!=1 or p==5:
        continue
    n,addresses=active_addresses(p)
    if addresses:
        active.append(p)
        address_ledger.append((p,n,addresses))
assert len(active)==768 and active[-2:]==[578581,578693]
old=[p for p in active if p<=563357]
assert len(old)==748 and old[-2:]==[563117,563357]
assert sha256(",".join(map(str,old)).encode()).hexdigest()=="f14332556fb67cac9f6e30b2184d3c5910dc39cc4716f88748b9b91fde96d722"
print("active support BSGS",len(active)-1,"first conflict candidate",active[-1],flush=True)
for p in (563357,578581,578693):
    order,addr=next((t,a) for q,t,a in address_ledger if q==p)
    # Independently walk the full un-squared period on boundary primes.
    n=p-leg(10,p)
    start,step=power(BASE,E%n,p),power(BASE,S%n,p)
    u=start
    vals=[]
    for t in range(order):
        z=u[1]
        if (100*z**4+36*z*z+5)%p==0:
            vals.append((t,u))
        u=mul(u,step,p)
    assert tuple(vals)==addr and u==start
    print("literal CRT addresses",p,order,addr,flush=True)

R=[row(p) for p in [5]+active]
assert MASK.bit_count()==380 and MASK.bit_length()<=4928
assert [(r&MASK).bit_count()%2 for r in R]==[1]+[0]*767+[1]
digest=sha256(b"".join(v.to_bytes(616,"little") for v in R)).hexdigest()
print("4928-column matrix SHA256, including first conflict",digest,flush=True)
print("literal address ledger SHA256",sha256(repr(address_ledger).encode()).hexdigest(),flush=True)

def eliminate(rows):
    pivots={}
    relations=[]
    for i,row in enumerate(rows):
        v,s,history=row,int(i==0),1<<i
        while v:
            low=v&-v
            if low not in pivots:
                pivots[low]=(v,s,history)
                break
            a,b,c=pivots[low]
            v,s,history=v^a,s^b,history^c
        if not v:
            relations.append((i,s,history))
    return pivots,relations

basis,relations=eliminate(R)
assert len(basis)==767 and len(relations)==2
assert relations[0][1]==0 and relations[-1][0:2]==(768,1)
for i,r,history in relations:
    total=0
    for j,v in enumerate(R):
        if (history>>j)&1:
            total^=v
    assert total==0 and history%2==r
    print("prefix relation",([5]+active)[i],r,history.bit_count(),
          sha256(history.to_bytes(97,"little")).hexdigest())
print("compatible coefficient rank 767; final augmented rank 768")

# Select the echelon minor, then check its determinant with a fresh
# high-bit elimination on the original, untransformed prefix rows.
cols=[j.bit_length()-1 for j in sorted(basis)]
assert len(cols)==767
minor=[sum(((r>>c)&1)<<j for j,c in enumerate(cols)) for r in R[:767]]
upper={}
for r in minor:
    while r and r.bit_length() in upper:
        r^=upper[r.bit_length()]
    assert r
    upper[r.bit_length()]=r
assert set(upper)==set(range(1,768))
print("767-by-767 pivot minor determinant mod 2",1,
      sha256(b"".join(r.to_bytes(96,"little") for r in minor)).hexdigest())

# Project the same wider matrix to the original subfamily and its repair.
columns=list(range(672))
extra_column=None
offset=672
for q in Q:
    width=len(eligible[q])
    if q in (3,7):
        columns.extend(range(offset,offset+width))
    if q==11:
        extra_column=offset+eligible[11].index(index[19])
    offset+=2*width
assert len(columns)==1456 and extra_column is not None
orig=[sum(((r>>c)&1)<<j for j,c in enumerate(columns)) for r in R[:749]]
assert sha256(b"".join(r.to_bytes(182,"little") for r in orig)).hexdigest()=="14befa6c9d4a1e607b784461f238abb425805f8d8fa45816740a9dfb39f10b11"
old_basis,old_relations=eliminate(orig)
assert len(old_basis)==748 and len(old_relations)==1
_,rhs,history=old_relations[0]
assert rhs==1 and history.bit_count()==353
assert sum(((r>>extra_column)&1)*((history>>j)&1) for j,r in enumerate(R[:749]))%2==1
assert len(eliminate([v|(((r>>extra_column)&1)<<1456)
                      for v,r in zip(orig,R)])[0])==749
print("projected original digest matched, one-column repair rank 749")

# Combine the addresses of the older and wider conflict primes, without
# asserting that either prime has odd valuation at the combined phases.
n1,A=next((n,a) for p,n,a in address_ledger if p==563357)
n2,B=next((n,a) for p,n,a in address_ledger if p==578693)
d=gcd(n1,n2)
combined=[]
for (a,_),(b,_) in product(A,B):
    if (b-a)%d==0:
        t=a+n1*(((b-a)//d)*pow(n1//d,-1,n2//d)%(n2//d))
        period=n1*(n2//d)
        assert t%n1==a and t%n2==b
        for p in (563357,578693):
            z=power(BASE,E+S*t,p)[1]
            assert (100*z**4+36*z*z+5)%p==0
        combined.append(t)
assert len(combined)==4
print("combined literal phase addresses",period,sorted(combined))
