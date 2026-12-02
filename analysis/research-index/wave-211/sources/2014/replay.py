from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import ceil, floor, gcd, isqrt
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell,W,E,S = (ns[k] for k in ("pell","W","E","S"))
sigma,T = 550**2,2*pell(2)[0]
q0 = T-1

def coefficients(R):
    p,m = ceil(2*R)+1,ceil(R)+1
    def mul(a,b):
        return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(p+1)]
    Q = list(map(F,[1,178,1]+[0]*(p-2)))
    a = mul(Q,Q)
    a[2] += 17600
    s = [F(1)]
    for i in range(1,p+1):
        s.append((a[i]-sum(s[j]*s[i-j] for j in range(1,i)))/2)
    d = [(x+y)/2 for x,y in zip(Q,s)]
    inv = [F(1)]
    for i in range(1,p+1):
        inv.append(-sum(d[j]*inv[i-j] for j in range(1,i+1)))
    sq = mul(inv,inv)
    assert all(x.denominator==1 for x in sq)
    f = [0]+[-int(x) for x in sq[1:]]
    g = [0,-356]+[356*x for x in f[1:m]]
    rows = [(-j,2,f[j]) for j in range(1,p+1)]
    rows += [(-j,1,g[j]) for j in range(1,m+1)]
    return rows,5*10**(3*(p+1))+5*10**(3*(m+1))+6*10**12

def val(line,r):
    return line[0]+line[1]*r

def sub(a,b):
    return a[0]-b[0],a[1]-b[1]

def partition(rows,lo,hi):
    cuts = {lo,hi}
    lines = [(a,b) for a,b,c in rows]+[(-a,-b) for a,b,c in rows]+[(0,0)]
    for a,b in lines:
        for c,d in lines:
            if b!=d:
                r = F(c-a,b-d)
                if lo<r<hi:
                    cuts.add(r)
    cuts = sorted(cuts)
    return sorted(list(zip(cuts,cuts[1:]))+[(r,r) for r in cuts[1:]])

def residual(rows,l,r):
    mid = (l+r)/2
    groups = defaultdict(int)
    for a,b,c in rows:
        x = val((a,b),mid)
        if not x:
            continue
        if x>0:
            c = -c
        else:
            a,b = -a,-b
        groups[(abs(x),0) if l==r else (a,b)] += c
    return sorted(((line,c) for line,c in groups.items() if c),
                  key=lambda t:val(t[0],mid))

def depth(line,l,r,N):
    grid = 1 if l==r else gcd(*map(abs,line))
    return max(grid,ceil(N*min(val(line,l),val(line,r))))

def quadratic(terms):
    coeff = defaultdict(int)
    for e,c in terms:
        assert e>=0
        coeff[e] += c
    a=b=0
    for e in range(max(coeff,default=0),-1,-1):
        a,b = coeff[e]-b,a+T*b
    return a,b

def decide(terms,error,mode):
    a,b = quadratic(terms)
    bits = (abs(b)+1).bit_length() + (
        2*abs(a)+(q0+2)*abs(b)+2).bit_length()+8
    for j in range(8 if b else 1):
        M = 1 << (bits+32*j)
        s = isqrt((T*T-4)*M*M)
        z0,z1 = F(T*M-s-1,2*M),F(T*M-s,2*M)
        x,y = a+b*z0,a+b*z1
        lo,hi = min(x,y)-error,max(x,y)+error
        if mode=="sign":
            if lo>0 or hi<0:
                return 1 if lo>0 else -1
        else:
            k = floor(lo)
            if k<lo<=hi<k+1:
                return k

@cache
def power(e):
    return q0**e

def envelope(terms):
    terms = list(terms)
    cap = 32+max(abs(c).bit_length() for c,e in terms)//(q0.bit_length()-1)
    terms = [(c,min(e,cap)) for c,e in terms]
    k = max([0]+[e for c,e in terms])
    num = sum(abs(c)*(power(k-e) if e>=0 else power(k)*T**(-e))
              for c,e in terms)
    return F(num,power(k))

def restrict(A,B,L,H):
    # Intersect the integer interval [L,H] with A*n+B > 0.
    if not A:
        return (L,H) if B>0 else None
    if A>0:
        L = max(L,floor(-B/A)+1)
    else:
        end = ceil(-B/A)-1
        H = end if H is None else min(H,end)
    return None if H is not None and L>H else (L,H)

def slice_form(line,k,l,r,N):
    a,b = line
    if l==r:
        n = F(k,a+b*l)
        if n>=N and n.denominator==1 and (l*n).denominator==1:
            return int(n),int(l*n),0,0,0
        return None
    assert b
    A,B = F(-a,b),F(k,b)
    window = restrict(A-l,B,N,None)
    if window is not None:
        window = restrict(r-A,-B,*window)
    if window is None:
        return None
    L,H = window
    step = abs(b)//gcd(a,b)
    L = next((n for n in range(L,L+step) if (k-a*n)%b==0),None)
    if L is None or (H is not None and L>H):
        return None
    return L,int(A*L+B),step,int(A*step),None if H is None else (H-L)//step

class Failure(Exception):
    pass

def check_slice(line,k,l,r,N,data,tline,tail,mode):
    spec = slice_form(line,k,l,r,N)
    if spec is None:
        return None
    n,ell,d,v,limit = spec
    def pull(line):
        a,b = line
        s,e = a*d+b*v,a*n+b*ell
        assert int(s)==s and int(e)==e
        return int(s),int(e)
    terms = [(*pull(row),c) for row,c in data]
    ts,te = pull(tline)
    fixed = [(e,c) for s,e,c in terms if not s]
    def lower(s,e):
        assert s>=0 or limit is not None
        return e if s>=0 else e+s*limit
    loose = [(tail,lower(ts,te))]+[(c,lower(s,e)) for s,e,c in terms if s]
    if limit is not None:
        cap = 32+max(abs(c).bit_length() for s,e,c in terms)//(q0.bit_length()-1)
        loose += [(c,e) for e,c in fixed if e>cap]
        fixed = [(e,c) for e,c in fixed if e<=cap]
    hit = decide(fixed,envelope(loose),mode)
    if hit is not None:
        return hit,False

    a,b = quadratic(fixed)
    if limit is not None or b or (mode=="sign" and a):
        raise Failure("unresolved slice",l,r,line,k,mode)
    rates = defaultdict(list)
    for s,e,c in terms:
        if s:
            rates[s].append((e,c))
    active = [(s,C) for s,C in sorted(rates.items()) if quadratic(C)!=(0,0)]
    if not active or ts<active[0][0]:
        raise Failure("no surviving group before tail",l,r,line,k)
    _,C = active[0]
    e0 = min(e for e,c in C)
    err = envelope([(tail,te-e0)]+
                   [(c,e-e0) for s,G in active[1:] for e,c in G])
    sign = decide([(e-e0,c) for e,c in C],err,"sign")
    mag = envelope([(tail,te)]+[(c,e) for s,G in active for e,c in G])
    if sign is None or (mode=="unit" and mag>=1):
        raise Failure("integer limit, next group unresolved",l,r,line,k)
    return (a+(0 if sign>0 else -1) if mode=="unit" else sign),True

def certify(lo,hi,N):
    rows,tail = coefficients(hi)
    K = next(k for k in range(1,N) if sigma*(
        sum(abs(c) for a,b,c in rows)*power(2*N-k)+tail)<power(2*N))
    cells = partition(rows,lo,hi)
    unit=signs=recentered=0
    for l,r in cells:
        data = residual(rows,l,r)
        if not data:
            raise Failure("all residual lines cancel",l,r)
        lead,c = data[0]
        tline = sub((2,0),lead)
        if min(val(tline,l),val(tline,r))<=0:
            raise Failure("tail precedes leading line",l,r,lead)
        td = depth(tline,l,r,N)
        norm = [(sub(row,lead),a) for row,a in data]
        err = envelope([(tail,td)]+
                       [(a,depth(row,l,r,N)) for row,a in norm[1:]])
        if err>=abs(c):
            tb = envelope([(tail,td)])
            if tb>=abs(c):
                raise Failure("tail exceeds lead",l,r,lead)
            D = next(k for k in range(1,N) if
                     F(sum(abs(a) for row,a in norm[1:]),power(k))+tb<abs(c))
            for row,a in norm[1:]:
                for k in range(depth(row,l,r,N),D):
                    hit = check_slice(row,k,l,r,N,norm,tline,tail,"sign")
                    if hit is not None:
                        signs += 1
                        recentered += hit[1]
        for k in range(1,K):
            hit = check_slice(lead,k,l,r,N,[(row,sigma*a) for row,a in data],
                              (2,0),sigma*tail,"unit")
            if hit is not None:
                unit += 1
                recentered += hit[1]
    return len(cells),K,unit,signs,recentered

for c,want in ((1,23),(-1,22)):
    control = [((0,0),24),((-1,1),-T),((-2,2),1),((1,0),c)]
    assert check_slice((-1,1),1,F(1),F(2),64,control,
                       (2,0),1,"unit")== (want,True)
print("exact integer controls",22,23)

R = F(argv[2]) if len(argv)>2 else F(129)
assert R>4 and E>=256 and S>0
ledger = []
for l in range(4,ceil(R)):
    hi = min(F(l+1),R)
    for N in (64,128,256):
        try:
            out = certify(F(l),hi,N)
            break
        except Failure as error:
            out = error
    if isinstance(out,Failure):
        raise SystemExit(f"first unresolved band {(l,hi)}: {out!r}")
    ledger.append((int(hi) if hi.denominator==1 else hi,N,*out))
print("last band",ledger[-1])
if R==129:
    assert ledger[-1] == (129,256,12,39,152,76,0)
    assert sha256(repr(ledger[:-1]).encode()).hexdigest() == (
        "1409d07c1b83c1138bb351bf5a1ebf25d85d31b02d7d3d7f613ecf2f71091bf8")
    p=5483
    assert 128*(E+S)<129*S<129*(E+S)
    assert all(p%d for d in range(2,isqrt(p)+1))
    x,y = (W(pell(E+S*t,p)[1])%p for t in (1,130))
    assert (x,y)==(2724,4854) and x*y%p and pow(x,2741,p)!=pow(y,2741,p)
    print("frozen",1,130,p,x,y)
