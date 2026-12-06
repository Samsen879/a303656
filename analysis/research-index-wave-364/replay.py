"""Independent finite arithmetic for Wave 364. Python 3.11+, no native engines."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from math import isqrt, lcm, prod
from pathlib import Path
from sys import argv, path

SOURCE = Path(argv[1]).resolve()
for line in Path(__file__).with_name("source-pins.txt").read_text().splitlines():
    pr, commit, git_path, blob, digest = line.split()
    data = (SOURCE / pr / Path(*Path(git_path).parts[2:])).read_bytes()
    assert sha256(data).hexdigest() == digest
    assert sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == blob
path.insert(0, str(SOURCE / "2877"))
# Reuse frozen mathematical inputs, without importing either new ledger.
from arithmetic import lower_upper_mu
from finite_arithmetic import axis_clock
from pair_input import STATES, compatible, kernel_numerator, valuations
from phase_model import kernel_tables, prefix_matrix
from tail_reference import TAIL_ENVELOPES

TYPES = tuple(product((0, 4), (0, 2), (0, 2)))
TINY = F(1, 2**80)
TARGET = F(217, 250)
LINEAR = F("0.000000207748135328")
MU0, MU1 = lower_upper_mu()


def print_bound(label, value):
    assert isinstance(value, F), (label, type(value))
    scale = 10**18
    lo, hi = (value * scale).__floor__(), (value * scale).__ceil__()
    print(label, f"[{lo},{hi}] * 10^-18")


def phase(c, d):
    return (pow(3, (c-1) % 4+1, 120) + pow(5, (d-1) % 2+1, 120)) % 120


def physical_labels(U):
    return [(c, d, 3**c+5**d) for c in range(U.bit_length())
            for d in range(U.bit_length()) if 3**c+5**d <= U]


def lattice(U):
    canonical = [0]*(U+1)
    gaussian = [0]*(U+1)
    for b in range(isqrt(U)+1):
        for a in range(b+1):
            k = a*a+b*b
            if k <= U:
                canonical[k] += 1
                gaussian[k] += 1 if a in (0,b) else 2
    return canonical, gaussian


def densities(m):
    one = Counter(x*x % m for x in range(m))
    out = [0]*m
    for a, b in product(one, repeat=2):
        out[(a+b) % m] += one[a]*one[b]
    return tuple(F(n, m*m) for n in out)


def mark(s):
    scale = 4 if s % 4 == 0 else 2
    M = 60 // scale
    j = (8-s) // scale
    if j % 3 == 0:
        return 9*scale, M//3, (j//3)*pow(3,-1,M//3) % (M//3)
    return scale, M, j % M


def native_controls(weights):
    counts, _ = lattice(500)
    by_tag = dict(zip(STATES, weights))
    for X in (F(377,4), F(755,4), F(241,2)):
        K = X.__floor__()
        for L, U in ((0,K), (K,(2*X).__floor__())):
            J = [n for n in range(L+1,U+1) if n%60 == 8]
            assert len(J) == (U-8)//60-(L-8)//60
            labels = physical_labels(U)
            assert [(c,d,phase(c,d)) for c,d,s in labels if s==28] == [(1,2,28),(3,0,52)]
            a, b = {}, {}
            for n in J:
                terms = [(counts[n-s] if n>=s else 0, by_tag[phase(c,d)]) for c,d,s in labels]
                a[n] = sum(r for r,w in terms)
                b[n] = sum(r*w for r,w in terms)
                assert (a[n]>0) == (b[n]>0)
                assert a[n]**2-b[n]**2 == sum(r*t*(1-w*z) for (r,w),(t,z) in product(terms, repeat=2))
            for s in {s for _,_,s in labels}:
                d,M,j = mark(s)
                physical = sum(counts[n-s]**2 for n in J if n>=s)
                zero = int(s in J)
                reduced = sum(counts[k]**2 for k in range(1+max(0,(L-s)//d),(U-s)//d+1) if k%M==j)
                assert physical == reduced+zero
                if s == 28:
                    assert physical>0
            print(f"physical control X={X} cut=({L},{U}] W={U-L} J={len(J)} support={sum(z>0 for z in a.values())}")


def mark_lines():
    P, M32 = 65536, 2**32
    _, g = lattice(P)
    rho = {m: densities(m) for m in (5,10,15,30)}
    H = {m:[0]*m for m in rho}
    for n in range(1,P+1):
        ticks = -(-g[n]*M32//n)
        for m in rho:
            H[m][n%m] += ticks
    out = {}
    for s in range(0,120,2):
        d,m,j = mark(s)
        a,b = F(0),F(0)
        for u,v in product(range(m),repeat=2):
            if u*v%m != j:
                continue
            middle = MU1*F(7,10)*rho[m][u]
            affine = (F(H[m][u],M32) + (F(12*m,256)+F(2*m*m,P))*rho[m][u]
                      + F(u==0,2*P))
            a += middle*rho[m][v]*MU1/d
            b += (affine+middle)*rho[m][v]*MU1/d
        assert max(a,b)*d < 1024
        out[s] = a,b
    return out


def repeated(q, score, lines):
    B = 2**q
    K = F(25,6*B*B)
    charge = lambda s: lines[s][0]*B+lines[s][1]+TINY
    all_marks = max(a for a,b in lines.values())*B + max(b for a,b in lines.values())+TINY
    phase_cost = [max(0,-score[i][i])*charge(s) for i,s in enumerate(STATES)]
    maximum = max(abs(z) for row in score for z in row)
    return (K*(F(1,8)+F(11,B))*sum(phase_cost), K*F(5,B)*maximum*all_marks,
            K*K*B*(1+q//2)*max(phase_cost), K*K*3*B*maximum*all_marks)


def law(n, period):
    hist = Counter(0 if i==0 else (i-1)%period+1 for i in range(n))
    return tuple(F(hist[x],n) for x in range(period+1))


def first_bounds(q, weights):
    W = dict(zip(STATES, weights))
    rho = densities(60)
    g = [[W[phase(c,d)]*rho[(8-3**c-5**d)%60] for d in range(3)] for c in range(5)]
    assert phase(0,1)==86 and rho[2]==4*rho[(8-86)%60]>0
    a = (F(0),)+(F(1,4),)*4
    b = (F(0),)+(F(1,2),)*2
    ar = [tuple(n*(x-y) for x,y in zip(law(n,4),a)) for n in range(5,9)]
    br = [tuple(n*(x-y) for x,y in zip(law(n,2),b)) for n in range(3,5)]
    mean = lambda x,y: sum(x[c]*y[d]*g[c][d] for c,d in product(range(5),range(3)))
    baseline = mean(a,b)
    assert baseline==F(7,480)
    linear3 = [mean(u,b)*F(5,3) for u in ar]
    linear5 = [mean(a,v)*F(5,2) for v in br]
    mixed = [mean(u,v)*F(25,6) for u,v in product(ar,br)]
    B = 2**q
    oscillation = max(map(max,g))-min(map(min,g))
    minus = sum(max(F(0),-min(x))/B for x in (linear3,linear5)) + max(F(0),-min(mixed))/B**2
    plus = sum(max(F(0),max(x))/B for x in (linear3,linear5)) + max(F(0),max(mixed))/B**2
    row_max = max(sum(r[1:])/2 for r in g)
    col_max = max(sum(g[c][d] for c in range(1,5))/4 for d in range(3))
    re = max(0,*(sum(x*y for x,y in zip(r,v)) for r,v in product(g,br)))
    ce = max(0,*(sum(g[i][d]*x for i,x in enumerate(u)) for d,u in product(range(3),ar)))
    availability = (F(5,2)*row_max+F(25,8)*col_max)/B + F(25,6*B**2)*(
        F(3,2)*(row_max+re)+F(5,4)*(col_max+ce))
    deletion = 5*oscillation/B
    X = F(2**40)+F(3,4)
    for L,U in ((0,X.__floor__()),(X.__floor__(),(2*X).__floor__())):
        labels = physical_labels(U)
        values = [(s,W[phase(c,d)]*rho[(8-s)%60]) for c,d,s in labels]
        loss = sum(g*max(0,s-L) for s,g in values)/((U-L)*len(values))
        weighted_shift = sum(g*s for s,g in values)/(U*len(values))
        assert loss <= weighted_shift
        assert (loss==weighted_shift)==(L==0)
    return (baseline*MU0-MU1*(minus+deletion+availability)-TINY,
            (baseline+plus+deletion)*MU1+TINY,
            MU1*(minus+deletion+availability)+TINY)


def dot(A, x, y):
    return sum(A[i][j]*a*b for i,a in enumerate(x) for j,b in enumerate(y))


def frozen(P, kernels):
    rho = densities(60)
    pi = [rho[(8-s)%60] for s in STATES]
    f = sum(pi)/8
    pi = [z/(8*f) for z in pi]
    vectors = [[F(s in (34,106)) for s in STATES],
               [F(int(s in (34,106))-int(s in (14,86))) for s in STATES]]
    u,v = (tuple(z-sum(a*b for a,b in zip(row,pi)) for z in row) for row in vectors)
    unit = (F(1),)*8
    lift = lambda x,y: tuple(1-a*x-b*y for a,b in zip(u,v))
    seed = lift(F(-3,20),F(9,20))
    M = [list(r) for r in P]
    for (b,i), mass in TAIL_ENVELOPES.items():
        alternatives = []
        for k in (0,2):
            picks = []
            for y,row in enumerate(kernels[b,i,k]):
                choices = sorted((val*(seed[x]*seed[y]-1),x,val) for x,val in enumerate(row))
                picks.extend((profit,y,x,val) for profit,x,val in choices[-2:] if profit>0)
            alternatives.append((sum(t[0] for t in picks),k,picks))
        for _,y,x,val in max(alternatives)[2]:
            M[y][x] += mass*F(val,11520)
    h,j = ((dot(M,row,unit)+dot(M,unit,row))/2 for row in (u,v))
    a,b,c = dot(M,u,u),(dot(M,u,v)+dot(M,v,u))/2,dot(M,v,v)
    det = a*c-b*b
    vv = lift((c*h-b*j)/det,(a*j-b*h)/det)
    assert min(vv)>0 and sum(a*b for a,b in zip(vv,pi))==1
    return f,vv


def tails(score):
    ident = {s:i for i,s in enumerate(STATES)}
    heads = {(phase(c,d),(3**c+5**d)%120) for c,d in product(range(5),range(3)) if c*d==0}
    ends = heads | {(s,s) for s in STATES}
    rows = {}
    for t in TYPES:
        def loss(left,right):
            x,s = left
            y,r = right
            if not compatible(*t,s,r):
                return F(0)
            return max(F(0),-score[ident[x]][ident[y]]*F(kernel_numerator(*t,8,s,r),720))
        vec = [sorted((loss((x,x),(y,y)) for x in STATES),reverse=True)[:3] for y in STATES]
        head = max(max(loss(e,r) for r in ends)+max(loss(r,e) for r in ends) for e in heads)
        rows[t] = (sum(a+b for a,b,c in vec),sum(a+b-2*c for a,b,c in vec),head,
                   max(a+b for a,b,c in vec))
    return rows


def harmonic(t,q):
    primes = (2,3,5)
    d = prod(p**e for p,e in zip(primes,t))
    skip = [p for p,e in zip(primes,t) if e==0]
    density = prod(F(p-1,p) for p in skip)
    return (density*F(7*((q+2)*(5*q+8)-12),10*d)+F(2**(1+len(skip)),4096))*(F(3,8) if t[0] else F(1,16))


def prefix_numbers():
    W, R, old = F(0),F(0),F(0)
    coeff = [0]*5
    for m in range(1,4097):
        u,v,w = valuations(m)
        if 0<u<4 or v==1 or w==1:
            continue
        mass = F(3,8*m) if u else F(1,16*m)
        mod = lcm(120,m)
        a,b = axis_clock(3,mod)
        c,d = axis_clock(5,mod)
        g,h = F(10,3)*(a+F(b,4)),5*(c+F(d,4))
        W += mass
        ell = max(axis_clock(i,m)[1] for i in (3,5))
        R += mass*(g+h)/ell
        old += mass*(44+2*(g+h))
        poly = [F(1)]
        for f in (g,g,h,h):
            poly = [x+f*y for x,y in zip(poly+[0],[0]+poly)]
        for j in (2,3,4):
            coeff[j] += mass*poly[j]
    return W,R,old,coeff


def capped_order(amounts):
    return sum(mass*max(amounts[b,i,k] for k in (0,2)) for (b,i),mass in TAIL_ENVELOPES.items())


def main():
    # The Machin bracket independently locates the frozen angle bracket.
    atan = lambda d,k: sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(k))
    assert MU0 < 2*atan(5,48)-atan(239,49)/2 < 2*atan(5,49)-atan(239,48)/2 < MU1
    K = kernel_tables(8)
    P = prefix_matrix(K)
    f,v = frozen(P,K)
    native_controls(v)
    assert f==F(7,480)
    weights = tuple(tuple(a*b for b in v) for a in v)
    scores = (tuple(tuple(1-z for z in row) for row in weights), ((-F(1),)*8,)*8,
              tuple(tuple(-z for z in row) for row in weights))
    tables = [tails(score) for score in scores]
    baseline = [sum(a*b for row,s in zip(P,score) for a,b in zip(row,s))
                -capped_order({t:row[0]/16 for t,row in table.items()})
                for score,table in zip(scores,tables)]
    W,R,old,poly = prefix_numbers()
    lines = mark_lines()
    for q in (25,26):
        B = 2**q
        first = F(289,6*B)+TINY
        costs = []
        for i,(S,table) in enumerate(zip(scores,tables)):
            E = max(abs(x) for row in S for x in row)
            pr = 2*E*(old/B+8*W/B**2)
            if i==2:
                pr = F("0.000000208247328247") if q==26 else 2*LINEAR+16*F("0.000000000499192921")
            fee = repeated(q,S,lines)
            costs.append(pr+372*E*sum(TAIL_ENVELOPES.values())/B
                         +sum((row[3]/B+40*E/B**2)*harmonic(t,q) for t,row in table.items())
                         +3*E/B+TINY+sum(fee))
            if i==2:
                print_bound(f"2872 q={q} repeated pairs",sum(fee))
                assert sum(fee)<F("0.000000000185230097") if q==25 else sum(fee)<F("0.000000000092614316")
        lo,hi = f*MU0-first,f*MU1+first
        support = 60*lo**2/((1+F(1,2**40))*(-baseline[2]+costs[2]))
        relative = baseline[0]-costs[0]-(-baseline[1]+costs[1])*(1-(lo/hi)**2)
        assert relative>0
        print_bound(f"2872 q={q} support",support)
        if q==26:
            assert support>F("0.8683625866")
        else:
            assert support<TARGET
    for q, public in ((23,"0.8675693721"),(24,"0.8682621425"),(25,"0.8686138903")):
        B = 2**q
        lw,uw,first_loss = first_bounds(q,v)
        l0,u0,_ = first_bounds(q,(F(1),)*8)
        print_bound(f"2877 q={q} weighted first lower",lw)
        print_bound(f"2877 q={q} weighted first lower loss",first_loss)
        fees = []
        for i,(score,table) in enumerate(zip(scores,tables)):
            a,b = max(0,*(x for row in score for x in row)),max(0,*(-x for row in score for x in row))
            E = max(a,b)
            high = 2*E*sum(poly[j]/B**j for j in (2,3,4))
            pr = LINEAR*2**(26-q)+high if i==2 else (
                (2*(a+b)*R+20*(a+b)*W+48*a*W)/B+16*a*W/B**2+high)
            cap = F(1,8)+F(11,B)
            order = capped_order({t:F(11,2*B)*m+F(44,B)*cap*s+F(5,B)*e
                                  for t,(m,s,e,_) in table.items()})
            near = sum((cap*m/B+F(10,B**2)*e)*harmonic(t,q) for t,(m,s,e,_) in table.items())
            fee = pr+order+near+2**(3*(25-q))*sum(repeated(25,score,lines))+3*E/B+TINY
            fees.append(fee)
            if i==2:
                print_bound(f"2877 q={q} weighted order",order)
                print_bound(f"2877 q={q} weighted harmonic",near)
        numer = 60*lw**2/(1+F(1,2**40))
        support = numer/(-baseline[2]+fees[2])
        assert (support>TARGET)==(q>=24) and support>F(public)
        relative = baseline[0]-fees[0]-(-baseline[1]+fees[1])*max(0,1-(lw/u0)**2)
        assert relative>0
        print_bound(f"2877 q={q} support",support)
        print_bound(f"2877 q={q} relative margin",relative)
        if q==25:
            first_only = numer/F("0.002266513666202790")
            assert first_only>F("0.8682118303")
            print_bound("2877 q=25 first-only",first_only)


main()
