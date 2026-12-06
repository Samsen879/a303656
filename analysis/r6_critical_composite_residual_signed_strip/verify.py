from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt
k=730750818665451459101842416358141509827966272201
rows=((73,7307508725926229107918649085617748594880024218843),
      (181,7307508891513574449423190216944416601108952238913))
primes=(317,337)
f=317*337
r=108*f

def crt(residues,mods):
    n=1
    for m in mods:n*=m
    return sum(x*(n//m)*pow(n//m,-1,m) for x,m in zip(residues,mods))%n

def local(s,t,n,g,p):
    j=pow(s,-1,p)
    A=(s*s+t*t)%p
    return {c for c in range(p) if ((g*g*A+c*c+((n+t*c)*j)**2)**2-144)%p==0}

def graphs(s,t,n,g,p):
    i=next(i for i in range(p) if i*i%p==p-1)
    terms=[]
    for e,h in product((1,-1),repeat=2):
        z=(s+e*i*t)%p
        if z:
            terms.append((h*i*g*s-e*i*n*pow(z,-1,p))%p)
    return terms

for phase,u in rows:
    j,rem=divmod(u*k**4-3,5)
    a=u+j; c0=10+2*k**4; b0=2*k**4
    m=(a-b0)**2+(j+c0)**2
    assert rem==0 and (a+b0)**2+(j-c0)**2==m+24
    assert m%216==phase and a*b0-j*c0==6
    g=gcd(a,j); s,t,n=a//g,j//g,6//g
    assert gcd(s,r)==1 and gcd(s,t)==1
    inverse=pow(s,-1,108); A=s*s+t*t
    real_phase=[]
    for c in range(108):
        b=(n+t*c)*inverse%108
        if c%2==b%2==0 and (g*g*A+c*c+b*b-12)%216==phase:
            real_phase.append(c)
    assert c0%108 in real_phase
    duplicates=[]; local_sets=[]
    for p in primes:
        duplicate_count=0
        for tt in range(p):
            G=graphs(s,tt,n,g,p)
            assert set(G)==local(s,tt,n,g,p)
            duplicate_count+=len(G)-len(set(G))
        assert duplicate_count<=4
        duplicates.append(duplicate_count)
        local_sets.append(local(s,t,n,g,p))
    checked=0
    for c108,cp,cp2 in product(real_phase,*local_sets):
        c=crt((-n*pow(t,-1,s)%s,c108,cp,cp2),(s,108,*primes))
        b=(n+t*c)//s
        assert s*b-t*c==n and (b%2,c%2)==(0,0)
        v=g*g*A+c*c+b*b-12
        assert v%216==phase and v*(v+24)%f==0
        for kk in (-397,-1,1,219,500):
            assert gcd(kk,f)==1
            lhs=Q(kk*c,s*r)+Q(kk*n*t,s*A*r)
            rhs=Q(-kk*n*pow(t,-1,s)*pow(r,-1,s),s)+Q(kk*n*t,s*A*r)
            rhs+=Q(kk*c108*pow(s*f,-1,108),108)
            rhs+=sum(Q(kk*cr*pow(s*(r//p),-1,p),p) for cr,p in zip((cp,cp2),primes))
            assert (lhs-rhs).denominator==1
        checked+=1
    assert checked==32
    print(phase,f,duplicates,checked,gcd(s,5))
assert Q(3,20)-Q(11,100)-Q(3,87)-Q(1,200)==Q(3,5800)
assert Q(3,20)-Q(7,250)-Q(3,25)==Q(1,500)
