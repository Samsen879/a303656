from bisect import bisect_left, bisect_right
from hashlib import sha256
from pathlib import Path

raw = Path("wave247_graph_transfer.py").read_bytes()
assert sha256(raw).hexdigest() == (
    "c958861f297346e67744f8643a0d1e459287d96460c498d9304eb7acdb2ffe74"
)
exec(raw.decode().split("\ndef crt(x,y):", 1)[0])

def window(R):
    H = 2*V-R
    s = isqrt(H*H-4*A*A)
    return isqrt((H-s+1)//2-1)+1, isqrt((H+s)//2)

def normalize(q,sg):
    h = c4(q)
    n = Fraction(3)**h
    if n > q:
        n /= 81
        h -= 4
    while 81*n <= q:
        n *= 81
        h += 4
    rho = q/n
    assert 1 < rho < 81
    return (h,rho) if sg == 1 else (-h-4,81/rho)

def available(c,R):
    moves = []
    for i,(q,e) in enumerate(active):
        frozen = not choose(q,2*V-R)
        for sg,body in ((1,A0//c),(-1,c)):
            if body%q == 0:
                h,rho = normalize(q,sg)
                moves.append((i,sg,h,rho,frozen))
    return sorted(moves,key=lambda m:m[3])

def valid(x,y,k):
    return x[0] != y[0] and (not y[-1] or x[0] < y[0]) and 0 < k-x[2]-y[2]-4 < N

def height_hits(moves,a,lo,hi,k):
    rr = [m[3] for m in moves]
    for x in moves:
        if not x[-1]:
            continue
        u = bisect_left(rr,Fraction(81*lo,a)/x[3])
        v = bisect_right(rr,Fraction(81*hi,a)/x[3])
        for y in moves[u:v]:
            if valid(x,y,k):
                yield x,y

def residue(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p

def large_hits(moves,a,b,R,lo,hi,k,p):
    tab = defaultdict(list)
    for y in moves:
        tab[pow(residue(y[3],p),2,p)].append(y)
    sg = 1 if a%p else -1
    u = a if sg == 1 else b
    assert u%p
    for x in moves:
        if not x[-1]:
            continue
        scale = pow(81*pow(residue(x[3],p),-1,p)%p,2,p)
        for v in (-2,2):
            target = (v-R)%p
            if pow(target,(p-1)//2,p) != 1:
                continue
            key = pow(target*pow(u,-2,p)%p,sg,p)*scale%p
            for y in tab.get(key,()):
                if valid(x,y,k) and 81*lo <= a*x[3]*y[3] <= 81*hi:
                    yield x,y

def material(c,k,x,y):
    for i,sg,h,_,_ in (x,y):
        q = active[i][0]
        c = c*q if sg == 1 else c//q
        k -= h
    assert A0%c == 0
    return c,k-4

mod = prod(p*p for p in F)*prod(I)
def packet(c,k,R):
    b = A0//c
    w = (pow(c,2,mod)*pow(9,k,mod)
         +pow(b,2,mod)*pow(9,N-k,mod)+R)*pow(2,-1,mod)%mod
    rows = tuple(p for j,p in enumerate(F,1) if row(w,j,p))
    bad = tuple((p,j) for p in I for j,e in enumerate(E,1)
                if (w*w-pow(3,e,p))%p == 0)
    assert all(w%p not in (1,p-1) for p in P)
    return rows,bad

controls = {
    (861144091,27,-1,28,-1):(1583,4085224219,(73,29),(),0),
    (861144091,12,1,7,1):(1466,1037596891,(29,),(),2),
    (861144091,37,-1,41,-1):(1739,2678587675,(29,),((11,1),(11,5)),0),
    (1696183643,19,-1,15,-1):(62,102884699,(29,),(),-2),
}
seen,ct = set(),Counter()
for tag,c,k,d,R in anchors:
    a,b = c*3**k,(A0//c)*3**(N-k)
    lo,hi = window(R)
    moves = available(c,R)
    assert all(not list(large_hits(moves,a,b,R,lo,hi,k,p)) for p in P)
    for x,y in height_hits(moves,a,lo,hi,k):
        c1,k1 = material(c,k,x,y)
        rows,bad = packet(c1,k1,R)

        def extended_s(z):
            i,sg,h,_,frozen = z
            return -h-2 if frozen else sg*choose(active[i][0],2*V-R)[0][0]

        change = k1-k-extended_s(x)-extended_s(y)
        assert abs(change) == (0 if y[-1] else 2)
        ct[y[-1],bool(bad)] += 1
        key = (tag,*x[:2],*y[:2])
        if key in controls:
            U,pp,fail,digest = check(c1*3**k1,d)
            assert (rows,bad) == (pp,fail)
            assert (k1,U%2**32,pp,fail,change) == controls[key]
            seen.add(key)
            print(key,k1,U%2**32,pp,fail,change,digest)

assert seen == controls.keys()
assert ct == {(True,False):257,(True,True):434,
              (False,False):81,(False,True):205}
print("Crossings by (two frozen, inert failure):",ct)
