from itertools import product
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
L = (20748,45220,13260,184756,15708,20020,12540)
roots = ((23,35,38,50),(198,491,690,983),(2,14,15,27),
         (156,2286,3215,5345),(18,26,27,35),
         (56834,97603,858750,899519),
         (1469838,1904494,3397039,3831695))
K = (353,1093,3557,2956614893)
P = prod(K)
us = sorted(map(prod, product(*((1,p) for p in K))))

b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
h = 185**2
assert A%104 == B%153 == 0
assert gcd(A//104,B//153) == 3**22608
R = (A//104)**2 + (B//153)**2
N1,r = divmod(185*(T*T+1)+306*T,26**2*17)
N2,s = divmod(185*(T*T+1)-306*T,8**2*17)
C1,t = divmod(N1,K[-1])
C2,z = divmod(N2,prod(K[:-1]))
C = C1*C2
assert r == s == t == z == 0 and R == 3**45216*P*C
assert gcd(C1,C2) == gcd(C,P) == 1
assert gcd(C*P,2*3*5*13*17*37*prod(F)*prod(I)) == 1
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (*F,*I,*K))

mods = (128,3,*(p*p for p in F),*I)
lower = (128,3,*F,*I)
heads = [d for d in range(1,128,4)
         if (h*d+(R%128)*pow(d,-1,128))%128==54]
assert heads == [5,17,37,49,69,81,101,113]
inert = {p:{pow(3,e,p) for e in L} for p in I}

def U(d,m):
    return (h*d+(R%m)*pow(d,-1,m))*pow(2,-1,m)%m

def valid(d,i,m):
    if i == 0:
        return d in heads
    if i == 1:
        return U(d,3)==2
    v = U(d,m)
    if i >= 9:
        return v*v%m not in inert[m]
    p,j = F[i-2],i-1
    return all((a%p==0)==bool((k&j).bit_count()%2) and (m==p or a!=0)
               for k,e in enumerate(L,1)
               for a in [(v*v-pow(3,e,m))%m])

assert valid(1,1,3) and not valid(2,1,3)
for i,p in enumerate(F,2):
    # A mandatory hit gives a degree-four polynomial with nonzero
    # leading coefficient. These four roots therefore exhaust the row.
    assert h%p and len(set(roots[i-2]))==4
    for d in roots[i-2]:
        assert valid(d,i,p)
        assert U(d,p)*(h-(R%p)*pow(d,-2,p))%p

def anchor(u,m,k):
    return u*pow(C1,k&1,m)*pow(C2,k>>1,m)%m

def menu(u,i,m):
    return [k for k in range(4) if valid(anchor(u,m,k),i,m)]

forced = {u:{i for i,m in enumerate(mods) if not menu(u,i,m)} for u in us}
universal = set.intersection(*forced.values())
assert sorted(lower[i] for i in universal)==[1181,5501,956353,5301533]
assert all(not menu(u,i,lower[i]) for u in us for i in universal)
assert min(map(len,forced.values()))==5
assert sorted(u for u in us if len(forced[u])==5)==[
    353,3557,1140747767551297,11494730337620293]
print("universal base bilateral",sorted(lower[i] for i in universal))
print("physical minimum",min(map(len,forced.values())))

carries = []
for u in us:
    for i,p in enumerate(F,2):
        if menu(u,i,p) and not menu(u,i,p*p):
            assert menu(u,i,p)==[2] and C1%p!=1 and C2%p!=1
            d = anchor(u,p*p,2)
            v = U(d,p*p)
            zeros = [k for k,e in enumerate(L,1)
                     if (v*v-pow(3,e,p*p))%(p*p)==0]
            lift = next((d+t*p)%(p*p) for t in range(1,5)
                        if valid((d+t*p)%(p*p),i,p*p))
            carries.append((u,p,d,zeros,lift))
assert carries==[(385829,73,330,[5],403),(1372393753,53,1519,[1],1572)]
print("exact carries",carries)
for u,p,d,zeros,lift in carries:
    i = F.index(p)+2
    bad = [t for t in range(p) if not valid(d*(1+p*t)%(p*p),i,p*p)]
    assert bad=={73:[0,2,5,47],53:[0,10,11,12]}[p]
    assert ((lift-d)//p)*pow(d,-1,p)%p not in bad
    print("forbidden carry",p,bad)

def merge(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n),m*n

def example(u,override=None):
    d,period = 0,1
    missed = []
    for i,m in enumerate(mods):
        opts = menu(u,i,m)
        if override is not None and i==override[0]:
            r = override[1]
        elif opts:
            r = anchor(u,m,opts[0])
        elif i==0:
            r = heads[0]
        elif i==1:
            r = 1
        elif i<9:
            p,a = F[i-2],roots[i-2][0]
            r = next(a+p*t for t in range(5) if valid(a+p*t,i,m))
        else:
            r = next(v for v in range(1,m) if valid(v,i,m))
        assert valid(r,i,m)
        if r not in [anchor(u,m,k) for k in range(4)]:
            missed.append(lower[i])
        d,period = merge(d,period,r,m)
    for p in K:
        d,period = merge(d,period,p if u%p==0 else 1,p*p)
    V = isqrt(2*b**4+25)
    H = isqrt(V*V-h*R)
    lo = (V-H+h-1)//h
    D = lo+(d-lo)%period
    assert h*R>b**4 and (h*D-V)**2<=V*V-h*R
    assert all(valid(D%m,i,m) for i,m in enumerate(mods))
    assert all(D%(p*p)==(p if u%p==0 else 1) for p in K)
    assert R%D!=0
    return tuple(missed)

assert example(353)==(73,1181,5501,956353,5301533)
for u,p,d,zeros,lift in carries:
    example(u,(F.index(p)+2,lift))
print("local height controls",3)

# Genuine primitive-index depth controls before stripping C2.
for q,k,p in ((353,88,11),(1093,7,7),(3557,889,7)):
    assert N2%q==0 and N2%(q*q)!=0 and C2%q
    a = next(j for j in range(1,q) if pow(81,j,q)==1)
    assert a//gcd(a,8721)==k
    assert a%p==(q-1)%p==0 and a%(p*p) and (q-1)%(p*p)
    print("known depth control",q,p,a,k)
