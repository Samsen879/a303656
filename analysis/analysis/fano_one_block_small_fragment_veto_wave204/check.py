from collections import Counter
from functools import cache
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
Q = F[-1]
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)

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

def ceil(a,b):
    return -(-a//b)

def val(n,q):
    e = 0
    while n%q==0:
        n //= q
        e += 1
    return e

def refine(words):
    words = set(words)-{1}
    while True:
        v = sorted(words)
        hit = next(((x,y,gcd(x,y)) for i,x in enumerate(v)
                    for y in v[:i] if gcd(x,y)>1),None)
        if hit is None:
            return v
        x,y,g = hit
        words.difference_update((x,y))
        words.update({g,x//g,y//g}-{1})

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def prime_witness(n,fac):
    assert prod(p**e for p,e in fac)==n-1
    assert all(prime(p) for p,e in fac)
    assert any(pow(g,n-1,n)==1 and
               all(gcd(pow(g,(n-1)//p,n)-1,n)==1 for p,e in fac)
               for g in range(2,100))

a0 = 2*prod(odd(phi(19,d)) for d in
            (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*prod(odd(phi(1,d)) for d in (432,816,912,2448,5168,139536))

words = [phi(1,d) for d in ds(69768)]
for d in ds(69768):
    if d%12==6:
        j = d//6
        words.extend(gcd(phi(1,d),3**j+1+e*3**((j+1)//2))
                     for e in (-1,1))
omit = {2,13,73,*F[5:]}
free = [q for q in refine(words+[a0,A//C//a0,*omit]) if q not in omit]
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
cases = (
    ((4,6,8),11832,53),
    ((2,),544,73),
    ((2,4,6,7),16048,73),
    ((2,4,5,6,8),13464,73),
    ((0,4,6,8),13056,5501),
    ((0,4,5,6,8),14144,73),
    ((0,2),1768,73),
)

@cache
def ts(p):
    odd,s = p-1,0
    while odd%2==0:
        odd //= 2
        s += 1
    z = next(z for z in range(2,p) if pow(z,(p-1)//2,p)==p-1)
    return odd,s,pow(z,odd,p)

def root(x,p):
    x %= p
    if not x:
        return (0,)
    if pow(x,(p-1)//2,p)!=1:
        return ()
    n,m,c = ts(p)
    t,r = pow(x,n,p),pow(x,(n+1)//2,p)
    while t!=1:
        i,y = 1,t*t%p
        while y!=1:
            i += 1
            y = y*y%p
        b = pow(c,1<<(m-i-1),p)
        c = b*b%p
        t,r,m = t*c%p,r*b%p,i
    assert r*r%p==x
    return r,p-r

def menu(a,e,p):
    if p==13:
        s = A//a
        return tuple(d for d in range(1,p)
                     if (s*s+pow(S*pow(d,-1,p),2,p))%p==0)
    return tuple(sorted({(x+y)*pow(26,-1,p)%p for sig in (1,-1)
                         for x in root(26*sig-e+26*S,p)
                         for y in root(26*sig-e-26*S,p)}))

def crt(items):
    rs,n = [0],1
    for p,ls in items:
        k = pow(n,-1,p)
        rs = [r+n*((s-r)*k%p) for r in rs for s in ls]
        n *= p
    return rs,n

assert S%13 and S*S%128==113
for j,p in enumerate(F,1):
    assert prime(p) and S%p
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

core = (13,Q,1181)
N = prod(core)
assert N==81394436149
jobs = []
control_a = 0
for sel,k,exclude in cases:
    mv = sum((moves[i] for i in sel),())
    assert len({j for j,e in mv})==len(mv) and 0<k<22610
    x = prod(free[j]**e for j,e in mv if e>0)
    y = prod(free[j]**(-e) for j,e in mv if e<0)
    a,r = divmod(a0*x*3**k,y)
    assert not r and A%a==0 and a%13==0 and val(a,3)==k
    if sel==(2,4,6,7):
        control_a = a
    e = 169*a*a+(A//a)**2
    assert e%128==36
    W = 26*V-e
    assert W>=26*S
    J = isqrt(W*W-676*S*S)
    l,h = isqrt(ceil(W-J,338)-1)+1,isqrt((W+J)//338)
    assert l<=h
    menus = {p:menu(a,e,p) for p in (13,)+F}
    assert {p for p,r in menus.items() if r}=={13,Q,*set(F[:5])-{exclude}}
    menus = {p:r for p,r in menus.items() if r}
    for refl,(l0,h0) in enumerate(((l,h),(ceil(S,h),S//l))):
        sets = {p:tuple(S*pow(d,-1,p)%p for d in rs) if refl else rs
                for p,rs in menus.items()}
        rr,n = crt((p,sets[p]) for p in core)
        assert n==N
        for scale in (1,C):
            jobs.append((sel,k,ceil(l0,scale),h0//scale,scale,rr,
                         [(p,r) for p,r in sets.items() if p not in core]))

indices = [i for i in ds(139536) if 69768%i]
rp = refine([odd(phi(1,i)) for i in indices]+
            [d0,S//C//d0,577,769,1418632417,56227703611393])
assert len(rp)==20 and prod(q**val(S,q) for q in rp)==S//C
assert rp[:7]==[17,97,193,577,769,1418632417,56227703611393]
assert all(prime(p) for p in rp[:5])
prime_witness(1418632417,[(2,5),(3,2),(19,1),(31,1),(8363,1)])
prime_witness(56227703611393,[(2,13),(3,2),(762637039,1)])
blocks = [(q,next(i for i in indices if phi(1,i)%q==0)) for q in rp[7:]]
assert all(gcd(q,i)==1 and val(S,q)==1 and gcd(i,N)==1 for q,i in blocks)

def products(qs):
    rs = [1]
    for q in qs:
        rs = [x*q**e for e in range(val(S,q)+1) for x in rs]
    return sorted(rs)

def prefix(n):
    e = max(0,n.bit_length()-36)
    a = n>>e
    return a,a+(e>0),e

def join(L,R,LR,RR,l,h):
    if l>h:
        return

    def upto(x,b,T):
        ln,hn,en = b
        a,c = 0,len(R)
        while a<c:
            i = (a+c)//2
            p,q,e = RR[i]
            y = T>>(e+en)
            if ln*p>y:
                ok=False
            elif hn*q<=y:
                ok=True
            else:
                ok=x*R[i]<=T
            if ok:
                a=i+1
            else:
                c=i
        return a

    for x,b in zip(L,LR):
        if x>h:
            break
        for y in R[upto(x,b,l-1):upto(x,b,h)]:
            yield x*y

count = Counter()
for q,m in blocks:
    others = [r for r in rp if r!=q]
    L,R = products(others[::2]),products(others[1::2])
    LR,RR = list(map(prefix,L)),list(map(prefix,R))
    cap = min(isqrt(q),m*N-1)
    inv = pow(m,-1,N)
    for sel,k,l,h,scale,rr,rest in jobs:
        for z in join(L,R,LR,RR,ceil(l,cap),h//(m+1)):
            count["outside"]+=1
            low,high = max(m+1,ceil(l,z)),min(cap,h//z)
            if low>high:
                continue
            w = z*scale
            invw = pow(w,-1,N)*inv%N
            todo = [(p,{s*pow(w,-1,p)%p for s in v}) for p,v in rest]
            for c in rr:
                u = 1+m*((c*invw-inv)%N)
                if not low<=u<=high:
                    continue
                count["core"]+=1
                if any(u%p not in v for p,v in todo):
                    continue
                count["full"]+=1
                assert gcd(q,u)==1
                print("formal",sel,k,m,u)
assert count=={"outside":48899,"core":172474,"full":14}
print("split certificate",N,dict(count))

def check(a,d,j,fingerprint,expected):
    assert A%a==S%d==0
    s,t = A//a,S//d
    x = 3*s-j*t-13*(3*a-j*d)
    y = j*s+3*t-13*(j*a+3*d)
    assert x%26==y%26==0
    x,y = x//26,y//26
    u = B+2*(x*x+y*y)
    assert 26*u==169*(a*a+d*d)+s*s+t*t
    assert B<u<=V and (u%64,u%3,u%2**32)==(27,2,fingerprint)
    assert all((u*u-pow(3,e,p))%p for p in I for e in E)
    for i,v,w in ((4,(x,y),(x+3*a-j*d,y+j*a+3*d)),
                  (2,(x+3*a,y+j*a),(x-j*d,y+3*d))):
        r,t0 = v
        z,f = w
        assert 4*((r*z-t0*f)**2+(r*f+t0*z)**2)==u*u-3**E[i-1]
    rows = tuple(p for i,p in enumerate(F,1) if all(
        r and (r%p==0)==bool((j0&i).bit_count()%2)
        for j0,e in enumerate(E,1)
        for r in [(u*u-pow(3,e,p*p))%(p*p)]))
    assert rows==expected

i,k = divmod(15060395714,22611)
d = 3**k
for q in rp:
    i,j = divmod(i,val(S,q)+1)
    d *= q**j
assert i==0 and S%d==0 and k==22610
assert gcd(d,443713)==577 and 443713==577*769
assert phi(1,48)==97*443713
check(control_a,d,2,2930169179,(29,))
check(a0,d0*3**951,-2,174009051,F[:5])