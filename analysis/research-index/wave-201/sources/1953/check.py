from collections import Counter
from functools import cache
from itertools import product
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
P,Q = F[-2:]
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
lo,hi = -(-A//isqrt(26*V)),isqrt(2*V//13)
assert hi<9*lo and S*S%128==113
assert all(S%p for p in F+I+(13,))

def ds(n):
    return sorted({d for j in range(1,isqrt(n)+1) if n%j==0
                   for d in (j,n//j)})

@cache
def phi(g,n):
    z = 3**(g*n)-1
    for d in ds(n)[:-1]:
        z,r = divmod(z,phi(g,d))
        assert not r
    return z

def odd(z):
    return z//(z&-z)

def refine(words):
    words = set(words)-{1}
    while True:
        s = sorted(words)
        hit = next(((x,y,gcd(x,y)) for i,x in enumerate(s) for y in s[:i]
                    if gcd(x,y)>1),None)
        if hit is None:
            return s
        x,y,g = hit
        words.difference_update((x,y))
        words.update({g,x//g,y//g}-{1})

def val(n,q):
    e = 0
    while n%q==0:
        n //= q
        e += 1
    return e

def ceil(a,b):
    return -(-a//b)

a0 = 2*prod(odd(phi(19,d)) for d in
            (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*prod(odd(phi(1,d)) for d in (432,816,912,2448,5168,139536))
indices = ds(69768)
words = [phi(1,d) for d in indices]
for d in indices:
    if d%12==6:
        j = d//6
        words.extend(gcd(phi(1,d),3**j+1+e*3**((j+1)//2))
                     for e in (-1,1))
drop = {2,13,73,P,Q}
free = [q for q in refine(words+[a0,A//C//a0,*drop]) if q not in drop]
assert len(free)==71

moves = (
    ((32,-1),(58,-1)),
    ((4,1),(29,1),(31,1),(60,1)),
    ((6,1),(21,1),(45,-1),(47,-1)),
    ((7,1),(8,1),(16,1),(69,1)),
    ((9,-1),(42,-1),(43,-1),(66,-1)),
    ((10,1),(13,1),(22,1),(59,-1)),
    ((24,1),(52,1),(55,1),(69,1)),
    ((32,-1),(59,-1),(61,-1),(70,-1)),
    ((44,1),(48,1),(54,1),(70,-1)),
)

def depths(z):
    a,b = -1,22611
    while a+1<b:
        k = (a+b)//2
        if z*3**k<=hi:
            a=k
        else:
            b=k
    return [k for k in (a-1,a) if k>=0 and lo<=z*3**k]

def square(x,p):
    return pow(x%p,(p-1)//2,p) in (0,1)

def signs(e,p):
    return tuple(s for s in (1,-1)
                 if all(square(26*s-e+h*26*S,p) for h in (-1,1)))

def row(u,j,p):
    return all(r and (r%p==0)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1)
               for r in [(u*u-pow(3,e,p*p))%(p*p)])

def local_u(ell,d,m):
    return (ell+169*d*d+pow(S*pow(d,-1,m),2,m))*pow(26,-1,m)%m

for j,p in enumerate(F,1):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

def roots_q(x):
    assert Q%8==5
    x%=Q
    if not x:
        return (0,)
    if not square(x,Q):
        return ()
    r = pow(x,(Q+3)//8,Q)
    if r*r%Q!=x:
        r=r*pow(2,(Q-1)//4,Q)%Q
    assert r*r%Q==x
    return r,Q-r

tally,shelves = Counter(),Counter()
live,all_skeletons = {},set()
for bits in product((0,1),repeat=len(moves)):
    sel = tuple(i for i,x in enumerate(bits) if x)
    mv = sum((moves[i] for i in sel),())
    if len({i for i,e in mv})!=len(mv):
        continue
    num = prod(free[i]**e for i,e in mv if e>0)
    den = prod(free[i]**(-e) for i,e in mv if e<0)
    z,rem = divmod(a0*num,den)
    assert not rem and A%z==0 and z not in all_skeletons
    all_skeletons.add(z)
    flags = set()
    for k in depths(z):
        a = z*3**k
        assert A%a==0
        ell = 169*a*a+(A//a)**2
        missing = tuple(p for p in (P,Q) if signs(ell,p))
        if not missing:
            continue
        tally["open"]+=1
        flags.add("open")
        if ell+26*S>26*V:
            continue
        tally["height"]+=1
        flags.add("height")
        if ell%128!=36:
            continue
        tally["dyadic"]+=1
        flags.add("dyadic")
        assert missing==(Q,) and 0<k<22610 and a%13==0
        old = tuple(p for p in F[:5] if signs(ell,p))
        tally[len(old)]+=1
        rr = {(x+y)*pow(26,-1,Q)%Q for sig in signs(ell,Q)
              for x in roots_q(26*sig-ell+26*S)
              for y in roots_q(26*sig-ell-26*S)}
        assert all(rr) and len(rr) in (4,8)
        assert all(row(local_u(ell,d,Q*Q),7,Q) for d in rr)
        live[sel,k] = a,ell,old,tuple(sorted({min(d,Q-d) for d in rr}))
    shelves.update(flags)

assert len(all_skeletons)==216
assert shelves=={"open":97,"height":86,"dyadic":22}
assert tally=={"open":109,"height":86,"dyadic":22,2:3,3:12,4:7}
print("shelves",dict(shelves),"depths",dict(tally))

near = {key:r for key,(a,e,o,r) in live.items() if len(o)==4}
g1 = (194164,315126,1908551,2417841)
g2 = (211875,481090)
g3 = (783000,917285)
g4 = (1913130,2019467,2532102,2638439)
g5 = (1110251,1710534)
assert near=={((4,6,8),11832):g1,
              ((2,),544):g2,((2,4,6,7),16048):g2,
              ((2,4,5,6,8),13464):g2,
              ((0,4,6,8),13056):g3,
              ((0,4,5,6,8),14144):g4,
              ((0,2),1768):g5}

# Formal CRT control on the same minus depth as the integer control below.
key = ((2,4,6,7),16048)
a,ell,old,_ = live[key]
D = 133951333206916205369559877318119002363995408129
assert S%D and D%3==1 and D%16==1
assert ((A//a)**2+pow(S*pow(D,-1,13),2,13))%13==0
assert all(row(local_u(ell,D,p*p),F.index(p)+1,p) for p in old+(Q,))
assert all((local_u(ell,D,p)**2-pow(3,e,p))%p for p in I for e in E)

rp = refine([odd(phi(1,d)) for d in ds(139536) if 69768%d]+
            [d0,S//C//d0,577,769,1418632417,56227703611393])
assert len(rp)==20 and prod(q**val(S,q) for q in rp)==S//C

def products(qs):
    out = [1]
    for q in qs:
        out = [x*q**e for e in range(val(S,q)+1) for x in out]
    return sorted(out)

L,R = products(rp[::2]),products(rp[1::2])
assert (len(L),len(R))==(1536,1024)

# Exact product comparison using outward prefixes, with a full product
# in the ambiguous case.
def prefix(n):
    e = max(0,n.bit_length()-40)
    b = n>>e
    return b,b+(e>0),e

Lp,Rp = list(map(prefix,L)),list(map(prefix,R))

def upper(x,bx,T):
    l,h,e = bx
    a,b = 0,len(R)
    while a<b:
        i = (a+b)//2
        ll,hh,ee = Rp[i]
        y = T>>(e+ee)
        if l*ll>y:
            ok=False
        elif h*hh<=y:
            ok=True
        else:
            ok=x*R[i]<=T
        if ok:
            a=i+1
        else:
            b=i
    return a

def check_coordinates(a,d,u):
    assert A%a==S%d==0
    s,t = A//a,S//d
    found = []
    for j in (-2,2):
        x,xr = divmod(3*s-j*t-13*(3*a-j*d),26)
        y,yr = divmod(j*s+3*t-13*(j*a+3*d),26)
        if xr or yr:
            continue
        assert u==B+2*(x*x+y*y)
        for i,v,w in ((4,(x,y),(x+3*a-j*d,y+j*a+3*d)),
                      (2,(x+3*a,y+j*a),(x-j*d,y+3*d))):
            r,t0 = v
            z,f = w
            assert 4*((r*z-t0*f)**2+(r*f+t0*z)**2)==u*u-3**E[i-1]
        found.append(j)
    assert len(found)==1
    return found[0]

def address(d):
    h = 0
    for q in reversed(rp):
        h=h*(val(S,q)+1)+val(d,q)
    return h*22611+val(d,3)

stat = Counter()
control = False
for case,(a,ell,old,roots) in live.items():
    W = 26*V-ell
    J = isqrt(W*W-676*S*S)
    low,high = isqrt(ceil(W-J,338)-1)+1,isqrt((W+J)//338)
    for scale in (1,C):
        l,h = ceil(low,scale),high//scale
        if l>h:
            continue
        for x,bx in zip(L,Lp):
            if x>h:
                break
            for y in R[upper(x,bx,l-1):upper(x,bx,h)]:
                d = x*y*scale
                assert S%d==0
                T = ell+169*d*d+(S//d)**2
                assert 26*B<T<=26*V
                stat["height"]+=1
                assert T%Q not in (26,Q-26)
                u,r = divmod(T,26)
                if r:
                    continue
                assert (u%64,u%3)==(27,2)
                j = check_coordinates(a,d,u)
                stat["coordinates"]+=1
                if any((u*u-pow(3,e,p))%p==0 for p in I for e in E):
                    continue
                stat["inert"]+=1
                if case==key and address(d)==15060395714:
                    assert (u%2**32,j)==(2930169179,2)
                    assert tuple(p for i,p in enumerate(F,1) if row(u,i,p))==(29,)
                    control=True
assert stat=={"height":218,"coordinates":72,"inert":30} and control
print("literal plus endpoints",dict(stat))

d = d0*3**951
T = 169*(a0*a0+d*d)+(A//a0)**2+(S//d)**2
u,r = divmod(T,26)
assert not r and B<u<=V and (u%64,u%3,u%2**32)==(27,2,174009051)
assert check_coordinates(a0,d,u)==-2
assert tuple(p for j,p in enumerate(F,1) if row(u,j,p))==F[:5]
assert all((u*u-pow(3,e,p))%p for p in I for e in E)