from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod

from jointcap79 import N2, F2, dual, fractional, guard, legal_labels, mass, points, remainder
from window77 import D, GUARDS, frozen, panel, valuation

N3 = 55511151231259980715144679934730566837
E = (1,5,4,6,1,6,5,1,6,4,4,4,6,4,4,2,3,1,3,3,4,2)
T = (1,3,5,7,8,9,12,13)

def supports(rows):
    masks = []
    for row in rows:
        bag = 0
        for a in row.values():
            assert a >= 0 and not (bag & a)
            bag |= a
        masks.append(bag)
    return masks

def order_min(rows):
    B = supports(rows)
    U = [0]*(1 << len(B))
    width = [0]*len(U)
    pred = [0]*len(U)
    full = len(U)-1
    for s in range(1,full+1):
        bit = s & -s
        U[s] = U[s^bit] | B[bit.bit_length()-1]
    for s in range(1,full+1):
        i = min(points(s),key=lambda j:(width[s^(1<<j)],j))
        pred[s] = i
        width[s] = max(width[s^(1<<i)],(U[s]&U[full^s]).bit_count())
    order = []
    s = full
    while s:
        i = pred[s]
        order.append(i)
        s ^= 1<<i
    return tuple(reversed(order)),width[full]

def exact(rows,w,order=None):
    B = supports(rows)
    k = len(rows)
    if order is None:
        order = range(k)
    assert sorted(order)==list(range(k))
    later = [0]*(k+1)
    for i in range(k-1,-1,-1):
        later[i] = later[i+1] | B[order[i]]

    @lru_cache(None)
    def W(mask):
        return mass(mask,w)

    left = front = width = visits = 0
    peak = 1
    dp = {0:0}
    for at,i in enumerate(order):
        left |= B[i]
        nxt = left & later[at+1]
        boundary = front | nxt
        options = {}
        for a in rows[i].values():
            z = a & boundary
            options[z] = max(options.get(z,0),W(a&~boundary))
        visits += len(dp)*len(options)
        out = {}
        for C,v in dp.items():
            for z,q in options.items():
                state = (C|z)&nxt
                out[state] = max(out.get(state,0),v+q+W(z&~C))
        front = nxt
        width = max(width,front.bit_count())
        peak = max(peak,len(out))
        dp = out
    assert list(dp)==[0]
    return dp[0],(width,peak,visits)

def oracle(rows,w):
    best = 0

    @lru_cache(None)
    def W(mask):
        return mass(mask,w)

    for t in product(*(A.values() for A in rows)):
        z = 0
        for a in t:
            z |= a
        best = max(best,W(z))
    return best

def small(R):
    guard(N2,F2,R)
    assert R[53][0]==2809 and valuation(remainder(N2,26,2),53)==1
    assert legal_labels(N2,F2,53,2809)==({1:0,2:0},{None:0})
    M = tuple(legal_labels(N2,F2,p,p)[1] for p in (23,5167))
    w = (2,2,2,2,1)
    h = Q(1,2)
    f,z = fractional(w,M,({8:h,15:h},{413:h,4577:h}))
    assert f==dual(w,M,(h,h,0,0,0))[0]==Q(17,2)
    assert sum(z[:4])==4
    assert exact(M,(1,1,1,1,0))[0]==3
    assert exact(M,w)[0]==oracle(M,w)==7
    print("five points: rectangle rank 3, fractional 17/2, exact 7")

def large(R):
    assert N3<3+5**72
    limits = ((1,39),(2,39),(3,25))
    for y,x in limits:
        assert remainder(N3,x,y)>0>=remainder(N3,x+1,y)
    F = tuple((x,y) for y,h in limits
              for x in sorted(frozen(0,h,N3,y,R,D,GUARDS)))
    assert len(F)==22
    guard(N3,F,R)
    v = prod(remainder(N3,x,y) for x,y in F)
    rest = set(R)-set(GUARDS)
    g = gcd(v,prod(rest))
    assert {p for p in rest if g%p==0}=={23,61,67,71,89,179,1223,1951}
    for p in (61,89):
        assert R[p][0]==p*p and valuation(v,p)==1
        assert legal_labels(N3,F,p,p*p)[1]=={None:0}

    ps = (71,1951,23,67,179,1223)
    M = tuple(legal_labels(N3,F,p,p)[1] for p in ps)
    assert tuple(map(len,M))==(16,6,12,4,8,10)
    order,b = order_min(M)
    h = Q(1,2)
    mix = ({43:h,7:h},{1563:1},{8:h,15:h},{16:1},
           {49:h,24:h},{1220:h,154:h})
    d = (0,0,0,Q(11,2),0,1,0,0,h,0,0,0,h,0,0,0,0,0,0,0,1,2)
    f,z = fractional(E,M,mix)
    assert f==dual(E,M,d)[0]==Q(85,2) and z[3]==1

    w = tuple(4*v+(i==3) for i,v in enumerate(E))
    D1 = tuple(4*v+(i==3) for i,v in enumerate(d))
    assert fractional(w,M,mix)[0]==dual(w,M,D1)[0]==171
    integer,stats = exact(M,w,order)
    assert exact(M,E,order)[0]==42 and integer==oracle(M,w)==169
    assert stats==(16,582,8376) and stats[0]==b
    assert mass(M[0][7]|M[1][1563]|M[2][8]|M[3][16]|M[4][9]|M[5][1220],w)==169
    print("three slices:",N3,"order",tuple(ps[i] for i in order))
    print("width, peak, transitions:",stats,"Cartesian",prod(map(len,M)))
    print("integer and fractional:",integer,171,"total",sum(w))

    assert exact(M,tuple(int(i in T) for i in range(len(F))),order)[0]==6
    assert sum(z[i] for i in T)==Q(13,2)
    alt = mix[:4]+({24:h,9:h},)+mix[5:]
    f1,z1 = fractional(w,M,alt)
    assert f1==171 and sum(z1[i] for i in T)==6

    U = supports(M)
    core = (1<<17)-1
    assert (U[0]|U[2]|U[4]|U[5])==core
    assert (U[1]|U[3])&core==0 and U[4]&U[5]==0
    assert all(m.bit_count()<=1 for i in (4,5) for m in M[i].values())
    cap = max(mass(a|b,w)+sum(max(mass(c&~(a|b),w) for c in M[i].values())
                              for i in (4,5))
              for a,b in product(M[0].values(),M[2].values()))
    assert cap==133 and exact((M[1],M[3]),w)[0]==36
    print("rank cut 6 leaves an LP optimum; weighted caps",cap,36)

    actual = sum(1<<i for i,(x,y) in enumerate(F)
                 if all(remainder(N3,x,y)%m for m,_,_ in R.values()))
    assert actual.bit_count()==12 and mass(actual,w)==160
    assert F[0]==(8,1) and actual&1
    assert remainder(N3,8,1)==4110546645937176500**2+6214061272858082243**2
    assert F[18]==(8,3) and actual>>18&1
    p = 22123
    assert p not in R and p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    assert valuation(remainder(N3,8,3),p)==1
    print("panel survival bound",sum(w)-integer,"actual",mass(actual,w))

if __name__=="__main__":
    R = panel()
    small(R)
    large(R)
    print("PASS")
