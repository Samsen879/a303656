from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from sys import argv

@cache
def phi(n):
    x = 3**n-1
    ds = sorted({d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)})
    for d in ds[:-1]:
        x = div(x,phi(d))
    return x

def div(a,b):
    q,r = divmod(a,b)
    assert r == 0
    return q

F = (73,1181,29,5501,53,956353,5301533)
E = (20748,45220,13260,184756,15708,20020,12540)
I = (7,11,19,23,31,101399)
P,Q = F[-2:]
N = 22610
B,C = 3**92378,3**N
A,S = (B-C)//2,(B+C)//2

J = (3,4,6,8,9,12,17,18,34,36,38,54,57,68,72,76,102,114,136,152,153,
     204,306,342,456,513,612,969,1026,1292,1368,1836,1938,2052,2584,5814,17442,34884)
a0 = 2*C*div(prod(phi(j) for j in J)*gcd(phi(918),3**153+1+3**77),
    4*19927*956353*3886548956077*1162320517*58207944947919348661687*42433591867081431926031613)
d = div(3**13*23676985187207678801*
        prod(phi(j) for j in (272,304,816,2448,2736,8208,139536)),
        1155979998277555969873265235621575441*5641553)
b0,e = div(A,a0),div(S,d)
R = 169*d*d+e*e
V = isqrt(2*B*B+25)
W = 26*V-R
dd = isqrt(W*W-676*A*A)
L,H = isqrt((W-dd-1)//338)+1,isqrt((W+dd)//338)
assert R+26*A>26*B and 2*L>a0 and 2*H<5*a0
assert R%128==26 and a0%169==130 and b0%13==8*e%13
assert a0%(4*C)==2*C and b0%3

def row(U,j,p):
    m = p*p
    vals = [(U*U-pow(3,t,m))%m for t in E]
    return all(z and (z%p==0)==bool((i&j).bit_count()%2)
               for i,z in enumerate(vals,1))

def read(a):
    b = div(A,a)
    x = div(3*b+2*e-13*(3*a+2*d),26)
    y = div(-2*b+3*e-13*(-2*a+3*d),26)
    U = B+2*(x*x+y*y)
    norms = (x*x+y*y,(x+3*a)**2+(y-2*a)**2,
             (x+2*d)**2+(y+3*d)**2,(x+3*a+2*d)**2+(y-2*a+3*d)**2)
    assert tuple(2*z for z in norms)==(U-B,U-C,U+C,U+B)
    assert 26*U==169*a*a+b*b+R and B<U<=V and (U%64,U%3)==(27,2)
    ok = tuple(p for j,p in enumerate(F,1) if row(U,j,p))
    bad = tuple((p,i) for p in I for i,t in enumerate(E,1)
                if (U*U-pow(3,t,p))%p==0)
    return U,ok,bad

U,ok,bad = read(a0)
base = (73,29,5501,53,P)
assert U%2**32==3605247835 and ok==base and not bad
assert sha256(format(U,"x").encode()).hexdigest()==(
    "5af84ac3bdfdb7b95df77b4a127009fb74728b4fb8e32160a06d2368bb60587c")
control = div(a0,56795)*70523
assert gcd(a0,phi(323))==1 and gcd(control,phi(323))==647
U,ok,bad = read(control)
assert U%2**32==1621374171 and not ok and not bad

def roots(x,p):
    x %= p
    if not x:
        return (0,)
    if pow(x,(p-1)//2,p)!=1:
        return ()
    d,k = p-1,0
    while d%2==0:
        d //= 2
        k += 1
    g = next(z for z in range(2,p) if pow(z,(p-1)//2,p)==p-1)
    y,t,c = pow(x,(d+1)//2,p),pow(x,d,p),pow(g,d,p)
    while t!=1:
        i,z = 0,t
        while z!=1:
            z = z*z%p
            i += 1
        g = pow(c,1<<(k-i-1),p)
        y,c,k = y*g%p,g*g%p,i
        t = t*c%p
    assert y*y%p==x
    return y,p-y

def menu(p):
    j = F.index(p)+1
    assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))
    g,h = 169*pow(a0,2,p)%p,pow(b0,2,p)
    ws = set()
    for s in (-26,26):
        c = (R-s)%p
        if g:
            ws.update((z-c)*pow(2*g,-1,p)%p for z in roots(c*c-4*g*h,p))
        elif c:
            ws.add(-h*pow(c,-1,p)%p)
    return sorted({x for w in ws if w for x in roots(w,p)})

def lift29():
    p,m,j = 29,841,F.index(29)+1
    g,h = 169*pow(a0,2,m)%m,pow(b0,2,m)
    inv = pow(26,-1,m)
    out = []
    for x in menu(p):
        U = (g*x*x+h*pow(x,-2,m)+R)*inv%m
        slope = 4*U*(g*x-h*pow(x,-3,p))*inv%p
        assert slope
        veto = {(-(U*U-pow(3,t,m))//p)*pow(slope,-1,p)%p
                for i,t in enumerate(E,1) if (i&j).bit_count()%2}
        assert len(veto)==4
        for k in range(p):
            z = x+p*k
            ok = row((g*z*z+h*pow(z,-2,m)+R)*inv%m,j,p)
            assert ok==(k not in veto)
            if ok:
                out.append(z)
    assert len(out)==200
    return out

def run(q):
    assert q in (0,1181,Q,-Q)
    rows = base+((q,) if q>0 else ())
    need = set(rows) | ({-q} if q<0 else set())
    mods = [32,13,*[841 if p==29 else p for p in rows]]
    sets = [[1,15,17,31],[1],*[lift29() if p==29 else menu(p) for p in rows]]
    M,f = prod(mods),(-q if q<0 else 1)
    terms = [[x*(M//m)*pow(M//m,-1,m)%M for x in s]
             for s,m in zip(sets,mods)]
    scale = 10**12
    lo,hi = scale*L//a0,-(-scale*H//a0)
    cnt,digest,pending = Counter(),sha256(),[]

    def flush():
        layer = [v for _,_,v in pending]
        if not layer:
            return
        while len(layer)>1:
            layer = [layer[i]*layer[i+1] if i+1<len(layer) else layer[i]
                     for i in range(0,len(layer),2)]
        G = gcd(a0,layer[0])
        for c,u,v in pending:
            if G%v:
                continue
            cnt["den divides"] += 1
            digest.update(f"{c},{u},{v}\n".encode())
            if q<0:
                t,p = v//f,f
                m = p*p
                U = (169*(a0//p*u*pow(t,-1,m))**2+
                     (p*b0*t*pow(u,-1,m))**2+R)*pow(26,-1,m)%m
                cnt["omitted base"] += U%p in (1,p-1)
                cnt["omitted exact"] += row(U,F.index(p)+1,p)
            if b0%u:
                continue
            cnt["num divides"] += 1
            a = (a0//v)*u
            if not L<=a<=H or u%3==0 or v%3==0:
                continue
            U,ok,bad = read(a)
            cnt["height"] += 1
            cnt["pass"] += need<=set(ok) and not bad
            print("literal",u,v,U%2**32,ok,bad)
        pending.clear()

    for parts in product(*terms):
        c = sum(parts)%M
        cnt["addresses"] += 1
        for s in (1,2):
            z = f*(c-s)%M
            x,y = z,M
            p0,p1,t0,t1 = 0,1,1,0
            while y:
                h,r = divmod(x,y)
                x,y = y,r
                p0,p1,t0,t1 = p1,p0+h*p1,t1,t0+h*t1
                if t1>M//2:
                    break
                delta = z*t1-M*p1
                if 2*t1*abs(delta)>=M:
                    continue
                v,u = f*t1,s*f*t1+delta
                if (s==1)!=(2*u<=3*v) or not lo*v<=scale*u<=hi*v:
                    continue
                if gcd(v,M)!=1 or gcd(u,f)!=1:
                    continue
                pending.append((c,u,v))
                if len(pending)==4096:
                    flush()
    flush()
    print(q,M,isqrt(f*M-1),dict(cnt),digest.hexdigest())
    assert cnt["pass"]==(q==0)

if len(argv)>1:
    run(int(argv[1]))
else:
    print("PASS: literal five-row anchor and internal-split control")
