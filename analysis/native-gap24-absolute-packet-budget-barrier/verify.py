from fractions import Fraction as F
from math import factorial, gcd, isqrt, prod

W, cutoff = 216, 200
primes = [p for p in range(5, cutoff+1, 4)
          if all(p % j for j in range(2, isqrt(p)+1))]

def mul(A, B):
    a,b,c,d = A
    e,f,g,h = B
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h

def det(M):
    a,b,c,d = M
    return a*d-b*c

def m_from(M):
    a,b,c,d = M
    assert (a-d)%2 == (b+c)%2 == 0 and det(M) == 24
    u,v,x,y = (a-d)//2,(b+c)//2,(a+d)//2,(b-c)//2
    m = u*u+v*v
    assert x*x+y*y == m+24
    return m

def crt_add(r, mod, t, q):
    assert gcd(mod,q) == 1
    return r+mod*((t-r)*pow(mod,-1,q)%q), mod*q

def bins():
    out = {}
    for p in primes:
        j,n=0,p
        while n*n <= cutoff:
            j,n=j+1,n*n
        out.setdefault(j,[]).append(p)
    return out

def polynomial(values):
    U,V=[],[]
    for j,pp in bins().items():
        k=6+j
        E=[F(1)]+[F(0)]*(2*k+1)
        for p in pp:
            for i in range(2*k+1,0,-1):
                E[i]+=values[p]*E[i-1]
        U.append(sum((-1)**i*E[i] for i in range(2*k+1)))
        V.append(E[-1])
    return prod(U)-sum(z*prod(U[:i]+U[i+1:]) for i,z in enumerate(V))

y = {p:F(p+1,2*p-1) for p in primes}
g = {p:F(2,p) for p in primes}
W0 = prod(1-x for x in g.values())
assert 0 < polynomial(g) <= W0
assert F(1,2)*(F(1,243)-F(3**12,factorial(12)))>F(1,1000)
for p in primes:
    h = g.copy()
    h[p]=0
    L0=polynomial(h)
    h[p]=1
    slope=polynomial(h)-L0
    assert slope < -W0/1000
    G=F(2*(2*p-1),p*(p+1))
    assert y[p]*G==g[p]
    # Exact distribution of the phase-safe split event at this prime.
    if p<=17:
        hist=[0]*p
        for a in range(p):
            for b in range(p):
                hist[(a*a+b*b)%p]+=1
        hits=hist[0]*(hist[24%p]+hist[-24%p])
        total=sum(hist[z]*hist[(z+24)%p] for z in range(p))
        assert total==p*(p*p-1) and F(hits,total)==G

# Literal original HNF orbits. Left multiplication by T(216*n)
# preserves the entire gamma residue class, not only m mod 216.
rows = [(73,(103,-55,15,-8),(1,15,0,24)),
        (181,(191,70,30,11),(2,0,0,12))]
active = [p for p in primes if p*p>cutoff][:14]
assert len(active)==14
for alpha, gamma, H0 in rows:
    assert det(gamma)==1 and det(H0)==24
    a,b,c,d = mul(gamma,H0)
    def mat(n):
        return a+W*n*c,b+W*n*d,c,d

    r,mod=0,1
    for p in primes:
        q=p**2 if p==active[0] else p
        t=next(n for n in range(q)
               if ((m_from(mat(n))*(m_from(mat(n))+24))%q==0)
               == (p in active))
        r,mod=crt_add(r,mod,t,q)
    M=mat(r)
    m=m_from(M)
    assert m%W==alpha and m>1
    assert [p for p in primes if m*(m+24)%p==0]==active
    assert m*(m+24)%(active[0]**2)==0
    w=polynomial({p:y[p] if p in active else F(0) for p in primes})
    assert w==prod(1-y[p] for p in active)-prod(y[p] for p in active)<0

    # Exact endpoint control for the marked term at critical length.
    # Binary search the integer ceiling of m^(2/3).
    lo,hi=0,1<<(2*m.bit_length()//3+2)
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**3>=m*m:hi=mid
        else:lo=mid
    H=2*hi
    assert (hi-1)**3<m*m<=hi**3 and 3*(m-H)>=m
    assert m-H<m<=m and not (m<m<=m+H)
    print(alpha, "negative signed weight; split square retained;", len(str(m)), "digits")
print("all split marginal derivatives negative; both native endpoints checked")
