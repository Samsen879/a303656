import json, sys
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import isqrt, prod
from pathlib import Path

sys.path.insert(0,"independent")
from rebuild import A,B,C,S,PRIMES,INERT,EXPONENTS,reconstructed
from plus_stock import stock
from plus_joint_certificate import P0 as P,P1 as Q,d_roots,square_roots
from phase_quotient import psi,MOD,PERIOD,phase_to_target

N,V = 22610,isqrt(2*B*B+25)
bar = MOD//2
assert PERIOD==1292 and S%128==25 and A%32==16
assert 4*(2*V-2*A)<17*S
assert pow(3,(Q-1)//2,Q)==Q-1 and Q%4==1
assert psi(P-1,1)%bar==psi(1,Q-1)%bar==0
assert all(pow(9,646,p)==1 for p in (P,Q))
assert all(not (pow(9,646//r,P)==pow(9,646//r,Q)==1)
           for r in (2,17,19))

def chi(x):
    assert x%2
    return 1 if x%8 in (1,7) else -1

def leg(x):
    c = pow(x,(Q-1)//2,Q)
    assert c in (1,Q-1)
    return 1 if c==1 else -1

def sig(n):
    return psi(n%P,n%Q)%bar,chi(n)*leg(n)

pm = stock()
def half(blocks):
    out = [(0,1,0,1)]
    stride = 1
    for p,e in blocks:
        q,t = sig(p)
        out = [((r+j*q)%bar,s*t**j,k+j*stride,d*p**j)
               for r,s,k,d in out for j in range(e+1)]
        stride *= e+1
    return out

left,right = half(pm[:16]),half(pm[16:])
L = len(left)
assert (L,len(right))==(98304,8192)
coarse,refined,boxes = defaultdict(list),defaultdict(list),defaultdict(list)
for q,t,i,d in left:
    coarse[q].append(i)
    refined[q,t].append(i)
    boxes[q,t,chi(d)].append(d)
for ds in boxes.values():
    ds.sort()

def decode(n):
    d = 1
    for p,e in pm:
        n,j = divmod(n,e+1)
        d *= p**j
    assert n==0
    return d

anchors = {r["tag"]:(r["phase"],a) for r,(a,_,_,_) in reconstructed()}
def core(tag,strip):
    k,a = anchors[tag]
    a//=3**k
    for p in strip:
        while a%p==0:
            a//=p
    return a

menu = Path("chart_audit/menu.json").read_bytes()
assert sha256(menu).hexdigest()==(
    "f1775cb066a8ebd7f45f2f8e89829ea5ee84fd364ad800917219d00cc947b648")
minus = [int(r["hex"],16) for r in json.loads(menu)["menu"]]
a,rem = divmod(core(1696183643,(2,P,Q,18445783))*2*30091*
               3391809627362115990942509466241,1743831169)
assert rem==0
cases = [a]
for tag,v,i,j,add,remove in ((1462114907,3,0,0,53,22),
                            (1462114907,3,0,1,50,27),
                            (1696183643,1,1,1,31,28),
                            (1696183643,1,1,1,31,29)):
    a,rem = divmod(core(tag,(2,P,Q))*2**v*P**i*Q**j*minus[add],minus[remove])
    assert rem==0
    cases.append(a)

def solve(a,index):
    b,rem = divmod(A,a)
    assert rem==0 and (a%3==0)!=(b%3==0)
    assert {((z&-z).bit_length()-1) for z in (a,b)}=={1,3}
    r = (a if a%4==2 else b)//2
    r2 = r*r%32
    s = {1:1,17:-1}[r2]
    W = 2*V-a*a-b*b
    delta = isqrt(W*W-4*S*S)
    lo,hi = isqrt((W-delta+1)//2-1)+1,isqrt((W+delta)//2)
    windows = {}
    for parity in (0,1):
        l,h = (1,N-1) if parity else (2,N-2)
        windows[parity] = ((lo+3**h-1)//3**h,hi//3**l)

    U0,V0 = d_roots(a,b,P),d_roots(a,b,Q)
    sq0,sq1 = {u*u%P for u in U0},{v*v%Q for v in V0}
    target0,target = defaultdict(set),defaultdict(set)
    for u,v in product(U0,V0):
        if u>P-u or v>Q-v:
            continue
        q = psi(u,v)%bar
        target0[q].add((u,v))
        target[q,s*leg(v)].add((u,v))

    raw,hit,collisions = defaultdict(set),defaultdict(set),defaultdict(set)
    envelope = 0
    for q,t,j,R in right:
        for w,rs in target0.items():
            for i in coarse.get((w-q)%bar,()):
                raw[i+L*j].update(rs)
        for (w,z),rs in target.items():
            key = ((w-q)%bar,z*t)
            for i in refined.get(key,()):
                hit[i+L*j].update(rs)
                collisions[w,z].add(i+L*j)
            for h in (-1,1):
                ds = boxes.get((*key,h))
                if ds:
                    low,high = windows[int(s*h*chi(R)==-1)]
                    f = bisect_left(ds,(low+R-1)//R)
                    envelope += f<len(ds) and ds[f]*R<=high
    assert envelope==0

    for code in sorted(raw):
        D = decode(code)
        direct = {k for k in range(646) if
                  (D*pow(3,k,P))**2%P in sq0 and
                  (D*pow(3,k,Q))**2%Q in sq1}
        found = set()
        for u,v in hit.get(code,()):
            kk = {phase_to_target(D%P,D%Q,x,y)
                  for x,y in product((u,P-u),(v,Q-v))}
            kk.discard(None)
            assert len(kk)==2 and len({k%646 for k in kk})==1
            found.update(k%646 for k in kk)
        assert direct and found=={k for k in direct if chi(D)*(-1)**k==s}
        if index==0 and code==439080712:
            assert direct=={248} and not found and lo<=D*3**283<=hi
    if index==1:
        assert collisions[347121453,1]=={238971123,246541220}
        assert 238971123+246541220!=805306367
    print("ENDPOINT",index,r2,len(raw),len(hit),envelope,sorted(hit))
    return len(raw),len(hit)

assert [solve(a,i) for i,a in enumerate(cases)]==[(6,0),(4,4),(2,2),(2,2),(2,2)]
a = cases[0]
b = A//a
p = 1181
L0 = (a*a+b*b)%p
assert (L0,S%p)==(850,262)
assert all(not square_roots((t-L0)**2-4*(S%p)**2,p) for t in (2,-2))

def observe(a,d):
    b = A//a
    e = S/d
    assert a*b==A and d*e==S
    U = (a*a+b*b+d*d+e*e)/2
    def mod(x,p):
        return x.numerator*pow(x.denominator,-1,p)%p
    assert B<U<=V and (mod(U,64),mod(U,3))==(27,2)
    x,y = Fraction(b-a,2),(e-d)/2
    assert U==B+2*(x*x+y*y)
    assert 4*((x*(x+a)-y*(y+d))**2+(x*(y+d)+y*(x+a))**2)==U*U-B*B
    assert 4*(((x+a)*x-y*(y+d))**2+((x+a)*(y+d)+y*x)**2)==U*U-C*C
    rows = []
    for j,p in enumerate(PRIMES,1):
        r = mod(U,p*p)
        diffs = [(r*r-pow(3,E,p*p))%(p*p) for E in EXPONENTS]
        if all(v and (v%p==0)==bool((i&j).bit_count()%2)
               for i,v in enumerate(diffs,1)):
            rows.append(p)
    bad = [(p,i) for p in INERT for i,E in enumerate(EXPONENTS,1)
           if (mod(U,p)**2-pow(3,E,p))%p==0]
    return U,rows,bad

U,rows,bad = observe(cases[0],Fraction(decode(439080712)*3**283))
assert U.denominator==1 and U.numerator%2**32==3061855195
print("INTEGER_CONTROL",U.numerator%2**32,rows,bad)

m = 104019785051769462095771864845137308463339367200450635797198152
r = 78209619230436217846986893553161810030715616308602939518196211
assert m==72*prod(p*p for p in PRIMES)*prod(INERT)
assert r%8==3 and r%9==3
den = m+1
low = isqrt(S*den*den)+1
d = Fraction(low+(r-low)%m,den)
e = S/d
assert d.denominator!=1 and (d-e)**2<4
assert all(d.numerator*d.denominator*e.numerator*e.denominator%p
           for p in PRIMES+INERT)
U,rows,bad = observe(cases[3],d)
assert rows==list(PRIMES) and not bad
assert sha256(format(d.numerator,"x").encode()).hexdigest()==(
    "32d7e4dd6f255e4e44a2097c5b3a7c6e8f64763cc66e80831bf49ed32c01554a")
print("RATIONAL_PLUS",10000*(25+U*U)//(25+B*B))
