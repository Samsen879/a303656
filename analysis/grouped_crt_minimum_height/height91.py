from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

H = 22186
ROWS = ((3,2),(7,2),(31,41),(11,1),(19,11),(23,33),(47,79),(43,69))
A0, a0 = 128, 50


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def crt(a,m):
    P = prod(m)
    return sum(r*(P//p)*pow(P//p,-1,p) for r,p in zip(a,m,strict=True))%P


def powers(p,H):
    out = [1]
    while out[-1]*p<=H:
        out.append(out[-1]*p)
    return out


def norm2(r,e):
    r %= 2**e
    if not r:
        return True
    v = (r&-r).bit_length()-1
    return v+1==e or (r>>v)%4==1


def hits(n,h,p):
    return (n-h)%p==0 and (n-h)%(p*p)!=0


def coordinates(r,m,p=1):
    X = {x*x%m:x for x in range(m) if p==1 or x%p}
    return next((X[(r-y*y)%m],y) for y in range(m) if (r-y*y)%m in X)


def grouped(H, S, A0, a0, rows):
    assert H in {x+y for x,y in product(powers(3,H),powers(5,H))}
    e = A0.bit_length()-1
    assert A0==2**e and norm2(a0-H,e)
    assert len({p for p,a in rows})==len(rows)
    F0 = [h for h in S if norm2(a0-h,e)]
    left = F0
    assigned = {}
    for p,a in rows:
        assert prime(p) and p%4==3 and (a-H)%p
        assigned[p] = [h for h in left if hits(a,h,p)]
        left = [h for h in left if not hits(a,h,p)]
    assert not left
    return F0,assigned


def flexible(H,A,a,light):
    # light is [(p, nonempty group of shifts)] with a fixed first digit.
    pr = [p for p,S in light]
    assert len(set(pr))==len(pr) and all(gcd(p,A)==1 for p in pr)
    b = [len({h%(p*p) for h in S}) for p,S in light]
    rho = sum(F(k,p) for k,p in zip(b,pr,strict=True))
    assert rho<1
    B = sum(b)//(1-rho)+1
    P = [A,*pr]
    u,v = coordinates(a-H,A)
    Z = [(u,v)]
    for p,S in light:
        r = S[0]%p
        assert r!=H%p and all(h%p==r for h in S)
        Z.append(coordinates(r-H,p,p))
    D = prod(P)
    x,y = (crt(V,P) for V in zip(*Z))
    x,y = min(x,D-x),min(y,D-y)
    for t in range(B):
        n = H+(x+D*t)**2+y*y
        if all(hits(n,h,p) for p,S in light for h in S):
            assert n%A==a%A
            assert 4*(n-H)<=D*D*((2*B-1)**2+1)
            return n,x+D*t,y,B,t,rho
    raise AssertionError('union-bound failure')


def fixture():
    S = sorted({x+y for x,y in product(powers(3,H),powers(5,H)) if x+y<H})
    assert H==3**8+5**6 and len(S)==66
    F0,G = grouped(H,S,A0,a0,ROWS)
    assert len(F0)==32 and [len(G[p]) for p,a in ROWS]==[15,4,4,2,2,2,2,1]
    mod = [A0,*[p*p for p,a in ROWS]]
    M = prod(mod)
    a = crt([a0,*[a for p,a in ROWS]],mod)
    assert (M,a)==(5119797902257109377152,3205879825934818308530)
    p, q = 3,[]
    while len(q)<len(F0):
        if prime(p):
            q.append(p)
        p += 4
    private = A0*prod(p*p for p in q)
    assert M.bit_length()==73 and private.bit_length()==420 and private>M
    x,y = 6732762902,115758997638
    n = H+x*x+y*y
    assert n==a+2*M and a>H
    for j,b in enumerate((283,588743)):
        r = a+j*M-H
        assert b%4==3 and r%b==0 and gcd(b,r//b)==1
    assert all(not norm2(n-h,7) or any(hits(n,h,p) for p,a in ROWS) for h in S)
    heavy = ROWS[:2]
    mod = [A0,*[p*p for p,a in heavy]]
    u = crt([a0,*[a for p,a in heavy]],mod)
    z,s,t,B,j,rho = flexible(H,prod(mod),u,[(p,G[p]) for p,a in ROWS[2:]])
    assert z==H+s*s+t*t
    assert all(not norm2(z-h,7) or any(hits(z,h,p) for p,a in ROWS) for h in S)
    print('H, M, first n, private bits:',H,M,n,private.bit_length())
    print('flexible B, t, rho:',B,j,rho,'n',z)


def sufficient(B,pr):
    P = prod(pr)
    M = P*P
    R = prod(F(p+1,p) for p in pr)
    A = prod(F(2*p-1,p) for p in pr)
    C = prod(1+F(p-1,p*p) for p in pr)
    return 0<B<=M and R*B*B>2**len(pr)*P*(2*B*A+M*C)


def control():
    pr = (11,19)
    M = prod(pr)**2
    B = next(b for b in range(1,M+1) if sufficient(b,pr))
    assert 2*B<M and not sufficient(B-1,pr)
    a,r = 128,2026
    assert gcd(a*r,M)==1
    V = {(7+a*v)**2%M:v for v in range(1-B,B)}
    u,v = next((u,V[(r-(3+a*u)**2)%M]) for u in range(1-B,B)
               if (r-(3+a*u)**2)%M in V)
    assert max(abs(u),abs(v))<B
    assert ((3+a*u)**2+(7+a*v)**2-r)%M==0
    for p in (3,7):
        m = p*p
        for r in (1,2,m-1):
            Q = [(x,y) for x,y in product(range(m),repeat=2)
                 if (x*x+y*y-r)%m==0]
            assert len(Q)==p*(p+1)
            for h,k in product(range(m),repeat=2):
                if h%p==k%p==0:
                    continue
                C = Counter((h*x+k*y)%m for x,y in Q)
                dropped = sum(min(C[i+j*p] for j in range(p)) for i in range(p))
                assert len(Q)-p*dropped<=2*p
    print('PASS triangular Fourier control B, u, v:',B,u,v)


if __name__ == '__main__':
    fixture()
    control()
