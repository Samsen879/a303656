from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
L = (20748,45220,13260,184756,15708,20020,12540)
roots = ((23,35,38,50),(198,491,690,983),(2,14,15,27),
         (156,2286,3215,5345),(18,26,27,35),
         (56834,97603,858750,899519),
         (1469838,1904494,3397039,3831695))
P0 = (353,1093,3557,2956614893)
P = prod(P0)
us = sorted(map(prod, product(*((1,p) for p in P0))))

b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
assert A%104 == B%153 == 0
Xi = (B//153,-(A//104))
scale = 3**22608
assert gcd(*Xi) == scale
Q = tuple(x//scale for x in Xi)
R = Xi[0]**2 + Xi[1]**2
h = 185**2
C1,r = divmod(185*(T*T+1)+306*T,26**2*17*P0[-1])
C2,s = divmod(185*(T*T+1)-306*T,8**2*17*prod(P0[:-1]))
C = C1*C2
assert r == s == 0 and gcd(C1,C2) == gcd(P,C) == 1
assert R == scale**2*P*C
assert gcd(C*P,6*prod(F)*prod(I)) == 1
assert all(all(p%j for j in range(2,isqrt(p)+1)) for p in (*F,*I,*P0))
assert all(gcd(h,p) == 1 for p in F)

def U(d,m):
    if m%2:
        return (h*d+(R%m)*pow(d,-1,m))*pow(2,-1,m)%m
    return ((h*d+(R%(2*m))*pow(d,-1,2*m))%(2*m))//2

def ok(d,j,m):
    p = F[j-1]
    u = U(d,m)
    return all((v%p==0)==bool((i&j).bit_count()%2) and (m==p or v)
               for i,e in enumerate(L,1)
               for v in [(u*u-pow(3,e,m))%m])

for j,(p,ds) in enumerate(zip(F,roots),1):
    assert len(set(ds)) == 4
    assert all(ok(d,j,p) and U(d,p)*(h-(R%p)*pow(d,-2,p))%p
               for d in ds)
heads = [d for d in range(1,128,4) if U(d,64)==27]
assert heads == [5,17,37,49,69,81,101,113]
assert U(1,3)==2 and U(2,3)!=2

@lru_cache(None)
def fs(n):
    out = []
    for p in range(2,isqrt(n)+1):
        if p*p > n:
            break
        if n%p == 0:
            out.append(p)
            while n%p == 0:
                n //= p
    if n > 1:
        out.append(n)
    return tuple(out)

def order(a,n,m):
    for p in fs(n):
        while n%p == 0 and pow(a,n//p,m)==1:
            n //= p
    return n

def vp(n,p):
    v = 0
    while n%p == 0:
        n //= p
        v += 1
    return v

mods = (128,3,*(p*p for p in F),*I)
sizes = (32,2,*(p*(p-1) for p in F),*(p-1 for p in I))
M = lcm(*sizes)

@lru_cache(None)
def cap(o,n):
    b = M
    for p in fs(o):
        b //= p**(vp(M,p)-vp(n//o,p))
    return b

def dmax(table):
    return {a:v for a,v in table.items()
            if not any(a!=b and b%a==0 for b in table)}

IR = {}
for p in I:
    bad = {pow(3,e,p) for e in L}
    hi, ri = h*pow(2,-1,p)%p, (R%p)*pow(2,-1,p)%p
    IR[p] = [d for d in range(1,p)
             if pow((hi*d+ri*pow(d,-1,p))%p,2,p) not in bad]

def local(u,i):
    m,n = mods[i],sizes[i]
    v = u*u*(C%m)%m
    iv = pow(v,-1,m)
    if i == 0:
        ds = heads
    elif i == 1:
        ds = [1]
    elif i < 9:
        p,j = F[i-2],i-1
        ds = []
        for d in roots[j-1]:
            rr = d*d*iv%p
            t = (v*pow(rr,p,m)-d*d)//p*pow(2*d,-1,p)%p
            lift = d+p*t
            assert lift*lift*iv%m == pow(rr,p,m)
            if not ok(lift,j,m):
                lift = next(d+p*s for s in range(5) if ok(d+p*s,j,m))
            ds.append(lift)
    else:
        ds = IR[m]
    return dmax({cap(order(d*d*iv%m,n,m),n):d for d in ds})

def merge(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n),m*n

allcaps = {}
for u in us:
    states = {M:()}
    for i in range(len(mods)):
        states = dmax({gcd(a,b):rs+(d,) for a,rs in states.items()
                       for b,d in local(u,i).items()})
    for a,rs in states.items():
        allcaps[a] = (u,rs)

result = dmax(allcaps)
J = gcd(*result)
assert M == 478179765862062762458255091549063114352132584000
assert J == 1548538426712128009748296711
assert sorted(a//J for a in result) == [63,85,225,2057,5369]
for a in sorted(result):
    u,rs = result[a]
    d,m = 0,1
    for w,p in zip(rs,mods):
        d,m = merge(d,m,w,p)
    assert d%4==1 and U(d,64)==27 and U(d,3)==2
    assert all(ok(d,j,p*p) for j,p in enumerate(F,1))
    assert all((U(d,p)**2-pow(3,e,p))%p for p in I for e in L)
    for n,p in zip(sizes,mods):
        v = d*d*pow(u*u*(C%p),-1,p)%p
        assert pow(v,n//gcd(n,a),p) == 1
    print("cap",a//J,"u",u)

og = [[order(d*d*pow(u*u*(C%p),-1,p)%p,p-1,p)
       for u in us for d in ds] for p,ds in zip(F,roots)]
assert all(min(row)>1 for row in og)
G = [gcd(*row) for row in og]
assert G == [8,1,4,5,4,293,5301532]
assert C%3 == 2 and [C1%8,C2%8] == [5,5]
print("universal-order gcds",G)

def N(z):
    return z[0]**2+z[1]**2

def conj(z):
    return z[0],-z[1]

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def gdiv(z,w):
    a,b = mul(z,conj(w))
    n = N(w)
    assert a%n == b%n == 0
    return a//n,b//n

def ggcd(z,w):
    while w != (0,0):
        a,b = mul(z,conj(w))
        n = N(w)
        q = ((2*a+n)//(2*n),(2*b+n)//(2*n))
        z,w = w,sub(z,mul(w,q))
    return z

def true_norms(q,scale,factor,b,c):
    w = ggcd(q,(factor,0))
    assert N(w) == factor
    g = conj(gdiv(q,w))
    f = mul((scale,0),w)
    u,r = divmod(h*N(g)+N(f),2)
    assert r == 0
    z0,z1 = mul((-153,104),g),mul((153,104),g)
    coords = [gdiv(sub(mul(z,z),mul(f,f)),(2,0)) for z in (z0,z1)]
    assert [N(z) for z in coords] == [u*u-b**4,u*u-c**4]
    return u,N(g),N(w)

assert Q[0]%2 == 1 and Q[1]%2 == 0
assert all(N(Q)%p==0 and N(Q)%(p*p)!=0 for p in P0)
u0,s0,t0 = true_norms(Q,scale,P*C//1093,b,c)
assert (s0,t0) == (1093,P*C//1093)
assert u0%64==27 and u0%3==2 and u0*u0>2*b**4+25
print("original Xi coordinates",s0,gcd(s0,t0))

v,w = 3**15277,3
A0,B0 = (v*v-w*w)//2,(v*v+w*w)//2
assert A0%104 == B0%153 == 0
Z = (B0//153,-(A0//104))
assert gcd(*Z)==1 and Z[0]%2==1 and Z[1]%2==0
p = 353
assert N(Z)%(p*p)==0 and N(Z)%(p**3)!=0
uc,sc,tc = true_norms(Z,1,N(Z)//p,v,w)
assert sc==gcd(sc,tc)==p and uc*uc>2*v**4+25
print("same-form shared-power control",p,uc.bit_length())
