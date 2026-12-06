"""Exact finite checks for top-dyad positive marks in the original Gap-24 words."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod


def split(v):
    return [p for p in range(5,v+1,4) if all(p%j for j in range(2,isqrt(p)+1))]


def box(q,v):
    j=0
    while q*q<=v:
        q*=q
        j+=1
    return j


def y(p):
    return F(p+1,2*p-1)


def density(p):
    return F(2*(2*p-1),p*(p+1))


def derivative(v,primes,d):
    """Evaluate the literal multilinear Brun derivative at x_p=2/p."""
    B={}
    for p in primes:
        B.setdefault(box(p,v),[]).append(p)
    values=[]
    for j,plist in B.items():
        marked=sum(p in d for p in plist)
        polys=[F(1)]
        for p in plist:
            if p in d:
                continue
            polys.append(F(0))
            for k in range(len(polys)-1,0,-1):
                polys[k]+=F(2,p)*polys[k-1]
        limit=12+2*j-marked
        U=sum((-1)**(k+marked)*f for k,f in enumerate(polys[:limit+1])) if limit>=0 else 0
        V=polys[limit+1] if 0<=limit+1<len(polys) else 0
        values.append((U,V))
    base=prod(U for U,V in values)
    return base-sum(V*prod(U2 for l,(U2,_) in enumerate(values) if j!=l)
                    for j,(_,V) in enumerate(values))


def Bcoef(v,primes,d):
    return prod(y(p) for p in d)*derivative(v,primes,d)


def subsets(items):
    items=tuple(items)
    for r in range(len(items)+1):
        for a in combinations(items,r):
            yield set(a)


def Bcoef_direct(v,primes,d):
    def rho(r):
        counts=Counter(box(p,v) for p in r)
        excess=[n-12-2*j for j,n in counts.items() if n>12+2*j]
        return (-1)**len(r) if excess in ([],[1]) else 0
    return sum(rho(d|extra)*prod(y(p) for p in d|extra)*prod(density(p) for p in extra)
               for extra in subsets(set(primes)-d))


def det(M):
    a,b,c,d=M
    return a*d-b*c


def norms(M):
    a,b,c,d=M
    assert (a-d)%2==(b+c)%2==0
    return ((a-d)//2)**2+((b+c)//2)**2,((a+d)//2)**2+((b-c)//2)**2


def kernels(M,p):
    a,b,c,d=M
    root=next(r for r in range(p) if r*r%p==p-1)
    S=sum((c+s*f*b+root*(s*d-f*a))%p==0 for s in (-1,1) for f in (-1,1))
    kp=F((p-2)*S,p-1)-F(4*(p-2),p*p-1)
    km=F(S,p-1)-int(S==2)-F(2,p*(p-1))
    n,n2=norms(M)
    assert S<=2 and (S>0)==(n*n2%p==0)
    assert S!=2 or n*n2%p**2==0
    assert density(p)+kp+km==int(S>0)
    assert y(p)*abs(kp)<=F(2,p)+int(n*n2%p==0)
    assert abs(km)<=F(3,p*p)+F(2,p)*int(n*n2%p==0)+int(n*n2%p**2==0)
    return kp,km


def cube_ceiling(x):
    a,b=0,1<<((x.bit_length()+2)//3)
    while a+1<b:
        j=(a+b)//2
        if j**3<x:
            a=j
        else:
            b=j
    return b


def shear(M,N,X,H):
    a,b,c,d=M
    ux,uy=(a-d)//2,(b+c)//2
    dx,dy=N*c//2,N*d//2
    A=dx*dx+dy*dy
    B=2*(ux*dx+uy*dy)
    C=ux*ux+uy*uy
    goal=X+(H+2)//3
    t=max(0,(isqrt(B*B+4*A*(goal-C))-B)//(2*A))
    while A*t*t+B*t+C<goal:
        t+=1
    assert t>0 and A*(t-1)**2+B*(t-1)+C<goal
    out=(a+N*t*c,b+N*t*d,c,d)
    m,_=norms(out)
    assert det(out)==24 and H<=3*(m-X)<=2*H
    assert (X+H)*(X+H+24)<9*X*X
    assert F(H,9*X)>F(H,100*X)  # radial middle-third margin exceeds delta
    return out


def crt(r,a,s,b):
    return (r+a*((s-r)*pow(a,-1,b)%b))%(a*b)


def values(lo,hi,lc,hc,r,q):
    first=lo.__ceil__() if lc else lo.__floor__()+1
    last=hi.__floor__() if hc else hi.__ceil__()-1
    return range(first+(r-first)%q,last+1,q)


v=149
L=cube_ceiling(v**128)
X,H=L**3,L**2
assert v**128<=X<(v+1)**128 and H**3==X**2
primes=split(v)
S={p for p in primes if 2*p>v}
assert len(S)==7 and 89 in S
assert Bcoef(v,primes,S|{5})==Bcoef_direct(v,primes,S|{5})
assert Bcoef(v,primes,S)==Bcoef_direct(v,primes,S)
weights={}
for b in (set(),{5}):
    weights[tuple(sorted(b))]=[(S|a,Bcoef(v,primes,S|a|b))
                              for a in subsets(set(primes)-S-b)]
assert any(B<0 for terms in weights.values() for _,B in terms)
assert any(B>0 for terms in weights.values() for _,B in terms)

control=0
for alpha,U,V,seed in (
    (73,25,89,(415,2237,-77,-415)),
    (73,89,25,(496,2780,-10,-56)),
    (181,25,89,(427,2475,15,87)),
    (181,89,25,(409,1015,85,211)),
):
    N=216*U*V
    M=shear(seed,N,X,H)
    m,m2=norms(M)
    assert m%216==alpha and m2==m+24 and m%U==m2%V==0
    assert kernels(M,5)[1]==-F(3,5)
    assert m*m2%89==0
    local={p:kernels(M,p) for p in primes}
    for btuple,terms in weights.items():
        b=set(btuple)
        exact=sum(abs(B)*prod(abs(local[p][0]) for p in a)*prod(abs(local[p][1]) for p in b)
                  for a,B in terms)
        marked=prod(y(p)*abs(local[p][0]) for p in S)*prod(y(p)*abs(local[p][1]) for p in b)
        major=marked*prod(1+y(p)*(density(p)+abs(local[p][0]))
                          for p in set(primes)-S-b)
        assert 0<exact<=major
    k0=crt(alpha*pow(U,-1,216),216,-24*pow(U,-1,V),V)
    j0=crt((alpha+24)*pow(V,-1,216),216,24*pow(V,-1,U),U)
    assert gcd(k0,216*V)==gcd(j0,216*U)==1
    for lo,hi in ((F(m-N),F(m)),(F(m),F(m+N)),(F(m)-F(1,3),F(m+N)+F(1,5))):
        for lc in (False,True):
            for hc in (False,True):
                direct={x for x in values(lo,hi,lc,hc,alpha,216) if x%U==(x+24)%V==0}
                by_k={U*k for k in values(lo/U,hi/U,lc,hc,k0,216*V)}
                by_j={V*j-24 for j in values((lo+24)/V,(hi+24)/V,lc,hc,j0,216*U)}
                assert direct==by_k==by_j
                control+=1
    print("native",alpha,"forced",U,V,"matrix norm bits",m.bit_length())
print("literal endpoint and reduced CRT comparisons:",control)

v=317
primes=split(v)
top=[p for p in primes if p*2>v]
assert len(top)==14
for a in combinations(top,13):
    d=set(a)
    assert Bcoef(v,primes,d)<0
    assert Bcoef(v,primes,d|{5})>0
    for p in a:
        assert box(p,v)==0
    assert prod(a)*5<=v**29
print("14 exact nonzero original overflow directions at fixed b=5")

for p in (5,13,89,149):
    assert F(2,p)+2*F(3,p)==F(8,p)
    assert F(3,p*p)+F(2,p)*2*F(3,p)+2*F(6,p*p)==F(27,p*p)
theta,lam=F(29,64),F(2,3)
assert lam-theta-F(1,3)*(1-theta)==F(1,32)
assert F(3,4)*lam-theta==F(3,64)
assert F(11,2)-7==-F(3,2)
assert F(2,3)-F(85,128)==F(1,384)
print("factor 8/p, factor 27/p^2, length/modulus margins and dyad budget")
