from math import isqrt

def ceil_sqrt(z):
    r = isqrt(z)
    return r + (r*r != z)

def lift(n,p,e,r):
    assert (n-r*r)%p == 0 and r%p
    m,d = p,pow(2*r,-1,p)
    for _ in range(1,e):
        r += m*((n-r*r)//m*d % p)
        m *= p
    assert (n-r*r)%m == 0
    return r

def floor_sum(n,m,a,b):
    total = 0
    while True:
        q,a = divmod(a,m)
        total += q*n*(n-1)//2
        q,b = divmod(b,m)
        total += q*n
        w = a*n+b
        if w < m:
            return total
        n,b = divmod(w,m)
        a,m = m,a

def positions(T,M,a,b,L,H):
    assert 0 <= L <= H < M
    def prefix(k):
        return (floor_sum(k,M,a,b+M-L)
                - floor_sum(k,M,a,b+M-1-H))
    count = prefix(T)
    stack, out = [(0,T,0,count)], []
    while stack:
        lo,hi,left,right = stack.pop()
        if left == right:
            continue
        if hi == lo+1:
            assert right == left+1
            out.append(lo)
            continue
        mid = (lo+hi)//2
        c = prefix(mid)
        stack.append((mid,hi,c,right))
        stack.append((lo,mid,left,c))
    assert len(out)==count
    return out

def verify(n,x,d,T,p,e,r):
    m = p**e
    Xlast = x+(T-1)*d
    assert d%m==0 and 0<=x<=Xlast<=isqrt(n)
    M = m*m
    y0 = lift(n-x*x,p,2*e,r)
    a = -x*d*pow(y0,-1,M) % M
    assert a%m==0 and (2*y0*a+2*x*d)%M==0
    L,H = ceil_sqrt(n-Xlast*Xlast),isqrt(n-x*x)
    assert H<M
    if L>H:
        return (0,0),set()
    counts,hits = [],set()
    for s in (1,-1):
        js = positions(T,M,s*a,s*y0,L,H)
        counts.append(len(js))
        for j in js:
            X,Y = x+j*d,s*(a*j+y0)%M
            assert L<=Y<=H and (X*X+Y*Y-n)%M==0
            if X*X+Y*Y==n:
                hits.add((X,Y))
    return tuple(counts),hits

# 独立小控件，包含负斜率、负截距与闭端点。
for M in range(2,10):
    for a in (-13,0,5):
        for b in (-9,0,14):
            for L in range(M):
                H=(L+M-1)//2
                assert positions(25,M,a,b,L,H)==[
                    j for j in range(25) if L<=(a*j+b)%M<=H]

N = 3**540+5**270+7986363-3**113-5**200
C,rem = divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
n = 39929*C
R = isqrt(n)
p,e,T = 3,105,1<<24
m = p**e
d = 125*m
bins = [r for r in range(125) if (n-r*r)%125 in (25,100)]
assert bins==[1,26,99,124] and R-d*T+1>0

starts=[]
for r in bins:
    a = 3+m*((r-3)*pow(m,-1,125)%125)
    x = R-(R-a)%d-(T-1)*d
    assert R-d*T+1<=x<R-d*T+1+d
    assert x+(T-1)*d<=R<x+T*d and x%m==3 and x%125==r
    counts,hits = verify(n,x,d,T,p,e,1)
    assert counts==(5,5) and not hits
    starts.append(x)
    print("literal",r,counts,len(hits))

# 改变 n，在同一进程的真实右端造整数正控。
x = starts[0]
X = x+(T-1)*d
a = n-X*X
Y = next(y for y in range(ceil_sqrt(a),ceil_sqrt(a)+375)
         if y*y%125==a%125 and y%3)
npos = X*X+Y*Y
assert npos>n and isqrt(npos)==R and npos%125==n%125
assert Y%5==0 and Y%25 and X%m==3
counts,hits = verify(npos,x,d,T,p,e,Y%3)
assert counts==(5,3) and hits=={(X,Y)}
print("positive",counts,len(hits))
