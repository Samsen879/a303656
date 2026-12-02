from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import count, product
from math import ceil, floor, gcd, isqrt, prod
import json

J = 78013467072450

@cache
def factoring(n):
    out = []
    for p in count(2):
        if p*p>n:
            break
        e = 0
        while n%p==0:
            n//=p
            e+=1
        if e:
            out.append((p,e))
    if n>1:
        out.append((n,1))
    return out

@cache
def modular_roots(d,p,e):
    q, rs = 1,[0]
    for _ in range(2*e):
        rs = [a+q*k for a in rs for k in range(p) if ((a+q*k)**2-d)%(q*p)==0]
        q *= p
    return rs

@cache
def lattice_roots(d,h):
    m = h*h
    pe = factoring(h)
    mods = [p**(2*e) for p,e in pe]
    co = [m//q*pow(m//q,-1,q) for q in mods]
    return [sum(a*b for a,b in zip(co,rs))%m
            for rs in product(*(modular_roots(d,p,e) for p,e in pe))]

def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]

def plus(a,b,k):
    return a[0]+k*b[0], a[1]+k*b[1]

def reduce(a,b,u,v):
    while True:
        n,m = dot(u,u),dot(v,v)
        if n>m:
            a,b,u,v = b,a,v,u
            n = m
        t,r = divmod(dot(u,v),n)
        if 2*r>n or (2*r==n and t%2):
            t += 1
        if t==0:
            return a,b,u,v
        b,v = plus(b,a,-t),plus(v,u,-t)

@cache
def primitive(d,h,L):
    m = h*h
    B = 0
    while (h << B)<=2*L+h:
        B += 1
    S = 1 << (2*B+18)
    R = isqrt(d*S*S)
    rad2 = (3*h*S*(1<<B))**2
    out = set()
    for root in lattice_roots(d,h):
        a,b = (m,0),(root,1)
        def transform(p):
            x,y = p
            return (S*x+R*y)<<B,(S*x-R*y)<<B
        u,v = transform(a),transform(b)
        for _ in range(B):
            a,b,u,v = reduce(a,b,u,v)
            uu,uv,vv = dot(u,u),dot(u,v),dot(v,v)
            assert 9*uu>=rad2
            det = uu*vv-uv*uv
            kmax = isqrt(rad2*uu//det)
            for k in range(-kmax,kmax+1):
                w = isqrt(rad2*uu-k*k*det)
                for l in range(-(w+k*uv)//uu-1,(w-k*uv)//uu+1):
                    if not -w <= uu*l+k*uv <= w:
                        continue
                    x,y = l*a[0]+k*b[0],l*a[1]+k*b[1]
                    if 0<=x<=L and y>0 and x*x-d*y*y==-m and gcd(x,y)==1:
                        out.update(((x,y),(-x,y)))
            u,v = (u[0]//2,u[1]*2),(v[0]//2,v[1]*2)
    return tuple(sorted(out))

def seeds(d,delta,L):
    return sorted((g*x,g*y) for g in sorted(
                    prod(p**j for (p,_),j in zip(factoring(delta),es))
                    for es in product(*(range(e+1) for _,e in factoring(delta))))
                  for x,y in primitive(d,delta//g,L//g))

@cache
def positive_unit(d):
    t = isqrt(d)
    c,den,a = 0,1,t
    hp,hq,p,q = 0,1,1,0
    while True:
        hp,hq,p,q = p,q,a*p+hp,a*q+hq
        if p*p-d*q*q==1:
            return p,q
        c = den*a-c
        den = (d-c*c)//den
        a = (t+c)//den

@cache
def series(x):
    t = (x-1)/(x+1)
    assert 0<=t<=F(1,3)
    lo = sum(2*t**(2*i+1)/F(2*i+1) for i in range(56))
    return lo,lo+2*t**113/(113*(1-t*t))

LOG2 = series(F(2))
LOG5 = tuple(2*a+b for a,b in zip(LOG2,series(F(5,4))))

@cache
def logunit(p):
    scale = 1<<112
    a = p*scale+isqrt((p*p-1)*scale*scale)
    k = (a//scale).bit_length()-1
    return (k*LOG2[0]+series(F(a,scale<<k))[0],
            k*LOG2[1]+series(F(a+1,scale<<k))[1])

def window(j,b,h,p):
    r = b.bit_length()-h.bit_length()
    if F(b,h)<F(2)**r:
        r -= 1
    assert F(2)**r <= F(b,h) < F(2)**(r+1)
    l,u = logunit(p)
    low = j*LOG5[0]+r*LOG2[r<0]
    hi = j*LOG5[1]+(r+3)*LOG2[r+3>=0]
    return range(max(0,ceil(low/u-F(1,2))),floor(hi/l+F(1,2))+1)

def mul(a,b,d,q):
    return ((a[0]*b[0]+d*a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0])%q)

def power(a,n,d,q):
    b = 1,0
    for bit in bin(n)[2:]:
        b = mul(b,b,d,q)
        if bit=="1":
            b = mul(a,b,d,q)
    return b

def gate(a):
    v = 0
    while a%5==0:
        a//=5
        v+=1
    return v%2==0 and a%5 in (1,4)

def small_groups():
    allowed = [a for a in range(2,101) if isqrt(a)**2!=a]
    groups = defaultdict(set)
    total = 0
    for a,b in product(allowed,repeat=2):
        for h in range(1,isqrt(a*b)+1):
            c = isqrt(a*b-h*h)
            if c*c+h*h==a*b:
                total += 1+bool(c)
                if gate(a):
                    groups[b,h].update({c,-c})
    assert total==9422
    return groups

def big_groups():
    filters = [(q,pow(5,J,q),{s*s%q for s in range(q)}) for q in (64,3,7,11,13,17,19)]
    groups = defaultdict(set)
    counts = Counter()
    for x0,y0 in product(range(513),repeat=2):
        a = x0*x0+y0*y0
        if isqrt(a)**2==a:
            continue
        for x,y in product({x0,-x0},{y0,-y0}):
            counts["nonsquare"]+=1
            h,c = abs(6*x-25*y),25*x+6*y
            if not h:
                counts["collinear"]+=1
                continue
            if not gate(a):
                continue
            counts["5-good"]+=1
            if all((a+t*(2*c+661*t))%q in squares for q,t,squares in filters):
                groups[661,h].add(c)
                counts["filtered"]+=1
    assert dict(counts)=={"nonsquare":1044808,"collinear":40,"5-good":373544,"filtered":3308}
    return groups

def coverage(groups,big):
    depth7 = []
    prod_width = Counter()
    totals = Counter()
    for (b,h),cs in sorted(groups.items()):
        d = prod(p for p,e in factoring(b) if e%2)
        u = positive_unit(d)
        if big:
            assert b==d==661 and u==(16421658242965910275055840472270471049,
                        638728478116949861246791167518480580)
        cap = h*((isqrt(2*u[0])+2)//2+1) if big else h*(isqrt(2*u[0])+1)//2+1
        rows = seeds(d,h,cap)
        for x,y in rows:
            assert y>0 and x*x-d*y*y==-h*h
        assert len(rows)==len(set(rows))
        ns = window(J,b,h,u[0]) if rows else []
        prod_width[len(ns)] += 1
        totals.update(groups=1,cs=len(cs),seeds=len(rows),probes=len(ns)*len(rows))
        live = []
        for n in ns:
            w = power(u,n,d,5**8)
            by7 = defaultdict(list)
            for c in cs:
                by7[c%(5**7)].append(c)
            for seed in rows:
                x,_ = mul(seed,w,d,5**8)
                for c in sorted(by7[x%(5**7)]):
                    assert x!=(c%(5**8))
                    live.append((c,n,seed,x))
        if live:
            depth7.append((b,h,live))
    assert len(depth7)==2
    expected = {"groups":2519,"cs":3307,"seeds":75072,"probes":75072} if big else {
                "groups":954,"cs":2312,"seeds":2644,"probes":3852}
    assert dict(totals)==expected
    assert dict(prod_width)==({1:2519} if big else {0:245,1:351,2:336,3:22})
    print("B=661" if big else "small",json.dumps(dict(totals),sort_keys=True),flush=True)
    print("Depth 7 survivors and mod 5^8 readout",json.dumps(depth7,separators=(",",":")),flush=True)

def controls():
    for d,h,L in ((5,12,31),(13,6,300),(17,1,100),(661,66,2000)):
        expect = [(x,y) for x in range(-L,L+1)
                    if (y:=isqrt((x*x+h*h)//d)) and x*x-d*y*y==-h*h]
        assert seeds(d,h,L)==expect
    # Actual square, native regular last digit, and native critical roots.
    assert 29+2*625+5*625**2==1398**2
    assert list(window(4,5,12,9))==[2]
    assert mul((6,6),power((9,4),2,5,10000),5,10000)==(3126,1398)
    q = 5**8
    b,h,c = 661,7590,558
    a = (90,-282)
    assert (a[0]**2+a[1]**2,b,25*a[0]+6*a[1],abs(6*a[0]-25*a[1]))==(87624,b,c,h)
    eps = positive_unit(b)
    ns = list(window(J,b,h,eps[0]))
    assert ns==[1453471151205]
    seed = (1554367423047867,60457885791357)
    assert seed[0]**2-b*seed[1]**2==-h*h
    assert mul(seed,power(eps,ns[0],b,q),b,q)[0]==c+5**7
    assert mul(seed,power(eps,ns[0]+2*5**6,b,q),b,q)[0]==c
    assert 26*50-36**2==2**2
    eps,seed = (3,2),(-2,2)
    xy = mul(seed,power(eps,5,2,q),2,q)
    unit = power(eps,6,2,q)
    roots = [t for t in range(5**6) if mul(xy,power(unit,t,2,q),2,q)[0]==36]
    assert roots==[9471,13965]
    ns = list(window(J,50,2,3))
    assert ns==[71228496880318,71228496880319,71228496880320]
    assert [(n-5)//6%5**6 for n in ns if n%6==5]==[6094]
    print("Independent brute seed windows, true square, regular last digit, and full critical phase pass",flush=True)

if __name__=="__main__":
    controls()
    coverage(small_groups(),False)
    coverage(big_groups(),True)
