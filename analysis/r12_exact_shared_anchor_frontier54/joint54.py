from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
import menus50 as M
import weighted as W

S = M.S | {659, 827, 1231, 1291}

def profile(p, a, b, c, d):
    H = defaultdict(Counter)
    X = [pow(3, c+2*x, p) for x in range(a)]
    Y = [pow(5, d+18*y, p) for y in range(b)]
    for x, u in enumerate(X):
        for y, v in enumerate(Y):
            H[(u+v) % p][x % 7, y % 7] += 1
    return H

def cap(c, d):
    L = profile(547, 7, 91, c, d)
    R = profile(967, 161, 161, c, d)
    A = sorted(((529*sum(h.values()), t) for t,h in L.items()), reverse=True)
    B = sorted(((13*sum(h.values()), t) for t,h in R.items()), reverse=True)
    def overlap(i, j):
        return sum(n*R[j][z] for z,n in L[i].items())
    u = 0
    for a,i in A:
        if a+B[0][0] <= u:
            break
        for b,j in B:
            if a+b <= u:
                break
            u = max(u, a+b-overlap(i,j))
    s = A[0][0]+B[0][0]
    if (c,d) == (1,0):
        assert (u,s,overlap(0,0)) == (5773,5796,23)
    if (c,d) == (0,0):
        assert (u,s,overlap(206,5)) == (2532,2532,0)
    return F(u,336973), F(s,336973)

old = M.scores()
R, _, _ = W.base()
G = W.columns()
assert (R[547],R[967]) == ((7,91),(161,161))
for p in (547,967):
    assert pow(5,18*698,p) == pow(5,6,p)  # common y-shift for d -> d+6
U = {p:r for p,r in R.items() if gcd(lcm(*r),2093) == 1}
assert len(U) == 3163 and gcd(2093,prod(W.Q)) == 1
assert gcd(2093,5*7*29) == 7
A = [(c,d,E,V) for c,d in product(range(2),range(18))
     for E,V in M.branches(c,d)]
assert len(A) == 180 and len(S) == 54 and W.SIX <= S
J = {}
for c,d in product(range(2),range(18)):
    alpha,sigma = cap(c,d % 6)
    opts = sorted({D for _,V in M.branches(c,d) for D in V})
    L = W.ledger(U,c,d,[(D,12000) for D in opts])
    for D,(_,_,loss,_,_) in zip(opts,L):
        groups = W.A if D is None else ((163,),)+W.A[1:]
        beta = prod(W.union_beta(R,g,c,d,D) for g in groups)
        K = loss-W.unit(1-beta)
        b,w = old[c,d,D]
        gain = (alpha*K).__floor__()+(W.T*beta*(sigma-alpha)).__floor__()
        v = {p:((1-alpha)*v).__ceil__()
             if gcd(lcm(*G[p][1:]),2093) == 1 else v for p,v in w.items()}
        J[c,d,D] = b+gain,v

def low(ledger):
    def margin(c,d,D):
        b,w = ledger[c,d,D]
        return b-sum(w[p] for p in S)
    return min((max((margin(c,d,D),D) for D in V),c,d,E) for c,d,E,V in A)

E = tuple(x for x in range(9) if x != 4
          and (pow(3,1+2*x,7)+1)%7 != 4
          and (pow(3,1+2*x,19)+1)%19 != 16)
assert E == (1,5,7,8)
assert low(J) == ((803908827,(5,7,8)),1,0,E)
assert low(old) == ((-5846192869,E),1,0,E)
V = next(V for c,d,B,V in A if (c,d,B) == (1,0,E))
rows = [J[1,0,D] for D in V]
assert len(rows) == 15
assert min(sum(sorted(w.values())[:55])-b for b,w in rows) == 678111182
print("PASS: 54 joint rows; 55 exceeds the fixed pair-transfer ledger")
assert len(set(G)-S)==26
print('largest remaining omission',max(set(G)-S))
