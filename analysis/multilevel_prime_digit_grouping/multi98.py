from fractions import Fraction as F
from itertools import product
from math import lcm, prod


def vp(x,p,e):
    if x%p**e == 0:
        return e
    j = 0
    while x%p == 0:
        x //= p
        j += 1
    return j


def keep(x,p,e):
    v = vp(x,p,e)
    return v==e or v%2==0


def gamma(p,depth):
    E = depth-depth%2
    if not E:
        return (F(1),)+(F(0),)*depth
    G = [F(p,p+1)+F(1,(p+1)*p**E)]
    G += [(F((-1)**k,p**(k-1))+F(1,p**E))/(p+1)
          for k in range(1,E+1)]
    G.append(F(0))
    B = G[0]**2-G[1]**2
    out = (F(1),)+tuple(p**j*(G[j]**2-G[j+1]**2)/B for j in range(1,E+1))
    assert all(0<out[j]<=F(3,p**j) for j in range(1,E+1))
    return out+(F(0),)*(depth-E)


def literal_row(H,p,e):
    M = p**e
    good = [keep(x,p,e) for x in range(M)]
    legal = [a for a in range(M) if good[(a-H)%M]]
    T = [sum(good[(a-h)%M] for a in legal) for h in range(M)]
    return T,T[(H+1)%M]


def period(b,m,start):
    x = pow(b,start,m)
    for j in range(1,m+1):
        if pow(b,start+j,m)==x:
            return j
    raise AssertionError((b,m,start))


def core(H,P,shallow=False):
    # Deterministic row modulus 121. P consists of (outer prime, depth).
    R = 121*prod(p**k for p,k in P)
    n = lcm(5,*(period(3,p,4) for p,k in P))
    m = lcm(55,*(period(5,p,0) for p,k in P))
    t = []
    for p,k in P:
        s3 = k if p==3 else vp(pow(3,n,p**k)-1,p,k)
        s5 = vp(pow(5,m,p**k)-1,p,k)
        t.append(min(s3,s5))
    G = [gamma(p,k) for p,k in P]
    values = []
    for (p,k),s,g in zip(P,t,G):
        if shallow and p==3 and len(P)>1:
            s=1
        values.append([sum(g[j]*F(1,p**max(0,j-s))
                           for j in range(1,k+1) if min(j,s)<=z)
                       for z in range(k+1)])
    A = [pow(3,c+4,R) for c in range(n)]
    B = [pow(5,d,R) for d in range(m)]
    T = [F(0)]*121
    r = prod(p for p,k in P)
    for x,y in product(A,B):
        h = x+y
        if (H-h)%r==0:
            T[h%121] += prod(V[vp(H-h,p,k)] for (p,k),V in zip(P,values))
    return [z/(n*m) for z in T],(n,m,tuple(t))


def histogram(H):
    U,A = literal_row(H,3,4)
    V,B = literal_row(H,7,2)
    N = lcm(period(3,49,4),5)
    M = lcm(period(5,81,0),period(5,49,0),55)
    assert (N,M)==(210,20790)
    X = [(pow(3,c+4,49),pow(3,c+4,121)) for c in range(N)]
    T = [0]*121
    for d in range(M):
        v,y,z = pow(5,d,81),pow(5,d,49),pow(5,d,121)
        f = U[v]
        for x,u in X:
            T[(u+z)%121] += f*V[(x+y)%49]
    return [F(x,A*B*N*M) for x in T]


def optimize(H,T):
    return min((sum(w for h,w in enumerate(T) if keep(a-h,11,2)),a)
               for a in range(121) if keep(a-H,11,2))


def composed(H,expect):
    assert pow(3,20790,49*121)==pow(5,20790,81*49*121)==1
    P = ((),((3,4),),((7,2),),((3,4),(7,2)))
    G = [core(H,p) for p in P]
    assert [dims for _,dims in G]==[
        (5,55,()),(5,110,(1,)),(30,330,(1,)),(30,330,(2,1))]
    joined = list(map(sum,zip(*(T for T,dims in G))))
    exact = histogram(H)
    assert joined==exact
    bad = list(map(sum,zip(*(T for T,dims in G[:-1]),core(H,P[-1],True)[0])))
    good,wrong = optimize(H,exact),optimize(H,bad)
    assert (good,wrong)==expect
    assert good[0]-wrong[0]==(F(343,2252745) if H==106 else 0)
    print('mixed H',H,'exact',good,'premature',wrong)


def anchors():
    # Common low 19 hit, but the shared third ternary digit varies.
    H = 3**58+5**54
    assert H%81==1 and H%19==82%19
    cells = ((4,0),(9,6),(13,12))
    assert pow(5,18,27)==1 and pow(5,18,81)!=1
    rho=[]
    for c,d in cells:
        assert (H-3**c-5**d)%19==0
        assert (H-3**c-5**d)%9==0
        rho.append(int((H-3**c-5**d)%27==0))
    assert rho==[1,0,0]
    Q = 3**4
    for (c,d),hit in zip(cells,rho):
        assert 3**(c+36)+5**(d+36)<H
        assert sum((H-pow(3,c+18*i,Q)-pow(5,d+18*j,Q))%Q==0
                   for i,j in product(range(3),repeat=2))==3*hit
    # Same positive native H, a missed hit and a false hit at the cube.
    H = 3**310+5**294
    P = 7**3
    data=[]
    for t in (2,44):
        h = 3**(4+6*t)+1
        affine = 82+7*45*t
        assert h<H and (H-h)%49==0
        data.append((h%P,affine%P))
    assert H%P==222 and data==[(222,26),(75,222)]
    print('shared cube probabilities',rho,'actual/affine residues',data)


def check_rows():
    for p,E in ((3,1),(3,2),(3,3),(3,4),(3,5),(3,6),
                (7,2),(7,3),(7,4),(11,4)):
        M = p**E
        good = [keep(x,p,E) for x in range(M)]
        legal = [i for i,v in enumerate(good) if v]
        def corr(d):
            return sum(good[(x-d)%M] for x in legal)
        g,B = gamma(p,E),corr(1)
        for j in range(E+1):
            assert F(corr(p**j),B)==F(corr(2*p**j),B)==sum(g[:j+1])
    assert gamma(7,4)==tuple(F(x,1801) for x in (1801,257,37,5,1))
    assert gamma(7,3)==tuple(F(x,37) for x in (37,5,1,0))


if __name__=='__main__':
    check_rows()
    anchors()
    exact = (F(2416736,2252745),2)
    composed(3**4+1,(exact,exact))
    composed(3**4+5**2,((F(2414279,2252745),2),(F(2413936,2252745),2)))
