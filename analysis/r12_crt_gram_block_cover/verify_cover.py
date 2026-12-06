from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def order(g, p):
    n = d = p-1
    for q in range(2, isqrt(n)+1):
        if n % q == 0:
            while d % q == 0 and pow(g, d//q, p) == 1:
                d //= q
            while n % q == 0:
                n //= q
    while n > 1 and d % n == 0 and pow(g, d//n, p) == 1:
        d //= n
    return d

orders = {p:(order(9,p),order(pow(5,18,p),p))
          for p in range(7,49712,4) if prime(p)}

def shared(p):
    return tuple(lcm(*(gcd(x,y[i]) for q,y in orders.items() if q < p))
                 for i,x in enumerate(orders[p]))

def gram(p, h, state, H, c, d):
    maps = []
    for i,j in state:
        x, y = pow(3,c+2*i,p), pow(5,d+18*j,p)
        a = Counter()
        for z in H:
            t = (x*z+y) % p
            a[pow(t,h,p)] += 1 if t else h
        assert a[0]+h*(sum(a.values())-a[0]) == h*h
        maps.append(a)
    return [[p*sum(n*b[t]*(h if t else 1) for t,n in a.items())-h**4
             for b in maps] for a in maps]  # denominator p*h**4

def block(G, ids, caps):
    best = F(0)
    for flags in product((0,1), repeat=len(ids)):
        S = [i for i,f in zip(ids,flags) if f and caps[i]]
        if S:
            numer = sum(caps[i]*caps[j]*G[i][j] for i in S for j in S)
            best = max(best,F(numer,sum(caps[i] for i in S)))
    return best

def test(p,h,a,b):
    assert orders[p] == (a*h,b*h) and shared(p) == (a,b)
    state = list(product(range(a),range(b)))
    k = len(state)
    H = [pow(9,a*u,p) for u in range(h)]
    caps = [1]*k
    if k == 3:
        parts = [[[0,1,2]]]
    else:
        step = next(j for j in range(5) if pow(5,18*j*h,p) == pow(9,h,p))
        assert step == 1
        parts = [[[i for i,(u,v) in enumerate(state) if (v-j*u)%5 == r]
                  for r in range(5)] for j in range(5)]
        parts.append([[i for i,(u,v) in enumerate(state) if u == r]
                      for r in range(5)])
        shift = [state.index(((u+1)%5,(v+step)%5)) for u,v in state]

    Gs = [gram(p,h,state,H,c,d) for c,d in product(range(2),range(18))]
    den = k*p*h**4
    old = max(F(sum(G[i][i] for i in range(k)),den) for G in Gs)
    scores = [[sum(block(G,L,caps) for L in part)/den for part in parts]
              for G in Gs]
    best = max(map(min,scores))
    if k == 3:
        assert (old,best) == (F(107321806,574644669256171),
                              F(58650718,574644669256171))
        print("42787 diagonal, box:",old,best)
        return

    assert all(G[i][j] == G[shift[i]][shift[j]]
               for G in Gs for i in range(k) for j in range(k))
    orbit = max(row[step] for row in scores)
    assert (old,orbit,best) == (F(77012666,226162202476423),
         F(817892452,5654055061910575),F(105248514,1130811012382115))
    print("49711 diagonal, orbit, best:",old,orbit,best)
    print("49711 best/diagonal:",best/old)

    G, caps = Gs[5], [F(1+i%4,100) for i in range(k)]
    old = sum(caps[i]*G[i][i] for i in range(k))/(p*h**4)
    new = sum(block(G,L,caps) for L in parts[step])/(p*h**4)
    assert (old,new) == (F(1170192866,5654055061910575),
                         F(377836024,5654055061910575))
    print("49711 unequal caps:",old,new)

test(42787,2377,3,1)
test(49711,1657,5,5)

