import json, sys
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path

sys.path[:0] = ["independent", "root"]
from rebuild import A, S, B, C, PRIMES, INERT, EXPONENTS, reconstructed
from exactlogs import scaled_bounds
from plus_stock import stock
from plus_catalog_dual import products
from plus_joint_certificate import P0, P1, M

N, V, SCALE = 22610, isqrt(2*B*B+25), 10**6
J, p, q = 64570081, 73, 29
assert p == PRIMES[0] and q == PRIMES[2] and A%32 == 16
assert A%P0 == 0 and A%(P0*P0) != 0
for j,z in ((6,P0),(7,P1)):
    assert all(pow(3,e,z)==1 for i,e in enumerate(EXPONENTS,1)
               if (i&j).bit_count()%2)
assert 1871*34511 == J
assert all(all(t%d for d in range(2,isqrt(t)+1)) for t in (1871,34511))

raw = Path("chart_audit/menu.json").read_bytes()
assert sha256(raw).hexdigest() == (
    "f1775cb066a8ebd7f45f2f8e89829ea5ee84fd364ad800917219d00cc947b648")
menu = [(int(t["hex"],16),t["e"]) for t in json.loads(raw)["menu"]]
assert prod(z**c for z,c in menu) == A//C
assert all(gcd(z,w)==1 for (z,_),(w,_) in combinations(menu,2))
assert dict(menu)[J]==1 and gcd(J,S)==1
atoms = (5,7,13,19)
caps = tuple(dict(menu)[t] for t in atoms)
assert caps == (1,1,1,2)
pm = stock()
assert prod(e+1 for z,e in pm) == 805306368

def interval(bound, P):
    sq = isqrt(bound*bound-4*P*P)
    return isqrt((bound-sq+1)//2-1)+1, isqrt((bound+sq)//2)

# Enumerate all plus endpoint words meeting the necessary plus-axis height.
w = 2*V-2*A
top = isqrt(w)
bot = (S+top-1)//top
left, right = sorted(products(pm[:16])), products(pm[16:],top)
keys = [r[0] for r in left]
catalog = []
for h,hc,hi in right:
    low = bisect_left(keys,(bot+h-1)//h)
    high = bisect_right(keys,top//h)
    for l,lc,li in left[low:high]:
        d,e = h*l,C*hc*lc
        t = d*d+e*e
        if t <= w:
            assert d*e == S
            catalog.append((t,d,li+hi))
assert len(catalog)==8749 and len({d for t,d,_ in catalog})==8749
catalog.sort()

coarse, base, large = {}, {}, {}
second, third = defaultdict(dict), defaultdict(dict)
F = 128*M
for item in catalog:
    t = item[0]
    head = t%128
    key = (head,t%p)
    coarse.setdefault(head,item)
    base.setdefault(key,item)
    second[key].setdefault(t%(p*p),item)
    third[key].setdefault((t%(p*p),t%(q*q)),item)
    large.setdefault(t%F,item)
print("BUCKET SIZE",len(coarse),len(base),sum(map(len,second.values())),
      sum(map(len,third.values())),len(large),flush=True)

def row(U,j,z):
    for i,e in enumerate(EXPONENTS,1):
        v = (pow(U,2,z*z)-pow(3,e,z*z))%(z*z)
        if not v or (v%z==0)!=bool((i&j).bit_count()%2):
            return False
    return True

allow = {z:{2*u%(z*z) for u in range(z*z) if row(u,j,z)}
         for j,z in ((1,p),(3,q))}
assert all({v%z for v in allow[z]}=={2,z-2} for z in (p,q))

def crt(u,v):
    r = (u+P0*((v-u)*pow(P0,-1,P1)%P1))%M
    return (r+M*((54-r)*pow(M,-1,128)%128))%F

targets = [crt(u,v) for u,v in product((-2,2),repeat=2)]
lo,hi = interval(2*V-2*S,A)
loL,hiH = scaled_bounds(lo)[0],scaled_bounds(hi)[1]
opts = []
for exps in product(*(range(c+1) for c in caps)):
    small = prod(z**e for z,e in zip(atoms,exps))
    for nu,i,j,s in product((1,3),(0,1),(0,1),(1871,34511)):
        m = small*2**nu*P0**i*P1**j*s
        opts.append((m,scaled_bounds(m),(exps,nu,i,j,s)))
assert len(opts)==len({x[0] for x in opts})==384

def check(a,b,d,note):
    e,rem = divmod(S,d)
    assert rem==0 and a*b==A and a%2==b%2==0
    U = (a*a+b*b+d*d+e*e)//2
    assert B<U<=V and (U%64,U%3)==(27,2)
    x,y = (b-a)//2,(e-d)//2
    assert U==B+2*(x*x+y*y)
    assert 4*((x*(x+a)-y*(y+d))**2+(x*(y+d)+y*(x+a))**2)==U*U-B*B
    assert 4*(((x+a)*x-y*(y+d))**2+((x+a)*(y+d)+y*x)**2)==U*U-C*C
    rr = tuple(z for j,z in enumerate(PRIMES,1) if row(U,j,z))
    bad = tuple((z,i) for z in INERT for i,e in enumerate(EXPONENTS,1)
                if (pow(U,2,z)-pow(3,e,z))%z==0)
    name,key,word = note
    code,radix = 0,1
    for digit,(_,cap) in zip(word,pm):
        code += digit*radix
        radix *= cap+1
    print("CONTROL",name,key,code,U%2**32,10000*(25+U*U)//(25+B*B),
          rr,bad,sha256(format(U,"x").encode()).hexdigest(),flush=True)
    return rr,bad

def best(items,lim):
    return min((it for it in items if it[0]<=lim),default=None)

ct, seen, controls = Counter(), set(), set()
slo,shi = min(x[0] for x in opts),max(x[0] for x in opts)
for rec,(a,_,_,_) in reconstructed():
    c = a//3**rec["phase"]
    for z in (2,P0,P1,J,*atoms):
        while c%z==0:
            c//=z
    if c in seen:
        continue
    seen.add(c)
    cl,ch = scaled_bounds(c)
    assert c*shi<lo and c*slo*C>hi
    for s,(sl,sh),address in opts:
        alpha = c*s
        start = max(0,-((ch+sh-loL)//SCALE))
        stop = min(N,(hiH-cl-sl)//SCALE)+1
        for k in range(start,stop):
            ct["envelope"] += 1
            a = alpha*3**k
            if not lo<=a<=hi:
                continue
            b,rem = divmod(A,a)
            assert rem==0
            L = a*a+b*b
            assert L<=2*V-2*S
            r = (a if a%4==2 else b)//2
            if r*r%16!=1:
                continue
            ct["axis_head"] += 1
            assert 0<k<N
            key = (rec["tag"],address,k)
            head,lim = (54-L)%128,2*V-L
            id0 = best([coarse[head]] if head in coarse else [],lim)
            ks = [(head,(sig-L)%p) for sig in (2,-2)]
            id1 = best([base[t] for t in ks if t in base],lim)
            R73,R29 = L%(p*p),L%(q*q)
            id2 = best([it for t in ks for r73,it in second.get(t,{}).items()
                        if (R73+r73)%(p*p) in allow[p]],lim)
            id3 = best([it for t in ks for (r73,r29),it in third.get(t,{}).items()
                        if (R73+r73)%(p*p) in allow[p]
                        and (R29+r29)%(q*q) in allow[q]],lim)
            for name,it in zip(("height_heads","base73","exact73","exact73_29"),
                               (id0,id1,id2,id3)):
                ct[name] += it is not None
            assert (id3 is None or id2 is not None)
            assert (id2 is None or id1 is not None)
            assert (id1 is None or id0 is not None)
            if id2 is not None and "coarse_wrong" not in controls and not row((L+id0[0])//2,1,p):
                controls.add("coarse_wrong")
                check(a,b,id0[1],("coarse_wrong",key,id0[2]))
                check(a,b,id2[1],("coarse_repaired",key,id2[2]))
            if id3 is not None and "two_exact" not in controls:
                controls.add("two_exact")
                rr,bad = check(a,b,id3[1],("two_exact",key,id3[2]))
                assert p in rr and q in rr
            assert all((t-L)%F not in large for t in targets)

assert controls=={"coarse_wrong","two_exact"}
assert len(seen)==10 and len(seen)*len(opts)==3840
assert sha256(b"".join(format(c,"x").encode()+b"\n" for c in sorted(seen))).hexdigest()==(
    "8f4de8f9b3d6109d588ef5bda5febee424eaf66e4002d7b55d84cfafd7ca72d4")
assert dict(ct)==dict(envelope=4235,axis_head=2118,height_heads=1049,
                      base73=530,exact73=530,exact73_29=358)
print("FINAL",dict(ct),"bodies",len(seen)*len(opts),"two-large-row buckets",0)
