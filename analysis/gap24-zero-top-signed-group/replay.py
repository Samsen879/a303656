"""Exact finite regrouping and actual signed determinant-24 controls."""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,isqrt,prod


v=512
ell=1+v.bit_length()
R=ell**6//2
q,r=137,149


def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def box(p):
    j=0
    while p*p<=v:
        p*=p
        j+=1
    return j


primes=[p for p in range(5,v+1,4) if prime(p)]
P,p0=1,0
for p in primes:
    if P*p>2*v.bit_length():
        break
    P*=p
    if sum(prime(s) for s in range(5,p*p,4))<=12+2*box(p):
        p0=p
assert p0==5 and all(p in primes and ell**2<=p<=R for p in (q,r))
assert q*r<=R and 5*R<=ell**7
groups={j:[p for p in primes if box(p)==j] for j in {box(p) for p in primes}}
assert len(groups[box(5)])<=12+2*box(5)
x={p:F(2,p) for p in primes}


def W(z):
    uv=[]
    for j,ps in groups.items():
        K=12+2*j
        e=[F(1)]+[F(0)]*(K+1)
        for p in ps:
            for h in range(K+1,0,-1):
                e[h]+=z[p]*e[h-1]
        uv.append((sum((-1)**i*e[i] for i in range(K+1)),e[K+1]))
    return prod(a for a,b in uv)-sum(b*prod(c for k,(c,_) in enumerate(uv) if k!=i)
                                     for i,(a,b) in enumerate(uv))


def derivative(tag):
    return sum((-1)**(len(tag)-j)*W(x|{p:x[p]+1 for p in subset})
               for j in range(len(tag)+1) for subset in combinations(tag,j))


def y(p):
    return F(p+1,2*p-1)


a_v=W(x)
tags=((q,),(r,),(q,r))
high={t:(-1)**len(t)*derivative(t)/a_v for t in tags}
assert a_v>0 and all(c>0 for c in high.values())
coeff={t:prod(y(p) for p in t)*derivative(t) for t in (*tags,*((5,*t) for t in tags))}


def det(M):
    a,b,c,d=M
    return a*d-b*c


def mul(M,G,p):
    a,b,c,d=M
    e,f,g,h=G
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)


def native(M):
    a,b,c,d=M
    assert (a-d)%2==(b+c)%2==0
    return ((a-d)//2)**2+((b+c)//2)**2


def right(g):
    a,b,c,d=g
    return (4*a,6*b,4*c,6*d)


def local(M,p):
    a,b,c,d=M
    i=next(i for i in range(p) if i*i%p==p-1)
    S=sum((c+s*f*b+i*(s*d-f*a))%p==0 for s,f in product((-1,1),repeat=2))
    kp=F((p-2)*S,p-1)-F(4*(p-2),p*p-1)
    km=F(S,p-1)-int(S==2)-F(2,p*(p-1))
    assert kp+km+F(2*(2*p-1),p*(p+1))==int(S>0)
    return S,kp,km


def residue(p,state):
    i=next(i for i in range(p) if i*i%p==p-1)
    c=(1,1,i,-i)
    ci=tuple(k*pow(det(c),-1,p)%p for k in (-i,-1,-i,1))
    target=(1,int(state==1),0,24)
    M=mul(mul(c,target,p),ci,p)
    g=mul(M,(pow(4,-1,p),0,0,pow(6,-1,p)),p)
    assert det(g)%p==1 and local(right(g),p)[0]==state
    return g


N=216*5*q*r


def combine(column):
    x,n=0,1
    for b,p in zip(column,(216,5,q,r)):
        x+=n*((b-x)*pow(n,-1,p)%p)
        n*=p
    return x


def lift(g):
    a0,b0,c0,d0=g
    c=c0 or N
    a=next(a0+j*N for j in range(c+1) if gcd(a0+j*N,c)==1)
    d=pow(a,-1,c) if c>1 else 0
    b=(a*d-1)//c
    j=(d*(b0-b)-b*(d0-d))%N
    out=(a,b+j*a,c,d+j*c)
    assert det(out)==1 and tuple(e%N for e in out)==g
    return out


X,H=2**1152,2**768
assert X==v**128 and H**3==X**2
for phase,seed in ((73,(-3,-2,-1,-1)),(181,(-3,-4,1,1))):
    assert det(seed)==1 and native(right(seed))%216==phase
    for state in (1,2):
        g=tuple(combine(col) for col in zip(seed,residue(5,1),residue(q,state),residue(r,state)))
        a,b,c,d=right(lift(g))
        Z=F(X,3)+F(7,10)
        target=Z+F(H,3)
        ux,uy=(a-d)//2,(b+c)//2
        dx,dy=N*c//2,N*d//2
        A,B,C=dx*dx+dy*dy,2*(ux*dx+uy*dy),ux*ux+uy*uy
        t=(isqrt(B*B+4*A*(target.__ceil__()-C))-B)//(2*A)
        while native((a+N*t*c,b+N*t*d,c,d))<target:
            t+=1
        M=(a+N*t*c,b+N*t*d,c,d)
        m=native(M)
        assert det(M)==24 and m%216==phase and Z+F(H,3)<=m<=Z+F(2*H,3)
        assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)
        tab={p:local(M,p) for p in (5,q,r)}
        assert tuple(tab[p][0] for p in (5,q,r))==(1,state,state)
        for p in (q,r):
            assert m*(m+24)%p**state==0
        raw=sum((coeff[T]+coeff[(5,*T)]*(tab[5][1]+tab[5][2]))
                *prod(tab[p][2] for p in T) for T in tags)
        r5=1-y(5)
        grouped=r5/F(3,5)*sum(high[T]*prod(-y(p)*tab[p][2] for p in T) for T in tags)
        background=x|{5:y(5)}
        direct=W(background|{p:x[p]+y(p)*tab[p][2] for p in (q,r)})-W(background)
        assert grouped*a_v==raw==direct
        assert (grouped<0 if state==1 else grouped>0)
        print("phase",phase,"outside states",state,state,"grouped sign",(-1 if state==1 else 1))

print("exact Brun signs, three-by-three word regrouping, fractional start and full normalizer squares verified")
