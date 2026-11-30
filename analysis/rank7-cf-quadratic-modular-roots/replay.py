from math import gcd, isqrt

def lift(a,p,E,r):
    assert r%p and (a-r*r)%p==0
    m,u = p,pow(2*r,-1,p)
    for _ in range(1,E):
        r += m*((a-r*r)//m*u % p)
        m *= p
    assert (a-r*r)%m==0
    return r

def fs(n,m,a,b):
    ans=0
    while True:
        q,a = divmod(a,m)
        z,b = divmod(b,m)
        ans += q*n*(n-1)//2+z*n
        v = a*n+b
        if v<m:
            return ans
        n,b = divmod(v,m)
        m,a = a,m

def pieces(L,H,Q):
    assert L<=H
    if H-L+1>=Q:
        return [(0,Q-1)]
    a,b = L%Q,H%Q
    return [(a,b)] if a<=b else [(a,Q-1),(0,b)]

def indices(T,M,a,b,intervals):
    def count(k):
        return sum(fs(k,M,a,b+M-L)-fs(k,M,a,b+M-1-H)
                   for L,H in intervals)
    total = count(T)
    out,stack = [],[(0,T,0,total)]
    while stack:
        lo,hi,left,right = stack.pop()
        if left==right:
            continue
        if hi==lo+1:
            assert right==left+1
            out.append(lo)
            continue
        mid = (lo+hi)//2
        c = count(mid)
        stack.extend([(mid,hi,c,right),(lo,mid,left,c)])
    assert len(out)==total
    return out

def convergents(a,b):
    p0,p1,q0,q1 = 0,1,1,0
    while b:
        k,r = divmod(a,b)
        p0,p1,q0,q1 = p1,k*p1+p0,q1,k*q1+q0
        yield p1,q1
        a,b = b,r

def setup(n,x,d,T,e):
    m = 3**e
    Q = m**3
    assert d%m==0 and 0<x<=x+(T-1)*d<=isqrt(n)
    u = lift(n-x*x,3,3*e,1)
    B = -x*d*pow(u,-1,Q)%Q
    D = -(d*d+B*B)*pow(2*u,-1,Q)%Q
    assert B%m==0 and D%(m*m)==0
    A = n-(x+(T-1)*d)**2
    L = isqrt(A)+(isqrt(A)**2!=A)
    H = isqrt(n-x*x)
    assert H<Q
    return Q,u,B,D,L,H

def batch(n,x,d,T,e):
    Q,u,B,D,L,H = setup(n,x,d,T,e)
    width,q,c = min(
        (q*(H-L)+abs(q*D-a*Q)*(T-1)**2,q,q*D-a*Q)
        for a,q in convergents(D,Q) if q*H<Q and gcd(q,Q)==1
    )
    assert width+1<Q
    seen,hits = [],[]
    for s in (1,-1):
        tail = s*c*(T-1)**2
        box = pieces(q*L-max(0,tail),q*H-min(0,tail),Q)
        js = indices(T,Q,s*q*B,s*q*u,box)
        seen.append(len(js))
        for j in js:
            X,Y = x+d*j,s*(u+B*j+D*j*j)%Q
            if L<=Y<=H:
                assert (X*X+Y*Y-n)%Q==0
                hits.append((X,Y))
    return q,seen,hits

# 独立小控件覆盖循环区间、负截距和闭端点。
for M in range(2,20):
    for a,b in ((-7,11),(0,-3),(4,2)):
        for lo,hi in ((-2,0),(M-1,M+1),(0,M-1)):
            assert indices(35,M,a,b,pieces(lo,hi,M)) == [
                j for j in range(35)
                if ((a*j+b-lo)%M)<=min(M-1,hi-lo)
            ]

N = 3**540+5**270+7986363-3**113-5**200
C,rem = divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
n = 39929*C
R,T = isqrt(n),1<<20

def start(e,a5):
    m = 3**e
    d = 125*m
    a = 3+m*((a5-3)*pow(m,-1,125)%125)
    x = R-(R-a)%d-(T-1)*d
    assert R-d*T+1<=x<R-d*T+1+d
    assert x+(T-1)*d<=R<x+T*d
    assert x%m==3 and x%125==a5
    return x,d

bins = [a for a in range(125) if (n-a*a)%125 in (25,100)]
assert bins==[1,26,99,124]
for a5,want in zip(bins,([0,0],[0,1],[1,1],[1,0])):
    x,d = start(78,a5)
    Q,u,B,D,L,H = setup(n,x,d,T,78)
    assert H-L+1>=125*3**156
    q,seen,hits = batch(n,x,d,T,78)
    assert q==2986521017845964519 and seen==want and not hits
    print("literal",a5,seen,len(hits))

# 同模真、假对照。改变目标，保留 x 进程和二次模根。
x,d = start(60,1)
Q,u,B,D,L,H = setup(n,x,d,T,60)
j = 149636
X,Y = x+d*j,-(u+B*j+D*j*j)%Q
assert L<=Y<=H and Y%5==0 and Y%25
npos = X*X+Y*Y
assert npos>n and (npos-n)%(125*Q)==0
assert isqrt(n-X*X)**2!=n-X*X and npos-X*X==Y*Y
assert setup(npos,x,d,T,60)[:4]==(Q,u,B,D)
print("same modulus, true and false",j)
