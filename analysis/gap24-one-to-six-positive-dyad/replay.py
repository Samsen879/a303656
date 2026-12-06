"""Exact finite checks of the original signed low-degree family and two-form gate."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, prod


def subsets(p):
    for k in range(len(p)+1):
        yield from map(frozenset,combinations(p,k))


def box(p,v):
    j=0
    while p*p<=v:
        p*=p
        j+=1
    return j


v=149
primes=[p for p in range(5,v+1,4) if all(p%d for d in range(2,isqrt(p)+1))]
top=[p for p in primes if 2*p>v]
assert len(top)==7
q=top[0]
N=216*5*q
groups={j:[p for p in primes if box(p,v)==j] for j in {box(p,v) for p in primes}}
x={p:F(2,p) for p in primes}


def W(z,mark=frozenset()):
    uv=[]
    for j,ps in groups.items():
        marked=sum(p in mark for p in ps)
        e=[F(1)]
        for p in ps:
            if p not in mark:
                e.append(F(0))
                for i in range(len(e)-1,0,-1):
                    e[i]+=z[p]*e[i-1]
        limit=12+2*j-marked
        U=sum((-1)**(k+marked)*f for k,f in enumerate(e[:limit+1])) if limit>=0 else 0
        V=e[limit+1] if 0<=limit+1<len(e) else 0
        uv.append((U,V))
    return prod(U for U,V in uv)-sum(V*prod(U for k,(U,_) in enumerate(uv) if k!=i)
                                     for i,(_,V) in enumerate(uv))


def density(p):
    return F(2*(2*p-1),p*(p+1))


def y(p):
    return F(p+1,2*p-1)


a_v=W(x)
mark=frozenset((5,q))
direct=0
for extra in subsets([p for p in primes if p not in mark]):
    r=extra|mark
    counts=Counter(box(p,v) for p in r)
    if [n-12-2*j for j,n in counts.items() if n>12+2*j] in ([],[1]):
        direct+=(-1)**len(r)*prod(y(p) for p in r)*prod(density(p) for p in extra)
assert direct==prod(y(p) for p in mark)*W(x,mark)>0
der={A:W(x,A|{5}) for A in subsets(top) if 1<=len(A)<=6}


def det(M):
    a,b,c,d=M
    return a*d-b*c


def native(M):
    a,b,c,d=M
    assert (a-d)%2==(b+c)%2==0
    return ((a-d)//2)**2+((b+c)//2)**2


def S(M,p):
    a,b,c,d=M
    ii=next(i for i in range(p) if i*i%p==p-1)
    return sum((c+s*f*b+ii*(s*d-f*a))%p==0 for s in (-1,1) for f in (-1,1))


def right_hnf(g):
    a,b,c,d=g
    return (4*a,6*b,4*c,6*d)


def local(p,state):
    for a,b,c in product(range(1,p),range(p),range(p)):
        g=(a,b,c,(1+b*c)*pow(a,-1,p)%p)
        if S(right_hnf(g),p)==state:
            return g
    raise AssertionError("no local state")


def crt(*pairs):
    a,n=0,1
    for b,m in pairs:
        a+=n*((b-a)*pow(n,-1,m)%m) if m>1 else 0
        n*=m
    return a


def lift(g):
    a0,b0,c0,d0=g
    c=c0 or N
    a=next(a0+k*N for k in range(c+1) if gcd(a0+k*N,c)==1)
    d=pow(a,-1,c) if c>1 else 0
    b=(a*d-1)//c
    k=(d*(b0-b)-b*(d0-d))%N
    ans=(a,b+k*a,c,d+k*c)
    assert det(ans)==1 and tuple(e%N for e in ans)==g
    return ans


lo,hi=0,1<<((v**128).bit_length()//3+1)
while lo+1<hi:
    t=(lo+hi)//2
    if t**3<v**128:
        lo=t
    else:
        hi=t
X,H=hi**3,hi**2
assert v**128<=X<(v+1)**128
checks=0
for alpha,g0 in ((73,(-3,-2,-1,-1)),(181,(-3,-4,1,1))):
    assert native(right_hnf(g0))%216==alpha
    for state in (0,1):
        g=tuple(crt((a,216),(b,5),(c,q)) for a,b,c in zip(g0,local(5,state),local(q,1)))
        a,b,c,d=right_hnf(lift(g))
        u0,u1=(a-d)//2,(b+c)//2
        d0,d1=N*c//2,N*d//2
        A,B,C=d0*d0+d1*d1,2*(d0*u0+d1*u1),u0*u0+u1*u1
        for Z in (F(X),F(X,3)+F(7,10)):
            target=Z+F(H,3)
            goal=target.__ceil__()
            t=(isqrt(B*B+4*A*(goal-C))-B)//(2*A)
            for _ in range(500):
                M=(a+N*t*c,b+N*t*d,c,d)
                m=native(M)
                if m>=target and all(m*(m+24)%p for p in top if p!=q):
                    break
                t+=1
            else:
                raise AssertionError("expected a clean shear")
            assert Z+F(H,3)<=m<=Z+F(2*H,3)
            assert det(M)==24 and m%216==alpha and S(M,5)==state and S(M,q)==1
            assert all(S(M,p)==0 for p in top if p!=q)
            assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)
            z={p:y(p)*(F((p-2)*S(M,p),p-1)-F(4*(p-2),p*p-1)) for p in top}
            w5=y(5)*(F(state,4)-F(2,20))
            complete=w5/a_v*sum(coef*prod(z[p] for p in tag) for tag,coef in der.items())
            # Independent interpolation of the sum of degrees 1 through 6.
            dim=len(top)
            samples=[W(x|{p:x[p]+j*z[p] for p in top}) for j in range(dim+1)]
            lead=sum((-1)**(dim-j)*comb(dim,j)*f for j,f in enumerate(samples))/factorial(dim)
            assert complete==-w5*(samples[1]-samples[0]-lead)/(a_v*(1-x[5]))
            assert complete*(-1 if state==0 else 1)>F(1,100)
            checks+=1
        print("phase",alpha,"state at 5",state,"grouped weight sign",(-1 if state==0 else 1),
              "two literal starts")

for alpha,U,V in ((73,25,89),(181,89,25),(73,1,89),(181,89,1)):
    m0=crt((alpha,216),(0,U),(-24,V))
    a,b=216*V,m0//U
    c,d=216*U,(m0+24)//V
    assert m0%U==(m0+24)%V==0
    assert gcd(a,b)==gcd(c,d)==1 and a*d-b*c==216*24
    for p in (2,3,5,13,17,89):
        for e in (1,2):
            modulus=p**e
            r1={n for n in range(modulus) if (a*n+b)%modulus==0}
            r2={n for n in range(modulus) if (c*n+d)%modulus==0}
            assert not r1&r2
            assert len(r1)==int(a%p!=0) and len(r2)==int(c%p!=0)
        if p>=5:
            for j in (2,3):
                assert (1-F(1,p))**(j+1)<=1-F(2,p)
assert F(2,3)-F(1,4)-F(3,4)*F(29,64)==F(59,768)
assert 1-2*F(29,64)==F(3,32)
assert F(1,6)-4*F(1,128)==F(13,96)
print(checks,"native signed controls; fixed determinant",216*24,
      "; original coefficient, two-form roots and exponent margins exact")
