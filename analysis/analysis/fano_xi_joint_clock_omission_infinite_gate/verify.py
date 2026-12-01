from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
L = (20748,45220,13260,184756,15708,20020,12540)
rows = ((23,35,38,50),(198,491,690,983),(2,14,15,27),
        (156,2286,3215,5345),(18,26,27,35),
        (56834,97603,858750,899519),(1469838,1904494,3397039,3831695))
known = (353,1093,3557,2956614893)
x,y,T = 3**46189,3**11305,3**34884
A,B = (x*x-y*y)//2,(x*x+y*y)//2
h,P = 185**2,prod(known)
C1,r = divmod(185*(T*T+1)+306*T,26**2*17*known[-1])
C2,s = divmod(185*(T*T+1)-306*T,8**2*17*prod(known[:-1]))
C = C1*C2
R = (A//104)**2+(B//153)**2
assert not (r or s or A%104 or B%153)
assert R == 3**45216*P*C and gcd(C1,C2)==gcd(P,C)==1
assert gcd(C,2*3*5*13*17*37*prod(F))==1
assert all(all(p%d for d in range(2,isqrt(p)+1))
           for p in (*F,*I,*known))
us = sorted(prod(t) for t in product(*((1,p) for p in known)))

def U(d,m):
    if m%2==0:
        return ((h*d+R*pow(d,-1,2*m))%(2*m))//2
    return (h*d+R*pow(d,-1,m))*pow(2,-1,m)%m

def ok(d,j,m):
    p=F[j-1]
    u=U(d,m)
    return all((v%p==0)==bool((j&i).bit_count()%2) and (m==p or v)
               for i,e in enumerate(L,1)
               for v in [(u*u-pow(3,e,m))%m])

heads = [d for d in range(1,128,4) if U(d,64)==27]
assert heads == [5,17,37,49,69,81,101,113]
assert U(1,3)==2 and U(2,3)!=2
mods = (128,3,*(p*p for p in F))
clocks = (32,3,*(p*p for p in F))
bases = (2,3,*F)

@lru_cache(None)
def action(u,i):
    m=mods[i]
    a,b=u%m,u*(C%m)%m
    if i==0:
        ds=heads
    elif i==1:
        ds=[1]
    else:
        j=i-1
        p=F[i-2]
        assert len(set(rows[i-2]))==4 and h%p
        for d in rows[i-2]:
            assert ok(d,j,p) and U(d,p)*(h-R*pow(d,-2,p))%p
        d=rows[i-2][0]
        other=next(d+p*t for t in range(7)
                   if d+p*t not in (a,b) and ok(d+p*t,j,m))
        ds=[other]+[v for v in {a,b} if ok(v,j,m)]
    return {(int(d!=a),int(d!=b)):d for d in ds}

def frontier(u):
    states={(0,0):()}
    for i in range(len(mods)):
        new={(a+c,b+d):rs+(v,)
             for (a,b),rs in states.items()
             for (c,d),v in action(u,i).items()}
        states={s:v for s,v in new.items()
                if not any(t!=s and t[0]<=s[0] and t[1]<=s[1] for t in new)}
    return states

V=isqrt(2*x**4+25)
J=isqrt(V*V-h*R)
lo=(V-J+h-1)//h

def forced(u,side):
    return [i for i in range(len(mods))
            if all(v[side] for v in action(u,i))]

def universal_cost(G,indices):
    H=prod(bases[i] for i in indices)
    return prod(1+4*G*(H//bases[i]) for i in indices)

def lcm_cost(G,indices):
    if any(G%clocks[i]==0 for i in indices):
        return None
    H=prod(clocks)
    return prod(1+4*lcm(G,H//clocks[i]) for i in indices)

def fit(e,u,cost):
    b=cost(1<<e,forced(u,1))
    return b is not None and b<=C*u//lo

def maxexp(u,cost):
    l,r=-1,20000
    assert not fit(r,u,cost)
    while l+1<r:
        m=(l+r)//2
        if fit(m,u,cost):
            l=m
        else:
            r=m
    return l

Dtab={u:frontier(u) for u in us}
pairs=set().union(*(set(v) for v in Dtab.values()))
front={s for s in pairs if not any(t!=s and t[0]<=s[0] and t[1]<=s[1]
                                   for t in pairs)}
assert sorted(front)==[(6,9),(7,8),(8,7),(9,6)]
print("joint frontier",sorted(front),"min sum",min(sum(s) for s in pairs))
for cost,target in ((lambda G,f:(1+4*G)**len(f),12448),
                    (universal_cost,12384),(lcm_cost,12308)):
    best=max((maxexp(u,cost),u) for u in us)
    assert best==(target,3557)
    print("last permitted power of two by bound",best)

def sign(n,p):
    if p==2:
        return -1 if n%8 in (3,5) else 1
    z=pow(n,(p-1)//2,p)
    assert z in (1,p-1)
    return 1 if z==1 else -1

def rho(n):
    return prod(sign(n,p) for p in (3,29,5501))

assert all(rho(p)==1 for p in known)
assert {sign(d,29) for d in rows[2]}=={-1}
assert {sign(d,5501) for d in rows[3]}=={1}
jac=[tuple(sign(c,p) for p in (2,3,29,5501)) for c in (C1,C2)]
assert jac==[(-1,-1,1,-1),(-1,1,-1,-1)]
print("Jacobi signatures",jac)

def merge(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n),m*n

for pair in ((6,9),(9,6)):
    u=next(u for u in us if pair in Dtab[u])
    d,m=0,1
    for v,p in zip(Dtab[u][pair],mods):
        d,m=merge(d,m,v,p)
    for p in I:
        z=next(z for z in range(1,p)
               if all((U(z,p)**2-pow(3,e,p))%p for e in L))
        d,m=merge(d,m,z,p)
    assert U(d,64)==27 and U(d,3)==2 and d%4==1
    assert all(ok(d,j,p*p) for j,p in enumerate(F,1))
    assert all((U(d,p)**2-pow(3,e,p))%p for p in I for e in L)
    sig=(sum(d%q!=u%q for q in mods),sum(d%q!=u*C%q for q in mods))
    assert sig==pair
    print("literal CRT control",pair,u)
