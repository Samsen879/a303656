"""Use a binary linear squaring map and independent modular lifts."""
from itertools import product
from math import comb, gcd
from pathlib import Path

source=Path("sources/2044/rank7_theta_trace_corestriction.py")
data={}
exec(source.read_text().split("assert sha256")[0],data)
t,G,J=(data[n] for n in ("t","G","J"))

def conv(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            out[i+j]+=u*v
    return out

def reduce(a,f,m):
    a=[v%m for v in a]+[0]*max(0,len(f)-1-len(a))
    for j in range(len(a)-1,len(f)-2,-1):
        u=a[j]%m
        for i,b in enumerate(f[:-1],j-len(f)+1):
            a[i]=(a[i]-u*b)%m
    return a[:len(f)-1]

def bits(a):
    return sum((v%2)<<i for i,v in enumerate(a))

def unbits(x,n):
    return [(x>>i)&1 for i in range(n)]

basis={}
for j in range(27):
    root=1<<j
    v=bits(reduce([0]*(2*j)+[1],G,2))
    while v:
        l=v.bit_length()-1
        if l not in basis:
            basis[l]=(v,root)
            break
        a,b=basis[l]
        v,root=v^a,root^b
assert set(basis)==set(range(27))

def sqrt_binary(v):
    root=0
    while v:
        a,b=basis[v.bit_length()-1]
        v,root=v^a,root^b
    return unbits(root,27)

def ev(a,x):
    v=0
    for c in reversed(a):
        v=v*x+c
    return v

allowed=set()
for mask in range(1,256):
    w=sqrt_binary(mask)
    P=reduce([-v for v in conv(w,w)],G,4)
    assert bits(P)==mask
    if not any(P[8:]) and ev(P,t)%4 in (0,1):
        allowed.add(tuple(P[:8]))
want={(3,0,0,0,0,0,0,1)}
for coeff in product((0,1),repeat=4):
    if any(coeff) and sum(coeff)%2==0:
        want.add(tuple([-v%4 for v in conv(coeff,coeff)]+[0]))
assert allowed==want and len(want)==8
print("independent modulo-four census",sorted(allowed))

Jx=[sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7)) for i in range(7)]
H=conv([t,-1],conv(G,Jx))
cubics=([3,1,2,1],[3,2,3,1])
f=conv([-1,1],conv(*cubics))
assert [c%4 for c in f]==[3,0,0,0,0,0,0,1]
for f in cubics:
    assert all(ev(f,v)%2 for v in (0,1))
    value=reduce(H,f,4)
    roots=[w for w in product((0,1),repeat=3)
           if reduce(conv(w,w),f,2)==[v%2 for v in value]]
    assert len(roots)==1 and reduce(conv(roots[0],roots[0]),f,4)!=value
    print("cubic ordinate failure",value,reduce(conv(roots[0],roots[0]),f,4))

outer=[Jx[i]*16**(5-i) for i in range(6)]+[Jx[6]//16]
assert Jx[6]%16==0
for a,modulus,residue in ((outer,8,7),(J,128,108)):
    parity=residue%2
    roots=[u for u in range(parity,modulus,2) if ev(a,u)%modulus==0]
    assert roots==[residue]
    assert ev([i*a[i] for i in range(1,len(a))],residue)%2
    print("literal sextic place",modulus,residue)
