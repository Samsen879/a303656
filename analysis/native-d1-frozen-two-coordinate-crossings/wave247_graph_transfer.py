from fractions import Fraction
from hashlib import sha256
from pathlib import Path

root = Path("a303656-codex-audit/updates")
src = (root/"wave-241/sources/2098/verify.py").read_bytes()
assert sha256(src).hexdigest() == (
    "639afa8fe5fb08caf72e750ad573401dfad13ef37e090859e60a8330139fcc5e"
)
prefix = src.decode().split("\ndef sign(c,p):",1)[0]
prefix = prefix.replace("from sympy import sqrt_mod\n","")
prefix = prefix.replace(
    "raw = Path(sys.argv[1]).read_bytes()",
    'raw = (root/"wave-239/sources/2058/ten-receipts.json").read_bytes()')
prefix = prefix.replace("for rec in json.loads(raw):",
                        "anchors=[]\nfor rec in json.loads(raw):")
prefix = prefix.replace(
    "    known.add(h)",
    '    d=ds[rec["plus_index"]]\n'
    '    anchors.append((rec["tag"],c,k,d,d*d+(S//d)**2))\n'
    '    known.add(h)')
exec(prefix)

assert len(active) == 48 and all(gcd(q,6*M) == 1 for q,e in active)
assert all(gcd(q,r) == 1 for i,(q,e) in enumerate(active) for r,s in active[:i])
assert [val(A,p) for p in P] == [1,1] and all(S%p for p in P)
assert S%128 == 25 and 4*(2*V-2*S) < 17*A

def check(a,d):
    U,rows,_,h = physical(a,d)
    bad = tuple((p,j) for p in I for j,e in enumerate(E,1)
                if (U*U-pow(3,e,p))%p == 0)
    return U,rows,bad,h

log9 = {pow(9,i,32):i for i in range(4)}
def c4(f):
    return log9[pow(f,2,32)]

for tag,c,k,d,R in anchors:
    assert d%3 and R%128 in (50,114)
    assert (k+c4(c//2))%4 == (2 if R%128 == 50 else 0)

def choose(q,H):
    h = c4(q)
    den = Fraction(3)**h
    if den > q:
        den /= 81
        h -= 4
    while 81*den <= q:
        den *= 81
        h += 4
    out = [(-j,Fraction(q,t)) for j,t in ((h,den),(h+4,81*den))
           if A*(q*q+t*t) <= H*q*t]
    assert len(out) <= 1
    return out

def crt(x,y):
    p,q = P
    return x+p*((y-x)*pow(p,-1,q)%q)

@cache
def menu(items):
    out = [(Fraction(1),1,0)]
    stride = 1
    for q,e,s,lam,n,sg,z in items:
        out = [(r*lam**j,w*pow(z,j,M)%M,i+j*stride)
               for j in range(e+1) for r,w,i in out]
        stride *= e+1
    return out

def plan(c,k,R):
    H = 2*V-R
    c0,k0,items = c,k,[]
    signs = [1 if c%p else -1 for p in P]
    for q,capacity in active:
        n = val(c,q)
        e = n+val(A0//c,q)
        assert e <= capacity
        ch = choose(q,H)
        if not ch or not e:
            continue
        s,lam = ch[0]
        sg = 1 if lam >= 1 else -1
        base_exp = 0 if sg == 1 else e
        if base_exp >= n:
            c0 *= q**(base_exp-n)
        else:
            c0 //= q**(n-base_exp)
        k0 += s*(base_exp-n)
        z = crt(*[pow(q,2*sg*t,p)*pow(9,s*sg*t,p)%p
                  for p,t in zip(P,signs)])
        items.append((q,e,s,lam**sg,base_exp,sg,z))
    assert len(items) == 32 and all(e == 1 for _,e,*_ in items)
    assert A0%c0 == 0
    W = []
    for p,t in zip(P,signs):
        unit = c0 if t == 1 else A0//c0
        phase0 = k0 if t == 1 else N-k0
        off = pow(unit,2,p)*pow(9,phase0,p)%p
        assert off
        W.append({(v-R)*pow(off,-1,p)%p for v in (-2,2)
                  if pow((v-R)%p,(p-1)//2,p) == 1})
    return c0,k0,(tuple(items[::2]),tuple(items[1::2])),W

for tag,c,k,d,R in anchors:
    c0,k0,parts,W = plan(c,k,R)
    left,right = map(menu,parts)
    assert len(left) == len(right) == 65536
    keys = {crt(x,y) for x,y in product(*W)}
    assert len(keys) == 4
    rr = {z for _,z,_ in right}
    for _,w,_ in left:
        inv = pow(w,-1,M)
        assert all(v*inv%M not in rr for v in keys)

def cut(bucket,x,wall,closed):
    lo,hi = -1,len(bucket)
    while hi-lo > 1:
        k = (lo+hi)//2
        y = bucket[k][0]
        u = x.numerator*y.numerator*wall.denominator
        v = x.denominator*y.denominator*wall.numerator
        if u < v or (closed and u == v):
            lo = k
        else:
            hi = k
    return hi

def decode_pair(c,k,parts,i,j):
    for part,addr in zip(parts,(i,j)):
        for q,e,s,lam,n,sg,z in part:
            addr,b = divmod(addr,e+1)
            if sg == 1:
                c *= q**b
            else:
                c //= q**b
            k += s*sg*b
        assert not addr
    assert A0%c == 0
    return c,k

_,c,k,d,R = next(a for a in anchors if a[0] == 861144091)
c0,k0,parts,W = plan(c,k,R)
left,right = map(menu,parts)
p = P[1]
tab = defaultdict(list)
for y,v,j in right:
    tab[v%p].append((y,j))
for bucket in tab.values():
    bucket.sort()
H = 2*V-R
t = isqrt(H*H-4*A*A)
lo,hi = isqrt((H-t+1)//2-1)+1,isqrt((H+t)//2)
base = Fraction(c0)*Fraction(3)**k0
lower,upper = Fraction(lo)/base,Fraction(hi)/base
raw_count,height,seen = 0,0,set()
wanted = {
    (670,18777):(1548,744327387,()),
    (81,43908):(2134,3973596443,
        ((11,2),(11,3),(11,6),(11,7),(19,1),(19,3),(19,5),(19,7))),
}
for x,w,i in left:
    inv = pow(w%p,-1,p)
    for v in W[1]:
        bucket = tab.get(v*inv%p,())
        if not bucket:
            continue
        raw_count += len(bucket)
        start,stop = cut(bucket,x,lower,False),cut(bucket,x,upper,True)
        for y,j in bucket[start:stop]:
            c1,k1 = decode_pair(c0,k0,parts,i,j)
            if not 0 < k1 < N:
                continue
            height += 1
            if (i,j) in wanted:
                kk,tag,bad = wanted[i,j]
                U,rows,fail,h = check(c1*3**k1,d)
                assert (k1,U%2**32,rows,fail) == (kk,tag,(p,),bad)
                seen.add((i,j))
                print(i,j,k1,U%2**32,rows,fail,h)
assert (raw_count,height) == (3218,654) and seen == wanted.keys()

_,c,k,d,R = next(a for a in anchors if a[0] == 238724187)
q = 7
assert active[1] == (7,1) and c%7 and (A0//c)%7 == 0
(s,_), = choose(q,2*V-R)
assert s == -2
U,rows,bad,h = check(c*q*3**(k+s),d)
assert (k,k+s,U%2**32,rows,bad) == (20417,20415,1526131739,(29,),())
print("New edge:",U%2**32,rows,bad,h)
print("Ten joint exclusions; single-row height cut:",raw_count,height)
