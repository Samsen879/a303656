"""Independent frozen §9.1 miniature: full targets versus orbit envelope."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd
from time import process_time


def powers(base, p):
    values = [1]
    while (v := values[-1]*base % p) != 1:
        values.append(v)
    return values


def classify(p, parity, top, shared):
    x, y = powers(9,p), powers(25,p)
    h, k = len(x), len(y)
    low = [h,k]
    for i in range(2):
        while low[i] % top == 0:
            low[i] //= top
    fibres = defaultdict(list)
    c,d = parity
    for a,b in product(range(h),range(k)):
        fibres[(3**c*x[a]+5**d*y[b])%p].append((a,b))
    counts = {z:Counter((a%shared[0],b%shared[1]) for a,b in pts)
              for z,pts in fibres.items()}
    joints = gcd(h,k)
    step_a = h//joints
    gamma = x[step_a%h]
    step_b = y.index(gamma)
    representatives = []
    unseen = set(fibres)
    while unseen:
        z = min(unseen)
        representatives.append(z)
        t = z
        for j in range(joints):
            assert t in fibres
            assert {( (a+j*step_a)%h,(b+j*step_b)%k) for a,b in fibres[z]} == set(fibres[t])
            unseen.discard(t)
            t = t*gamma%p
    def diagonal(z):
        trace = Counter((a%low[0],b%low[1]) for a,b in fibres[z])
        return Q(max(trace.values())*len(fibres[z]), (h*k)**2//(low[0]*low[1]))
    diag = max(map(diagonal, fibres))
    assert diag == max(map(diagonal, representatives))
    return h*k, counts, representatives, (step_a,step_b), joints, diag


def dot(a,b):
    return sum(v*b.get(key,0) for key,v in a.items())


clock = process_time()
p,q,ell = 43,127,7
shared = (3,3)
assert tuple(tuple(len(powers(g,r)) for g in (9,25)) for r in (p,q)) == ((21,21),(63,21))
searches = 0
for parity in product((0,1), repeat=2):
    a,v,r,dp,g,diagp = classify(p,parity,ell,shared)
    b,w,s,dq,j,diagq = classify(q,parity,ell,shared)
    shifts = {((i*dp[0]-k*dq[0])%3,(i*dp[1]-k*dq[1])%3)
              for i,k in product(range(g),range(j))}
    brute = max(dot(u,vv) for u,vv in product(v.values(),w.values()))
    exact = max(dot(v[z],{((x+i)%3,(y+k)%3):value
                          for (x,y),value in w[t].items()})
                for z,t,(i,k) in product(r,s,shifts))
    assert exact == brute
    # Given a shared cell, the native conditional probabilities are
    # D*count/(native volume). Averaging over D cells gives this factor.
    pair = Q(exact*9,a*b)
    weighted = Q(4,3)*(diagp+diagq+2*pair)
    outward = Q(-(-weighted.numerator*10**9//weighted.denominator),10**9)
    assert weighted <= outward < weighted+Q(1,10**9)
    searches += len(v)*len(w)
    print(parity, "diagonal",diagp,diagq,"pair",pair,"envelope",weighted,
          "outward",outward,"nonempty target pairs",len(v)*len(w))
print("miniature CPU seconds",round(process_time()-clock,6),"target pairs",searches)
