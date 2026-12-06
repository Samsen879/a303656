from fractions import Fraction as F
from itertools import combinations
from math import prod

M,a,X = 432*343,436,2**53
s,t = 3**5+5**3,3**7+5**5
ps = (11,19,103)
assert a%432==4 and (a-s)%16==(a-t)%16==4
assert (a-s)%7 and (a-t)%7
assert (t-s)%103==0 and (t-s)%103**2!=0

def hit(r,z,p):
    return (r-z)%p==0 and (r-z)%(p*p)!=0

masks = {}
for p in ps:
    for c,z in enumerate((s,t)):
        masks[p,c]={r for r in range(p*p) if hit(r,z,p)}
    masks[p,2]=masks[p,0]&masks[p,1]

def mass(p,c):
    return F(len(masks[p,c]),p*p)
def gram(p,c,d):
    beta=F(len(masks[p,c]&masks[p,d]),p*p)
    return beta/(mass(p,c)*mass(p,d))-1

def solve(T):
    A=[list(row)+[F(1)] for row in T]
    for i in range(len(A)):
        k=next(j for j in range(i,len(A)) if A[j][i])
        A[i],A[k]=A[k],A[i]
        v=A[i][i]
        A[i]=[x/v for x in A[i]]
        for j in range(len(A)):
            if j!=i:
                v=A[j][i]
                A[j]=[x-v*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]

def optimum(aug):
    blocks=[[()]]
    for p in ps:
        blocks.append([((p,c),) for c in range(3 if aug and p==103 else 2)])
    for p,r in combinations(ps,2):
        blocks.append([((p,c),(r,1-c)) for c in range(2)])
    coeff={}
    for D in blocks:
        T=[[prod(gram(p,c,d) for (p,c),(r,d) in zip(f,g))
            for g in D] for f in D]
        coeff.update(zip(D,solve(T)))
    G=sum(coeff.values())
    return G,{f:v/G for f,v in coeff.items()}

def poly(p,c):
    T=mass(p,c)
    if c<2:
        z=(s,t)[c]
        return [(F(1),0,1),(-1/T,z%p,p),(1/T,z%(p*p),p*p)]
    assert p==103
    return [(F(1),0,1),(-1/T,s%p,p),
            (1/T,s%(p*p),p*p),(1/T,t%(p*p),p*p)]

def pair(f,g):
    d,e=dict(f),dict(g)
    rows=[(F(1),a,M)]
    for p in sorted(d.keys()|e.keys()):
        A=poly(p,d[p]) if p in d else [(F(1),0,1)]
        B=poly(p,e[p]) if p in e else [(F(1),0,1)]
        local=[]
        for u,r,m in A:
            for v,z,l in B:
                if (r-z)%min(m,l)==0:
                    b,k=(r,m) if m>=l else (z,l)
                    local.append((u*v,b,k))
        rows=[(w*u,r+m*((b-r)*pow(m,-1,k)%k),m*k)
              for w,r,m in rows for u,b,k in local]
    return sum(w*((2*X-r)//m-(X-r)//m) for w,r,m in rows)

def actual(coeff):
    return sum(u*v*pair(f,g) for f,u in coeff.items()
                              for g,v in coeff.items())

G0,c0=optimum(False)
G1,c1=optimum(True)
E0,E1=actual(c0),actual(c1)
A=pair((),())
assert G1-G0==F(1,102)-F(2)/(gram(103,0,0)+gram(103,0,1))>0
assert E1<E0
print("G0",G0)
print("G1",G1)
print("gain",G1-G0)
print("targets and integer bounds",A,E0//1,E1//1)

n0=1428056216230616132961699010649753788
s0,t0=3**33+5**41,3**41+5**33
Q0,R0=4304109499*4322983723,4315119463*4326129427
assert 2**120<n0<=2**121 and (n0-s0)%R0==(n0-t0)%Q0==0
assert (t0-s0)%163 and (n0-s0)%163 and (n0-t0)%163
print("root control",n0%432,n0%343,(n0-s0)%163,(n0-t0)%163)
