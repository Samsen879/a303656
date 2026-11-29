from itertools import product
from math import lcm, prod


def factor(t):
    out = {}
    p = 2
    while p*p <= t:
        while t%p==0:
            out[p] = out.get(p,0)+1
            t //= p
        p += 1
    if t>1:
        out[t] = 1
    return out


def vp(t,p):
    assert t != 0
    e = 0
    while t%p==0:
        e += 1
        t //= p
    return e


def ok(r,p,e):
    r %= p**e
    if not r or p%4==1:
        return True
    j = vp(r,p)
    if p==2:
        return e-j==1 or (r>>j)%4==1
    return j%2==0


def label_ok(a,c,d,E):
    return all(ok(a-pow(3,c,p**e)-pow(5,d,p**e),p,e) for p,e in E.items())


def order(a,p,e):
    m = p**e
    t = (p-1)*p**(e-1)
    for q in factor(p-1).keys()|{p}:
        while t%q==0 and pow(a,t//q,m)==1:
            t //= q
    assert pow(a,t,m)==1
    return t


def data(E):
    E = {p:e for p,e in E.items() if e>=2 and (p==2 or p%4==3)}
    L = lcm(2,*(order(5,p,1) for p in E if p!=2))
    s,k = {},{}
    for p,e in E.items():
        b = p
        while pow(5,L,b)==1:
            b *= p
        s[p] = vp(b,p)-1
        assert s[p]>=1+(p==2)
        k[p] = max(0,min(e-s[p],1 if p!=2 and s[p]%2==0 else 2))
    T = {p:min(e,s[p]) for p,e in E.items()}
    C = T.get(3,0)+lcm(*(order(3,p,e) for p,e in T.items() if p!=3))
    D = L*prod(p**h for p,h in k.items())
    return E,T,L,s,k,C,D


def crt(R,M):
    P = prod(M)
    return sum(a*(P//m)*pow(P//m,-1,m) for a,m in zip(R,M,strict=True))%P


def lift(a,c,d,E):
    F,T,L,s,k,C,D = data(E)
    assert label_ok(a,c,d,T)
    q = T.get(3,0)
    if c>=q:
        c = q+(c-q)%(C-q)
    d %= L
    rs,mods = [],[]
    for p,e in F.items():
        h = k[p]
        if not h:
            continue
        prec = s[p]+h
        m = p**prec
        for u in range(p**h):
            r = (a-pow(3,c,m)-pow(5,d+L*u,m))%m
            fixed = r and (p!=2 or vp(r,2)+2<=prec)
            if (prec==e or fixed) and ok(r,p,prec):
                rs.append(u)
                mods.append(p**h)
                break
        else:
            raise AssertionError((a,c,d,p,e))
    d += L*crt(rs,mods)
    assert 0<=c<C and 0<=d<D
    assert all(label_ok(a,c,d+j*D,E) for j in range(3))
    return c,d


def square2(r,e):
    R = {1}
    for k in range(1,e):
        R = {u for t in R for u in (t,t+2**k)
             if (u*u-r)%2**(k+1)==0}
    return min(R)


def coordinates(r,p,e):
    m = p**e
    r %= m
    assert ok(r,p,e)
    if not r:
        return 0,0
    if p%4==1:
        i = next(x for x in range(1,p) if x*x%p==p-1)
        b = p
        for _ in range(e-1):
            i += b*((-1-i*i)//b*pow(2*i,-1,p)%p)
            b *= p
        return (r+1)*pow(2,-1,m)%m,(r-1)*pow(2*i,-1,m)%m
    v = vp(r,p)
    t = r//p**v
    k = e-v
    if p==2:
        y = 2 if k>=3 and t%8==5 else 0
        x = square2(t-y*y,k)
        for _ in range(v):
            x,y = x-y,x+y
        return x%m,y%m
    Q = {i*i%p:i for i in range(p)}
    x,y = next((Q[(t-b*b)%p],b) for b in range(p)
               if Q.get((t-b*b)%p,0))
    b = p
    for _ in range(k-1):
        x += b*((t-x*x-y*y)//b*pow(2*x,-1,p)%p)
        b *= p
    return x*p**(v//2)%m,y*p**(v//2)%m


def point(a,H,E):
    P = [p**e for p,e in E.items()]
    Z = [coordinates(a-H,p,e) for p,e in E.items()]
    M = prod(P)
    x,y = (crt([z[i] for z in Z],P) for i in range(2))
    x,y = min(x,M-x),min(y,M-y)
    n = H+x*x+y*y
    assert n%M==a%M
    return n,x,y


def powers(p,H):
    L = [1]
    while L[-1]*p<=H:
        L.append(L[-1]*p)
    return L


def local_labels(a,E,H):
    return sorted((x+y,c,d) for (c,x),(d,y) in
                  product(enumerate(powers(3,H)),enumerate(powers(5,H)))
                  if x+y<=H and label_ok(a,c,d,E))


def refine(a,H,E):
    S = sorted({h for h,_,_ in local_labels(a,E,H)})
    assert S and S[-1]==H
    Q,r,m = {},[a],[prod(p**e for p,e in E.items())]
    q = 3
    for h in S[:-1]:
        while q in E or (H-h)%q==0 or factor(q)!={q:1}:
            q += 4
        Q[q] = h
        r.append(h+q)
        m.append(q*q)
        q += 4
    F = E | {p:2 for p in Q}
    z = crt(r,m)
    n,x,y = point(z,H,F)
    assert n%m[0]==a%m[0]
    assert all(vp(n-h,p)==1 for p,h in Q.items())
    assert {h for h,_,_ in local_labels(z,F,H)}=={H}
    return n,x,y,Q


def controls():
    N = 16105990
    E = {2:11,3:4,**{p:2 for p in (7,11,31,43,59,79,239,251,283,379,383)}}
    U = prod(p**e for p,e in E.items())
    F,T,L,s,k,C,D = data(E)
    H,J = 531446,609566
    assert H==3**12+5 and J==3**12+5**7
    assert N==H+1340**2+3712**2
    assert local_labels(N,E,J)==[(H,12,1),(J,12,7)]
    assert local_labels(N,T,2)==[(2,0,0)]
    assert (L,C,D,prod(p**e for p,e in T.items()))==(
        60410272650,2718462269252,122092790889378492058985986476600,
        594191665537488294473736)
    c,d = lift(N,0,0,E)
    assert c==0
    n,x,y,Q = refine(N,J,E)
    assert Q=={19:H} and n>J and n%U==N and vp(n-H,19)==1
    assert n==x*x+y*y+J
    print('R89 local minima',H,J,'shallow',2)
    print('L,C,D',L,C,D,'repair (c,d)',(c,d))
    print('larger exact minimum: n,x,y',n,x,y)


def stress():
    for p,k in ((2,7),(3,4),(5,3),(7,3),(13,2)):
        for e in range(1,k+1):
            m = p**e
            Q = {i*i%m for i in range(m)}
            S = {(x+y)%m for x in Q for y in Q}
            assert S=={r for r in range(m) if ok(r,p,e)}
            for r in S:
                x,y = coordinates(r,p,e)
                assert (x*x+y*y-r)%m==0
    run = 0
    for E in ({2:8},{3:6},{7:5},{2:6,3:5,7:4},{7:4,43:5},{2:5,11:4,13:2}):
        _,T,*_ = data(E)
        for a,c,d in product(range(25),range(5),range(5)):
            if label_ok(a,c,d,T):
                lift(a,c,d,E)
                run += 1
    for e in (2,10,40,102):
        a = 2+7**(e-1)
        assert local_labels(2,{7:e},4)[0]==(2,0,0)
        assert local_labels(a,{7:e},4)==[(4,1,0)]
        assert (a-2)%7**(e-1)==0
    assert max(local_labels(a,{2:6},8)[0][0] for a in range(64))==8
    assert local_labels(50,{2:6},8)==[(8,1,1)]
    print('PASS finite norm coordinates and',run,'lifts')


if __name__=='__main__':
    stress()
    controls()
