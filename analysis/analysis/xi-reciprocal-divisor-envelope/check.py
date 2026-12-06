from math import gcd, isqrt, lcm, prod

F = (73,1181,29,5501,53,956353,5301533)
L = (20748,45220,13260,184756,15708,20020,12540)
roots = ((23,35,38,50),(198,491,690,983),(2,14,15,27),
         (156,2286,3215,5345),(18,26,27,35),
         (56834,97603,858750,899519),
         (1469838,1904494,3397039,3831695))
K = (353,1093,3557,2956614893)
P = prod(K)
b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
assert A%104 == B%153 == 0
h = 185**2
R = (A//104)**2+(B//153)**2
C1,t = divmod(185*(T*T+1)+306*T,26**2*17*K[-1])
C2,s = divmod(185*(T*T+1)-306*T,8**2*17*prod(K[:-1]))
C = C1*C2
assert t == s == 0 and R == 3**45216*P*C
assert gcd(C1,C2) == gcd(C,P) == 1
assert gcd(h*P*C,prod(F)) == 1
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in F)

def U(d,m):
    return (h*d+(R%m)*pow(d,-1,m))*pow(2,-1,m)%m

def read(d,j,m):
    p = F[j-1]
    u = U(d,m)
    return all((r%p==0)==bool((i&j).bit_count()%2) and (m==p or r!=0)
               for i,e in enumerate(L,1)
               for r in [(u*u-pow(3,e,m))%m])

def row(j):
    p = F[j-1]
    rs = roots[j-1]
    # Any mandatory hit gives a quartic with nonzero leading coefficient.
    assert h%p and len(set(rs)) == 4
    out = []
    for r in rs:
        assert read(r,j,p)
        slope = U(r,p)*(h-(R%p)*pow(r,-2,p))%p
        assert slope
        u = U(r,p*p)
        bad = set()
        for i,e in enumerate(L,1):
            if not (i&j).bit_count()%2:
                continue
            v = (u*u-pow(3,e,p*p))%(p*p)
            assert v%p == 0
            t = -(v//p)*pow(slope,-1,p)%p
            d = r+p*t
            assert (U(d,p*p)**2-pow(3,e,p*p))%(p*p)==0
            bad.add(d)
        out.append((r,bad))
    return p,out

def transport(p,s,N,entry,reciprocal):
    def f(d,m):
        if reciprocal:
            return (N%m)*(s%m)*pow(d,-1,m)%m
        return d*pow(s,-1,m)%m
    r,bad = entry
    return f(r,p),{f(d,p*p) for d in bad}

def hits(lo,hi,r,m):
    first = lo+(r-lo)%m
    return max(0,(hi-first)//m+1)

def count(lo,hi,p,entry):
    r,bad = entry
    return hits(lo,hi,r,p)-sum(hits(lo,hi,s,p*p) for s in bad)

def terms(lo,hi,p,entry):
    r,bad = entry
    return (x for x in range(lo+(r-lo)%p,hi+1,p)
            if x%(p*p) not in bad)

def envelope(N,values):
    values = list(values)
    if not values:
        return 1
    tree = [[v%N for v in values]]
    while len(tree[-1]) > 1:
        z = tree[-1]
        tree.append([z[i]*(z[i+1] if i+1<len(z) else 1)%N
                     for i in range(0,len(z),2)])
    answer = 1
    stack = [(len(tree)-1,0)]
    while stack:
        level,i = stack.pop()
        g = gcd(N,tree[level][i])
        # Every leaf gcd divides this node gcd.
        if answer%g == 0:
            continue
        if level == 0:
            answer = lcm(answer,g)
        else:
            stack.extend((level-1,j) for j in (2*i,2*i+1)
                         if j<len(tree[level-1]))
    return answer

def sandwich(N,G,H):
    assert N%G == N%H == 0
    a,b = N//H,N//G
    return None if G%a else (a,b,G//a)

def ceil(a,b):
    return -(-a//b)

def root_join(N,p,Ymenu,Zmenu,L,U,budget):
    # None as the final component means the box remains unresolved.
    zl,zu = ceil(N,U),N//L
    yc,zc = count(L,U,p,Ymenu),count(zl,zu,p,Zmenu)
    if not yc or not zc:
        return (yc,zc),None,()
    G = envelope(N,terms(L,U,p,Ymenu)) if yc<=budget else N
    H = envelope(N,terms(zl,zu,p,Zmenu)) if zc<=budget else N
    box = sandwich(N,G,H)
    if box is None or G<L or H<zl:
        return (yc,zc),None,()
    a,b,m = box

    def ok(x,entry):
        return x%p==entry[0] and x%(p*p) not in entry[1]

    if m <= budget:
        pairs = ((a*t,b*(m//t)) for t in range(1,m+1) if m%t==0)
    elif yc <= budget:
        pairs = ((y,N//y) for y in terms(L,U,p,Ymenu) if N%y==0)
    elif zc <= budget:
        pairs = ((N//z,z) for z in terms(zl,zu,p,Zmenu) if N%z==0)
    else:
        return (yc,zc),box,None
    out = tuple((y,z) for y,z in pairs
                if L<=y<=U and ok(y,Ymenu) and ok(z,Zmenu))
    return (yc,zc),box,out

V = isqrt(2*b**4+25)
J = isqrt(V*V-h*R)
lo,hi = ceil(V-J,h),(V+J)//h
assert h*R>b**4
rows = [row(j) for j in range(1,8)]
assert all(len(bad)<=4 for _,entries in rows for _,bad in entries)

# Strict negative and shared-power positive controls.
N = 72
Y,Z = (12,20),(9,15)
G,H = envelope(N,Y),envelope(N,Z)
assert (G,H)==(12,9) and sandwich(N,G,H) is None
assert sandwich(N,gcd(N,prod(Y)),gcd(N,prod(Z)))==(8,3,3)

N = 2025
entry = (3,{10})  # y^2-2 has valuation one at 7
zentry = transport(7,1,N,entry,True)
assert root_join(N,7,entry,zentry,40,50,100)[2]==((45,45),)
print("controls: strict rejection for 72, shared pair (45, 45)")

p,data = rows[-1]
for i,a,n in ((1,C1,C2),(2,C2,C1)):
    scale = 353*a
    L0,U0 = max(1,ceil(lo,scale)),min(n,hi//scale)
    for end,start in (("lo",L0),("hi",U0-16*p+1)):
        stop = start+16*p-1
        assert L0<=start<=stop<=U0
        assert lo<=scale*start<=scale*stop<=hi
        counts = []
        for dentry in data:
            yy = transport(p,scale,n,dentry,False)
            zz = transport(p,scale,n,dentry,True)
            vals = list(terms(start,stop,p,yy))
            assert len(vals)==count(start,stop,p,yy)
            assert all(read(scale*y%(p*p),7,p*p) for y in vals)
            reverse = {n*pow(y,-1,p*p)%(p*p) for y in vals}
            assert all(z%p==zz[0] and z not in zz[1] for z in reverse)
            assert envelope(n,vals)==1 and start>1
            counts2,_,answer = root_join(n,p,yy,zz,start,stop,16)
            assert counts2[0]==len(vals) and answer==()
            counts.append(len(vals))
        assert counts==[16]*4
        print("native edge",i,end,counts)

n,scale = C2,353*C1
p,data = rows[0]
L0,U0 = ceil(lo,scale),hi//scale
entry = transport(p,scale,n,data[0],False)
bad = min(entry[1])
x = L0+(bad-L0)%(p*p)
assert L0<=x<=U0 and read(scale*x%p,1,p)
assert not read(scale*x%(p*p),1,p*p)
assert count(x,x,p,entry)==0
print("native hole",p,scale*x%(p*p))
