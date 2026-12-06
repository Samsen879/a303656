from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
from runpy import run_path
from subprocess import run
import sys

globals().update({k:v for k,v in run_path("five.py").items()
                  if not k.startswith("_")})

N, Q = 22610, 65536
P0, P1 = 956353, 5301533
T5 = (73,1181,29,53,P0)
V = isqrt(2*B*B+25)
z = seed(right,35424943221)//3**18189
G = prod(q**e for q,e in active)

def integer_at(a,d):
    s,ar = divmod(A,a)
    t,dr = divmod(S,d)
    assert ar==dr==0 and (s-a)%2==(t-d)%2==0
    x,y = (s-a)//2,(t-d)//2
    U = B+2*(x*x+y*y)
    assert 2*U==a*a+s*s+d*d+t*t
    assert B<U<=V and (U%64,U%3)==(27,2)
    assert sum(c*c for c in twice_mul(x,y,x+a,y+d))==U*U-B*B
    assert sum(c*c for c in twice_mul(x+a,y,x,y+d))==U*U-C*C
    return U,a,s,d,t

def profile(U):
    return tuple(p for j,p in enumerate(F,1) if row(U,j,p))

def inert(U):
    return all((U*U-pow(3,e,p))%p for p in I for e in E)

def reconstruct(i,j,k,l,r,tag):
    fi,fj = right[0][i-1][0],right[0][j-1][0]
    assert z%fj==0 and ((S//C)//z)%fi==0
    a = K*product_at(half[0],l)*product_at(half[1],r)
    out = integer_at(a,z//fj*fi*3**k)
    U = out[0]
    assert U%2**32==tag and profile(U)==T5 and inert(U)
    return out

rows = [reconstruct(*v) for v in (
    (13,16,20205,3294714,17702807,2097339163),
    (3,17,20488,2383320,19545621,4139063835),
    (3,17,20488,3734748,2972934,3103411675),
    (3,17,20488,6650278,9522086,3545903195),
)]

def ceil(x,y):
    return -(-x//y)

def series(x):
    t = (x-1)/(x+1)
    y,s = t,Fraction(0)
    for j in range(34):
        s += 2*y/(2*j+1)
        y *= t*t
    return s,s+2*y/(69*(1-t*t))

L2,L3 = series(Fraction(2)),series(Fraction(3))

@cache
def logs(x):
    e = x.bit_length()-1
    k = max(0,e-34)
    n = x>>k
    l = series(Fraction(n,1<<(e-k)))[0]
    h = series(Fraction(n+(k>0),1<<(e-k)))[1]
    l = Q*(e*L2[0]+l)/L3[1]
    h = Q*(e*L2[1]+h)/L3[0]
    return l.numerator//l.denominator,ceil(h.numerator,h.denominator)

def all_plus():
    M = 384*prod(F)
    menu,d0 = right
    t0,rem = divmod(S//C,d0*prod(q**e for q,e in menu))
    assert not rem
    bot = logs(ceil(S,isqrt(2*V)))[0]
    top = logs(isqrt(2*V))[1]
    powers = [pow(3,k,M) for k in range(N+1)]
    items = [(e,logs(q),[pow(q,i,M) for i in range(e+1)])
             for q,e in reversed(menu)]
    tail = [0]*(len(items)+1)
    for i in range(len(items)-1,-1,-1):
        e,(_,h),_ = items[i]
        tail[i] = tail[i+1]+e*h
    def walk(i,d,t,lo,hi,code):
        if lo>top or hi+tail[i]+N*Q<bot:
            return
        if i==len(items):
            for k in range(max(0,ceil(bot-hi,Q)),min(N,(top-lo)//Q)+1):
                x,y = d*powers[k]%M,t*powers[N-k]%M
                yield (x*x+y*y)%M,code*(N+1)+k
            return
        e,(l,h),pp = items[i]
        for j in range(e+1):
            yield from walk(i+1,d*pp[j]%M,t*pp[e-j]%M,
                            lo+j*l,hi+j*h,code*(e+1)+j)
    return walk(0,d0%M,t0%M,*logs(d0),0)

def plus_check():
    M = 384*prod(F)
    keys = defaultdict(list)
    for i,(U,a,s,d,t) in enumerate(rows):
        L = a*a+s*s
        for sg in (-2,2):
            R = 310+384*((sg-310)*pow(384,-1,P0)%P0)
            keys[(R-L)%(384*P0)].append((i,L%M))
    c = Counter()
    for R,code in all_plus():
        c['total'] += 1
        for i,L in keys[R%(384*P0)]:
            c[i,'anchor'] += 1
            u = ((R+L)%M)//2
            if not all(u%p in (1,p-1) for p in T5):
                continue
            U,a,s,d0,t0 = rows[i]
            d = seed(right,code)
            assert d in (d0,t0) and (a*a+s*s+d*d+(S//d)**2)//2==U
            c[i,'same target'] += 1
    assert c['total']==606168
    assert [c[i,'anchor'] for i in range(4)]==[26,8,8,8]
    assert [c[i,'same target'] for i in range(4)]==[2]*4
    print('plus',dict(c))

@cache
def tonelli(p):
    n,m = p-1,0
    while n%2==0:
        n//=2
        m+=1
    z = next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
    return n,m,pow(z,n,p)

def roots(a,p):
    a %= p
    if not a:
        return (0,)
    if pow(a,(p-1)//2,p)!=1:
        return ()
    n,m,c = tonelli(p)
    t,x = pow(a,n,p),pow(a,(n+1)//2,p)
    while t!=1:
        j,q = 1,t*t%p
        while q!=1:
            j+=1
            q=q*q%p
        y = pow(c,1<<(m-j-1),p)
        c = y*y%p
        x,t,m = x*y%p,t*c%p,j
    assert x*x%p==a
    return x,p-x

def project(g,h,T,p):
    rr = set()
    for s in (-1,1):
        c = (2*s-T)%p
        if g%p:
            xx = [(c+r)*pow(2*g,-1,p)%p for r in roots(c*c-4*g*h,p)]
        else:
            assert h%p
            xx = [h*pow(c,-1,p)%p] if c else []
        rr.update(w for w in xx if w and roots(w,p))
    return sorted(rr)

def crt(X,m,Y,p):
    k = pow(m,-1,p)
    return [x+m*((y-x)*k%p) for x in X for y in Y],m*p

def minus_check(q1):
    K0 = K//gcd(K,P0*P1)
    assert all(A%p==0 and A%(p*p) and G%p for p in (P0,P1))
    m = 32*P0*q1
    query,meta = [],[]
    for d in (rows[0][3],rows[1][3]):
        t = S//d
        T = d*d+t*t
        W = 2*V-T
        D = isqrt(W*W-4*A*A)
        lo,hi = isqrt(ceil(W-D,2)-1)+1,isqrt((W+D)//2)
        for b in range(4):
            k = K0*prod(p for i,p in enumerate((P0,P1)) if b>>i&1)
            j,rem = divmod(A,k*G)
            assert rem==0 and val(k,2)==1 and k%3
            g,h = k*k,(A//k)**2
            dy = [w for w in range(32) if (g*w+64+T)%128==54]
            keys,mm = crt(dy,32,project(g%P0,h%P0,T%P0,P0),P0)
            keys,mm = crt(keys,mm,project(g%q1,h%q1,T%q1,q1),q1)
            assert mm==m and len(keys)==4
            l,r = logs(ceil(lo,k))[0],logs(hi//k)[1]
            query.extend(f'{w} {len(meta)} {l} {r}' for w in keys)
            meta.append((k,j,d,T))
    lines = [f'{m} {len(query)}',*query]
    for side in half:
        lines.append(str(len(side)))
        for q,e in reversed(side):
            l,h = logs(q)
            lines.append(f'{e} {pow(q,2,m)} {pow(q,-2,m)} {l} {h}')
    out = run(['./batch'],input='\n'.join(lines)+'\n',capture_output=True,
              text=True,check=True)

    total = Counter()
    M = prod(F)
    pw = {(q,k):pow(q,2*k,M) for q,e in active for k in range(e+1)}
    mods = [(k*k%M,j*j%M,T%M) for k,j,d,T in meta]
    for line in out.stdout.splitlines():
        ix,l,r = map(int,line.split())
        total[ix] += 1
        a2,s2,T = mods[ix]
        for side,code in zip(half,(l,r)):
            for q,e in side:
                code,h = divmod(code,e+1)
                a2 = a2*pw[q,h]%M
                s2 = s2*pw[q,e-h]%M
            assert code==0
        u = (a2+s2+T)*pow(2,-1,M)%M
        assert u%P0 in (1,P0-1) and u%q1 in (1,q1-1)
        assert any(u%p not in (1,p-1) for p in T5)
        if q1==P1:
            k,_,d,_ = meta[ix]
            a = k*product_at(half[0],l)*product_at(half[1],r)
            U = integer_at(a,d)[0]
            assert inert(U) and P0 in profile(U) and P1 in profile(U)
            print('control',ix,l,r,U%2**32,profile(U))
    counts = [total[i] for i in range(8)]
    assert counts == {
        5501:[312,300,280,288,355,343,314,297],
        P1:[0,1,0,0,1,1,0,0],
    }[q1]
    print(q1,counts)

if len(sys.argv)==1:
    plus_check()
else:
    minus_check(int(sys.argv[1]))
