from collections import Counter
from fractions import Fraction as F
from heapq import heappop, heappush
from itertools import combinations
from math import gcd, isqrt, lcm

C = 443
P, Q = (1847,2939,3407), (647,1259,2687)
PS = (C,)+P+Q
L, R = 13,17
PREFIX = ((315,35),(11,11),(23,23),(29,29))

def orbit(a,p):
    x,out = a,[1]
    while x != 1:
        out.append(x)
        x = x*a%p
    return out

D = {}
for p in PS:
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    A,B = orbit(pow(3,16,p),p),orbit(pow(5,144,p),p)
    assert all(gcd(len(A),a)==gcd(len(B),b)==1 for a,b in PREFIX)
    D[p] = A,{x:j for j,x in enumerate(B)}

def orders(p):
    return tuple(map(len,D[p]))

for p,q in combinations(PS,2):
    s = (L if p in (C,)+P and q in (C,)+P else
         R if p in (C,)+Q and q in (C,)+Q else 1)
    assert all(s%gcd(a,b)==0 for a,b in zip(orders(p),orders(q)))
assert orders(C)==(L*R,L*R)

def branch(n,rows,z):
    out = [F(1)]*(z*z)
    for p in rows:
        A,B = D[p]
        g,h = gcd(len(A),z),gcd(len(B),z)
        den = len(A)*len(B)//(g*h)
        hist = Counter()
        for i,x in enumerate(A):
            j = B.get((n-x)%p)
            if j is not None:
                hist[i%g,j%h] += 1
        for s in range(z):
            for t in range(z):
                out[z*s+t] *= 1+F(1,p)-F(hist[s%g,t%h],den)
    return out

def data(n):
    X,Y = branch(n,P,L),branch(n,Q,R)
    A,B = D[C]
    hits = [(L*(i%L)+j%L,R*(i%R)+j%R) for i,x in enumerate(A)
            if (j:=B.get((n-x)%C)) is not None]
    assert len(hits)==len(set(hits))
    rows,cols = Counter(i for i,j in hits),Counter(j for i,j in hits)
    A = sorted((X[i],d,i) for i,d in rows.items())
    B = sorted((Y[j],d,j) for j,d in cols.items())
    dx = lcm(*(w.denominator for w,d,i in A))
    dy = lcm(*(w.denominator for w,d,j in B))
    x,y = [int(w*dx) for w,d,i in A],[int(w*dy) for w,d,j in B]
    ix = {i:x[k] for k,(_,_,i) in enumerate(A)}
    iy = {j:y[k] for k,(_,_,j) in enumerate(B)}
    den = dx*dy*(L*R)**2
    observed = F(sum(ix[i]*iy[j] for i,j in hits),den)
    return x,y,[d for _,d,_ in A],[d for _,d,_ in B],den,observed

def clips(degrees,limit):
    out = [[0]*(limit+1)]
    for d in degrees:
        out.append([v+min(d,k) for k,v in enumerate(out[-1])])
    return out

def cell(f,i,j):
    return f[i][j]-f[i+1][j]-f[i][j+1]+f[i+1][j+1]

def base_cost(x,y,r,c):
    return (x[0]*sum(b*d for b,d in zip(y,c))
            +y[0]*sum(a*d for a,d in zip(x,r))-x[0]*y[0]*sum(r))

def envelope(x,y,r,c):
    m,n,M = len(x),len(y),sum(r)
    A,B = clips(r,n),clips(c,m)
    rs = [M-sum(r[:i]) for i in range(m+1)]
    cs = [M-sum(c[:j]) for j in range(n+1)]
    lo = [[max(0,a+b-M) for b in cs] for a in rs]
    hi = [[min(a,b) for b in cs] for a in rs]
    for i in range(1,m):
        for j in range(1,n):
            a,b = rs[i],cs[j]
            u11 = min(A[m][n-j]-A[i][n-j],B[n][m-i]-B[j][m-i])
            u10 = min(A[m][j]-A[i][j],B[j][m-i])
            u01 = min(A[i][n-j],B[n][i]-B[j][i])
            u00 = min(A[i][j],B[j][i])
            lo[i][j] = max(lo[i][j],a-u10,b-u01)
            hi[i][j] = min(hi[i][j],u11,u00-M+a+b)
    w = {(i,j):(x[i]-x[i-1])*(y[j]-y[j-1])
         for i in range(1,m) for j in range(1,n)}
    base = base_cost(x,y,r,c)+sum(a*lo[i][j] for (i,j),a in w.items())
    return base,lo,hi,w

def single_cells(lo,hi,w):
    m,n = len(lo)-1,len(lo[0])-1
    edges = []
    for i in range(m):
        for j in range(n):
            d = cell(lo,i,j)
            if 0<=d<=1:
                continue
            assert d==2
            e = [(i+1,j),(i,j+1)]
            assert all(v in w for v in e)
            edges.append(e)
    assert len({v for e in edges for v in e})==2*len(edges)
    picks = [min(e,key=lambda k:(w[k],k)) for e in edges]
    f = [row[:] for row in lo]
    for i,j in picks:
        f[i][j] += 1
    assert all(lo[i][j]<=f[i][j]<=hi[i][j]
               for i in range(m+1) for j in range(n+1))
    bad = [(i,j,cell(f,i,j)) for i in range(m) for j in range(n)
           if cell(f,i,j) not in (0,1)]
    return sum(w[v] for v in picks),picks,bad,edges

def generate(x,y,r,c):
    m,n = len(x),len(y)
    source,sink = m+n,m+n+1
    adj = [[] for _ in range(sink+1)]
    def add(i,j,cap,cost):
        arc = [j,cap,cost,len(adj[j])]
        adj[j].append([i,0,-cost,len(adj[i])])
        adj[i].append(arc)
        return arc
    for i,d in enumerate(r):
        add(source,i,d,0)
    for j,d in enumerate(c):
        add(m+j,sink,d,0)
    arcs = [[add(i,m+j,1,(a-x[0])*(b-y[0]))
             for j,b in enumerate(y)] for i,a in enumerate(x)]
    pi = [0]*(sink+1)
    for _ in range(sum(r)):
        dist,prev = [None]*(sink+1),[None]*(sink+1)
        dist[source] = 0
        heap = [(0,source)]
        while heap:
            dx,i = heappop(heap)
            if dx!=dist[i]:
                continue
            for k,(j,cap,cost,_) in enumerate(adj[i]):
                if not cap:
                    continue
                nd = dx+cost+pi[i]-pi[j]
                if dist[j] is None or nd<dist[j]:
                    dist[j],prev[j] = nd,(i,k)
                    heappush(heap,(nd,j))
        assert dist[sink] is not None
        mx = max(d for d in dist if d is not None)
        pi = [a+(mx if b is None else b) for a,b in zip(pi,dist)]
        j = sink
        while j!=source:
            i,k = prev[j]
            arc = adj[i][k]
            arc[1] -= 1
            adj[j][arc[3]][1] += 1
            j = i
    return [(i,j) for i in range(m) for j in range(n)
            if arcs[i][j][1]==0],pi

def sparse_verify(x,y,r,c,S,pi):
    m,n = len(x),len(y)
    assert x==sorted(x) and y==sorted(y) and len(S)==len(set(S))
    rs,cs = Counter(i for i,j in S),Counter(j for i,j in S)
    assert [rs[i] for i in range(m)]==r and [cs[j] for j in range(n)]==c
    X,Y = [a-x[0] for a in x],[b-y[0] for b in y]
    occupied = [[] for _ in y]
    for i,j in S:
        assert 0<=i<m and 0<=j<n
        occupied[j].append(i)
        assert X[i]*Y[j]+pi[i]-pi[m+j]<=0
    N = 1<<(m-1).bit_length()
    bins = [[] for _ in range(2*N)]

    def cover(l,r,line):
        l,r = l+N,r+N
        while l<r:
            if l&1:
                bins[l].append(line)
                l += 1
            if r&1:
                r -= 1
                bins[r].append(line)
            l,r = l//2,r//2

    for j in reversed(range(n)):
        start = 0
        for i in sorted(occupied[j])+[m]:
            cover(start,i,(Y[j],-pi[m+j]))
            start = i+1

    def hull(lines):
        H = []
        for a,b in lines:
            if H and H[-1][0]==a:
                if H[-1][1]<=b:
                    continue
                H.pop()
            while len(H)>=2:
                p,q = H[-2]
                s,t = H[-1]
                if (t-q)*(s-a)<(b-t)*(p-s):
                    break
                H.pop()
            H.append((a,b))
        return H

    def value(line,x):
        return line[0]*x+line[1]

    probes = sizes = 0
    for node,lines in enumerate(bins):
        if not lines:
            continue
        H = hull(lines)
        sizes += len(H)
        level = node.bit_length()-1
        width = N>>level
        start = (node-(1<<level))*width
        pos = 0
        for i in range(start,min(start+width,m)):
            while pos+1<len(H) and value(H[pos+1],X[i])<=value(H[pos],X[i]):
                pos += 1
            assert value(H[pos],X[i])+pi[i]>=0
            probes += 1
    return sum(map(len,bins)),sizes,probes

def band(x):
    k = (x*10**15).__floor__()
    return k,k+1

for target in (32843,54443):
    assert 2**15<target<=2**16 and target%216==11
    x,y,r,c,den,observed = data(target)
    base,lo,hi,w = envelope(x,y,r,c)
    relaxed,picks,bad,edges = single_cells(lo,hi,w)
    extra,patches = 0,[]
    if target==54443:
        a,b,g = (64,24),(64,23),(63,25)
        assert cell(lo,63,23)==1 and cell(lo,63,24)==2
        assert [a,g] in edges and all(b not in e for e in edges)
        assert w[g]>=w[a]+w[b]
        patches = [b,(75,8),(76,8)]
        assert w[75,8]==w[76,8]==0
        extra = w[b]
    f = [row[:] for row in lo]
    for i,j in picks+patches:
        f[i][j] += 1
    mat = [[cell(f,i,j) for j in range(len(y))] for i in range(len(x))]
    assert all(t in (0,1) for row in mat for t in row)
    assert list(map(sum,mat))==r and list(map(sum,zip(*mat)))==c
    val = sum(x[i]*y[j]*t for i,row in enumerate(mat) for j,t in enumerate(row))
    assert val==base+relaxed+extra
    S,pi = generate(x,y,r,c)
    stats = sparse_verify(x,y,r,c,S,pi)
    assert sum(x[i]*y[j] for i,j in S)==val and F(val,den)<=observed
    gap = F(extra,den)
    expected = F(0) if target==32843 else F(
        3378682625141949806989420154,
        147463745375162519934765325213166403797239)
    assert gap==expected
    print(target,len(x),len(y),sum(r),"bad",bad)
    print("relax, exact, gap",
          [band(F(z,den)) for z in (relaxed,val-base,extra)])
    print("gap exact",gap,"sparse",stats)
