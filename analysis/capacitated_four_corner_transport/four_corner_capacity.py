from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm

C = 443
P, Q = (1847,2939,3407), (647,1259,2687)
PS = (C,)+P+Q
PREFIX = ((315,35),(11,11),(23,23),(29,29))
L, R = 13,17
GRID = (L*R)**2

def cycle(a,p):
    x,out = a,[1]
    while x != 1:
        out.append(x)
        x = x*a%p
    return out

D = {}
for p in PS:
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    A,B = cycle(pow(3,16,p),p),cycle(pow(5,144,p),p)
    assert all(gcd(len(A),a)==gcd(len(B),b)==1 for a,b in PREFIX)
    D[p] = A,{x:j for j,x in enumerate(B)}

def orders(p):
    return tuple(map(len,D[p]))

for p,q in combinations(PS,2):
    shared = (L if p in (C,)+P and q in (C,)+P else
              R if p in (C,)+Q and q in (C,)+Q else 1)
    assert all(shared%gcd(a,b)==0 for a,b in zip(orders(p),orders(q)))
assert orders(C)==(L*R,L*R)

def branch(n,rows,z):
    out = [F(1)]*(z*z)
    for p in rows:
        A,B = D[p]
        g,h = gcd(len(A),z),gcd(len(B),z)
        den = len(A)*len(B)//(g*h)
        hits = Counter()
        for i,x in enumerate(A):
            j = B.get((n-x)%p)
            if j is not None:
                hits[i%g,j%h] += 1
        for s in range(z):
            for t in range(z):
                out[z*s+t] *= 1+F(1,p)-F(hits[s%g,t%h],den)
    return out

def data(n):
    X,Y = branch(n,P,L),branch(n,Q,R)
    A,B = D[C]
    hits = [(L*(i%L)+j%L,R*(i%R)+j%R) for i,a in enumerate(A)
            if (j:=B.get((n-a)%C)) is not None]
    assert len(set(hits))==len(hits)
    rows,cols = Counter(i for i,j in hits),Counter(j for i,j in hits)
    A = sorted((X[i],d,i) for i,d in rows.items())
    B = sorted((Y[j],d,j) for j,d in cols.items())
    dx = lcm(*(w.denominator for w,d,i in A))
    dy = lcm(*(w.denominator for w,d,j in B))
    x,y = [int(w*dx) for w,d,i in A],[int(w*dy) for w,d,j in B]
    ix = {i:x[k] for k,(_,_,i) in enumerate(A)}
    iy = {j:y[k] for k,(_,_,j) in enumerate(B)}
    den = dx*dy*GRID
    actual = F(sum(ix[i]*iy[j] for i,j in hits),den)
    return (x,y,[d for w,d,i in A],[d for w,d,j in B],den,actual,
            (dx,dy,sum(X)/len(X),sum(Y)/len(Y)))

def clips(degrees,limit):
    out = [[0]*(limit+1)]
    for d in degrees:
        out.append([v+min(d,k) for k,v in enumerate(out[-1])])
    return out

def cell(f,i,j):
    return f[i][j]-f[i+1][j]-f[i][j+1]+f[i+1][j+1]

def envelope(x,y,r,c):
    m,n = len(x),len(y)
    mass = sum(r)
    assert mass==sum(c)
    A,B = clips(r,n),clips(c,m)
    rs = [mass-sum(r[:i]) for i in range(m+1)]
    cs = [mass-sum(c[:j]) for j in range(n+1)]
    oldlo = [[max(0,a+b-mass) for b in cs] for a in rs]
    oldhi = [[min(a,b) for b in cs] for a in rs]
    lo,hi = [z[:] for z in oldlo],[z[:] for z in oldhi]
    for i in range(1,m):
        for j in range(1,n):
            a,b = rs[i],cs[j]
            u11 = min(A[m][n-j]-A[i][n-j],B[n][m-i]-B[j][m-i])
            u10 = min(A[m][j]-A[i][j],B[j][m-i])
            u01 = min(A[i][n-j],B[n][i]-B[j][i])
            u00 = min(A[i][j],B[j][i])
            lo[i][j] = max(lo[i][j],a-u10,b-u01)
            hi[i][j] = min(hi[i][j],u11-mass+mass,u00-mass+a+b)
            assert lo[i][j]<=hi[i][j]
    w = {(i,j):(x[i]-x[i-1])*(y[j]-y[j-1])
         for i in range(1,m) for j in range(1,n)}
    base = (x[0]*sum(t*d for t,d in zip(y,c))
            +y[0]*sum(t*d for t,d in zip(x,r))-x[0]*y[0]*mass)

    def obj(f):
        return base+sum(value*f[i][j] for (i,j),value in w.items())

    def witness(f,upper):
        best = (0,None)
        for i in range(m):
            for j in range(n):
                d = cell(f,i,j)
                if 0<=d<=1:
                    continue
                diag = ((i,j),(i+1,j+1))
                anti = ((i,j+1),(i+1,j))
                vertices = diag if (d>1)==upper else anti
                gain = min(w[k] for k in vertices if k in w)*max(d-1,-d)
                if gain>best[0]:
                    best = (gain,(i,j,d))
        return best

    return (tuple(map(obj,(oldlo,lo,hi,oldhi))),
            witness(lo,False),witness(hi,True),(oldlo,oldhi))

def band(x):
    k = (x*10**15).__floor__()
    return k,k+1

for n in (32843,33059):
    x,y,r,c,den,actual,extra = data(n)
    (l0,l,h,h0),low,high,prefix = envelope(x,y,r,c)
    ll,hh = l+low[0],h-high[0]
    assert F(ll,den)<=actual<=F(hh,den)
    print(n,len(x),len(y),sum(r))
    print("rectangle",band(F(l-l0,den)),band(F(h0-h,den)))
    print("coupled",low[1],band(F(low[0],den)),high[1],band(F(high[0],den)))
    if n!=32843:
        continue
    assert l==l0 and h==h0 and low[0]>0 and high[0]>0
    edits = (((25,64),(52,31),(70,16)),((1,1),(23,24),(25,27)))
    for k in (0,1):
        f = [row[:] for row in prefix[k]]
        for i,j in edits[k]:
            f[i][j] += 1 if k==0 else -1
        mat = [[cell(f,i,j) for j in range(len(c))] for i in range(len(r))]
        assert all(a in (0,1) for row in mat for a in row)
        assert list(map(sum,mat))==r and list(map(sum,zip(*mat)))==c
        val = sum(a*x[i]*y[j] for i,row in enumerate(mat)
                  for j,a in enumerate(row))
        assert val==(ll,hh)[k]
    print("sharp width",band(F(hh-ll,den)))

    dx,dy,ex,ey = extra
    u,v = [F(a,dx)/ex-1 for a in x],[F(b,dy)/ey-1 for b in y]
    def weighted(z,counts):
        return sum(a*d for a,d in zip(z,counts))/GRID
    mu = F(sum(r),GRID)
    m = 1+F(1,C)-mu
    a,b = weighted(u,r),weighted(v,c)
    rad2 = ((ex*ey)**2*(1+mu/m)**2
            *weighted([a*a for a in u],r)*weighted([b*b for b in v],c))
    center = ex*ey*(m-a)*(m-b)/m
    bg = (1+F(1,C))*ex*ey
    assert all((bg-F(z,den)-center)**2<=rad2 for z in (l0,h0))

counts = [0]*6
targets = [n for n in range(2**15+1,2**16+1) if n%216==11]
for n in targets:
    x,y,r,c,den,actual,_ = data(n)
    (l0,l,h,h0),lo,hi,_ = envelope(x,y,r,c)
    assert F(l+lo[0],den)<=actual<=F(h-hi[0],den)
    flags = (l0<l,h<h0,lo[0]>0,hi[0]>0,l0<l+lo[0],h-hi[0]<h0)
    counts = [a+b for a,b in zip(counts,flags)]
assert len(targets)==152 and counts==[10,10,58,66,63,69]
print("strict counts",counts)
