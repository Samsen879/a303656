from functools import cache
from itertools import product
from math import gcd, isqrt, prod
import subprocess
import sys

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
lo,hi = -(-A//isqrt(26*V)),isqrt(2*V//13)

def divisors(n):
    return sorted({x for j in range(1,isqrt(n)+1) if n%j==0
                   for x in (j,n//j)})

@cache
def phi(g,d):
    n = 3**(g*d)-1
    for j in divisors(d)[:-1]:
        n,r = divmod(n,phi(g,j))
        assert not r
    return n

def odd(n):
    return n//(n&-n)

def shelf(g,ds):
    return prod(odd(phi(g,d)) for d in ds)

a0 = 2*shelf(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d = 97*3**951*shelf(1,(432,816,912,2448,5168,139536))
assert S%d == A%a0 == 0
t = S//d
R = 169*d*d+t*t
assert d%3 == t%3 == 0 and t%13 and A%13 == 0

P0 = (73,956353,5301533)
drop = {2,13,*P0}

def refine(xs):
    xs = set(xs)-{1}
    while True:
        ss = sorted(xs)
        hit = next(((x,y,gcd(x,y)) for k,x in enumerate(ss)
                    for y in ss[:k] if gcd(x,y)>1),None)
        if not hit:
            return ss
        x,y,g = hit
        xs.difference_update((x,y))
        xs.update({g,x//g,y//g}-{1})

def val(n,p):
    e = 0
    while n%p==0:
        n //= p
        e += 1
    return e

ds = divisors(69768)
words = [phi(1,k) for k in ds]
for k in ds:
    if k%12==6:
        j = k//6
        words.extend(gcd(phi(1,k),3**j+1+h*3**((j+1)//2)) for h in (-1,1))
basis = refine(words+[a0,A//C//a0,*drop])
free = [(q,val(A,q),val(a0,q)) for q in basis if q not in drop]
assert len(free)==71 and sorted(e for _,e,_ in free)==[1]*70+[2]
assert A==C*16*13*prod(P0)*prod(q**e for q,e,_ in free)
halves = (free[::2],free[1::2])

assert {h for h in range(5) if any(
    (169*(2**h*u)**2+(2**(4-h)*(A//16)*pow(u,-1,128))**2+R-26*27)%128==0
    for u in range(1,128,2))} == {1,3}

@cache
def tonelli_data(p):
    n,s = p-1,0
    while n%2==0:
        n //= 2
        s += 1
    z = next(z for z in range(2,p) if pow(z,(p-1)//2,p)==p-1)
    return n,s,pow(z,n,p)

def roots(a,p):
    a %= p
    if not a:
        return (0,)
    if pow(a,(p-1)//2,p)!=1:
        return ()
    n,m,c = tonelli_data(p)
    x,t0 = pow(a,(n+1)//2,p),pow(a,n,p)
    while t0!=1:
        j,q = 1,t0*t0%p
        while q!=1:
            j += 1
            q = q*q%p
        y = pow(c,1<<(m-j-1),p)
        c = y*y%p
        x,t0,m = x*y%p,t0*c%p,j
    assert x*x%p==a
    return x,p-x

def local(k,b,p):
    g,h = 169*k*k%p,b*b%p
    out = set()
    for u in (26,-26):
        z = (u-R)%p
        if g:
            raw = ((z+w)*pow(2*g,-1,p)%p for w in roots(z*z-4*g*h,p))
        elif z:
            raw = (h*pow(z,-1,p)%p,)
        else:
            assert h
            raw = ()
        out.update(v for v in raw if v and roots(v,p))
    return sorted(out)

def mark(U,j,p):
    return all((r%p==0)==bool((i&j).bit_count()%2) and r!=0
               for i,e in enumerate(E,1)
               for r in [(U*U-pow(3,e,p*p))%(p*p)])

def mul(z,w):
    a,b = z
    c,d0 = w
    return a*c-b*d0,a*d0+b*c

def certify(a):
    s,r = divmod(A,a)
    assert not r
    U,r = divmod(169*a*a+s*s+R,26)
    if r or U%64!=27 or U%3!=2 or not B<U<=V:
        return
    if not all((U*U-pow(3,e,p))%p for p in I for e in E):
        return
    hits = tuple(p for j,p in enumerate(F,1) if mark(U,j,p))
    for j in (-2,2):
        x,xr = divmod(3*s-j*t-13*(3*a-j*d),26)
        y,yr = divmod(j*s+3*t-13*(j*a+3*d),26)
        if xr or yr:
            continue
        assert U==B+2*(x*x+y*y)
        pairs = (((x,y),(x+3*a-j*d,y+j*a+3*d)),
                 ((x+3*a,y+j*a),(x-j*d,y+3*d)))
        for e,pair in zip((4,2),pairs):
            v,w = mul(*pair)
            assert 4*(v*v+w*w)==U*U-3**E[e-1]
        yield j,U%2**32,hits

def lift_control():
    k = prod(p**val(a0,p) for p in drop)
    unit = a0//k
    for j,p in enumerate(F,1):
        vals = local(k%p,(A//k)%p,p)
        if j<=5:
            g,h = 169*k*k%p,((A//k)%p)**2%p
            squares = {x*x%p for x in range(1,p)}
            assert vals == sorted(w for w in squares
                                  if (g*w+h*pow(w,-1,p)+R%p)%p
                                  in (26%p,-26%p))
            assert unit*unit%p in vals
        p2 = p*p
        g,h,r = 169*k*k%p2,((A//k)%p2)**2%p2,R%p2
        def numer(w):
            return (g*w+h*pow(w,-1,p2)+r)%p2
        def direct(w):
            return mark(numer(w)*pow(26,-1,p2)%p2,j,p)
        for w in vals:
            n = numer(w)
            slope = 2*n*(g-h*pow(w,-2,p))%p
            assert slope
            bad = set()
            for i,e in enumerate(E,1):
                gap = (n*n-26**2*pow(3,e,p2))%p2
                assert (gap%p==0)==bool((i&j).bit_count()%2)
                if gap%p==0:
                    bad.add(-(gap//p)*pow(slope,-1,p)%p)
            assert len(bad)==4
            assert all(not direct(w+p*y) for y in bad)
            assert direct(w+p*next(y for y in range(p) if y not in bad))
            if j==1:
                assert (w,sorted(bad))==(50,[7,15,46,68])
                digit = (unit*unit%p2-w)//p
                assert digit==58 and direct(w+p*digit)
            if j>5:
                print("physical row",p,w,sorted(bad))

def run(ps,kmax,expected_counts):
    M = prod(ps)
    assert all(all(p%j for j in range(2,isqrt(p)+1)) for p in F)
    assert all(A%p or val(A,p)==1 for p in ps)
    assert all(gcd(q,M)==1 for q,_,_ in free)
    for j,p in enumerate(F,1):
        assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
                   for i,e in enumerate(E,1))
    crt = [(M//p)*pow(M//p,-1,p) for p in ps]
    anchor = [13*2**h*3**l*prod(p**g for p,g in zip(P0,bits))
              for h,l,bits in product((1,3),(0,22610),product((0,1),repeat=3))]
    data = [f'{M} {max(ps) if len(ps)==6 else M} {kmax} {len(anchor)}']
    for half in halves:
        data.append(str(len(half)))
        for q,e,start in half:
            data.append(f'{start} {e} {pow(q,2,M)} {pow(q,-2,M)}')
    for k in anchor:
        assert A%k==0
        menus = [local(k%p,A//k%p,p) for p in ps]
        expected = (1,2,4,2,4)+((2,) if len(ps)==6 else ())
        assert tuple(map(len,menus))==expected
        ts = sorted({sum(r*x for r,x in zip(crt,rr))%M for rr in product(*menus)})
        data.append(' '.join(map(str,[len(ts),*ts])))
    proc = subprocess.run([sys.argv[1]],input='\n'.join(data)+'\n',
                          text=True,capture_output=True,check=True)
    output = proc.stdout.splitlines()
    label,*numbers = output[-1].split()
    assert label=="counts" and tuple(map(int,numbers))==expected_counts
    print(ps,output[-1],flush=True)

    witness = []
    for line in output[:-1]:
        i,*codes = map(int,line.split())
        K = anchor[i]
        factors = []
        lower,upper = K.bit_length()-1,K.bit_length()
        for half,bits in zip(halves,codes):
            cost = 0
            for q,e,base in half:
                width = 2 if e==2 else 1
                h = bits&((1<<width)-1)
                assert h<=e
                cost += abs(h-base)
                if h:
                    lower += h*(q.bit_length()-1)
                    upper += h*q.bit_length()
                    factors.append(q**h)
                bits >>= width
            assert not bits and cost<=kmax
        if lower>=hi.bit_length() or upper<lo.bit_length():
            continue
        a = K*prod(factors)
        if not lo<=a<=hi:
            continue
        s = A//a
        for p in ps:
            assert (169*a*a+s*s+R)%p in (26%p,(-26)%p)
        witness.extend(certify(a))
    print("certified",witness,flush=True)
    return witness

accepted = [(-2,174009051,F[:5])]
assert list(certify(a0))==accepted
lift_control()
assert run(F[:5],4,(67343,59536,2048,399,137918464,399))==accepted
assert run(F[:6],6,(2451032,2007328,4096,0,156866048,658504646))==[]
assert run(F[:5]+F[6:],6,(2451032,2007328,4096,0,156866048,118809910))==[]
