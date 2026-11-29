from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

def order(b, p):
    assert p % 4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
    n = (p-1)//2
    v, d = n, 2
    while d*d <= v:
        if v%d == 0:
            while v%d == 0:
                v //= d
            while n%d == 0 and pow(b,n//d,p) == 1:
                n //= d
        d += 1
    if v > 1:
        while n%v == 0 and pow(b,n//v,p) == 1:
            n //= v
    assert pow(b,n,p) == 1
    return n

def axes(p,kx,ky,e=1):
    out = []
    for b,k in ((9,kx),(25,ky)):
        n = order(pow(b,k,p),p)
        if e == 2 and pow(b,k*n,p*p) != 1:
            n *= p
        out.append(n)
    return tuple(out)

def h(kx,ky,i,j,p):
    return (pow(9,kx*i,p)+pow(25,ky*j,p))%p

def endpoint(kx,ky,rows):
    omega = lcm(*(n for p,a in rows for n in axes(p,1,1,2)))
    m = 4*kx*ky*omega
    assert 9**5 < 25**4 and 5 < 9
    for p,a in rows:
        hp = h(1,1,m,m,p*p)
        assert hp == 2
        assert (hp-a)%p or (hp-a)%(p*p) == 0
    return m

def effective(kx,ky,rows):
    T = tuple(lcm(*(axes(p,kx,ky)[j] for p,a in rows)) for j in range(2))
    desc = []
    for p,a in rows:
        lo,hi = axes(p,kx,ky),axes(p,kx,ky,2)
        free = any(t%r for t,r in zip(T,hi))
        desc.append((p,a,free,lo if free else hi))
    return T,desc

def sample(desc,kx,ky):
    X,Y = (lcm(*(r[j] for p,a,free,r in desc)) for j in range(2))
    den = prod(p for p,a,free,r in desc if free)
    n = 0
    for i,j in product(range(X),range(Y)):
        w = 1
        for p,a,free,r in desc:
            if free:
                w *= 1 if h(kx,ky,i,j,p)==a%p else p
            else:
                d = (h(kx,ky,i,j,p*p)-a)%(p*p)
                if d and d%p == 0:
                    w = 0
        n += w
    return F(n,X*Y*den),(X,Y)

def lines(p,Lx,Ly,kx,ky,target,ar,Dx,Dy):
    W = Counter()
    dx = (pow(9,kx*Lx,p*p)-1)//p
    dy = (pow(25,ky*Ly,p*p)-1)//p
    assert dx and dy and gcd(Lx*Ly,p)==1
    for i,j in product(range(Lx),range(Ly)):
        w = prod(1 if h(kx,ky,i,j,r)==a%r else r for r,a in ar)
        X,Y = pow(9,kx*i,p*p),pow(25,ky*j,p*p)
        u,v = i%Dx,j%Dy
        if (target-X-Y)%p:
            W[u,v,None] += w
            continue
        a = X*dx*pow(Lx,-1,p)%p
        b = Y*dy*pow(Ly,-1,p)%p
        c = ((target-X-Y)//p+a*i+b*j)%p
        z = pow(a,-1,p)
        W[u,v,(a*z%p,b*z%p,c*z%p)] += w
    return W

def join(p,Lx,Ly,kx,ky,target,ar,br,Dx,Dy):
    W = lines(p,Lx,Ly,kx,ky,target,ar,Dx,Dy)
    A,B = prod(r for r,a in ar),prod(r for r,a in br)

    def point(u,v,x,y):
        i = u+Dx*((x-u)*pow(Dx,-1,p)%p)
        j = v+Dy*((y-v)*pow(Dy,-1,p)%p)
        return prod(1 if h(kx,ky,i,j,r)==a%r else r for r,a in br)

    V = {(u,v):[[point(u,v,x,y) for y in range(p)] for x in range(p)]
         for u,v in product(range(Dx),range(Dy))}
    totals = {key:sum(map(sum,tab)) for key,tab in V.items()}
    crossed = alone = 0
    by_anc = Counter()
    for (u,v,line),w in W.items():
        if line is None:
            value,count = totals[u,v],p*p
        else:
            a,b,c = line
            tab = V[u,v]
            inv = pow(b,-1,p)
            value = sum(tab[x][(c-a*x)*inv%p] for x in range(p))
            count = p
        crossed += w*value
        alone += w*count
        by_anc[u,v] += w*count
    den = Lx*Ly*p*p
    return (F(alone,den*A),F(sum(totals.values()),Dx*Dy*p*p*B),
            F(crossed,den*A*B),
            F(sum(n*totals[k] for k,n in by_anc.items()),den*A*B*p*p),
            len(W))

def literal_low(kx,ky,p,ar,br,target,X,Y):
    # Independent enumeration of the lower-order rectangle.
    A,B = prod(r for r,a in ar),prod(r for r,a in br)
    table = [(r,a%r,[pow(9,kx*i,r) for i in range(X)],
                     [pow(25,ky*j,r) for j in range(Y)]) for r,a in ar+br]
    U = [pow(9,kx*i,p*p) for i in range(X)]
    V = [pow(25,ky*j,p*p) for j in range(Y)]
    nA=nB=nJ=0
    for i,j in product(range(X),range(Y)):
        w = [1 if (a[i]+b[j])%r==c else r for r,c,a,b in table]
        aa,bb = prod(w[:len(ar)]),prod(w[len(ar):])
        z = (U[i]+V[j]-target)%(p*p)
        if z and z%p == 0:
            aa = 0
        nA += aa
        nB += bb
        nJ += aa*bb
    return F(nA,X*Y*A),F(nB,X*Y*B),F(nJ,X*Y*A*B)

kx=ky=5
ar,br = [(331,54)],[(47,2),(139,3)]
for target,delta in ((114,-55442),(528,57488)):
    rows = [(23,target)]+ar+br
    assert endpoint(kx,ky,rows)==820639528500
    T,desc = effective(kx,ky,rows)
    assert T==(759,759)
    assert [item[2] for item in desc]==[False,True,True,True]
    a,b,c,baseline,keys = join(23,33,33,kx,ky,target,ar,br,3,3)
    assert (a,b,baseline,keys)==(F(238393,251229),F(438313,450777),
                               F(34830798043,37749418311),63)
    assert c-baseline==F(delta,1254512391)
    assert literal_low(kx,ky,23,ar,br,target,*T)==(a,b,c)
    print("Coupled",target,c,c-baseline,keys)

kx,ky=183,6771
ar,br = [(23,22),(67,54)],[(5107,2),(8419,408)]
assert h(kx,ky,1,0,8419)==408
assert endpoint(kx,ky,ar+br)==24458983265464976230596
T,desc = effective(kx,ky,ar+br)
raw = [tuple(lcm(*(axes(p,kx,ky,2)[j] for p,a in rows))
             for j in range(2)) for rows in (ar,br)]
assert tuple(map(gcd,*raw))==(23,1)
a,LA = sample(desc[:2],kx,ky)
b,LB = sample(desc[2:],kx,ky)
c,_ = sample(desc,kx,ky)
assert (LA,LB)==((11,11),(23,1))
assert (a,b,c)==(F(15595,16951),F(39257653,42995833),
                   F(612223098535,728822365183))
assert c==a*b
print("Separated",a,b,c)

# Literal two-prime-square oracle on a smaller native packet.
rows = [(7,3),(43,6)]
T,desc = effective(1,1,rows)
P = lcm(*(n for p,a in rows for n in axes(p,1,1,2)))
assert (P,T,endpoint(1,1,rows))==(903,(21,21),3612)
X = [[pow(9,i,p*p) for i in range(P)] for p,a in rows]
Y = [[pow(25,i,p*p) for i in range(P)] for p,a in rows]
def rejected(i,j,k):
    p,a = rows[k]
    z = (X[k][i]+Y[k][j]-a)%(p*p)
    return z and z%p==0

n = sum(not rejected(i,j,0) and not rejected(i,j,1)
        for i,j in product(range(P),repeat=2))
assert n==645645 and F(n,P*P)==sample(desc,1,1)[0]
print("Literal square oracle",P,n,F(n,P*P))
