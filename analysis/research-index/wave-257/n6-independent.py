from collections import defaultdict
from contextlib import redirect_stdout
from functools import cache
from fractions import Fraction as F
from hashlib import sha256
from io import StringIO
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
import json
import sys
from subprocess import run

base=Path(sys.argv[1]).resolve()
run([sys.executable,'-I','-B',str(Path(__file__).with_name('n6-replay.py')),
     'provision',str(base),sys.argv[2]],check=True,capture_output=True)
sys.path.insert(0,str(base/'independent'))
from rebuild import A,B,C,S,PRIMES,INERT,EXPONENTS,reconstructed
from plus_stock import stock
from plus_catalog_dual import run as catalog

payload=[]
write=Path.write_text
def capture(path,text,*args,**kwargs):
    assert path.name=='plus-catalog-dual.json'
    payload.append(text)
    return len(text)
Path.write_text=capture
try:
    with redirect_stdout(StringIO()):
        catalog()
finally:
    Path.write_text=write
raw,=payload
assert sha256(raw.encode()).hexdigest()=='dcd12a7340518aba1ea33ddf031553cd541e6d129e36de57e5587c36cbda6947'
words=json.loads(raw)['catalog']
assert len(words)==8749

P,Q=PRIMES[-2:]
I={P:pow(7,(P-1)//4,P),Q:pow(2,(Q-1)//4,Q)}
assert all(i*i%p==p-1 for p,i in I.items())
assert S%P==P-1 and S%Q==Q-1
menu=stock()
assert prod(p**e for p,e in menu)==S//C
V=isqrt(2*B*B+25)
assert 4*(2*V-2*S)<17*A and (2*V-2*A)%128==66

def valuation(p):
    x=A
    h=0
    while x%p==0:
        x//=p
        h+=1
    return h
v={p:valuation(p) for p in PRIMES+INERT}

def row(p,j):
    q=p*p
    roots=tuple(pow(3,e,q) for e in EXPONENTS)
    wants=tuple((i&j).bit_count()%2 for i in range(1,8))
    assert all((r%p==1)==bool(w) for r,w in zip(roots,wants))
    def ok(value):
        U2=(value*pow(2,-1,q))**2%q
        return all((U2-r)%q and ((U2-r)%p==0)==bool(w) for r,w in zip(roots,wants))
    A0=A%q
    regular={}
    critical=defaultdict(set)
    if p not in I:
        for a in range(1,p):
            b=A0*pow(a,-1,p)%p
            key=(a*a+b*b)%p
            if a*a%p!=b*b%p:
                regular[key]=a
            else:
                critical[key].add(a)
    @cache
    def pick(T,d_mod):
        if v[p]>=2 and ok(T):
            return p,p*q
        if p in I:
            preferred={I[p]*(d_mod+sign*pow(d_mod,-1,p))%p for sign in (-1,1)}
            candidates=((z,False) for z in sorted(preferred) if z)
        else:
            keys={(2*s-T)%p for s in (-1,1)}
            candidates=(item for key in keys for item in
                        ([(regular[key],False)] if key in regular else
                         [(a,True) for a in sorted(critical[key])]))
        for a,fixed in candidates:
            for t in range(1 if fixed else 5):
                u=a+t*p
                b=A0*pow(u,-1,q)%q
                if ok(T+u*u+b*b):
                    return u,q
        return None
    return pick

def inert(p):
    A0=A%p
    forbidden={pow(3,e,p) for e in EXPONENTS}
    def ok(T):
        return (T*pow(2,-1,p))**2%p not in forbidden
    @cache
    def pick(T):
        if v[p]>=2 and ok(T):
            return p,p*p
        for u in range(1,min(p,4*(2*len(forbidden))+2)):
            b=A0*pow(u,-1,p)%p
            if ok(T+u*u+b*b):
                return u,p
        return None
    return pick

def d_mod(word,p):
    return prod(pow(q,e,p) for (q,_),e in zip(menu,word['exponents']))%p

rows={p:row(p,j) for j,p in enumerate(PRIMES,1)}
inerts={p:inert(p) for p in INERT}
steps=[]
for p,choose in rows.items():
    words=[w for w in words if choose(w['T_mod']%(p*p),d_mod(w,p) if p in I else 0)]
    steps.append(len(words))
for p,choose in inerts.items():
    words=[w for w in words if choose(w['T_mod']%p)]
    steps.append(len(words))
assert steps==[6806,5247,2239,1645]+[999]*9
assert sha256(b''.join(sorted(bytes(w['exponents']) for w in words))).hexdigest()==(
    '034307c4b89e3e48552d8bb30d677e723a4bda8fb5aa11be8968fdee7747ba4c')
assert all(w['T_mod']%128==114 for w in words)
print('Independent finite trace image and survivor digest reproduce all 999 words')

h0,h1=68,76
for p,h in ((P,h0),(Q,h1)):
    assert pow(3,h,p)==1 and pow(3,646,p)==p-1
    assert pow(3,h//2,p)!=1 and pow(3,4,p)!=1
A0=[pow(3,j*h0//4,P) for j in range(4)]
A1=[pow(3,j*h1//4,Q) for j in range(4)]
assert len(set(A0))==len(set(A1))==4
def key(x,y):
    x0=pow(x,h0//4,P)
    y0=pow(y,h1//4,Q)
    return (pow(x,h0,P),pow(y,h1,Q),
            min((x0*a%P,y0*b%Q) for a,b in zip(A0,A1)))

tables={pair:{} for pair in product((1,-1),repeat=2)}
for w in words:
    roots=[]
    for p in (P,Q):
        d=d_mod(w,p)
        ri={I[p]*(j*d+k*pow(d,-1,p))%p for j,k in product((-1,1),repeat=2)}
        assert 0 not in ri and len(ri)==4
        roots.append(ri)
    for (s,t),matrix in tables.items():
        entries=defaultdict(set)
        for x,y in product(*roots):
            entries[key(pow(x,s,P),pow(y,t,Q))].add((x,y))
        assert len(entries)==8 and not entries.keys()&matrix.keys()
        for idx,points in entries.items():
            (x,y),=sorted(points)[:1]
            assert points=={(x,y),(-x%P,-y%Q)}
            matrix[idx]=w
assert all(len(t)==7992 for t in tables.values())
rec,(a,b,*_)=next(reconstructed())
k=rec['phase']
def seed(p):
    if a%p:
        return 1,a*pow(3,-k,p)%p
    return -1,b*pow(3,k,p)%p
s,x=seed(P)
t,y=seed(Q)
assert key(pow(x,s,P),pow(y,t,Q)) not in tables[s,t]
print('Independent log-free quotient: 7992 injective keys per sign pattern, two opposite roots each')

ev=words[0]['exponents']
d=prod(q**e for (q,_),e in zip(menu,ev))
e,rem=divmod(S,d)
assert rem==0
word=0
radix=1
for (_,cap),z in zip(menu,ev):
    word+=radix*z
    radix*=cap+1
assert word==464788992
T=d*d+e*e
assert 2*V-2*A-T>=80
def fuse(x,m,y,n):
    return x+m*((y-x)*pow(m,-1,n)%n),m*n
x,m=fuse(2,64,3,9)
for p,choose in rows.items():
    y,q=choose(T%(p*p),d%p if p in I else 0)
    x,m=fuse(x,m,-y%q,q)
for p,choose in inerts.items():
    y,q=choose(T%p)
    x,m=fuse(x,m,-y%q,q)
den=m+1
lo=isqrt(A*den*den)+1
a=F(lo+(x-lo)%m,den)
b=A/a
assert a.denominator>1 and a*a>A and (a-b)**2<4
assert sha256(format(a.numerator,'x').encode()).hexdigest()!=(
    'be6b27af8cfd12e543492f23e274338a6126e5bc62aa21505a9e68eafa3288a0')
U=(a*a+b*b+T)/2
assert B<U<=V
def mod(z,q):
    return z.numerator*pow(z.denominator,-1,q)%q
assert (mod(U,64),mod(U,3))==(27,2)
for j,p in enumerate(PRIMES,1):
    for i,h in enumerate(EXPONENTS,1):
        q=p*p
        r=(mod(U,q)**2-pow(3,h,q))%q
        assert r and (r%p==0)==bool((i&j).bit_count()%2)
assert all((mod(U,p)**2-pow(3,h,p))%p for p,h in product(INERT,EXPONENTS))
x,y=(b-a)/2,F(e-d,2)
assert U==B+2*(x*x+y*y)
assert 4*((x*(x+a)-y*(y+d))**2+(x*(y+d)+y*(x+a))**2)==U*U-B*B
assert 4*(((x+a)*x-y*(y+d))**2+((x+a)*(y+d)+y*x)**2)==U*U-C*C
assert 10000*(25+U*U)//(25+B*B)==15746
print('Distinct rational CRT construction passes every native condition and height floor 15746')
